# Logical

Two open agent skills for disciplined thinking, engineering, UI/UX, search/MCP, debugging, optimal delegation, scheduling, anti-slop writing, multilingual naturalness, honest reporting, and calibrated zero-bug verdicts.

| Skill | Audience | Includes |
|---|---|---|
| [`skills/logical`](./skills/logical/SKILL.md) | **Coding, UI & full-spectrum agents** (web/app UI, UX, search, MCP, code/security, dev workflow, debugging, bug finding, subagents/swarms, work, scheduling/cron, formatting, anti-AI-slop, 19 languages) | `SKILL.md`, 28 reference guides, `MEMORY.template.md`, `ui_audit.py`, `memory_tool.py` |
| [`skills/logical-lite`](./skills/logical-lite/SKILL.md) | **Personal / general-purpose agents** (jargon-free: research, writing, formatting, 19 languages, work/time, delegation, honest reviews) | `SKILL.md`, 5 lightweight reference guides, 10 modular [`SYSTEM_PROMPT_SNIPPETS.md`](./skills/logical-lite/SYSTEM_PROMPT_SNIPPETS.md) |

## Install via `npx skills` (`skills.sh`)

Install both skills:

```bash
npx skills add komomorisan/Logical --all
```

Install one skill:

```bash
npx skills add komomorisan/Logical --skill logical
npx skills add komomorisan/Logical --skill logical-lite
```

Install globally (available across projects):

```bash
npx skills add komomorisan/Logical --all -g
```

## Install as an Antigravity Plugin

Clone directly into your global plugins folder (loads both `logical` and `logical-lite` as one bundle you can toggle together):

```bash
# macOS / Linux
git clone https://github.com/komomorisan/Logical.git ~/.gemini/config/plugins/logical
```

```powershell
# Windows (PowerShell)
git clone https://github.com/komomorisan/Logical.git "$env:USERPROFILE\.gemini\config\plugins\logical"
```

## Personal System Prompt Snippets

If your personal assistant does not load skill files, copy only the blocks you need from [`skills/logical-lite/SYSTEM_PROMPT_SNIPPETS.md`](./skills/logical-lite/SYSTEM_PROMPT_SNIPPETS.md) into custom instructions, Projects, Gems, or GPTs.

## Repository Layout

```text
.
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── CHANGELOG.md
├── plugin.json          # Antigravity plugin manifest bundling both skills
└── skills/
    ├── logical/         # Full skill for coding & UI agents
    └── logical-lite/    # Light skill + drop-in prompt snippets for personal agents
```

No skills live at the repository root.

## Local Checks (for `skills/logical`)

Both helper scripts use only the Python 3 standard library:

```bash
# Static HTML/template UI audit (JSON + suppressed rules + CLEAN verdict)
python3 skills/logical/scripts/ui_audit.py <path-or-dir>

# Project failure memory manager & validator
python3 skills/logical/scripts/memory_tool.py init MEMORY.md
python3 skills/logical/scripts/memory_tool.py check MEMORY.md
```

## Contributing & License

See [CONTRIBUTING.md](./CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md). Released under the [MIT License](./LICENSE).
