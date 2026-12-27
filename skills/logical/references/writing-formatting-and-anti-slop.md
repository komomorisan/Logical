# Writing, Formatting & Anti-AI-Slop

Logical structure, formatting mechanics, canonical engineering artifact templates, screen-reader safety, and anti-AI-slop rules for **prose, docs, PRs, specs, emails, and chat responses**. For UI buttons/labels/hints/empty states, see [microcopy-and-noise.md](./microcopy-and-noise.md). For non-English languages, see [multilingual-writing.md](./multilingual-writing.md).

---

## 1. Information Architecture & Ordering

- **ISO 24495-1:2023 plain language:** relevant, findable, understandable, usable — *not* mechanical readability scores (readability formulas lag psycholinguistic surprisal & fail adult comprehension trials, `arXiv:2502.11150v3`; Crossley 2023).
- **Diátaxis 4 quadrants (never mix!):**
  - *Tutorial* (learning by doing) · *How-to* (goal-oriented steps for competent user) · *Reference* (succinct neutral description of machinery) · *Explanation* (discursive "why", zero steps).
- **BLUF / Minto Pyramid vs Indirect Order:**
  - Routine, technical, exec, urgent → **BLUF** (answer/decision in sentence 1, MECE grouped reasons, evidence below).
  - Unexpected/sensitive **bad news** or skeptical/hostile audience → **Indirect order** (context/facts first → clear bad news once → alternative/next step; Antwerp experiments: higher comprehension, empathy, and compliance).
- **Reading physics (NN/g):** people scan (note: classic 1997 "79% scan" had `n=19`; combined concise+scannable+objective lifted usability `+124%`, `n=51`). Use **topic-first headings** (*layer-cake* pattern) + **Gopen & Swan (1990)** sentence flow: *old/familiar info* in **topic position** (start), *new/emphatic info* in **stress position** (end), subject and verb close together.

---

## 2. Element Selection Matrix (`Not for X: use Y`)

