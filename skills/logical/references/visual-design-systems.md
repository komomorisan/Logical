# Visual Design Systems (Tokens, Color, Type, Space, Elevation, Icons, Motion)

Visual consistency comes from **constrained tokens**, not ad-hoc per-screen values. Every color, spacing, radius, shadow, type step, and duration must come from a named token. For capturing those tokens in an agent-readable, lintable `DESIGN.md` contract, see [design-md-contract.md](./design-md-contract.md) and [DESIGN.template.md](../resources/DESIGN.template.md).

---

## 1. Token Architecture (W3C DTCG 2025.10)

DTCG 2025.10 is stable and defines color tokens as structured objects (`{colorSpace, components, alpha, hex}` — not bare hex strings). Organize tokens in **three tiers**:

| Tier | Example | Job | Referenced By |
|---|---|---|---|
| **Primitive** | `color.blue.500`, `space.4` | Raw palette / scale (`oklch(...)`, `rem`) | Semantic tokens only (never components directly) |
| **Semantic** | `color.surface.raised`, `color.text.muted`, `color.action.primary` | Role & theme-aware **verified fg/bg pairs** | Components and screens |
| **Component** *(optional)* | `button.primary.bg`, `card.radius` | Rare single-component override | That component only |

*Key rule:* expose **paired** semantic colors (`surface` + `on-surface`) whose contrast is pre-verified, not loose `blue-600`.

---

## 2. Color Contrast Standards & OKLCH

- **Use OKLCH** (CSS Baseline May 2023) so equal numeric lightness steps read as equal perceived lightness across hues (e.g., Tailwind v4 uses OKLCH natively).
- **Legal / normative target = WCAG 2.2** (WCAG 3.0 is still Working Draft; APCA is advisory only, not a legal replacement):
  - **SC 1.4.3 Text AA:** `≥ 4.5:1` normal text; `≥ 3:1` large text (`≥ 24px` regular or `≥ 18.66px` bold).
  - **SC 1.4.6 Text AAA:** `≥ 7:1` normal; `≥ 4.5:1` large.
  - **SC 1.4.11 Non-text AA:** `≥ 3:1` against adjacent color for input borders, focus rings, icons, and chart marks.
  - **SC 1.4.1 Use of color:** color is never the sole cue.
  - *Exemptions:* disabled controls and logos (still keep disabled legible!).
- **APCA (advisory secondary check):** `Lc 90` preferred body, `Lc 75` body min, `Lc 60` content, `Lc 45` large/headings, `Lc 30` placeholder/disabled, `Lc 15` non-text. Especially useful for catching thin-weight dark-mode halation.
- **Forced colors mode** (`@media (forced-colors: active)`): system keywords override custom colors and drop `box-shadow`/`text-shadow`—ensure borders/focus outlines work without shadows!

---

## 3. Dark Mode (Separate Mapping, Never Inversion)

Never ship `filter: invert(1)` and never mirror hex blindly.

| Concern | Light Theme | Dark Theme | Why |
|---|---|---|---|
| **Base canvas** | `#FFFFFF` / subtle `#F8FAFC` | `#121212` / `#161616` / `#0D1117` (L: 8–12%) | Pure `#000` causes OLED smear & halation |
| **Primary text** | Near-black (`#111827`) | Off-white (`~96%` L or `rgba(255,255,255,0.87)`) | `#FFF` on `#000` (21:1) vibrates & strains eyes |
| **Elevation** | Drop shadows | **Lighter surface steps** (`+3–4` L per layer: e.g., `#121212` → `#1D1E22` → `#272930`) | Shadows are invisible on dark backgrounds |
| **Brand accents** | Full saturation (e.g., M3 tone 40) | **Lighter & desaturated** ~15–30% (e.g., M3 tone 80) | Saturated accents vibrate against dark |
| **Borders** | Subtle dark alpha / light gray | Subtle light alpha (`rgba(255,255,255,0.12)`) | Avoid harsh glowing outlines |

- **Implementation:** set `color-scheme: light dark` (or `light only` to opt out of **Safari 27.3 Adaptive Dark Mode**) + CSS `light-dark()` (**Widely Nov 2026**; `<image>` values Newly Sep 2026), respect `prefers-color-scheme` and `prefers-reduced-transparency: reduce` (solid fallback behind translucent surfaces), and persist user override. See [modern-web-platform-and-perf.md](./modern-web-platform-and-perf.md).
- **Critical trap:** test opacity-based muted text against your **lightest elevated dark surface** (`--surface-3`), not just the base canvas!
- **State layers (M3):** hover `+8%`, focus `+10%`, press `+10%`, drag `+16%`; disabled content `on-surface` 38%, container 12%.

