# Feed

**Feed Me the Tech.** Open, portable, evidence-driven resources for AI agents from [Me the Tech](https://methe.tech).

Blog publishes thought. Source publishes code. Feed publishes capability.

Feed helps developers, researchers, and AI agents **reason better**, **work effectively**, **operate responsibly**, **verify outcomes**, and **preserve continuity** across projects and runtimes. Instead of dumping bloated prompt walls into every session, Feed packages focused native Skills, prompts, rules, read-only review roles, workflows, synthetic evaluations, policies, profiles, connections, and references-only Packs — inspect the source, understand the limits, and adopt only what earns its place.

**License: [MIT](LICENSE).** All 146 original Feed v1.0.0 artifacts are open-source under MIT and published in the released catalog (`registry/catalog.json`), including documentation, validation tooling, registry metadata, and synthetic conformance fixtures. L1/L2 structural and contract verification is enforced for every released artifact, while live model runtime benchmarks (`L3–L5`) and runtime compatibility remain tracked separately.

**Browse online at [feed.methe.tech](https://feed.methe.tech):** inspect every MIT artifact directly in the interactive web viewer across [Skills](https://feed.methe.tech/skills), [Prompts](https://feed.methe.tech/prompts), [Rules](https://feed.methe.tech/rules), [Agents](https://feed.methe.tech/agents), [Workflows](https://feed.methe.tech/workflows), [Evaluations](https://feed.methe.tech/evals), [Policies](https://feed.methe.tech/policies), [Profiles](https://feed.methe.tech/profiles), [Connections](https://feed.methe.tech/connections), and [Packs](https://feed.methe.tech/packs). Machine discovery endpoints: [`llms.txt`](https://feed.methe.tech/llms.txt), [`llms-full.txt`](https://feed.methe.tech/llms-full.txt), [`catalog.json`](https://feed.methe.tech/catalog.json), [`inventory.json`](https://feed.methe.tech/inventory.json), and [`atom.xml`](https://feed.methe.tech/atom.xml).

## Start here

Find the right resource by what your agent needs to do better:

- **Reason from evidence & weigh decisions:** [Reason from evidence](skills/reason-from-evidence/README.md), [Research and verify sources](skills/research-and-verify-sources/README.md), [Review architecture tradeoffs](skills/review-architecture-tradeoffs/README.md), [Decision quality Pack](packs/decision-quality.README.md)
- **Execute & verify engineering work:** [Evidence-first repository work](skills/evidence-first-repo-work/README.md), [Diagnose and verify failures](skills/diagnose-and-verify-failures/README.md), [Review code changes](skills/review-code-changes/README.md), [Reliable agent work Pack](packs/reliable-agent-work.README.md)
- **Preserve continuity & coordinate cleanly:** [Resume interrupted work](skills/resume-interrupted-work/README.md), [Context handoff](prompts/context-handoff.README.md), [Coordinate independent work](skills/coordinate-independent-work/README.md), [Task continuity Pack](packs/task-continuity.README.md)
- **Author & evaluate portable guidance:** [Author portable agent artifacts](skills/author-portable-agent-artifacts/README.md), [Evaluate agent guidance](skills/evaluate-agent-guidance/README.md), [Reduce repetitive agent work](skills/reduce-repetitive-agent-work/README.md), [Skill authoring and evaluation Pack](packs/skill-authoring-and-evaluation.README.md)
- **Browse by artifact family:** [Skills](skills/), [Prompts](prompts/), [Rules](rules/), [Agents](agents/), [Workflows](workflows/), [Evaluations](evals/), [Hooks](hooks/), [Policies](policies/), [Profiles](profiles/), [Connections](connections/), and [Packs](packs/).

Every family guide explains how to use its native artifacts, with concrete examples and FAQ. Open the **[complete source inventory](docs/artifact-inventory.md)** for the current source-stage inventory, verification levels, and conformance records.

## How to use

1. Choose the smallest artifact or Pack that solves a concrete recurring failure mode — avoid loading the entire repository unconditionally into every prompt. Check each guide's *When not to use* section before enabling it.
2. Open the artifact guide and inspect the native source. For a Skill, keep the whole native directory (`SKILL.md`, bundled `LICENSE`, and optional files) intact and install through your consumer's documented AAIF Agent Skills workflow.
3. Supply only the context and capabilities explicitly authorized for your task. Feed artifacts do not connect accounts, enforce runtime sandboxes, or grant tool permissions on their own.
4. Test impact honestly (**Feed Labs**): run the companion synthetic [Evaluations](evals/) in blinded baseline-vs-with-Feed trials (`python -B scripts/eval_review.py --blind <artifact-id>`) in an isolated environment and keep failed or blocked runs visible.
5. Retain the MIT copyright and permission notices when redistributing the work.

For a fast practical entry point, use [Evidence-first repository work](skills/evidence-first-repo-work/README.md) for live repository changes, [Context handoff](prompts/context-handoff.README.md) for session continuity, or [Bounded capability design Pack](packs/bounded-capability-design.README.md) when designing an agent tool contract. For a production architecture walkthrough combining bounded read-only audits with SHA-256 preview-then-apply mutations across Google Search Console, GA4, GTM, PageSpeed, Merchant Center, and Business Profile, read the [Google Search Console, GA4, GTM & Merchant Center MCP field guide](https://methe.tech/blog/google-search-console-ga4-gtm-mcp-guide).

## Design

**Native source, one canonical repository.** Each artifact stays in its standard or declarative native format (`SKILL.md` per Agent Skills, plain Markdown for prompts/rules/agents/workflows/policies, schema-checked JSON for profiles/connections/packs/evals). Every family and artifact has a Markdown usage guide; the [Feed website](https://feed.methe.tech) consumes reviewed snapshots of those guides and native source rather than maintaining a second editable copy.

**Instruction economy & explicit verification levels.** More instructions do not automatically produce better agents. Feed separates five concrete evidence levels ([`L1`–`L5`](docs/verification-promotion.md)) so structural checks (`L1`) and contract tests (`L2`) are never misrepresented as blinded runtime performance (`L3`–`L5`). Compatibility declarations remain separate in [compatibility records](docs/compatibility.md).

**Staging inventory vs. release catalog.** The staging registry indexes source drafts and their current evidence. The release-only [catalog](registry/catalog.json) is a separate machine-readable contract requiring approved licensing, passing family-appropriate verification, cumulative disclosure review, and explicit owner release eligibility.

Feed publishes deliberately public engineering practice and public interfaces. Private operational runtimes, credentials, and proprietary multi-agent architectures stay outside the repository under both single-artifact and catalog-level [disclosure controls](DISCLOSURE_POLICY.md).

## FAQ

### Is Feed open source? Can I use it commercially?

Yes. All original Feed material is licensed under [MIT](LICENSE). You may use, copy, modify, merge, publish, distribute, sublicense, and sell copies provided copyright and permission notices remain intact. No trademark permission, warranty, or service access is implied. See [license scope](LICENSE-STRATEGY.md).

### Do I need Git Diff Patcher or a specific AI platform?

No. Feed is vendor- and runtime-neutral. Only [GDP Workspace](skills/git-diff-patcher/README.md) targets the public Git Diff Patcher interface; all other resources apply general software, reasoning, continuity, and evaluation engineering practices across tools.

### Should I load every Feed Skill and Rule into my assistant at once?

No. Loading irrelevant guidance increases context cost, latency, and false triggers. Select only the specific Skill, rule, or Pack matching your active problem and respect its *When not to use* boundaries.

### Where is canonical documentation kept relative to feed.methe.tech?

This repository owns canonical truth: native artifacts, registry sidecars, usage guides, and FAQ sections live here. The website renders a reviewed, digest-verified snapshot rather than an independent copy.

### Why are structural contract passes separated from model runtime claims?

Syntax and schema checks (`L1/L2`) verify file contracts and test coverage, whereas behavioral utility (`L3–L5`) requires blinded, baseline-compared model trials with pinned versions. Feed tracks those levels separately so passing formatting checks never masquerades as runtime lift.

### Why are all 146 artifacts in the v1.0.0 release catalog?

Every artifact in Feed v1.0.0 has passed MIT license approval, clean-room disclosure review, native-format validation (`L1`), and executable contract/conformance binding (`L2`), plus Pack release closure. Structural/contract passing does not claim universal runtime support or live `L3–L5` model lift — those layers remain tracked separately in `compatibility[]` and blinded `eval_review.py` runs.

### Can I contribute a rule, prompt, evaluation, or Skill?

Yes. Start with [Contributing](CONTRIBUTING.md) and our portable authoring guide ([Author portable agent artifacts](skills/author-portable-agent-artifacts/README.md)). Provide original clean-room material with clear failure boundaries, MIT licensing, and falsifiable synthetic tests. Report security issues privately via [Security](SECURITY.md).

## Development

Feed runs 100% locally with Python and standard Git tooling — no hosted CI service is required.

- [Architecture](docs/architecture.md), [artifact model](docs/artifact-model.md), and [standards alignment](docs/standards.md)
- [Compatibility](docs/compatibility.md), [conformance & paired evaluation](docs/eval-review.md), and [verification promotion](docs/verification-promotion.md)
- [Registry design](registry/README.md), [catalog contract](docs/catalog-contract.md), and [website integration](docs/site-integration.md)
- [Publishing process](docs/publishing.md), [public repository readiness](docs/public-repository-readiness.md), [release readiness](docs/release-readiness.md), and [security model](docs/security-model.md)

Run `python -B scripts/check_release_candidate.py` for local staging checks, or `python -B scripts/check_release_candidate.py --public-repo --local-venv` for full reference Skill validation and independent secret scanning.

Created by **Mete Avcı** ([Me the Tech](https://methe.tech)).
