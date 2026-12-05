# Clean-room public re-authoring

Feed is allowed to learn from real engineering work. It is not allowed to become a textual export of private implementation.

This guide defines the working method for turning recurring lessons discovered in private/live systems into public-safe Feed artifacts.

## 1. Observe the real system privately

When an artifact is motivated by an existing product or repository, review the actual current implementation and relevant uncommitted state rather than relying on old handoffs, screenshots, or memory.

This private observation phase may identify:

- recurring failure modes;
- useful engineering invariants;
- missing public contracts;
- reusable review questions;
- generic safety practices;
- public conformance claims worth testing.

Private observation evidence stays on the private side of the publication boundary.

## 2. Extract the invariant, not the implementation

Write down the candidate lesson without copying source text, private prompts, internal schemas, thresholds, state-machine names, topology, routing logic, tuning, identifiers, or operational playbooks.

A good candidate survives removal of product-specific nouns.

For example, a general invariant such as “a read-only capability still needs time, output, path, and environment bounds” can be publicly useful without disclosing the implementation that motivated it.

If the value disappears when the private mechanism is removed, it is probably not a Feed artifact.

## 3. Run the disclosure tests before authoring

Apply the tests in `DISCLOSURE_POLICY.md` to the candidate concept, not only to the final wording.

Stop when the concept itself would materially:

- accelerate reconstruction of a protected differentiator;
- expose production decision criteria or tuning;
- reveal an attack map or hidden trust boundary;
- substitute implementation knowledge for a paid service;
- fail the competitor-email test.

Do not attempt to “sanitize” a concept whose useful value is the secret itself.

## 4. Re-author from the public abstraction

Create a new artifact from:

- the public behavior or outcome;
- applicable open standards and public documentation;
- general engineering reasoning;
- synthetic examples and fixtures.

Do not paraphrase a private file section-by-section. Do not preserve private structure merely with renamed identifiers. The public artifact should stand on its own even if the private implementation were never shown to its reader.

## 5. Keep provenance honest without pointing back into private source

For original Feed work motivated by internal engineering, registry provenance may state that the artifact is original clean-room public re-authoring and describe the public authoring boundary.

Do not put private repository paths, private commit hashes, internal source symbols, private URLs, or secret-bearing review evidence into public registry metadata merely to prove provenance.

The private review system may retain stronger internal evidence separately.

## 6. Use synthetic public conformance evidence

When an artifact benefits from evals, build public fixtures from invented identities, paths, revisions, credentials, sessions, and payloads.

Public conformance should prove the public claim. It should not export the internal regression corpus, incident history, exploit bank, production logs, or private edge-case inventory.

## 7. Scan the finished artifact for structural leakage

Review more than obvious secrets. Look for:

- private product/repository names that are unnecessary to the public practice;
- absolute machine paths;
- internal URLs or hostnames;
- private class/function/schema names;
- exact internal error codes or state names when they are not public contracts;
- thresholds, weights, timing constants, scoring formulas, or routing rules;
- architecture-specific ordering that would make reconstruction materially easier;
- examples copied from real user or production state.

A secret scanner cannot decide this class of disclosure.

## 8. Preserve semantic honesty

Do not weaken a protected runtime control into a public prompt and call it equivalent. Do not claim a generic rule implements the security property that inspired it.

Feed artifacts describe reusable public capability. Product runtimes remain responsible for actual enforcement, orchestration, optimization, state, and reliability.

## 9. Release requires a second boundary decision

Passing clean-room authoring review makes an artifact eligible for Feed staging. It does not make the artifact released.

Licensing, compatibility evidence, security review, public-eval selection, and owner approval remain independent gates. `releaseEligible: false` is the correct state until those gates are deliberately closed.

## Reviewer completion test

Before accepting a live-code-motivated artifact, verify all of the following:

1. real current behavior was observed privately when that was necessary to understand the lesson;
2. the public artifact was newly authored from a generic/public invariant rather than transformed from private source;
3. product-specific reconstruction value was deliberately removed;
4. examples and evals are synthetic;
5. no private paths, symbols, topology, credentials, thresholds, or operational evidence remain;
6. the artifact is still genuinely useful after those removals;
7. a separate release decision is still required.

This process is intentionally asymmetric: Feed can benefit from lessons learned while the implementation that created those lessons remains protected.
