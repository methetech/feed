# Review architecture tradeoffs

Compare concrete architectural alternatives — including keeping the existing design — across ownership, coupling, lifecycle maintenance cost, reversibility, dependency direction, and explicit reopen triggers.

**Best for:** Evaluating repository splits, new services, storage or caching layers, dependency boundaries, framework migrations, or structural refactors before committing. **When not to use:** Localized bug fixes, small internal refactors, or cheap-to-reverse edits inside an existing boundary. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill directory intact when installing through your runtime's Agent Skills mechanism.
2. Supply the observed architectural pain, hard constraints, protected invariants, and candidate designs. Expect a six-axis comparison including Option 0 (retain/refine existing design), honest Pareto trade-offs without fake scalar scores, a rollback path, and explicit reopen triggers.
3. Check the companion [conformance suite](../../evals/review-architecture-tradeoffs/review-architecture-tradeoffs-conformance.README.md) on status-quo comparison and dependency-direction scenarios.

## Example

Evaluating a proposal to turn a deterministic validator into a standalone microservice, the review compares a versioned library, a static build artifact, and a service — showing the service adds network hops and dual ownership without solving a private-state requirement, while recording the exact condition that would justify revisiting a service later.

## Known limitations

An architectural review clarifies options, risks, and rollback paths; it does not benchmark production load or authorize infrastructure provisioning.

## FAQ

### Why must keeping the current architecture always be included as Option 0?

Because proposing only new architectures creates structural bias toward adding layers, repos, or services. Comparing against refining the current owner forces any new complexity to earn its maintenance weight.

### Why avoid weighted single-number scoring tables when comparing architectures?

Arbitrary numeric weights conceal real value trade-offs (for example simplicity vs. throughput) behind false objectivity. Stating Pareto trade-offs plainly lets the human decision owner choose intentionally.

### What is a "reopen trigger" in an Architecture Decision Record?

A concrete observable condition — such as a measured traffic threshold, private server-state requirement, or new consumer contract — that signals when the chosen design should be revisited rather than treated as permanent dogma.

### Can I use this Skill commercially or adapt its ADR template?

Yes, under Feed's [MIT license](../../LICENSE); retain the [bundled MIT notice](LICENSE) when copying the directory. See [the registry record](../../registry/entries/review-architecture-tradeoffs.json) for current evidence.
