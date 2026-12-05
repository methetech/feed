# Architecture and decision register

Feed is a Lab publication surface for reusable behavior. Blog explains ideas; Source hosts implementations; Feed supplies capability that agents or runtimes load. An MCP server implementation belongs in Source, its intentionally public portable connection definition may belong in Feed, and its explanatory article belongs in Blog.

The Git repository is the auditable source of truth. Native files plus separately versioned Feed metadata will generate deterministic JSON. A database would duplicate this state at bootstrap and is deferred.

## Publication boundary

Feed is a **public-capability boundary**, even while the repository itself remains private during pre-release hardening.

```text
private product / implementation
          |
          | deliberate public requirement or interface
          v
public re-authoring + disclosure review
          |
          v
Feed native artifact + metadata
          |
          | validation / provenance / release approval
          v
public distribution
```

There is no direct synchronization path from private implementation repositories into Feed. Internal source, prompts, runbooks, logs, schemas and operational documents are not publication inputs to copy or mechanically summarize.

The product boundary is defined in [DISCLOSURE_POLICY.md](../DISCLOSURE_POLICY.md). Feed can publish real, useful capability without publishing the non-public implementation that provides a commercial service advantage.

The existing Me the Tech site already implements Blog and Source in its main frontend. Initial recommendation: keep Feed content and metadata here, and implement presentation in that existing web application to reuse navigation and design conventions. This is a design decision, not a deployed integration. No private web source is copied here.

| Decision | Current choice |
|---|---|
| Product / phrase | Feed / Feed Me the Tech |
| Repository | methetech/feed |
| Visibility | Private pre-release staging; committed content must remain safe for eventual public disclosure |
| Target domain | feed.methe.tech; no deployment in bootstrap |
| First family | Native Agent Skills |
| V1 families | Skills, Prompts, Rules, Agents, Workflows, Evals |
| Advanced families | Hooks, Policies, Profiles, Connections |
| Composition | Packs |
| Registry | Git plus generated static JSON |
| Metadata | External sidecars; no mandatory Feed format for native consumers |
| Commands | Invocation/export form, not canonical type |
| Memory | Runtime state, not a Feed artifact |
| Automations | Workflows plus triggers/conditions |
| Public boundary | Deliberate public practice, public interface and public conformance only |
| Internal boundary | Non-public implementation and commercially/security-sensitive know-how stay outside Feed |
| License | MIT for original Feed material; reviewed upstream terms for third-party material |

The bootstrap inspected organization naming, public publication repos and the Lab/Blog/Source pages. No uniform public license was found; none is inferred. Decisions can change through reviewed, dated documentation changes.
