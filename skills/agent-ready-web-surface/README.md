# Agent-ready web surface

Audit and harden public web origins for honest, cache-safe AI agent discovery, Markdown content negotiation, bounded agent search, and verified protocol metadata.

**Best for:** Public websites, documentation portals, developer platforms, and web applications adding machine discovery (`llms.txt`, `Link` headers, `ai-catalog.json`, Markdown negotiation, `/.well-known/search`, `auth.md`, or DNS-AID). **When not to use:** Closed internal services without HTTP web surfaces, or attempts to fabricate unsupported OAuth, MCP, or commerce manifests merely to inflate external scanner scores. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill directory (`SKILL.md` and bundled `LICENSE`) together and install it via your runtime's documented Agent Skills workflow.
2. Classify the target origin's real capabilities first, add cache-safe Markdown negotiation (`Vary: Accept`), bounded search (`/.well-known/search`), and only truthful protocol discovery manifests, then verify headers and responses on the live deployed origin.
3. Review the companion [conformance suite](../../evals/agent-ready-web-surface/agent-ready-web-surface-conformance.README.md) and run blinded comparisons with `python -B scripts/eval_review.py --blind agent-ready-web-surface`.

## Example

A bilingual content and catalog site adds `Content-Signal` rules, `Vary: Accept` Markdown negotiation, a zero-database `/.well-known/search` endpoint backed by static search indexes, and truthful `ai-catalog.json` metadata — while purging a stale edge-cached `404` on `/webmcp.js` and omitting fake OAuth metadata because the site has no OAuth server.

## Known limitations

Defines architectural and verification discipline only; CDN cache behavior, DNS propagation, and HTTP header delivery must still be tested against the actual deployed edge environment.

## FAQ

### Should every website publish OAuth, MCP Server Card, or commerce manifests to reach 100%?

No. Only publish protocol metadata for capabilities the origin genuinely operates. Fabricating non-existent OAuth or MCP endpoints misleads clients and violates truthful discovery.

### Why is CDN cache separation critical for Markdown content negotiation?

Without `Vary: Accept` or distinct edge cache rules, a CDN can cache the first Markdown response and serve raw Markdown to human browsers — or cache an early `404` or HTML page and serve it to agents requesting `Accept: text/markdown` or WebMCP scripts.

### Can I reuse and adapt this Skill commercially?

Yes. Feed's [MIT license](../../LICENSE) permits commercial and non-commercial use, modification, and redistribution when the [bundled MIT notice](LICENSE) is preserved. Inspect the [registry record](../../registry/entries/agent-ready-web-surface.json) for verification scope.
