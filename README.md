<p align="center">
  <img src="https://img.komo.moe/logical-1.png" alt="Logical" />
</p>

<h1 align="center">Logical</h1>

<p align="center">
  <em>"A skillset so good, you'll cry"</em>
</p>

<p align="center">
  Two open agent skills for disciplined thinking, engineering, UI/UX, search/MCP, debugging, optimal delegation, scheduling, anti-slop writing, multilingual naturalness, honest reporting, and calibrated zero-bug verdicts.
</p>

<div align="center">
<table>
<tr>
<td align="center" width="50%">

### `logical`

Coding, UI &amp; full-spectrum agents.
28 reference guides, `MEMORY.template.md`, `ui_audit.py`, and `memory_tool.py`.

```bash
npx skills add komomorisan/Logical --skill logical
```

<a href="./skills/logical/SKILL.md">Read SKILL.md</a>
<br><br>

</td>
<td align="center" width="50%">

### `logical-lite`

Personal / general-purpose agents (jargon-free).
5 reference guides and 10 modular prompt snippets.

```bash
npx skills add komomorisan/Logical --skill logical-lite
```

<a href="./skills/logical-lite/SKILL.md">Read SKILL.md</a> &middot; <a href="./skills/logical-lite/SYSTEM_PROMPT_SNIPPETS.md">Prompt snippets</a>
<br><br>

</td>
</tr>
</table>
</div>

## Install Both or Globally

```bash
# Both skills in the current project
npx skills add komomorisan/Logical --all

# Both skills globally (across projects)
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
