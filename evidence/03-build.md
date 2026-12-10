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
