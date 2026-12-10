# WHENLAST AI — Stage 2 of 8 · Evidence Pack entry

**Date** · 10 December 2026

**Status** · Revised plan awaits owner approval in [PR #2](https://github.com/mrtechnorepairshop/whenlast-ai/pull/2). Stage 3 has not started.

## Inputs and decisions

- Verified remote `main` at `0a7725afc85e54784d2f28e9216a5359858261b6` and read `evidence/01-understand.md` at that commit. GitHub and the checkout returned blob `0b1cccb626f27650578008c828bac9bce87fb191`. Stage 1 identified household upkeep and bike servicing as first use cases and recorded proposed usability targets. It included zero participant sessions or app tests. [Stage 1 baseline](https://github.com/mrtechnorepairshop/whenlast-ai/blob/0a7725afc85e54784d2f28e9216a5359858261b6/evidence/01-understand.md)
- The initial Stage 2 draft proposed a GitHub ZIP, a local server and a service worker. The owner asked for a simpler phone setup. The revision removes those requirements and prefers one downloadable HTML file with bundled languages and no runtime network access, subject to the real-phone gate.
- Browser storage is a convenience on tested file-opening paths. Validated JSON backup carries records between devices, browser profiles and release copies. If JavaScript and JSON round trip work but browser storage is blocked, explicit session-only use is a candidate. Its manual backup burden needs the owner's agreement before it counts as phone support.
- Competition submission and runtime AI requirements are unverified. Physical-device access remains unconfirmed. Product demand and usability targets remain unvalidated.

## Browser storage and opening evidence

| Check | Actual observation and implication |
| --- | --- |
| `file://` storage semantics | Read MDN documentation on 10 December 2026. Browser requirements for `localStorage` on file URLs are undefined. Access can throw `SecurityError`. Separate files may get separate storage and persistence can change across browsers and settings. A probe that writes once cannot establish reopen behavior. [MDN localStorage](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage#description) |
| Quota and private mode | MDN describes quota errors and says private browsing usually clears data when the private session ends. Its general web-storage quota is not a guarantee for local files. The proposed 1 MiB backup and snapshot cap is an application choice. [MDN storage quotas](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria) |
| Desktop probe attempt | Created a synthetic `probe.html` outside the repository. It would write a sentinel to `localStorage`, close and reopen the same file and profile, try an 8 MiB overwrite, then compare after renaming the HTML and with a fresh profile. In headless Chromium `156.0.8078.79` on Debian 13, the direct shell run produced no probe result. A Playwright retry returned `net::ERR_BLOCKED_BY_ADMINISTRATOR` on the initial `file://` navigation. Page JavaScript and storage behavior were not observed. The result describes the managed browser policy in this environment. |
| Phone opening, storage and JSON | Android Chrome and iPhone Safari were not tested. Opening a saved file in a browser or a system preview, running its JavaScript, keeping data after reopening, and exporting/importing JSON are separate checks. Run them from the actual download path after approval. [Acceptance checks](../PLAN.md#5-acceptance-checks) |

**Assessment** · A standalone file is preferred because it removes the need for extra phone software and a local server. Available evidence rules out assuming reliable automatic storage across browsers. The route is conditional on real-device results. If either phone cannot open the file or only manual backup works, present the result to the owner before extending support claims or changing the delivery scope.

## Codex usage and settings

| Item | Observed for Stage 2 |
| --- | --- |
| Product and tools used | Codex in a managed Cloud workspace. Cloud Runtime guidance and environment status supported workspace setup. GitHub tools and Git read remote refs, the Stage 1 file and PR metadata. The shell and Python edited and checked Markdown and relative links. The shell fetched public MDN sources. Chromium and Playwright attempted the synthetic storage probe. Git and the GitHub connector handled the Stage 2 branch and PR state. |
| Model and settings | Codex was the visible product. Exact model ID/version, reasoning-effort setting, temperature, top-p, seed and generation limits were not visible in this task. The user specified no model or settings override in the recorded project requests. |
| Scope of observed output | Codex prepared the Stage 2 documents and updated the Stage 1 findings in PR #2. The scratch storage probe was not an app build. No WHENLAST application, release workflow, release asset, participant session or app test result exists from this stage. Stage 3 requires explicit owner approval. |

## Project excerpts from the user prompts

The excerpts retain the project-related wording, with Markdown escapes and display line breaks normalized.

### Initial Stage 2 request

```text
Project: WHENLAST AI
Stage 2 of 8: PLAN

Stage 1 is approved and merged into main.

Read the latest main branch and evidence/01-understand.md before planning.

Create a practical development plan for a mobile-friendly, offline-first life memory assistant.

Core features:
- Quick activity recording
- Last completed date and days elapsed
- Activity history
- Edit and delete records
- Search and categories
- Optional expense tracking
- Optional next due date
- Marathi, Hindi and English interface
- Local storage
- JSON backup and restore

Technical constraints:
- Use simple, maintainable technology.
- No paid APIs, external databases or hosting.
- No mandatory login.
- Provide a downloadable runnable GitHub release.
- Prioritize usability, privacy and reliability.
- Do not assume a runtime AI feature is mandatory.

Prepare:
1. Product requirements and MVP scope.
2. User journey and mobile UI layout.
3. Technical architecture and data structure.
4. Development milestones.
5. Testing and acceptance criteria.
6. Security and privacy requirements.
7. Runnable release strategy.
8. GitHub Actions automation strategy.

Create these files:
- AGENTS.md
- PLAN.md
- evidence/02-plan.md

Record actual decisions, assumptions and limitations.
Do not fabricate user validation or test results.
Do not build the application yet.

Wait for my approval before starting Stage 3.
```

### Revision request

```text
Review and simplify the Stage 2 plan before approval.

1. Avoid requiring Python, Termux or a-Shell on users' phones.
2. Evaluate a self-contained downloadable HTML app that runs directly in a browser. Verify storage limitations before choosing this approach.
3. Keep the user experience extremely simple, with minimal setup.
4. Avoid unnecessary technical complexity while preserving data safety, backup, three languages and core features.
5. Record actual Codex capabilities, prompts, model settings and decisions for the competition Evidence Pack. Mark unknown details honestly.
6. Update AGENTS.md, PLAN.md and evidence/02-plan.md in the existing Pull Request #2.
7. Mark the Pull Request ready for review when finished.

Do not start Stage 3 yet.
```

### Documentation revision

```text
Revise the Stage 1 and Stage 2 documentation.

Focus on the actual problem, product requirements, technical architecture, usability, testing, privacy, and development workflow.

Preserve genuine research, evidence, decisions, and commit history.

Keep the implementation simple, offline-first, and independent of paid services.

Update Pull Request #2 accordingly. Do not start Stage 3 yet.
```
