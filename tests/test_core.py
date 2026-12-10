from datetime import datetime, timezone
import unittest

from playwright.sync_api import expect

from support import BrowserCase, activity, snapshot


class CoreTests(BrowserCase):
    def test_create_reopen_and_find_activity(self):
        context = self.context()
        page = self.page(context)
        expect(page.get_by_text("No activities yet")).to_be_visible()
        self.open_editor(page, "Water filter")
        page.locator("#category").select_option("household")
        self.save(page)
        expect(page.locator(".card .elapsed")).to_have_text("Today")
        page.close()

        page = self.page(context)
        expect(page.locator(".card h3")).to_have_text("Water filter")
        expect(page.locator(".card time")).to_have_attribute("datetime", "2026-12-10")
        page.get_by_role("button", name="View history · Water filter").click()
        expect(page.locator("#history li")).to_have_count(1)

    def test_history_edits_and_confirmed_deletion(self):
        context = self.context()
        self.seed(context, snapshot(activity()))
        page = self.page(context)
        today_button = page.get_by_role("button", name="Log today · Bike service")
        today_button.click()
        expect(page.get_by_role("button", name="Logged today")).to_be_disabled()
        expect(page.locator(".card .elapsed")).to_have_text("Today")

        page.get_by_role("button", name="View history · Bike service").click()
        history = page.locator("#history li")
        expect(history).to_have_count(2)
        expect(history.first.locator("time")).to_have_attribute("datetime", "2026-12-10")
        history.first.get_by_role("button", name="Edit completion", exact=False).click()
        page.locator("#completed-on").fill("2026-12-08")
        self.save(page)
        expect(page.locator("#detail-summary .elapsed")).to_have_text("1 day ago")

        history.first.get_by_role("button", name="Delete", exact=False).click()
        page.locator("#cancel-delete").click()
        expect(history).to_have_count(2)
        history.first.get_by_role("button", name="Delete", exact=False).click()
        page.locator("#apply-delete").click()
        expect(page.locator("#detail-summary .elapsed")).to_have_text("2 days ago")
        history.first.get_by_role("button", name="Delete", exact=False).click()
        page.locator("#apply-delete").click()
        expect(page.locator("#detail-summary .date")).to_have_text("No date recorded")

        page.get_by_role("button", name="Delete activity").click()
        page.locator("#cancel-delete").click()
        expect(page.locator("#detail-title")).to_have_text("Bike service")
        page.get_by_role("button", name="Delete activity").click()
        page.locator("#apply-delete").click()
        expect(page.get_by_text("No activities yet")).to_be_visible()
        self.assertEqual(self.data(page)["activities"], [])

    def test_search_categories_edit_activity_and_due_statuses(self):
        first = activity("Bike service", "bike")
        first["nextDueOn"] = "2026-12-09"
        context = self.context()
        self.seed(context, snapshot(first, activity("पाण्याचा फिल्टर", "water", category="household"),
                                    activity("बिजली का बिल", "bill", category="bills")))
        page = self.page(context)
        for term, expected in [("BIKE", "Bike service"), ("फिल्टर", "पाण्याचा फिल्टर"), ("बिजली", "बिजली का बिल")]:
            with self.subTest(term=term):
                page.locator("#search").fill(term)
                expect(page.locator(".card h3")).to_have_text(expected)
        page.locator("#category-filter").select_option("vehicle")
        expect(page.get_by_text("No matching activities")).to_be_visible()
        page.locator("#clear-filters").click()
        expect(page.locator(".card")).to_have_count(3)

        bike = page.locator(".card").filter(has_text="Bike service")
        expect(bike.locator(".due")).to_contain_text("Overdue")
        bike.get_by_role("button", name="View history", exact=False).click()
        for due_date, text in [("2026-12-10", "Due today"), ("2026-12-12", "Due"), ("", "")]:
            page.get_by_role("button", name="Edit activity").click()
            page.locator("#name").fill("City bike")
            page.locator("#category").select_option("other")
            if not page.locator("#optional-fields").evaluate("(node) => node.open"):
                page.locator("#optional-fields summary").click()
            page.locator("#next-due").fill(due_date)
            self.save(page)
            if due_date:
                expect(page.locator("#detail-summary .due")).to_contain_text(text)
            else:
                expect(page.locator("#detail-summary .due")).to_have_count(0)
        page.locator("#back").click()
        page.locator("#category-filter").select_option("other")
        expect(page.locator(".card h3")).to_have_text("City bike")

    def test_invalid_fields_zero_and_localized_expense(self):
        page = self.page()
        self.open_editor(page)
        self.save(page)
        expect(page.locator("#editor-error")).to_contain_text("Enter an activity name")
        page.locator("#name").fill("Filter")
        page.locator("#completed-on").fill("2026-12-11")
        self.save(page)
        expect(page.locator("#editor-error")).to_contain_text("today or earlier")
        page.locator("#completed-on").fill("2026-12-09")
        page.locator("#optional-fields summary").click()
        for invalid in ["-5", "10000000", "0.001", "12,00", "100abc"]:
            page.locator("#expense").fill(invalid)
            self.save(page)
            expect(page.locator("#editor-error")).to_contain_text("at most two decimal places")
        self.assertIsNone(self.data(page))

        page.locator("#expense").fill("०.००")
        self.save(page)
        expect(page.locator(".card .elapsed")).to_have_text("1 day ago")
        page.get_by_role("button", name="View history · Filter").click()
        expect(page.locator("#history li .elapsed")).to_have_text("₹0.00")
        self.assertEqual(self.data(page)["activities"][0]["completions"][0]["expensePaise"], 0)

    def test_unknown_date_and_intentional_same_day_completions(self):
        page = self.page()
        self.open_editor(page, "Pump")
        page.locator("#unknown-date").check()
        expect(page.locator("#completed-on")).to_be_disabled()
        self.save(page)
        expect(page.locator(".card .date")).to_have_text("No date recorded")
        page.get_by_role("button", name="Log today · Pump").click()
        expect(page.get_by_role("button", name="Logged today")).to_be_disabled()
        page.get_by_role("button", name="View history · Pump").click()
        expect(page.locator("#history li")).to_have_count(1)

        page.get_by_role("button", name="Add completion").click()
        self.save(page)
        entries = self.data(page)["activities"][0]["completions"]
        self.assertEqual([entry["completedOn"] for entry in entries], ["2026-12-10"] * 2)
        self.assertEqual(len({entry["id"] for entry in entries}), 2)

    def test_calendar_boundaries(self):
        cases = [
            ("Asia/Kolkata", datetime(2027, 1, 1, 12, tzinfo=timezone.utc), "2026-12-31", "1 day ago"),
            ("America/New_York", datetime(2026, 3, 9, 12, tzinfo=timezone.utc), "2026-03-07", "2 days ago"),
            ("Asia/Kolkata", datetime(2024, 3, 1, 12, tzinfo=timezone.utc), "2024-02-29", "1 day ago"),
        ]
        for zone, clock, date, text in cases:
            with self.subTest(zone=zone, date=date):
                context = self.context(timezone_id=zone)
                self.seed(context, snapshot(activity(date=date)))
                page = self.page(context, now=clock)
                expect(page.locator(".card .elapsed")).to_have_text(text)

    def test_editing_expense_keeps_an_unchanged_clock_shifted_date(self):
        context = self.context()
        self.seed(context, snapshot(activity(date="2026-12-12")))
        page = self.page(context)
        expect(page.locator(".card .elapsed")).to_contain_text("ahead of the device")
        page.get_by_role("button", name="View history · Bike service").click()
        page.get_by_role("button", name="Edit completion", exact=False).click()
        page.locator("#optional-fields summary").click()
        page.locator("#expense").fill("१२५.५०")

        page.locator("#completed-on").fill("2026-12-11")
        self.save(page)
        expect(page.locator("#editor-error")).to_contain_text("today or earlier")
        page.locator("#completed-on").fill("2026-12-12")
        self.save(page)
        expect(page.locator("#editor")).to_be_hidden(timeout=1200)
        entry = self.data(page)["activities"][0]["completions"][0]
        self.assertEqual((entry["completedOn"], entry["expensePaise"]), ("2026-12-12", 12550))


if __name__ == "__main__":
    unittest.main()
