import json
import unittest

from playwright.sync_api import expect

from support import BrowserCase, activity, snapshot


SPEECH_FIXTURE = """
const speech = window.testSpeech = {
  availability: "available", starts: [], installs: [], spoken: [], aborted: 0, result: "", error: ""
};
Object.defineProperty(window, "SpeechRecognition", {value: class {
  get processLocally() { return this.local; }
  set processLocally(value) { this.local = value; }
  static async available(options) {
    if (!options.processLocally) throw new Error("Expected on-device recognition");
    if (speech.availability === "pending") {
      return new Promise(resolve => { speech.resolve = resolve; });
    }
    return speech.availability;
  }
  static async install(options) {
    speech.installs.push(options);
    speech.availability = "available";
    return true;
  }
  start() {
    speech.starts.push({lang: this.lang, local: this.processLocally});
    this.onstart();
    if (speech.error) {
      this.onerror({error: speech.error});
      this.onend();
    } else if (speech.result) {
      this.onresult({resultIndex: 0, results: [{0: {transcript: speech.result}, isFinal: true}]});
      this.onend();
    }
  }
  stop() { this.onend(); }
  abort() { speech.aborted += 1; }
}});
Object.defineProperty(window, "SpeechSynthesisUtterance", {value: class {
  constructor(text) { this.text = text; }
}});
Object.defineProperty(window, "speechSynthesis", {value: {
  getVoices: () => speech.voices ?? [
    {lang: "en-IN", localService: false},
    {lang: "en-GB", localService: true},
  ],
  cancel() {},
  speak(utterance) {
    speech.spoken.push({text: utterance.text, lang: utterance.lang, local: utterance.voice.localService});
  },
}});
"""


