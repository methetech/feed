# Compatibility

Feed separates **native format conformance** from **verified execution in a specific AI client or harness**. Validating a `SKILL.md` with `skills-ref` proves structural compliance with the Agent Skills specification; it does not prove that a particular assistant installs, activates, or follows the Skill reliably.

## Five compatibility evidence states

When evaluating or reporting compatibility for a target runtime and version, distinguish these five concrete levels:

| Evidence level | Meaning | Registry `status` mapping (`0.1-draft`) |
|---|---|---|
| **Format compatible** | Native file structure and frontmatter match the target open standard (e.g., Agent Skills via `skills-ref 0.1.1`). | `native` (explicitly scoped in `limitations` as format validation only) |
| **Installation verified** | Complete artifact directory/file installs cleanly through the consumer's documented mechanism (e.g., native directory copy or `gh skill install`). | `native` or `adapted` (with installation evidence noted) |
| **Activation observed** | Target runtime discovers and activates the artifact on relevant tasks without excessive false triggering. | `partial` or `native` (with runtime/version noted) |
| **Behavior evaluated** | Target runtime/model version was evaluated on blinded synthetic conformance or paired baseline tasks. | `native` / `adapted` / `partial` (referencing exact evaluation record) |
| **Not tested** | Compatibility with this runtime has not been tested. | `untested` (or omitted from `compatibility[]`) |

Use `unsupported` explicitly when a runtime cannot preserve required semantics.

## Semantic preservation rules

- Do not downgrade a **Policy** into a casual prompt and claim equivalent enforcement.
- Do not convert a deterministic **Hook** into a model suggestion and claim identical lifecycle guarantees.
- Do not invent synthetic runtime adapters for unsupported hosts; be explicit about manual steps, semantic loss, and prerequisites.
- An empty `compatibility: []` array on a provider-neutral Rule, Prompt, Policy, or Workflow means no runtime-specific evidence is declared — never universal support or incompatibility.

## Ecosystem targets

Potential consumers include AAIF Agent Skills hosts (Claude Code, Codex, Cursor, Copilot, Gemini CLI, Antigravity), Agent Plugins 1.0 bundles, MCP clients (including future MCP Skills Extension `SEP-2640` consumers), and `gh skill` workflows. Each consumer's exact version and tool permissions must be verified independently rather than assumed from documentation alone.
