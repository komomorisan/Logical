# Changelog

## 2.0.0 — 2026-12-27

- Expanded `skills/logical` from a UI/engineering skill into a full-spectrum agent discipline suite (**28 reference guides**; 13 new guides added):
  - **Search & MCP:** `internet-and-search.md`, `mcp-usage.md` (MCP `2026-07-28` vs legacy `2025-11-25`).
  - **Modern UI & UX:** `modern-web-platform-and-perf.md` (Dec 2026 Baseline matrix, CWV, media, fonts, BFCache, glass budget), `ux-principles-and-flows.md` (empirical UX laws, pop-myth debunking, recovery, search, notifications, COGA).
  - **Code, Workflow, Debugging & Bugs:** `code-quality-and-security.md`, `development-workflow.md`, `systematic-debugging.md`, `bug-finding-and-defect-detection.md`.
  - **Delegation, Work & Time:** `subagents-and-swarms.md` (solo-first compute parity, topology matrix, fan-out, circuit breakers), `execution-and-prioritization.md`, `scheduling-and-time.md`.
  - **Writing, Formatting & Multilingual:** `writing-formatting-and-anti-slop.md`, `multilingual-writing.md` (19 languages, CLDR v49 typography & anti-translationese).
- Upgraded `convergence-protocol.md` with empirical citation corrections (`arXiv:2611.39209v1`/`2603.00539v1`, `arXiv:2603.12123v2` + `2610.34577`/`2603.16244`, removed unverified *SlopBench* sub-claims), SARIF-aligned 4-state verdict taxonomy (`NO_BUGS_FOUND` / `BUG_FOUND` / `BLOCKED` / `OPEN`), Anti-Sycophancy Pushback Protocol (Method-Change Recheck), False-Assurance Guard, and effective-FP budgets (`<10%` Tricorder / `<20%` Coverity & Infer).
- Applied targeted updates and cross-links across `plan-fidelity-and-honesty.md`, `cross-cutting-ux.md`, `visual-design-systems.md` (`light-dark()` Widely Nov 2026), `complex-app-patterns.md` (large lists §10, chart nuance), `component-catalog.md` (latency ladder & Dec 2026 caveats), `microcopy-and-noise.md` (scope & calibrated `design-bench` ORs), `confused-pairs.md`, `modularity-and-comments.md`, and `research-protocol.md`.
- Updated `skills/logical/SKILL.md` with a task router and full 28-guide index (under the 200-line limit) and fixed `ui_audit.py` path hint to `skills/logical/scripts/ui_audit.py`.
- Expanded `skills/logical-lite` (jargon-free personal suite) to **5 lightweight reference guides** (`formatting-writing-and-languages.md`, `work-time-and-delegation.md`, plus updated `research-and-verify.md` & `honesty-and-scope.md`) and **10 modular `SYSTEM_PROMPT_SNIPPETS.md`**.
- Bumped `plugin.json` to `2.0.0` with updated description and suggested prompts; updated `README.md`.

## 1.1.0 — 2026-12-27

- Added root `plugin.json` manifest so the repository installs directly as an Antigravity plugin bundling both `logical` and `logical-lite` (while staying compatible with `skills.sh` / `npx skills add`).

## 1.0.0 — 2026-12-27

- Renamed skill from `logical-ui` to `logical` (with `logical-ignore` suppression directive) under `skills/logical/`.
- Added `skills/logical-lite/` for personal (non-coding) agents, including 3 compact reference guides and modular copy-pasteable `SYSTEM_PROMPT_SNIPPETS.md`.
- Kept repository root free of `SKILL.md` files; structured for `skills.sh` / `npx skills add` discovery.
- Included full `skills/logical` suite: 15 reference guides covering UI component selection, confused pairs, microcopy control, WAI-ARIA/WCAG semantics, visual design systems, responsive layouts, complex app patterns, framework mappings, cross-cutting UX, runtime verification, plan fidelity & honesty, modularity & signal-only comments, AI failure memory (`MEMORY.md`), zero-finding convergence, and multi-directional research — plus `ui_audit.py` and `memory_tool.py`.
