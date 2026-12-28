# DaisyUI v5 (`daisyui`, Tailwind CSS v4 Pure-CSS Plugin)

> Verified as of Dec 2026 — check local `package.json` / `node_modules/daisyui/package.json` / `https://daisyui.com/llms.txt` before assuming newer APIs.

> **Companion guides (read alongside this manual):** [ui-unslop-workflow.md](../ui-unslop-workflow.md) (de-slop/redesign passes) · [design-md-contract.md](../design-md-contract.md) + [DESIGN.template.md](../../resources/DESIGN.template.md) (lock tokens) · [component-catalog.md](../component-catalog.md) + [confused-pairs.md](../confused-pairs.md) (widget choice) · [microcopy-and-noise.md](../microcopy-and-noise.md) (Delete Test) · [accessibility-semantics.md](../accessibility-semantics.md) · [responsive-layout.md](../responsive-layout.md) · [modern-web-platform-and-perf.md](../modern-web-platform-and-perf.md) · [runtime-verification.md](../runtime-verification.md) · [systematic-debugging.md](../systematic-debugging.md) · [convergence-protocol.md](../convergence-protocol.md) (zero-finding stop) · [open-source-ui-kits.md](../open-source-ui-kits.md) (other kits).

| Field | Value (verified Dec 2026) |
|---|---|
| Package & Version | `daisyui@5.8.3` (Nov 26, 2026) |
| License | **MIT** (Pouya Saadeghi, `saadeghi/daisyui`) |
| Mandatory Engine | **Tailwind CSS v4** (monorepo pins `tailwindcss@4.3.3`, `@tailwindcss/vite@4.3.3`, `@tailwindcss/cli@4.3.3`); `tailwind.config.js` is deprecated |
| Runtime Dependencies | **0** (`~1.8 MB` npm install vs 4.7 MB in v4; `daisyui.css` CDN ~34 kB compressed) |
| Components | **68** component docs entries (61 component families in repo; e.g. Accordion shares `collapse`, Pagination shares `join`) |
| Built-in Themes | **35** OKLCH themes (`light` + `dark` enabled by default) |
| JS / ARIA Shipped | **0 JS, 0 auto-ARIA.** Pure CSS class names + Tailwind plugin. Author owns ARIA roles, keyboard nav, live regions, focus handling, and form validation JS. |
| Native Primitives | `<dialog>`, Popover API (`popover` / `popovertarget`), CSS Anchor Positioning, CSS nesting, `@starting-style`, `color-mix()` |
| RTL Support | Automatic via `dir="rtl"` on `<html>` (no RTL plugin or config flag since v4; logical properties used across components, see RTL fixes below) |
| Exports (`package.json`) | `"."` (`index.js`), `"./theme"`, `"./theme/object"`, `"./functions/themeOrder"`, `"./functions/variables"`, `"./*"` (`browser` field points to `./daisyui.css`) |
| Official Agent Docs | `https://daisyui.com/llms.txt` (`version: 5.8.x`), `https://daisyui.com/SKILL.md` |

> **Zero-JS Warning:** DaisyUI styles HTML; it does NOT attach `role`, `aria-expanded`, `aria-controls`, `aria-selected`, `aria-invalid`, arrow-key handlers, Escape/focus-return on non-`<dialog>` overlays, or screen-reader live announcements. CSS-only tricks (`modal-toggle` checkbox hack, `#target` modal, `tabindex="0"` dropdown/collapse, radio-input `tabs`) ship real keyboard and AT defects — prefer native `<dialog>`, `<details>`/`<summary>`, `<button>`, and minimal JS where WAI-ARIA APG requires it.

### v4 -> v5 Breaking Changes Summary

| Area | Removed / Changed in v5 | Replacement |
|---|---|---|
| Config location | `tailwind.config.js` `daisyui: {}` & `plugins: [require("daisyui")]` | CSS-first `@plugin "daisyui" { ... };` |
| Config keys | `darkTheme`, `themeRoot`, `styled: false`, `base: false`, `utils: false` | `--prefersdark` flag in `themes`, `root:`, `include:` / `exclude:`, `themes: false` |
| Theme tokens | `--b1`/`--b2`/`--b3`/`--bc`, `--p`/`--pc`, `--s`/`--sc`, etc. (bare HSL/OKLCH channels) | Full CSS color values: `--color-base-100..300`, `--color-base-content`, `--color-primary`, etc. (no auto `*-content` calculation) |
| Form wrapper | `form-control`, `label-text`, `label-text-alt` | `fieldset`, `fieldset-legend`, `label`, `floating-label` (note: deprecated `.fieldset-label` remains in CSS) |
| Default borders | `input-bordered`, `input-border`, `select-border`/`select-bordered`, `textarea-border`, `file-input-bordered` | Border is now default; use `*-ghost` to remove it |
| Grouping | `btn-group`, `input-group` (deprecated 2023, removed v5) | `join` + `join-item` |
| Bottom nav | `btm-nav`, `btm-nav-label`, `btm-nav-xs..lg`, `btm-nav-active`, `disabled` class | `dock`, `dock-label`, `dock-xs..xl`, `dock-active`, `disabled` / `aria-disabled="true"` |
| Card | `card-bordered`, `card-compact` | `card-border`, `card-sm` |
| Menu | `active`, `focus`, `disabled` on `<li>`; vertical `menu` no longer `w-full` | `menu-active`, `menu-focus`, `menu-disabled`; add `w-full` explicitly |
| Avatar | `online`, `offline`, `placeholder` | `avatar-online`, `avatar-offline`, `avatar-placeholder` |
| Tabs | `tabs-bordered`, `tabs-lifted`, `tabs-boxed` | `tabs-border`, `tabs-lift`, `tabs-box` |
| Table | `tr.hover` | `tr.row-hover` (`table.css`) or `hover:bg-base-300` (docs upgrade guide) |
| Footer | Horizontal by default | Vertical by default; add `sm:footer-horizontal` / `md:footer-horizontal` |
| Stack | Width/height on child cards | Set `w-*` / `h-*` on `.stack` container |
| Stat | Opaque `base-100` background | Transparent; add `bg-base-100` if needed |
| Mockup / Misc | `artboard`, `artboard-demo`, `artboard-horizontal`, `phone-1..6`; `camera`/`display`; `mask-square`, `mask-parallelogram*` | Tailwind `w-[320px] h-[568px]` etc.; `mockup-phone-camera`, `mockup-phone-display`; custom CSS if masks needed |
| Default sizes | Taller `btn` (`md` 48px, `lg` 64px) and `checkbox` (`lg` 32px) | Consistent scale + `xl` (`btn` `md` 40px, `lg` 48px, `xl` 56px); tokenized via `--size-field` / `--size-selector` |
| Inputs default width | Required `w-full max-w-xs` | `width: clamp(3rem, 20rem, 100%)` built into `.input`, `.select`, `.textarea`, `.file-input` |

---

## Quick Setup & De-Defaulting

### 1. Install

```bash
npm i -D daisyui@latest
```

Framework-specific CSS entries exist at `https://daisyui.com/docs/install/<framework>/` (Next.js, Vite, Astro, SvelteKit, Nuxt, Rails, Django, HTMX, etc.). Minimal CSS entry:

```css
@import "tailwindcss";
@plugin "daisyui";
```

**CDN / no-build option** (includes `light` + `dark` only; add `themes.css` for all 35):

```html
<link href="https://cdn.jsdelivr.net/npm/daisyui@5" rel="stylesheet" type="text/css" />
<!-- Optional all 35 themes: -->
<link href="https://cdn.jsdelivr.net/npm/daisyui@5/themes.css" rel="stylesheet" type="text/css" />
<script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
```

CDN caveats (verified `llms.txt` + `docs/colors/`):
- CDN **omits** `is-drawer-open:` and `is-drawer-close:` Tailwind variants.
- CDN color opacity modifiers only include `10, 20, 30, 40, 50, 60, 70, 80, 90` (plugin supports any `0..100`).
- Individual micro-CSS files exist for SSR/no-build apps: `https://cdn.jsdelivr.net/npm/daisyui@5/components/toggle.css`, `theme/light.css`, `chunks.css`.

### 2. Plugin Config Options (`@plugin "daisyui" { ... }`)

| Option | Default | Behavior |
|---|---|---|
| `themes` | `light --default, dark --prefersdark` | Comma-separated built-in themes with optional `--default` / `--prefersdark`, or `all`, or `false` (disable all built-in themes before defining only custom ones) |
| `root` | `":root"` | Target selector for theme CSS vars (e.g. `"#my-app"` for scoped / web-component embeds) |
| `include` | *(empty = all)* | Comma-separated exact component/base/utility names to emit (strict full-name matching since v5.8.0) |
| `exclude` | *(empty)* | Exclude exact module names. Special value `themecontroller` (v5.8.0+) strips `:root:has(input.theme-controller[value=...]:checked)`. Excluding **both** `rootscrolllock` and `rootscrollgutter` triggers `removeScrollLockSetters` in `index.js`, stripping all modal/drawer `:root:has(...)` scroll-lock setters (avoids expensive `:root:has()` style recalc on huge DOMs). |
| `prefix` | `""` | Prefixes all daisyUI classes and internal CSS vars (e.g. `prefix: "d-"` -> `d-btn`, `--d-alert-color`). Combined with `@import "tailwindcss" prefix(tw);`: components become `tw:d-btn`, except `theme-controller` gets only daisyUI prefix (`d-theme-controller`). |
| `logs` | `true` | Prints version banner comment/console log once during build; set `false` for clean CI output |

