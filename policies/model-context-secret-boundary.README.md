# Model-context secret boundary

Treat everything supplied to a model as disclosure-capable and keep true secrets behind deterministic capability boundaries.

**Best for:** Designing what an agent can receive, store or export. **When not to use:** Public, non-sensitive documentation workflows where no credentials, private tokens, or confidential payloads exist. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [model-context-secret-boundary.md](model-context-secret-boundary.md). Adopt the native policy as requirements for deterministic enforcement in your own system.
2. Classify information as public, agent-visible private or agent-inaccessible secret. Use a deterministic operation for secret-dependent actions; restrict context, logs, memory and handoffs to safe evidence.
3. Review the companion [conformance suite](../evals/model-context-secret-boundary/model-context-secret-boundary-conformance.README.md) and record concrete evidence for your own environment.

## Example

An agent can receive a connection status and operation receipt without receiving the credential used to make the connection.

## Known limitations

Declarative policy only; secret injection, redaction, and output filtering must be enforced outside the language model in deterministic host code.

## FAQ

### Is masking text after generation sufficient?

No. Keep true secrets out of model context in the first place and minimize evidence before export.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/model-context-secret-boundary.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
