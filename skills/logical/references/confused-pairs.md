# Confused Component Pairs (Decision Matrices)

Use these sharp tie-breakers whenever two components look similar or authorities draw nuanced boundaries.

---

## 1. Button vs Link

| Question | `<a href="...">` (Link) | `<button type="...">` (Button) |
|---|---|---|
| Changes URL or downloads a file? | **Yes** | No |
| Mutates state, submits form, toggles UI, opens dialog? | No | **Yes** |
| Keyboard activation | `Enter` only | `Enter` **and** `Space` |
| Right-click "Open in new tab" works? | Yes | No |

*Rule:* `<a>` with `.btn` is valid **only** for navigation CTAs (e.g., `/projects/new`). Never `<a href="#" class="btn">` for a JS action.

---

## 2. Button Group vs Segmented Control vs Tabs vs Pills vs Dropdown

| Component | Acts On | Selection State | Changes URL / Major Pane? | Max Items |
|---|---|---|---|---|
| **Button Group** (`.btn-group`) | Related **actions** (Bold/Italic, Zoom −/+) | None (or independent toggles) | No | ~2–5 |
| **Segmented Control** (`.btn-group` + `.btn-check` radio) | **Same** data/view lens (`Day/Week/Month`, `List/Grid`) | Exactly 1 active, immediate | No | 2–5 |
| **Tabs** (`.nav-tabs`) | Distinct **peer sections** (`Overview / Logs / Settings`) | Exactly 1 active | Switches entire panel (ideal: URL-addressable) | ~2–6 |
| **Pills** (`.nav-pills`) | Secondary/vertical sub-nav | 1 active | Yes | ~2–8 |
| **Dropdown** (`.dropdown`) | Overflow/secondary **commands** | Hidden until opened | Action or route per item | ~2–10 |

*Tie-breaker:* Different *lens* on the same data → **Segmented Control**. Different *section/content* → **Tabs**. *Commands* → **Button Group** or **Dropdown**.

---

## 3. Choice Controls & Exact Option Thresholds

Sources disagree slightly on exact cutoffs by context — use this triangulated range:
- **Carbon:** `< 3` options → avoid `<select>` (use radios).
- **Baymard (e-commerce testing):** `< 5` **OR** `> 10` options → `<select>` is a poor choice. *(55% of users open optional 1–4 option dropdowns just to peek and immediately close them!)*
- **Material Design 3:** `< 6` options → prefer visible controls.
- **USWDS:** `< 7` options → use radios.
- **NN/g (2026) & GOV.UK:** treat `<select>` as a *last resort*; moderate range is roughly **5–10** (max ~15); beyond **15** → combobox.

| Control | Option Count | Selection | Timing | Best For |
|---|---|---|---|---|
| **Plain text / Preselected** | 1 | Fixed | N/A | Only 1 valid option exists (never a 1-item `<select>`) |
| **Switch** (`.form-switch`) | 2 (on/off) | 1 | **Immediate** (no Save) | Live preferences (`Dark mode`, `Auto-renew`) |
| **Checkbox** (`.form-check`) | 1 or many | 0 to all | Deferred (Submit) | Multi-select, opt-ins, standalone consent |
| **Radio** (`.form-check`) | **2–5** (max 6–7) | Exactly 1 | Deferred (Submit) | Short mutually exclusive set needing fast scan |
| **Select** (`.form-select`) | **~5–10** (max ~15) | Exactly 1 | Deferred / Apply | Tight-space moderate fixed list |
| **Typed input (`inputmode`)** | Predictable | Free/masked | Deferred | Familiar values (age, birth year, height — never `<select>`) |
| **Combobox / Autocomplete** | **> 15** or dynamic | 1 (or search) | Filter / Submit | Countries, states, users, huge/dynamic lists |

*Hard rule:* Never put a **Switch** inside a form submitted with a `Save` button. Never use `<select>` for `Yes / No`, 2–4 choices, or 100+ unsearchable items.

