---
name: agent-ready-web-surface
description: Audit and harden public web origins for honest, cache-safe AI agent discovery, Markdown content negotiation, bounded agent search, and verified protocol metadata. Use when preparing or auditing a website, documentation portal, or public web API for machine and agent consumption.
license: MIT
---

# Make a Web Surface Agent-Ready

Design and verify public web origins so software agents and retrieval tools can discover, read, search, and authenticate truthfully without degrading human UX, poisoning shared CDN caches, or inventing unsupported capabilities.

Do **not** use this Skill for private internal services with no web exposure, or to fabricate protocol manifests purely to raise an external readiness score.

## 1. Inventory real capabilities before publishing discovery metadata

Inspect the origin's actual routes, content types, authentication boundary, and caching topology first:

- Classify the surface honestly: **public editorial/content**, **authenticated web application**, **API/MCP/A2A endpoint**, or **transactional commerce**.
- Publish discovery manifests (`llms.txt`, RFC 8288 `Link` headers, `/.well-known/ai-catalog.json`, `/.well-known/api-catalog`, `auth.md`, OAuth Protected Resource Metadata, MCP Server Cards, A2A Agent Cards, or DNS-AID `SVCB` records) **only** for capabilities that genuinely exist and resolve on the target origin or its authoritative service host.
- Never invent stub OAuth servers, dummy MCP endpoints, or synthetic commerce manifests to satisfy inapplicable checklist items.

## 2. Keep Markdown negotiation deterministic and cache-safe

When serving Markdown representations alongside HTML (`Accept: text/markdown`):

- Emit `Content-Type: text/markdown; charset=utf-8` and include `Vary: Accept` on every negotiated route so shared CDNs and browser caches never serve Markdown to human visitors or cached HTML to Markdown callers.
- Ensure front-edge cache keys or `CDN-Cache-Control` policies preserve representation separation across locales and trailing-slash variants.
- Verify that newly deployed static scripts or discovery assets are not masked by long-lived immutable `404` edge cache entries from earlier deployments; purge stale edge entries and re-fetch the live asset URL directly.

## 3. Provide bounded, low-cost search and discovery for agents

Reduce blind full-site crawling by giving agents a direct, bounded query path:

- Expose a lightweight read-only search endpoint (such as `/.well-known/search?q={query}`) backed by prebuilt static indexes or bounded read queries rather than unbounded database scans.
- Declare crawl and usage posture explicitly in `robots.txt` (including `Content-Signal` directives, AI crawler rules, and sitemap references) and keep `llms.txt` concise and canonically linked.
- When delegating protocol discovery across subdomains, ensure DNS-AID `SVCB` records and authorization server `protected_resources` lists include each delegated origin explicitly.

## 4. Preserve private routes, noindex posture, and security headers

Agent readiness must never weaken route containment or privacy controls:

- Respect `X-Robots-Tag: noindex, nofollow`, `Cache-Control: no-store`, and `Content-Security-Policy` on account shells, dashboards, and private routes.
- Keep `auth.md` and RFC 9728 / RFC 8414 / RFC 7591 / RFC 7009 discovery clean, syntactically valid, and free of trailing punctuation or markdown formatting attached to URLs.
- Never expose user session data, internal admin routes, or environment configuration in public catalogs or agent search indexes.

## 5. Verify against the live deployed origin

Local build artifacts do not establish live edge readiness:

- Probe the deployed HTTPS origin directly for both `Accept: text/html` and `Accept: text/markdown`, checking status codes, `Content-Type`, `Vary`, `Link`, cache headers, and body fidelity across primary and localized subpaths.
- Validate every URL advertised in `Link` headers, `ai-catalog.json`, `auth.md`, and DNS-AID records end to end, and report any inapplicable protocol checks transparently rather than masking them.
