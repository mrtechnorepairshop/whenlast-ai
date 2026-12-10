# WHENLAST AI

WHENLAST helps you answer **“When did I last do this?”**. Tasks such as servicing a bike or replacing a water filter can be months apart. Their dates can be hard to find in receipts, messages or notes. WHENLAST puts the latest completion date, the days elapsed and earlier entries together.

The first audience is people who track household upkeep or arrange their own bike servicing. Example activities include replacing a filter or gas cylinder, getting an AC serviced, and checking when a recurring bill was last paid. One person manages their records on their own device.

[Release notes](RELEASE_NOTES.md) · [User guide](docs/USER_GUIDE.md) · [Codex Evidence Pack](CODEX_EVIDENCE.md) · [Development plan](PLAN.md)

## What you can do

- Add an activity with today’s date, choose a past date, or leave its date unknown. Use **Log today** to record a repeat from its card.
- Look up the latest date and days elapsed by name and category. Open **View history** to add, edit or delete individual completions.
- Enter an optional INR expense on a completion and an optional next due date on an activity. The card shows whether the due date is today or has passed.
- Use **Voice entry** to turn a short spoken or typed sentence into an editable draft. Use **Voice search** to look up a stored date by asking a supported question or giving the activity’s name.
- Switch the interface between English, Marathi and Hindi in **Settings**. The speaking language can be chosen separately.
- Save to browser storage when available and export or restore a JSON backup.

The Liquid Glass interface uses native CSS for frosted cards, soft gradients, translucent dialogs and floating navigation. It adapts the card layout to the window width and supports visible keyboard focus and reduced motion. The tested widths and browser are listed below.

## Download and open

1. Under **Assets** on GitHub, download **whenlast.html** or **whenlast-v1.0.0.zip**. The ZIP also includes the guide and release notes. [GitHub Release v1.0.0](https://github.com/mrtechnorepairshop/whenlast-ai/releases/tag/v1.0.0)
2. If you chose the ZIP, extract it first. Open **whenlast.html** in a desktop browser that allows local HTML files and JavaScript.
3. Select **Add activity**, enter a name such as **Bike service**, choose the date and category, then select **Save**.
4. Find it with **Search activities** or the category filter. Use **View history** to see or edit past completions.

Use one open copy at a time and return to the same file and browser profile. The app needs internet access for the download and uses local browser features to run. There is no installation, account, paid service or API key. **SHA256SUMS.txt** lists SHA-256 values for the HTML and ZIP. [Release notes](RELEASE_NOTES.md) · [Package verification](evidence/07-ship.md#package-verification)

## Voice entry and search

Choose **Voice entry** or the microphone beside the search field. Select a speaking language, then choose **Start listening** or type in **Speak or type**.

- For entry, try “Today I serviced my bike and spent 800 rupees.” Choose **Review draft** and check the name, date and amount. Choose **Save** when the draft is correct.
- For search, try “When did I last service my bike?” The app matches saved activity names and shows the date and days elapsed from history. Choose an activity if several match. **Read answer aloud** requires a local reading voice for the interface language.

Recognition depends on the browser’s on-device Web Speech support, the selected language, its language pack and microphone permission. A browser-provided pack, where available, may need internet access to download. Type when recognition is unavailable. When read-aloud is unavailable, the answer is still shown on screen. The app uses local rules for draft fields and activity matching. [Voice instructions](docs/USER_GUIDE.md#use-voice-or-type-a-sentence) · [Voice verification](evidence/05-review.md#release-readiness)

## Offline use and privacy

The HTML contains the interface, translations, rules and data handling. Browser recording, searching and JSON export were exercised after network access was disabled on a loaded page. Direct opening from a downloaded file, reopening offline and keeping storage across sessions depend on the browser and operating system.

The app stores activity records in the current browser profile where storage is available. It uses the microphone only after **Start listening** and a capability check, and cancels recognition when the voice dialog closes or the page is hidden. Only the activity fields you confirm with **Save** enter app storage. Raw audio and transcript history are outside that snapshot. [Offline and privacy checks](evidence/04-test.md#passed-checks)

## Back up and recover

- Select **Settings → Back up JSON** before moving or replacing the HTML, clearing browser data or changing devices. Keep the backup somewhere you control. Its contents are readable.
- Select **Settings → Restore JSON**, choose a file and review the incoming activity and entry counts. **Replace with backup** replaces the current records and language setting. Back up the current records before confirming.
- If the browser blocks storage, **Use with JSON backup** keeps records for that session. Export them before closing, then restore the latest file next time. Damaged storage can be downloaded from Settings before you restore a valid backup. [Backup and recovery steps](docs/USER_GUIDE.md#back-up-restore-or-move-your-records)

## Technical architecture

| Component | Implementation |
| --- | --- |
| Interface | Semantic HTML, native dialogs, CSS grids, focus styling and motion preferences. English, Marathi and Hindi messages are embedded in the file. |
| Activity logic | Plain JavaScript. Completion dates use `YYYY-MM-DD`. Days elapsed use the current local calendar date. Expenses are stored as integer paise and displayed as INR. |
| Persistence | One versioned JSON snapshot in `localStorage` under `whenlast:data`. Snapshot and backup checks include schema version, unique IDs, field validation and a 1 MiB limit. JSON import normalizes the data before the preview. |
| Voice | Browser on-device recognition and optional local synthesis. The same deterministic rules process spoken transcripts and typed text. Answers use saved records. |

## Verification and known limitations

The Stage 7 regression run on the HTML extracted from the release ZIP recorded **34 passed, 0 failed and 1 skipped** across 35 desktop Chromium cases. It covered core recording and history, backup compatibility, storage failures, typed input, simulated speech events and responsive layouts at 320, 390, 768 and 1440 CSS pixels. The managed browser blocked the direct `file://` test. The project owner separately confirmed desktop opening, basic recording, visibility of existing records and a working microphone on one device. [Stage 4 manual checks](evidence/04-test.md#manual-and-owner-checks) · [Stage 7 results and release readiness](evidence/07-ship.md)

- Physical Android and iPhone download, offline reopening, persistence and backup recovery remain unverified. Desktop viewport emulation measures the layout.
- Native recognition and read-aloud availability vary. An on-device capability query on the test Chromium reported downloadable English and Hindi voice recognition packs, Marathi unavailable, and no local read-aloud voices. Native speech in every language and offline speech remain unverified.
- The app is for one browser profile at a time. Moving the file or clearing browser data can make prior records inaccessible without JSON recovery.

### Run the browser tests

Use Python and Playwright in a repository checkout for development testing.

```sh
python3 -m pip install playwright==1.62.0
python3 -m playwright install chromium
python3 -B -m unittest discover -s tests -v
```

The suite uses a system Chromium if one is available. Set `WHENLAST_CHROMIUM` to choose another executable. Backup compatibility testing uses Git history from the original Stage 3 build. [Browser tests](tests) · [Documentation verification](evidence/06-document.md)

GitHub Actions runs these checks on pull requests to `main` and pushes to `main`. A successful run provides the checked HTML, ZIP and checksums for three days. [Automation evidence](evidence/08-automate.md)
