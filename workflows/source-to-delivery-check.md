# Source to delivery check

**Family:** Workflow
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Use this workflow to verify that a reviewed source change actually reached the built artifact, deployed target, and end-user delivery surface without conflating local edits with live availability.

## Flow

```text
BIND_SOURCE_REVISION -> VERIFY_BUILD_ARTIFACT -> CHECK_INTEGRITY_AND_BOUNDARY -> VERIFY_STAGED_PREVIEW -> VERIFY_LIVE_DELIVERY
```

## 1. BIND_SOURCE_REVISION

Identify the exact source repository, revision or content digest, and scope of change. Confirm no unrelated dirty files or unreviewed drafts are accidentally bundled into the release input.

## 2. VERIFY_BUILD_ARTIFACT

Run the deterministic build or packaging step from the pinned source input and inspect the **actual generated output** (not just source files):

- check exit codes, generated routes/manifests, asset hashes, and dependency closure;
- confirm private or draft source files did not leak into client/public output;
- compare the generated manifest or catalog digest against the expected pinned source digest.

## 3. CHECK_INTEGRITY_AND_BOUNDARY

Before any deployment or visibility change:

- verify licenses, attribution notices, and clean secret-scan results on the exact artifact;
- verify single-file and cumulative disclosure boundaries where public surfaces are affected;
- confirm rollback restores the exact prior artifact without destructive side effects.

## 4. VERIFY_STAGED_PREVIEW

Test the built artifact in an isolated local or preview environment before production cutover:

- exercise canonical routes, direct navigation/refresh, raw/download files, and real 404 negative controls;
- test real interactive behavior and responsive/accessibility basics rather than stopping at HTTP 200.

## 5. VERIFY_LIVE_DELIVERY

Only after separate explicit owner deployment approval:

- verify the live deployed origin serves the exact expected artifact digest (byte-for-byte on manifests/catalogs where applicable);
- confirm external clients/caches refreshed rather than serving stale assets;
- re-check unaffected sibling routes or critical invariants on the live target.

## Stop conditions

Never report a change "live" or "shipped" when only local source edits, local builds, or queued deploy jobs completed. Stop and report exact observed stage if live verification is blocked or shows stale bytes.
