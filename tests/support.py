"""Shared Chromium test harness for the standalone HTML file."""

from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import shutil
from threading import Thread
import unittest

from playwright.sync_api import expect, sync_playwright


ROOT = Path(__file__).resolve().parents[1]
TODAY = datetime(2026, 12, 10, 12, tzinfo=timezone.utc)
KEY = "whenlast:data"


def activity(name="Bike service", identifier="bike", date="2026-12-09", category="vehicle"):
    return {
        "id": identifier,
        "name": name,
        "category": category,
        "nextDueOn": None,
        "completions": [
            {"id": f"{identifier}-entry", "completedOn": date, "expensePaise": None}
        ] if date else [],
    }


def snapshot(*activities, locale="en"):
    return {"format": "whenlast", "schemaVersion": 1, "locale": locale, "activities": list(activities)}


class BrowserCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.driver = sync_playwright().start()
        cls.addClassCleanup(cls.driver.stop)
        executable = os.environ.get("WHENLAST_CHROMIUM") or shutil.which("chromium")
        cls.launch_options = {"executable_path": executable} if executable else {}
        cls.browser = cls.driver.chromium.launch(**cls.launch_options)
        cls.addClassCleanup(cls.browser.close)
        cls.pages = {"/whenlast.html": (ROOT / "whenlast.html").read_bytes()}

        class AppHandler(BaseHTTPRequestHandler):
            def do_GET(self):
                body = cls.pages.get(self.path)
                if body is None:
                    self.send_error(404)
                    return
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, _format, *_args):
                pass

        server = ThreadingHTTPServer(("127.0.0.1", 0), AppHandler)
        cls.addClassCleanup(server.server_close)
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        cls.addClassCleanup(worker.join, 3)
        cls.addClassCleanup(server.shutdown)
        cls.origin = f"http://127.0.0.1:{server.server_port}"

    def setUp(self):
        self.requests = []
        self.page_errors = []

    def tearDown(self):
        self.assertEqual(self.page_errors, [], "Unexpected JavaScript errors")
        self.assertEqual(
            [url for url in self.requests if url not in {self.origin + path for path in self.pages}],
            [],
            "Unexpected app requests",
        )

    def context(self, **options):
        context = self.browser.new_context(
            **({"locale": "en-IN", "timezone_id": "Asia/Kolkata", **options})
        )
        self.addCleanup(context.close)
        return context

    def seed(self, context, data):
        raw = data if isinstance(data, str) else json.dumps(data, ensure_ascii=False)
        context.add_init_script(
            f"""if (localStorage.getItem({json.dumps(KEY)}) === null) {{
              localStorage.setItem({json.dumps(KEY)}, {json.dumps(raw)});
            }}"""
        )

    def page(self, context=None, path="/whenlast.html", now=TODAY):
        if context is None:
            context = self.context()
        page = context.new_page()
        page.on("pageerror", lambda error: self.page_errors.append(str(error)))
        page.on("request", lambda request: self.requests.append(request.url))
        if now is not None:
            page.clock.set_fixed_time(now)
        page.goto(self.origin + path)
        return page

    def raw_storage(self, page):
        return page.evaluate("(key) => localStorage.getItem(key)", KEY)

    def data(self, page):
        return json.loads(self.raw_storage(page) or "null")

    def open_editor(self, page, name=None):
        page.locator("#add-activity").click()
        if name is not None:
            page.locator("#name").fill(name)
        return page.locator("#editor")

    def save(self, page):
        page.locator("#editor button[type=submit]").click()

    def settings(self, page):
        page.locator("#settings-open").click()
        expect(page.locator("#settings")).to_be_visible()

    def import_backup(self, page, data, filename="backup.json"):
        if not isinstance(data, bytes):
            data = json.dumps(data, ensure_ascii=False).encode()
        page.locator("#backup-file").set_input_files(
            {"name": filename, "mimeType": "application/json", "buffer": data}
        )

    def backup_bytes(self, page):
        with page.expect_download() as output:
            page.locator("#backup").click()
        return output.value.path().read_bytes()
