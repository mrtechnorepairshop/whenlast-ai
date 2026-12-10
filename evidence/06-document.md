# WHENLAST AI — Stage 6 of 8 · Documentation evidence

**Date** · 10 December 2026

**Status** · Documentation committed on `stage-6-document` and open for owner review against `main`. Stage 7 and Stage 8 are pending. [Documentation `3292318`](https://github.com/mrtechnorepairshop/whenlast-ai/commit/329231874f4b70c3306fff431256b231c01bc189) · [PR #7](https://github.com/mrtechnorepairshop/whenlast-ai/pull/7)

## Inputs checked

- Verified remote `main` at `c054f18b68365c32a900bc0c5698a5ffbf55c1d5`, the merge of the approved Stage 5 PR. Created the documentation branch from that commit. [PR #6](https://github.com/mrtechnorepairshop/whenlast-ai/pull/6)
- Read `AGENTS.md`, `PLAN.md`, `whenlast.html`, the Playwright suite, the Git history and repository evidence for Stages 1–5. Retrieved PR metadata for #1–#6 and checked the corresponding commits and merges. A separate GitHub review-list query returned an empty list for each of those PRs. The stage approvals and the manual desktop result come from the owner’s project confirmations.
- Checked the paths used by the guide against the app’s controls, labels, locale selection, activity history, voice lifecycle, browser storage, import validation and backup scope. The reviewed HTML is **100,524 bytes**, with SHA-256 `10203340c8d02ee5558fd6b4b53240ac2d0d58b231f9644b6bec083bb439008a`. [App file](../whenlast.html)

## Documentation delivered

| Document | Work completed |
| --- | --- |
| [README.md](../README.md) | Explained the problem, users and use cases, listed the implemented features, and documented setup, voice, accessibility, architecture, offline behavior, storage, recovery and test evidence. |
| [CODEX_EVIDENCE.md](../CODEX_EVIDENCE.md) | Traced each stage to Git commits, PRs and evidence files. Recorded observed tools and decisions, verified fixes, test and timing results, and owner confirmations. Marked unavailable model details and pending stages. |
| [USER_GUIDE.md](../docs/USER_GUIDE.md) | Walked through opening the file, manual and voice entry, lookup, history, language settings, backup and restore. Added a troubleshooting table and verified Marathi and Hindi menu labels. |
| [06-document.md](06-document.md) | Recorded sources, work performed, verification results and limitations. |

## Verification results

| Check | Result |
| --- | --- |
| Regression rerun | **34 passed, 0 failed and 1 skipped** across 35 tests in **67.363 seconds**. Python 3.12.14, Playwright 1.62.0 and Chromium 156.0.8078.79 on Debian 13. The suite served the HTML on loopback and used synthetic data in isolated browser profiles. The direct local-file case was skipped because managed Chromium blocks `file://`. |
| Core and compatibility | The suite exercised editing, history, storage restart and write failures, a backup from the original Stage 3 build, invalid and oversized imports, keyboard focus, layout and the typed offline fallback. It did not report unexpected app requests or uncaught application errors. |
| Voice capability and simulations | The native capability query reported downloadable packs for `en-IN` and `hi-IN`, `mr-IN` unavailable and no local reading voices. Speech events and permission workflows elsewhere in the suite are simulations. The native probe does not use the microphone. |
| Source and document checks | Parsed the inline script and checked 115 messages in three languages, 34 English guide labels, seven translated label rows and voice examples. Checked local Markdown paths and heading anchors and verified referenced project commits and PRs. Compared `AGENTS.md`, the plan, application, tests and previous evidence against the merged baseline. |
| Release verification | The documentation describes the repository HTML as a review candidate. Physical phone download, offline reopen, persistence and backup recovery, and per-language native speech and playback remain unverified. |

The Stage 6 offline test started with 250 records. Over five samples, median DOMContentLoaded time was 152.2 ms and median synchronous filtering to one match was 0.80 ms. The Stage 5 A/B experiment used a broad search that kept 250 or 1,000 visible results. Its own method and results are in the review report. [Stage 5 measurements](05-review.md#before-and-after)

## Commands and Codex capabilities

| Activity | Command or capability used |
| --- | --- |
| Baseline and history | Managed Cloud shell, Git and GitHub connector. Used `git fetch origin main`, `git ls-remote origin refs/heads/main refs/heads/stage-6-document`, `git log`, `git ls-tree` and `git worktree add -b stage-6-document … origin/main`. |
| Review records | Read GitHub metadata for PRs #1–#6. Retrieved review states with `gh api --paginate "repos/mrtechnorepairshop/whenlast-ai/pulls/$pr/reviews" --jq '. | map(.state) | tostring'`. |
| Source and documentation | Inspected implementation and tests using `rg` and `sed`. Wrote Markdown in the checkout, used Python to check Markdown links and headings and validate Git references, and used Node to parse the inline script and compare documented controls with the message dictionary. Ran `git diff --check`, `git diff --exit-code` on the approved files, and `sha256sum whenlast.html`. |
| Browser verification | Ran `python3 -B -u -m unittest discover -s tests -v` with the installed Chromium and Playwright. |
| Delivery | Used `git add`, `git diff --cached --check`, `git commit` and `git push -u origin stage-6-document`. Opened the pull request through the GitHub connector and added its verified link to the evidence. |
| Codex settings | Codex used the managed Cloud workspace, shell, GitHub connector, GitHub CLI, Python, Node and Playwright. Exact model ID, reasoning level and sampling settings were not visible. |

No additional usability interviews, physical-device checks or release publication took place in Stage 6.
