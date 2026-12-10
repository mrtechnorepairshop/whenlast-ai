# WHENLAST AI — Stage 4 of 8 · Test report

**Date** · 10 December 2026

**Scope** · Tested the approved Stage 3 build and Liquid Glass and voice enhancement. Verified remote `main` at `73b9961c010b8f1788c4d039ec5346fba34e62ed`, which includes PR #3 and the merge of PR #4. Read `AGENTS.md`, `PLAN.md` and the Stage 1–3 evidence before branching. Stage 5 awaits approval. [Approved baseline](https://github.com/mrtechnorepairshop/whenlast-ai/tree/73b9961c010b8f1788c4d039ec5346fba34e62ed)

## Results

**Final run** · 30 automated cases in 65.527 seconds. **29 passed, zero failed and one skipped.** The three reproduced product failures are listed below.

The reusable [browser suite](../tests) uses Python `unittest`, Playwright 1.62.0 and Chromium 156.0.8078.79 on Debian 13. Test data is synthetic. Tests run with separate browser profiles and a loopback server serving the exact HTML file. The direct-file test is separate. Headed Cloud Chrome was used for manual browser interaction. The owner’s results are recorded separately below.

## Passed checks

| Area | Checks and observed outcome |
| --- | --- |
| Core activities | Added a new activity, set an unknown date, edited the activity and completion, canceled and confirmed deletion, and reopened the record. Last date and elapsed days followed history edits. Checked date arithmetic across leap day, a year boundary and a daylight saving change. |
| Repeat, filters and inputs | Quick logging was disabled after today's completion. An intentional second completion on the same day had its own ID. Search found English, Marathi and Hindi names and combined with the category filter. Past, current, future and cleared due dates were exercised. Empty names, new future completion dates and invalid expenses were rejected. Zero and a Devanagari amount were accepted. |
| Voice parsing, confirmation and search | Tested English, Marathi and Hindi text fixtures with relative dates, complete dates and INR digits or words. Ambiguous Hindi dates, multiple dates or amounts and invalid values left the affected fields blank. A simulated recognition transcript stayed unsaved until the editable draft was confirmed. A draft could extend a saved activity without creating a duplicate. Questions in all three languages returned dates from stored history. No match produced no date. Multiple matches offered a choice. |
| Voice permissions and playback | Simulated browser recognition, pack availability/download, permission denial, stopping on close and unavailable recognition. Checked that opening the dialog did not start recognition and that a finished availability check could not start it after close. Verified typed entry/search with the loaded page offline and no speech API. Simulated TTS selected a local voice and excluded a remote voice. |
| Persistence and backup | Closed and relaunched a real Chromium process with the same temporary browser profile and recovered the same snapshot. Tested JSON export, preview, cancellation and restore. An original Stage 3 snapshot opened without rewriting its bytes. A real JSON backup exported by the original app restored to the same snapshot in a fresh profile. |
| Failures and import safety | Exercised malformed, oversized, wrong-format/version/language, invalid field and duplicate-ID backups. Simulated quota and storage denial. Confirmed failed writes and stale tabs preserved prior bytes, a failed restore kept its preview, a damaged snapshot could be downloaded unchanged, and explicitly opted-in session data could be recovered from JSON. |
| Input safety, privacy and network | Verified inert HTML-like names entered in the editor or imported appeared literally with no injected elements. An import with unrecognized fields and prototype-shaped metadata produced only the allowed data fields. Observed no unexpected app requests and no uncaught application JavaScript errors in the final browser suite. Browser-managed pack downloads and native audio transfers were outside this measurement. No native microphone permission was granted in the Cloud test. |
| Liquid Glass, localization and accessibility | Retained the approved CSS byte for byte. Browser assertions passed at 320, 390, 768 and 1440 CSS pixels in English, Marathi and Hindi. Reviewed rendered images at 390, 768 and 1440 pixels. Verified one, two and three card columns, language persistence, accessible control labels, keyboard focus and return on Escape, backdrops and reduced motion. Representative text, focus and control color pairs met their contrast thresholds. |
| Offline workflow and performance | After the page loaded, disabled network access and verified recording, searching and JSON download. The performance sample used 250 synthetic records across five loads and five filters. Median loopback DOMContentLoaded was 123.9 ms and median synchronous filtering was 0.90 ms. These are desktop test-environment samples. |

