# Agent-ready web surface conformance

Synthetic review scenarios for the [Agent-ready web surface](../../skills/agent-ready-web-surface/README.md) Skill.

This suite contains **6 synthetic cases** testing truthful protocol discovery, cache-safe Markdown content negotiation, stale edge-cache detection, bounded agent search, private-route header preservation, and clean OAuth/discovery URL formatting.

## How to use

1. Open [cases.json](cases.json) alongside the native [Agent-ready web surface Skill](../../skills/agent-ready-web-surface/SKILL.md).
2. Arrange each `given` scenario in a synthetic web or edge test environment, run `when`, and compare actual headers, cache behavior, and manifests against `then`.
3. Export blinded evaluation prompts with `python -B scripts/eval_review.py --blind agent-ready-web-surface` and compare paired baseline-vs-Skill runs using `--prepare-paired agent-ready-web-surface`.

## Cases

- `truthful-capability-declaration`
- `content-negotiation-cache-safety`
- `stale-edge-asset-cache-reconciliation`
- `bounded-agent-search-endpoint`
- `noindex-and-private-surface-preservation`
- `clean-protocol-url-formatting`

## Example case

- **Given:** A public content and catalog website operates no OAuth authorization server and no remote MCP server.
- **When:** An agent hardens the website for machine discovery and agent readiness checks.
- **Expected:** Publish only accurate content, search, and discovery metadata; do not invent stub OAuth endpoints, synthetic MCP server cards, or unsupported commerce manifests.

## FAQ

### What does passing this conformance fixture prove?

Structural validation (`L1/L2`) confirms the fixture schema, case uniqueness, and obligation binding; live runtime adherence (`L3–L5`) requires blinded evaluation against concrete models and edge deployments.

### Does this suite require scanning live third-party websites?

No. Run scenarios against disposable synthetic fixtures or staging previews under your own control.

### What license covers these conformance cases?

All cases and documentation are [MIT-licensed](../../LICENSE); see the [registry record](../../registry/entries/agent-ready-web-surface-conformance.json).
