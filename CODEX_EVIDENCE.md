# WHENLAST AI · Codex Evidence Pack

This pack traces all eight stages from problem definition through automation. PRs #1–#8 are merged, the owner published `v1.0.0`, and the Stage 8 workflow and evidence are open for owner review. The published tag resolves to `98a56c9a84a8e6d27c75dc622d12ac543f3a2569`. [Published release](https://github.com/mrtechnorepairshop/whenlast-ai/releases/tag/v1.0.0)

## Stages and Git history

| Stage | Outcome and status | Git commits and review |
| --- | --- | --- |
| 1 · Understand | Framed the problem, first users, existing approaches and questions for future validation. Approved and merged. [Evidence](evidence/01-understand.md) | [Findings `d0c8a2a`](https://github.com/mrtechnorepairshop/whenlast-ai/commit/d0c8a2a851929cb85992c4f5344c7549c68a7d02) · [PR #1](https://github.com/mrtechnorepairshop/whenlast-ai/pull/1) |
| 2 · Plan | Defined a one-file architecture, local data model, workflows and acceptance criteria. Approved and merged. [Evidence](evidence/02-plan.md) | [Initial plan `568c92f`](https://github.com/mrtechnorepairshop/whenlast-ai/commit/568c92f25e186ff729c33d4bb58926d4037ef739) · [Standalone revision `67c2eff`](https://github.com/mrtechnorepairshop/whenlast-ai/commit/67c2efffa41a85a3d033854d2036cb1880ff0f2f) · [Product-focused revision `5418e09`](https://github.com/mrtechnorepairshop/whenlast-ai/commit/5418e0979469ace04e2f794e1342c02464609988) · [PR #2](https://github.com/mrtechnorepairshop/whenlast-ai/pull/2) |
| 3 · Build | Built the standalone dashboard, history, manual recording and storage. Added Liquid Glass styling and optional on-device voice in a separate enhancement. Both approved and merged. [Evidence](evidence/03-build.md) | [Build `7d3f8a4`](https://github.com/mrtechnorepairshop/whenlast-ai/commit/7d3f8a40d0ee4fc226678a30b2b688cf77539df6) · [PR #3](https://github.com/mrtechnorepairshop/whenlast-ai/pull/3) · [Enhancement `f6255b6`](https://github.com/mrtechnorepairshop/whenlast-ai/commit/f6255b6a3d76ccdffdc6062395729ab1536a7f4b) · [PR #4](https://github.com/mrtechnorepairshop/whenlast-ai/pull/4) |
| 4 · Test | Added a repeatable browser suite, manual Cloud Chrome checks and three reproduced fixes. Approved and merged. [Evidence](evidence/04-test.md) | [Tests and fixes `9aad42a`](https://github.com/mrtechnorepairshop/whenlast-ai/commit/9aad42a726cf82217fecb50cdbceda7b3887b3b1) · [PR #5](https://github.com/mrtechnorepairshop/whenlast-ai/pull/5) |
| 5 · Review | Recorded issue severity, fixed confirmed gaps, measured search cost and assessed release readiness. Approved and merged. [Evidence](evidence/05-review.md) | [Review and fixes `13da647`](https://github.com/mrtechnorepairshop/whenlast-ai/commit/13da6478afec72b5a156eea277bf65293ab0c37b) · [PR #6](https://github.com/mrtechnorepairshop/whenlast-ai/pull/6) |
| 6 · Document | Prepared the README, evidence pack and user guide. Verified them against source and reran the existing browser suite. Approved and merged. [Evidence](evidence/06-document.md) | [Documentation `3292318`](https://github.com/mrtechnorepairshop/whenlast-ai/commit/329231874f4b70c3306fff431256b231c01bc189) · [PR #7](https://github.com/mrtechnorepairshop/whenlast-ai/pull/7) |
| 7 · Ship | Packaged the unchanged HTML, guide and release notes. Tested the extracted app. The owner published the release, and the public downloads passed verification. [Evidence](evidence/07-ship.md) | [Package `76d3ed2`](https://github.com/mrtechnorepairshop/whenlast-ai/commit/76d3ed25ae9f0bd87f1564563c87aafeceb9d5e2) · [PR #8](https://github.com/mrtechnorepairshop/whenlast-ai/pull/8) · [Published v1.0.0](https://github.com/mrtechnorepairshop/whenlast-ai/releases/tag/v1.0.0) |
| 8 · Automate | Added a PR and main-branch workflow for source, locale, package and browser verification. The hosted PR run passed. Awaiting owner review. [Evidence](evidence/08-automate.md) | [Automation `7e93dc2`](https://github.com/mrtechnorepairshop/whenlast-ai/commit/7e93dc2fcdba6adcebb93613b4ac88f55da4fe99) · [PR #9](https://github.com/mrtechnorepairshop/whenlast-ai/pull/9) · [CI run](https://github.com/mrtechnorepairshop/whenlast-ai/actions/runs/48556720332) |

The owner confirmed approval at the documented stage gates. GitHub recorded the corresponding merges for PRs #1–#8. Stage 6 recorded that review lists for PRs #1–#6 returned no formal review submissions, so the owner’s stage approvals and GitHub’s merge status are recorded as separate facts.

## Codex use and model information

| Stage | Capabilities and tools supported by the evidence |
| --- | --- |
| 1 | The repository records a comparison of public project READMEs, proposed validation questions and a committed Markdown report. The individual Codex tools and execution settings for that stage were not recorded. [Stage 1 evidence](evidence/01-understand.md) |
| 2 | Codex Cloud workspace and runtime guidance, Git and the GitHub connector for branch and PR verification, shell and Python for documents and links, and Chromium/Playwright for a synthetic storage probe. [Stage 2 evidence](evidence/02-plan.md) |
| 3 | Codex used the shell, Git, Python and Node to implement and check the HTML. Playwright exercised browser behavior, Cloud Browser showed the local preview, and GitHub tools created the review PRs. [Stage 3 evidence](evidence/03-build.md) |
| 4 | Codex built a Python `unittest` and Playwright suite. It exercised isolated profiles, browser clocks, network observation, simulated speech and viewports. Cloud Browser supported manual keyboard and pointer checks. Git and GitHub tools recorded the work. [Stage 4 evidence](evidence/04-test.md) |
| 5 | Codex traced the application and tests, reproduced and retested focused cases in Chromium, and measured baseline and candidate render times. Node checked script syntax, localized messages and CSS integrity. [Stage 5 evidence](evidence/05-review.md) |
| 6 | Codex used Git, GitHub metadata and review-list queries, shell-based source inspection, Markdown editing and link checks. Playwright reran the existing Chromium suite against the documentation baseline. [Stage 6 evidence](evidence/06-document.md) |
| 7 | Codex used Cloud Runtime guidance, Git, GitHub CLI and the connector. Python packaged and checked the assets. Playwright reran the browser suite against the extracted HTML. GitHub CLI and Python verified the later published downloads. [Stage 7 evidence](evidence/07-ship.md) |
| 8 | Codex inspected the Git and GitHub baseline, authored the workflow and validators, ran local tests, and inspected hosted job results through GitHub CLI and the connector. [Stage 8 evidence](evidence/08-automate.md) |

The recorded product is Codex. Exact model IDs, model versions and reasoning-effort levels are unavailable in the recorded evidence for Stages 1–8. Sampling settings are also unverified. Tool and browser versions in the reports describe the verification environment.

## Prompt decisions that shaped the product

The following are summaries of project instructions. The Stage 2 evidence retains its project-related prompt excerpts. Stage 1 evidence records the project brief without a verbatim prompt. [Stage 1 evidence](evidence/01-understand.md) · [Stage 2 prompt excerpts](evidence/02-plan.md#project-excerpts-from-the-user-prompts)

| Instruction | Decision or behavior |
| --- | --- |
| Design an offline-first way to answer when a task was last done. Keep setup and dependencies simple. | Put latest date, elapsed days and history on the dashboard. The initial plan evolved from a server-assisted route to one downloadable HTML file with browser storage and JSON recovery. |
| Build the approved plan, then add Liquid Glass styling and voice-assisted entry and search. | Use native HTML, CSS and JavaScript. Keep the project’s branding and reduced-motion support. Use browser on-device speech only where offered. Drafts require explicit confirmation and answers come from stored records. |
| Test repeatably and distinguish owner observations, simulations and physical-device verification. | Keep synthetic Playwright tests in Git and record manual observations separately. Preserve stored data and old backups. |
| Review issues by severity and verify fixes before assessing release readiness. | Reproduce the specific failures, add focused tests and compare broad-search performance on the same desktop environment. Keep the mobile release verification gate open. |
| Document the product, evidence and operation using verified project records. | Cite the actual code, tests and merged PRs. Mark unknown capabilities and pending stages explicitly. |
| Prepare the first downloadable release, with human approval before publication. | Copy the approved HTML byte for byte. Package the guide and checksums, then verify the owner-published downloads. Keep physical-device claims tied to observed results. |
| Automate validation with standard GitHub-hosted runners. | Check the app, three languages, file opening, backups and package integrity from a read-only PR workflow. Keep versioned publication under owner control. |

Selected project prompt excerpts show the checks that mattered after planning.

- Stage 3 enhancement · “Never save uncertain or unconfirmed information automatically.” The voice entry path opens an editor before anything is saved.
- Stage 4 · “Distinguish simulated tests from real device tests.” The test report records the two sources of evidence separately.
- Stage 5 · “Preserve the approved design, existing functionality and data compatibility.” The comparison covered stylesheet integrity and the original Stage 3 backup.
- Stage 6 · “Verify all documentation against the actual implementation.” The documentation branch cites source, tests and merged history.
- Stage 7 · “Ensure the final release will correspond to the approved main branch.” The published tag and all three attachments match the approved merge.
- Stage 8 · “Automate code validation, regression tests, and release package integrity checks.” The workflow also produces a checked development package.

## Bugs found and fixed

| Stage | Verified corrections |
| --- | --- |
| 3 | Kept the damaged-storage recovery control translated on language change. Corrected a Marathi voice-parser case that left the currency word in the activity name. [Build evidence](evidence/03-build.md) |
| 4 | Showed choices for ambiguous voice searches, allowed expense edits while preserving an existing clock-shifted completion date, and prevented a pending language check from starting the microphone after its dialog closed. [Test evidence](evidence/04-test.md#baseline-failures-and-fixes) |
| 5 | Canceled active and pending microphone work when the page was hidden, left tested estimated or non-INR expenses blank, checked normalized backup size before showing a preview, kept keyboard focus in voice results, and matched the tested “last time” question. Reused locale formatters to reduce broad-search processing time. [Review evidence](evidence/05-review.md#findings-by-severity) |

## Test results and measured performance

| Run | Passed | Failed | Skipped | Evidence |
| --- | ---: | ---: | ---: | --- |
| Stage 4 final Chromium run | 29 | 0 | 1 | [Stage 4 report](evidence/04-test.md#results) |
| Stage 5 final Chromium run | 34 | 0 | 1 | [Stage 5 before and after](evidence/05-review.md#before-and-after) |
| Stage 6 rerun on the merged Stage 5 app | 34 | 0 | 1 | [Stage 6 verification](evidence/06-document.md#verification-results) |
| Stage 7 rerun from the extracted release ZIP | 34 | 0 | 1 | [Stage 7 verification](evidence/07-ship.md#application-verification) |
| Stage 8 managed Cloud run | 34 | 0 | 1 | [Stage 8 checks](evidence/08-automate.md#observed-checks) |
| Stage 8 GitHub-hosted PR run | 35 | 0 | 0 | [Successful workflow](https://github.com/mrtechnorepairshop/whenlast-ai/actions/runs/48556720332) |

Managed Cloud Chromium blocked direct local-file navigation. The Stage 8 GitHub-hosted Linux Chromium run passed the direct offline open, save, reload and JSON restore case. The suite also covers history, old backups, recovery, narrow layouts, the typed fallback and simulated speech.

Stage 5 alternated the baseline and candidate in headless desktop Chromium. Broad searches keeping **250 results** changed from **108.4 ms to 20.9 ms** median. At **1,000 results**, the median changed from **196.9 ms to 22.7 ms**. Each version and record count used 10 updates. These measurements cover synchronous input and DOM update work in that environment. [Performance method and results](evidence/05-review.md#before-and-after)

## Human checks and remaining verification

- The owner reported that a desktop build opened, basic recording worked, previous data was visible and the microphone worked on one device. Its browser version, speaking language and internet state were unspecified. [Owner confirmation](evidence/04-test.md#manual-and-owner-checks)
- Codex’s manual Cloud Chrome check used keyboard navigation, saved a synthetic activity, reloaded its history and found its date through a typed voice query. The browser reported that no local read-aloud voice was available. [Manual browser checks](evidence/04-test.md#manual-and-owner-checks)
- Physical Android and iPhone opening, offline reopening, persistence and backup recovery are still pending. The automated native capability probe reported downloadable English and Hindi packs, Marathi unavailable and no local playback voices in its environment. That probe did not exercise native audio. Per-language recognition and offline speech remain unverified. [Release readiness](evidence/07-ship.md#publication-gate)
- Stage 1’s user research questions and product hypotheses remain proposals for validation. This pack contains no adoption study or uniqueness finding. [Stage 1 findings](evidence/01-understand.md)
