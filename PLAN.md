# WHENLAST AI — Stage 2 of 8 · Development plan

**Status** · Stage 2 approved. The Stage 3 build and design and voice enhancement are in scope. Stage 4 awaits approval.

[Stage 1 findings](evidence/01-understand.md) · [Stage 2 evidence and Codex record](evidence/02-plan.md)

## 1. Product and MVP

WHENLAST answers “When did I last do this?” for one person tracking household or bike upkeep.

- Record a named activity with today's date by default. Pick an earlier date if needed, or save an activity whose date is unknown. Use **Log today** for a repeat.
- Show the last completion date and days elapsed on Home. Open an activity for its history. Edit or delete completions, rename or recategorize an activity, and confirm deletions.
- Search by name and filter by a built-in category. Start with Household, Vehicle, Bills, Health and Other.
- Make an INR expense optional on each completion and a manually chosen next due date optional on each activity. Show due/overdue information on screen.
- Offer Marathi, Hindi and English for the entire interface, including errors, with a language selector and a remembered choice where storage works.
- Keep records on the device and offer JSON backup and restore. The MVP covers personal use. Accounts, sync, notifications, attachments and external AI services remain outside the scope.

## 2. Phone flow

**Download → Open → Add activity.** Save `whenlast.html` from the GitHub Release and open the downloaded file in a supported browser. Use that saved copy for later visits, including offline. The app needs no installation, sign-in, local server or command line.

Home uses one scrolling column with **Add activity**, search, category filter and activity cards. Each card shows the last date, days elapsed and **Log today**. The detail view holds history and edit/delete controls. The form shows name and date first. Expense and due date stay under optional fields. Settings shows language, **Back up JSON** and **Restore JSON**. Use large touch targets, visible labels and status text, and check that Marathi and Hindi fit on a 320 CSS-pixel screen. Native CSS gives cards, dialogs, buttons and floating navigation a frosted glass treatment with readable contrast and reduced motion.

The dashboard has **Voice entry** and **Voice search** controls. Both open a form where users can choose the speaking language and use a microphone or type. Entry turns supported phrases into an editable draft and requires **Save**. Clear unsupported or conflicting values for review. Search shows dates and elapsed days from matching saved activities. If several match, the user chooses one. Local speech synthesis can read a result at the user's request.

## 3. Technical plan and storage decision

**Preferred candidate, pending the phone check.** One HTML file with embedded CSS, plain JavaScript and three translation dictionaries can load directly without a connection or build step. Use the release asset itself as the offline copy. Use no service workers, runtime libraries, remote assets, hosted services or paid dependencies. The earlier local-server proposal adds setup for every phone user and is dropped.

