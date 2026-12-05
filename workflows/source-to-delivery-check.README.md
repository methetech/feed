# Source to delivery check

Five-stage verification workflow (`BIND_SOURCE_REVISION -> VERIFY_BUILD_ARTIFACT -> CHECK_INTEGRITY_AND_BOUNDARY -> VERIFY_STAGED_PREVIEW -> VERIFY_LIVE_DELIVERY`) connecting local edits to live availability.

**Best for:** Shipping static sites, catalogs, packages, and compiled builds where local source edits can drift from built or deployed outputs. **When not to use:** Do not invoke full live-delivery stages when working purely on unbuilt draft experiments before build or release intent. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [source-to-delivery-check.md](source-to-delivery-check.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Bind exact source commit/digest; run deterministic builds and inspect generated bundle output (not just source); check licenses, secrets, disclosure boundaries, and rollback; test interactive preview routes including 404s; and verify live host digests only after separate owner deploy approval.
3. Review the companion [conformance suite](../evals/source-to-delivery-check/source-to-delivery-check-conformance.README.md) and record concrete outcomes for your environment.

## Example

Before deploying a static catalog host, verifying generated `.dist/` JSON digests, raw Markdown download responses, direct deep-link refreshes, and a real missing-route 404 catches broken host fallback config before live cutover.

## Known limitations

Does not trigger builds or deployments automatically; enforces honest stage distinction without granting push or publish rights.

## FAQ

### Does an HTTP 200 on the landing page complete stage 4 or 5?

No. Stage 4 checks direct nested routes, downloads, interactive scripts, and real 404 negative controls; stage 5 compares live served manifest digests after deployment.

### Can a workflow agent run stage 5 production deploys automatically?

Never. Explicit owner authorization is required before any deploy, push, or visibility flip.

### Is this workflow verified and MIT licensed?

Declarative `L1/L2` contract verification is `passing` (`tests/test_strategic_revision_verification.py`), [MIT-licensed](../LICENSE). See [registry](../registry/entries/source-to-delivery-check.json).
