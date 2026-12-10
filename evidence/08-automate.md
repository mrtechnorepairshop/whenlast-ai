# WHENLAST AI — Stage 8 of 8 · Automation evidence

**Date** · 10 December 2026

**Review** · `stage-8-automate` targets `main` in PR #9. [PR #9](https://github.com/mrtechnorepairshop/whenlast-ai/pull/9) · [Initial automation commit](https://github.com/mrtechnorepairshop/whenlast-ai/commit/7e93dc2fcdba6adcebb93613b4ac88f55da4fe99)

## Published release and starting point

GitHub reported `v1.0.0` published with the three expected attachments. The tag resolved to the approved merge of PR #8, `98a56c9a84a8e6d27c75dc622d12ac543f3a2569`. Both downloads passed their SHA-256 checks under the original filenames. The ZIP integrity check passed, and every attachment and every ZIP member matched that commit. The HTML, published tag, and release assets were preserved. [Stage 7 publication verification](07-ship.md#published-release-verification)

Before editing, `git ls-tree -r --name-only origin/main -- .github` and `gh workflow list --all` returned no workflow entries. Reviewed the approved plan, project instructions, existing browser suite and earlier evidence. Reused the existing Playwright suite and the standalone packaging format. [Approved plan](../PLAN.md#8-github-actions)

## Automation decisions

- One read-only workflow runs on PRs to `main` and pushes to `main`. It uses standard GitHub-hosted `ubuntu-24.04` on the public repository. Superseded runs are canceled and the job has a 12-minute limit. The checked artifact is kept for three days. Action revisions are pinned to verified commits of the official GitHub actions.
- Node checks embedded JavaScript syntax, the three translations per message, interpolation placeholders and referenced message keys. Python verifies the preserved `v1.0.0` tag and package against approved source bytes, then creates and verifies a package of this checkout. The workflow uploads that development artifact with read-only repository permissions. Versioned publication remains with the maintainer.
- The browser suite covers recording, history, search, localization, persistence, previous backups and storage failures. Voice recognition and permission tests use fixtures, and the offline typed fallback uses stored data. The hosted run requires direct local-file opening with networking disabled, a saved entry surviving reload and a JSON round-trip into a clean offline browser context. Git history supplies the original Stage 3 HTML for the backup test. [Workflow](../.github/workflows/verify.yml) · [Tests](../tests)

## Observed checks

| Environment and check | Result |
| --- | --- |
| Managed Cloud static checks | Inline JavaScript and 115 three-language message entries passed. The original ZIP and candidate ZIP each passed both checksum and member comparisons. |
| Managed Cloud rejection checks | A scratch copy with a deleted translation was rejected. A scratch copy with an extra byte in the preserved ZIP was also rejected. |
| Managed Cloud browser suite | 34 passed, 0 failed, 1 skipped across 35 cases in 74.652 seconds. The managed Chromium policy blocked direct `file://` navigation. |
| GitHub-hosted PR workflow | 35 passed, 0 failed, 0 skipped in 75.982 seconds on Chromium 158.0.8127.0. The direct offline file and Stage 3 backup cases passed. Script and package checks passed, and the runner uploaded the `whenlast-checked` artifact. [Successful PR run and artifact](https://github.com/mrtechnorepairshop/whenlast-ai/actions/runs/48556720332) |

The follow-up run at `b9e6cd0` also passed all 35 cases in 69.725 seconds. GitHub reported that the v4 artifact action was using a deprecated Node 20 declaration. The workflow pins official `upload-artifact` v6, whose action metadata declares Node 24. [Follow-up run and annotation](https://github.com/mrtechnorepairshop/whenlast-ai/actions/runs/48557378034)

## Commands and Codex capabilities

| Work | Commands or tool capabilities used |
| --- | --- |
| Git and GitHub inspection | `git fetch origin main`, `git ls-remote`, `git ls-tree`, `git show`, `gh workflow list --all` and `gh release view`. Codex used the GitHub connector for PR metadata and to create PR #9. |
| Public release verification | `gh release download v1.0.0`, `sha256sum -c SHA256SUMS.txt`, `unzip -t` and Python byte comparison with Git blobs. |
| Validation and browser checks | `node scripts/check-html.cjs`, `python3 scripts/check-release.py <scratch-directory>` and `python3 -B -u -m unittest discover -s tests -v`. GitHub Actions ran the same checks with the required local-file case. |
| Workflow review | `gh run list`, `gh run view`, Git, and the GitHub connector exposed the PR workflow status and results. The connector read the job log after the Cloud shell could not reach the GitHub log download host. |
| Model information | The visible product was Codex. The exact model ID or version, reasoning level and sampling settings were unavailable. |

## Remaining verification and submission

The hosted test is a Linux Chromium check. Physical Android Chrome and iPhone Safari file opening, airplane-mode reopening, persistence and JSON recovery remain unverified. Native offline speech and real playback across the three languages remain unverified. Stage 1 usability targets remain proposals. [Stage 1 evidence](01-understand.md) · [Stage 7 limitations](07-ship.md#published-release-verification)

The owner still needs to review PR #9 and follow the competition's official instructions. The competition portal, accepted evidence format, video or demo requirements, and any runtime AI eligibility requirement are unverified. The repository, release, evidence pack and CI run are available for the submission once the official requirements are confirmed. No competition entry or participant validation is recorded.
