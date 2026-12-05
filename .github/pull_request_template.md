## Purpose

Describe the public capability, interface, conformance evidence, documentation, or repository maintenance this change provides.

## Disclosure review

- [ ] I read `DISCLOSURE_POLICY.md`.
- [ ] Any distributable artifact is classified as exactly one of `PUBLIC-PRACTICE`, `PUBLIC-INTERFACE`, or `PUBLIC-CONFORMANCE`.
- [ ] This change was authored at the public boundary; it does not copy, summarize, mine, or mechanically transform non-public implementation material.
- [ ] The reconstruction test passes: this change does not materially accelerate reproduction of a non-public product differentiator.
- [ ] The operational-advantage test passes: this change does not expose private algorithms, decision criteria, tuning, production control flow, state semantics, or operational playbooks.
- [ ] The attack-map test passes: this change does not materially reveal private infrastructure, trust boundaries, permissions, exceptions, failure behavior, or unpublished security detail.
- [ ] The substitution test passes: this change publishes useful capability/interoperability rather than transferring implementation know-how that substitutes for a material paid service.
- [ ] The competitor-email test passes: the owner would be comfortable giving this exact diff to a capable external engineering team.

If any box above cannot be checked, stop publication and choose `REAUTHOR_OR_REDACT` or `HOLD_INTERNAL` instead of weakening the checklist.

## Provenance and credit

- [ ] Original/adapted/vendored provenance is explicit.
- [ ] Authors and maintainers are credited appropriately.
- [ ] Upstream source and immutable revision are recorded when applicable.
- [ ] Licensing and attribution obligations have been reviewed.
- [ ] Generated or adapted forms preserve upstream credit.

## Security and execution

- [ ] No credentials, customer material, private endpoints, private source paths, raw operational logs, unpublished vulnerabilities, or restricted environment identities are included.
- [ ] Model-visible instructions contain no secrets or hard authorization logic.
- [ ] Executable files, hooks, scripts, workflows, process launches, filesystem writes, and network effects are declared and reviewed when present.
- [ ] Package paths/references remain contained within their intended root.

## Evidence

List the validation performed, including runtime/version when compatibility is claimed. Public eval evidence must be deliberately selected for release; do not attach an internal regression, adversarial, incident-derived, or exploit-focused corpus merely to satisfy this section.

## Release decision

- [ ] `ALLOW` — disclosure review passed; normal maintainer/release approval is still required.
- [ ] `REAUTHOR_OR_REDACT` — do not merge/release in the current form.
- [ ] `HOLD_INTERNAL` — this material does not belong in Feed.

An `ALLOW` result is not automatic publication authorization and does not change repository visibility.