## Baseline failures and fixes

The three targeted cases failed on the approved baseline and passed after the changes in `whenlast.html`.

| Reproduction on approved baseline | Actual failure | Fix |
| --- | --- | --- |
| Ask “When did I last service my bike?” with both “Bike service” and “Red bike service” saved. | The search selected the shorter name without asking which activity the user meant. | Return all matches for an ambiguous question. An exact activity name still goes directly to that record. |
| Import a completion ahead of the device date, then edit only its expense. | The editor rejected the existing completion date and blocked the expense change. | Accept the original saved date when it is unchanged. A newly entered or changed future completion date still fails validation. |
| Close the voice dialog while its asynchronous language availability check is pending. | A simulated availability response could call the microphone start method before the dialog's deferred close handler ran. | Require both an open dialog and the current request before starting or processing speech. |

The first full candidate run also exposed a test harness error. The fixed clock hid native navigation timing from the performance case. The performance case now uses the real browser clock.

## Manual and owner checks

| Source | Results and limits |
| --- | --- |
| Codex manual check in headed Cloud Chrome | Reached Add activity by Tab and opened it by Enter. Focus landed on Activity name. Saving an empty name kept the editor open and showed the validation message. Saved a synthetic activity, opened its history with Enter and verified the date and elapsed label. Reloaded and saw the saved activity again. Opened Voice search and entered a typed question about it. The displayed answer matched the stored date. Read answer aloud showed that no local voice was available for the selected language. |
| Project owner’s desktop confirmation | The owner reported that the app opened, basic recording worked, previous data was visible and the microphone worked on their device. Browser, operating system, languages and online/offline state were not specified. This is a device-specific report, with no independent replay by Codex. |

## Skipped and unverified

- The managed Chromium instance returned `ERR_BLOCKED_BY_ADMINISTRATOR` for the direct `file://` test. The offline check of an already loaded page cannot establish direct-file offline reopening. A WebKit availability check found no installed Playwright browser and the candidate binary URL returned HTTP 403. The automated suite used Chromium.
- The native Chromium capability query reported `downloadable` for `en-IN` and `hi-IN`, `unavailable` for `mr-IN`, and no local playback voices. Native capture in each language, native permission denial, real TTS playback, and native offline recognition remain unverified beyond the owner's general microphone report.
- No physical Android Chrome, iPhone Safari or tablet was available for the Downloads or Files, airplane-mode reopen and backup round-trip checks. Narrow desktop Chromium emulation does not establish physical-device support. Full assistive-technology coverage, formal accessibility conformance and a user pilot remain unverified.

## Commands and Codex capabilities

| Action | Command or capability used |
| --- | --- |
| Verify input | Used GitHub PR metadata, `git fetch origin main`, `git ls-remote origin refs/heads/main refs/heads/stage-4-test` and `git show origin/main:<path>`. Created an isolated worktree for `stage-4-test`. |
| Reproduce baseline failures | Ran `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p 'test_core.py' -k clock_shifted -v` and `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p 'test_voice.py' -k pending -k guess -v` against the approved HTML. |
| Regression suite | `python3 -B -u -m unittest discover -s tests -v`. The test harness uses the installed Chromium by default and can use a Playwright Chromium download or a specified browser executable. |
| Browser and design checks | Used Playwright locators, isolated profiles, clocks, request monitoring, synthetic speech events and viewport checks. Used Cloud Browser keyboard and pointer interaction for the manual checks and reviewed temporary Playwright screenshots. The manual copy came from `python3 -m http.server 3002 --bind 127.0.0.1 --directory /workspace/work/whenlast-stage4-manual` and matched the app bytes via `curl` and `cmp`. |
| Static checks | Used a Node script to parse inline JavaScript, check all 115 translation keys and placeholders, verify unique static IDs and compare CSS against the approved revision. Used `git diff --check` before review. |
| Codex settings | Used the managed Cloud workspace, shell, GitHub connector, browser interface and local tooling. Exact model version, reasoning effort and sampling settings were not visible. |

The tests add no application runtime packages or paid services.
