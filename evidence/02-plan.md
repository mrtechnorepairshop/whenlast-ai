# WHENLAST AI — Stage 2 of 8 · Plan evidence

**Date** · 10 December 2026
**Status** · Planning documents prepared for owner review. Stage 3 awaits explicit approval.

## Inputs verified

| Input | Observation |
| --- | --- |
| GitHub remote | `git ls-remote origin refs/heads/main` returned `0a7725afc85e54784d2f28e9216a5359858261b6` for `mrtechnorepairshop/whenlast-ai`. A fresh checkout matched that revision. |
| Main branch history | The head is the merge of [Stage 1 PR #1](https://github.com/mrtechnorepairshop/whenlast-ai/pull/1). Its tracked files are `README.md` and `evidence/01-understand.md`. The original workspace checkout pointed to the earlier initial commit, so planning used a fresh checkout of remote `main`. |
| Stage 1 evidence | Read the file in the verified checkout and via GitHub. Both gave blob `0b1cccb626f27650578008c828bac9bce87fb191`. Stage 1 identifies household maintenance and bike servicing as initial use cases, and contains proposed usability targets with zero participant or test results. [Pinned source](https://github.com/mrtechnorepairshop/whenlast-ai/blob/0a7725afc85e54784d2f28e9216a5359858261b6/evidence/01-understand.md) |
| Stage 2 brief | The 48-hour limit, no hosting, privacy, downloadable runnable release, three languages and requested features guide the plan. The brief leaves runtime AI conditional. |

## Planning decisions recorded

| Decision | Reason and trade-off |
| --- | --- |
| Phone-first, one user and one browser profile | Keeps the workflow focused on saving a date and finding it later. Shared household access and cross-device sync are outside the MVP. |
| Static HTML/CSS/JS, service worker and versioned local storage | Fits a small text-only history and a short schedule. Local data and cached assets can be cleared or evicted by the browser. |
| Latest date and elapsed days are derived from completion records | History edits and deletes immediately affect the summary through the same calculation. Backdated data retains the date entered by the user. |
| Built-in categories, optional INR expense, optional manual due date | Covers the requested features with a short form. Multi-currency, category management, scheduling and notifications are future scope. |
| JSON restore replaces after validation and confirmation | Provides a straightforward recovery path across devices and profiles. Combining overlapping backups is outside scope. |
| Downloadable GitHub Release ZIP and loopback server | Follows Stage 2's no-hosting requirement in place of Stage 1's proposed GitHub Pages route. The release is a download, and the app runs locally via a free runner. The phone setup adds effort and needs device verification. |
| No runtime AI in the planned MVP | Core answers come from the user's recorded dates. The official challenge rules were not supplied or verified and may affect scope. |
| Automated CI and draft release workflow | Builds a runnable candidate from a tested commit and leaves release publication to a human approval. |

## Assumptions, limits and open checks

- The plan budgets 48 hours from Stage 3 approval. The official start, deadline and submission format still need confirmation. Verify any published challenge rule about AI and eligible deliverables during kickoff.
- The release route assumes users can download the asset and install a free local runner where necessary. Confirm GitHub release permissions, runner minutes and phone prerequisites early. Termux and a-Shell are candidate tools. No phone setup or offline launch has been verified.
- Physical Android Chrome and iPhone Safari are test targets. Device access has not been confirmed. CI browser emulation cannot establish support on either phone. Record unavailable devices as untested and do not publish unsupported browser claims.
- Customer demand, first-use timings and repeat use remain hypotheses. Preserve Stage 1's usability and interview targets as future validation. The 30-day follow-up falls outside the build window.
- A JSON backup contains readable personal information. Browser storage and previously exported backups are under the user's control. Changing the origin or clearing storage may make records inaccessible without an export.

## Work completed and current gate

- Prepared [AGENTS.md](../AGENTS.md), [PLAN.md](../PLAN.md) and this evidence note.
- Reviewed remote `main` and the Stage 1 evidence. No implementation, workflow run, release test, customer interview or usability session was performed in this stage.
- Owner approval of Stage 2 is the entry condition for Stage 3.
