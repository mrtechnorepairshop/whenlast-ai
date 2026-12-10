# WHENLAST AI — Stage 5 of 8 · Review evidence

**Date** · 10 December 2026

**Baseline** · Reviewed `main` at `a5a5e01253933452364b7c289a103226bddfd08b`, the merge of approved Stage 4 PR #5. Read the project instructions, plan, complete standalone HTML, browser tests and Stage 1–4 evidence. The review branch is `stage-5-review`. [Baseline](https://github.com/mrtechnorepairshop/whenlast-ai/tree/a5a5e01253933452364b7c289a103226bddfd08b)

## Findings by severity

Critical severity means confirmed destructive data loss, unauthorized disclosure, or a complete failure of a required core path. No finding met that classification in this review.

| Severity | Finding and evidence | Disposition |
| --- | --- | --- |
| High | **Microphone lifecycle.** In a browser test with simulated speech, hiding the page while a voice dialog remained open did not abort active recognition on the baseline. | Fixed. Hiding the page invalidates pending recognition and aborts active capture. A hidden page cannot start capture when an availability check resolves. The regression covers both cases. No real audio capture was used for these tests. |
| High | **Phone and direct-file release gate.** Managed Chromium blocked the direct-file test again. Stage 4 recorded an owner-confirmed desktop opening, existing records visible and a working microphone on one device. There is no equivalent Downloads or Files, airplane-mode reopen, storage and JSON round-trip evidence on physical Android or iPhone. | Open verification gap. It blocks a mobile compatibility claim and the current plan's mobile release gate. It is not an observed device failure. |
| Medium | **Uncertain expense drafts.** Tested estimate phrases and a dollar amount could populate an exact INR value on the baseline. Confirmation was still required. | Fixed. Recognized English, Marathi and Hindi estimate phrases and the tested non-INR currency words leave the expense blank. Exact INR input still passes the existing parser and confirmation tests. |
| Medium | **Backup preview could overpromise.** An input below 1 MiB grew over the cap after omitted fields were filled in. The baseline offered a restore preview and would reject the write only at confirmation. | Fixed. Reject the normalized size before showing a preview and keep the save-time check. Existing data is untouched. The storage key, schema and cap remain the same. |
| Medium | **Voice search keyboard focus.** Search left focus on the submit button when it offered choices. Selecting a result removed the focused choice button without placing focus at the answer. | Fixed. Choices receive focus when they appear, and a chosen result receives focus at its heading. The read-aloud button follows in keyboard order. |
| Medium | **Ordinary English question.** “When was the last time I serviced my bike?” returned no date despite a matching saved record. | Fixed. Treat “last time” as question wording. Exact names, ambiguity handling and no-match behavior remain covered. Other phrasing is still limited to the local matching rules. |
| Medium | **Broad filtering cost.** Recreating date, number and name formatters while building cards made a search that retained many results slower in a desktop measurement. | Fixed by reusing locale-specific formatters. The same records, sort order and locale-aware presentation are used. The A/B results are below. |
| Medium | **One active copy.** Source inspection shows that the stale-write check and write are separate browser storage operations. Sequential stale writes are tested. A simultaneous write race has not been reproduced in this review. | Documented the supported one-open-copy workflow. Coordinating concurrent tabs would add complexity outside that workflow. |
| Low | **Single-file maintainability.** Rendering, persistence, voice and locale code share one script and the voice grammar is intentionally small. | The single-file delivery constraint justifies keeping it together. Reused existing validation, date and digit-normalization logic and added targeted tests. There is no new build step. |
| Low | **Content security policy defense in depth.** The shell relies on inline code and styling. Source inspection found text rendering and field whitelisting for user records. Tests used inert markup and unexpected JSON fields. Observed requests were limited to test document loads. | Retained the current policy and single-file packaging. This review did not establish formal security or accessibility conformance. |

## Before and after

