# WHENLAST AI — Stage 7 of 8 · Release preparation

**Date** · 10 December 2026

**Preparation status at the time** · `v1.0.0` was an unpublished GitHub draft targeting `main`. The verified files are available in the Stage 7 PR. GitHub asset attachment and final approval are pending. [See the published release verification below](#published-release-verification). [PR #8](https://github.com/mrtechnorepairshop/whenlast-ai/pull/8) · [Draft release](https://github.com/mrtechnorepairshop/whenlast-ai/releases/tag/untagged-fa7181b5d11d89bf7bb4)

## Approved input

Verified remote `main` at `ce409e7276c12605f50522030cb278be7f671f4b`, the merge of the approved Stage 6 PR. Read `AGENTS.md`, `PLAN.md`, `README.md`, `CODEX_EVIDENCE.md`, the guide, standalone HTML, tests and Stage 1–6 evidence. Created `stage-7-ship` from the verified commit. The candidate HTML matches that revision byte for byte, including the approved Liquid Glass styles, storage schema and voice behavior. [PR #7](https://github.com/mrtechnorepairshop/whenlast-ai/pull/7) · [Verified main](https://github.com/mrtechnorepairshop/whenlast-ai/tree/ce409e7276c12605f50522030cb278be7f671f4b)

## Package verification

| Prepared asset | Size | SHA-256 or contents |
| --- | ---: | --- |
| [whenlast.html](../whenlast.html) | 100,524 bytes | `10203340c8d02ee5558fd6b4b53240ac2d0d58b231f9644b6bec083bb439008a` |
| [whenlast-v1.0.0.zip](../release/v1.0.0/whenlast-v1.0.0.zip) | 31,053 bytes | `d21d25c9036e5fd036aa40c6ed98dc126e63e646cb52b9106f1fd0e255848909` |
| [SHA256SUMS.txt](../release/v1.0.0/SHA256SUMS.txt) | 166 bytes | SHA-256 values for the HTML and ZIP |

The ZIP contains exactly `whenlast.html`, `docs/USER_GUIDE.md` and `RELEASE_NOTES.md`. Python checked the entry list, CRCs and each entry against its source. `unzip -t` passed. A fresh extraction matched the loose HTML and the approved Git blob. `sha256sum -c SHA256SUMS.txt` passed with both files present. The standalone app requires only a compatible browser once downloaded. The ZIP extraction uses the operating system’s archive tool.

## Application verification

**35 cases in 70.045 seconds. 34 passed, 0 failed, 1 skipped.** The suite tested the HTML from the fresh ZIP extraction. The environment was Debian 13, Chromium 156.0.8078.79, Playwright 1.62.0 and Python 3.12.14. The tests used synthetic data and isolated browser profiles. [Browser suite](../tests)

| Check | Observed result |
| --- | --- |
| Extracted app starts | Loaded the extracted HTML from loopback and exercised activity entry, date and elapsed-day calculation, editing, history, categories and search. The harness reported no unexpected app requests or uncaught JavaScript errors. |
| Offline core use | With the page loaded and browser networking disabled, recorded and found an activity and exported JSON. |
| Persistence and earlier backups | Recovered the snapshot after restarting Chromium with the same profile on loopback. The original Stage 3 snapshot remained readable, and a JSON backup made by that app restored to the same snapshot in a clean profile. Invalid, canceled and simulated failed restores preserved existing data. |
| Microphone fallback | Exercised typed draft and search with the recognition APIs absent and the loaded page offline. Also covered simulated permission denial and cancellation. The native capability query reported downloadable `en-IN` and `hi-IN` packs, unavailable `mr-IN` and no local read-aloud voices. No native audio was captured. |
| Direct local-file startup | Managed Chromium blocked `file://` with `ERR_BLOCKED_BY_ADMINISTRATOR` before the app could run. The suite skipped this case. A Playwright Firefox download attempt returned HTTP 403 from the browser download routes, so this stage did not verify another desktop browser's direct-file flow. |
| Physical devices and native voice | Android and iPhone opening, offline reopening, persistence and JSON round-trip remain untested. Native speech and playback in each language, including offline speech, remain unverified. The earlier owner desktop check remains a separate observation. [Stage 4 report](04-test.md#manual-and-owner-checks) |

## Draft release and manual asset attachment

GitHub accepted the draft creation. Uploading the files to GitHub's separate `uploads.github.com` host returned HTTP 403 under the Cloud network policy. The confirmation for an exact-host grant did not complete and settings did not change. A subsequent draft status check showed `isDraft: true`, target `main` and zero assets. No `v1.0.0` Git tag existed. The ZIP and checksum are included in the Stage 7 review branch. Downloaded the three files from the pinned GitHub commit, verified both asset hashes against the same local checksum file, and reran the archive integrity check. [Package `76d3ed2`](https://github.com/mrtechnorepairshop/whenlast-ai/commit/76d3ed25ae9f0bd87f1564563c87aafeceb9d5e2) · [Draft release](https://github.com/mrtechnorepairshop/whenlast-ai/releases/tag/untagged-fa7181b5d11d89bf7bb4)

1. Save all three reviewed files in the same folder using their original names. [HTML](https://github.com/mrtechnorepairshop/whenlast-ai/blob/76d3ed25ae9f0bd87f1564563c87aafeceb9d5e2/whenlast.html) · [ZIP](https://raw.githubusercontent.com/mrtechnorepairshop/whenlast-ai/76d3ed25ae9f0bd87f1564563c87aafeceb9d5e2/release/v1.0.0/whenlast-v1.0.0.zip) · [Checksums](https://raw.githubusercontent.com/mrtechnorepairshop/whenlast-ai/76d3ed25ae9f0bd87f1564563c87aafeceb9d5e2/release/v1.0.0/SHA256SUMS.txt)
2. Verify both files with `sha256sum -c SHA256SUMS.txt` from that folder, or compare their SHA-256 values with the manifest using your platform's checksum tool.
3. In GitHub, open the existing draft, choose **Edit**, add the three files under the asset upload area, and choose **Save draft**. Leave the tag name as `v1.0.0` and the target as `main`. The command-line equivalent from the folder is:

   ```sh
   gh release upload v1.0.0 whenlast.html whenlast-v1.0.0.zip SHA256SUMS.txt \
     --repo mrtechnorepairshop/whenlast-ai
   ```

4. Reopen the draft and download its attachments as a maintainer. Verify both hashes with `sha256sum -c SHA256SUMS.txt` again.

## Publication gate

The package is ready for owner review. Before publication, merge the approved Stage 7 PR and verify the draft downloads against that exact approved `main` commit. Confirm the loose HTML and all three ZIP members match the corresponding files on that commit byte for byte. If `main` has moved or any member differs, regenerate and reverify the assets from the intended approved commit. Confirm `v1.0.0` will resolve to that commit before publishing and check the tag and public download checksums after publication.

The plan's real-phone gate remains open. Verify the exact download on physical Android Chrome and iPhone Safari, including airplane-mode reopen, record persistence and the JSON round-trip, or obtain the owner's explicit decision on narrower release scope. Managed Chromium verified the extracted file over loopback. Direct-file behavior for the exact release still needs a compatible desktop browser check. Publication requires explicit human approval. [Approved acceptance checks](../PLAN.md#5-acceptance-checks)

## Commands and Codex capabilities

| Work | Actual commands and tools |
| --- | --- |
| Baseline | Codex Cloud Runtime guidance, Git, GitHub CLI and the connector. Used `git fetch origin main`, `git ls-remote origin refs/heads/main refs/tags/v1.0.0`, `gh pr view 7`, `git log` and `git worktree add -b stage-7-ship … origin/main`. |
| Packaging | A Python scratch script used `zipfile` with DEFLATE level 9, fixed entry timestamps and exactly three members. Used `unzip -t`, fresh `unzip -q`, `cmp` and `sha256sum -c SHA256SUMS.txt`. |
| Regression | Copied the approved test harness beside the extracted file for verification. Ran `GIT_DIR=<repository git directory> python3 -B -u -m unittest discover -s tests -v` there. The Git directory was used to read the historical Stage 3 app. Tried `PLAYWRIGHT_BROWSERS_PATH=<scratch directory> python3 -m playwright install firefox`. |
| Delivery | Used `gh release create v1.0.0 <assets> --draft --target main --title 'WHENLAST AI v1.0.0' --notes-file RELEASE_NOTES.md`. Verified the saved draft and attachment list with `gh release view`, and the absent release tag with `git ls-remote`. Cloud Environment requested a scoped upload-host grant. Used Git and the GitHub connector for the PR. Downloaded the pinned GitHub copy with `curl -fsSL` and checked it with `cmp`, `sha256sum -c` and `unzip -t`. |
| Codex settings | The visible product was Codex. Exact model ID, reasoning effort and sampling settings were unavailable. |

## Published release verification

The owner published `v1.0.0` on 10 December 2026 at 13:24:29 UTC according to GitHub. PR #8 had merged into `main`, and the published tag and remote `main` both resolved to `98a56c9a84a8e6d27c75dc622d12ac543f3a2569` at verification. GitHub reported the release as published and listed exactly `whenlast.html`, `whenlast-v1.0.0.zip` and `SHA256SUMS.txt`. [Published release](https://github.com/mrtechnorepairshop/whenlast-ai/releases/tag/v1.0.0) · [Approved commit](https://github.com/mrtechnorepairshop/whenlast-ai/commit/98a56c9a84a8e6d27c75dc622d12ac543f3a2569)

Codex used `gh release view v1.0.0`, `git ls-remote` and `gh release download v1.0.0` to verify the metadata and fetch all three public attachments into a new directory. `sha256sum -c SHA256SUMS.txt` passed with both original filenames. `unzip -t whenlast-v1.0.0.zip` passed. Python compared each attachment and every ZIP member with its matching Git blob at the published commit. All matched byte for byte.

The archive contains exactly `whenlast.html`, `docs/USER_GUIDE.md` and `RELEASE_NOTES.md`. The recorded HTML and ZIP SHA-256 values in this report remain valid for the published files. Physical Android and iPhone file opening, offline reopening, record persistence and JSON recovery still lack device results. Native offline speech recognition and actual playback in each supported language remain unverified.
