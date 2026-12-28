# Accessibility & Semantics (Native HTML + WAI-ARIA APG)

**First rule of ARIA:** *No ARIA is better than bad ARIA.* Never add ARIA when a native HTML element already provides the role, state, and keyboard contract (`<button>`, `<a href>`, `<input>`, `<select>`, `<label>`, `<fieldset>`, `<legend>`, `<table>`, `<dl>`, `<nav>`, `<dialog>`).

---

## Pattern Contracts

| Pattern | Native Element / Role | Key Attributes | Keyboard Contract | Common AI Mistake |
|---|---|---|---|---|
| **Link** | `<a href="...">` | `aria-current="page"` on active nav/breadcrumb | `Enter` activates | `<a href="#">` used for JS action; redundant `role="link"` |
| **Button** | `<button type="button\|submit">` | `aria-label` only if icon-only; `disabled` sparingly | `Enter` & `Space` | `<div onclick>`; missing `type`; redundant `role="button"` |
| **Toggle Button** | `<button type="button">` | `aria-pressed="true\|false"` | `Enter` & `Space` | Ambiguous label + color-only toggle |
| **Checkbox** | `<input type="checkbox">` + `<label>` | Group in `<fieldset><legend>`; `indeterminate` for mixed | `Space` toggles | Using for mutually exclusive choices |
| **Radio Group** | `<input type="radio" name="...">` | Shared `name`; `<fieldset><legend>` | `Tab` enters; `Arrow` selects | Missing `<fieldset><legend>` |
| **Switch** | `<input type="checkbox" role="switch">` | Associated `<label>` | `Space` toggles | Inside a Save-submitted `<form>` |
| **Select** | `<select>` + `<label for>` | Explicit `<label>` | `Arrow` / type-ahead | Replacing label with placeholder `<option>` |
| **Combobox** | `<input role="combobox">` + listbox | `aria-expanded`, `aria-controls`, `aria-autocomplete`, `aria-activedescendant` | `Arrow` navigates; `Enter` picks; `Esc` closes | Hand-rolling without keyboard model |
| **Tabs** | `role="tablist"` > `button[role="tab"]` + `role="tabpanel"` | `aria-selected`, `aria-controls`, `aria-labelledby` | `Arrow Left/Right` moves tabs; `Tab` enters panel | Using `<a>` links or filtering a list with tabs |
| **Disclosure / Collapse** | `<button type="button">` | `aria-expanded`, `aria-controls` | `Enter` & `Space` | Hiding state in CSS class only |
| **Accordion** | Heading wrapping `<button>` + region | `aria-expanded`, `aria-controls` | `Enter` / `Space` | Nested accordions; skipped heading levels |
| **Site Nav Dropdown** | APG Disclosure: `<button>` + `<ul><li><a>` | `aria-expanded` | `Enter`/`Space`/`Esc` | **Misusing `role="menu"` / `role="menubar"`** for site navigation |
| **App Action Menu** | `<button aria-haspopup="menu">` + `role="menu"` | `aria-expanded`; `role="menuitem"` | Single Tab stop; `Arrow` keys; `Esc` closes | Missing arrow-key model |
| **Modal Dialog** | `.modal` (BS5 JS adds `role="dialog"`) | `aria-modal="true"`, `aria-labelledby` (BS5 requires author to add!) | Focus trapped; `Esc` closes; restore focus | Nested modals; missing `aria-labelledby` |
| **Offcanvas / Drawer** | `.offcanvas` (BS5 JS adds `role="dialog"` if modal) | `aria-labelledby`, `.btn-close` | `Esc` closes; restore focus | Missing title or close button |
| **Button Group / Toolbar** | `role="group"` or `role="toolbar"` | `aria-label` or `aria-labelledby` | For `toolbar`: single tab stop + `Arrow` keys | Unlabeled group or icon-only buttons |
| **Tooltip** | Trigger + `role="tooltip"` | `aria-describedby` | Hover **and** focus; `Esc` dismisses; hoverable | Essential info or errors in hover-only tooltip; on native `disabled` button |
| **Alert / Error** | `.alert` (`role="alert"` only urgent) | Inline: `aria-invalid="true"` + `aria-describedby` | Non-focus-stealing live announcement | `role="alert"` on static note text |
| **Toast / Status** | Pre-existing `role="status"` / `aria-live="polite"` | Pause timer on focus if actionable; append `"Actions available"` | Never steal focus | Injecting container+text in same tick; `assertive` for routine saves; **toast while modal is open** |
| **Table** | `<table>`, `<thead>`, `<tbody>`, `<th scope>` | `<caption>` or `aria-label` | Cell navigation | Fake `<div>` flex/grid tables |
| **Description List** | `<dl>`, `<dt>`, `<dd>` | Direct pairs | Key-value reading | Bold `<span>` pseudo-lists |

