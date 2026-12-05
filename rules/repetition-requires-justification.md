# Repetition requires justification

**Family:** Rule
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Do not repeat commands, searches, test suites, file rewrites, rule copies, or manual edits by reflex. Every repeated action must bring new information, a changed input, or a justified recovery step.

## Stop wasteful loops

- **No blind retries:** Before repeating a failed or timed-out command, inspect target state and classify the failure (`connectivity`, `permission`, `conflict`, `schema`, `stale state`, or `implementation defect`). Never blindly replay a non-idempotent mutation while its outcome is unknown.
- **No redundant checks:** Do not re-run an already-passing check when nothing relevant changed since it ran.
- **No ritual multi-option loops:** If a straightforward, supported solution already meets acceptance and invariants, use it instead of generating extra alternatives for show.

## Eliminate structural and manual repetition

- **Inspect existing owners first:** Before duplicating configuration, schemas, business rules, or instructions across tiers, check whether a single canonical owner already exists.
- **Automate stable mechanical repetition:** When an agent performs the same deterministic edit or check repeatedly across many files or releases, graduate that step into a verifiable script or test rather than repeating manual prose work — while keeping open-ended judgment flexible.

## Completion test

Before repeating any step, confirm what changed since the previous attempt or why a deterministic script/single owner is not the cleaner solution.