---

## 4. Badge vs Lozenge/Status vs Tag vs Chip vs Pill

| Term | Core Role | Interactive? | Prominence | Example |
|---|---|---|---|---|
| **Badge** | Count or dot overlay (M3: 6dp dot / 16dp count, cap `99+`) | **No** | Anchored to host icon/button | `4`, `99+` |
| **Lozenge / Status** | Important workflow state, priority, or permission (Atlassian) | **No** (use dropdown trigger if editable) | High (semantic color + icon/text) | `Blocked`, `In progress`, `Read only` |
| **Tag / Label** | Low-priority descriptive taxonomy metadata (Carbon / Atlassian / Primer) | Mostly **no** | Low (subtle tint/border) | `backend`, `billing`, `docs` |
| **Chip** | Filter toggle, input value (`×`), or assist action (M3) | **Yes** (`<button>`) | Interactive border/focus affordance | `Status: Open ×` |
| **Pill** | **Shape only** (`.rounded-pill`) | Depends on underlying role | Capsule radius | Never name a component "Pill" functionally |

*Consistency rule:* Pick one corner radius and one height per semantic kind per screen—never mix square, rounded, and pill badges arbitrarily. Bootstrap 5 dropped `.badge` hover/focus for links, so clickable chips must be `<button>`s.

---

## 5. Notification & Feedback Hierarchy

| Component | Disruption | Auto-Dismiss? | Location | Live Region / Focus | Use For |
|---|---|---|---|---|---|
| **Toast** | Lowest | Yes (3–5 s) | Edge (never in modal!) | `role="status"` / `aria-live="polite"` (pre-existing container!) | Non-critical confirmation (`Saved`, `Link copied`). |
| **Snackbar** | Low | Pause on hover/focus | Bottom edge | Polite; append `"Actions available"` if actionable | Reversible action with 1 CTA (`Deleted · Undo`). |
| **Inline Error** | Local | No (until fixed) | Beneath failing field | `aria-invalid="true"` + `aria-describedby` | Form validation (`Wrong password`). |
| **Alert / Banner** | Medium | No (dismiss or state clears) | Top of page/section | `role="alert"` only for urgent dynamic failure | Persistent outage, quota, maintenance, modal-scoped error. |
| **Modal Dialog** | Highest | No | Centered overlay | Focus trapped inside; `Esc` closes | Irreversible confirmation or mandatory block. |

*Key trap (Chrome Modern Web Guidance):* **Never show a corner toast while a modal dialog is open**—background content is inert to assistive tech. Render feedback inline inside the modal instead. And never rely solely on auto-dismissing toasts for info users *need* (WCAG 2.2.1). For **Undo vs. Soft-Delete vs. Confirm**, confirmation fatigue, and empty-state subtypes, see [ux-principles-and-flows.md](./ux-principles-and-flows.md) §3–§4.

---

## 6. Disabled vs Enabled-with-Validation vs Hidden

*(Adam Silver + Smashing Magazine + Atlassian + Hennepin County)*

