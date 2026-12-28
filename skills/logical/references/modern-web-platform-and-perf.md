# Modern Web Platform & Performance (Late-2026 Baseline)

Native HTML/CSS replacements for JS libraries (**as of Dec 2026 — re-verify against `webstatus.dev`**), Core Web Vitals, images, fonts, and large-list performance. Complements [component-catalog.md](./component-catalog.md), [visual-design-systems.md](./visual-design-systems.md), and [responsive-layout.md](./responsive-layout.md).

---

## 1. Native Platform Matrix (Baseline Status — Dec 2026)

| Feature | Status | Key Gotchas / `Not for X: use Y` |
|---|---|---|
| `<dialog>` | **Widely** (Mar 2022) | Modals only (`popover` for non-modal). Keep explicit Close; use `requestClose()` to fire `cancel`. |
| `subgrid` | **Widely** (Mar 2026) | Align sibling card internals without JS height hacks. |
| `:has()`, CSS Nesting | **Widely** (Jun 2026) | Safe unguarded. |
| `light-dark()` (color) | **Widely** (Nov 2026) | Declare `color-scheme: light dark` (or `light only` to opt out of **Safari 27.3 Adaptive Dark Mode**!). `<image>` values = Newly Sep 2026. |
| `text-wrap: balance` | **Widely** (Nov 2026) | Short headings only (≤4–6 lines). `text-wrap: pretty` = Limited (no Firefox; additive only). |
| `<details name>` (exclusive) | **Newly** (Sep 2024) | **Chrome MWG warning:** not for comparisons or screen-magnifier safety (auto-close jumps viewport). Omit `name` unless single-open is genuinely needed. |
| `::details-content` | **Newly** (Sep 2025) | Uses `content-visibility: hidden` (Find-in-Page safe). Height transition to `auto` needs Chromium-only `interpolate-size`. |
| `@starting-style` + `allow-discrete` | **Newly** (Aug 2024) | Entry works cross-browser; exit animations still have gaps → degrade cleanly. |
| `content-visibility: auto` | **Newly** (Sep 2024) | Always pair with `contain-intrinsic-size: auto <px>`. On `<table>`, add `table-layout: fixed`! Never use `hidden` for live content (removes from AT & Find-in-Page). |
| `popover="auto" \| "manual"` | **Newly** (Jan 2025) | `auto` = menus/light-dismiss; `manual` = toasts/persistent. Not for focus-trapped modals (`<dialog>.showModal()`). |
| `popover="hint"` | **Newly** (Dec 14, 2026; Sf 27.3) | Unsupported browsers silently treat unknown value as **`manual`** (no Esc/click-away!). Feature-check `el.popover === "hint"` or JS fallback. |
| `<dialog closedby>` | **Newly** (Dec 14, 2026; Sf 27.3) | Keep visible Close/Cancel; keep default `closerequest` on dirty forms so backdrop clicks don't discard data. |
| Invoker Commands (`command`/`commandfor`) | **Newly** (Dec 2025) | Feature-detect `Object.hasOwn(HTMLButtonElement.prototype, "commandForElement")` for older Safari/FF fallback listener. |
| CSS Anchor Positioning | **Newly** (core Jan 2026; umbrella Dec 2026) | `anchor()`/`anchor-center` **require `position-anchor: auto` + `margin: 0`** (UA default `margin: auto` breaks placement!). Layout ≠ ARIA — still wire `aria-expanded`/`controls`/`describedby`. Re-test `position-visibility` & transformed ancestors. |
| View Transitions (same- / cross-doc) | **Newly** (Oct 2025 / Dec 8, 2026 FF 162) | Same-origin only for `@view-transition`; wrap in `prefers-reduced-motion: no-preference`. |
| `field-sizing: content` | **Newly** (Jun 2026) | **Always cap** with `max-block-size`/`max-height` + `overflow-y: auto` so pasted text can't explode layout. |
| `sizes="auto"` (`<img>`) | **Newly** (Sep 2026) | **Requires `loading="lazy"` + `width`/`height`**. **NEVER** on LCP hero (falls back to `100vw` on eager images!). |
| `appearance: base-select`, `interestfor`, `reading-flow`, `contrast-color()` | **Limited** (missing FF/Safari) | Progressive enhancement only. Never scramble DOM order relying on `reading-flow` (ignored in FF/Safari). Never open modals or steal focus on `interestfor`. |

---

## 2. Core Web Vitals, Media, Fonts & BFCache

