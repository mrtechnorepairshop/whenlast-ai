from statistics import median
import unittest

from playwright.sync_api import expect

from support import BrowserCase, activity, snapshot


def contrast(first, second):
    def luminance(color):
        values = [int(color[index:index + 2], 16) / 255 for index in (0, 2, 4)]
        linear = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4 for value in values]
        return sum(weight * value for weight, value in zip((0.2126, 0.7152, 0.0722), linear))

    dark, light = sorted((luminance(first), luminance(second)))
    return (light + 0.05) / (dark + 0.05)


class LayoutTests(BrowserCase):
    def test_mobile_tablet_desktop_layout_in_all_languages(self):
        captions = {
            "en": "When did you last do it?",
            "mr": "हे काम शेवटचे कधी केले?",
            "hi": "यह काम आख़िरी बार कब किया?",
        }
        for width, columns in [(320, 1), (390, 1), (768, 2), (1440, 3)]:
            with self.subTest(width=width):
                context = self.context(viewport={"width": width, "height": 900})
                self.seed(context, snapshot(
                    activity("A long activity name that still wraps on the smallest supported screen", "first"),
                    activity("पाण्याचा फिल्टर बदलणे", "second"),
                    activity("बिजली का बिल", "third"),
                ))
                page = self.page(context)
                for locale, caption in captions.items():
                    self.settings(page)
                    page.locator("#language").select_option(locale)
                    page.locator("#settings .close").click()
                    expect(page.locator("html")).to_have_attribute("lang", locale)
                    expect(page.locator("#home-title")).to_have_text(caption)
                    self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                    self.assertEqual(page.locator("#cards").evaluate(
                        "(node) => getComputedStyle(node).gridTemplateColumns.split(' ').length"
                    ), columns)
                    page.locator("#voice-entry").click()
                    self.assertTrue(page.locator("#voice").evaluate("(node) => node.scrollWidth <= node.clientWidth + 1"))
                    page.locator("#voice .close").click()
                page.reload()
                expect(page.locator("html")).to_have_attribute("lang", "hi")

    def test_glass_design_and_reduced_motion(self):
        context = self.context(reduced_motion="reduce")
        self.seed(context, snapshot(activity()))
        page = self.page(context)
        for selector in (".mast-inner", ".card"):
            with self.subTest(selector=selector):
                node = page.locator(selector)
                self.assertIn("blur", node.evaluate("(element) => getComputedStyle(element).backdropFilter"))
                self.assertIn("gradient", node.evaluate("(element) => getComputedStyle(element).backgroundImage"))
        self.open_editor(page)
        self.assertEqual(page.locator("#editor").evaluate("(node) => getComputedStyle(node).animationName"), "none")
        self.assertEqual(page.locator("#editor button[type=submit]").evaluate(
            "(node) => getComputedStyle(node).transitionDuration"
        ), "0s")

    def test_primary_navigation_editor_keyboard_and_focus_return(self):
        page = self.page()
        for identifier in ("#home-link", "#settings-open", "#add-activity"):
            page.keyboard.press("Tab")
            expect(page.locator(identifier)).to_be_focused()
        page.keyboard.press("Enter")
        expect(page.locator("#name")).to_be_focused()
        self.assertEqual(page.locator("#name").evaluate("(node) => getComputedStyle(node).outlineStyle"), "solid")
        for _ in range(12):
            page.keyboard.press("Tab")
            self.assertTrue(page.evaluate(
                "document.activeElement === document.body || document.querySelector('#editor').contains(document.activeElement)"
            ))
        page.keyboard.press("Escape")
        expect(page.locator("#editor")).to_be_hidden()
        expect(page.locator("#add-activity")).to_be_focused()
        self.assertIsNone(self.data(page))

    def test_representative_palette_contrast(self):
        # These pairs sample the shipped palette. Composited contrast still requires visual review.
        stylesheet = self.pages["/whenlast.html"].decode().lower()
        pairs = [
            ("192549", "d2dafe", 4.5),
            ("455477", "d2dafe", 4.5),
            ("ffffff", "526ac0", 4.5),
            ("6b7bae", "e9eeff", 3),
            ("3456b6", "d2dafe", 3),
        ]
        for foreground, background, minimum in pairs:
            with self.subTest(foreground=foreground, background=background):
                self.assertIn("#" + foreground, stylesheet)
                self.assertIn("#" + background, stylesheet)
                self.assertGreaterEqual(contrast(foreground, background), minimum)

    def test_offline_core_actions_and_performance_sample(self):
        context = self.context()
        self.seed(context, snapshot(*(activity(f"Sample activity {i:03}", f"sample-{i}") for i in range(250))))
        page = self.page(context, now=None)
        loads = []
        for index in range(5):
            if index:
                page.reload()
            expect(page.locator(".card")).to_have_count(250)
            loads.append(page.evaluate("performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd"))

        context.set_offline(True)
        samples = []
        for _ in range(5):
            samples.append(page.locator("#search").evaluate("""input => {
              input.value = '';
              input.dispatchEvent(new Event('input', {bubbles: true}));
              const start = performance.now();
              input.value = 'activity 249';
              input.dispatchEvent(new Event('input', {bubbles: true}));
              return performance.now() - start;
            }"""))
            expect(page.locator(".card h3")).to_have_text("Sample activity 249")
        page.locator("#search").fill("")
        self.open_editor(page, "Offline sample")
        self.save(page)
        page.locator("#search").fill("Offline sample")
        expect(page.locator(".card h3")).to_have_text("Offline sample")
        self.settings(page)
        self.assertTrue(self.backup_bytes(page))
        print(f"\n250 records, five samples · median DOMContentLoaded {median(loads):.1f} ms,"
              f" synchronous filter {median(samples):.2f} ms", flush=True)


if __name__ == "__main__":
    unittest.main()
