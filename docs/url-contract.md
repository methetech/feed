# Feed URL and host contract

This document freezes the first public URL shape for the Feed presentation layer. It defines canonical identity and routing semantics only; it does not claim that `feed.methe.tech` is deployed.

## Canonical origin

The canonical public origin is `https://feed.methe.tech`.

Feed is not canonically published under `https://methe.tech/feed`. The main Me the Tech site may link to Feed or later provide a redirect, but it must not create a second independently indexed Feed content tree.

## Canonical artifact routes

Artifact detail pages use the artifact family plus the exact registry ID:

| Family | Canonical route |
|---|---|
| Skill | `/skills/<id>` |
| Prompt | `/prompts/<id>` |
| Rule | `/rules/<id>` |
| Agent | `/agents/<id>` |
| Workflow | `/workflows/<id>` |
| Eval | `/evals/<id>` |
| Hook | `/hooks/<id>` |
| Policy | `/policies/<id>` |
| Profile | `/profiles/<id>` |
| Connection | `/connections/<id>` |
| Pack | `/packs/<id>` |

The registry ID is the stable URL identity. Titles are presentation text and must not be slugified into a second identity. Family listing pages use the same plural roots, for example `/skills` and `/workflows`. The Feed landing is `/`.

## Identity and mismatch behavior

Registry IDs are globally stable public identifiers. A detail route must resolve both the requested family and ID from reviewed catalog data.

If an ID exists but belongs to a different family, the mismatched route is not silently reinterpreted. Return not-found behavior or an explicit canonical redirect only when the router can prove the intended public target from reviewed catalog data. Do not guess from filenames or titles.

Renaming a title does not change the canonical URL. Changing an artifact ID is an identity migration and requires an explicit redirect/deprecation decision.

## Slash and query behavior

Canonical paths do not end in a trailing slash except `/` itself. A trailing-slash variant may redirect to the canonical no-slash URL.

Tracking, UI-state, filter and language query parameters do not create new canonical artifact identities. Canonical metadata must point back to the clean family/ID route.

## Language boundary

Artifact IDs and native artifact content remain language-neutral identities. The initial route contract does not create parallel `/tr/...` or `/en/...` artifact trees.

UI chrome may localize through the web application's normal language mechanism. A future translated metadata layer may expose translated title/summary presentation while preserving the same canonical artifact ID, provenance and underlying native artifact.

If translated artifact bodies are ever introduced, that is a separate versioned content decision and must not be inferred from localized navigation alone.

## Deprecated and replaced artifacts

A deprecated artifact remains addressable at its existing canonical URL while its registry entry exists. The page should expose deprecation state and a reviewed replacement relation when one exists.

Do not silently retarget an old artifact URL to a semantically different artifact merely to avoid a 404.

## Machine-facing routes

The first presentation contract reserves these host-root discovery endpoints:

- `/catalog.json` — deterministic reviewed website/discovery catalog;
- `/sitemap.xml` — canonical public Feed pages;
- `/llms.txt` — concise LLM-facing discovery overview.

These routes are presentation/discovery projections. The Git repository and reviewed registry remain the authoring source of truth. Do not invent a Feed-specific standards endpoint under `/.well-known/` unless a real interoperability requirement justifies one.

## Direct navigation and fallback

Every canonical artifact URL must survive direct navigation and refresh. Edge/SPA fallback must preserve the requested Feed path and must never substitute the main `methe.tech` homepage at the Feed host.

A route may render only when the catalog revision available to the deployment can resolve it. Unknown or unavailable artifacts fail closed as not found rather than being synthesized from partial repository data.

## Cross-site navigation

The Feed shell may link back to the main Me the Tech Lab, Blog and Source surfaces. Those links must use their canonical `https://methe.tech/...` origins.

The main Lab's Feed preview must link to `https://feed.methe.tech/...` canonical URLs generated from artifact family and registry ID.

## Deployment-version binding

Rendered artifact pages must be attributable to one Feed catalog/revision identity. The site must not fetch a mutable branch at runtime and describe the result as reproducible.

The concrete transfer mechanism remains a deployment decision, but it must preserve an immutable or otherwise auditable Feed revision/catalog identity.

## Non-goals

This contract does not authorize DNS changes, production deployment, artifact installation, package resolution, authentication, marketplace behavior or a new database. It defines URL identity so later systems do not invent conflicting public paths.