- **Thresholds (p75, 28d CrUX, mobile & desktop separate):** `LCP ≤ 2.5s` (poor `>4.0s`), `INP ≤ 200ms` (poor `>500ms`), `CLS ≤ 0.1` (poor `>0.25`).
  - Field reality (Nov 2026 CrUX, 17.97M origins): **57.5%** pass all three (`LCP 70.1%`, `CLS 82.0%`, `INP 85.2%`). Web Almanac 2025 mobile vs desktop: `INP 77%` mobile vs `97%` desktop (**20-pt gap**).
- **LCP image fix order** (images are LCP on 85.3% desktop / 76.0% mobile pages):
  - Real `<img>` in initial HTML, **no `loading="lazy"`**, **no `sizes="auto"`**, **`fetchpriority="high"`** (max 1–2 per page — priority is zero-sum!), explicit `width`/`height` (62–65% of sites still omit them!), explicit `sizes`.
  - Below-fold: `loading="lazy" sizes="auto, <fallback>" decoding="async" width="…" height="…"`.
- **`<picture>` format order:** `image/avif` (~50% smaller than JPEG, no progressive render) → `image/webp` (25–35% smaller than JPEG) → JPEG/PNG fallback. `image/jxl` (Ch 155, FF 158, Sf 17; **no Edge**) optional `<source>` only.
- **Web fonts:** WOFF2 only (≤30% smaller than WOFF) + subsetting/`unicode-range`.
  - `font-display: optional` = zero CLS (100ms window; **requires** `<link rel="preload" as="font" crossorigin>`!).
  - `font-display: swap` = pair with fallback `@font-face` using `size-adjust`/`ascent-override`/`descent-override`/`line-gap-override`.
  - Do not over-preload fonts (steals LCP bandwidth); always include `crossorigin` even for self-hosted fonts.
- **BFCache:** avoid `unload` listeners and avoid `Cache-Control: no-store` on non-sensitive HTML pages.
- **Glass / `backdrop-filter` budget:** `≤3–4` blurred surfaces/viewport, cap `≤16–20px`, emit `-webkit-backdrop-filter` with literal value (older Safari fails `var()` inside prefixed rule), never animate blur radius, never blur scrolling card grids, **never gate `backdrop-filter: url(#svg)` behind `@supports`** (Firefox parses valid and renders nothing!), provide solid fallback under `prefers-reduced-transparency: reduce`.

---

## 3. Deterministic CI & Static Checks

- **Baseline CI linters:** `@eslint/css` **`use-baseline`** (`available: "widely" | "newly" | <year>`, exempts `@supports`), `stylelint-plugin-use-baseline`, `@html-eslint` `use-baseline`.
- **HTML/CSS audit gates:**
  - `sizes="auto"` without `loading="lazy"` or `width`/`height` → **ERROR**.
  - Hero / `fetchpriority="high"` `<img>` with `loading="lazy"` → **ERROR**; `>2` `fetchpriority="high"` → **WARN**.
  - `outline: none` / `outline-none` without `:focus-visible` replacement → **ERROR**.
  - `100vh` without `svh`/`dvh` fallback → **WARN**.
  - `backdrop-filter` missing literal `-webkit-backdrop-filter`, using `url(`, >4 layers, or animated → **WARN/ERROR**.
  - `<link rel="preload" as="font">` missing `crossorigin` → **ERROR**; `>2–3` font preloads → **WARN**.
  - `field-sizing: content` without `max-height`/`max-block-size` → **WARN**.
  - `color-scheme` absent on `:root` → **WARN** (Safari 27.3 Adaptive Dark Mode risk).
  - `popover="hint"` without feature guard; `anchor()`/`anchor-center` without `position-anchor: auto` + `margin: 0` → **WARN**.
- **Runtime gates:** Lighthouse/CrUX p75 (`LCP ≤ 2.5s`, `INP ≤ 200ms`, `CLS ≤ 0.1`); test virtualized grids with virtualization **ON** (`aria-rowcount`/`aria-rowindex`, focus survival on scroll).

---

## Connected UI Context
- **Kit-level Baseline / CSS layer / Tailwind v4 traps:** [open-source-ui-kits.md](./open-source-ui-kits.md) → **1 matching** `ui-kits/*.md` manual.
- **De-slop, tokens, layout & verification:** [ui-unslop-workflow.md](./ui-unslop-workflow.md) · [design-md-contract.md](./design-md-contract.md) · [visual-design-systems.md](./visual-design-systems.md) · [responsive-layout.md](./responsive-layout.md) · [runtime-verification.md](./runtime-verification.md).