**Base modules** (usable in `include` / `exclude`): `properties`, `rootcolor`, `scrollbar`, `rootscrolllock`, `rootscrollgutter`, `svg`.

### 3. De-Defaulting & Fixing Stock Contrast Defects (`app.css`)

Stock `light.css` (verified in v5.8.3) ships **indigo primary** `oklch(45% 0.24 277.023)`, **pink secondary** `oklch(65% 0.241 354.308)`, `--depth: 1`, and `--radius-box: 0.5rem`. Auditing v5.8.3 raw CSS also exposes three WCAG 2.2 AA defects you must fix in `app.css`:

1. **Form control borders fail SC 1.4.11 (`>= 3:1`):** `.input`, `.select`, `.textarea`, `.file-input`, `.checkbox`, and `.radio` default to `20%` `base-content` mixed onto transparent — **1.62:1** in default `light` and **1.71:1** in default `dark`. (`.toggle` uses `50%` = **3.87:1** light / **4.28:1** dark.) Raising `--input-color` to `55%` raises contrast to **~4.5–4.6:1**.
2. **Default `light` `text-error` fails SC 1.4.3 (`>= 4.5:1`):** `--color-error: oklch(71% 0.194 13.428)` on white is **2.87:1** (breaks `.validator-hint` and inline error text).
3. **Inactive `.tab` text fails SC 1.4.3:** `tab.css` styles inactive tabs with `text-base-content/50` — **3.87:1** in default `light`.

Replace stock themes with custom OKLCH tokens (warm stone neutrals, deep teal primary, slate secondary, rust accent; all contrast ratios verified in-gamut sRGB `>= 4.47:1` borders and `>= 6.89:1` text):

```css
/* app.css — Tailwind CSS v4 + DaisyUI v5.8.3 */
@import "tailwindcss";

@plugin "daisyui" {
  themes: false; /* disable stock indigo+pink light/dark */
  exclude: themecontroller; /* drop :root:has() theme-controller selectors when using data-theme */
  logs: false;
}

/* De-defaulted light theme (warm stone + deep teal + slate + rust, flat depth) */
@plugin "daisyui/theme" {
  name: "studio-light";
  default: true;
  prefersdark: false;
  color-scheme: light;
  themecontroller: false;

  --color-base-100: oklch(99% 0.004 80);
  --color-base-200: oklch(96% 0.006 80);
  --color-base-300: oklch(91% 0.009 80);
  --color-base-content: oklch(20% 0.015 65);
  --color-primary: oklch(43% 0.070 195);
  --color-primary-content: oklch(98.5% 0.005 195);
  --color-secondary: oklch(36% 0.030 240);
  --color-secondary-content: oklch(98.5% 0.004 240);
  --color-accent: oklch(46% 0.125 42);
  --color-accent-content: oklch(98.5% 0.005 42);
  --color-neutral: oklch(24% 0.014 65);
  --color-neutral-content: oklch(97% 0.005 80);
  --color-info: oklch(44% 0.085 235);
  --color-info-content: oklch(98.5% 0.005 235);
  --color-success: oklch(42% 0.105 155);
  --color-success-content: oklch(98.5% 0.005 155);
  --color-warning: oklch(78% 0.145 78);
  --color-warning-content: oklch(20% 0.040 65);
  --color-error: oklch(47% 0.165 24);
  --color-error-content: oklch(98.5% 0.005 24);

  --radius-selector: 0.25rem;
  --radius-field: 0.25rem;
  --radius-box: 0.375rem;
  --size-selector: 0.25rem;
  --size-field: 0.25rem;
  --border: 1px;
  --depth: 0; /* flat: no 3D inset/drop shadows */
  --noise: 0;
}

/* Companion dark theme — always set data-theme explicitly on toggle (see #3754 below) */
@plugin "daisyui/theme" {
  name: "studio-dark";
  default: false;
  prefersdark: true;
  color-scheme: dark;
  themecontroller: false;

  --color-base-100: oklch(19% 0.012 65);
  --color-base-200: oklch(16% 0.010 65);
  --color-base-300: oklch(25% 0.013 65);
  --color-base-content: oklch(93% 0.008 80);
  --color-primary: oklch(72% 0.105 195);
  --color-primary-content: oklch(17% 0.030 195);
  --color-secondary: oklch(74% 0.030 240);
  --color-secondary-content: oklch(18% 0.020 240);
  --color-accent: oklch(75% 0.125 50);
  --color-accent-content: oklch(19% 0.035 45);
  --color-neutral: oklch(28% 0.012 65);
  --color-neutral-content: oklch(94% 0.006 80);
  --color-info: oklch(74% 0.110 235);
  --color-info-content: oklch(18% 0.035 235);
  --color-success: oklch(74% 0.115 155);
  --color-success-content: oklch(18% 0.035 155);
  --color-warning: oklch(82% 0.135 82);
  --color-warning-content: oklch(20% 0.040 65);
  --color-error: oklch(71% 0.155 25);
  --color-error-content: oklch(18% 0.045 22);

  --radius-selector: 0.25rem;
  --radius-field: 0.25rem;
  --radius-box: 0.375rem;
  --size-selector: 0.25rem;
  --size-field: 0.25rem;
  --border: 1px;
  --depth: 0;
  --noise: 0;
}

/* Bind Tailwind dark: variant to explicit dark theme if needed (avoid dark: with DaisyUI semantic colors) */
@custom-variant dark (&:where([data-theme="studio-dark"], [data-theme="studio-dark"] *));

/* SC 1.4.11 (>= 3:1 control borders) & SC 1.4.3 (inactive tab text >= 4.5:1) */
@layer components {
  .input,
  .select,
  .textarea,
  .file-input,
  .checkbox,
  .radio {
    --input-color: color-mix(in oklab, var(--color-base-content) 55%, transparent);
  }
  .radio {
    border-color: var(--input-color);
  }
  .tabs > .tab:not(
    :checked,
    label:has(:checked),
    :hover,
    .tab-active,
    [aria-selected="true"],
    [aria-current]:not([aria-current="false"], [aria-current=""])
  ) {
    color: color-mix(in oklab, var(--color-base-content) 70%, transparent);
  }
}
```

> **Partial override:** To tweak a built-in theme instead of defining all 20 color vars, declare `@plugin "daisyui/theme" { name: "light"; default: true; --color-primary: oklch(43% 0.070 195); }`. Every omitted var inherits from the built-in theme.
>
> **Nested themes:** Set `data-theme="<name>"` on `<html>` or any descendant element (no depth limit).
>
> **Global component override:** Use Tailwind `@utility btn { @apply rounded-full; }` instead of fighting specificity with `!`.
>
> **35 built-in themes** (`functions/themeOrder.js`): `light`, `dark`, `cupcake`, `bumblebee`, `emerald`, `corporate`, `synthwave`, `retro`, `cyberpunk`, `valentine`, `halloween`, `garden`, `forest`, `aqua`, `lofi`, `pastel`, `fantasy`, `wireframe`, `black`, `luxury`, `dracula`, `cmyk`, `autumn`, `business`, `acid`, `lemonade`, `night`, `coffee`, `winter`, `dim`, `nord`, `sunset`, `caramellatte`, `abyss`, `silk`.
>
> **Semantic color utilities** (17 Tailwind prefixes): `bg-`, `text-`, `border-`, `from-`, `via-`, `to-`, `ring-`, `fill-`, `stroke-`, `shadow-`, `outline-`, `divide-`, `accent-`, `caret-`, `decoration-`, `placeholder-`, `ring-offset-` with `primary`, `secondary`, `accent`, `neutral`, `base-100..300`, `info`, `success`, `warning`, `error`, plus matching `*-content`. Radius tokens: `rounded-box`, `rounded-field`, `rounded-selector`.

### 4. Late-2026 Build, Runtime & Theme Gotchas (Verified GitHub Issues)

