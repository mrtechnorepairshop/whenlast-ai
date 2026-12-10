# WHENLAST AI — Stage 3 of 8 · Build evidence

**Date** · 10 December 2026

## Approved input

Verified GitHub `main` at `d8269acc9296b112d8257166055d705d0251af0d`, the merge of approved PR #2. Read `AGENTS.md`, `PLAN.md`, and both evidence entries from that revision before creating `stage-3-build`. Stage 3 was explicitly approved. [Approved baseline](https://github.com/mrtechnorepairshop/whenlast-ai/tree/d8269acc9296b112d8257166055d705d0251af0d)

## What was built

- One [HTML application](../whenlast.html) bundles CSS, JavaScript and 81 message keys in English, Marathi and Hindi. It uses system fonts and native dialogs and date controls. Browser pickers and download prompts use their own browser or system language.
- The dashboard supports adding, searching and filtering activities, logging today, and reading the latest completion and history. A date can be unknown. Activities and entries can be edited or deleted. Expenses are optional integer paise, and a due date is optional per activity. Elapsed days use the local calendar date and are recalculated on day change. Already-recorded dates ahead of the device clock are kept and shown with a notice.
- The app probes browser storage with a temporary key and writes validated snapshots to one key. It checks for changed storage before a write and leaves form data in place on failure. The expected usage is one open copy. If browser storage is blocked, users can explicitly switch to a session that requires JSON backup. Damaged saved data can be downloaded for recovery.
- Restore validates the format, schema version, dates, IDs, category, locale, amounts and 1 MiB size limit. It previews record counts and asks for confirmation. Failed or canceled writes leave existing data intact. Imported text is rendered as text and the document's content security policy blocks connections and external resources.
- The README explains opening the downloadable file and moving data. The private preview serves the same HTML bytes from loopback for review.

## Prototype and preliminary results

Headless Chromium `156.0.8078.79` on Debian 13 was driven through Playwright. The prototype and application checks used synthetic records and scratch scripts outside the repository. Only the preview and desktop checks used a loopback server.

| Check | Observed result |
| --- | --- |
| Minimal prototype | Managed Chromium blocked `file://` navigation with `ERR_BLOCKED_BY_ADMINISTRATOR`. After moving the independent loopback check to a fresh tab, the prototype executed its inline script, wrote a sentinel and found it after closing and reopening the tab. |
| Standalone browser opening | The final HTML file also returned `ERR_BLOCKED_BY_ADMINISTRATOR` on direct navigation in this managed Chromium. Direct local-file execution, storage and JSON handling remain unverified. |
| Core activity flow | Passed creation, unknown dates, backdating, one-click repeat, persistence after closing/reopening on loopback, history, edits, canceled deletion, confirmed deletion, name search across three scripts and category filtering. |
| Dates and amounts | Passed future date rejection in the form, leap-day import, year boundary and daylight saving calculations. Past and current due labels, Devanagari expense input and a zero expense were checked. An imported date ahead of the device clock stayed in the record and displayed a notice. |
| Backup and data safety | Downloaded and inspected actual JSON in Chromium. Passed clean-profile restore, cancel, malformed/oversized/unknown-version rejection, duplicate ID and invalid field rejection. A simulated quota error preserved the old snapshot and pending edit or restore. A stale open copy could not overwrite a newer snapshot. |
| Storage alternatives | Passed blocked-storage opt-in, session-only editing and JSON round trip, corrupt-data recovery download, and replacement with a valid backup. Corrected the recovery button's language update during review and verified it in Marathi. |
| Layout and network | Checked desktop rendering and 320 CSS-pixel emulation in all three languages. Verified form focus and recording after the loaded page went offline. The final Playwright run observed 13 document requests, no additional app requests and no uncaught page errors. Tested that markup in an imported name renders as text. |
| Physical devices and user feedback | Android Chrome and iPhone Safari were unavailable for physical checks. There were no participant sessions or user feedback. Narrow-screen emulation is layout evidence only. |
| Shared preview | The loopback copy matched the candidate byte for byte and loaded in shared Cloud Chrome. It is a private preview for this workspace. |

## Commands and Codex usage

| Action | Command or capability actually used |
| --- | --- |
| Verify and branch | `git ls-remote origin refs/heads/main refs/heads/stage-3-build`, `git fetch origin main`, `git show origin/main:<path>`, `git worktree add -b stage-3-build … origin/main`, and GitHub PR metadata for the approved merge. |
| Prototype and browser checks | `python3 prototype.py` and `python3 -u check-app.py` in the scratch directory. The scripts used Playwright and loopback HTTP. Direct opening of the candidate was also tried separately with Playwright navigation to its local file URI. |
| Static checks | Extracted the inline script and ran `node --check`. A Node check parsed the script again and verified all 81 message keys, translated placeholders and static label references. Used `git diff --check` to check the changes. |
| Preview | `python3 -m http.server 3000 --bind 127.0.0.1 --directory preview` in the scratch directory. Compared the served bytes with the checkout using `curl` and `cmp`. Retained the preview tab using Codex Cloud Browser. |
| Review | Git staged and committed the build on `stage-3-build` and pushed the branch. The GitHub connector created the PR targeting `main`. |
| Codex settings | Used the managed Cloud workspace, shell, Python, Node, Playwright, Cloud Browser and GitHub tools. Exact model ID, reasoning effort, sampling settings and generation limits were not visible. |

