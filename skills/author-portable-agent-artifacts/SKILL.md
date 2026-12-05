---
name: author-portable-agent-artifacts
description: Author concise, vendor-neutral Skills, prompts, rules, agents, workflows, and packs that follow open standards, respect instruction economy, avoid configuration smells, and stay safe for public reuse. Use when creating or refactoring reusable agent resources.
license: MIT
---

# Author portable agent artifacts

Use this Skill when creating, reviewing, or refactoring reusable Skills, prompts, rules, agents, workflows, policies, profiles, or Packs intended to travel cleanly across projects, models, and agent runtimes.

**When not to use:** Do not run a full portable-packaging process for a throwaway one-shot chat message or a private, single-machine scratch script that will never be shared or reused.

The core rule is: **write the smallest concrete, standard-compliant artifact that solves a real recurring failure mode — with clear boundaries on when NOT to use it, zero hidden vendor lock-in, and verifiable conformance cases.**

## 1. Check existing owners before creating a new artifact

Avoid catalog sprawl and competing instructions:

1. Verify whether an existing Skill, rule, prompt, or section already owns the behavior.
2. Confirm the right artifact family by semantics:
   - **Skill** — multi-step procedure (`SKILL.md` + optional `references/`, `scripts/`, `assets/`).
   - **Prompt** — focused user-invoked task template.
   - **Rule** — short persistent behavioral invariant (guidance, not runtime enforcement).
   - **Agent** — bounded specialist role contract.
   - **Workflow** — ordered multi-step process with transitions and stop conditions.
   - **Policy / Profile / Connection / Pack** — declarative contracts or references-only compositions.
3. Never invent a proprietary Skill parser or non-standard frontmatter fields when an open standard (such as AAIF Agent Skills) applies.

## 2. Practice radical instruction economy

Long, bloated context files routinely increase token cost while degrading adherence:

- **Progressive disclosure:** Keep always-loaded metadata (`name`, `description`) razor-sharp so runtimes load full instructions only when relevant. Keep `SKILL.md` focused and well under 500 lines; move deep optional tables or reference checklists to one-level `references/` files linked directly from `SKILL.md`.
- **Do not repeat what models already know:** Focus on non-obvious boundaries, failure modes, decision criteria, and concrete examples.
- **Always declare "When not to use":** Explicit negative triggers prevent over-activation and ritual ceremony on trivial tasks.
- **Avoid multi-tier duplication:** Do not copy global rules verbatim into every Skill or prompt — reference or compose them instead so instructions cannot drift and contradict each other.

## 3. Prefer positive operational criteria over long negation blacklists

Negative-only prohibition lists ("never do X, Y, Z...") often cause rebound errors or push models into equally bad secondary clichés.

- Reserve direct, unconditional wording for hard integrity, security, and truth invariants (**P0**).
- Frame engineering heuristics with clear context and rationale (**P1**), and treat syntax/style signals as diagnostics (**P2**) rather than blanket bans.
- Distinguish **advisory conventions** ("prefer X") from **enforceable security boundaries** — never claim a Markdown rule enforces runtime permissions.

## 4. Keep artifacts portable and clean-room safe

- **Substrate neutrality:** Express behavior in vendor-, model-, and OS-neutral terms. Keep host-specific UI metadata (such as client display YAML) strictly optional and non-authoritative.
- **No environment leakage:** Never embed machine-local paths, private URLs, personal personas, credentials, internal product topology, or real user data.
- **Library-root resolution:** Reference bundled files by clean relative paths inside the artifact directory; never allow untrusted workspace files with colliding names to shadow authoritative guidance.
- **Provenance and licensing:** Declare explicit license (`MIT` for original public work, or verified upstream license + attribution for adapted work) and keep standalone notices with multi-file bundles.

## 5. Pair every artifact with falsifiable conformance cases and a retirement rule

An artifact without behavioral tests is an untested opinion:

1. Write concise synthetic conformance cases covering core obligations, negative/fail-closed paths, and at least one "when not to use" or boundary case.
2. Record a clear usage contract in the companion README: problem solved, when to use, when not to use, expected inputs/outputs, trust/effects summary, example, known limitations, and specific FAQ.
3. Plan for **abstraction debt and mortality**: if exceptions pile up faster than clarity, or if newer models no longer need the guidance in paired baseline evals, narrow, split, or retire the artifact.

## Example

A team wants to publish a 900-line "Ultimate Engineering Mega-Skill" containing coding style, git workflow, security policies, personal shortcuts, and company server URLs.

- **Refactor:** Remove internal URLs and personal habits; split the genuinely reusable procedures into small, focused Skills (each <= 150 lines) with explicit *When not to use* sections, standard `name`/`description`/`license` frontmatter, companion synthetic evals, and a references-only Pack that composes them without duplicating text.

## Completion test

Before publishing or registering an agent artifact, verify:

1. No existing artifact duplicates its responsibility, and its family matches its semantics.
2. Native format passes its standard validator (e.g., `skills-ref` for Skills) with no unsupported frontmatter keys.
3. Both *When to use* and *When not to use* boundaries, trust/effect declarations, license, and synthetic conformance cases are present.
4. The artifact stands on its own without private product context, local paths, or vendor lock-in.