class VoiceTests(BrowserCase):
    def voice_page(self, *activities):
        context = self.context()
        context.add_init_script(SPEECH_FIXTURE)
        if activities:
            self.seed(context, snapshot(*activities))
        return self.page(context)

    def open_voice(self, page, mode):
        page.locator(f"#voice-{mode}").click()
        expect(page.locator("#voice")).to_be_visible()

    def submit_text(self, page, message):
        page.locator("#voice-text").fill(message)
        page.locator("#voice-submit").click()

    def test_simulated_recognition_requires_a_confirmed_editable_draft(self):
        page = self.voice_page()
        self.open_voice(page, "entry")
        self.assertEqual(page.evaluate("testSpeech.starts"), [])
        page.locator("#voice-language").select_option("mr")
        page.evaluate("""testSpeech.result = "आज माझ्या बाईकची सर्व्हिस केली, खर्च 800 रुपये." """)
        page.locator("#start-listening").click()
        expect(page.locator("#voice-status")).to_have_text("Check the transcript below.")
        self.assertEqual(page.evaluate("testSpeech.starts"), [{"lang": "mr-IN", "local": True}])
        self.assertIsNone(self.data(page))

        page.locator("#voice-submit").click()
        for selector, expected in (("#name", "बाईकची सर्व्हिस"), ("#completed-on", "2026-12-10"), ("#expense", "800.00")):
            expect(page.locator(selector)).to_have_value(expected)
        self.assertIsNone(self.data(page))
        page.locator("#name").fill("बाईक सर्व्हिस")
        page.locator("#completed-on").fill("2026-12-08")
        page.locator("#expense").fill("७२५.५०")
        self.save(page)
        saved = self.data(page)["activities"][0]
        self.assertEqual(saved["name"], "बाईक सर्व्हिस")
        entry = saved["completions"][0]
        self.assertEqual((entry["completedOn"], entry["expensePaise"]), ("2026-12-08", 72550))

    def test_local_parser_supported_and_ambiguous_transcripts(self):
        page = self.page()
        cases = [
            ("Yesterday I serviced my bike, spent eight hundred rupees.", "serviced my bike", "2026-12-09", "800.00"),
            ("आज मैंने बाइक की सर्विस कराई, खर्च आठ सौ रुपये।", "बाइक की सर्विस", "2026-12-10", "800.00"),
            ("काल मी पाण्याचा फिल्टर बदलला, खर्च आठशे रुपये.", "पाण्याचा फिल्टर बदलला", "2026-12-09", "800.00"),
            ("Paid electricity bill on 8 December 2026, cost ₹1,250.25.", "Paid electricity bill", "2026-12-08", "1250.25"),
            ("कल बाइक की सर्विस कराई", "बाइक की सर्विस", "", ""),
            ("Today and yesterday I logged a test", "logged a test", "", ""),
            ("2026-02-30 Bike service, paid -800 rupees.", "Bike service", "", ""),
            ("Today bike service, 800 rupees and 900 rupees.", "bike service", "2026-12-10", ""),
        ]
        for transcript, name, date, expense in cases:
            with self.subTest(transcript=transcript):
                self.open_voice(page, "entry")
                self.submit_text(page, transcript)
                for selector, expected in (("#name", name), ("#completed-on", date), ("#expense", expense)):
                    expect(page.locator(selector)).to_have_value(expected)
                page.locator("#editor .close").click()
                self.assertIsNone(self.data(page))

    def test_voice_can_extend_existing_activity_without_making_a_duplicate(self):
        page = self.voice_page(activity())
        self.open_voice(page, "entry")
        self.submit_text(page, "Today bike service")
        page.locator("#voice-target").select_option("bike")
        expect(page.locator("#name")).to_be_hidden()
        self.save(page)
        entries = self.data(page)["activities"]
        self.assertEqual([record["id"] for record in entries], ["bike"])
        self.assertEqual(len(entries[0]["completions"]), 2)

    def test_voice_answers_use_history_and_only_local_playback(self):
        page = self.voice_page(activity("बाईक सर्व्हिस"), activity("Unrecorded filter", "filter", date=None))
        self.open_voice(page, "search")
        before = self.raw_storage(page)
        for question in ("When did I last service my bike?", "बाइक की सर्विस आख़िरी बार कब कराई थी?",
                         "माझ्या बाईकची सर्व्हिस शेवटची कधी केली?"):
            with self.subTest(question=question):
                self.submit_text(page, question)
                expect(page.locator("#voice-answer h3")).to_have_text("बाईक सर्व्हिस")
                expect(page.locator("#voice-answer time")).to_have_attribute("datetime", "2026-12-09")
                expect(page.locator("#voice-answer .elapsed")).to_have_text("1 day ago")
        page.get_by_role("button", name="Read answer aloud").click()
        spoken = page.evaluate("testSpeech.spoken")
        self.assertEqual(len(spoken), 1)
        self.assertTrue(spoken[0]["local"])
        self.assertEqual(spoken[0]["lang"], "en-GB")
        self.assertIn("1 day ago", spoken[0]["text"])
        page.evaluate("testSpeech.voices = [{lang: 'en-IN', localService: false}]")
        page.get_by_role("button", name="Read answer aloud").click()
        expect(page.locator("#voice-status")).to_contain_text("No on-device reading voice")
        self.assertEqual(len(page.evaluate("testSpeech.spoken")), 1)

        self.submit_text(page, "Unrecorded filter")
        expect(page.locator("#voice-answer")).to_contain_text("No date recorded")
        self.submit_text(page, "When did I last service my boat?")
        expect(page.locator("#voice-answer")).to_contain_text("No matching saved activity")
        expect(page.locator("#voice-answer time")).to_have_count(0)
        self.assertEqual(self.raw_storage(page), before)

    def test_voice_search_does_not_guess_when_several_names_match(self):
        page = self.voice_page(activity(), activity("Red bike service", "red", "2026-12-07"))
        self.open_voice(page, "search")
        self.submit_text(page, "When did I last service my bike?")
        expect(page.locator(".voice-choices button")).to_have_count(2, timeout=1200)
        expect(page.locator("#voice-answer time")).to_have_count(0)
        page.get_by_role("button", name="Red bike service · Vehicle").click()
        expect(page.locator("#voice-answer time")).to_have_attribute("datetime", "2026-12-07")
        self.submit_text(page, "Bike service")
        expect(page.locator("#voice-answer time")).to_have_attribute("datetime", "2026-12-09")

    def test_voice_choice_keeps_keyboard_focus_inside_the_answer(self):
        page = self.voice_page(activity(), activity("Red bike service", "red", "2026-12-07"))
        self.open_voice(page, "search")
        self.submit_text(page, "When did I last service my bike?")
        bike = page.get_by_role("button", name="Bike service · Vehicle", exact=True)
        expect(bike).to_be_focused(timeout=1200)
        page.keyboard.press("Enter")
        expect(page.locator("#voice-answer h3")).to_be_focused()
        page.keyboard.press("Tab")
        expect(page.get_by_role("button", name="Read answer aloud")).to_be_focused()

    def test_voice_lookup_understands_last_time_in_a_question(self):
        page = self.voice_page(activity())
        self.open_voice(page, "search")
        self.submit_text(page, "When was the last time I serviced my bike?")
        expect(page.locator("#voice-answer time")).to_have_attribute("datetime", "2026-12-09", timeout=1200)

    def test_uncertain_or_non_inr_voice_expense_is_left_blank(self):
        page = self.voice_page()
        for phrase in ("Today bike service, spent about 800 rupees.",
                       "आज बाईकची सर्व्हिस केली, खर्च सुमारे ८०० रुपये.",
                       "आज बाइक की सर्विस कराई, खर्च लगभग ८०० रुपये।",
                       "Today bike service, around ₹800.",
                       "Today bike service, paid 800 dollars."):
            with self.subTest(phrase=phrase):
                self.open_voice(page, "entry")
                self.submit_text(page, phrase)
                try:
                    expect(page.locator("#completed-on")).to_have_value("2026-12-10")
                    expect(page.locator("#expense")).to_have_value("", timeout=1200)
                    expect(page.locator("#name")).not_to_have_value("")
                finally:
                    page.locator("#editor .close").click()
                self.assertIsNone(self.data(page))

    def test_permissions_pack_install_and_cancellation_are_explicit(self):
        page = self.voice_page()
        self.open_voice(page, "search")
        page.locator("#voice-language").select_option("hi")
        page.evaluate("testSpeech.availability = 'downloadable'")
        page.locator("#start-listening").click()
        expect(page.locator("#install-language")).to_be_visible()
        self.assertEqual(page.evaluate("testSpeech.starts.concat(testSpeech.installs)"), [])
        page.locator("#install-language").click()
        expect(page.locator("#voice-status")).to_contain_text("Language pack is ready")
        self.assertEqual(page.evaluate("testSpeech.installs"), [{"langs": ["hi-IN"], "processLocally": True}])
        self.assertEqual(page.evaluate("testSpeech.starts"), [])
        page.evaluate("testSpeech.error = 'not-allowed'")
        page.locator("#start-listening").click()
        expect(page.locator("#voice-status")).to_contain_text("Microphone access was blocked")
        self.assertEqual(page.evaluate("testSpeech.starts"), [{"lang": "hi-IN", "local": True}])

        page.evaluate("testSpeech.error = ''")
        page.locator("#start-listening").click()
        expect(page.locator("#voice-status")).to_have_text("Listening…")
        page.locator("#voice .close").click()
        page.wait_for_function("() => testSpeech.aborted === 1")

    def test_closing_dialog_prevents_a_pending_mic_request(self):
        page = self.voice_page()
        self.open_voice(page, "search")
        page.evaluate("testSpeech.availability = 'pending'")
        page.locator("#start-listening").click()
        expect(page.locator("#voice-status")).to_contain_text("Checking")
        page.wait_for_function("() => typeof testSpeech.resolve === 'function'")
        page.locator("#voice .close").evaluate(
            """button => button.addEventListener('click', () => testSpeech.resolve('available'), {once: true})"""
        )
        page.locator("#voice .close").click()
        expect(page.locator("#voice")).to_be_hidden()
        expect(page.locator("#start-listening")).to_be_enabled()
        self.assertEqual(page.evaluate("testSpeech.starts"), [], "Closed dialog must never start microphone")

    def test_hiding_the_page_aborts_capture_and_prevents_a_pending_start(self):
        page = self.voice_page()
        self.open_voice(page, "entry")
        page.locator("#start-listening").click()
        expect(page.locator("#voice-status")).to_have_text("Listening…")
        page.evaluate("""() => {
          Object.defineProperty(document, 'hidden', {configurable: true, value: true});
          document.dispatchEvent(new Event('visibilitychange'));
        }""")
        self.assertEqual(page.evaluate("testSpeech.aborted"), 1)
        expect(page.locator("#start-listening")).to_have_attribute("aria-pressed", "false")

        page.evaluate("""() => {
          delete document.hidden;
          testSpeech.availability = 'pending';
        }""")
        page.locator("#start-listening").click()
        expect(page.locator("#voice-status")).to_contain_text("Checking")
        page.wait_for_function("() => typeof testSpeech.resolve === 'function'")
        page.evaluate("""() => {
          Object.defineProperty(document, 'hidden', {configurable: true, value: true});
          testSpeech.resolve('available');
          document.dispatchEvent(new Event('visibilitychange'));
        }""")
        expect(page.locator("#start-listening")).to_be_enabled()
        self.assertEqual(len(page.evaluate("testSpeech.starts")), 1)

    def test_unsupported_speech_has_an_offline_typed_fallback(self):
        context = self.context()
        context.add_init_script("""
          Object.defineProperty(window, 'SpeechRecognition', {value: undefined});
          Object.defineProperty(window, 'webkitSpeechRecognition', {value: undefined});
        """)
        page = self.page(context)
        context.set_offline(True)
        self.open_voice(page, "entry")
        page.locator("#start-listening").click()
        expect(page.locator("#voice-status")).to_contain_text("recognition is unavailable")
        self.submit_text(page, "Today water filter change")
        expect(page.locator("#name")).to_have_value("water filter change")
        self.save(page)
        self.open_voice(page, "search")
        self.submit_text(page, "water filter change")
        expect(page.locator("#voice-answer .elapsed")).to_have_text("Today")

    def test_native_speech_capability_probe_without_requesting_audio(self):
        page = self.page()
        metadata = page.evaluate("""async () => {
          const Speech = window.SpeechRecognition || window.webkitSpeechRecognition;
          const state = {};
          if (Speech && 'processLocally' in Speech.prototype && typeof Speech.available === 'function') {
            for (const lang of ['en-IN', 'mr-IN', 'hi-IN']) {
              try { state[lang] = await Speech.available({langs: [lang], processLocally: true}); }
              catch (error) { state[lang] = error.name; }
            }
          }
          return {onDevice: state, voices: window.speechSynthesis?.getVoices()
            .filter(voice => voice.localService).map(voice => voice.lang) ?? []};
        }""")
        print(f"\nNative Chromium {self.browser.version} capability probe: {json.dumps(metadata, sort_keys=True)}", flush=True)
        expect(page.locator("#voice-entry")).to_be_visible()


if __name__ == "__main__":
    unittest.main()
