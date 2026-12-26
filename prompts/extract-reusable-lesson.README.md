# Extract a reusable lesson

Decide after solving an incident or bottleneck whether the durable fix belongs in code/tests, focused docs, a narrow portable artifact, or nowhere at all.

**Best for:** Post-incident learning and avoiding instruction bloat when turning tricky debugging sessions into lasting fixes. **When not to use:** Do not invoke after trivial, self-explanatory fixes where adding documentation or rules creates pure noise. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [extract-reusable-lesson.md](extract-reusable-lesson.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Provide the verified incident summary, root mechanism, and fix applied. Ask the assistant to strip transient paths and choose the lowest-maintenance responsible layer — explicitly considering deterministic code/tests first and "no persistent artifact needed" as a valid outcome.
3. Review the companion [conformance suite](../evals/extract-reusable-lesson/extract-reusable-lesson-conformance.README.md) and record concrete outcomes for your environment.

## Example

After diagnosing a stale cache bug caused by unquoted glob patterns in a build script, the prompt routes the fix into a unit test and a fail-closed script check rather than appending another prose rule to global instructions.

## Known limitations

Prevents reflex rule-appending only when callers reject generic prose and accept code-first fixes or non-creation recommendations.

## FAQ

### Why is "no persistent artifact needed" an explicit valid output?

Turning every one-off incident into a global prompt rule causes context bloat, instruction conflicts, and slower future sessions.

### What goes before prose in the priority hierarchy?

Deterministic types, schema validators, linters, and automated tests sit above docs and agent guidance because code enforces invariants mechanically.

### Is this prompt verified and open source?

It is [MIT-licensed](../LICENSE) and released v1.0.0 with `passing` verification (`L1/L2` structural and contract validation; live model benchmarks L3–L5 tracked separately). See [registry entry](../registry/entries/extract-reusable-lesson.json).
