# Security

Report vulnerabilities privately. Use GitHub private vulnerability reporting if enabled for this repository. Otherwise contact the published Me the Tech technical support channel at support@methe.tech (see [Contact](https://methe.tech/contact)). Use a clear subject such as Feed security report; share only the information needed to reproduce the issue. Never publish exploit details, credentials or personal data in a public issue. No response-time guarantee is implied.

Feed follows a **safe-to-open** repository discipline: private visibility is defense in depth, not a reason to store confidential product material. See [DISCLOSURE_POLICY.md](DISCLOSURE_POLICY.md).

Do not commit credentials, infrastructure identities, raw operational logs, unpublished vulnerabilities, customer data or other restricted material. If a secret is exposed, revoke or rotate it first, coordinate containment privately, preserve enough evidence to understand the exposure, and review Git history and generated outputs; deleting the latest file does not erase prior disclosure.

Treat model-visible instructions as disclosure-capable rather than secret storage. Authorization, privilege boundaries and other hard security controls must be enforced outside the language model.

Review executable helpers, hooks, workflows and connection launch commands as code. Validate package containment, outbound network behavior, dependencies and filesystem effects. See [the security model](docs/security-model.md).
