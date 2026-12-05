---
name: research-and-verify-sources
description: Research changing technical interfaces, standards, and empirical claims using primary sources, version/date anchoring, independent triangulation, and honest uncertainty limits. Use when behavior depends on external APIs, recent specifications, or contested facts.
license: MIT
---

# Research and verify sources

Use this Skill when a task depends on external documentation, evolving APIs, specifications, recent empirical studies, security advisories, or conflicting technical claims.

**When not to use:** Do not run external web research for behavior that is already directly observable in the local repository or runtime, or for timeless textbook fundamentals where searching adds latency without changing the decision.

The core rule is: **match the source to the exact claim, prefer primary sources over paraphrases, anchor every fact to its version and date, and stop searching once additional lookups cannot change the decision.**

## 1. Choose the highest-authority source for the claim

Match evidence type to what you are verifying:

- **Local code behavior** → inspect the actual local source and runtime first, not external docs.
- **External library, CLI, or API contract** → official specification, release notes, source repository, or exact pinned package code.
- **Empirical / scientific claim** → original paper or primary dataset, recording study design, tested scope, and external-validity limits (peer-reviewed paper ≠ preprint ≠ vendor blog ≠ benchmark press release).

Ten blog posts summarizing the same announcement or outdated tutorial count as **one secondary lineage**, not ten confirmations.

## 2. Track three timestamps — and remember recency ≠ authority

Anchor time-sensitive facts explicitly across:

1. **Event time** — when a release, change, or incident occurred.
2. **Source time** — when the document or release note was published.
3. **Observation time** — when you inspected or tested it.

A recent secondary summary or forum post never overrides an older primary specification that is still the normative version. Conversely, bind fast-moving details (CLI flags, API versions, deprecations) to exact version numbers and dates; stale facts are not automatically false, but they lose decision authority until revalidated.

## 3. Triangulate critical claims and watch for blind spots

For high-impact decisions:

- Cross-check across genuinely independent paths (for example, official specification + installed library source + small local reproduction).
- Remember **findability ≠ truth**: top search rank or RAG recall reflects indexing and popularity, not accuracy.
- When verifying a long-standing internal assumption or wiki claim, inspect the primary source *before* reading prior team summaries to avoid anchoring on stale conclusions.
- State explicit search scope whenever something was not found (versions checked, repositories searched, inaccessible paywalls or private sources).

## 4. Resolve contradictions without silent blending

When two sources disagree:

1. Never merge contradictory statements into a smooth compromise.
2. Compare authority, exact version/date, platform applicability, and direct runtime observation.
3. Keep external benchmark or simulation claims bound to their test harness and assumptions; importing an external result is not local reproduction.

## 5. Propagate corrections and stop on bounded completion

- When a previously relied-on source turns out to be wrong or outdated, identify which downstream plans, code comments, or decisions depended on it rather than patching one line silently.
- Stop researching as soon as you have authoritative evidence sufficient for the decision. If verification is unavailable (offline environment, missing access, unpublished behavior), state the exact limit and stay within supported scope rather than inventing APIs or citations.

## Example

A task requires using a newly updated SDK method. A 2024 blog tutorial shows `client.runTask(cfg)` while the installed `v3.2` package throws `TypeError`.

- **Verify primary source:** Inspect installed package type definitions / source and the official `v3.2` migration notes (source time + version).
- **Result:** Confirm the method was renamed to `client.execute(cfg)` in `v3.0`, note any other call sites in the repo affected by the same migration, and stop researching once the local test passes against `v3.2`.

## Completion test

Before acting on researched information, confirm:

1. Material claims trace to primary sources matched to the exact version and environment.
2. Contradictory sources were resolved explicitly rather than blended.
3. Negative findings and external benchmarks state their scope and limits.
4. No unverified API name, flag, citation, or version claim was invented.