| Check | Approved baseline | Review candidate |
| --- | --- | --- |
| Existing browser suite | 29 passed, zero failed and one direct-file case skipped. | **34 passed, zero failed and one direct-file case skipped** (35 cases, 73.837 seconds). |
| Five targeted cases | Failed for hidden-page microphone lifecycle, estimate/currency parsing, normalized backup size, keyboard focus and “last time” search. | All five passed in the full regression run. All five estimate/currency phrase variants were also replayed on the baseline and reproduced the prefilling. |
| Broad search keeping 250 results | Median synchronous update **108.4 ms**. | **20.9 ms**. |
| Broad search keeping 1,000 results | Median synchronous update **196.9 ms**. | **22.7 ms**. |

The performance comparison alternated variant order and used 10 updates per version and record count in the same headless Chromium environment. It measures synchronous input handling and DOM updates. Phone rendering and end-to-end latency were not measured.

## Design, architecture and product value

- The approved Liquid Glass CSS was compared byte for byte. Chromium tests retained 320, 390, 768 and 1440 CSS-pixel layouts in all three interface languages, with keyboard focus, reduced motion and representative palette checks. Physical-device interaction, full composited contrast and assistive-technology behavior remain outside this evidence.
- The app uses a versioned local snapshot, explicit restore confirmation and safe rendering of user-supplied text. The existing suite covers writes, old JSON backups, corrupt data and the opt-in session mode. The core app and the typed voice fallback have no runtime network dependency. Browser speech pack installation remains a separate user action. The app still uses only on-device recognition and local playback voices.
- The practical contribution is a fast “when did I last do this?” lookup with visible elapsed days, multilingual forms and voice-assisted drafting that can run without an account or a hosted service. Web Speech APIs, date tracking and frosted CSS are established techniques. Stage 1 documented existing notes and maintenance tools. There is no new comparative product research, participant evidence or basis for a uniqueness claim. [Stage 1 evidence](01-understand.md)

## Codex capabilities and commands

| Action | Actual command or capability |
| --- | --- |
| Repository review | Used GitHub PR metadata, `git fetch origin main`, `git ls-remote origin refs/heads/main refs/heads/stage-5-review`, Git worktrees and source and Markdown inspection. |
| Browser review | Used Python 3.12.14, Playwright 1.62.0 and Chromium 156.0.8078.79 on Debian 13, with isolated loopback origins and synthetic records. Ran `python3 -B -u -m unittest discover -s tests -v` on both revisions. Used a targeted `unittest` run with `-k keyboard_focus_inside -k last_time_in -k non_inr -k hiding_the_page -k size_cap_after` and replayed the expense fixtures against the baseline HTML in a scratch directory. Used Playwright speech fixtures for permission and lifecycle behavior. |
| Timing and static verification | Used `python3 -B /workspace/work/whenlast-stage5-review/compare-render.py` for the alternating comparison. Used Node to check inline JavaScript syntax and the translation keys, compared the stylesheet with Git, and ran `git diff --check` and `sha256sum whenlast.html`. |
| Codex settings | Used the managed Cloud shell, GitHub connector and local automated Chromium tooling. Exact model version, reasoning effort and sampling settings were not visible. No new usability interviews or user feedback were collected. |

## Release readiness

**Suitable as a review candidate. The planned mobile release remains unverified.** The checked artifact is one self-contained HTML file of **100,524 bytes**. Its review SHA-256 is `10203340c8d02ee5558fd6b4b53240ac2d0d58b231f9644b6bec083bb439008a`. It can be distributed as an attachment without shipping a local server or browser test packages. It was exercised on desktop Chromium over loopback. The managed browser could not exercise direct-file opening. The older desktop report does not cover the exact current candidate or either physical phone. No publication or version tag was created in Stage 5.

Before using the planned mobile claim, verify the exact downloaded file in Android Chrome and iPhone Safari, including a second offline open and a JSON export/restore. If device behavior requires narrowing support, obtain that scope decision before publication. The release stage also needs to verify the published asset and checksum. The repository has a reusable browser suite, and the planned GitHub Actions workflow is still absent from the reviewed `main`.

The native capability probe reported `en-IN` and `hi-IN` as downloadable, `mr-IN` as unavailable, and no local reading voices in this Chromium environment. Actual speech recognition and playback in each language, gesture prompts on the target phones, and native offline voice are unverified. The typed fallback is covered. [Stage 4 device evidence](04-test.md)
