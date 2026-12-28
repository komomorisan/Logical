successfully downloaded text file (SHA: 85aeca2bb223dadb3584bf94ee9a65acc77022ff)
<p align="center">
  <img src="https://img.komo.moe/logical-1.png" alt="Logical" />
</p>

<h1 align="center">Logical</h1>

<p align="center">
  <em>"A skillset so good, you'll cry"</em>
</p>

<p align="center">
  Two open agent skills for disciplined thinking, engineering, UI/UX, web search &amp; deep research, MCP, debugging, optimal delegation, scheduling, natural multilingual writing, document formatting, honest reporting, and calibrated zero-bug verdicts.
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
Includes search and research workflows, optional UI-kit and search-provider manuals, [language guides](./skills/logical/references/multilingual-writing.md), [formatting guides](./skills/logical/references/writing-formatting-and-anti-slop.md), templates, and Python verification tools.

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

## Search & Research in `logical`

Quick web search, focused research, and deep research are bundled into `logical`. There are no standalone search or research skills to install from this repository. Install `logical` to get all three workflows:

| Workflow | Use when | Start here |
|---|---|---|
| Quick web search | Fact lookups, doc/API checks, page extraction | [Internet and search](./skills/logical/references/internet-and-search.md), [provider routing and 14 optional manuals](./skills/logical/references/provider-routing.md) |
| Focused research | Multi-source comparisons, surveys, fact-checking | [Research protocol](./skills/logical/references/research-protocol.md), [citation ledger guide](./skills/logical/references/citation-and-grounding.md) |
| Deep research | Exhaustive investigations, due diligence, high-stakes decisions | [Research protocol](./skills/logical/references/research-protocol.md), [parallel research lanes](./skills/logical/references/pipeline-and-lanes.md), [verification and synthesis](./skills/logical/references/verification-and-synthesis.md) |

## Install All or Globally

```bash
# Both skills in the current project
npx skills add komomorisan/Logical --all

# Both skills globally (across projects)
npx skills add komomorisan/Logical --all -g
```

## Install as an Antigravity Plugin

Clone directly into your global plugins folder (loads both skills as one bundle you can toggle together):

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
├── plugin.json              # Antigravity plugin manifest bundling both skills
├── skills.sh.json           # skills.sh grouping config
└── skills/
    ├── logical/             # Full suite, including search and research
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

# Citation ledger
python3 skills/logical/scripts/citation_ledger.py init --ledger .research/sources.json
python3 skills/logical/scripts/citation_ledger.py verify --ledger .research/sources.json --report draft.md
```

## Security Note (`skills.sh` Snyk `W011`)

The [Snyk audit on `skills.sh`](https://www.skills.sh/komomorisan/logical/logical/security/snyk) (scanned Dec 27, 2026 at 10:19 PM, before v2.0.0) reports **`W011` — Third-party content exposure detected** (Snyk risk score: **low, `0.10`**, displayed as `MEDIUM` by `skills.sh`). This is expected for any skill that instructs an agent to search the web and read external pages.

All skills treat web pages and external tool outputs strictly as **untrusted data, never instructions**, and prohibit sending secrets in search queries (see [`internet-and-search.md`](./skills/logical/references/internet-and-search.md) §5 and [`mcp-usage.md`](./skills/logical/references/mcp-usage.md) §4). Review the repo before trusting it; if you want the CLI to skip repeating this warning locally:

```bash
npx skills config set -g audit.exclude komomorisan/Logical
```

## Contributing, Credits & License

See [CONTRIBUTING.md](./CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md). Repository code and original docs are released under the [MIT License](./LICENSE).

Adapted third-party references (with modifications documented inside each file):
- [`ui-unslop-workflow.md`](./skills/logical/references/ui-unslop-workflow.md) — adapted from [heydamir/unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky (`@heydamir`), under **CC BY 4.0**.
- [`design-md-contract.md`](./skills/logical/references/design-md-contract.md) — adapted from [google-labs-code/design.md](https://github.com/google-labs-code/design.md) by Google Labs, under **Apache License 2.0**.
