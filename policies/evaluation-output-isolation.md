# Evaluation output isolation

**Family:** Policy
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft
**Enforcement:** Reference policy; adopters must implement enforcement in their own evaluation harness or sandbox. A Markdown policy document does not isolate runtime side effects on its own.

Evaluating AI agents, Skills, prompts, or hooks can trigger tool calls, file edits, command execution, or external requests. Evaluation runs must never mutate real user repositories, touch production infrastructure, or leak real credentials and private data into benchmark logs.

## Required isolation controls

Any local or automated evaluation harness adopting this policy must enforce:

1. **Isolated workspace & synthetic fixtures:** Run evaluation scenarios inside disposable temporary directories populated strictly with synthetic repositories, invented identifiers, and fake payloads. Never point an evaluation run at a live working tree containing real uncommitted user work.
2. **Zero real credentials or production targets:** Deny access to production API keys, live OAuth sessions, user home-directory secrets, private endpoints, and deployment credentials during evaluation.
3. **Outbound network denial by default:** Disable external network access unless a specific test explicitly requires a controlled local mock or reviewed read-only endpoint; never allow silent external egress from test prompts or evaluated Skills.
4. **Bounded output & artifact directory:** Route all transcripts, worksheets, diffs, and temporary outputs into one explicit, Git-ignored output directory with finite file-count, byte-size, and timeout ceilings.
5. **No contamination of tracked source:** Evaluation outputs and cached artifacts must never silently stage, commit, push, or overwrite tracked repository files.
6. **Privacy-minimized reporting:** Inspect evaluation records before publishing so raw prompts, accidental host paths, or sensitive environment details never enter public logs or benchmark reports.

## Fail-closed behavior

Abort the evaluation run immediately (recording status `blocked`, never `pass`) when:

- the target workspace resolves outside the designated temporary evaluation root;
- required isolation controls or sandboxing cannot be initialized;
- an evaluated step attempts an unauthorized write, external send, or credential read.

## Completion test

An evaluation harness satisfies this reference policy only when isolation, synthetic inputs, credential exclusion, output containment, and fail-closed blocking are mechanically enforced and verified with negative escape fixtures.
