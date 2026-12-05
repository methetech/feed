# Feed website integration contract

This document defines the boundary between the Feed content repository and the Me the Tech web application. It records the integration shape without making DNS, deployment or cross-repository mutation claims.

## Product placement

Feed is the third Lab publication surface:

- Blog publishes thought.
- Source publishes code.
- Feed publishes capability.

The intended canonical public origin remains `https://feed.methe.tech`. The main `methe.tech` Lab should present Feed as a sibling of Blog and Source and link into that canonical origin rather than silently inventing a competing `/feed` canonical path.

## Source-of-truth boundary

The Feed repository owns artifact truth:

- native artifact files;
- authoring registry sidecars;
- the deterministic authoring `registry/index.json` inventory;
- the deterministic release-only `registry/catalog.json` public projection.

The website is a consumer. It must not become a second authoring database for Feed artifacts and must not manually copy titles, summaries, compatibility, security, provenance or verification fields into a separate content registry.

Presentation-only copy, translations, layout and SEO shells may live in the web application, but artifact semantics must continue to come from the reviewed Feed data contract.

## Integration requirements

Treat the public Lab, Blog and Source surfaces as the presentation baseline. Consumers must use explicit canonical routes, preserve navigation semantics, and support host-specific rendering and discovery metadata. This design is a requirement, not a claim about deployed behavior or private source structure.

## Feed data contract for the site

The website input is the committed deterministic `registry/catalog.json` projection from this repository. The consumer should be able to render discovery pages without reading arbitrary repository files, consuming `registry/index.json`, or reconstructing staging sidecar relationships itself.

The public catalog contains only `releaseEligible: true` artifacts whose release metadata passes the catalog gates. Release-eligible entries require an approved license with a public identifier, passing verification with non-empty public-safe evidence, and — for Packs — release closure across referenced members. A valid catalog may contain zero artifacts.

For each released artifact, the current public projection provides the reviewed presentation contract:

- artifact ID and family;
- title and summary;
- artifact version and maturity;
- canonical public artifact URL;
- disclosure class;
- authors and approved license metadata;
- compatibility records and limitations;
- security effect declarations;
- passing verification state and public-safe evidence references;
- related artifact IDs only when those related artifacts are also released;
- provenance suitable for public attribution.

Staging-only fields such as native repository paths and release-eligibility flags do not belong in the website contract. Draft-only relationships must not leak into the public projection. Generated output must remain deterministic and free of machine-local paths, credentials, runtime memory and private implementation metadata.

## Source READMEs, FAQ and copy/download

The root and all family README guides are source-owned and consumed by the Me the Tech website build from a reviewed Feed checkout. Never maintain a separate editable site copy. Each Skill guide lives at `skills/<id>/README.md`; every other artifact guide is named `<artifact-id>.README.md` beside its native source. The guides describe the source inventory, not supported catalog releases. Their `## FAQ` sections may be rendered as accessible expandable questions. The original Markdown bytes remain available in a raw source viewer.

An individual native file can be mirrored in a website detail page **only if its entry is in the separately reviewed release-only catalog** and its registry sidecar agrees on ID, family and eligibility. A Skill's main file is not a complete multi-file install. No draft native file or staging-only registry metadata is published through this feature. Copy/download must reproduce the displayed bytes without implying runtime execution, support or installation.

Builds must verify the Feed catalog SHA-256 against the website's pinned catalog and record source file digests for review. A GitHub push does not automatically update a previously deployed static Pages directory; rebuild and redeploy after review.

## Main Lab integration

When implementation begins in the web repository, the Lab landing should evolve from two publication columns to three conceptual siblings: Blog, Source and Feed.

The Feed preview should be driven by reviewed catalog data, not hard-coded artifact cards. A minimal first integration can show a small number of stable or highlighted artifacts and a clear link to `feed.methe.tech`.

The existing Blog/Source semantics should not be weakened to make the layout uniform. Feed cards need artifact-specific signals such as family, maturity, compatibility and verification rather than pretending they are articles or source projects.

## Feed host behavior

Do not implement `feed.methe.tech` by globally replacing `methe.tech` assumptions. Feed should receive an explicit host contract.

The initial canonical route shape is frozen in [the Feed URL and host contract](url-contract.md): family listing/detail routes live directly under `feed.methe.tech`, artifact detail identity is `<family>/<registry-id>`, and `/catalog.json`, `/sitemap.xml` and `/llms.txt` are reserved discovery projections. This URL decision does not itself deploy the host.

Before implementation, still decide and test:

1. which web build/deployment serves `feed.methe.tech`;
2. how the host selects the Feed landing/detail experience;
3. how direct navigation, refresh and edge fallback implement the frozen URL contract;
4. how shared header/footer navigation returns to the main site without confusing canonical origins.

Do not let a generic SPA fallback accidentally present the main homepage at the Feed host root.

## SEO and language boundary

Main-site canonical URLs under `https://methe.tech` must not be reused for Feed pages. Feed pages require their own canonical origin, Open Graph URL, structured-data URLs and sitemap entries tied to `https://feed.methe.tech`.

The main Lab page may include Feed items in its combined Lab discovery schema, but each item URL must point at the canonical Feed origin.

UI chrome may be localized for English and Turkish. Canonical artifact identifiers and native artifact content should not be silently translated or forked merely for presentation. If translated artifact metadata is later supported, it should be an explicit versioned presentation layer that preserves the canonical artifact identity and provenance.

## Delivery boundary

The Feed repository should produce reviewed deterministic data. The website repository should consume that data through an explicit build or deployment input. The transfer mechanism must preserve version identity so a deployed site can identify which Feed revision/catalog it presents.

Do not fetch an unpinned mutable branch at runtime and describe the result as reproducible. Acceptable future mechanisms include a release asset, immutable commit-addressed artifact, deployment input pinned to a Feed revision, or another equally auditable transfer contract.

The MTT consumer provides `npm run sync:feed -- --source <feed-checkout>` to update a digest-bound source snapshot, and the same command with `--check` to detect drift. Its isolated host build consumes that snapshot; the Feed source repository owns all authorable guides. An actual deployment is still a separate reviewed step.

## Safe implementation order

1. Verify the committed release-only Feed catalog remains canonical, schema-valid and consistent with the reviewed staging registry.
2. Implement and test the frozen Feed URL and host contract.
3. Confirm the intended integration target and preserve unrelated work before editing its routing or presentation.
4. Add a catalog consumer with fixture-based tests before wiring live generated data.
5. Add the third Lab publication surface without changing Blog/Source semantics.
6. Add Feed-host routing, canonical metadata, sitemap/LLM discovery and edge fallback.
7. Prove direct navigation and both language shells locally.
8. Make DNS/deployment changes only as a separate, explicitly verified release step.

## Non-goals for this contract

This document does not authorize DNS changes, production deployment, a new database, a marketplace backend, runtime installation behavior, or copying Feed artifacts into the web repository. It also does not claim that `feed.methe.tech` is live merely because the target hostname is documented.
