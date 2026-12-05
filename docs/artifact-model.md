# Artifact model

Feed artifact families describe semantics, not confidentiality. Every artifact must independently pass the [disclosure policy](../DISCLOSURE_POLICY.md).

| Family | Meaning | Native / semantic boundary |
|---|---|---|
| Skill | How to perform a class of tasks | Native `SKILL.md` plus optional resources |
| Prompt | Perform this task now | User-invoked template |
| Rule | Behave this way in a scope | Guidance, not enforcement |
| Agent | Which specialist performs work | Role, tools and context expectations |
| Workflow | In what sequence work happens | Steps, transitions, triggers and conditions |
| Eval | How behavior is verified | Fixtures, properties and reproducible results |
| Hook | Deterministic lifecycle action | Executable review required |
| Policy | Enforced permission decision | Must identify enforcement runtime and failure behavior |
| Profile | Runtime preset | Not a generic public configs category |
| Connection | Access to an external capability | No credentials or private endpoints |
| Pack | Composition of several artifacts | Preserve member licenses and semantics |

## Publication boundary by family

The following rules apply before format-specific validation.

### Skills

Publish an intentionally public procedure or the safe use of a deliberately public capability. Do not encode non-public algorithms, decision criteria, hidden control flow or implementation-specific operational knowledge merely because Markdown is easier to distribute than source code.

### Prompts

Publish reusable user tasks. Do not publish hidden production system prompts, supervisor/coordinator prompts, private decision prompts or prompts whose wording itself contains commercially or security-sensitive logic.

### Rules

Publish generic or deliberately public behavioral guidance. A Rule is not the place for confidential permission structure, hidden exceptions, bypass knowledge or private enforcement logic.

### Agents

Publish role contracts that are safe for any reader to inspect. Do not export a production agent's private orchestration instructions, hidden delegation logic or internal operating context.

### Workflows

Publish reference flows and reusable public automations. Do not reconstruct private production control flow, state machines or operational playbooks as a diagram or portable workflow.

### Evals

Publish evidence needed to establish a public contract or useful reproducibility. Keep private regression, adversarial, abuse, incident-derived and exploit-focused corpora outside Feed unless an explicit release decision makes a specific subset public.

### Hooks, Policies, Profiles and Connections

Treat these as higher-risk because they often contain executable behavior, permissions, tuning or environment detail. Publish generic/synthetic examples or deliberate public interfaces only. Never include credentials, private endpoints, internal infrastructure identity, private tuning parameters, confidential exceptions or bypass paths.

### Packs

A Pack inherits the highest disclosure and execution risk of any member. Every transitive member must already be disclosure-cleared; packaging is not a way to bypass review.

## Structural rules

Manifests and schemas describe artifacts rather than becoming equivalent homepage categories. Reference knowledge may live with a Skill; session memory must not be published. Supporting scripts do not automatically turn a Skill into a Source project, but substantial independent software belongs there.

A Skill remains usable without Feed metadata. Preserve its scripts, references and assets; do not flatten it into a prompt or silently expand tool permissions.

Native-format validity is necessary but not sufficient. An artifact can be perfectly valid and still be ineligible for Feed because it fails the disclosure boundary.
