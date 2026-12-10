from copy import deepcopy
import json
from os import environ
from subprocess import CalledProcessError, check_output
from tempfile import TemporaryDirectory
import unittest

from playwright.sync_api import Error, expect

from support import BrowserCase, ROOT, TODAY, activity, snapshot


class DataTests(BrowserCase):
    def test_persistent_profile_survives_browser_process_restart(self):
        with TemporaryDirectory() as profile:
            context = self.driver.chromium.launch_persistent_context(profile, **self.launch_options)
            try:
                page = self.page(context)
                self.open_editor(page, "Persistent sample")
                self.save(page)
                raw = self.raw_storage(page)
                self.assertIsNotNone(raw)
            finally:
                context.close()

            context = self.driver.chromium.launch_persistent_context(profile, **self.launch_options)
            try:
                page = self.page(context)
                expect(page.locator(".card h3")).to_have_text("Persistent sample")
                self.assertEqual(self.raw_storage(page), raw)
            finally:
                context.close()

    def test_backup_cancellation_and_restore_in_a_clean_profile(self):
        context = self.context()
        self.seed(context, snapshot(activity(), locale="mr"))
        original = self.page(context)
        self.settings(original)
        serialized = self.backup_bytes(original)
        self.assertEqual(json.loads(serialized), self.data(original))

        fresh = self.page()
        self.open_editor(fresh, "Keep this entry")
        self.save(fresh)
        before = self.raw_storage(fresh)
        self.settings(fresh)
        self.import_backup(fresh, serialized)
        expect(fresh.locator("#restore-counts")).to_have_text("Backup: 1 activities, 1 entries")
        fresh.locator("#cancel-restore").click()
        expect(fresh.locator("#restore-preview")).to_be_hidden()
        self.assertEqual(self.raw_storage(fresh), before)
        self.import_backup(fresh, serialized)
        fresh.locator("#apply-restore").click()
        expect(fresh.locator("html")).to_have_attribute("lang", "mr")
        expect(fresh.locator(".card h3")).to_have_text("Bike service")
        self.assertEqual(self.data(fresh), json.loads(serialized))

    def test_rejects_malformed_invalid_and_oversized_backup_files(self):
        context = self.context()
        existing = snapshot(activity("Keep", "keep"))
        self.seed(context, existing)
        page = self.page(context)
        before = self.raw_storage(page)
        self.settings(page)
        incoming = snapshot(activity("Incoming", "incoming"))
        cases = [
            ("invalid-json", b"{", "not a valid"),
            ("oversized", b" " * (1024 * 1024 + 1), "larger than 1 MB"),
            ("wrong-format", {**incoming, "format": "unknown"}, "not a valid"),
            ("wrong-version", {**incoming, "schemaVersion": 2}, "version is unsupported"),
            ("wrong-language", {**incoming, "locale": "fr"}, "not a valid"),
        ]
        for field, value in [("id", "<invalid>"), ("category", "invalid"), ("name", {}), ("nextDueOn", "2026-02-30")]:
            changed = deepcopy(incoming)
            changed["activities"][0][field] = value
            cases.append((field, changed, "not a valid"))
        for field, value in [("completedOn", "2025-02-29"), ("expensePaise", -1), ("id", "incoming")]:
            changed = deepcopy(incoming)
            changed["activities"][0]["completions"][0][field] = value
            cases.append((f"entry-{field}", changed, "not a valid"))
        cases.append(("duplicate-activity", snapshot(activity(), activity(name="Duplicate")), "not a valid"))
        for name, data, message in cases:
            with self.subTest(name=name):
                self.import_backup(page, data)
                expect(page.locator("#settings-error")).to_contain_text(message)
                expect(page.locator("#restore-preview")).to_be_hidden()
                self.assertEqual(self.raw_storage(page), before)

    def test_untrusted_names_stay_text_and_import_discards_unknown_fields(self):
        page = self.page()
        literal = "<b data-test='name'>Example & text</b>"
        self.open_editor(page, literal)
        self.save(page)
        expect(page.locator(".card h3")).to_have_text(literal)
        expect(page.locator(".card b")).to_have_count(0)

        imported = activity("<em>Imported text</em>", "clean")
        imported["__proto__"] = {"fixtureMarker": "untrusted"}
        imported["unknown"] = {"nested": True}
        imported["completions"][0]["extra"] = "ignored"
        self.settings(page)
        self.import_backup(page, snapshot(imported))
        page.locator("#apply-restore").click()
        expect(page.locator(".card h3")).to_have_text("<em>Imported text</em>")
        expect(page.locator(".card em")).to_have_count(0)
        self.assertIsNone(page.evaluate("Object.prototype.fixtureMarker"))
        saved = self.data(page)["activities"][0]
        self.assertNotIn("__proto__", saved)
        self.assertNotIn("unknown", saved)
        self.assertNotIn("extra", saved["completions"][0])

    def test_restore_rejects_records_that_exceed_the_size_cap_after_normalizing(self):
        context = self.context()
        self.seed(context, snapshot(activity("Keep my records", "keep")))
        page = self.page(context)
        before = self.raw_storage(page)
        self.settings(page)
        incoming = activity("Compact backup", "imported")
        incoming["completions"] = [
            {"id": f"item-{index:05}", "completedOn": "2026-12-09"}
            for index in range(16000)
        ]
        payload = json.dumps(snapshot(incoming), separators=(",", ":")).encode()
        self.assertLess(len(payload), 1024 * 1024)
        for entry in incoming["completions"]:
            entry["expensePaise"] = None
        expanded = json.dumps(snapshot(incoming), separators=(",", ":")).encode()
        self.assertGreater(len(expanded), 1024 * 1024)
        self.import_backup(page, payload)
        expect(page.locator("#settings-error")).to_contain_text("larger than 1 MB", timeout=1200)
        expect(page.locator("#restore-preview")).to_be_hidden()
        self.assertEqual(self.raw_storage(page), before)

    def test_quota_failure_keeps_existing_snapshot_pending_form_and_restore(self):
        context = self.context()
        self.seed(context, snapshot(activity("Existing", "existing")))
        page = self.page(context)
        before = self.raw_storage(page)
        page.evaluate("""() => {
          const setItem = Storage.prototype.setItem;
          Storage.prototype.setItem = function(key, value) {
            if (key === 'whenlast:data') throw new DOMException('Simulated quota', 'QuotaExceededError');
            return setItem.call(this, key, value);
          };
        }""")
        self.open_editor(page, "Pending")
        self.save(page)
        expect(page.locator("#editor-error")).to_contain_text("previous records are intact")
        expect(page.locator("#name")).to_have_value("Pending")
        self.assertEqual(self.raw_storage(page), before)
        page.locator("#editor .close").click()

        self.settings(page)
        self.import_backup(page, snapshot(activity("Replacement", "new")))
        page.locator("#apply-restore").click()
        expect(page.locator("#settings-error")).to_contain_text("previous records are intact")
        expect(page.locator("#restore-preview")).to_be_visible()
        self.assertEqual(self.raw_storage(page), before)

    def test_storage_disabled_requires_session_opt_in_and_manual_backup(self):
        context = self.context()
        context.add_init_script("""Object.defineProperty(window, 'localStorage', {
          get() { throw new DOMException('Simulated block', 'SecurityError'); }
        });""")
        page = self.page(context)
        expect(page.locator("#storage-message")).to_contain_text("can’t save here")
        self.open_editor(page, "Session only")
        self.save(page)
        expect(page.locator("#editor-error")).to_contain_text("can’t save here")
        page.locator("#editor .close").click()
        page.get_by_role("button", name="Use with JSON backup").click()
        self.open_editor(page, "Session only")
        self.save(page)
        expect(page.locator("#status")).to_contain_text("Updated for this session")
        self.settings(page)
        backup = self.backup_bytes(page)
        page.close()

        page = self.page(context)
        expect(page.locator(".card")).to_have_count(0)
        page.get_by_role("button", name="Use with JSON backup").click()
        self.settings(page)
        self.import_backup(page, backup)
        page.locator("#apply-restore").click()
        expect(page.locator(".card h3")).to_have_text("Session only")

    def test_corrupt_snapshot_recovery_and_stale_tab_conflict(self):
        context = self.context()
        self.seed(context, "{damaged")
        first = self.page(context)
        expect(first.locator("#storage-message")).to_contain_text("could not be read")
        self.settings(first)
        self.assertEqual(self.backup_bytes(first), b"{damaged")
        self.assertEqual(self.raw_storage(first), "{damaged")
        self.import_backup(first, snapshot(activity()))
        first.locator("#apply-restore").click()
        expect(first.locator(".card h3")).to_have_text("Bike service")

        second = self.page(context)
        self.open_editor(second, "Newer copy")
        self.save(second)
        new_snapshot = self.raw_storage(second)
        self.open_editor(first, "Stale copy")
        self.save(first)
        expect(first.locator("#editor-error")).to_contain_text("Data changed in another copy")
        self.assertEqual(self.raw_storage(first), new_snapshot)

    def test_original_stage3_backup_and_storage_compatibility(self):
        try:
            baseline = check_output(["git", "show", "7d3f8a4:whenlast.html"], cwd=ROOT)
        except (CalledProcessError, FileNotFoundError):
            self.skipTest("The original Stage 3 Git commit is unavailable in this checkout")
        self.pages["/baseline.html"] = baseline
        context = self.context()
        page = self.page(context, path="/baseline.html")
        self.open_editor(page, "Original version entry")
        self.save(page)
        before = self.raw_storage(page)
        self.settings(page)
        exported = self.backup_bytes(page)

        upgraded = self.page(context)
        expect(upgraded.locator(".card h3")).to_have_text("Original version entry")
        self.assertEqual(self.raw_storage(upgraded), before)
        fresh = self.page()
        self.settings(fresh)
        self.import_backup(fresh, exported)
        fresh.locator("#apply-restore").click()
        expect(fresh.locator(".card h3")).to_have_text("Original version entry")
        self.assertEqual(self.raw_storage(fresh), before)

    def test_direct_file_offline_open_when_browser_policy_allows(self):
        context = self.context(offline=True)
        page = context.new_page()
        page.clock.set_fixed_time(TODAY)
        uri = (ROOT / "whenlast.html").as_uri()
        require_file = environ.get("WHENLAST_REQUIRE_FILE_TEST") == "1"
        try:
            page.goto(uri, timeout=5000)
        except Error as error:
            if not require_file and "ERR_BLOCKED_BY_ADMINISTRATOR" in str(error):
                self.skipTest("Managed Chromium policy blocks the direct file URL")
            raise
        expect(page.locator("#add-activity")).to_be_visible()
        if page.locator("#storage-notice").is_visible():
            problem = "Direct file opened, but this browser blocks local persistence for it"
            if require_file:
                self.fail(problem)
            self.skipTest(problem)
        self.open_editor(page, "Direct offline activity")
        self.save(page)
        page.reload()
        expect(page.locator(".card h3")).to_have_text("Direct offline activity")
        original = self.data(page)
        self.settings(page)
        backup = self.backup_bytes(page)
        self.assertEqual(json.loads(backup), original)

        fresh = self.context(offline=True).new_page()
        fresh.goto(uri)
        expect(fresh.locator(".card")).to_have_count(0)
        self.settings(fresh)
        self.import_backup(fresh, backup)
        expect(fresh.locator("#restore-counts")).to_have_text("Backup: 1 activities, 1 entries")
        fresh.locator("#apply-restore").click()
        expect(fresh.locator(".card h3")).to_have_text("Direct offline activity")
        self.assertEqual(self.data(fresh), original)


if __name__ == "__main__":
    unittest.main()
