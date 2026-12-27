---
name: logical
description: >-
  Use when designing, building, auditing, or refactoring web/app UIs,
  templates, forms, dashboards, design tokens, responsive layouts, complex
  widgets, i18n/RTL, auth/error pages, or print styles (Bootstrap, Go
  templates/HTMX, Tailwind/shadcn, Vue, mobile) — or managing project failure
  memory (`MEMORY.md`), code modularity/comments, and plan fidelity. Enforces
  canonical components, minimal copy, multi-directional research, zero-finding
  audit convergence, honest reporting, and no gratuitous custom UI or
  feature padding.
---

# Logical

Choose components by *behavior, cardinality, and interruption level*—never by visual habit. Strip prose that does not earn its space. Never invent custom UI when a standard primitive works.

## Four Non-Negotiable Laws

1. **Standard Before Custom.** Use native HTML or a standard component primitive first. Never hand-roll buttons, toggles, tables, menus, modals, badges, or nested boxes with ad-hoc `<div>`s and custom CSS.
2. **Earn Every Word.** *"If you find yourself having to explain how the user interface works, that's a sign something has gone wrong. Fix the interface."* (GOV.UK) Delete every note, subtitle, tip, and banner that fails the **Delete Test**.
3. **Research Before Guessing.** When uncertain about a component pattern, framework API, or edge case, never stop after 1–2 keyword searches. Search from **multiple distinct directions** using [research-protocol.md](./references/research-protocol.md).
4. **Follow the Plan & Report Honestly.** Execute the user's plan/spec verbatim with minimal scope — never silently override it because you think you know better. Stop and ask on real flaws/ambiguities. Never fake completion, weaken checks, claim unrun checks passed, or pad feature suggestions past what actually adds value. See [plan-fidelity-and-honesty.md](./references/plan-fidelity-and-honesty.md).

## Workflow

