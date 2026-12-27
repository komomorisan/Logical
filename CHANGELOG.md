# Changelog

## 1.1.0 — 2026-12-27

- Added root `plugin.json` manifest so the repository installs directly as an Antigravity plugin bundling both `logical` and `logical-lite` (while staying compatible with `skills.sh` / `npx skills add`).

## 1.0.0 — 2026-12-27

- Renamed skill from `logical-ui` to `logical` (with `logical-ignore` suppression directive) under `skills/logical/`.
- Added `skills/logical-lite/` for personal (non-coding) agents, including 3 compact reference guides and modular copy-pasteable `SYSTEM_PROMPT_SNIPPETS.md`.
- Kept repository root free of `SKILL.md` files; structured for `skills.sh` / `npx skills add` discovery.
- Included full `skills/logical` suite: 15 reference guides covering UI component selection, confused pairs, microcopy control, WAI-ARIA/WCAG semantics, visual design systems, responsive layouts, complex app patterns, framework mappings, cross-cutting UX, runtime verification, plan fidelity & honesty, modularity & signal-only comments, AI failure memory (`MEMORY.md`), zero-finding convergence, and multi-directional research — plus `ui_audit.py` and `memory_tool.py`.
