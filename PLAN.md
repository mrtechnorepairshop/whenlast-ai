# WHENLAST AI — Stage 2 of 8 · Development plan

**Status** · Ready for the project owner's approval. The 48-hour implementation schedule starts at Stage 3 approval for planning purposes. Confirm the official deadline and any challenge rules before implementation.

**Baseline** · [Stage 1 on main at 0a7725a](https://github.com/mrtechnorepairshop/whenlast-ai/blob/0a7725afc85e54784d2f28e9216a5359858261b6/evidence/01-understand.md). See [Stage 2 evidence](evidence/02-plan.md) for the decisions and open checks.

## 1. Product requirements and MVP scope

For someone who handles household upkeep or bike servicing, WHENLAST answers “When did I last do this?” from one phone. Start with a single user and browser profile. Keep the first use cases to tasks such as bike servicing, water filter changes and household repairs.

| Priority | Requirement | MVP behavior |
| --- | --- | --- |
| P0 | Quick recording | Enter a custom activity name or choose an existing activity, keep the default of today or pick a past date, then save. Each existing activity also offers **Log today** with a brief confirmation after saving. |
| P0 | Last date and elapsed days | Show the latest completion date and days elapsed together on every activity card. Say “No date recorded” when there are no entries. Today reads “Today” or its translation. |
| P0 | History and corrections | Show completions latest first. Edit a completion date or expense, and delete a specific completion after confirmation. Allow renaming and recategorizing activities from their details. |
| P0 | Search and categories | Filter activities by name and a single category. Built-in categories are Household, Vehicle, Bills, Health and Other. New entries default to Other unless another category is selected. |
| P0 | Three interface languages | Marathi, Hindi and English are selectable from Settings, available offline and remembered locally. Use the supported browser language on first launch, falling back to English. User-entered names stay in their original language. |
| P0 | Local persistence and portability | Use browser local storage with no accounts. Export a versioned JSON file. Validate and preview a restore, then replace existing data only after confirmation and a chance to export the current data. |
| P1 | Optional expense | Allow an INR amount on any completion. Blank means absent. Display saved amounts in history. |
| P1 | Optional next due date | Allow one manually entered date per activity. Show the date and a “Due today” or “Overdue” label where applicable. Users can clear or update it. Logging a completion leaves the chosen due date in place until the user changes it. |

The release target includes P0 and both P1 fields. P1 means the fields are optional for users and come after the essential workflow in the build order. Any proposed scope cut goes to the owner for a decision. Scope ends at personal records and a visible due date. Sharing, sync, notifications, recurring rules, receipt attachments, reports, custom categories, multiple currencies and runtime AI are deferred. The product name gives no decision about challenge eligibility. If official rules add requirements, bring them to the owner before changing scope.

## 2. User journey and mobile layout

1. **First launch.** Open the local URL from the release instructions. The empty state offers **Add activity** and examples such as “Bike service” and “Water filter change.” If the date is unknown, **Date unknown** clears the default date and saves the activity without a completion. The user can record a completion later.
2. **Find a date.** Home starts with a search input and a category selector. Activity cards show the name, last completion date, elapsed days, optional due date and a **Log today** action. Tapping the name opens history. Order dated activities by latest completion first, with stable name ordering for ties and for activities without entries. Show clear empty and no-match states.
3. **Record a repeat.** **Log today** saves directly after checking storage and suppresses repeated taps while saving. A separate **Add completion** action in details opens the form for backdating or adding an expense. A successful save returns the updated date or history entry.
4. **Correct a record.** Details show the summary and history, followed by record-level Edit and Delete controls. The delete confirmation identifies the activity and date. If the last record is removed, keep the activity and show “No date recorded.” From the activity settings, delete the whole activity only after confirming its name and history count.
5. **Move or recover data.** Open Settings to change language, download JSON or choose a backup file. Show the counts and export date from the file, and explain that restore replaces this browser's activity data and settings. Offer current export before confirmation. Cancel leaves the current data intact.

Use a single scrolling column on phones, with Home and Settings reachable from a consistent header and one prominent **Add activity** button. Put the name and date first in the form, with expense and due date under optional fields or on the activity detail screen. Use native inputs where useful, at least 44 × 44 CSS pixel touch targets, visible focus, persistent field labels, and text as well as color for statuses. Keep the 320 CSS pixel layout free of horizontal scrolling. Check at 200% zoom, with longer Marathi and Hindi strings and a phone keyboard open. On desktop, cap the content width and keep the same flow.

## 3. Architecture and data structure

Use static HTML, CSS and small native JavaScript modules for screens, activity/date rules, local persistence/backup and translations. There is no application server, database service, build step or runtime dependency. Serve the bundled assets through a loopback-only static file server. A service worker caches the app shell, JavaScript, styles and all language files. Storage and backup code never pass records to the service worker. CI can use development-only packages.

**Saved document** · Use one JSON snapshot under `whenlast:data`. The backup uses the same payload inside an envelope with `format: "whenlast-backup"` and `exportedAt` in ISO UTC. Keep `schemaVersion` inside the payload. A release update keeps the same origin and storage key. Future schema changes need an explicit migration and compatibility tests.

| Field | Shape and rules |
| --- | --- |
| `schemaVersion` and `revision` | Schema starts at integer `1`. Local revision increments on each successful save. Restore assigns the next local revision. |
| `settings` | `locale` is `mr`, `hi` or `en`. |
| `activities[]` | Each has a stable UUID `id`, user name (trimmed, 1–80 characters), built-in `categoryId` and nullable `nextDueOn`. Category IDs stay stable as labels are translated. |
| `completions[]` | Each has a stable UUID `id`, an existing `activityId`, `completedOn`, nullable `expensePaise` and `createdAt` in ISO UTC. Distinct entries can share a date. |
| `completedOn` and `nextDueOn` | Real calendar dates in `YYYY-MM-DD` with years 0001–9999. Reject future dates when users add or edit completions. Allow future and past due dates. Use the validated values directly for sorting and storage. |
| `expensePaise` | Null or a non-negative safe integer capped at ₹9,999,999.99. Accept up to two decimal places and map Devanagari digits to ASCII before parsing. Use an explicit decimal separator in the form hint. |

Sort completion dates descending and use `createdAt` and `id` as tie-breakers. Compute elapsed days from the latest date and the device's current **local calendar date** using calendar-day arithmetic that is independent of daylight-saving shifts. Recompute when the app resumes and at local midnight while open. If an imported or previous date falls after today because the clock or time zone has changed, keep it and show a clock/date notice in place of elapsed days. Search names using Unicode normalization and case-insensitive matching where the script supports it. Distinguish same-name activities by category where possible. Use `Intl` for display dates and INR and keep all interface strings, errors and accessible names in local dictionaries.

Route each mutation through one persistence module. Use a same-origin Web Lock around reread, validation and a single snapshot write. Use storage events to refresh other tabs. Compare an edited or deleted item to the version shown in its form or confirmation and reject stale changes. For restore, reject a stale preview if the revision changed. Confirm a save after the browser accepts the write. On blocked storage, missing write-lock support, corrupt saved data or quota errors, show an actionable state and preserve any readable existing records. Offer backup when the snapshot can be exported. An unreadable snapshot must never initialize an empty database automatically.

Apply the same validation to saved and imported snapshots. Limit backup files and serialized snapshots to 1 MiB each. Check file size before reading, require the expected envelope and schema, and validate field types, bounds, supported languages/categories, unique IDs and completion-to-activity references. Copy only known validated fields into app objects. Fully validate before showing the preview and replace with a single write after confirmation. Invalid, canceled and failed restores preserve existing data.

Keep service worker scope relative to the local app directory. Precache a versioned app shell before declaring **Ready offline**. Keep the prior cache on an incomplete install, and prompt for reload outside editing when the complete new version is ready. Remove only obsolete WHENLAST caches after safe activation. Serve shell assets from the active version's cache and use that same cached shell for offline navigation to the start URL. Verify reload after closing the browser and stopping the local server. The same loopback URL and browser profile must be reused for updates.

## 4. Development milestones

Treat hours as elapsed time in the 48-hour implementation window. Run delivery checks as soon as a complete slice exists.

| Hours | Milestone and exit check |
| --- | --- |
| 0–4 | Check the challenge rules, deadline, phone access, runner availability and release permissions. After Stage 3 approval, spike loopback serving, storage and an offline reopen on available Android and iPhone devices. Escalate a platform or signing/setup blocker early while independent work proceeds. |
| 4–14 | Build home, activity form, latest date, history, quick repeat and persistence. Exit when a saved entry is visible after reload and after backdating. |
| 14–24 | Add edit/delete, search/categories, translations and the two optional fields. Exit when essential flows work end to end in all three languages at a phone viewport. |
| 24–34 | Add JSON export/restore, offline readiness and cache updates. Exercise failed writes, invalid restores and cache upgrades. Produce a first downloadable ZIP in CI. |
| 34–42 | Run the acceptance matrix on the unpacked candidate, including physical-phone paths and the privacy check. Record actual results. Fix data-loss, offline-reopen and essential-flow defects before tagging. |
| 42–48 | Keep six hours for defects and packaging fixes. After the applicable stage approvals, create the approved tag, verify the downloaded asset and document only tested support. |

## 5. Testing and acceptance criteria

| Area | Acceptance check |
| --- | --- |
| First entry and repeat | From empty state, save “Bike service” for today and see the last date, “Today” and its history entry. Log a past date and verify it appears in history while today remains latest. In a fixture with no dated records, show the empty date state. Repeated taps during one save produce one entry. |
| Edit and delete | Edit the latest record to be older than another record and verify the card changes. Cancel a delete and verify the entry remains. Delete the latest, then the final entry, and verify the expected date or empty state. Confirm activity deletion clears its history. |
| Calendar behavior | Check month/year boundaries, leap day, midnight, a DST transition and a time zone change. Reject invalid dates and future completion input. Verify future and overdue due dates leave completion history unchanged. |
| Search, language and layout | Find fixtures with Marathi, Hindi and English names. Combine search and category filtering and test no matches. Switch each locale, reopen and confirm labels, dates, errors and settings. Manually check keyboard focus, screen-reader labels, touch controls, wrapping and contrast on the target layouts. |
| Optional fields | Save entries with no expense and with ₹0, ₹123.45 and Devanagari digits. Reject malformed amounts and confirm the persisted integer paise. Set, edit and clear a due date independently of the completion history. |
| Storage and backup | Export sample data in a populated profile and restore into a fresh profile. Check names, settings, dates, record IDs and expenses match. Test cancel, malformed/oversized files, unknown versions, invalid dates and duplicate/orphaned records. Existing data survives every failed or canceled restore. Test denied or full storage, a corrupt snapshot and a two-tab edit or restore conflict. |
| Offline, privacy and updates | On physical Android Chrome and iPhone Safari, download and complete setup, wait for readiness, stop the local server, enable airplane mode and reopen the same URL. Create, correct and look up a record, close/reopen and verify it persists. Export and restore offline with synthetic data. Use browser tooling to verify requests stay local and simulate a new release to verify a cache upgrade preserves data. |
| Runnable release | Download the actual GitHub Release asset into a clean directory, verify its checksum, follow the supplied instructions without the source repo, and complete save → close/reopen → find. Test a fresh profile. Document the OS/browser versions and any prerequisite tool. Confirm ₹0 in additional project costs. |

Automate date, amount, filtering and schema tests with Node's built-in test runner. Use Playwright Chromium with a loopback server for an integration smoke test, simulated offline behavior and backup round trip. Configure mobile viewport coverage in CI. Real Safari and Android checks remain manual release evidence. Record the build/tag or commit, date, browser, device, steps and observed outcome. Mark unavailable hardware untested, and withhold verified support claims. Seek an owner decision if a required phone check cannot be run within 48 hours.

Carry Stage 1 usability targets forward as a separate pilot. Recruit five people and aim for at least 4 of 5 logging correctly within 20 seconds and 4 of 5 finding the date within 10 seconds without coaching. Measure from Home, use synthetic history, report the actual denominator, times and errors. With fewer than five participants, label the result as incomplete against the target. The later habit and problem interviews from Stage 1 remain unvalidated. This plan records zero user sessions and zero application test runs.

## 6. Security and privacy requirements

- Keep all records and settings in the device's browser profile. Use no account, analytics, cookies for tracking, ad scripts, CDNs, external fonts or runtime network APIs. Serve only bundled assets over loopback. Request permissions only for a user-selected file through the browser's file picker.
- Treat activity text and backup data as untrusted. Use DOM text APIs for user strings. Restrict resources to the app's origin with a content security policy and avoid inline script, dynamic evaluation and unsanitized HTML. Include no real records, backups or secrets in repository history, release artifacts, fixtures or logs.
- Keep backups readable JSON and show their sensitivity before export and restore. People with access to the browser profile or exported file may be able to read the data. Protect privacy with the device lock and by storing backups somewhere the user controls.
- Explain that private browsing, storage clearing, eviction and browser/profile/device changes can remove or isolate data. Offer export in Settings and before destructive restore. Deletion affects the current stored records. Copies in previously exported files stay under the user's control.

## 7. Runnable GitHub release

Use a GitHub Release as the download channel. Provide `whenlast-ai-v0.1.0.zip`, its SHA-256 checksum and release notes with setup, supported browsers and known limitations. The ZIP contains a self-contained `app/` directory and a quick-start README. It runs without a build, package downloads, sign-in or an internet connection after the ZIP and the free local runner are available. A public release can be downloaded without signing in. GitHub Pages was considered in Stage 1. The current no-hosting requirement calls for serving the app from the user's own device.

- **Desktop route** · Extract the ZIP. With Python 3 installed, run `python3 -m http.server 8765 --bind 127.0.0.1 --directory app` from the extracted directory and open `http://127.0.0.1:8765/`. Windows instructions use `py -3`. Keep this exact address and port for subsequent launches and updates.
- **Phone route to verify early** · Extract the ZIP on the phone and run the same loopback command using a free local shell with Python. Test Termux on Android and a-Shell on iPhone as candidates. Install those prerequisites while online where needed. Use Chrome or Safari and the fixed loopback URL. Verify access to the extracted directory, offline reopen after stopping the server, and file picker/export behavior. Publish exact phone steps and version claims only after testing. A phone utility is extra setup compared with the first-visit route proposed in Stage 1.
- **Updates and recovery** · Export a backup and extract the new ZIP into a separate directory. Stop the old local runner and start it from the new directory on the same port. Reopen the same URL until the update is ready. Document restarting the local runner if the app shell is evicted. Recover records from JSON if the browser data was cleared. Direct `file://` launch is outside supported use because storage and service worker behavior vary.

## 8. GitHub Actions strategy

| Workflow | Trigger and jobs | Permissions and release gate |
| --- | --- | --- |
| `ci.yml` | PRs to `main` and pushes on `main`. Run Node unit tests, locale-key parity checks and Chromium smoke tests. Package and unpack a candidate ZIP, then smoke the packaged copy on loopback. Attach candidate artifacts with short retention. | Default `contents: read`. Use standard hosted Linux runners within the free allowance, pinned action commits and locked development dependencies. Use synthetic fixtures. Cancel superseded PR runs. |
| `release.yml` | Push of an owner-approved semantic-version tag such as `v0.1.0`. Verify the tagged commit belongs to `main` and run the same tests. Build a versioned ZIP and checksum from allowlisted files, then smoke the unpacked artifact. | Test/build jobs are read-only. The release job alone receives `contents: write` and uses `GITHUB_TOKEN`. It uses the exact checked artifact and creates a draft GitHub Release for the tag. Serialize release runs per tag and handle reruns without creating duplicate releases or replacing published assets. |

Make green CI, verified release assets and documented physical-device results part of the publication decision. Review the draft release, then publish it from GitHub after the applicable approval. Use no deployment workflow or paid runner. Establish the workflows after Stage 3 approval and keep all work for this stage confined to the planning documents.
