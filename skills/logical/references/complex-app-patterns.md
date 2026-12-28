# Complex App Patterns

Decision rules for high-complexity SaaS and enterprise widgets where naive choices cause severe usability, accessibility, or data-integrity failures.

---

## 1. Chart & Data Visualization Selection

Rank encodings by human perceptual accuracy (**Cleveland & McGill / Heer & Bostock / FT Visual Vocabulary**):
`1. Position on common scale` → `2. Position non-aligned` → `3. Length` → `4. Direction / slope` → `5. Angle` → `6. Area` → `7. Volume (avoid)` → `8. Color hue/saturation (patterns only)`.

| Analytical Question | Best Chart | Avoid / Not For X |
|---|---|---|
| **Compare magnitudes across categories** | Horizontal or vertical **Bar chart** (sorted by value; zero baseline!) | Not Pie/Donut for >3–5 slices; not truncated y-axis bars |
| **Trend over continuous time** | **Line chart** (or Sparkline / Slope chart for 2 dates) | Not Bar (unless discrete totals); not Pie |
| **Part-to-whole** | **100% Stacked Bar** (labeled) or **Treemap** (hierarchical); Donut **only** for 2–5 parts with total in center | Not Pie with >5 slices; not exploded/3D pies; not stacked area for comparing middle layers |
| **Distribution** | **Histogram**, **Box plot**, Strip/Dot plot | Not category Bar chart (bins ≠ categories) |
| **Correlation / relationship (2–3 vars)** | **Scatter plot** (Bubble sparingly — area is imprecise) | Not dual-axis line chart claiming fake correlation |
| **Dense matrix / pattern spotting** | **Heatmap** (sequential color scale + optional numeric values) | Not hue-only for exact magnitude lookup |
| **Single KPI vs. target** | **Big number + delta** or **Bullet graph / Progress bar** | Not bloated speedometer gauge taking 4× the space |
| **Exact values lookup** | **Data Table** (tabular nums) | Not unlabeled chart forcing hover-guessing |

