# Hooks

Lifecycle integrations that respond deterministically to a declared client or build event (such as a pre-change check or post-edit schema guard).

Use this family only when deterministic event-driven validation is warranted and portable enough to audit safely.

## How to use

This directory is currently intentionally empty (`0` registered Hook artifacts). Feed avoids shipping unverified shell/client hooks because hook execution schemas differ across editors and scripts outside `scripts/` fail Feed's public containment boundary until cross-runtime sandboxing is verified. Before proposing a Hook later, specify exact triggers, finite budgets, non-networked behavior, deterministic exit handling, and negative abort tests.

## Example

A future reviewed `post-edit-json-validation` Hook could reject invalid JSON edits deterministically without modifying files automatically, touching external networks, or running arbitrary shell commands — documented here only as a future design boundary.

## Source inventory

There are no registered native Hook artifacts yet. Keeping `hooks/` intentionally empty protects adopters from broken cross-client stubs and unreviewed executable surfaces.

The source inventory is distinct from the [release catalog](../registry/catalog.json). Any future Hook requires L4 bounded execution tests before promotion.

## FAQ

### Why are there zero Hooks in Feed today when 10 other families are populated?

Executable hooks introduce higher supply-chain and cross-client divergence risk than static Markdown/JSON artifacts. Rather than inflating counts with unportable stubs, Feed keeps `hooks/` cleanly reserved until deterministic cross-client checks are warranted.

### Can I safely build deterministic validation without client Hooks?

Yes. Most repository invariants are enforced more reliably via tested local validation scripts (`scripts/`), schema checks, and pre-release gates than editor-specific hook wrappers.

### Where do I follow Hook proposals and compatibility rules?

Consult the [artifact model](../docs/artifact-model.md), [security model](../docs/security-model.md), [compatibility guide](../docs/compatibility.md), and [contribution guide](../CONTRIBUTING.md).

### What license covers this guide and future original Hooks?

All original Feed documentation and artifacts are covered by the [MIT license](../LICENSE); preserve copyright and permission notices if adapting or contributing.
