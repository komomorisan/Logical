# Component Catalog (Bootstrap 5.3 + Universal Baseline)

Every component is defined by **purpose, use criteria, exact replacement rules (`Not for X: use Y`), and framework caveats**. If a requirement hits a "When NOT to use" rule, switch components instead of styling around it.

---

## A. Navigation & Wayfinding

| Component | Bootstrap 5.3 | When to Use | Not For X: Use Y | Key Rules & Caveats |
|---|---|---|---|---|
| **Link** | `<a href>`, `.icon-link` | Navigating to a URL, route, `#anchor`, or file download. | Not for JS actions/modals/submits: use `<button type="button\|submit">`. | Descriptive text (never `"click here"`). Supports right-click / open-in-new-tab. |
| **Navbar** | `<nav class="navbar">` | Global top-level navigation, brand, search, account trigger. | Not for in-page section switching: use `.nav-tabs`. Not for long directories: use sidebar `.list-group`. | Keep top-level items ≤ 5–7. Use `<nav>` landmark (don't add redundant `role="navigation"`). Pair with `.offcanvas` on mobile via `.navbar-expand-*`. |
| **Navs & Tabs** | `.nav`, `.nav-tabs`, `.nav-pills` | Switching distinct peer content panes (`.nav-tabs`) or secondary/vertical sub-nav (`.nav-pills`). | Not for filtering/sorting the same dataset: use Segmented Control. Not for multi-section forms with ambiguous submit scope: use inline fields or linear steps (Baymard). Not for heavy panes that slow load: use separate routes. | Use **`<button>`** (not `<a>`) for dynamic in-page tab panes (Bootstrap 5.3 docs) with `role="tablist"` / `role="tab"` / `role="tabpanel"`. |
| **Breadcrumb** | `<nav aria-label="breadcrumb">` + `.breadcrumb` | Hierarchical location when depth ≥ 3 levels. | Not for flat 1–2 level apps: omit it. Not for wizard progress: use stepper/`.progress`. | Final item is current page (`aria-current="page"`, non-clickable). |
| **Pagination** | `.pagination` | Large lookup-oriented datasets (tables, search, archives) needing exact jumps, shareable URLs, or reachable footers. | Not for casual social/discovery feeds: use Load More or infinite scroll. Not for ≤ 15–20 rows: just show them. | Display total range/count (`1–20 of 340`). |
| **Scrollspy** | `data-bs-spy="scroll"` | Long single-page reference docs with a sticky TOC. | Not for short pages or multi-page flows: omit it. | Pair with `#section` links inside `.nav` or `.list-group`. |

---

## B. Actions

| Component | Bootstrap 5.3 | When to Use | Not For X: Use Y | Key Rules & Caveats |
|---|---|---|---|---|
| **Button** | `<button type="button\|submit" class="btn">` | Triggering actions: submit, create, save, delete, toggle, open overlay. | Not for page navigation: use `<a href>`. Not for passive status/counts: use `.badge`. | Always set explicit `type`. Max **1 `.btn-primary`** per view/action area. Start labels with **action verbs** (no `-ing` gerunds). **Avoid disabled submit buttons** — keep enabled and show specific inline errors on submit (or `aria-disabled="true"` + JS block + visible reason). |
| **Close Button** | `.btn-close` | Dismissing modals, offcanvas, dismissible alerts, toasts, or removable chips. | Not for form footer cancel actions: use explicit text button `Cancel`. | Always include specific `aria-label` (e.g., `Close`, `Remove filter Open`). |
| **Button Group** | `.btn-group` | Tightly coupled actions on the same context (`Bold / Italic / Underline`, `Zoom −/+`). | Not for unrelated actions: use `.hstack.gap-2`. Not for switching unrelated pages: use `.nav-tabs`. | Bootstrap requires **`role="group"`** (or **`role="toolbar"`**) + **`aria-label`/`aria-labelledby`**. Use `.btn-toolbar` to combine multiple groups. |
| **Split Button** | `.btn-group` + `.dropdown-toggle-split` | One clear default action + 2–5 closely related variants (`Save` / `Save as draft`). | Not for equal-priority actions: use `.dropdown`. **Not supported inside `.btn-group-vertical`** (Bootstrap 5.3 caveat). | Primary segment executes the default; caret opens variants. |
| **Dropdown** | `.dropdown` | Overflow/row actions, account menus, action lists when space is tight. | Not for primary CTA: use visible `.btn`. Not for form choice entry: use `.form-select`/combobox. Not for site nav links with `role="menu"`: use disclosure `<button aria-expanded>` + `<ul><a>`. | Group destructive actions at the bottom after `.dropdown-divider`. |
| **Stretched Link** | `.stretched-link` | Single-destination cards/list items where the whole tile routes to one URL. | Not for cards containing selectable text or multiple competing controls: use explicit links/buttons. | Breaks with certain CSS `position`/`overflow` rules (`::after` covers containing block). |

---

## C. Form Inputs & Choice Controls

*Form layout canon:* **Single column**, **top-aligned static `<label>`** above each input, field width proportional to expected answer length. Do **not** hide inputs inside non-linear tabs/accordions if submission scope becomes ambiguous (Baymard).

| Component | Bootstrap 5.3 | When to Use | Not For X: Use Y | Key Rules & Caveats |
|---|---|---|---|---|
| **Form Control** | `.form-control` | Free text, email, URL, number, password, `<textarea>`, file. | Not for constrained fixed options: use radios/select/combobox. Not for predictable numeric values as `<select>` (age/year): use `<input inputmode="numeric">`. | Pair with visible `<label for="...">`. Keep `.form-text` omitted unless needed for a real constraint/format. |
| **Checkbox** | `.form-check` (`type="checkbox"`) | 0, 1, or multiple independent selections; single opt-in/consent; deferred form submit. | Not for mutually exclusive choices: use Radios. Not for immediate live toggles outside a form: use `.form-switch`. | Group related checkboxes inside `<fieldset>` + `<legend>`. |
| **Radio** | `.form-check` (`type="radio"`) | Single mutually exclusive choice, **2–5 options** (up to 6–7 depending on space), deferred submit. | Not for multi-select: use Checkboxes. Not for >7–10 options in tight space: use `.form-select` or combobox. | Wrap in `<fieldset>` + `<legend>`. Add explicit `None` if zero selection is valid. |
| **Switch** | `.form-check.form-switch` | Binary (On/Off) preference taking effect **immediately** (no Save button). | Not for forms with a Submit/Save button: use Checkbox. Not for ambiguous two-choice labels: use Radios. | Add `role="switch"`. Label positively (`Email notifications`, not `Disable emails`). |
| **Segmented Control** | `.btn-group` + `.btn-check` (radios) | Immediate single-choice view/lens/sort switch on the same page (**2–5** short labels: `Day / Week / Month`, `List / Grid`). | Not for deferred form fields with long labels: use Radios. Not for peer unrelated sections: use `.nav-tabs`. | Wrap in `role="group"` + `aria-label`. Labels 1–2 words, single line. |
| **Select** | `.form-select` | Single choice from roughly **5–10 options** (max ~15) when vertical space is tight. *Last resort* (GOV.UK / NN/g). | Not for 1 option: plain text or preselected. Not for `< 5` options (Baymard; M3 `<6`, USWDS `<7`, Carbon `<3`): use Radios. Not for `> 10–15`: use Combobox/Autocomplete or open text (if unvalidated). | Never omit `<label>` and rely on `"Select one…"`. Custom JS selects frequently break scrolling/focus—prefer native `<select>` unless filtering is needed. |
| **Combobox / Autocomplete** | *Beyond stock BS5:* `<input list>` or APG combobox | Single choice from **> 15 options** (countries, states, users) or large/dynamic datasets. | Not for short fixed lists (≤ 5): use Radios. | Keyboard contract: `Arrow` navigates, `Enter` picks, `Esc` closes. Cap visible suggestions (~5–10). |
| **Range** | `.form-range` | Approximate value on a bounded scale (volume, zoom, opacity). | Not for exact numeric entry (price, port, age): use `<input type="number">`. | Show live numeric readout if precision matters. |
| **Input Group** | `.input-group` | Literal value prefix/suffix/unit or single coupled button (`$`, `@`, `s`, search submit). | Not for decorative icons on every field or unrelated controls. | Keeps unit visually inside the control instead of wasting hint text. |
| **Floating Label** | `.form-floating` | *Rare:* ultra-minimal 1–2 field login screens with zero hint text. | Not for dense forms, long labels, hint text, or complex validation: use **top-aligned `<label>`**. | Known issues (Adam Silver / Baymard): mimics filled values, clips long labels, leaves no clean room for hints, animates poorly under zoom/motion sensitivity. |
| **Validation Feedback** | `.is-invalid` + `.invalid-feedback` | Field-level errors directly beside the failing input (link via `aria-describedby`). | Not for system outages: use `.alert`. Not for generic help text: use `.form-text`. Not in a corner `.toast`. | State *what's wrong and how to fix it* concisely (`Enter a valid email`). No `"Sorry"`, no live typing validation that scolds users mid-keystroke. |

---

## D. Categorization, Counts & Status

*(In CSS libraries, **pill** is purely a shape modifier — `.rounded-pill` — never a functional component. Keep one consistent shape per semantic kind across a screen.)*

| Component | Bootstrap 5.3 | When to Use | Not For X: Use Y | Key Rules & Caveats |
|---|---|---|---|---|
| **Badge (Count / Dot)** | `.badge.text-bg-*` (+ `.rounded-pill` or `.p-2.rounded-circle`) | Unread counts (`4`, `99+`) or tiny presence/alert dot anchored to a host icon/button. | Not for multi-word text or clickable filters: use Chip/`<button>`. **Legacy `.badge-*` & `.badge-pill` were dropped in Bootstrap 5.** | Cap counts (`99+` prevents overlap). Always add **`.visually-hidden` context** (`<span class="badge text-bg-secondary">4</span> <span class="visually-hidden">unread messages</span>`). Never pulse dots unless real live telemetry. |
| **Lozenge / Status** | Static `.badge.text-bg-*` (semantic color) | High-importance workflow/system status, priority, or permissions (`Blocked`, `In progress`, `Read only`, `P1`). | Not for low-priority descriptive taxonomy/topics: use Tag. Not for interactive status change: use Dropdown trigger. | Sentence case (not ALL CAPS). Non-interactive, short (never truncate — non-focusable!). Pair color with text or icon. Max 1 per row/object. |
| **Tag / Label** | Static subtle `.badge` (`text-bg-light.border` or subtle tint) | Low-priority descriptive metadata / taxonomy (`backend`, `billing`, `docs`). | Not for critical status/priority: use Lozenge. Not for removable/filterable controls: use Chip. | Group cleanly inside a wrapping row. Don't put `NEW`/`BETA`/`AI` pills on every card or title. |
| **Chip** | `<button>` or `.hstack` pill + `.btn-close` | Interactive filters (toggle), removable input tokens (`Assignee: Ada ×`), or suggestion/assist triggers. | Not for passive status/counts: use Badge/Lozenge. **Bootstrap 5 dropped hover/focus on `.badge` links** — build chips with `<button>`, not `<a>/<span class="badge">`. | Distinct border/button affordance signals clickability. Material 3 rule: avoid displaying a single chip alone in isolation. |

---

## E. Content & Data Display Containers

| Component | Bootstrap 5.3 | When to Use | Not For X: Use Y | Key Rules & Caveats |
|---|---|---|---|---|
| **Data Table** | `<table>`, `.table`, `.table-responsive` | Multi-record collections compared across columns, sorted, filtered, or bulk-acted on. | Not for media/exploratory browsing: use Card Grid. Not for 1 object's metadata: use `<dl>`. Not for page layout: use grid. | Light row hairlines (no heavy gridlines/zebra box soup). Right-align numbers (`text-end`), trailing column for row actions, `<th scope="col\|row">`. |
| **List Group** | `.list-group` | Linear vertical stream of text-dominant items (inbox, logs, settings menu). | Not for multi-column numeric comparison: use `<table>`. Not for independent visual tiles: use `.card`. | Add `.list-group-item-action` **only** on `<a>` or `<button>` (never `<li>`/`<div>`). Use `.list-group-flush` inside `.card`/`.offcanvas` to avoid double borders. |
| **Description List** | `<dl>`, `<dt>`, `<dd>` | Key-value attributes of **one** entity (profile, invoice details, server specs). | Not for multi-row collections: use `<table>`/`.list-group`. Not for wrapping 6 attributes in 6 mini-cards. | Zero-box semantic alternative to dashboard mini-cards. |
| **Card** | `.card` | Self-contained independent content unit: media tile in a grid, distinct chart/KPI widget, or bounded auth box. | Not for every row in a list: use hairlines / `.list-group`. Not for wrapping every paragraph. **Not for cards inside cards:** flatten with spacing, hairlines, `<dl>`, or `.list-group-flush`. | Use one surface cue (border *or* shadow *or* background—not all three). Shadows only for floating layers. |
| **Carousel** | `.carousel` | *Rare:* user-controlled optional photo/media gallery. | Not for critical announcements, hero CTAs, or essential content (users skip slides past #1). | Prefer a simple grid or single focused section. Avoid auto-advance (or provide Pause). |

---

## F. Overlays & Progressive Disclosure

| Component | Bootstrap 5.3 | When to Use | Not For X: Use Y | Key Rules & Caveats |
|---|---|---|---|---|
| **Collapse** | `.collapse` | Single show/hide toggle for secondary or conditional details (`Show advanced options`). | Not for hiding essential required fields: keep visible. | Trigger must be `<button>` with `aria-expanded` and `aria-controls`. |
| **Accordion** | `.accordion` | Stacked collapsible document sections (FAQs, grouped optional settings, dense mobile views). | Not for hiding primary content everyone needs. Not for non-linear multi-section forms with ambiguous save scope (Baymard). Not for nested accordions. | Sequential step-by-step accordions (with done summaries) are okay; ad-hoc edit accordions confuse submit behavior. |
| **Popover** | `.popover` | Trigger-anchored compact rich info or micro-widget (quick share URL, compact picker). | Not for complex multi-field forms: use Offcanvas/Page. Not for action menus: use `.dropdown`. Not for critical errors: use inline/Alert. | Dismiss on outside click / `Esc`. Never nest popovers. |
| **Tooltip** | `.tooltip` | Brief non-critical hint on hover/focus (icon button name, acronym, truncated value). | Not for **essential instructions, constraints, or errors** (hover doesn't exist on touch!). | Max 1 short phrase. Trigger must be keyboard-focusable (never bare native `disabled` button!). |
| **Offcanvas (Drawer)** | `.offcanvas` | Side/bottom panel keeping list context visible (record inspector, deep filters, multi-field form, mobile nav). | Not for blocking critical confirmations: use `.modal`. Not for deep multi-page workflows: use dedicated page. | Bootstrap JS adds `role="dialog"` automatically; author **must** add `aria-labelledby` pointing to `.offcanvas-title` + `.btn-close`. |
| **Modal (Dialog)** | `.modal` | Blocking critical task: irreversible confirmation, hard block, tiny 1–3 field required decision. | Not for routine confirmations: use `.toast`. Not for long forms or tasks needing background context: use `.offcanvas`/page. **Not for nested modals** (Bootstrap supports only 1 modal at a time!). | Bootstrap JS adds `role="dialog"` automatically; author **must** add `aria-labelledby` (and optional `aria-describedby`). Trap focus; `Esc` closes; restore focus on close. |

---

## G. System Feedback & Loading States

| Component | Bootstrap 5.3 | When to Use | Not For X: Use Y | Key Rules & Caveats |
|---|---|---|---|---|
| **Alert / Banner** | `.alert` | Persistent contextual system notice, outage, quota warning, or workspace banner. | Not for explanatory prose / `"Note:"` / `"Tip:"` text: delete it. Not for single-field errors: use `.invalid-feedback`. Not for routine saves: use `.toast`. | Max 1 prominent alert per context. Avoid alert fatigue. |
| **Toast / Snackbar** | `.toast` | Transient, non-critical, supplemental confirmation (`Saved`, `Copied`) or brief reversible action (`Archived · Undo`). | Not for critical errors or info users *must* read (WCAG 2.2.1!). Not for form validation errors: use inline `.invalid-feedback`. **Not while a `.modal` is open** (Chrome Modern Web Guidance: outside content is inert!). | Container must pre-exist in DOM with `role="status"` / `aria-live="polite"`. Pause auto-dismiss if focus enters toast controls. In modern top-layer implementations, use `popover="manual"` (no light-dismiss). |
| **Progress** | `.progress` | Determinate wait where % or step count is known (upload, import, wizard). | Not for unknown duration waits: use `.spinner-*` or `.placeholder`. | Set `role="progressbar"`, `aria-valuenow`, `aria-valuemin`, `aria-valuemax`. |
| **Spinner** | `.spinner-border` / `.spinner-grow` | Short indeterminate wait (`1–10s`), especially inline in an active button/widget. | Not for initial full-page load with known shape: use `.placeholder`. Not for known %: use `.progress`. | Include `.visually-hidden` text (`Loading…`). Prevent double-submit. |
| **Placeholder** | `.placeholder` | Initial load skeleton matching known content geometry (rows, cards, profile). | Not for button submit feedback: use `.spinner-border`. Not for empty datasets: use empty state. | Match real geometry to prevent layout shift. |

*Latency ladder & empty/degraded states:* `≤100ms` = no loader · `100ms–1s` = delay indicator `300–500ms` · `1–10s` = honest spinner/skeleton · `>10s` = determinate progress + cancel/background (never fake delays — [ux-principles-and-flows.md](./ux-principles-and-flows.md) §6). Separate **4 empty-state subtypes**: first-run, zero-search-results, filtered-empty (`Clear filters`), and permissions/error-empty; keep **partial / stale / offline** states explicitly labeled instead of hiding or showing blank UI.

*Dec 2026 Baseline caveats (native HTML replacements):* `popover="hint"` silently degrades to `manual` on older browsers (feature-check `el.popover === "hint"`), `<dialog closedby>` keeps default `closerequest` on dirty forms, omit exclusive `<details name>` on comparison views (auto-close jumps viewport), and treat `appearance: base-select` as progressive enhancement only. Full matrix: [modern-web-platform-and-perf.md](./modern-web-platform-and-perf.md).

---

## H. Layout Primitives & Helpers (Use Before Custom CSS)

- **Grid**: `.container`, `.row`, `.col-*`, `.g-*`.
- **Stacks**: `.hstack`, `.vstack` (flex + gap).
- **Hairline Dividers**: `.vr` (vertical rule), border utilities / `<hr>` (row separation without boxes).
- **Ratio**: `.ratio.ratio-16x9`.
- **Truncation**: `.text-truncate` (never on non-focusable status lozenges).
- **Accessibility**: `.visually-hidden`, `.visually-hidden-focusable`, `.focus-ring`.

---

## Connected UI Context
- **Using React/Vue/Svelte/Tailwind/CSS/WC kits?** [open-source-ui-kits.md](./open-source-ui-kits.md) → load the **1 matching** `ui-kits/*.md` manual · [framework-mappings.md](./framework-mappings.md).
- **De-slop / redesign / lock tokens:** [ui-unslop-workflow.md](./ui-unslop-workflow.md) · [design-md-contract.md](./design-md-contract.md).
- **Tie-breakers, UX & a11y:** [confused-pairs.md](./confused-pairs.md) · [ux-principles-and-flows.md](./ux-principles-and-flows.md) · [accessibility-semantics.md](./accessibility-semantics.md) · [modern-web-platform-and-perf.md](./modern-web-platform-and-perf.md) · [microcopy-and-noise.md](./microcopy-and-noise.md).
- **Verify & stop cleanly:** [runtime-verification.md](./runtime-verification.md) · [convergence-protocol.md](./convergence-protocol.md).
