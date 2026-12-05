# Security model

Feed is designed as though the repository may eventually be public. Its current private visibility is an additional safeguard, not the primary confidentiality control.

## Security assumptions

1. **Agent-visible is disclosure-capable.** Anything loaded into an external model can potentially be exposed through user interaction, logs, tool output, prompt injection or surrounding application behavior.
2. **Instructions are not hard authorization.** Security-sensitive permission and enforcement decisions belong in deterministic systems outside the model.
3. **A private Feed repository is not secret storage.** Restricted product implementation and operational material live elsewhere under need-to-know access.
4. **Publication is a one-way reviewed boundary.** There is no automatic private-repository-to-Feed export.
5. **Executable artifacts are software.** Skills with scripts, hooks, mutation workflows, policy engines and connection launch commands require code-level review.
6. **Provenance matters.** Attribution and upstream history are part of both supply-chain integrity and responsible publication.

## Disclosure architecture

Feed accepts only material cleared under [DISCLOSURE_POLICY.md](../DISCLOSURE_POLICY.md):

- `PUBLIC-PRACTICE`
- `PUBLIC-INTERFACE`
- `PUBLIC-CONFORMANCE`

Other material stays outside Feed rather than being marked “private” inside this repository.

If private implementation work motivates a public artifact, use the public re-authoring boundary: start from the intended public behavior/interface and open standards, then write a new implementation-independent artifact. Do not copy or mechanically summarize private source, prompts, runbooks, schemas, logs or operational documents.

## Threats considered

### Accidental commercial disclosure

A syntactically harmless Skill, workflow or eval can still reveal valuable private know-how. Secret scanning cannot detect this class of loss; explicit disclosure review and owner approval are required.

### Prompt and instruction leakage

Do not embed credentials, internal permission structures or confidential business logic in system prompts, Skills, rules or agent definitions and then ask a model not to reveal them.

### Prompt injection and malicious artifacts

Instruction-only files can alter planning and tool behavior. Review intent, scope and outbound references. Treat third-party Skills as untrusted until validated.

### Executable supply-chain risk

Scripts, hooks, workflows and connection launch commands can read files, mutate repositories or reach the network. Inventory executables and dependencies, document required privileges, and prefer bounded/sandboxed execution.

### Package escape

Reject path traversal, package references that escape their declared root, unsafe symlink behavior and unreviewed downloads.

### Provenance and attribution loss

Conversions and adapters must preserve author, source, license and upstream revision information. Do not publish an adapted artifact in a way that obscures who created the original work.

## Repository hygiene

Keep secrets and restricted information out of:

- source and native artifacts;
- examples and fixtures;
- generated indexes;
- test snapshots;
- commit messages;
- CI logs and scanner output;
- issues and public review comments.

Do not encode a detailed inventory of private product internals into a public denylist. Internal review tooling may be stricter than the public policy without revealing what it is protecting.

## Review levels

Instruction-only artifacts still require disclosure and prompt-injection review.

Artifacts with executable behavior, mutation authority, network access, policy enforcement or external process launch require stronger review covering:

- executable inventory;
- dependency provenance;
- filesystem scope;
- network scope;
- permission requirements;
- sandbox expectations;
- failure behavior;
- transitive Pack contents.

A declared “safe” flag is not evidence.

No trust, signature-verification or isolation system is implemented merely by this documentation. Future signing and provenance work must describe actual deployed controls rather than aspirational badges.