- **Vite 8 LightningCSS drops custom theme overrides (#4488, Apr 2026):** Vite 8 defaults to LightningCSS minification, which can let built-in theme values override `@plugin "daisyui/theme"` in prod builds. Workaround: `build: { cssMinify: "esbuild" }` (install `esbuild`) or verify prod bundle output.
- **Vite 8 + Node 25 resolves `@plugin "daisyui"` to `daisyui.css` (#4503, Apr 2026):** Because `package.json` defines `"browser": "./daisyui.css"`, some Node 25/Vite 8 setups pick CSS instead of `index.js`. Workaround: `@plugin "../node_modules/daisyui/index.js";`.
- **`prefersdark: true` breaks JS dark/light toggles (#3754):** The media query targets `:root:not([data-theme])`. If a toggle removes `data-theme` or relies on `class="dark"` without setting `data-theme="studio-light"` explicitly on `<html>`, OS dark mode overrides it. Always write `document.documentElement.setAttribute("data-theme", nextTheme)`.
- **Custom theme modal overlay tint (#3928):** When defining a custom theme without matching `--root-bg`, some setups (e.g. Nuxt) showed wrong overlay tint until `--root-bg` matched `--color-base-100`.
- **Prefixed `--page-has-scroll` (#4408, fixed 5.6):** Early v5.5 emitted unprefixed `--page-has-scroll` alongside `prefix: "daisy-"`. Upgrade to `>= 5.8.x`.
- **Nested `<dialog class="modal">` leak (#4637, fixed 5.7.3):** Earlier v5 used `.modal[open] .modal-box` instead of `> .modal-box`, leaking open animation into nested dialogs. Upgrade to `>= 5.7.3` (and avoid nested modals per `logical`).
- **Tailwind v4 `loading-dots` / `loading-infinity` reorder regression (community report, `readest/readest@b6bce64`, Aug 2026):** DaisyUI v5.6.7+ ships each `.loading-*` SVG mask twice (slow base for reduced-motion + fast `@media (prefers-reduced-motion: no-preference)`). Tailwind v4 has been observed reordering `.loading-dots` and `.loading-infinity` media-then-base so the slow animation always wins. Prefer `.loading-spinner` or check computed `mask-image` `dur`.
- **Dialog initial focus (#3440):** Earlier v5 betas hid non-open dialogs / broke initial autofocus; fixed via `display`/`visibility` updates (#4161), still verify `autofocus` in target browsers.
- **No JS `themes.js` export (#3312):** v4's `daisyui/src/theming/themes.js` is gone; v5 exports `daisyui/theme/object`.
- **v5.7.25–5.8.0 native ARIA CSS selectors:** DaisyUI now natively styles `aria-checked="mixed"` on `.checkbox` (v5.7.25), `aria-current` as active on `.menu` / `.dock` / `.btn` / `.tab` (v5.7.38, v5.8.0), `aria-pressed` & `aria-checked` as `btn-active` (v5.7.38/40), `[aria-invalid]` on `.validator` (v5.2.3), and forced-colors borders across 20+ components (v5.7.48–5.8.0).

---

## Complete Component Catalog (All 68 DaisyUI v5 Components)

> All modifier classes are responsive by default in v5 (e.g. `sm:alert-horizontal`, `md:footer-horizontal`, `lg:drawer-open`, `lg:menu-horizontal`). Always check the **Author-Owns-ARIA** column because DaisyUI emits zero ARIA.

### Size Scale (`--size-field` / `--size-selector`, default `0.25rem`)

| Scale | `btn` / `input` / `select` / `tabs` | `checkbox` / `radio` / `toggle` | `btn` v4 -> v5 |
|---|---|---|---|
| `xs` | `6 × 0.25rem` (`24px`) | `4 × 0.25rem` (`16px`) | `24px -> 24px` |
| `sm` | `8 × 0.25rem` (`32px`) | `5 × 0.25rem` (`20px`) | `32px -> 32px` |
| `md` | `10 × 0.25rem` (`40px`) | `6 × 0.25rem` (`24px`) | `48px -> 40px` |
| `lg` | `12 × 0.25rem` (`48px`) | `7 × 0.25rem` (`28px`) | `64px -> 48px` |
| `xl` | `14 × 0.25rem` (`56px`) | `8 × 0.25rem` (`32px`) | *(new in v5)* |

### 1. Actions (6)

| Component | Classes (root / parts / key modifiers) | v4->v5 / Notes | Author-Owns-ARIA & `Not for X: use Y` |
|---|---|---|---|
| **Button** | `btn` · colors `btn-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` · styles `btn-{outline\|dash\|soft\|ghost\|link}` · `btn-{active\|disabled}` · `btn-{xs\|sm\|md\|lg\|xl}` · `btn-{wide\|block\|square\|circle}` | `soft`/`dash`/`xl` new; `aria-pressed`, `aria-checked`, `aria-current` styled as active (v5.7.38/40) | Use `<button type="button\|submit">` for actions, `<a href>` for links (max 1 `btn-primary` per view). If using `.btn-disabled` on non-`<button>`, add `tabindex="-1" role="button" aria-disabled="true"`. Icon-only `btn-square`/`btn-circle` requires `aria-label`. |
| **Dropdown** | `dropdown` · `dropdown-content` · `dropdown-{start\|center\|end\|top\|bottom\|left\|right}` · `dropdown-{hover\|open\|close}` | Popover API + Anchor Positioning; `dropdown-close` (v5.5); RTL fixes (v5.7.32) | Prefer `<button popovertarget="id" style="anchor-name:--a">` + `<ul class="dropdown" popover id="id" style="position-anchor:--a">` (**no** `dropdown-content` with `popover`!). **Not for site nav:** never add `role="menu"` to site nav links; use `<button aria-expanded>` disclosure + `<ul><li><a>`. Fallback note: browsers without `position-area` center popover with backdrop (`dropdown.css`). Avoid `tabindex="0"` `<div>` trigger. |
| **FAB / Speed Dial** | `fab` · `fab-close`, `fab-main-action` · `fab-flower` | Uses `prefers-reduced-motion` (v5.8.0) | Official docs show `<div tabindex="0" role="button">` for trigger; prefer real `<button>` + `aria-expanded` / keyboard Escape handling if stateful. Flower FAB has no visible labels — provide `aria-label` (never rely on `tooltip` alone for accessible name). Max 1 FAB; never obscure content/CTAs. |
| **Modal** | `modal` · `modal-box`, `modal-action`, `modal-backdrop`, `modal-toggle` · `modal-open` · `modal-{top\|middle\|bottom\|start\|end}` | `@starting-style` + `display`; `modal-start`/`end` RTL (v5.6.13); `> .modal-box` (v5.7.3) | Always use `<dialog class="modal" aria-labelledby="...">` + `.showModal()` + `<form method="dialog" class="modal-backdrop"><button>close</button></form>`. **Not for legacy hacks:** never use `.modal-toggle` checkbox or `#hash` target modals (no focus trap/Escape/return focus). Non-blocking popover alternative: `<div class="modal" popover>` (`popovertargetaction="hide"`). Max 1 open modal; never put `.toast` inside. |
| **Swap** | `swap` · `swap-on`, `swap-off`, `swap-indeterminate` · `swap-active` · `swap-{rotate\|flip}` | Checkbox-driven or JS `.swap-active` | Checkbox inside `<label class="swap">` needs accessible name (`aria-label`) describing the toggle action (e.g. `"Toggle mute"`), or use `<button aria-pressed>` + `.swap-active` JS. Ensure `swap-on`/`swap-off` icons have `aria-hidden="true"`. |
| **Theme Controller** | `theme-controller` (on `<input type="checkbox\|radio" value="theme-name">`) | Pure CSS `:root:has()`; no persistence across reload | Add visible `<label>` or `aria-label`. Does not persist — pair with `localStorage` + `data-theme` JS if persistence is required. Exclude via `exclude: themecontroller` if not used (saves `:root:has()` recalc cost). |

### 2. Data Display (19)

| Component | Classes (root / parts / key modifiers) | v4->v5 / Notes | Author-Owns-ARIA & `Not for X: use Y` |
|---|---|---|---|
| **Accordion** | `collapse` · `collapse-title`, `collapse-content` · `collapse-{arrow\|plus\|open\|close}` | Mutually exclusive via shared radio `name` | Prefer native `<details name="group" class="collapse collapse-arrow"><summary class="collapse-title">...</summary><div class="collapse-content">...</div></details>` over hidden `<input type="radio">` inside `<div>` (native keyboard, focus, and AT disclosure semantics!). |
| **Aura** | `aura` · `aura-{dual\|rainbow\|holo\|gold\|silver\|glow}` · `aura-{xs\|sm\|md\|lg\|xl}` | **New v5.6.** Single direct child only; slows 4x on `prefers-reduced-motion: reduce` (doesn't stop!) | Decorative conic-gradient/blur glow border. **Skip on dashboards/forms** (`logical` anti-slop ban); official docs restrict to max 1 element per page if explicitly requested. |
| **Avatar** | `avatar`, `avatar-group` · `avatar-{online\|offline\|placeholder}` | v4 `online`/`offline`/`placeholder` renamed; print dots fixed (v5.8.2); RTL dot (v5.7.44) | `<img>` needs descriptive `alt` (or `alt=""` if adjacent name repeats it). For `avatar-online`/`offline`, color dot alone fails SC 1.4.1 — pair with text or `sr-only` status. |
| **Badge** | `badge` · styles `badge-{outline\|dash\|soft\|ghost}` · colors `badge-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` · `badge-{xs\|sm\|md\|lg\|xl}` | `soft`/`dash`/`xl` new; `shrink-0` in flex (v5.7.35) | Non-interactive label/count. Add `.sr-only` context for bare counts (e.g. `<span class="badge">4<span class="sr-only"> unread</span></span>`). **Not for clickable filter chips:** use `<button>`. |
| **Card** | `card` · `card-title`, `card-body`, `card-actions` · `card-{border\|dash}` · `card-side`, `image-full` · `card-{xs\|sm\|md\|lg\|xl}` | `card-bordered` -> `card-border`, `card-compact` -> `card-sm`; selectable card docs added v5.6 | Never nest `.card > .card` — flatten with hairlines, `<dl>`, or `.list`. Match heading level inside `card-title` to document outline (don't blindly hardcode `<h2>`). |
| **Carousel** | `carousel` · `carousel-item` · `carousel-{start\|center\|end}` · `carousel-{horizontal\|vertical}` | CSS scroll-snap container | Add `role="region" aria-roledescription="carousel" aria-label="..."` + keyboard-reachable prev/next `<button>` controls. Note: avoid auto-rotating carousels; keep swipe/scroll accessible. |
| **Chat bubble** | `chat` · `chat-{image\|header\|footer\|bubble}` · `chat-{start\|end}` · `chat-bubble-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` | Logical `start`/`end` placement | Group conversation in `<ol>` or `role="log" aria-live="polite"` when live-updating. Include `<time datetime="...">` in `chat-header`. |
| **Collapse** | `collapse` · `collapse-title`, `collapse-content` · `collapse-{arrow\|plus\|open\|close}` | `::details-content` transition (v5.6.14 reduced-motion fix); `collapse:not(td, tr, colgroup)` avoids TW table conflict (v5.6.22) | **Always use `<details>` + `<summary>`**, never `<div tabindex="0" class="collapse">` (traps focus-open behavior on click-inside and lacks `aria-expanded`). |
| **Countdown** | `countdown` (child `<span style="--value:N; --digits:2;">N</span>`) | Range `0..999`; `--digits` added v5.2; RTL fixed | Add `tabular-nums` + `aria-live="polite"` (only if infrequent, not every second!) and `aria-label` synced with value when JS updates `--value` and text content. |
| **Diff** | `diff` · `diff-item-1`, `diff-item-2`, `diff-resizer` | Tap support on Firefox Android (v5.7.39); set `aspect-16/9` etc. | Pure CSS `resize` has weak keyboard accessibility; pair with `role="slider"` / range control if comparison is task-critical. Provide `alt` text on both images. |
| **Hover 3D Card** | `hover-3d` (exact 9 direct children: 1 content + 8 empty `<div>` zones) | **New v5.5.** | **No interactive elements inside** (links/buttons/inputs get blocked by the 8 hover zones!). Whole card can be an `<a>`. Skip on data apps/dashboards. |
| **Hover Gallery** | `hover-gallery` (max 10 `<img>` of identical dimensions) | Pointer-only horizontal scrub | Pointer-only hover cannot be triggered by keyboard/touch-screen-readers; ensure primary `<img>` stands alone with full `alt` and provide click-through/gallery for other images. Set `max-w-*`. |
| **Kbd** | `kbd` · `kbd-{xs\|sm\|md\|lg\|xl}` | `xl` new; `shrink-0` (v5.7.4) | Use semantic `<kbd>` elements (nested `<kbd><kbd>Ctrl</kbd>+<kbd>K</kbd></kbd>`). Ensure contrast inside colored buttons. |
| **List** | `list`, `list-row` · `list-col-wrap`, `list-col-grow` | **New v5.** 2nd child grows by default | Use `<ul>`/`<ol>` + `<li class="list-row">`. Nested-list leakage fixed v5.7.30. **Not for tabular multi-column comparison:** use `<table>`. |
| **Stat** | `stats` · `stat`, `stat-{title\|value\|desc\|figure\|actions}` · `stats-{horizontal\|vertical}` | Transparent bg in v5 (add `bg-base-100`) | Add `tabular-nums` to `.stat-value` and `.stat-desc`! Use `<dl>`/`<dt>`/`<dd>` or headings when appropriate for screen readers; note `.stat-title`/`.stat-desc` default to `base-content/60` (verify `>= 4.5:1`). |
| **Status** | `status` · colors `status-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` · `status-{xs\|sm\|md\|lg\|xl}` | **New v5.** Respects size vars (v5.7.43); forced-colors fix (v5.8.0) | Color dot alone fails SC 1.4.1. Pair with visible label text (e.g. `Online`) or `aria-label` + non-color cue, never a bare colored dot. |
| **Table** | `table` · `table-{zebra\|pin-rows\|pin-cols}` · `table-{xs\|sm\|md\|lg\|xl}` · `tr.row-hover` | v4 `tr.hover` removed; multi-row sticky `thead`/`tfoot` (v5.7.14); RTL `text-right` built in | Wrap in `<div class="overflow-x-auto">`. Add `<caption>` (visible or `sr-only`), `<th scope="col">` / `<th scope="row">`, and `tabular-nums text-end` on numeric columns. Use `aria-sort` on sortable headers with `<button>`. |
| **Text Rotate** | `text-rotate` (1 child wrapping 2–6 `<span>`/`<div>`; `duration-{ms}`, default `10000`) | **New v5.5.** Pauses on hover | Rotating text fails WCAG SC 2.2.2 if moving >5s without pause control and harms comprehension — avoid in functional UI; keep static headlines in apps. |
| **Timeline** | `timeline` · `timeline-{start\|middle\|end}` · `timeline-{snap-icon\|box\|compact}` · `timeline-{vertical\|horizontal}` | Forced-colors connector lines (v5.7.49); compact+snap fix (v5.8.0) | Use `<ol>` (chronological order) and `<time datetime="...">`. Mark decorative connector `<hr>` with `aria-hidden="true"`. |

### 3. Navigation (9)

| Component | Classes (root / parts / key modifiers) | v4->v5 / Notes | Author-Owns-ARIA & `Not for X: use Y` |
|---|---|---|---|
| **Breadcrumbs** | `breadcrumbs` | RTL logical margins (v5.5.19); focus-ring crop fix (v5.7.28) | Wrap in `<nav aria-label="Breadcrumb">`. Put `aria-current="page"` on final item (plain text or current link). |
| **Dock** | `dock` · `dock-label` · `dock-active` · `dock-{xs\|sm\|md\|lg\|xl}` | Replaces v4 `btm-nav`; `aria-current` active (v5.7.38); `safe-area-inset-bottom` aware | Wrap in `<nav aria-label="...">`. Add `<meta name="viewport" content="viewport-fit=cover">` for iOS. Use `<a href>` for route navigation (`aria-current="page"`), `<button>` only for view actions. Never omit `.dock-label`. |
| **Link** | `link` · `link-hover` · `link-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` | Underline styling | Always use `<a href="...">` with descriptive text. **Not for JS actions:** use `<button type="button" class="btn btn-link">`. Never use `<a>` without `href`. |
| **Megamenu** | `megamenu` · `megamenu-active` · `megamenu-{wide\|full}` · `megamenu-vertical` · `megamenu-{xs\|sm\|md\|lg\|xl}` | **New v5.6.** Max 10 popovers; plain links/buttons (v5.8.0); RTL hover indicator (v5.8.1) | Wrap in `<nav aria-label="...">`. Use disclosure pattern (`popovertarget` `<button>` + `<ul><li><a href>`), **never `role="menu"`**. Desktop only (`max-sm:megamenu-vertical` behind toggle). Max 1 megamenu per page. |
| **Menu** | `menu` · `menu-{title\|dropdown\|dropdown-toggle}` · `menu-{disabled\|active\|focus\|dropdown-show\|paged}` · `menu-{xs\|sm\|md\|lg\|xl}` · `menu-{vertical\|horizontal}` | `active`/`focus`/`disabled` renamed; vertical not `w-full`; `menu-paged` (v5.7.0); `aria-current` active (v5.7.38) | Use `<nav>` around site nav menus. Put `aria-current="page"` on current `<a>` (no `menu-active` needed in v5.7.38+). Use `<details>`/`<summary>` for collapsible submenus. Avoid CSS `menu-disabled` alone without `aria-disabled="true"`. |
| **Navbar** | `navbar` · `navbar-{start\|center\|end}` | Layout bar only | Use `<header class="navbar ...">` landmark (not bare `<div>`). Put link lists inside `<nav aria-label="...">`. Keep single primary CTA. |
| **Pagination** | `join` + `join-item` + `btn` · `join-{vertical\|horizontal}` | Composed from `join` + `btn` | Wrap in `<nav aria-label="Pagination">`. Use `<a href>` (or `<button>` for client state), `aria-current="page"` on active page, `aria-label="Previous page"` / `"Next page"`, and `disabled` / `aria-disabled="true"` at bounds. |
| **Steps** | `steps` · `step`, `step-icon` · `step-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` · `steps-{vertical\|horizontal}` | `step-icon` & `data-content` custom markers; forced-colors fix (v5.8.0) | Use `<ol class="steps">` and `aria-current="step"` on current step. Do not rely on `step-primary` color alone — include `sr-only` `"Completed"` / `"Current"` or visible step state. |
| **Tabs** | `tabs` · `tab`, `tab-content` · `tabs-{box\|border\|lift}` · `tabs-{xs\|sm\|md\|lg\|xl}` · `tab-{active\|disabled}` · `tabs-{top\|bottom}` | `tabs-border`/`lift`/`box` renamed; `tabs-top`/`bottom` new; `aria-current` active (v5.8.0) | **For peer panes on same page:** use `<button role="tab" aria-selected aria-controls tabindex>` + `<div role="tabpanel" aria-labelledby hidden>` + arrow/Home/End JS (see Tutorial 3). Radio-input CSS tabs use `attr(aria-label)` as visible label and lack `role="tabpanel"` / `aria-controls` — avoid for production apps. **Not for filtering one list:** use segmented radios. |

### 4. Feedback (7)

| Component | Classes (root / parts / key modifiers) | v4->v5 / Notes | Author-Owns-ARIA & `Not for X: use Y` |
|---|---|---|---|
| **Alert** | `alert` · `alert-{outline\|dash\|soft}` · `alert-{info\|success\|warning\|error}` · `alert-{vertical\|horizontal}` | `soft`/`dash`/direction new; icon-less grid fix (v5.8.0) | Use `role="alert"` for urgent/validation errors, `role="status"` for non-urgent updates (omit role for static persistent banners). Pair color with icon + clear text. Inside modals, always use inline `.alert` instead of `.toast`. |
| **Loading** | `loading` · `loading-{spinner\|dots\|ring\|ball\|bars\|infinity}` · `loading-{xs\|sm\|md\|lg\|xl}` | Slowed animation under reduced-motion (v5.6.7; **check TW v4 reorder note above for `dots`/`infinity`**); `shrink-0` (v5.7.36) | Always pair with visible text (`Saving…`) or `role="status"` + `aria-label` (mark icon `aria-hidden="true"` when text exists). Never use a bare silent spinner. |
| **Progress** | `progress` · `progress-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` | Value transition (v5.6.17); forced-colors fix (v5.7.49/5.8.0) | Native `<progress class="progress" value="50" max="100">`: always give accessible name (`aria-label` or `aria-labelledby`). Omit `value` for indeterminate. |
| **Radial progress** | `radial-progress` (`style="--value:70; --size:5rem; --thickness:4px;"`) | Prints ring in v5.8.3; forced-colors (v5.7.49) | Use `<div>` (browsers don't render text inside `<progress>`). Add `role="progressbar" aria-valuenow="70" aria-valuemin="0" aria-valuemax="100" aria-label="..."` + `tabular-nums`. |
| **Skeleton** | `skeleton` · `skeleton-text` | `skeleton-text` new v5.5; RTL gradient fix (v5.7.24); forced-colors (v5.8.0) | Mark decorative blocks `aria-hidden="true"` and expose `aria-busy="true"` on the loading container (+ `role="status"` announcement when finished). |
| **Toast** | `toast` · `toast-{start\|center\|end}` · `toast-{top\|middle\|bottom}` | RTL `toast-center` fix (v5.7.31); animation respects `prefers-reduced-motion` | **Mount outside `<dialog>`** in a persistent empty `role="status" aria-live="polite" aria-atomic="true"` region (never toast inside a modal!). Add Dismiss `<button>`, never auto-dismiss errors. |
| **Tooltip** | `tooltip` · `tooltip-content` · `tooltip-open` · `tooltip-{top\|bottom\|left\|right}` · `tooltip-{start\|center\|end}` · `tooltip-{primary\|secondary\|accent\|info\|success\|warning\|error}` | `tooltip-content` rich child & alignment classes new; RTL fix (v5.6.4); triggers on `:hover` & `:has(:focus-visible)` | Pure CSS `data-tip` pseudo-element is **not** reliably announced as `aria-describedby` and **cannot** be dismissed with Escape (SC 1.4.13) or hovered. **Never hide instructions, required hints, or errors in a tooltip.** |

### 5. Data Input (15)

| Component | Classes (root / parts / key modifiers) | v4->v5 / Notes | Author-Owns-ARIA & `Not for X: use Y` |
|---|---|---|---|
| **Calendar** | `cally` (`<calendar-date>`), `react-day-picker` (`<DayPicker>`), `vc` (Vanilla Calendar Pro) | Styled integrations only; Pikaday `--color-base-primary` bug #4496; `docs/v5/` mentioned Pikaday while `llms.txt` v5.8.x lists `cally`, `react-day-picker`, `vc` | Verify keyboard grid nav, locale date format, and selected-date announcement in the chosen JS library. Note: simple single birthdates/known dates work faster with text/native inputs than calendar popups. |
| **Checkbox** | `checkbox` · `checkbox-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` · `checkbox-{xs\|sm\|md\|lg\|xl}` | `aria-checked="mixed"` styled like `:indeterminate` (v5.7.25); forced-colors fix (v5.7.48) | Pair with `<label for="...">` (or wrapping `<label>`). Group related checkboxes in `<fieldset><legend>`. Default 20% border fails SC 1.4.11 (fixed in Setup §3). Use for deferred multi-select/opt-in (not `toggle`). |
| **Fieldset** | `fieldset` · `fieldset-legend` · `label` | **New v5** (replaces `form-control`); iOS legend stretch fix (v5.6.18) | Use `<fieldset class="fieldset">` + `<legend class="fieldset-legend">` for related controls. Keep visible `<label for="...">` per input (don't use `<p class="label">` alone as the input's label!). |
| **File Input** | `file-input` · `file-input-ghost` · `file-input-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` · `file-input-{xs\|sm\|md\|lg\|xl}` | Border default (`file-input-bordered` removed) | Always pair with `<label for="...">` + inline `accept`/size-limit hint before submit. Default 20% border fixed in Setup §3. |
| **Filter** | `filter` · `filter-reset` | **New v5.** Hides unselected radios, reveals reset button | Wrap in `<form class="filter">` (or `<div>` with `filter-reset` radio). Put `aria-label` on each `<input class="btn" type="radio">` AND on reset. Do **not** pre-select a radio by default. |
| **Input** | `input` · `input-ghost` · `input-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` · `input-{xs\|sm\|md\|lg\|xl}` | Default `width: clamp(3rem, 20rem, 100%)`; `url`/`tel`/`email`/`number` auto-`direction: ltr` + RTL radius mirror (`input.css`) | Always pair with visible `<label for="...">`. When wrapping prefix/icon/input inside `<label class="input">`, do **not** put `.input` on the inner `<input>`. Default 20% border fixed in Setup §3. |
| **Label** | `label` (prefix/suffix inside `.input`), `floating-label` | **Refactored v5**; RTL floating-label fix (v5.7.22) | `floating-label` wraps `<input class="input" />` + `<span>Label</span>` (works on focus/filled; never drop placeholder-only semantics — keep `<span>` clear and concise). Check floating label text size/contrast (`>= 4.5:1`). |
| **OTP** | `otp` · `otp-joined` · `otp-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` · `otp-{xs\|sm\|md\|lg\|xl}` | **New v5.6.** Forced LTR (v5.6.19); iOS caret/focus fixes (v5.8.0) | Wrap `<label class="otp">` with **exact count** of empty `<span>` matching `maxlength` and `pattern`. Add `autocomplete="one-time-code" inputmode="numeric" tabular-nums` + visible `<label>`/legend above it. |
| **Radio** | `radio` · `radio-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` · `radio-{xs\|sm\|md\|lg\|xl}` | `xl` new; forced-colors outline (v5.8.0) | Wrap group in `<fieldset><legend>` with unique `name` per group. Default 20% border fails SC 1.4.11 (fixed in Setup §3). Use for 2–5 single choices (deferred). |
| **Range** | `range` · `range-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` · `range-{xs\|sm\|md\|lg\|xl}` · `range-vertical` | `range-vertical` docs v5.6; simplified calcs (v5.8.0) | Must include `min`, `max`, `step`, visible `<label for="...">`, and live `<output>` (`tabular-nums`) showing current value. |
| **Rating** | `rating` · `rating-{half\|hidden}` · `rating-{xs\|sm\|md\|lg\|xl}` | Forced-colors (v5.7.49) | Interactive: wrap in `<fieldset><legend>` with unique `name`, give every radio `aria-label="N stars"` (and `aria-label="Clear rating"` on `rating-hidden`). Read-only: `<div>` items with `aria-current="true"` on selected + `role="img" aria-label="X out of 5 stars"`. |
| **Select** | `select` · `select-ghost` · `select-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` · `select-{xs\|sm\|md\|lg\|xl}` | Progressive `appearance: base-select` styling (`select.css`); `select-bordered` removed; forced-colors arrow (v5.8.0) | Always pair with `<label for="...">`. Default 20% border fixed in Setup §3. **Not for 1–4 options:** use text/Radios. **Not for >15 options:** use a Combobox. |
| **Textarea** | `textarea` · `textarea-ghost` · `textarea-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` · `textarea-{xs\|sm\|md\|lg\|xl}` | `textarea-border` removed; iOS `1rem` focus font-size prevents zoom | Always pair with `<label for="...">`. Default 20% border fixed in Setup §3. |
| **Toggle** | `toggle` · `toggle-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` · `toggle-{xs\|sm\|md\|lg\|xl}` | Optional custom inline icons (3-col grid in `toggle.css`); default 50% border (`~3.87:1` light) | Add `role="switch"` if immediate on/off semantics matter (native checkbox exposes checked, not switch, to some AT). **Not for deferred form saves:** use `.checkbox` instead! |
| **Validator** | `validator`, `validator-hint` | **New v5.** Styles `:user-valid`, `:user-invalid`, AND `[aria-invalid]:not([aria-invalid="false"])` (v5.2.3+) | Place `<p id="x-err" class="validator-hint hidden">` as a **following sibling (`~`)** of `.validator`, wire `aria-describedby="x-err"`, and sync `aria-invalid="true"` in JS on submit/blur. Avoid relying solely on native browser bubbles (`novalidate` gives consistent inline UX). |

### 6. Layout (8)

| Component | Classes (root / parts / key modifiers) | v4->v5 / Notes | Author-Owns-ARIA & `Not for X: use Y` |
|---|---|---|---|
| **Divider** | `divider` · `divider-{neutral\|primary\|secondary\|accent\|info\|success\|warning\|error}` · `divider-{vertical\|horizontal}` · `divider-{start\|end}` | Forced-colors line (v5.7.49) | Purely decorative blank divider: add `aria-hidden="true"` (or use `<hr>`). |
| **Drawer** | `drawer` · `drawer-{toggle\|content\|side\|overlay\|button}` · `drawer-end` · `drawer-open` · variants `is-drawer-open:`, `is-drawer-close:` | `100dvh` height; RTL `translate` flip (`drawer.css`); **variants missing from CDN!** | Put ALL page chrome (`<header>`, `<main>`, `<footer>`) inside `.drawer-content`. Give overlay `<label aria-label="Close sidebar" class="drawer-overlay">`. On mobile overlay drawer, DaisyUI's checkbox does **not** trap focus or close on Escape — add JS `Escape` handler + `aria-expanded`/`aria-controls` on the toggle button/label! |
| **Footer** | `footer` · `footer-title` · `footer-center` · `footer-{horizontal\|vertical}` | Vertical by default in v5 (add `md:footer-horizontal`); responsive `footer-center` (v5.6.20) | Use `<footer>` landmark + `<nav aria-label="...">` per link column with proper heading (`<h2>`/`<h3>`, not styled `<span>` if structural). |
| **Hero** | `hero` · `hero-content`, `hero-overlay` | Layout wrapper | Use `<h1>` inside `hero-content` when primary page hero; ensure text over `hero-overlay` image hits `>= 4.5:1`. |
| **Indicator** | `indicator` · `indicator-item` · `indicator-{start\|center\|end}` · `indicator-{top\|middle\|bottom}` | Put `.indicator-item` **before** main content | Add `.sr-only` context if `.indicator-item` is a bare number or dot. |
| **Join** | `join`, `join-item` · `join-{vertical\|horizontal}` | Replaces `btn-group` / `input-group`; container radius (v5.8.0); RTL fix (v5.7.11) | Group related buttons in `<div class="join" role="group" aria-label="...">`. Use `lg:join-horizontal` for responsive stacking. |
| **Mask** | `mask` · `mask-{squircle\|heart\|hexagon\|hexagon-2\|decagon\|pentagon\|diamond\|circle\|star\|star-2\|triangle\|triangle-2\|triangle-3\|triangle-4}` · `mask-half-{1\|2}` | `mask-square` & `mask-parallelogram*` removed in v5 | Pure visual crop; keep `alt` on `<img>` and explicit `w-* h-*`. |
| **Stack** | `stack` · `stack-{top\|bottom\|start\|end}` | CSS Grid; put `w-* h-*` on `.stack` container (not children) | Decorative stack only; do not bury interactive controls underneath top card where keyboard focus lands invisibly. |

### 7. Mockup (4)

| Component | Classes (root / parts / key modifiers) | v4->v5 / Notes | Author-Owns-ARIA & `Not for X: use Y` |
|---|---|---|---|
| **Browser mockup** | `mockup-browser` · `mockup-browser-toolbar` | Toolbar URL box uses `<div class="input">` | Docs/marketing showcase only. Avoid placing real app UI chrome inside a fake browser frame. |
| **Code mockup** | `mockup-code` (`<pre data-prefix="$"><code>...</code></pre>`) | No built-in syntax highlighting | Preserve selectable `<code>`; avoid hiding copyable commands behind decorative `data-prefix` (CSS `content:` doesn't copy cleanly — good for `$` prompt). |
| **Phone mockup** | `mockup-phone` · `mockup-phone-camera`, `mockup-phone-display` | v4 `camera`/`display`/`artboard` renamed/removed | Showcase only; mark empty `.mockup-phone-camera` decorative. |
| **Window mockup** | `mockup-window` | Decorative OS frame | Showcase only. |

---

## 3 Full Working Tutorials

> When running `skills/logical/scripts/ui_audit.py` on DaisyUI HTML, expect `deprecated-bs-badge` `[WARN]` on legitimate DaisyUI classes like `badge-warning` / `badge-success` — that rule targets Bootstrap 5, not DaisyUI v5. Suppress with `<!-- logical-ignore: deprecated-bs-badge — DaisyUI v5 class -->` if auditing DaisyUI templates.

### Tutorial 1: Validated `fieldset` Form (Enabled Submit + Inline Errors + `validator`)

Visible `<label for>`, `<fieldset>`/`<legend>` (no dropped v4 `form-control`/`label-text`), enabled `<button type="submit" class="btn btn-primary">`, `novalidate` + JS syncing `aria-invalid="true"` so `.validator` unhides sibling `.validator-hint.hidden`, `tabular-nums` on numbers, `.checkbox` (not `.toggle`) for deferred opt-in, no apologetic copy or corner toast.

```html
<form id="token-form" class="mx-auto max-w-lg space-y-5" novalidate>
  <h1 class="text-xl font-semibold text-base-content">Create API token</h1>

  <div id="form-error-summary" class="alert alert-error alert-soft hidden" role="alert" tabindex="-1">
    <div>
      <p class="font-semibold">Fix the highlighted fields:</p>
      <ul id="form-error-list" class="mt-1 list-inside list-disc text-sm"></ul>
    </div>
  </div>

  <fieldset class="fieldset rounded-box border border-base-300 bg-base-100 p-4">
    <legend class="fieldset-legend px-1 text-sm">Token details</legend>

    <label for="token-name" class="mt-1 text-sm font-medium text-base-content">
      Token name <span class="text-error" aria-hidden="true">*</span>
    </label>
    <input id="token-name" name="name" type="text" class="input validator w-full" autocomplete="off"
      required minlength="3" aria-required="true" aria-describedby="token-name-err" />
    <!-- Must follow .validator as a sibling (~) for display: revert-layer -->
    <p id="token-name-err" class="validator-hint hidden">Enter at least 3 characters.</p>

    <label for="token-env" class="mt-3 text-sm font-medium text-base-content">Environment</label>
    <!-- 6+ options: <select> fits (2-5 options would use radios) -->
    <select id="token-env" name="env" class="select validator w-full" required aria-describedby="token-env-err">
      <option value="">Choose environment</option>
      <option value="dev">Development</option>
      <option value="staging">Staging</option>
      <option value="qa">QA</option>
      <option value="sandbox">Sandbox</option>
      <option value="eu-prod">Production (EU)</option>
      <option value="us-prod">Production (US)</option>
    </select>
    <p id="token-env-err" class="validator-hint hidden">Select an environment.</p>

    <label for="token-ttl" class="mt-3 text-sm font-medium text-base-content">Expiry (days)</label>
    <input id="token-ttl" name="ttl" type="number" inputmode="numeric" min="1" max="365" value="30"
      class="input validator w-full tabular-nums" aria-describedby="token-ttl-hint token-ttl-err" />
    <p id="token-ttl-hint" class="text-xs text-base-content/70">Between 1 and 365 days.</p>
    <p id="token-ttl-err" class="validator-hint hidden">Enter a whole number from 1 to 365.</p>

    <label for="token-note" class="mt-3 text-sm font-medium text-base-content">Purpose (optional)</label>
    <textarea id="token-note" name="note" class="textarea w-full" rows="3"></textarea>
  </fieldset>

  <!-- Deferred form opt-in: use .checkbox, NEVER .toggle -->
  <label class="flex cursor-pointer items-start gap-3 text-sm text-base-content">
    <input id="token-readonly" name="readonly" type="checkbox" class="checkbox checkbox-primary mt-0.5" checked />
    <span>Restrict token to read-only scopes</span>
  </label>

  <div class="flex items-center justify-end gap-2">
    <a href="/settings/tokens" class="btn btn-ghost">Cancel</a>
    <button type="submit" class="btn btn-primary">Create token</button>
  </div>
</form>

<script type="module">
  const form = document.querySelector("#token-form");
  const summary = document.querySelector("#form-error-summary");
  const list = document.querySelector("#form-error-list");
  const rules = [
    { id: "token-name", label: "Token name", check: (el) => el.value.trim().length >= 3 },
    { id: "token-env", label: "Environment", check: (el) => el.value !== "" },
    { id: "token-ttl", label: "Expiry (days)", check: (el) => Number.isInteger(+el.value) && +el.value >= 1 && +el.value <= 365 },
  ];
  const setState = (el, ok) => el.setAttribute("aria-invalid", ok ? "false" : "true"); // v5.2.3+ .validator reads [aria-invalid]

  for (const r of rules) {
    const el = document.getElementById(r.id);
    el.addEventListener("input", () => {
      if (el.getAttribute("aria-invalid") === "true" && r.check(el)) setState(el, true);
    });
  }
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const failures = rules.filter((r) => {
      const el = document.getElementById(r.id);
      const ok = r.check(el);
      setState(el, ok);
      return !ok;
    });
    if (failures.length) {
      list.replaceChildren(...failures.map((f) => {
        const li = document.createElement("li");
        const a = document.createElement("a");
        a.href = `#${f.id}`; a.className = "link"; a.textContent = f.label;
        li.append(a);
        return li;
      }));
      summary.classList.remove("hidden");
      summary.focus();
      return;
    }
    summary.classList.add("hidden");
    list.replaceChildren();
    // Submit validated payload via fetch() here.
  });
</script>
```

---

### Tutorial 2: Responsive `drawer` + `table` (`tabular-nums`) + Native `<dialog class="modal">` Confirm

Semantic landmarks (`<header>`, `<nav>`, `<main>`), `aria-current="page"` (styled natively in v5.7.38+), JS `Escape` + `aria-expanded` for mobile checkbox drawer, `stats` + `table` with `tabular-nums`, `row-hover` (not removed v4 `hover`), `<caption class="sr-only">` + `scope`, single native `<dialog class="modal">` with `.showModal()`, **inline `role="alert"` inside modal** (never a corner `.toast` inside `<dialog>`), explicit `type="submit"` on dialog-close buttons.

```html
<div class="drawer lg:drawer-open">
  <input id="nav-drawer" type="checkbox" class="drawer-toggle" />

  <div class="drawer-content flex min-h-dvh flex-col bg-base-100">
    <header class="navbar border-b border-base-300 bg-base-100 px-4">
      <div class="navbar-start gap-2">
        <label for="nav-drawer" role="button" tabindex="0" aria-controls="sidebar-nav" aria-expanded="false"
          aria-label="Open navigation menu" class="btn btn-square btn-ghost drawer-button lg:hidden">
          <span aria-hidden="true">☰</span>
        </label>
        <span class="text-base font-semibold">Billing</span>
      </div>
      <div class="navbar-end">
        <button type="button" class="btn btn-primary btn-sm">Export CSV</button>
      </div>
    </header>

    <main class="mx-auto w-full max-w-6xl space-y-6 p-4 md:p-6">
      <div class="stats stats-vertical w-full border border-base-300 bg-base-100 sm:stats-horizontal">
        <div class="stat">
          <div class="stat-title">Open invoices</div>
          <div class="stat-value tabular-nums">14</div>
        </div>
        <div class="stat">
          <div class="stat-title">Balance due</div>
          <div class="stat-value tabular-nums">$18,420</div>
        </div>
      </div>

      <section aria-labelledby="inv-heading" class="rounded-box border border-base-300 bg-base-100">
        <div class="border-b border-base-300 px-4 py-3">
          <h1 id="inv-heading" class="text-base font-semibold">Invoices</h1>
        </div>
        <div class="overflow-x-auto">
          <table class="table">
            <caption class="sr-only">Recent invoices and actions</caption>
            <thead>
              <tr>
                <th scope="col">Invoice</th>
                <th scope="col">Customer</th>
                <th scope="col" class="text-end">Amount</th>
                <th scope="col">Status</th>
                <th scope="col" class="text-end">Action</th>
              </tr>
            </thead>
            <tbody>
              <tr class="row-hover">
                <th scope="row" class="font-medium tabular-nums">INV-2041</th>
                <td>Northwind Freight</td>
                <td class="text-end tabular-nums">$4,250.00</td>
                <td><span class="badge badge-soft badge-warning">Pending</span></td>
                <td class="text-end">
                  <button type="button" class="btn btn-ghost btn-sm text-error" data-void-id="INV-2041">Void</button>
                </td>
              </tr>
              <tr class="row-hover">
                <th scope="row" class="font-medium tabular-nums">INV-2040</th>
                <td>Harbor Labs</td>
                <td class="text-end tabular-nums">$1,890.00</td>
                <td><span class="badge badge-soft badge-success">Paid</span></td>
                <td class="text-end"><a href="/invoices/INV-2040" class="btn btn-ghost btn-sm">View</a></td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>
    </main>
  </div>

  <div class="drawer-side z-20">
    <label for="nav-drawer" aria-label="Close navigation menu" class="drawer-overlay"></label>
    <nav id="sidebar-nav" aria-label="Workspace" class="min-h-full w-64 border-e border-base-300 bg-base-200 p-4">
      <ul class="menu w-full gap-1">
        <li><a href="/overview">Overview</a></li>
        <li><a href="/billing" aria-current="page">Billing</a></li>
        <li><a href="/settings">Settings</a></li>
      </ul>
    </nav>
  </div>
</div>

<!-- Native <dialog class="modal">: built-in top layer, Escape, focus trap & return -->
<dialog id="void-dialog" class="modal" aria-labelledby="void-title">
  <div class="modal-box">
    <h2 id="void-title" class="text-lg font-semibold">Void invoice <span id="void-target" class="tabular-nums"></span>?</h2>
    <p class="mt-2 text-sm text-base-content/80">Voided invoices cannot be reopened. Issue a new invoice to bill again.</p>
    <!-- Errors inside modals render inline, never as a corner .toast -->
    <div id="void-error" class="alert alert-error alert-soft mt-4 hidden" role="alert"><span id="void-error-text"></span></div>
    <div class="modal-action">
      <form method="dialog"><button type="submit" class="btn btn-ghost">Cancel</button></form>
      <button id="void-confirm" type="button" class="btn btn-error">Void invoice</button>
    </div>
  </div>
  <form method="dialog" class="modal-backdrop"><button type="submit">close</button></form>
</dialog>

<script type="module">
  const drawerToggle = document.querySelector("#nav-drawer");
  const drawerBtn = document.querySelector('label[for="nav-drawer"][aria-controls]');
  const dialog = document.querySelector("#void-dialog");
  const targetSpan = document.querySelector("#void-target");
  const errBox = document.querySelector("#void-error");
  const errText = document.querySelector("#void-error-text");
  let activeId = "";

  const syncDrawer = () => drawerBtn?.setAttribute("aria-expanded", String(drawerToggle.checked));
  drawerToggle.addEventListener("change", syncDrawer);
  drawerBtn?.addEventListener("keydown", (e) => {
    if (e.key === "Enter" || e.key === " ") { e.preventDefault(); drawerToggle.checked = !drawerToggle.checked; syncDrawer(); }
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && drawerToggle.checked && !dialog.open) { drawerToggle.checked = false; syncDrawer(); drawerBtn?.focus(); }
  });
  document.addEventListener("click", (e) => {
    const btn = e.target.closest("[data-void-id]");
    if (!btn) return;
    activeId = btn.dataset.voidId;
    targetSpan.textContent = activeId;
    errBox.classList.add("hidden");
    dialog.showModal();
  });
  document.querySelector("#void-confirm").addEventListener("click", async () => {
    // Replace with real DELETE/POST call; keep errors inline inside <dialog>
    const failed = false;
    if (failed) { errText.textContent = `Could not void ${activeId}. Retry in a moment.`; errBox.classList.remove("hidden"); return; }
    dialog.close();
  });
</script>
```

---

### Tutorial 3: Accessible `tabs` + Outside-Modal `toast` (`role="status"`) + `dir="rtl"`

Logical utilities (`ps-`, `pe-`, `ms-`, `me-`, `text-start`, `start-`, `end-`), WAI-ARIA APG `tablist`/`tab`/`tabpanel` with RTL-aware arrow keys (`ArrowLeft`/`ArrowRight` invert automatically when `direction === "rtl"`), `Home`/`End`, no pure-CSS radio-input tabs, persistent **outside-modal** `toast` live region mounted empty in DOM before messages arrive (Dismiss button, optional Undo, errors switch to `role="alert"` and never auto-dismiss).

```html
<!doctype html>
<html lang="ar" dir="rtl" data-theme="studio-light">
  <body class="min-h-dvh bg-base-100 p-6 text-base-content">
    <main class="mx-auto max-w-2xl space-y-6">
      <div role="tablist" aria-label="أقسام الإعدادات" class="tabs tabs-border">
        <button id="tab-general" role="tab" type="button" class="tab" aria-selected="true" aria-controls="panel-general" tabindex="0">عام</button>
        <button id="tab-security" role="tab" type="button" class="tab" aria-selected="false" aria-controls="panel-security" tabindex="-1">الأمان</button>
        <button id="tab-tokens" role="tab" type="button" class="tab" aria-selected="false" aria-controls="panel-tokens" tabindex="-1">الرموز</button>
      </div>

      <section id="panel-general" role="tabpanel" aria-labelledby="tab-general" class="space-y-4">
        <p class="text-sm text-base-content/80">تفضيلات مساحة العمل الافتراضية.</p>
        <button id="save-btn" type="button" class="btn btn-primary btn-sm">حفظ التغييرات</button>
      </section>
      <section id="panel-security" role="tabpanel" aria-labelledby="tab-security" hidden>
        <p class="text-sm text-base-content/80">إعدادات المصادقة الثنائية والجلسات.</p>
      </section>
      <section id="panel-tokens" role="tabpanel" aria-labelledby="tab-tokens" hidden>
        <p class="text-sm tabular-nums text-base-content/80">الرموز النشطة: 3</p>
      </section>
    </main>

    <!-- Mounted OUTSIDE any <dialog>; toast-end flips to physical left in dir="rtl" -->
    <div id="toast-region" class="toast toast-end toast-bottom z-50" aria-relevant="additions text">
      <div id="toast-live" role="status" aria-live="polite" aria-atomic="true" class="flex flex-col gap-2"></div>
    </div>

    <script type="module">
      const tablist = document.querySelector('[role="tablist"]');
      const tabs = [...tablist.querySelectorAll('[role="tab"]')];
      const panels = tabs.map((t) => document.getElementById(t.getAttribute("aria-controls")));
      const activateTab = (next, focus = false) => {
        tabs.forEach((t, i) => {
          const active = t === next;
          t.setAttribute("aria-selected", String(active));
          t.setAttribute("tabindex", active ? "0" : "-1");
          panels[i].hidden = !active;
        });
        if (focus) next.focus();
      };
      tablist.addEventListener("click", (e) => { const t = e.target.closest('[role="tab"]'); if (t) activateTab(t); });
      tablist.addEventListener("keydown", (e) => {
        const idx = tabs.indexOf(document.activeElement);
        if (idx === -1) return;
        const rtl = getComputedStyle(tablist).direction === "rtl";
        let next = null;
        if (e.key === "ArrowRight") next = (idx + (rtl ? -1 : 1) + tabs.length) % tabs.length;
        if (e.key === "ArrowLeft") next = (idx + (rtl ? 1 : -1) + tabs.length) % tabs.length;
        if (e.key === "Home") next = 0;
        if (e.key === "End") next = tabs.length - 1;
        if (next !== null) { e.preventDefault(); activateTab(tabs[next], true); }
      });

      const live = document.querySelector("#toast-live");
      function showToast(message, { undoLabel, onUndo, error = false } = {}) {
        const item = document.createElement("div");
        item.className = `alert alert-soft ${error ? "alert-error" : "alert-success"} flex items-center gap-3`;
        if (error) item.setAttribute("role", "alert"); // errors must not auto-dismiss
        const text = document.createElement("span"); text.textContent = message; item.append(text);
        if (onUndo && undoLabel) {
          const undo = document.createElement("button"); undo.type = "button"; undo.className = "btn btn-ghost btn-xs";
          undo.textContent = undoLabel; undo.addEventListener("click", () => { onUndo(); item.remove(); });
          item.append(undo);
        }
        const close = document.createElement("button"); close.type = "button"; close.className = "btn btn-ghost btn-square btn-xs";
        close.setAttribute("aria-label", "إغلاق"); close.textContent = "×"; close.addEventListener("click", () => item.remove());
        item.append(close);
        live.append(item);
        if (!error) setTimeout(() => item.remove(), 5000);
      }
      document.querySelector("#save-btn").addEventListener("click", () => showToast("تم حفظ التغييرات", { undoLabel: "تراجع", onUndo: () => {} }));
    </script>
  </body>
</html>
```

> **Reduced motion:** DaisyUI v5.8.0 wraps toast, modal, drawer, dropdown, collapse, and FAB transitions in `@media (prefers-reduced-motion: no-preference)`. Guard any custom transitions the same way.

---

## `WRONG -> RIGHT` Agent Mistakes Table

| # | WRONG (breaks v5, a11y, or `logical` laws) | RIGHT |
|---|---|---|
| 1 | `<div class="form-control"><span class="label-text">Name</span>` | `<fieldset class="fieldset"><label for="name">Name</label><input id="name" class="input" /></fieldset>` (`form-control`, `label-text`, `label-text-alt` removed in v5) |
| 2 | `input-bordered`, `select-bordered`, `textarea-bordered`, `file-input-bordered`, `card-bordered`, `card-compact`, `tr.hover` | `input`, `select`, `textarea`, `file-input`, `card-border`, `card-sm`, `tr.row-hover` (borders are default in v5) |
| 3 | `btn-group`, `input-group`, `btm-nav`, `artboard phone-1` | `join` + `join-item`, `dock`, Tailwind `w-[320px] h-[568px]` |
| 4 | `daisyui: { themes: ["light"], darkTheme: "dark" }` in `tailwind.config.js` | `@plugin "daisyui" { themes: light --default, dark --prefersdark; };` in CSS entry |
| 5 | `styled: false` / `base: false` / `themeRoot: "#app"` | `themes: false`, `exclude: ...`, `root: "#app"` |
| 6 | Checkbox hack `<input type="checkbox" class="modal-toggle" />` or `<a href="#m">` modal | Native `<dialog id="m" class="modal">` + `.showModal()` + `<form method="dialog">` |
| 7 | Rendering `.toast` inside `<dialog class="modal">` | Render inline `<div class="alert" role="alert">` inside modal; keep `.toast` outside `<dialog>` |
| 8 | Shipping stock `@plugin "daisyui";` (hue-277 indigo + hue-354 pink, `--depth: 1`) | Override with `@plugin "daisyui/theme"` setting custom OKLCH palette, `--depth: 0`, tighter radii |
| 9 | Leaving default 20% `--input-color` (1.62:1 light / 1.71:1 dark) or light `text-error` (2.87:1) | Set `--input-color: color-mix(in oklab, var(--color-base-content) 55%, transparent)` and darker `--color-error` (e.g. `oklch(47% 0.165 24)`) |
| 10 | `<button type="submit" disabled>` until form is valid | Keep Submit enabled; validate on submit with `aria-invalid="true"` + inline `.validator-hint` + summary |
| 11 | `<input type="checkbox" class="toggle" />` for a form field saved via Submit | Use `.checkbox` for deferred saves; reserve `.toggle` for immediate-effect settings |
| 12 | `<ul class="dropdown" popover role="menu">` for site navigation links | Omit `role="menu"` on site nav; use disclosure `<button>` + `<ul><li><a href>` |
| 13 | `<div class="dropdown" popover><ul class="dropdown-content">` | Omit `dropdown-content` when using `popover` (`<ul class="dropdown" popover>`) |
| 14 | Pure-CSS `<input type="radio" class="tab">` for peer app panes | `<button role="tab" aria-selected aria-controls>` + `role="tabpanel"` + RTL-aware arrow/Home/End JS |
| 15 | `<div class="bg-base-100 text-gray-800 dark:text-white">` | Use semantic tokens (`text-base-content`); do not pair Tailwind `dark:` with DaisyUI semantic tokens |
| 16 | `ml-4`, `mr-2`, `text-left`, `left-0` in RTL-capable UI | Logical utilities: `ms-4`, `me-2`, `text-start`, `start-0`, `end-0` |
| 17 | Toggling dark theme by stripping `data-theme` while `prefersdark: true` is set | Always write `document.documentElement.setAttribute("data-theme", theme)` explicitly (GitHub #3754) |
| 18 | Using `is-drawer-open:` / `is-drawer-close:` with CDN `daisyui.css` | Install npm plugin — CDN build omits drawer state variants |

---

## Core Hard Bans (`Not for X: use Y`)

- **Not for legacy JS config:** use `@plugin "daisyui" {}` in CSS (never `tailwind.config.js`).
- **Not for JS actions:** use `<button type="button">` (never `<a href="#">` or `<div onclick>`).
- **Not for modal dialogs:** use `<dialog class="modal">` + `.showModal()` (never `.modal-toggle` checkbox or `#hash` targets).
- **Not for errors inside modals:** use inline `.alert` (never corner `.toast`).
- **Not for site nav dropdowns:** use `<button popovertarget>` disclosure + `<ul><li><a>` (never `role="menu"`).
- **Not for deferred form toggles:** use `.checkbox` (never `.toggle`).
- **Not for 1–4 select choices:** use plain text or `.radio` group (never `<select>`).
- **Not for >15 select choices:** use a Combobox (never a huge `<select>`).
- **Not for interactive content inside `hover-3d`:** keep only non-interactive media inside (8 hover zones block clicks).
- **Not for critical hints/errors:** place inline (never hover-only `.tooltip` or placeholder-as-label).
- **Not for dashboards/forms:** skip `.aura` glow borders and `.text-rotate` looping headlines.

---

## Source URL Index

- `https://daisyui.com/llms.txt`
- `https://daisyui.com/components/`
- `https://daisyui.com/docs/v5/`
- `https://daisyui.com/docs/upgrade/`
- `https://daisyui.com/docs/config/`
- `https://daisyui.com/docs/themes/`
- `https://daisyui.com/docs/colors/`
- `https://daisyui.com/docs/utilities/`
- `https://daisyui.com/docs/changelog/`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/package.json`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/package.json`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/index.js`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/functions/pluginOptionsHandler.js`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/functions/removeScrollLockSetters.js`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/functions/variables.js`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/functions/themeOrder.js`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/themes/light.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/themes/dark.css`
- `https://cdn.jsdelivr.net/npm/daisyui@5.8.3/theme/light.css`
- `https://cdn.jsdelivr.net/npm/daisyui@5.8.3/theme/dark.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/base/rootscrolllock.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/input.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/select.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/textarea.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/fileinput.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/checkbox.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/radio.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/toggle.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/fieldset.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/validator.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/modal.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/drawer.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/dropdown.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/tab.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/table.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/toast.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/tooltip.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/collapse.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/stat.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/loading.css`
- `https://raw.githubusercontent.com/saadeghi/daisyui/master/packages/daisyui/src/components/aura.css`

> Issue notes (`#3312`, `#3440`, `#3754`, `#3928`, `#4408`, `#4488`, `#4496`, `#4503`, `#4637`, and `readest/readest@b6bce64`) come from Keenable search snippets rather than full thread fetches. Raw CSS was audited for the 20 component files above; the remaining 48 component docs entries were verified against `llms.txt`, `components/`, `docs/changelog/`, and `docs/upgrade/`.