---

## Seven Lethal WAI-ARIA & WCAG Traps

1. **`role="menu"` on site navigation:** Triggers application-mode expectations (`menuitem`, single Tab stop, arrow keys) that break normal link navigation. Use APG disclosure (`<button aria-expanded>` + `<ul><li><a>`) instead.
2. **Label in Name mismatch (WCAG 2.5.3):** Setting `aria-label="Submit order"` on a button displaying `"Place order"` breaks speech-recognition tools. The visible text must appear inside `aria-label` (or omit `aria-label`).
3. **`aria-hidden="true"` on a focusable element:** Keyboard users tab into a ghost control with no name or role. Use `hidden` / `display: none` instead.
4. **Redundant roles on native elements:** `<button role="button">`, `<nav role="navigation">`, `<a href role="link">` clutter markup and risk overriding native behavior. Remove them.
5. **`aria-disabled="true"` changes meaning, not behavior:** Native `disabled` blocks events; `aria-disabled` does **not**. You must intercept click/Enter/Space in JS—otherwise a "disabled" link still navigates!
6. **Live region timing & politeness:** The `aria-live` container must **already exist in the DOM** before text is inserted (creating element + text in the same tick fails across screen readers). Use `polite` (`role="status"`) for saves/toasts; reserve `assertive` for genuine urgent failures.
7. **`tabindex > 0` & skipped headings:** Never use positive `tabindex` (breaks natural reading order). Never skip heading levels (`h1` → `h3`). Never hide focus outlines without a visible replacement (`.focus-ring` / `:focus-visible`).

---

## Focus, Touch, Reflow & Contrast Rules

- **Modal/Offcanvas lifecycle:** open → move focus inside; open modal → trap focus; close → return focus to trigger. Never open a toast outside an inert modal dialog.
- **Touch has no hover:** Never gate required instructions, errors, or primary actions behind hover/tooltips.
- **WCAG 1.4.4 / 1.4.10 / 1.4.12 / 2.2.1:** Toasts and overlays must remain legible at 200% zoom, adjusted text spacing, and 320×256 reflow; any information in an auto-dismissing toast that users *need* must also exist persistently elsewhere.
- **Color is never the sole indicator:** Pair badges, errors, and status colors with text or icon (+ `.visually-hidden` context on bare numeric badges).
- **Disabled controls:** Contrast exemptions do not make mysterious buttons usable—keep form submit enabled with inline errors, or explain visibly why a control is disabled.

---

## Connected UI Context
- **Kit-specific ARIA/primitive contracts & stock SC 1.4.11 traps:** [open-source-ui-kits.md](./open-source-ui-kits.md) → **1 matching** `ui-kits/*.md` manual · [component-catalog.md](./component-catalog.md) · [confused-pairs.md](./confused-pairs.md).
- **De-slop, tokens, responsive & inclusive UX:** [ui-unslop-workflow.md](./ui-unslop-workflow.md) · [design-md-contract.md](./design-md-contract.md) · [responsive-layout.md](./responsive-layout.md) · [ux-principles-and-flows.md](./ux-principles-and-flows.md) · [cross-cutting-ux.md](./cross-cutting-ux.md).
- **Runtime testing & honest reporting:** [runtime-verification.md](./runtime-verification.md) · [convergence-protocol.md](./convergence-protocol.md).