*Banned chart junk & nuance:* 3D charts, exploded pies, heavy gridlines, redundant legends (label series directly when possible), color-only encoding without labels/patterns, and **>3–6 KPIs** per glanceable dashboard header. *(Balance Tufte's data-ink minimalism with Few 2009 / Bateman CHI 2010: memorable minimal landmarks help recall, so strip decorative noise — not essential axis labels or context.)*

---

## 2. Date Inputs & Date-Range Pickers

| Date Type | Canonical Control | Why (GOV.UK / USWDS / NN/g / Baymard) |
|---|---|---|
| **Memorable / known / document date** (DOB, passport, invoice date) | **3 numeric text fields** (`Day / Month / Year`, `inputmode="numeric"`) inside `<fieldset><legend>` | Faster than clicking back 300 months in a calendar; works without JS |
| **Near-future / recent scheduling** (booking, deadline, appointment) | **Text input + optional Calendar popover** (day-of-week visible; show min/max/blackout) | Always allow **manual typing** alongside the calendar (USWDS/GOV.UK) |
| **Analytics / reporting date range** | **Preset shortcuts** (`Today`, `Last 7 days`, `Last 30 days`, `This month`) + **editable dual-month range picker** | Presets satisfy 80%+ of queries in 1 click |
| **Approximate / relative date** | Accept partial (`December 2024`) or relative (`tomorrow`) where domain fits | Don't force fake precision |

*Format hint rule (GOV.UK):* use **day ≥ 13 and month ≤ 9** in examples (`27 3 2024`) so order (`DD MM YYYY` vs `MM DD YYYY`) is unambiguous without leading zeros! Validate `end >= start` and display the active range as readable text.

---

## 3. Multi-Step Wizards / Steppers

- **First ask:** do you even need a wizard? Optimize/cut questions first; short related fields work better on **one single-column page**. Split into steps only for logically distinct stages (e.g., Shipping → Payment → Review).
- **Anatomy:**
  - `"Step N of M"` in both the **page `<title>`** and the step heading (never progress bar graphics alone!).
  - Mark current step with **`aria-current="step"`** + non-color cue (height/weight/text).
  - **Do not promise `"5 steps"`** if conditional branching changes the total!
  - Label buttons specifically (`Continue to payment`, not vague `Next`).
  - Validate only the current step on submit; move focus to the **new step heading** on transition (or first invalid field on error).
  - **Browser Back** must step back cleanly; preserve entered data across completed steps; offer save-draft for long flows.
  - Modal wizard **only** if self-contained (zero need to reference background data); otherwise use dedicated pages.

---

## 4. Command Palettes (`Cmd+K` / `Ctrl+K`)

- **Role:** keyboard accelerator **supplementing** visible navigation — never the sole path to core features (terrible discoverability if hidden).
- **Accessibility contract:** WAI-ARIA **Modal Dialog + Combobox** pattern (`role="dialog"` + `role="combobox"` + `aria-expanded` + `aria-controls` + `aria-activedescendant` + listbox `role="group"` headings). Never a hand-rolled `<div>` + `<input>` with click-only rows!
- **Structure:** group results (`Actions`, `Navigation`, `Recent`), show keyboard shortcuts as secondary right-aligned `<kbd>`, include instant fuzzy filtering, clear empty state (`No matching commands`), `Esc` closes and restores focus to prior element.

---

## 5. Drag-and-Drop & Kanban Boards

**WCAG 2.2 SC 2.5.7 Dragging Movements (Level AA):** every author-implemented drag action **must** also work via **single-pointer clicks/taps without dragging** (and via keyboard)!

| Interaction | Required Non-Drag Alternative |
|---|---|
| **Reorder list item** | `Space` pick up → `Arrow` move → `Space` drop, **plus** click/tap Move Up / Move Down buttons |
| **Kanban card across columns** | Card overflow menu **`Move to…`** listing columns (W3C F108 passing pattern) + status select inside card detail |
| **Range slider** | Click/tap anywhere on track + `Arrow` keys when focused |
| **Panel resize** | Clickable toggle / preset sizes / keyboard resize handle |

*Exemptions:* essential dragging (freehand drawing) and unmodified native browser scrollbars.

---

## 6. Rich Text Editors

| Approach | Output Format | Best For | Trade-Off / Risk |
|---|---|---|---|
| **Plain `<textarea>`** | Plain text | Comments, notes, descriptions, support forms | Zero bloat, safest, easiest a11y — **default unless formatting is truly required!** |
| **Markdown editor** (`textarea` + preview) | Markdown | Docs, dev tools, READMEs, changelogs | Diffable & portable; sanitize rendered HTML |
| **WYSIWYG** (ProseMirror/Tiptap/CKEditor) | HTML or JSON | Non-technical email/article authoring | Heavy JS, complex paste/XSS sanitization, harder a11y |
| **Block editor** (JSON schema blocks) | Structured JSON | Multi-channel CMS / custom embeds | Validated schema; high build complexity |

*Security mandate:* **neither HTML nor Markdown is safe by default.** Always sanitize user-generated HTML server-side against an explicit tag/attribute allowlist (XSS defense).

---

## 7. Bulk-Action Toolbars

- **Explicit two-tier selection scope (never ambiguous "Select All"):**
  1. Checking the table header checkbox selects **only the visible page** (`25 rows on this page selected`).
  2. Display an immediate contextual banner offering: **`Select all 14,200 matching this filter`** (naming the active filter so users can verify scope!).
- **Contextual toolbar placement:** appear directly tied to the table/list once `count >= 1`; disable single-row action buttons while bulk bar is active to prevent conflicting clicks.
- **Safety:** put destructive actions (`Delete`) at the end with destructive styling and proportional confirmation (confirm count + scope!).
- **Filter change resets selection** (silently carrying 4 selected rows across a filter redefines what "those 4" means!). Report **partial failures** item-by-item (`22 updated, 3 failed — view details`).

---

## 8. Optimistic Updates & Undo Flows

| Action Profile | Strategy | Reason |
|---|---|---|
| **Frequent, high success, easily reversible** (toggle star, mark read, reorder, archive) | **Optimistic + Undo snackbar** | 0.1s feel; prevents double-click duplicate writes |
| **Routine soft-delete** (archive message, remove row with trash) | **Optimistic (or soft-delete) + Undo snackbar** | Zero modal friction; pause auto-hide on focus/hover |
| **Irreversible destructive** (delete account, drop DB, revoke prod key) | **Pessimistic + Confirmation modal** *(type entity name if catastrophic)* | Cannot be undone safely |
| **Financial, security, legal, permission writes** | **Pessimistic (wait for server confirm)** | Wrong optimistic state is unacceptable |

- **Targeted rollback (avoid "Time-Traveling Rollback"):** never restore an old whole-list snapshot on failure (it wipes concurrent succeeded edits!). Undo **only the failed intent**, keep server mutations idempotent (idempotency keys + version checks), and **always surface a visible error** explaining the revert.
- **Confirmation fatigue, retention & autosave:** see [ux-principles-and-flows.md](./ux-principles-and-flows.md) §4 (warning habituation, 7–30 day soft-delete TTL vs. **GDPR verifiable hard delete**, and separating continuous **Draft autosave** from explicit **Publish**).

---

## 9. Filter Builders

- **Skip advanced filters** for tiny datasets (`≤ ~10–15` rows).
- **Show top 2–3 high-traffic filters inline** above results; move the rest behind a single **`Filters`** panel/drawer (or sidebar facets for e-commerce/catalogs).
- **Use checkboxes/toggles for booleans** (never `Yes/No` dropdowns); add search inside long facet lists.
- **Live vs. Apply:** use **live** filtering for fast single-click facets; use explicit **Apply** (or apply-on-close with live result count preview) inside multi-select dropdowns/panels so results don't jump mid-selection.
- **Triple redundant visibility (Pencil & Paper):** (1) active state on the control itself, (2) count badge on collapsed `Filters` button, (3) **one applied-filters chip row** with `×` removal + global **`Clear all`** + URL query-param sync.
- **Prevent zero-result dead ends:** show matching item counts beside facet options and disable conflicting combinations.

---

## 10. Large Lists: Plain DOM vs. Pagination vs. `content-visibility: auto` vs. Virtualization

| Row Count / Shape | Default Approach | Trade-Off / Caveat |
|---|---|---|
| **≤ ~100–200 simple rows** | **Plain DOM** | Simplest, full native Find-in-Page, print, and a11y. |
| **Lookup tables, search, archives** | **Server Pagination** (default 25–50/page) | Shareable URLs, reachable footer, exact jumps. |
| **Long single-page docs / logs** | **`content-visibility: auto` + `contain-intrinsic-size: auto <px>`** | Skips offscreen layout/paint; add `table-layout: fixed` on `<table>` ([modern-web-platform-and-perf.md](./modern-web-platform-and-perf.md)). |
| **1,000+ live interactive rows** | **Virtualization / windowing** | Breaks native Find-in-Page & Ctrl+F unless custom-handled; test with virtualization **ON** (`aria-rowcount`, `aria-rowindex`, focus survival on scroll). |

---

## Connected UI Context
- **Library-specific tables, charts, dates, `Cmd+K`, DnD & editors:** [open-source-ui-kits.md](./open-source-ui-kits.md) → **1 matching** `ui-kits/*.md` manual (e.g., `Bklit UI` / `TanStack Table v9` / `cmdk` in `ui-kits/shadcn-ui.md`, `MUI X`, `Mantine`, `React Aria`).
- **De-slop, UX laws, a11y & runtime checks:** [ui-unslop-workflow.md](./ui-unslop-workflow.md) · [design-md-contract.md](./design-md-contract.md) · [ux-principles-and-flows.md](./ux-principles-and-flows.md) · [accessibility-semantics.md](./accessibility-semantics.md) · [runtime-verification.md](./runtime-verification.md).