0. **Check Project Memory (if `MEMORY.md` exists):** Read `MEMORY.md` before editing so known project traps aren't repeated. If it contradicts current code/tests, trust the code/tests and update or remove the stale entry via `scripts/memory_tool.py`. See [ai-memory.md](./references/ai-memory.md).
1. **Research (when pattern, API, or trade-off is not 100% settled):** Follow [research-protocol.md](./references/research-protocol.md) — decompose into distinct directions (primary spec, empirical UX, competing systems, counter-evidence, accessibility edge cases, recency), run 8–12+ distinct queries (≥10 for deep research), and read primary pages rather than snippets.
2. **Classify the UI job** via the [Fast Component Router](#fast-component-router) and tie-breakers in [confused-pairs.md](./references/confused-pairs.md).
3. **Select exact primitives & keep code/UI modular:** Pick primitives from [component-catalog.md](./references/component-catalog.md), confirm semantics in [accessibility-semantics.md](./references/accessibility-semantics.md), and follow deep-module / Rule-of-Three / signal-only comment rules in [modularity-and-comments.md](./references/modularity-and-comments.md).
4. **Run the Copy Deletion Pass & Anti-Box-Soup Check** (full rules in [microcopy-and-noise.md](./references/microcopy-and-noise.md)).
5. **Verify deterministically & converge:** Run the static auditor on created or modified markup/templates:
   ```bash
   python3 .agents/skills/logical/scripts/ui_audit.py <path-or-dir>
   ```
   *(Adjust path if running straight from `skills/logical/scripts/ui_audit.py` or a global install.)*
   Fix every `ERROR`. For each `WARN`, either fix it or mark an intentional choice with `<!-- logical-ignore: <rule-id> — <reason> -->`. For rendered UIs, also run the checks in [runtime-verification.md](./references/runtime-verification.md) (computed contrast, 320px reflow, target sizes, focus traps, dark/light). Record any newly discovered non-obvious failure trap in `MEMORY.md` with `scripts/memory_tool.py set`.
6. **Audit / Deslop Mode (zero-finding harmony):** When asked to review, critique, or remove slop, follow [convergence-protocol.md](./references/convergence-protocol.md):
   - **Closed rulebook only** — flag only concrete violations of a written rule ID with `file:line`, quote, and 1-line failure scenario.
   - **Zero findings is a valid passing result.** If nothing breaks a written rule, output `Verdict: CLEAN — 0 errors, 0 warnings`, list `checked_clean` files, and **stop** (no invented nits, no trailing "optional ideas").
   - Re-reviews after round 1 inspect **only the diff**, honor `logical-ignore` suppressions, and stop after at most **3 rounds**.

## Fast Component Router

| Job / Data Shape | Canonical Component | Bootstrap 5.3 Baseline |
|---|---|---|
| Go to URL, `#anchor`, or download | Link | `<a href>` (`.btn` only for primary nav CTA) |
| Trigger an action | Button (max 1 primary per view) | `<button type="button\|submit" class="btn">` |
| Cluster related actions on same target | Button Group / Toolbar | `.btn-group` / `.btn-toolbar` (`role` + `aria-label`) |
| Immediate view/mode switch (2–5 short options) | Segmented Control | `.btn-group` + `.btn-check` radios |
| Switch distinct peer panes / sub-pages | Nav Tabs / Pills | `.nav-tabs` (`<button>` for panes) / `.nav-pills` |
| Overflow action list | Dropdown | `.dropdown` (never `role="menu"` for site nav) |
| Binary setting, **immediate** effect (no Save) | Switch | `.form-check.form-switch` |
| Binary opt-in or multi-select (deferred submit) | Checkbox | `.form-check` (`type="checkbox"`) |
| Single choice, 2–5 options (max 6–7), deferred | Radio Group | `.form-check` (`type="radio"`) inside `<fieldset>` |
| Single choice, ~6–10 options (max ~15), tight space | Select (last resort) | `.form-select` |
| Single choice, 1 option / >15 / dynamic dataset | Plain text / Combobox / Autocomplete | Never a 1-item or 50-item plain `<select>` |
| Unread count or dot overlay | Badge | `.badge.text-bg-*` (+ `.visually-hidden` context) |
| High-priority workflow/system status | Status / Lozenge | Static `.badge.text-bg-*` (sentence case, icon+text) |
| Low-priority category/topic metadata | Tag / Label | Static subtle `.badge` in a wrapping group |
| Clickable/removable filter or input token | Chip | `<button>` (or wrapper + `.btn-close`), never `<span>` |
| Key-value attributes of **one** entity | Description List | `<dl>` / `<dt>` / `<dd>` |
| Records compared across columns / sorted / bulk-acted | Data Table | `<table>` + `.table` + `.table-responsive` |
| Linear text-dominant stream / settings menu | List Group | `.list-group` (`.list-group-item-action` on `<a>`/`<button>` only) |
| Browsable visual items / independent KPI widgets | Card Grid | `.card` (never nested `.card > .card`) |
| Optional FAQ or dense document blocks | Accordion / Collapse | `.accordion` / `.collapse` |
| Context-preserving detail, filter, or long form | Offcanvas (Drawer) | `.offcanvas` (`aria-labelledby` required) |
| Blocking critical confirmation / short 1–3 field choice | Modal | `.modal` (max 1 open; no nested modals) |
| Brief non-essential hover/focus hint | Tooltip | `.tooltip` (never required info or errors) |
| Rich trigger-anchored info / micro-widget | Popover | `.popover` |
| Persistent system state, outage, or risk | Alert / Banner | `.alert` (max 1 prominent per context) |
| Field validation error | Inline feedback | `.is-invalid` + `.invalid-feedback` (`aria-describedby`) |
| Transient confirmation / reversible `Undo` | Toast / Snackbar | `.toast` (polite live region; **never inside a modal**) |
| Known % / unknown short wait / known page shape | Progress / Spinner / Placeholder | `.progress` / `.spinner-*` / `.placeholder` |
| Lookup table, search results, archives | Pagination | `.pagination` |

## The Copy Deletion Pass (3-Question Delete Test)

Keep visible prose **only** if at least one answer is **YES**:
1. **Task safety/completion:** Would a competent user enter wrong data or miss a constraint without it? *(format, irreversible consequence, rule)*
2. **Dynamic state/error:** Does it surface live status, counts, or a real error? *(e.g., `Sync paused: invalid token`)*
3. **Essential identification:** Does it label a control, column, heading, or icon?

If all three are **NO** → **delete the DOM node.** No subtitles restating headings, no `"Note:"`/`"Tip:"` callouts, no `"Manage your X here."`, no `"Use this section to…"`, no `"Sorry"` in validation errors, no color/position-only directions (`"click the green button"`), no context leakage (internal architecture trivia in user copy).

Lowest-noise placement ladder: `Better label/control` → `Inline hint (≤10–12 words)` → `Progressive disclosure` → `Non-critical tooltip` → `Alert (real state/risk only)`.

## Anti-Box-Soup & No-Custom-UI Gate

- **Proximity before borders:** `internal gap < external gap`. Separate rows with light hairlines, not one card per row. Pick **one** of border, shadow, or tinted background—never all three. Shadows belong only on floating layers (dropdown, popover, dialog, toast).
- **Escalation ladder:** (1) standard component → (2) compose 2 standard components + `.hstack`/`.vstack`/grid → (3) custom only with a 1-line comment naming the missing primitive and its ARIA/keyboard contract.

## Hard Bans ("Not for X: use Y")

- Not for JS actions: use `<button type="button">` (never `<div onclick>`, `<span onclick>`, or `<a href="#">`).
- Not for navigation: use `<a href>` (never `<button>` with `location.href`).
- Not for deferred form saves: use Checkbox (never `.form-switch` inside a submit `<form>`).
- Not for filtering the same list: use Segmented Control (never Tabs).
- Not for multi-section forms with ambiguous submit scope: list fields inline or step-by-step (never ad-hoc tab/accordion forms).
- Not for 1–4 options: use plain text (1) or Radios (2–4) (never `<select>`).
- Not for >15 options: use Combobox/Autocomplete (never giant `<select>`).
- Not for blocking form submission: keep Submit enabled and show inline errors on submit (never mysteriously disabled Submit without explanation).
- Not for inside a modal: use inline alert inside modal (never corner `.toast` while a modal is open).
- Not for site navigation menus: use disclosure `<button aria-expanded>` + `<ul><a>` (never `role="menu"`).
- Not for static note text: delete it (never `.alert-info`, fake `NEW`/`BETA`/`AI` badges, or pulsing dots).
- Not for cards inside cards: flatten with spacing, hairlines, `<dl>`, or `.list-group-flush`.
- Not for legacy Bootstrap 5 badges: use `.text-bg-*` and `.rounded-pill` (never dropped `.badge-*` / `.badge-pill`).
- Not for hiding essential instructions: place inline (never hover-only Tooltip or placeholder-as-label).

## References

**Core UI selection & quality**
- [component-catalog.md](./references/component-catalog.md) — Full Bootstrap 5.3 + universal component catalog & caveats.
- [confused-pairs.md](./references/confused-pairs.md) — Decision matrices for every commonly confused pair & exact thresholds.
- [microcopy-and-noise.md](./references/microcopy-and-noise.md) — Copy budgets, GOV.UK/Polaris/Atlassian/Apple rules, AI-slop bans, before/after rewrites.
- [accessibility-semantics.md](./references/accessibility-semantics.md) — Native HTML, WAI-ARIA APG contracts, and lethal ARIA traps.

**Visuals, layout, complex widgets & platforms**
- [visual-design-systems.md](./references/visual-design-systems.md) — DTCG 2025.10 tokens, OKLCH, WCAG 2.2 vs. APCA, dark mode, type/space/elevation scales, icons, motion.
- [responsive-layout.md](./references/responsive-layout.md) — Intrinsic grids, `@container` queries, mobile nav transforms, responsive tables, 320px reflow, `svh`/`dvh`, safe areas.
- [complex-app-patterns.md](./references/complex-app-patterns.md) — Charts, date pickers, wizards, `Cmd+K`, drag-and-drop/kanban (SC 2.5.7), editors, bulk toolbars, optimistic/undo, filters.
- [framework-mappings.md](./references/framework-mappings.md) — Bootstrap 5.3, Go `templ`/`html/template` + HTMX, Tailwind v4 + shadcn/ui (Base UI vs. Radix), Vue/Reka UI, iOS HIG & Material 3.
- [cross-cutting-ux.md](./references/cross-cutting-ux.md) — i18n/RTL logical CSS, passkeys/MFA/step-up/RBAC, 401/403/404/500/offline/timeout pages, print stylesheets.
- [runtime-verification.md](./references/runtime-verification.md) — Playwright + `axe-core` rendered matrix, SC 2.5.8 target size, 320px reflow, and honest scanner limits.

**Engineering & agent discipline**
- [plan-fidelity-and-honesty.md](./references/plan-fidelity-and-honesty.md) — Obey explicit plans verbatim, minimal scope, stop-and-escalate (`BLOCKED`), anti-shortcut integrity, honest ideation (anti-feature-padding), and evidence-tiered reporting.
- [modularity-and-comments.md](./references/modularity-and-comments.md) — Deep modules, Rule of Three, complexity thresholds, modular UI composition, and signal-only `"why, not what"` comments.
- [ai-memory.md](./references/ai-memory.md) — Compact AI-first `MEMORY.md` format (`TRAP`/`FACT`/`DECISION`), ground-truth guard, pruning, and `scripts/memory_tool.py`.
- [convergence-protocol.md](./references/convergence-protocol.md) — Zero-finding audit & convergence loop (stopping hallucinated slop, closed rulebook, steelman filter, `logical-ignore`, diff-only reruns).
- [research-protocol.md](./references/research-protocol.md) — Multi-directional research loop (10+ distinct angles, primary sources, disconfirmation, saturation).