A browser can deny `localStorage` to local files or give different files, opening methods or browser profiles different storage. Browser settings and data clearing can also remove access. The desktop storage probe and published browser limits are recorded in the evidence. Desktop results do not verify the phone file-opening flow. Verify the actual saved-file route, including any OS file preview, on Android Chrome and iPhone Safari before committing to mobile delivery. [MDN localStorage](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage#description)

- **Ordinary use.** Probe read/write access with a temporary key. When available, keep one versioned JSON document in `localStorage`. Use the same saved HTML file and browser profile. Show a backup hint even when storage works. Tell users to export before replacing, moving or redownloading the HTML.
- **If browser storage is unavailable.** If the browser can run the file and both JSON operations pass on that device, offer explicit **Use with JSON backup**. Keep records in memory for that session and show a persistent message to download a backup after changes and restore it next time. Do not describe edits as saved to the device in this mode. A file preview that cannot run the page or complete the JSON flow is unsupported. If only this manual mode works on a target phone, or a phone cannot open the file at all, get an owner decision before claiming support or changing delivery.
- **Safe writes.** Validate the full snapshot before replacing one storage key. Confirm success only after the write completes. Preserve existing data and leave the pending form available on write failure. Flag a damaged snapshot and offer restore without silently overwriting it. Support one open copy at a time. If the stored snapshot has changed since it was read, stop the write and ask the user to reopen the current copy.
- **Backup and restore.** Download readable JSON with the same versioned schema. Check file size before reading, cap the document and backup at 1 MiB, and validate version, fields, dates, unique IDs and optional values. Show incoming activity and history counts, offer a current backup and confirm replacement. Invalid, canceled or failed restores preserve current data.

The JSON document contains `format`, `schemaVersion`, `locale` and `activities[]`. Each activity has a stable ID, name, category, optional `nextDueOn` and a list of completions. Each completion has an ID, a `completedOn` date and optional `expensePaise` as integer paise. Store dates as `YYYY-MM-DD`. Derive the latest date and elapsed days from the history and the device's current local calendar day. Reject invalid or future dates for new completions. Preserve stored dates if the device clock changes and show a short notice for a completion that now appears in the future. Derive display dates, currency and labels from the selected language.

Voice recognition is optional and uses the browser's on-device Web Speech API when available. Browser language packs can require an explicit download and internet access. Offer typing if the browser, language pack or permission is unavailable. Optional speech synthesis uses only voices identified by the browser as local. The app makes no direct API requests for voice and does not store audio or transcripts. The core flow and local text parsing have no network dependency. Verify microphone behavior and offline recognition for each claimed browser and language separately.

## 4. Development workflow

1. **Verify the delivery path.** On available Android and iPhone devices, open a minimal local-file probe from Downloads or Files. Verify JavaScript, write/reopen, offline use and JSON download/import. Record the opening steps and outcomes. Raise unexpected phone support limits before committing to a release path.
2. **Build the core flow.** Add Home, recording, latest date, history and browser storage. Verify that a saved and backdated entry survives reopening on a supported path.
3. **Complete the MVP.** Add edit/delete, search/categories, three languages, optional expense and due date, and backup/restore. Exercise failed writes and invalid restores.
4. **Verify and release.** Test the downloadable candidate on desktop and target phones. Record observed results and fix core-flow, data-loss and backup defects. Verify the download and publish the approved GitHub Release.

## 5. Acceptance checks

| Area | Pass condition |
| --- | --- |
| Core flow | Log today and backdate another entry. Reopen and find the latest date and elapsed days. Editing/deleting the latest record updates the summary. Deleting the last record leaves an activity with no date. Test month/year boundaries and leap day. |
| Search and language | Find Marathi, Hindi and English activity names. Combine search and category filters. Switch each interface language and check labels, errors, date display and mobile wrapping. Use optional expense and due date with and without a value. |
| Data safety | Export JSON and restore into a clean profile. Compare records, amounts, dates and language. A canceled, corrupt, oversized or unknown-version import leaves existing data usable. Verify the blocked/full-storage state and the manual mode's backup prompt. |
| Voice and design | Verify the draft stays unsaved until confirmation, ambiguous input stays editable, results come from stored records, and unavailable recognition leaves typing usable. Check reduced motion, focus, contrast and narrow layouts. Record native microphone and playback results separately from simulations. |
| Real-phone release gate | From GitHub Downloads or Files, open the actual candidate in Android Chrome and iPhone Safari. Enable airplane mode, close and reopen the saved HTML, log and correct a record, close/reopen again, and confirm what persisted. Export and restore JSON using the device's normal file controls. Record exact steps, OS/browser versions and outcomes. Mark unavailable devices untested. |
| Runnable and private | Download the published asset into a fresh location and follow the release notes. Confirm no runtime network requests and no additional project cost. Verify export from the previous version and import into the new version. |

Stage 1 proposed that 4 of 5 pilot participants can log within 20 seconds and 4 of 5 can retrieve the latest date within 10 seconds without coaching. Report actual counts and times when measured. These are targets.

## 6. Privacy and security

Store records locally and make no runtime network requests from the app. Use no tracking, accounts or external assets. On explicit request, the browser may download a local speech language pack. Render activity names as text and validate imported JSON before use. Use synthetic records in tests and the Evidence Pack. Explain that browser data may be cleared and that exported JSON can be read by anyone with access to the file. Put delete and replacement restore behind clear confirmations.

## 7. Release

Attach `whenlast.html` and its SHA-256 checksum to a public, versioned GitHub Release such as `v0.1.0`. Provide short open, back up, restore and update instructions in the release notes, with the exact devices and browser routes verified. Internet is needed to download the file. The saved copy runs offline on supported paths. For updates, back up in the old copy, open the new one, then restore if the browser data is empty. Keep the backup until the restored data is checked.

## 8. GitHub Actions

Use one small CI workflow for PRs and pushes to `main`. Check the standalone file in desktop Chromium via `file://`, exercise a save and backup/restore with synthetic data, and check that each language has the same translation keys. Keep it read-only and make its checked HTML available as an artifact. Desktop automation supplements the physical phone checks.

For an approved version tag on `main`, rerun checks and attach the checked HTML and checksum to a draft release. Give only the release job `contents: write`. The maintainer verifies the downloaded asset and publishes the draft after review. GitHub serves the download. The app itself has no deployment.
