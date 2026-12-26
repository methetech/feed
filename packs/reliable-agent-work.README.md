# Reliable agent work

References-only Pack composing core Feed Skills, rules, prompts, and workflows for scoping work cleanly, reasoning from evidence, diagnosing failures, reducing mechanical repetition, and verifying delivered outcomes.

**Best for:** Day-to-day coding agents, incident responders, and engineering teams building dependable agent work habits without bloat. **When not to use:** Do not unconditionally stuff every member into base system prompts; select procedures by task archetype. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [reliable-agent-work.json](reliable-agent-work.json). Resolve member IDs in order from the registry and inspect each member independently.
2. Inspect member IDs and `useOrder` in the native JSON. Use `scope-and-prioritize-work` and `define-acceptance-criteria` to right-size goals, `evidence-first-repo-work` and `diagnose-and-verify-failures` during execution, and `source-to-delivery-check` plus core rules before declaring completion.
3. Review the companion [conformance suite](../evals/reliable-agent-work/reliable-agent-work-conformance.README.md) and record concrete outcomes for your environment.

## Example

On a broken production build fix, the team scopes the fix cleanly, traces symptoms via `hypothesis-to-evidence`, keeps `claims-require-evidence` active, and verifies the final built output through `source-to-delivery-check`.

## Known limitations

References-only Pack; adds zero execution tools or permissions, and every composed member is released v1.0.0 with `passing` L1/L2 verification (L3–L5 live model benchmarks tracked separately).

## FAQ

### Can I use individual Skills from this Pack without adopting all 12 members?

Yes. Every member keeps independent semantics, licenses, and standalone usability.

### Does this Pack include any private runtime broker or proprietary backend dependency?

No. All 12 members are clean-room `PUBLIC-PRACTICE` resources usable across any agent runtime.

### What is verified right now?

Pack integrity, member resolution, non-widening flags, and DAG invariants pass `L1/L2` (`tests/test_strategic_revision_verification.py`) under [MIT](../LICENSE), and every composed Skill/Prompt member is released v1.0.0 with `passing` L1/L2 verification (L3–L5 live model benchmarks tracked separately). See [registry](../registry/entries/reliable-agent-work.json).
