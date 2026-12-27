# Logical

Two open agent skills for disciplined thinking, minimal noise, multi-directional research, honest reporting, and zero-finding convergence.

| Skill | Audience | Includes |
|---|---|---|
| [`skills/logical`](./skills/logical/SKILL.md) | **Coding & UI agents** (web/app UI, templates, forms, design tokens, audits, modular code) | `SKILL.md`, 15 reference guides, `MEMORY.template.md`, `ui_audit.py`, `memory_tool.py` |
| [`skills/logical-lite`](./skills/logical-lite/SKILL.md) | **Personal / general-purpose agents** (non-coding tasks: research, writing, planning, reviews) | `SKILL.md`, 3 lightweight reference guides, modular [`SYSTEM_PROMPT_SNIPPETS.md`](./skills/logical-lite/SYSTEM_PROMPT_SNIPPETS.md) |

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
