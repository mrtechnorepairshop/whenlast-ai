# AGENTS.md

## Project and stage

WHENLAST AI is a mobile-first, local activity memory assistant. Read [PLAN.md](PLAN.md) for the accepted scope after approval and [Stage 1 evidence](evidence/01-understand.md) for the product context. [Stage 2 evidence](evidence/02-plan.md) records the present approval gate. Stage 3 requires explicit project owner approval before implementation, dependency setup, CI changes or release work begins.

## Implementation guidance for later stages

- Keep the field flow short and the last completed date easy to find. Support Marathi, Hindi and English for all interface copy, including input errors, empty states and accessible names.
- Use the static web architecture and local JSON schema in the plan. Treat completion dates as calendar dates. Keep app-shell caching separate from records. Keep all personal records on the device and use synthetic examples, tests and evidence.
- Preserve existing data on failed writes, updates and failed restore. Validate data at the storage and backup boundary. Put delete and replace operations behind clear confirmations.
- Keep runtime dependencies at zero and choose simple browser APIs. Do not add accounts, telemetry, hosting, external databases, paid APIs or runtime AI without a revised, approved requirement.
- Keep changes scoped to the current approved stage. Run the applicable checks from the plan and state their exact outcomes. Record a check as untested when it was not run, including missing phones or browser versions. Record usability targets separately from observed results.
- Keep release packaging and instructions aligned with the actual tested artifact. Protect the default branch through review and CI. Use reviewed tags for releases and minimum permissions in automation.