---

## 4. Typography Scale & Pairing

- **Font families:** 1 workhorse sans (or 1 display + 1 body sans). Adding a 3rd family requires strong justification.
- **Scale ratio:** pick 1 consistent step ladder (`1.2×–1.25×` Major Third for dense product UI; `1.333×` Perfect Fourth for editorial). Ensure visible contrast between heading levels (flat sizes kill hierarchy).
- **Product UI defaults:** `14px/20px` UI labels/menus/dense tables; `16px/24px` long-form prose and **mobile inputs** (prevents iOS auto-zoom!).
- **Readable prose measure:** `60ch–75ch` max width, line height `1.5–1.65`, left-aligned (avoid justified body text).
- **Tabular numerals:** set `font-variant-numeric: tabular-nums` on **every** price, table metric, counter, and timer so digits align vertically without jitter.
- **Fluid sizing:** `clamp(min, preferred, max)` for display headings—never let fixed `px` headlines overflow at `320px`.

---

## 5. Spacing & Elevation Scales

- **Base grid:** `4px` (`0.25rem`) for dense product UI; `8px` primary rhythm (`4, 8, 12, 16, 20, 24, 32, 48, 64px`).
- **Gestalt spacing rule:** `internal group gap < external section gap` (e.g., `4–8px` label→input, `12–16px` field→field, `24–32px` card padding/grid gap, `32–48px` section→section). Never use equal gaps everywhere.
- **Elevation ladder (use shadows ONLY on floating layers):**
  - **Level 0 (flat):** canvas, page sections, table rows — `none`.
  - **Level 1 (subtle lift, optional):** interactive/floating tile — `0 1px 2–3px` low alpha (or hairline border, never border+shadow+tint together!).
  - **Level 2 (anchored overlay):** dropdown, popover, menu — `0 4px 12px`.
  - **Level 3 (modal overlay):** dialog, modal, sheet — `0 8px 24px`.
  - **Level 4 (top floating):** toast, snackbar — `0 16px 32px`.

---

## 6. Iconography

- **One icon set per app** (Lucide, Heroicons, Bootstrap Icons, SF Symbols, or Material Symbols). Never mix filled + thin + duotone sets arbitrarily.
- **Consistent stroke & optical size:** keep stroke width constant across sizes (e.g., `1.5px–2px` at `16/20/24px`). Pair icons slightly smaller/equal to line-height (`16px` beside `14px` text).
- **Icon-only controls:** must carry `aria-label` (or `.visually-hidden` text) and hit-target padding (`≥ 24×24px` desktop / `44×44px` touch). Mark decorative icons `aria-hidden="true"`.
- **No decorative icon clutter:** skip emoji prefixes on headings and icons inside every menu item/label if they add no recognition value.

---

## 7. Motion & Easing

- **Duration ladder (Carbon / NN/g / Emil Kowalski):**
  - `70–110ms`: button press, checkbox, toggle, hover fade.
  - `150–240ms`: dropdown, popover, tooltip, toast, small expand.
  - `200–400ms`: modal, sheet/offcanvas, large layout expand.
  - **Never `≥ 500ms`** for routine UI — feels sluggish.
- **Easing curves:**
  - **Productive UI (Carbon):** `cubic-bezier(0.2, 0, 0.38, 0.9)`.
  - **Standard / front-loaded (M3):** `cubic-bezier(0.2, 0, 0, 1)` (fast start, crisp settle). Use decelerate on enter, accelerate on exit. Avoid bounce/elastic curves for utilitarian SaaS UI.
- **Compositor-only properties:** animate `transform` and `opacity` (avoid animating `width`, `height`, `top`, `left`, `padding`, `margin` — triggers layout thrash).
- **Reduced motion (treat as baseline):** wrap non-essential motion inside `@media (prefers-reduced-motion: no-preference)`. Under reduced motion, swap movement/parallax/zoom for a brief opacity dissolve or instant state change—keep the state transition legible, don't break feedback.

---

## Connected UI Context
- **Write & lint project tokens:** [design-md-contract.md](./design-md-contract.md) + [DESIGN.template.md](../resources/DESIGN.template.md).
- **De-default your UI library & run de-slop passes:** [open-source-ui-kits.md](./open-source-ui-kits.md) → **1 matching** `ui-kits/*.md` manual · [ui-unslop-workflow.md](./ui-unslop-workflow.md).
- **Late-2026 CSS/CWV/glass budget & verification:** [modern-web-platform-and-perf.md](./modern-web-platform-and-perf.md) · [runtime-verification.md](./runtime-verification.md).