| Element | Use When | Do NOT Use For → Replacement |
|---|---|---|
| **Prose paragraph** | Causal chains, trade-offs, nuance, arguments, bad news | Parallel unordered items or ≥3-attr comparison → List / Table |
| **Bullet list (`-`)** | **Homogeneous**, unordered items (1 unit/item; Google ≥1? No: **≥2 items**, MS: 2–7) | Causal arguments or >2-line essays → Prose. Sequential steps → Numbered. 2-part pairs → `<dl>`. |
| **Numbered list (`1.`)** | Order matters (steps, ranked priority — rearranging breaks meaning) | Unordered items → Bullets |
| **Description list (`<dl>`)** | **2 paired pieces** (term + definition/flag; no dash separator — use `:` or `.`) | ≥3 attributes → Table |
| **Table** | **3+ related attributes** per item compared across columns; precede w/ 1-sentence intro! | 1-row, 1-col, 2 simple items, layout, code, merged cells (`colspan`/`rowspan`), cells >2 sentences → List / Prose |
| **Blockquote (`>`)** | Verbatim quoted external source | Emphasis or visual indenting → Prose or single notice |
| **Callout / Alert** | Rare off-flow exception (**GitHub:** `NOTE/TIP/IMPORTANT/WARNING/CAUTION`; **Google:** `Note/Caution/Warning`, `Success` dynamic only). Max 1–2/article, **never stacked or nested** | Prerequisites, steps, expected output → Inline prose (*Akhawe & Felt 2013, n=25.4M: alert fatigue drove 70.2% Chrome SSL bypass!*) |
| **Inline code (`` ` ``)** | Tokens, syntax, paths, CLI cmds, HTTP verbs/codes, env vars, DB cols | UI button/menu labels (**bold**!), prose product names, wrapped in quotes |
| **Fenced code block** | Multi-line code/config/commands/unified diffs + **explicit lang tag** (`MD040`); no `$ ` without output (`MD014`) | Prose, fake ASCII tables, 4-space indented blocks (`MD046`) |
| **Horizontal rule (`---`)** | Rare hard scene break (with blank line above!) | Between every `##` heading (`rumdl MD090` — headings already divide!) |
| **Headings (`#`–`######`)** | Single `H1`, sequential (`MD001`), unique (`MD024`), sentence case, no trailing period (`MD026`) | Visual sizing or **bold pseudo-headings** (`MD036`) |
| **Diagram (Mermaid/SVG)** | Non-linear topology, state/flow, architecture (prefer SVG > PNG) | Linear 3-step lists → Numbered list. Always add prose summary (AT blind to SVG nodes!) |

**List & punctuation disagreements (pick ONE house style per doc):**
- *Google:* full-sentence lead-in, capital start, period except single words/no-verb/code-only/link-only. *Microsoft:* capital, period only for full sentences or completing lead-in (none if ≤3 words). *GOV.UK:* lowercase fragments completing lead-in, no final period. Never mix fragments & full sentences in one list!
- *Em-dash:* US/Google closed `—`; AP spaced ` — `; UK/Bringhurst spaced ` – `.
- *Quotes:* Markdown/code/dev docs → **straight `" '`**; typeset print/HTML prose → **curly `“ ” ’`**.
- *Wrapping:* Git-diff prose → **Semantic Line Breaks (`sembr.org`)**; commits/email/terminal → 72–80 col.
- *Ordered lists:* lazy `1.` (minimal git diff) vs sequential `1. 2. 3.` (raw-text readability).

---

## 3. Canonical Engineering Artifact Structures

| Artifact | Standard & Required Order |
|---|---|
| **README** | Standard Readme: `# Title` → optional Banner/Badges → **Short desc** (`<120` chars) → Long desc → **ToC** (if ≥100 lines) → **Install** → **Usage** → API/Extras → **Contributing** → **License** (SPDX, **last**). |
| **ADR** | **MADR 4.0.0** (`nnnn-title.md`): Minimal = `# Title` → `Context and Problem Statement` → `Considered Options` → `Decision Outcome` (+ Consequences). Full adds YAML frontmatter, Drivers, Pros/Cons, Confirmation. |
| **RFC / Design Doc** | Google Design Docs / Oxide RFD: Context → **Goals & real Non-goals** → Design sketch (no full copy-pasted schemas) → **Alternatives & trade-offs** → Security/privacy/obs. Skip for obvious two-way changes. |
| **PR / CL Description** | Imperative summary line + blank line + *what* & *why* (context, decisions, trade-offs, links, verification). |
| **Commit Message** | **Conventional Commits 1.0.0** (`feat`/`fix`/`!` + `BREAKING CHANGE:`) + Chris Beams (50-char imperative subject, no period, 72-col body — vs `commitlint` 100-char default). |
| **CHANGELOG** | **Keep a Changelog:** `## [Unreleased]`, `## [X.Y.Z] - YYYY-MM-DD`, fixed 6 groups (`Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, `Security`). *(Primary check: `en/2.0.0/` dated 2026-06-07 is marked preview/UNPUBLISHED in `config.rb`; **`1.1.0` remains default latest**.)* |
| **Spec (normative)** | **BCP 14 (`RFC 2119` + `RFC 8174`)**: boilerplate upfront; **ALL-CAPS only** (`MUST`, `SHOULD`, `MAY`) carry normative meaning. |
| **Incident Postmortem** | Blameless (Google SRE): Metadata/Impact/Root Causes/Trigger/Resolution → **Action Items table** (`owner`, `type`, `ticket`) → Lessons → UTC Timeline (`HH:MM`). |
| **CLI Output (`clig.dev`)** | `stdout` = data only; `stderr` = errors/logs/progress. Exits `0` ok, `1` domain fail, `2` usage (`<126`). Color priority: `--json` → `--no-color` → `FORCE_COLOR` → `NO_COLOR` (color only!) → `TERM=dumb` → per-stream `!isatty()`. |

---

## 4. Markup, Numbers, Units, Dates & Accessibility Traps

- **GFM/CommonMark:** escape literal `\|` **even inside backtick code spans** in tables; blank line before/after tables; indent nested lists to parent *content* column; avoid trailing 2-space hard breaks. **GitHub heading anchors** strip emoji (leaving leading `-`), duplicate adds `-1`/`-2`, `{#id}` renders literally — use `<a id="..."></a>` above heading for stability.
- **Units & dates (BIPM SI / NIST SP 811 / ISO 8601-1:2019 / RFC 9557):** always 1 space (`&nbsp;`) between number and unit **except `° ′ ″`** (`25 kg sphere`, never `25-kg`). Unit ranges use **`to`** + repeated unit (`-40 °C to 85 °C`). Numeric dates = `YYYY-MM-DD` / `YYYY-MM-DDTHH:MM:SSZ` (**`T` is NOT optional in 8601-1:2019!**); spell month in prose; avoid hemisphere-ambiguous seasons.
- **Links, math & diffs:** standalone descriptive link text (`WCAG 2.4.9`), no bare URLs (`MD034`) or `"click here"`; reference-style links when URLs repeat/clutter source. Math = **MathML** (via KaTeX/MathJax), not raw LaTeX/images. Diffs = unified ```` ```diff ```` (`+`/`-`).
- **Screen-reader traps:** **never** Unicode Mathematical Alphanumeric "fake bold/italic" (Adrian Roselli 2025: NVDA/VoiceOver/Narrator *dropped words silently*, JAWS spelled each letter + style!); **never** ASCII art tables (read linearly); **never** emoji prefixes on headings/bullets (CLDR names read aloud + broken anchors); default AT skips `*`/`+`/`=`/dashes (Deque 2014 — use `−` U+2212 or prose `"minus"`/`"to"`, spell out `and` instead of `&`, expand acronyms first use).

---

## 5. Counter-Evidence: When Prose Beats Bullets

- **Frank Jansen (2014, 5 studies):** bullets raised recall of **homogeneous** listed items in 3/5 (`η²=.22`), **yet lowered recall of surrounding prose in 2/5!**
- **Utrecht eye-tracking (`N=134`):** discontinuous line-per-sentence slowed reading vs continuous prose.
- **Tufte (2003):** 4–6-level nested Columbia slides buried catastrophic risk. **Test:** *if bullets resist rewriting into connected prose, thinking isn't finished.*
- **Bionic Reading fails:** 2024 *Acta Psychologica* + 2025 *AP&P* studies show bolding word halves gives **no gain** and slows reading (destroys skippability of ~35% unfixated words).

---

## 6. Anti-AI-Slop Taxonomy (2023–2026 Evidence)

**Core law (`Deslopper`, `arXiv:2612.41139`; `WP:AISIGNS`):** slop is **cluster density + genre mismatch**, NOT single banned words. Under ~200 words, flag only hard forensic residue.

- **Tier 1 — Forensic leaks (ALWAYS delete):** `contentReference[oaicite:...]`, `turn0search`, `utm_source=chatgpt`, `[Your Name]`, `2025-XX-XX`, `as an AI language model`, sycophancy (`"Great question!"`, `"You're absolutely right!"`, `"I hope this helps"`), stray Markdown leaked into plain email/Jira/Slack.
- **Tier 2 — Empirical style/structure tells (flag clusters, ≥2 distinct tells/300w):**
  - *Excess vocab:* PubMed 2024 (**Kobak et al. *Sci. Adv.* 2025**, 15.1M): `delves` **28×**, `underscores` **13.8×**, `showcasing` **10.7×**, `crucial`; ICLR 2024 (**Liang et al.**): `meticulous` **34.7×**, `intricate` **11.2×**, `commendable` **9.8×**; **Reinhart et al. PNAS 2025**: participial `-ing` clauses **5.3×** (`d=1.38`), `that`-subjects **2.6×**, nominalizations **2.1×**, agentless passive **~0.5×** *(underused!)*.
  - *Mid-2026 rhetorical shift (**Graphite Sept 2026**, 90k AI vs 10k human; **`arXiv:2610.10092v1`**):* **`rather than`** jumped **7×** (2019→2026, ~63% papers had annoying use); `less like a _ and more like` (**~105×**), `the _ is not simply` (**576×**), `is not just a _ it is` (**153×**), `matters because` (**132–357×**), `is genuinely` (`1,021 vs 4`), corrective-framing disclaimers (`"should be treated as X rather than Y"`).
  - *Classic tells (`WP:AISIGNS`):* copula dodge (`serves as / stands as / boasts` → `is / has`), reflexive rule-of-three, false ranges (`from X to Y`), trailing `-ing` tails (`, highlighting/underscoring/fostering...`), vague attribution (`Experts argue`), echo closers (`Overall / Ultimately / In conclusion`), elegant-variation synonym cycling.
  - *Formatting tells (`arXiv:2409.11704v2`, `2610.01316`, `2603.27006`, `2611.35225`):* RLHF rewards lists/bold/emojis/length (bold = **+11% win odds/SD**); **`- **Label:** Label does...`** inline-header bullet spam; Title Case headings; `---` before every heading; emoji headings; `!` on routine updates.
- **CRITICAL 2026 over-correction traps:**
  - **Do NOT hard-ban em-dashes!** `WP:AISIGNS` moved em-dashes to *Historical (2022–Sept 2026)* — GPT-6 Astra uses ~1/8× human, Opus 5.5 dropped 99% (`0.015/1k`), zero-dash hardcoding lowers punctuation variety & falsely flags **28/28 RU/DE docs**!
  - **Do NOT run recursive AI self-deslopping loops!** *SlopBench* (`arXiv:2612.40127`): after 16 rounds, AI judges preferred revisions **98–100% / 69–86%**, humans **8.0%**!
  - **Avoid 2nd-gen "humanizer" bro-prose:** staccato triplets (`"No fluff. No jargon. Just results."`), fake reveals (`"Here's the kicker."`), forced bimodal rhythm swings, 1-sentence paragraph spam, buzzwords (`quietly`, `load-bearing`, `compound`).
  - **Never edit to "beat detectors":** matched audit (`Zenodo 23400778`, 12,132 essays) showed AI grammar polish raised flags up to **57×** (`Fakespot 0.5%→28.5%`) — edit for clarity only.

---

## 7. 5 Rewrite Tests & Deterministic Linters

1. **Delete Test:** cut opener/closer/callout/qualifier — if meaning & safety hold, delete.
2. **Swap-for-`is`/`has`:** replace `serves as / boasts / stands as`.
3. **Specificity Test:** replace vague `-ing` impact with number/mechanism/consequence — or cut.
4. **Content-Contract Diff:** verify **every** number, date, unit, equation, URL, citation, proper noun, and negation (`not`/`never`/`only`/`unless`) survived unchanged!
5. **1–2-Pass Cap + Read-Aloud Cadence:** stop after max 1–2 targeted passes; preserve natural connectors (`and`, `but`, `so`, `because`) and calibrated hedges/passive where genre demands (methods, RFCs, postmortems).

**Linters (advisory `WARN` for prose style; `ERROR` for structure/forensic leaks):**
- **`markdownlint-cli2` / `rumdl`** (Rust, 95–96 rules): `MD001`, `MD014`, `MD024`, `MD025`, `MD026`, `MD034`, `MD036`, `MD040`, `MD045`, `MD051`, `MD057`, `MD060`, `MD080`, `MD081` (excess emphasis), `MD084` (invisible Unicode), `MD090` (HR before heading), `MD093` (formatting in headings).
- **`Vale`** (`Google`, `Microsoft`, `write-good`, `Commits`, `vale-llm-slop` tested to 0 clean hits) + **`commitlint`**.
- **CLI smoke test:** pipe to `head -1`, `stdin < /dev/null`, `NO_COLOR=1` & `TERM=dumb` (zero ANSI on stdout), exit `<126`, `--json` valid `jq`.
