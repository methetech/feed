# Research and verify sources

Research changing technical interfaces, standards, and empirical claims using primary sources, version/date anchoring, independent triangulation, and honest uncertainty limits.

**Best for:** External API/SDK migrations, evolving specifications, recent empirical claims, security advisories, and conflicting technical docs. **When not to use:** Local code behavior directly observable in the working tree or timeless fundamentals where searching adds latency without changing the decision. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No (uses only whatever search or read tools the host runtime already authorizes)
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill directory intact when installing through your runtime's Agent Skills mechanism.
2. Provide the technical claim, target library/version, or contested decision. Expect primary-source verification anchored to event, source, and observation dates, with explicit contradictions and scope limits.
3. Evaluate the companion [conformance suite](../../evals/research-and-verify-sources/research-and-verify-sources-conformance.README.md) on outdated-blog vs. primary-spec scenarios.

## Example

When a 2024 blog tutorial suggests an API signature that fails on installed package `v3.2`, the agent checks the installed package source and official `v3.2` release notes, confirms the renamed method, notes affected callers, and stops researching once verified locally.

## Known limitations

In offline or restricted environments, this Skill cannot retrieve remote documentation; it surfaces exact verification gaps rather than inventing citations or APIs.

## FAQ

### Why is a newer blog post not automatically more reliable than an older specification?

Because recency is not authority. A secondary summary published this week can misread or omit details from an older normative specification that is still the active standard for the installed version.

### Why distinguish event time, source time, and observation time?

Mixing these dates causes stale docs or pre-patch articles to look current. Recording all three makes it clear whether a claim still applies to the exact version you are running today.

### When should the agent stop researching?

As soon as authoritative primary evidence is sufficient to support or falsify the decision, or when further lookups are blocked and cannot materially alter the choice.

### Can this Skill be reused commercially?

Yes, under Feed's [MIT license](../../LICENSE); retain the [bundled MIT notice](LICENSE) with the Skill directory. See [the registry record](../../registry/entries/research-and-verify-sources.json) for current details.
