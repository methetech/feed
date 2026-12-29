# Rules

Concise, durable behavioral invariants and engineering boundaries designed to stay understandable across sessions without bloated checklists.

Choose only the specific Rules governing real invariants in your project rather than pasting all rules blindly into base prompts.

## How to use

Read the native `.md` rule and its completion test, embed scoped rules in project instructions or code-review checklists, and test behavior against the companion synthetic conformance cases.

## Example

Use [Claims require evidence](claims-require-evidence.README.md) to stop premature completion reports, [Constraints survive context loss](constraints-survive-context-loss.README.md) for long tasks, and [Read-only is not unbounded](read-only-is-not-unbounded.README.md) when reviewing inventory tools.

## Source inventory

| Artifact | Purpose |
| --- | --- |
| [A public SDK is a contract consumer, not a service mirror](public-sdk-is-a-contract-consumer.README.md) | Keep public SDKs bound to versioned public contracts, narrow dependencies, explicit credential modes, authority-neutral clients, honest failure semantics, compatibility evidence, and audited final packages. |
| [Activity is not completion](activity-is-not-completion.README.md) | Separate intermediate agent effort (searches, edited files, queued checks, status updates) from verified postconditions while cutting wasteful micro-turns. |
| [Capability discovery is side-effect-free](capability-discovery-is-side-effect-free.README.md) | Keep catalogs, search, descriptor inspection, and compatibility inventory descriptive so discovering a capability never activates its execution runtime by implication. |
| [Claims require evidence](claims-require-evidence.README.md) | Require technical state reports, compatibility statements, negative findings, and completion claims to cite concrete, revision-scoped evidence and keep lifecycle stages distinct. |
| [Composition does not invent authority](composition-does-not-invent-authority.README.md) | Require coordinators and composition layers to preserve downstream authority boundaries rather than silently acquiring execution, proof, credential, approval, mutation, or publication authority. |
| [Consensus is not verification](consensus-is-not-verification.README.md) | Prevent correlated agent reviews, paraphrased summaries, or majority voting from masquerading as independent evidence or overriding policy boundaries. |
| [Consent friction does not rewrite effects](consent-friction-does-not-rewrite-effects.README.md) | Keep factual effect, destructiveness, openness, idempotency, and replay semantics stable while approval and confirmation policy varies independently. |
| [Constraints survive context loss](constraints-survive-context-loss.README.md) | Ensure active user prohibitions, scope bounds, protected invariants, open blockers, and wake conditions survive compaction, resets, and handoffs intact. |
| [Credential ownership is part of the integration contract](credential-ownership-is-part-of-integration-contract.README.md) | Classify BYOK, managed, and local-session integrations by credential owner, execution plane, consent, data crossing, and revocation instead of treating them as interchangeable provider access. |
| [Failed attempts inform next attempts](failed-attempts-inform-next-attempts.README.md) | Capture exact failure mode, classification, and ruled-out premises after every error or falsified experiment so follow-up steps change strategy instead of looping. |
| [Observability does not grant data authority](observability-does-not-grant-data-authority.README.md) | Require explicit data ownership, minimization, export, redaction, retention, correlation, and reader authority before collecting telemetry or evidence. |
| [One canonical runtime owner](one-canonical-runtime-owner.README.md) | Require an explicit runtime and canonical-state owner before adding another repository, package, service, or agent surface. |
| [Platform parity is contract parity, not implementation identity](platform-parity-is-contract-parity.README.md) | Define cross-platform parity by equivalent target, effect, containment, privacy, authority, and failure guarantees rather than identical source code. |
| [Preferences do not rewrite authority](preferences-do-not-rewrite-authority.README.md) | Keep runtime security boundaries, truth/verification rules, and explicit user mandates strictly above personal habits, convenience defaults, and untrusted external text. |
| [Preview-bound cloud mutations](preview-bound-cloud-mutations.README.md) | Bind every agent-mediated cloud, database, DNS, or deployment change to an exact preview digest, scoped autopilot blast-radius limits, verified preconditions, and zero-context secret handling. |
| [Protected source stays out of client artifacts](protected-source-stays-out-of-client-artifacts.README.md) | Protect private implementation at the distribution boundary by allowlisting client dependencies and inspecting final artifacts, not by relying on repository privacy or import conventions. |
| [Read-only is not unbounded](read-only-is-not-unbounded.README.md) | Treat read-only capability as a bounded security contract with exact targets, finite budgets, containment, minimized environment, and fail-closed parsing. |
| [Repetition requires justification](repetition-requires-justification.README.md) | Eliminate blind command retries, redundant test re-runs, ritual multi-turn hoops, and duplicated configs/instructions unless new signal or recovery requires them. |
| [Reversible decisions favor progress](reversible-decisions-favor-progress.README.md) | Calibrate confirmation friction and exploration depth to actual reversibility and blast radius instead of pausing uniformly on safe work or rushing irreversible actions. |

The source inventory is distinct from the [release catalog](../registry/catalog.json). Source drafts are available for inspection and adaptation; catalog eligibility requires separate owner review and verified evidence.

## FAQ

### Are Rules enforced automatically by Markdown alone?

No. Rules specify behavioral expectations for agents and reviewers; security boundaries, filesystem locks, and permissions still require runtime or test enforcement.

### Where do I see the actual source and usage instructions?

Follow the artifact links above for the native file, usage contract, trust summary, companion conformance cases, and per-artifact FAQ.

### Can I use or modify these materials in a commercial project?

Yes. All original Feed material is covered by the [MIT license](../LICENSE). Preserve the copyright and permission notices; external products, services, and marks are not licensed by Feed.

### How do I know whether this is supported in my environment?

Consult the [compatibility guide](../docs/compatibility.md), individual registry record, and explicit verification level (`L1`–`L5`). Do not treat source drafts or format checks as a supported runtime release.