| Situation | Right Choice | Why |
|---|---|---|
| Form incomplete / invalid before Save | **Keep Submit enabled**, show clear inline errors on submit | Disabled submit gives zero feedback, drops keyboard focus, hides what's missing |
| Temporary lock (`Export in progress…`, incompatible filter) | **Disable** (`aria-disabled="true"` + JS block if focus/explanation needed) + visible reason | Communicates feature exists but is momentarily unavailable |
| Feature requires plan upgrade user should discover | **Disable** with concise upgrade cue (don't silently vanish it) | Preserves learnability |
| User lacks permission / admin-only / security / irrelevant | **Hide** | Eliminates clutter and prevents leaking unavailable actions |

*Hard rule:* Never silently remove key filters or primary navigation items without explanation, and never put a tooltip directly on a native `disabled` button (it can't receive focus!).

---

## 7. Data Display: Table vs Card Grid vs List Group vs Description List

| Question | Component |
|---|---|
| Key-value attributes of **one entity**? | **Description List (`<dl>`)** |
| **Multiple records** compared across columns, sorted, or bulk-selected? | **Data Table (`<table>`)** |
| **Visual/media items** users browse/explore? | **Card Grid (`.card` in `.row`/`.col-*`)** |
| **Linear text-heavy stream** scanned sequentially (inbox, logs, settings menu)? | **List Group (`.list-group`)** |

*Gestalt check:* Never wrap every row of a table/list in its own `.card`. Use hairlines and spacing (`internal gap < external gap`).

---

## 8. Overlays & Disclosure

| Component | Interruption | Background Usable? | Best For |
|---|---|---|---|
| **Tooltip** | Tiny | Yes | Non-essential short hint / icon name (never touch-critical!) |
| **Popover** | Low | Yes | Rich compact info or micro-widget anchored to trigger |
| **Dropdown** | Low | Outside click closes | Short command list or account menu |
| **Collapse** | None | Yes | Single optional block (`Advanced options`) |
| **Accordion** | None | Yes | Stacked read/FAQ blocks or **linear** step-by-step flow |
| **Offcanvas / Drawer** | Medium | Context visible | Record inspector, deep filters, multi-field form |
| **Modal Dialog** | High (blocking) | Inert / dimmed | Destructive confirm, hard block, tiny 1–3 field decision (max 1 open!) |
| **Dedicated Page** | Full nav | N/A | Multi-step workflows, complex editing, bookmarkable records |

*Baymard form warning:* Do **not** hide multi-section forms in non-linear tabs or accordions when it's unclear whether collapsed/inactive sheets submit—list fields inline, split into pages, or use a strict linear accordion showing summaries of completed steps.

---

## 9. Pagination vs Load More vs Infinite Scroll

| Pattern | Best For | Avoid For |
|---|---|---|
| **Pagination** | Tables, admin tools, search results, archives (exact lookup, URLs, reachable footer) | Casual entertainment feeds |
| **Load More** | E-commerce catalogs, blogs, directories (momentum + reachable footer + bounded DOM) | Exact page jumps / heavy tabular lookup |
| **Infinite Scroll** | Social / visual discovery feeds (ephemeral items) | Work/data tables, search, critical footers |

---

## 10. Loading States

| Situation | Use |
|---|---|
| Known percentage or step count | **Progress Bar** (`.progress`) |
| Short unknown wait inside button/widget | **Spinner** (`.spinner-border`) |
| Initial layout load with known geometry | **Placeholder / Skeleton** (`.placeholder`) |

---

## 11. Form Labels & Columns

| Choice | Verdict |
|---|---|
| **Top-aligned static `<label>`** | **Default.** Fastest scan, accessible, room for hint/error. |
| **Floating label** (`.form-floating`) | *Rare* — minimal 1–2 field screens with no hints. Fails on zoom, long labels, autocomplete overlap, and mimics filled input. |
| **Placeholder as label** | **Banned.** Disappears when typing, breaks memory/a11y/contrast. |
| **Single-column vs multi-column form** | **Single column by default** (multi-column breaks vertical scanning and causes skipped fields). Only pair tiny tightly-coupled values (e.g., `City / ZIP`, `Start / End date`). |

---

## Connected UI Context
- **Exact primitive & kit API:** [component-catalog.md](./component-catalog.md) · [open-source-ui-kits.md](./open-source-ui-kits.md) → **1 matching** `ui-kits/*.md` manual · [framework-mappings.md](./framework-mappings.md).
- **De-slop, UX myths, a11y & verification:** [ui-unslop-workflow.md](./ui-unslop-workflow.md) · [ux-principles-and-flows.md](./ux-principles-and-flows.md) · [accessibility-semantics.md](./accessibility-semantics.md) · [microcopy-and-noise.md](./microcopy-and-noise.md) · [convergence-protocol.md](./convergence-protocol.md).
