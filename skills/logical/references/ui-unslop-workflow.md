# UI Unslop Workflow (9-Pass Redesign, Adapted for Logical)

*Adapted from **unslop** by **Damir Sokolovsky** ([@heydamir](https://x.com/heydamir), [heydamir/unslop](https://github.com/heydamir/unslop)), licensed under **CC BY 4.0**. Modified substantially for `logical`: removed example-cloning traps, banned fabricated preview data/cards, replaced subjective checklist grading with deterministic pre-checks + closed-rulebook convergence, added accessibility/dark-mode/multilingual guards, and removed paid image-gen MCP nudges & story-video pipelines.*

Use this guide when **redesigning or polishing an existing UI** that suffers from accumulated AI-generated clutter. For greenfield web UI, start with [design-md-contract.md](./design-md-contract.md) and [open-source-ui-kits.md](./open-source-ui-kits.md).

**Apple-native scope:** open the [Apple-native guide](./apple-native-development.md) and its HIG references first. Use the shared passes for spacing rhythm, hierarchy, copy, genuine content, and purposeful motion. Follow platform guidance and native controls for type and spacing scales, accessibility, input, window sizing, and motion. The CSS/HTML rules, pixel breakpoints, web kit manuals, and `ui_audit.py` checks below apply only to web UI; verify native changes on the target using the Apple-native guide.

**Core thesis (*Quiet Chrome, Rich Content*):** slop spreads color, glows, pills, and effects across *chrome* (nav, borders, cards, badges). Craft keeps chrome quiet and concentrates visual richness in **one or two deliberate content moments** (a real product view, a meaningful chart, or an authentic image).

**Evidence (`dailydotdev/slop-bench`, Dec 2026 — 1,600 pages):** `unslop` ranked **#1 on Opus 5.5 (`5.4` vs `12.5` baseline)** with **0% invented claims**, and dropped to **#7 on Opus 5.6 (`9.0` vs `9.3` baseline)** *(caveat: automated static-site checker, no human vote)*. Real-world evaluations also exposed **4 bugs in raw `unslop`** — all fixed below!

---

## 1. Fixes Over Raw `unslop` (Mandatory Logical Guards)

1. **No direction-example cloning.** Independent tests caught agents copying `unslop`'s example phrase (*"calm, exact, a little warm"*) verbatim onto unrelated products. **Rule:** derive direction strictly from the actual brief/codebase; empty adjectives (*clean, modern, sleek, minimal, premium*) are banned.
2. **No invented data, cards, or proof — ever.** Raw `unslop` let mock dashboards invent plausible widgets (tests saw an unrequested `"Open invoices"` card with fabricated figures) and missed decorative world-building labels (`SYS:PULSE-02`, `RM-01`, `SHEET A-10`). **Rule:** **never add cards, KPIs, metrics, charts, testimonials, logos, or claims absent from the brief/repo.** If a real slot lacks data, render an explicit empty state or visibly bracketed placeholder (`[metric]`) and list it in the report. Delete decorative fake-telemetry codes via the Delete Test.
3. **Check literal uppercase & actual CSS values (not self-report).** Real Antigravity tests of `unslop` showed **0** `text-transform: uppercase` hits alongside **140 words of literal `ALL CAPS` text**, and only **57%** actual `4px`-grid compliance despite claiming full compliance. **Rule:** scan **both** CSS and literal uppercase text, and **measure computed/source spacing values** — never trust LLM self-check!
4. **Hard convergence, accessibility & multilingual overrides.** Raw `unslop` has no deterministic linter, no suppression mechanism, and globally bans weight `700+`. **Rule:** run `skills/logical/scripts/ui_audit.py` + `DESIGN.md` lint **first**, respect `<!-- logical-ignore: ... -->`, enforce [accessibility-semantics.md](./accessibility-semantics.md) / [responsive-layout.md](./responsive-layout.md) / [multilingual-writing.md](./multilingual-writing.md) over visual preferences, and treat `weight: 700` on headings/brand marks as a *tell to check*, not a blind ban.

---

## 2. Step-by-Step Workflow (With Triage & Stop Gate)

1. **Inspect what users actually see.** Read source files **and**, when a browser/runtime is available, capture rendered views at **`1440px` desktop and `390px` mobile** (plus `320px` reflow). *(If inspecting a URL or screenshot only, explicitly state that output is a static redesign draft, not patched source — never claim live fixes!)*
2. **Run deterministic checks FIRST:**
   - `python3 skills/logical/scripts/ui_audit.py <target>`
   - `npx @google/design.md lint DESIGN.md` *(if present)*
   - If non-English or RTL/CJK/Indic/Thai: load [multilingual-writing.md](./multilingual-writing.md) **first** — script rules override every styling rule below.
3. **Audit & classify honestly** (closed rulebook from [convergence-protocol.md](./convergence-protocol.md)):
   - **`Heavy slop`** — widespread tells across spacing, color, icons, copy, or layout → run the **full 9-pass workflow** below.
   - **`Light slop`** — mostly sound UI with a few concrete violations → **Polish mode**: fix **only** cited violations; keep existing palette, type, brand personality, and layout (do **not** flatten a strong headline into bland phrasing!).
   - **`NO_BUGS_FOUND` (No slop)** — zero concrete rule violations → **say so plainly and stop.** Do not invent edits or redesign a good screen to look thorough. List `Scope examined` + `Not examined / blind spots` (no trailing wishlists).
   - **`BLOCKED`** — unreadable app, missing assets, or failed runner → report `BLOCKED`, never `NO_BUGS_FOUND`.
4. **Write a 3-Line Grounded Direction & Checkpoint** *(skip waiting ONLY if user already said "just do it")*:
   - **Product & users:** 1 plain sentence taken strictly from the brief/code (preserve any real brand logo, color, or font that isn't an unchosen slop default).
   - **World & material:** concrete visual source for neutral tint + 1 accent *(zero copied doc adjectives, zero buzzwords)*.
   - **1 focal moment + 1 signature detail:** where color/craft lives on **this** screen (e.g., the primary chart or product view) and one restrained recurring detail (e.g., keycaps for dev tools).
5. **Execute the 9 Ordered Passes** *(max **3 renders** / **3 rounds** total — stop early once clean!)*:
   Apply across the entire screen in order (or plan in order before one clean rewrite on heavy slop). Spacing comes first because rhythm changes every judgment; copy comes before type/layout because string length dictates sizing; motion comes last so you only animate settled structure.

---

## 3. The 9 Ordered Passes

1. **Spacing:** snap margins, paddings, gaps, and control heights to the **`4px` grid** (`2px` nudge allowed inside small controls; remove stray `mt-[13px]`/`py-[11px]`/`gap-1.5` drift where sibling lists disagree). `internal group gap < external section gap`. Equal row height/padding among siblings; align icons, labels, and right-aligned tabular numbers in crisp columns. Sidebar nav rows `32–36px` tall, `2–4px` gap. Verify real values — don't claim "4px grid" unmeasured.
2. **Color:** one neutral ramp (apps/dashboards stay neutral grey so data carries color; landing pages may tint subtly). **3 text roles** (primary, secondary, muted — not ten tinted greys). **1 accent** used sparingly (`≥4.5:1` text contrast; dark-mode primary CTA can be off-white w/ dark text). Keep semantic colors muted and meaning-only. **Strip:** hue gradients on chrome, gradient text, colored glows/shadows, radial background orbs, neon borders. Hairlines at `6–10%` ink opacity for **decorative** dividers, **separate `≥3:1` borders for inputs/controls (SC 1.4.11)**. Dark mode = surface steps + hairlines, not invisible shadows.
3. **Icons:** replace emoji-as-icon (`🚀`, `✨`, `💰`, `⚠️`) with **one** line-icon set (`16–18px`, uniform `1.5px` stroke, text-role color, fixed box width + `8–10px` gap). Drop decorative icons on headings/cards that add zero recognition. Keep decorative SVGs `aria-hidden="true"`.
4. **Copy:** run [microcopy-and-noise.md](./microcopy-and-noise.md)'s **3-Question Delete Test** *plus* preserve genuine brand voice (don't flatten a sharp headline into generic `"Simple pricing"`!). No `"Welcome back, Name!"`, no `!`/`!!`, no hype verbs (`supercharge`, `seamless`, `unlock`, `magic`, `revolutionize`, blanket `AI-powered`), no pseudo-technical fluff (`SYS:PULSE-02`, `RM-01`), no unverified proof (`10,000+ teams`, `10× faster`). Deltas name their baseline (`+12% vs last month`). No trailing periods on headings/buttons/labels.
5. **Type:** max **2 families** (UI + optional mono for tabular figures/meta or display for large hero). Use size + color hierarchy over heavy `800–900` weights (`400`/`500`/`600` baseline; keep `700` only if intentional for brand/legibility). **Sentence case everywhere — check literal `ALL CAPS` strings, not just CSS!** Zero negative tracking on small text. `font-variant-numeric: tabular-nums` + consistent decimal format across numbers (`$48,210` next to `$124,860`, not `.40`). Respect `≥16px` mobile inputs.
6. **Layout:** preserve existing features, sections, and order unless asked to change IA. Apps/dashboards fill the viewport (`240–280px` sidebar + fluid content, capped `~1440–1600px`), never squeezed into a narrow centered column. Landing heroes: **1 primary + at most 1 secondary CTA**, left-align long headlines, calm nav (logo, links, 1 button; collapse cleanly on mobile). Re-check `1440px`, `390px`, and `320px` reflow (zero horizontal overflow, no text `<11px`).
7. **Details:** nested radius math (`R_inner = max(4px, R_outer - padding)`); not everything is a pill. Counts/meta → quiet tabular text; shortcuts → `<kbd>` keycaps. Charts: **1 primary chart**, muted grid/labels, 1 accent highlight (neutral rest), no rainbow/glowing bars, no fake sparklines crammed into KPI cards (label + value + baseline delta only). **Keep real native controls** (`<button>`, `<a>`, `<dialog>`, `<label>`, focus rings, `≥44px` touch targets).
8. **Visuals:** real product UI/screenshots or authentic imagery — never glossy 3D blobs, purple nebulas, glowing AI brains, or text baked inside images. Do **not** auto-invoke paid image generation MCPs or external APIs; if a visual is genuinely missing, note the gap and propose a plain placeholder/prompt for approval.
9. **Motion:** wrap non-essential motion in `prefers-reduced-motion: no-preference` (and `<MotionConfig reducedMotion="user">` if using Motion). Delete fake-live `animate-pulse`/`animate-ping` on static data, `transition-all`, `hover:scale` on cards, bounce/overshoot on utility UI, and scroll-parallax noise. Animate `transform`/`opacity` only, crisp ease-out (`≤240ms` micro, `≤400ms` overlays).

---

## 4. Verification & Report Contract

Re-run `ui_audit.py` + `DESIGN.md lint` + rendered checks (`1440px` / `390px` / `320px`, keyboard Tab/Esc, contrast) — **max 3 rounds**. Report honestly using the 4-state verdict contract from [convergence-protocol.md](./convergence-protocol.md):
- Verdict (`NO_BUGS_FOUND` / `BUG_FOUND` / `BLOCKED` / `OPEN`) + `Scope examined` + `Not examined / blind spots`
- 3-line Direction (if redesigned) + 1 short line per pass applied (exact measured changes, not vague praise)
- Any **missing real data / unverified claims** kept as `[placeholder]` or removed — explicitly flagged for the user to confirm or supply.

## 5. Connected UI Context (Load Alongside Every De-Slop Pass)

Never de-slop a UI in isolation — **detect the project's UI library first**, then jump directly to whichever peer guide the issue touches:

| Need During Unslop / UI Debug | Open This Guide |
|---|---|
| Exact API, de-default tokens & traps of the project's UI library | [open-source-ui-kits.md](./open-source-ui-kits.md) → load **only the 1 matching** `ui-kits/*.md` manual *before Pass 1* |
| Missing or drifting design tokens (`DESIGN.md` lint) | [design-md-contract.md](./design-md-contract.md) + [DESIGN.template.md](../resources/DESIGN.template.md) |
| Wrong widget/role (tabs vs segmented, select vs radios, nested cards) | [component-catalog.md](./component-catalog.md) · [confused-pairs.md](./confused-pairs.md) · [framework-mappings.md](./framework-mappings.md) |
| Contrast, dark mode, OKLCH, Baseline HTML/CSS, CWV, glass budget | [visual-design-systems.md](./visual-design-systems.md) · [modern-web-platform-and-perf.md](./modern-web-platform-and-perf.md) |
| Filler copy, empty states, UX myths, non-English scripts / RTL | [microcopy-and-noise.md](./microcopy-and-noise.md) · [ux-principles-and-flows.md](./ux-principles-and-flows.md) · [multilingual-writing.md](./multilingual-writing.md) |
| Overflow, touch targets, ARIA, focus traps, i18n/auth/error/print | [responsive-layout.md](./responsive-layout.md) · [accessibility-semantics.md](./accessibility-semantics.md) · [cross-cutting-ux.md](./cross-cutting-ux.md) · [complex-app-patterns.md](./complex-app-patterns.md) |
| Rendered browser checks, UI bug diagnosis, zero-finding stop | [runtime-verification.md](./runtime-verification.md) · [systematic-debugging.md](./systematic-debugging.md) · [convergence-protocol.md](./convergence-protocol.md) |

## 6. Attribution & Notice
- Adapted from **`unslop`** by **Damir Sokolovsky (`@heydamir`)** — `https://github.com/heydamir/unslop` — licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)**.
- Modifications for `logical`: replaced example-prone direction lines, banned invented mock cards/metrics, added literal ALL-CAPS + measured `4px`-grid checks, added `ui_audit.py`/`DESIGN.md` deterministic pre-gates + `NO_BUGS_FOUND`/`BLOCKED` convergence, added WCAG 1.4.11/reduced-motion/touch/i18n rules, calibrated `font-weight: 700` & brand-voice preservation, and removed paid image-gen nudges & story-video pipelines.