The physical phone and direct-file checks remain open. Stage 4 awaits approval.

## Stage 3 design and voice enhancement

**Baseline** · Verified `main` at `ee375ee4d0d8ee03ea8a0e073a0b25329e47f893`. Stage 3 PR #3 was merged. Created the separate `stage-3-glass-voice` branch for the requested enhancement.

### Decisions

- The standalone file uses original branding, native gradients and light reflections on frosted surfaces, a floating header, and short interactions that honor reduced motion. Form control outlines were strengthened after checking the redesigned palette. There are no external visual resources.
- **Voice entry** and **Voice search** accept typed text even when device speech is unavailable. The speaking language is selectable independently of the interface. The app asks the browser to start microphone capture only after **Start listening** and an on-device availability check. Recognition requires `processLocally` and an available browser language pack. Pack installation is a separate action and may require internet access. Playback uses voices flagged as local by the browser. The app includes no speech provider integration, audio recording storage, or transcript history. [MDN Web Speech API guide](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API/Using_the_Web_Speech_API) · [MDN local speech voices](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisVoice/localService)
- A rules-based draft recognizes common dates and INR amounts in English, Marathi and Hindi. Fixtures included the Marathi bike-service example with digits and separate examples with number words. Conflicting dates or amounts stay blank. Hindi `कल` is ambiguous without additional context. Users can edit the draft, choose a saved activity or create a new one, and commit only with **Save**. The app keeps the original storage key and schema version.
- Voice questions match the names of stored activities, with a small set of equivalent terms for common tasks. The latest date and days elapsed come from the matched activity history. Multiple matches require a selection and an unmatched question shows no date or invented record.

### Observed enhancement checks

| Area | Result |
| --- | --- |
| Native capability probe | Chromium `156.0.8078.79` on Debian 13 exposed recognition, `processLocally`, `available()` and `install()` over loopback. The on-device query returned `unavailable` for `mr-IN` and `downloadable` for `hi-IN` and `en-IN`. The voice list had no local playback voices in this probe. No pack was installed and no native speech recognition or native playback result was observed. Results are specific to this environment. |
| Voice simulation and typed fallback | Playwright supplied synthetic recognition transcripts and simulated permission denial, availability and language-pack responses. Checked a Marathi spoken transcript with a confirmed, edited date and amount, English and Hindi draft parsing, cancellation, adding to an existing activity, ambiguity, no-match, latest date and days elapsed, and selection of a local voice for readout. Also checked entry through the typed fallback with the loaded page offline and the speech API absent. |
| Core regression and backup | Reran the original core, date, localization, storage failure and JSON checks. A snapshot made by the original Stage 3 app loaded without rewriting its bytes. A real JSON file downloaded from the original app restored to the same snapshot in a fresh profile. |
| Layout, contrast and network | Reviewed desktop and 320 CSS-pixel screenshots. Checked form focus, overflow and reduced-motion behavior in Chromium emulation. Calculated contrast for representative palette pairs, including muted text (5.45:1), primary button text (5.02:1) and control borders (3.58:1). The core regression received 13 document requests with no extra app requests. The voice simulation had no extra app requests or uncaught page errors. These checks are preliminary rather than a full accessibility audit. |
| Corrections during testing | The first Marathi fixture left a currency suffix in the draft name. Grouped currency alternatives so the full expense clause is removed, then reran the three-language fixtures. Scoped a regression locator to the existing language selector after adding a second language control. |
| Preview and device limits | The updated preview matched the edited file byte for byte and opened in shared Cloud Chrome. Physical Android/iPhone, direct-file voice availability and offline native speech remain unverified. There were no user sessions or feedback. |

For these checks, Codex used the shell, Node, Git, Playwright, Chromium, the shared Cloud Browser and the GitHub connector. Ran `python3 -u check-regression.py`, `python3 -u check-voice.py` and `python3 -u check-compat.py` in the scratch workspace. A Node script syntax-checked the inline code and verified 115 three-language keys, matching placeholders, unique static IDs and embedded resources. Used `git diff --check` and served the preview on a loopback-only port. Exact model version and reasoning/sampling settings remain unobserved.

Stage 4 awaits approval.
