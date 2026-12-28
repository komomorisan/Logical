<p align="center">
  <img src="https://img.komo.moe/logical-1.png" alt="Logical" />
</p>

<h1 align="center">Logical</h1>

<p align="center">
  <em>"A skillset so good, you'll cry"</em>
</p>

<p align="center">
  Five open agent skills for disciplined thinking, engineering, UI/UX, web search &amp; deep research, MCP, debugging, optimal delegation, scheduling, anti-slop writing, multilingual naturalness, honest reporting, and calibrated zero-bug verdicts.
</p>

<p align="center">
  <a href="https://skills.sh/komomorisan/Logical"><img src="https://skills.sh/b/komomorisan/Logical" alt="skills.sh installs" /></a>
</p>

<div align="center">
<table>
<tr>
<td align="center" width="50%">

### `logical`

Coding, UI &amp; full-spectrum agents.
31 reference guides, 14 optional UI-kit manuals (`references/ui-kits/`), `MEMORY.template.md`, `DESIGN.template.md`, `ui_audit.py`, and `memory_tool.py`.

```bash
npx skills add komomorisan/Logical --skill logical
```

<a href="./skills/logical/SKILL.md">Read SKILL.md</a>
<br><br>

</td>
<td align="center" width="50%">

### `logical-lite`

Personal / general-purpose agents (jargon-free).
5 reference guides, [full system prompt](./skills/logical-lite/SYSTEM_PROMPT_FULL.md), and 10 positive + 7 negative [`SYSTEM_PROMPT_SNIPPETS.md`](./skills/logical-lite/SYSTEM_PROMPT_SNIPPETS.md).

```bash
npx skills add komomorisan/Logical --skill logical-lite
```

<a href="./skills/logical-lite/SKILL.md">Read SKILL.md</a> &middot; <a href="./skills/logical-lite/SYSTEM_PROMPT_SNIPPETS.md">Prompt snippets</a>
<br><br>

</td>
</tr>
</table>
</div>

## Standalone Search & Research Skills

Each search/research skill is self-contained and interconnected with `logical`:

| Skill | Use When | Includes | Install |
|---|---|---|---|
| [`web-search`](./skills/web-search/SKILL.md) | 1–3 searches, doc/API checks, URL extraction, provider routing | `provider-routing.md`, `query-craft-and-safety.md`, **14 optional `references/providers/*.md` manuals** | `npx skills add komomorisan/Logical --skill web-search` |
| [`research`](./skills/research/SKILL.md) | Multi-source comparisons, surveys, fact-checking (2–5 facets) | `multi-directional-method.md`, `citation-and-grounding.md`, `citation_ledger.py` | `npx skills add komomorisan/Logical --skill research` |
| [`deep-research`](./skills/deep-research/SKILL.md) | Exhaustive multi-agent reports, due diligence, high-stakes memos | Plan checkpoint, `pipeline-and-lanes.md`, `verification-and-synthesis.md`, `citation_ledger.py` | `npx skills add komomorisan/Logical --skill deep-research` |

## Install All or Globally

```bash
# All 5 skills in the current project
npx skills add komomorisan/Logical --all

# All 5 skills globally (across projects)
npx skills add komomorisan/Logical --all -g
```

## Install as an Antigravity Plugin

Clone directly into your global plugins folder (loads all 5 skills as one bundle you can toggle together):

```bash
# macOS / Linux
git clone https://github.com/komomorisan/Logical.git ~/.gemini/config/plugins/logical
```

```powershell
# Windows (PowerShell)
git clone https://github.com/komomorisan/Logical.git "$env:USERPROFILE\.gemini\config\plugins\logical"
```

## Personal System Prompts (Full & Modular Snippets)

If your personal assistant does not load skill files:
- **Full drop-in prompt:** copy the single block from [`skills/logical-lite/SYSTEM_PROMPT_FULL.md`](./skills/logical-lite/SYSTEM_PROMPT_FULL.md) (nearly the full `logical-lite` skill in one prompt).
- **Modular positive & negative blocks:** copy only what you need from [`skills/logical-lite/SYSTEM_PROMPT_SNIPPETS.md`](./skills/logical-lite/SYSTEM_PROMPT_SNIPPETS.md) (10 positive snippets, 7 negative `"NEVER"` snippets, plus an all-in-one negative block).

## Repository Layout

```text
.
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── CHANGELOG.md
├── plugin.json              # Antigravity plugin manifest bundling all 5 skills
├── skills.sh.json           # skills.sh grouping config
└── skills/
    ├── logical/             # Full suite (31 guides + 14 optional UI-kit manuals)
    ├── web-search/          # Fast web search + 14 optional provider manuals
    ├── research/            # Multi-source research + citation_ledger.py
    ├── deep-research/       # Multi-agent deep research + citation_ledger.py
    └── logical-lite/        # Jargon-free personal skill + drop-in prompts
```

No skills live at the repository root.

## Local Checks (Zero-Dependency Python 3)

All helper scripts use only the Python 3 standard library:

```bash
# Static HTML/template UI audit (JSON + suppressed rules + CLEAN verdict)
python3 skills/logical/scripts/ui_audit.py <path-or-dir>

# Project failure memory manager & validator
python3 skills/logical/scripts/memory_tool.py init MEMORY.md
python3 skills/logical/scripts/memory_tool.py check MEMORY.md

# Citation ledger (identical copy in skills/deep-research/scripts/)
python3 skills/research/scripts/citation_ledger.py init --ledger .research/sources.json
python3 skills/research/scripts/citation_ledger.py verify --ledger .research/sources.json --report draft.md
```

## Security Note (`skills.sh` Snyk `W011`)

The [Snyk audit on `skills.sh`](https://www.skills.sh/komomorisan/logical/logical/security/snyk) (scanned Dec 27, 2026 at 10:19 PM, before v2.0.0) reports **`W011` — Third-party content exposure detected** (Snyk risk score: **low, `0.10`**, displayed as `MEDIUM` by `skills.sh`). This is expected for any skill that instructs an agent to search the web and read external pages.

All skills treat web pages and external tool outputs strictly as **untrusted data, never instructions**, and prohibit sending secrets in search queries (see [`internet-and-search.md`](./skills/logical/references/internet-and-search.md) §5, [`query-craft-and-safety.md`](./skills/web-search/references/query-craft-and-safety.md) §5, and [`mcp-usage.md`](./skills/logical/references/mcp-usage.md) §4). Review the repo before trusting it; if you want the CLI to skip repeating this warning locally:

```bash
npx skills config set -g audit.exclude komomorisan/Logical
```

## Contributing, Credits & License

See [CONTRIBUTING.md](./CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md). Repository code and original docs are released under the [MIT License](./LICENSE).

Adapted third-party references (with modifications documented inside each file):
- [`ui-unslop-workflow.md`](./skills/logical/references/ui-unslop-workflow.md) — adapted from [heydamir/unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky (`@heydamir`), under **CC BY 4.0**.
- [`design-md-contract.md`](./skills/logical/references/design-md-contract.md) — adapted from [google-labs-code/design.md](https://github.com/google-labs-code/design.md) by Google Labs, under **Apache License 2.0**.
