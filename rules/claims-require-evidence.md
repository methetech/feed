# Claims require evidence

**Family:** Rule
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Do not report a technical state, fix, compatibility claim, or task completion without concrete evidence scoped to the exact target and revision.

## Bind every claim to actual stage and scope

Keep distinct operational states separate:

`proposed` → `queued` → `accepted` → `applied` → `verified` → `committed` → `pushed` → `deployed` → `operationally observed`.

An earlier stage never proves a later one. Every receipt proves only its exact target, configuration, inputs, and assertions:

- exit code `0` proves the command exited cleanly, not that semantic behavior is correct;
- a passing unit test proves only the executed assertions under its test fixtures;
- a static build or HTTP `200` proves serving, not end-to-end client behavior;
- syntactic presence (such as an `alt` or `aria-label` attribute) is not semantic accessibility.

## Rules for negative and blocked results

- **Absence requires search scope:** Never report "not found" as "does not exist" without naming what was searched, which tools and filters ran, and what remained uninspected.
- **Blocked is never passing:** If a test, build, or environment check could not run, report it explicitly as `blocked` or `unverified` alongside what was observed.
- **Never fabricate or weaken proof:** Do not synthesize metrics, skip failing assertions, or loosen independent checks merely to report success.

## Completion test

Before stating that a claim holds, verify that you can point to the exact observed artifact, command output, or primary source for the current revision and state what remains unverified.
