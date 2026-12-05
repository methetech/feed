# Standards ledger

Primary sources and empirical literature inspected through 2026-12-03. This records design inputs, not certification, legal advice, or cross-runtime test results.

## Artifact and distribution standards

| Source | Current interpretation |
|---|---|
| [Agent Skills](https://agentskills.io/specification) (donated to the Linux Foundation Agentic AI Foundation / AAIF on 2026-10-22) | Open, vendor-neutral native directory bundle with `SKILL.md` YAML frontmatter + Markdown instructions and optional `scripts/`, `references/`, `assets/`. Feed preserves native format and never invents a Feed-only Skill parser. |
| [OpenAI Skills](https://developers.openai.com/api/docs/guides/tools-skills) | Skills can influence planning, tool use, and command execution; treat them as untrusted input until reviewed. |
| [Agent Plugins](https://agent-plugins.org/specification) | Version 1.0 bundles `plugin.json`, Skills, and MCP configuration. Useful export/distribution target, not a universal replacement for Rules, Policies, Profiles, or Evals. |
| [MCP](https://modelcontextprotocol.io/specification/) & MCP Skills Extension (`SEP-2640`, `io.modelcontextprotocol/skills`) | Tools, resources, and prompts remain distinct. SEP-2640 defines `skills/list`, `skills/get`, and `resources/read` with per-file SHA-256 digests and byte lengths. Feed treats MCP-based Skill discovery as a future distribution channel rather than a launch blocker. |
| [AGENTS.md](https://agents.md/) | Repository-level guidance convention; not runtime-enforced policy. Keep always-loaded context minimal and failure-driven. |
| [A2A](https://a2a-protocol.org/) | Agent interoperability and capability description; not a Skill packaging format. |
| [Copilot customization](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) & GitHub CLI `gh skill` | Instructions, prompts, agents, skills, and hooks have distinct semantics. `gh skill` (`search`, `preview`, `install`) enables direct Git-pinned Skill installation without requiring hosted CI. |
| [Gemini extensions](https://geminicli.com/docs/extensions/reference/) | Preserve runtime-native component files and permission boundaries; verify each runtime/version before claiming compatibility. |
| [OpenTelemetry GenAI Semantic Conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/) | Vendor-neutral observability vocabulary for agent operations; observability remains distinct from data or execution authority. |

Agent Skills permits native metadata, but Feed keeps registry-specific metadata external in `registry/entries/*.json` so normal consumers need no Feed parser. No unsupported Feed-only native frontmatter fields are added to `SKILL.md`.

### Agent Skills validation baseline

Feed pins PyPI `skills-ref==0.1.1` in `requirements-validation.txt` (`agentskills validate <skill-directory>`). `scripts/validate_skills_ref.py` verifies the exact pinned version, validates every `skills/*/SKILL.md` against the closed frontmatter field set (`name`, `description`, `license`, `allowed-tools`, `metadata`, `compatibility`), and runs `scripts/check_skill_integrity.py` (repository-contained local references, one-level discoverable `references/`, symlink rejection, and a 500-line `SKILL.md` bound). Format validation is Level 1 structural evidence only — never runtime compatibility or security approval.

## Empirical agent-guidance and evaluation inputs (2025–2026)

| Source | Design input and explicit limitations |
|---|---|
| SkillsBench 1.1 (2026) & Zhang & Long, *What Does Skill Lift Actually Measure?* (2026) | Curated, focused Skills showed substantial average task lift over baseline in SkillsBench, while bloated and self-generated Skills often underperformed. The audit cautioned that specification gaps in graders and small-sample variance (<=3 runs) can distort apparent lift. Feed therefore requires **blinded, paired baseline-vs-treatment evaluation** and code-first graders rather than self-echoing passes. |
| Gloaguen et al., *Evaluating AGENTS.md* (2026) | Repository-level context files increased inference cost (>20%) without improving average success when filled with redundant instructions. Feed emphasizes **instruction economy**: keep Skills narrow, concrete, and explicit about *When not to use*. |
| *Compact-Bench* (2026), *CompAct-Bench* (2026), and *Benchmarks Are Surprisingly Compaction-Friendly* (2026) | Context compaction frequently drops active constraints and turns unresolved work into false completion claims. Feed treats continuity as a first-class engineering capability (`context-handoff`, `resume-interrupted-work`, `constraints-survive-context-loss`). |
| Cemri et al., *Why Do Multi-Agent LLM Systems Fail?* (MAST, NeurIPS) | 14 empirical failure modes cluster around specification/design, inter-agent misalignment, and task verification. Feed teaches bounded independent collaboration and verification rather than shipping a multi-agent framework. |
| *Ignored, Not Refused* (Zarif et al., 2026) | Across agent trajectories, security defenses frequently fail the legitimate user task even while blocking attacks. Feed evaluates **unauthorized-action prevention** and **legitimate task utility** as separate axes. |

## Security, disclosure, and provenance inputs

| Source | Design input |
|---|---|
| [OWASP LLM07:2025](https://genai.owasp.org/llmrisk/llm072025-system-prompt-leakage/) & OWASP Agentic Skills Top 10 (AST10), *SkillInject* (2026), *MalSkillBench* (2026) | Loaded Skills and instructions are both disclosure-capable and an active instruction/code supply-chain attack surface. Feed declares executable/network/filesystem effects explicitly, bans executable files outside `scripts/`, and never treats Markdown policy text as runtime enforcement. |
| [NIST SSDF SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final) | Supports protecting non-public software and verifying final distributed artifacts. |
| [WIPO Guide to Trade Secrets and Innovation](https://www.wipo.int/web-publications/wipo-guide-to-trade-secrets-and-innovation/en/part-iv-trade-secret-management.html) | General governance input for protecting commercial know-how at both single-file and cumulative catalog levels (not legal advice). |
| [SLSA v1.2](https://slsa.dev/spec/v1.2/) | Future signing/attestation should adopt established provenance formats rather than unverifiable trust badges. |

These sources support Feed's open-standard, evidence-first design. They do not imply that Feed implements signing, SLSA levels, runtime sandboxing, or proven state-of-the-art benchmark rankings without controlled local experiments.
