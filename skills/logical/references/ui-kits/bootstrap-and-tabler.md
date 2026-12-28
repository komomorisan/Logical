# Bootstrap 5.3 & Tabler 1.8 Reference Manual

Verified as of Dec 2026 — check local `package.json` / `node_modules` docs / official `llms.txt` before assuming newer APIs.

> **Companion guides (read alongside this manual):** [ui-unslop-workflow.md](../ui-unslop-workflow.md) (de-slop/redesign passes) · [design-md-contract.md](../design-md-contract.md) + [DESIGN.template.md](../../resources/DESIGN.template.md) (lock tokens) · [component-catalog.md](../component-catalog.md) + [confused-pairs.md](../confused-pairs.md) (widget choice) · [microcopy-and-noise.md](../microcopy-and-noise.md) (Delete Test) · [accessibility-semantics.md](../accessibility-semantics.md) · [responsive-layout.md](../responsive-layout.md) · [modern-web-platform-and-perf.md](../modern-web-platform-and-perf.md) · [runtime-verification.md](../runtime-verification.md) · [systematic-debugging.md](../systematic-debugging.md) · [convergence-protocol.md](../convergence-protocol.md) (zero-finding stop) · [open-source-ui-kits.md](../open-source-ui-kits.md) (other kits).

| Field | Bootstrap 5.3 (Stable) | Tabler `@tabler/core` (BS5 Dashboard Kit) |
|---|---|---|
| Current stable | **`5.3.9`** (released 2026-11-11; `5.4.0` planned, no 5.x EOL date announced) | **`1.8.6`** (MIT; `core/package.json`) |
| License | MIT | MIT (`@tabler/core`, `@tabler/icons`) |
| JS / Popper | `@popperjs/core@^2.11.8` peer dep (required for Dropdown, Popover, Tooltip only). `bootstrap.bundle.min.js` bundles Popper. | **Vendors Bootstrap 5.3.8 SCSS & JS directly inside `@tabler/core`** (since commit `9d5c83f`, Mar 2026). No `bootstrap` npm dep; **never** load `bootstrap.bundle.js` alongside `tabler.js`. |
| Sass engine | Legacy `@import` stack (`scss/bootstrap.scss`); emits Dart Sass deprecation warnings (safe to ignore; tracked in `twbs/bootstrap#40962`). | **Sass module system (`@use`/`@forward`)** since Jul 2026 (`9820d11`). Requires `postcss-prefix-custom-properties` (`prefix: 'tblr-'`) when compiling SCSS. |
| Browser floor | Chrome 60+, Firefox 60+ / ESR, Safari 12+, iOS 12+, no IE (`.browserslistrc`). | **Chrome 123+, Firefox 128+, Safari 17.5+, Edge 123+, iOS 17.5+, Opera 109+, Samsung 27+** — hard floor from `light-dark()`, `@property`, `:has()`, `color-mix()`, `oklch(from …)`. No polyfill. |
| Icon ecosystem | Bootstrap Icons (separate package) | `@tabler/icons` (`^3.58.0` in repo) / `@tabler/icons-react`, Vue, Svelte, Preact, SolidJS, Astro, Hono, webfont (5,000+ SVGs). |
| Official LLM index | **Trap:** `https://getbootstrap.com/llms.txt` already points to **`/docs/6.0/` (alpha)**! Always use `https://getbootstrap.com/docs/5.3/...`. | `https://docs.tabler.io/llms.txt` (every page has `.md`; search API: `https://docs.tabler.io/.well-known/search?q={query}`). |
| Pre-release trap | **Bootstrap 6 is alpha (`6.0.0-alpha.2`, 2026-11-23, npm `next`).** Do **not** mix v6 alpha into v5.3! | None (1.8.x is current stable; 2.0 will drop deprecated aliases & Dropzone.js/IMask paths). |

> **Bootstrap 6 alpha — do not mix into v5.3:** `6.0.0-alpha.1` (2026-10-08) and `6.0.0-alpha.2` (2026-11-23) switch to `@use`/`@forward`, `@layer`, `oklch()`, `light-dark()`, Floating UI (`@floating-ui/dom@^1.8.0`), `vanilla-calendar-pro@^3.4.3`, ESM-only TS plugins, `md:d-none` / `lg:col-6` prefixes, native CSS `gap` grids, new breakpoints (`lg` 1024 / `xl` 1280 / `2xl` 1536), and higher browser minimums (alpha 2: Chrome/Edge 138+, Firefox 147+, Safari 26+). `CVE-2026-141468` (Toggler `data-bs-attribute` XSS, `GHSA-pj28-6c95-2682`) and `CVE-2026-141416` (Datepicker `data-bs-vcp-options` XSS, `GHSA-hhp5-vh47-5858`) affect **only `6.0.0-alpha.1`** (fixed in `6.0.0-alpha.2`); **Bootstrap 5.3.x is unaffected** (neither plugin exists in v5.3). Always pin CDN URLs to `@5.3.9` so unversioned links cannot jump to v6 at GA.

### Bootstrap 5.3.9 Release Highlights (2026-11-11)
- Added **`.modal-xxl`** (`max-width: 1320px` at `xxl`; `$modal-xxl: 1320px`).
- Updated `.placeholder-glow` and `.placeholder-wave` to respect `prefers-reduced-motion` when `$enable-reduced-motion: true` (default).
- Fixed Carousel touch handling without Pointer Events and error when no indicator is active; fixed ScrollSpy smooth scrolling when clicking child spans/icons inside nav links.
- Preserved literal `data-bs-title` / `data-bs-content` strings (e.g., `9.90` stays `9.90`, empty title no longer halts init).
- Fixed WebKit minute-field padding in date/time inputs. Docs search moved from Algolia to v5-scoped Pagefind.

---

## 1. Quick Setup & De-Defaulting

### 1.1 Bootstrap 5.3 — Install & CDN (Pinned `@5.3.9`)

```bash
npm install bootstrap@5.3.9 @popperjs/core@^2.11.8
npm install -D sass
```

```html
<!-- CDN with SRI (bundle includes Popper; drop Popper if not using Dropdown/Popover/Tooltip) -->
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css"
      rel="stylesheet"
      integrity="sha384-yEPZ7jP9S0QKiUQ0m3jjsO4ProIW7wvR9gXkI7JOGa2XVsw53Yke2bsdkBbjmmiX"
      crossorigin="anonymous">
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/js/bootstrap.bundle.min.js"
        integrity="sha384-WyOxWvTyr1QaMPfiPJSv76iReVthorl5uWlFtZPyK0IEB0hGzo9y5Bp9mYanr8Bu"
        crossorigin="anonymous"></script>

<!-- Standalone JS (without Popper) + optional separate Popper 2.11.8 -->
<script src="https://cdn.jsdelivr.net/npm/@popperjs/core@2.11.8/dist/umd/popper.min.js"
        integrity="sha384-I7E8VVD/ismYTF4hNIPjVp/Zjvgyol6VFvRkX/vR+Vc4jQkC+hVqc2pM8ODewa9r"
        crossorigin="anonymous"></script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/js/bootstrap.min.js"
        integrity="sha384-89aa4glufciPv46aKltztWQEmk+Tu9W2RhzXr6VcnUUEub7F8+06RcL2RYLCOHUq"
        crossorigin="anonymous"></script>
```

For native browser ESM (`bootstrap.esm.min.js`), add an `<script type="importmap">` mapping `"@popperjs/core"` to `.../popper.min.js` and `"bootstrap"` to `.../bootstrap.esm.min.js` — bare `@popperjs/core` specifiers throw `TypeError` without it. Do **not** mix Bootstrap's imperative JS with React/Vue/Angular DOM state; use `react-bootstrap`, `bootstrap-vue-next` (Vue 3; `bootstrap-vue` is BS4), or `ng-bootstrap`.

### 1.2 Bootstrap 5.3 — Sass Override Order & De-Defaulting

Stock BS 5.3 defaults: `$primary: $blue` (`#0d6efd`), `$font-family-sans-serif: system-ui, ...`, `$headings-font-weight: 500`, `$border-radius: .375rem`, `$border-color: $gray-300` (`#dee2e6`, **1.30:1 on white — fails WCAG SC 1.4.11 >=3:1 for form inputs!**), `$enable-shadows: false`, `$enable-gradients: false`, `$enable-reduced-motion: true`, `$enable-dark-mode: true`, `$color-mode-type: data`.

```scss
// custom.scss — Option B import order (required when overriding maps or using tint-color/shade-color)
// 1. Functions FIRST (exposes tint-color, shade-color, shift-color, to-rgb)
@import "../node_modules/bootstrap/scss/functions";

// 2. Variable overrides BEFORE variables / variables-dark (every var uses !default)
$primary: #0f766e;                                 // 5.47:1 vs #fff — replaces stock #0d6efd
$font-family-sans-serif: "IBM Plex Sans", system-ui, -apple-system, "Segoe UI", sans-serif;
$headings-font-weight: 600;
$border-radius: 0.25rem;                           // crisp utility feel; tune per brand
$border-radius-sm: 0.1875rem;
$border-radius-lg: 0.375rem;
$input-border-color: #76808a;                      // SC 1.4.11: 4.02:1 on #fff (default #dee2e6 is 1.30:1!)
$enable-shadows: false;
$enable-gradients: false;
$enable-reduced-motion: true;                      // keeps prefers-reduced-motion support active
$enable-dark-mode: true;
$color-mode-type: data;                            // 'data' enables per-component data-bs-theme; 'media-query' removes it

// 3. Required core configuration (include variables-dark immediately after variables)
@import "../node_modules/bootstrap/scss/variables";
@import "../node_modules/bootstrap/scss/variables-dark";

// 4. Optional map overrides (must sit BETWEEN variables-dark and maps)
// $theme-colors: map-merge($theme-colors, ("accent": #1f5f5b));
// $theme-colors: map-remove($theme-colors, "info"); // never remove primary/success/danger (core relies on them)

// 5. Remainder of required parts
@import "../node_modules/bootstrap/scss/maps";
@import "../node_modules/bootstrap/scss/mixins";
@import "../node_modules/bootstrap/scss/root";

// 6. Optional layout & component partials (omit unused to cut CSS)
@import "../node_modules/bootstrap/scss/utilities";
@import "../node_modules/bootstrap/scss/reboot";
@import "../node_modules/bootstrap/scss/type";
@import "../node_modules/bootstrap/scss/images";
@import "../node_modules/bootstrap/scss/containers";
@import "../node_modules/bootstrap/scss/grid";
@import "../node_modules/bootstrap/scss/tables";
@import "../node_modules/bootstrap/scss/forms";
@import "../node_modules/bootstrap/scss/buttons";
@import "../node_modules/bootstrap/scss/transitions";
@import "../node_modules/bootstrap/scss/dropdown";
@import "../node_modules/bootstrap/scss/button-group";
@import "../node_modules/bootstrap/scss/nav";
@import "../node_modules/bootstrap/scss/navbar";
@import "../node_modules/bootstrap/scss/card";
@import "../node_modules/bootstrap/scss/accordion";
@import "../node_modules/bootstrap/scss/breadcrumb";
@import "../node_modules/bootstrap/scss/pagination";
@import "../node_modules/bootstrap/scss/badge";
@import "../node_modules/bootstrap/scss/alert";
@import "../node_modules/bootstrap/scss/progress";
@import "../node_modules/bootstrap/scss/list-group";
@import "../node_modules/bootstrap/scss/close";
@import "../node_modules/bootstrap/scss/toasts";
@import "../node_modules/bootstrap/scss/modal";
@import "../node_modules/bootstrap/scss/tooltip";
@import "../node_modules/bootstrap/scss/popover";
@import "../node_modules/bootstrap/scss/carousel";
@import "../node_modules/bootstrap/scss/spinners";
@import "../node_modules/bootstrap/scss/offcanvas";
@import "../node_modules/bootstrap/scss/placeholders";
@import "../node_modules/bootstrap/scss/helpers";

// 7. Utilities API LAST
@import "../node_modules/bootstrap/scss/utilities/api";

// 8. Dark-mode control border contrast override (runtime CSS custom properties)
[data-bs-theme="dark"] .form-control,
[data-bs-theme="dark"] .form-select,
[data-bs-theme="dark"] .form-check-input {
  --bs-border-color: #6c7a89;                      // 3.51:1 on #212529 dark surface (SC 1.4.11 >=3:1)
}
```

Option A (`overrides` then `@import "../node_modules/bootstrap/scss/bootstrap";`) works only for simple standalone overrides that do not call `tint-color()`/`shade-color()` or `map-remove()`.

**Key runtime `--bs-*` CSS variables (`_root.scss`):** `--bs-body-bg`, `--bs-body-color`, `--bs-body-color-rgb`, `--bs-secondary-color`, `--bs-secondary-bg`, `--bs-tertiary-color`, `--bs-tertiary-bg`, `--bs-emphasis-color`, `--bs-heading-color`, `--bs-link-color`, `--bs-link-hover-color`, `--bs-border-width`, `--bs-border-color`, `--bs-border-color-translucent`, `--bs-border-radius` (`-sm`, `-lg`, `-xl`, `-xxl`, `-pill`), `--bs-box-shadow` (`-sm`, `-lg`, `-inset`), `--bs-focus-ring-width`, `--bs-focus-ring-opacity`, `--bs-focus-ring-color`, `--bs-form-valid-color`, `--bs-form-valid-border-color`, `--bs-form-invalid-color`, `--bs-form-invalid-border-color`, `--bs-{color}-text-emphasis`, `--bs-{color}-bg-subtle`, `--bs-{color}-border-subtle`. Set `data-bs-theme="dark"` (or `"light"` or a custom token name) on `<html>` globally or on any component wrapper (e.g., `<div class="dropdown" data-bs-theme="dark">`). Inline a small `prefers-color-scheme` + `localStorage` script in `<head>` to avoid light-to-dark flash.

**Global `$enable-*` flags (`scss/_variables.scss`):** `$spacer: 1rem`, `$enable-dark-mode: true`, `$enable-rounded: true`, `$enable-shadows: false`, `$enable-gradients: false`, `$enable-transitions: true`, `$enable-reduced-motion: true`, `$enable-grid-classes: true`, `$enable-cssgrid: false`, `$enable-container-classes: true`, `$enable-caret: true`, `$enable-button-pointers: true`, `$enable-rfs: true`, `$enable-validation-icons: true`, `$enable-negative-margins: false`, `$enable-deprecation-messages: true`, `$enable-important-utilities: true`, `$enable-smooth-scroll: true`.

### 1.3 Tabler `@tabler/core` `1.8.6` — Install, CDN, Theme Script & De-Defaulting

```bash
npm install @tabler/core @tabler/icons-react        # or @tabler/icons-vue, -svelte, -preact, -solidjs, -astro, -hono
# Only if compiling Tabler SCSS (NOT needed for precompiled dist/css/tabler.min.css):
npm install -D sass postcss postcss-prefix-custom-properties
```

```html
<!-- CDN with SRI — DO NOT also load bootstrap.bundle.min.js! -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@tabler/core@1.8.6/dist/css/tabler.min.css"
      integrity="sha384-/ea2u2a05L5X2HeqqL2ko3ZiUjGPXUttHj30rZ+RegStzVOyUTgHIBFs23OAoEZJ" crossorigin="anonymous">
<!-- Optional add-on stylesheets: tabler-flags.min.css, tabler-payments.min.css, tabler-socials.min.css, tabler-vendors.min.css -->
<body>
  <!-- tabler-theme.min.js MUST be first inside <body> with NO defer/async (prevents FOUC & closed-banner jump) -->
  <script src="https://cdn.jsdelivr.net/npm/@tabler/core@1.8.6/dist/js/tabler-theme.min.js"
          integrity="sha384-UFqE+rula9fs8TGfJGwJ5yQJWwQWqa1IKQ6+AYysnsREQsJtD2sryMjaIYjAdDiG" crossorigin="anonymous"></script>
  ...
  <script src="https://cdn.jsdelivr.net/npm/@tabler/core@1.8.6/dist/js/tabler.min.js"
          integrity="sha384-HD9AMGO2KW+tR+x5thD4GBig4+YkgIsWyvJ4ee6gVQ1Se6vp47lpPHCsVWEtsfuc" crossorigin="anonymous"></script>
</body>
```

**Runtime de-defaulting (zero Sass build required):**

```css
:root {
  --tblr-primary: #0f766e;                          /* tints, shades, -fg, -text derive automatically via color-mix() */
  --tblr-primary-fg: #fff;
  --tblr-font-sans-serif: "IBM Plex Sans", system-ui, sans-serif;
  --tblr-shadow-card: none;                         /* flat cards without shadow soup */
  --tblr-focus-ring-width: 2px;
  --tblr-focus-ring-color: var(--tblr-primary);     /* default soft tint is only ~2:1; primary reaches >=3:1 */
}
.form-control, .form-select, .form-check-input {
  --tblr-control-border-color: #76808a;             /* SC 1.4.11 >=3:1 on light cards (default var(--tblr-border-color) is faint) */
}
[data-bs-theme="dark"] :is(.form-control, .form-select, .form-check-input) {
  --tblr-control-border-color: #6c7a89;
}
/* Use color-mix() instead of deprecated static --tblr-*-rgb (--tblr-link-*-rgb removed in 1.8) */
.highlight { background: color-mix(in oklab, var(--tblr-primary) 16%, transparent); }
```

**Sass de-defaulting (Tabler 1.8 requires `@use ... with ()` AND `postcss-prefix-custom-properties`):**

```scss
// styles.scss — without the PostCSS prefix plugin, vars emit as --primary instead of --tblr-primary and break!
@use '@tabler/core/scss/tabler' with (
  $primary: #0f766e,
  $font-family-sans-serif: ('IBM Plex Sans', system-ui, sans-serif),
  $headings-font-weight: 600,
  $border-radius: 4px,                              // Tabler default: 6px
  $card-box-shadow: none,                           // Tabler default: var(--shadow-card)
  $table-cell-padding-y: 0.625rem,                  // Tabler default: 0.75rem
  $table-cell-padding-x: 0.75rem,                   // Tabler default: 0.75rem
  $input-border-color: #76808a                      // Tabler default: var(--border-color) — too faint for SC 1.4.11
);
```

```js
// postcss.config.mjs (Vite reads this automatically)
import prefixCustomProperties from 'postcss-prefix-custom-properties'
export default {
  plugins: [
    prefixCustomProperties({
      prefix: 'tblr-',
      ignore: [/^--tblr-/, /^--apx-/, /^--bs-/, /^--fc-/, /^--gl-/, /^--litepicker-/, /^--plyr-/, /^--ts-/, '--section-bg'],
    }),
  ],
}
```

**Tabler 1.8 Sass trap:** `$blue-100`..`$cyan-900`, `$link-color`, `$link-hover-color`, `$component-active-bg`, `$mark-bg`, and form validation colors are CSS `var()`/`color-mix()` strings — native Dart Sass `color.adjust()`, `darken()`, `lighten()`, `color.scale()`, `color.change()`, `color.channel()` **throw build errors** (`... is not a color`). Use `tabler.tint-color()`, `tabler.shade-color()`, `tabler.shift-color()`, `tabler.mix-color()`, or raw CSS `color-mix()`. Base `$blue`..`$cyan` and `$primary`/`$success`/`$info`/`$warning`/`$danger` remain Sass colors.

**Tabler `tabler-theme.js` `<html>` attributes** (also settable via URL query params e.g. `?theme=dark&theme-primary=teal` and `localStorage` keys `tabler-<key>`): `data-bs-theme` (`auto`|`light`|`dark`), `data-bs-theme-base` (`neutral`|`slate`|`gray`|`zinc`|`stone`|`mist`), `data-bs-theme-font` (`sans-serif`|`serif`|`monospace`|`comic`), `data-bs-theme-primary` (`blue`|`azure`|`indigo`|`purple`|`pink`|`red`|`orange`|`yellow`|`lime`|`green`|`teal`|`cyan`|`inverted`), `data-bs-theme-radius` (`0`|`0.5`|`1`|`1.5`|`2`), `data-bs-navbar-position` (`horizontal`|`vertical`|`combined`), `data-bs-layout` (`default`|`fluid`|`boxed`), `data-bs-navbar` (`default`|`sticky`), `data-bs-navbar-style` (`default`|`floating`), `data-bs-navbar-theme` (`default`|`dark`|`primary`), `data-bs-offcanvas-style` (`default`|`floating`), `data-bs-sidebar` (`default`|`folded`|`folded-hover`).

**Dynamic HTML (HTMX / SPA / fetch swaps):** Call `tabler.init(fragment)` after inserting markup (idempotent; skips already-initialized nodes) and `tabler.dispose(fragment)` before removing/replacing it. Bundler: `import { init, dispose, Modal, Offcanvas } from '@tabler/core'`.

---

## 2. Complete Component Catalog

### 2.1 Bootstrap 5.3.9 — Layout, Content, Forms, Components, Helpers, JS Plugins

**Breakpoints:** `xs` `<576px` (no infix) · `sm` `≥576px` (`540px`) · `md` `≥768px` (`720px`) · `lg` `≥992px` (`960px`) · `xl` `≥1200px` (`1140px`) · `xxl` `≥1400px` (`1320px`). Max-width mixins subtract `.02px` (`max-width: 767.98px`).

| Category | Complete Set (Exact BS 5.3 Partials & Classes) | Notes / Gotchas (`Not for X: use Y`) |
|---|---|---|
| **Layout & Content** | Containers (`.container`, `.container-{bp}`, `.container-fluid`), Flex Grid (`.row`, `.col-*`, `.g-*`, `.gx-*`, `.gy-*`), CSS Grid opt-in (`$enable-cssgrid`, `.grid`, `.g-col-*`), Reboot, Typography (`.h1`–`.h6`, `.display-*`, `.lead`, `.small`), Images (`.img-fluid`, `.img-thumbnail`), Tables (`.table`, `.table-responsive{-bp}`, `.table-striped`, `.table-hover`, `.table-bordered`, `.table-borderless`, `.table-sm`, `.table-{color}`) | `Not for` `role="grid"` static tables: omit ARIA grid role. `Not for` layout: use CSS Grid/Flexbox, not `<table>`. |
| **Forms (9 partials)** | Labels (`.form-label`, `.col-form-label`), Help text (`.form-text`), Controls (`.form-control`, `.form-control-plaintext`, `-sm`/`-lg`), Select (`.form-select`), Checks/Radios/Switch (`.form-check`, `.form-check-input`, `.form-check-label`, `.form-switch`, `.form-check-inline`), Range (`.form-range`), Floating labels (`.form-floating`), Input group (`.input-group`, `.input-group-text`, `.has-validation`), Validation (`.was-validated`, `.is-invalid`, `.is-valid`, `.invalid-feedback`, `.valid-feedback`, `.invalid-tooltip`) | `Not for` deferred Save forms: use checkbox (not `.form-switch`). `Not for` 1–5 options: use radios/text (not `.form-select`). Always add `.has-validation` on `.input-group` containing feedback. |
| **Components (24 partials)** | **Accordion** (`.accordion`, `.accordion-item`, `.accordion-header`, `.accordion-button`, `.accordion-collapse`), **Alert** (`.alert`, `.alert-{color}`, `.alert-dismissible`), **Badge** (`.badge`, `.text-bg-*`, `.rounded-pill`), **Breadcrumb** (`.breadcrumb`, `.breadcrumb-item`), **Button** (`.btn`, `.btn-{color}`, `.btn-outline-{color}`, `.btn-link`, `.btn-sm`/`-lg`), **Button Group / Toolbar** (`.btn-group`, `.btn-group-vertical`, `.btn-toolbar`), **Card** (`.card`, `.card-header`, `.card-body`, `.card-footer`, `.card-title`, `.card-img-top`), **Carousel** (`.carousel`, `.carousel-inner`, `.carousel-item`), **Close Button** (`.btn-close`), **Collapse** (`.collapse`, `.collapse-horizontal`), **Dropdown** (`.dropdown`, `.dropdown-toggle`, `.dropdown-toggle-split`, `.dropdown-menu`, `.dropdown-item`, `.dropdown-divider`, `.dropdown-header`), **List Group** (`.list-group`, `.list-group-item`, `.list-group-item-action`, `.list-group-flush`), **Modal** (`.modal`, `.modal-dialog`, `.modal-sm`/`-lg`/`-xl`/`-xxl`, `.modal-fullscreen{-bp-down}`, `.modal-dialog-centered`, `.modal-dialog-scrollable`, `.modal-content`, `.modal-header`, `.modal-body`, `.modal-footer`), **Navs & Tabs** (`.nav`, `.nav-tabs`, `.nav-pills`, `.nav-underline`, `.nav-item`, `.nav-link`, `.tab-content`, `.tab-pane`), **Navbar** (`.navbar`, `.navbar-expand-{bp}`, `.navbar-brand`, `.navbar-toggler`, `.navbar-collapse`, `.navbar-nav`), **Offcanvas** (`.offcanvas`, `.offcanvas-{bp}`, `.offcanvas-start`/`-end`/`-top`/`-bottom`, `.offcanvas-header`, `.offcanvas-title`, `.offcanvas-body`), **Pagination** (`.pagination`, `.page-item`, `.page-link`), **Placeholders** (`.placeholder`, `.placeholder-glow`, `.placeholder-wave`), **Popovers**, **Progress** (`.progress`, `.progress-stacked`, `.progress-bar`), **Scrollspy** (`data-bs-spy="scroll"`), **Spinners** (`.spinner-border`, `.spinner-grow`), **Toasts** (`.toast-container`, `.toast`, `.toast-header`, `.toast-body`), **Tooltips** | Max **1** `.modal` or `.offcanvas` open at once in BS5.3. `Not for` site nav: never add `role="menu"` to `.navbar` `.dropdown-menu`. `Not for` inside `.modal`: use inline `.alert`, never corner `.toast`. `Not for` critical errors/instructions: never hide in Tooltip/Popover. `Not for` nested `.card > .card`: flatten with spacing or `.list-group-flush`. |
| **Helpers (12 partials)** | `.clearfix`, `.text-bg-{color}`, `.link-{color}` / `.link-body-emphasis`, `.focus-ring`, `.icon-link`, `.ratio` (`.ratio-16x9`, etc.), `.fixed-top`/`-bottom` & `.sticky-{bp}-top`/`-bottom`, `.vstack` / `.hstack`, `.visually-hidden` / `.visually-hidden-focusable` (**standalone!**), `.stretched-link`, `.text-truncate`, `.vr` | Never combine `.visually-hidden` + `.visually-hidden-focusable` on the same element. |
| **JS Plugins (12 exports)** | `Alert`, `Button`, `Carousel`, `Collapse`, `Dropdown`*, `Modal`, `Offcanvas`, `Popover`*, `ScrollSpy`, `Tab`, `Toast`, `Tooltip`* (*requires Popper) | All expose `.getInstance(el)`, `.getOrCreateInstance(el, opts)`, `data-bs-*` kebab-case config, `show.bs.*` (cancellable via `preventDefault()`) / `shown.bs.*` / `hide.bs.*` / `hidden.bs.*`. Only **one** `data-bs-toggle` per element! `Toast`, `Tooltip`, and `Popover` require explicit JS initialization. |

**Deprecated in BS 5.3 (removed in v6):** `.text-muted` / `$text-muted` → `.text-body-secondary` / `$body-secondary-color`; `.btn-close-white`, `.carousel-dark`, `.dropdown-menu-dark`, `.navbar-dark` → `data-bs-theme="dark"`; `--bs-border-radius-2xl` → `--bs-border-radius-xxl`.

### 2.2 Dropped Bootstrap 4 Classes (Do Not Emit in BS 5.3)

| BS 4 (Dropped / Broken in BS 5.3) | BS 5.3 Replacement | Note |
|---|---|---|
| `.badge-primary`, `.badge-danger`, etc. | `.text-bg-primary`, `.text-bg-danger` (or `.bg-*`) | BS5.3 dropped all `.badge-*` color classes. |
| `.badge-pill` | `.rounded-pill` | **Kit nuance:** Tabler 1.8 *still* defines `.badge-pill`, BS 5.3 does **not**. |
| `data-toggle`, `data-target`, `data-dismiss` | `data-bs-toggle`, `data-bs-target`, `data-bs-dismiss` | All JS plugin attributes use `data-bs-*`. |
| `.ml-*`, `.mr-*`, `.pl-*`, `.pr-*` | `.ms-*`, `.me-*`, `.ps-*`, `.pe-*` | Logical start/end properties for RTL. |
| `.text-left`, `.text-right`, `.float-left`, `.float-right` | `.text-start`, `.text-end`, `.float-start`, `.float-end` | Also `.border-start`/`-end`, `.rounded-start`/`-end`. |
| `.sr-only`, `.sr-only-focusable` | `.visually-hidden`, `.visually-hidden-focusable` | Standalone classes — do not combine. |
| `.form-group`, `.form-row`, `.form-inline` | `.mb-3`, `.row g-3`, flex/grid utilities | Dropped in favor of grid + spacing utilities. |
| `.custom-control`, `.custom-checkbox`, `.custom-radio`, `.custom-switch` | `.form-check`, `.form-check.form-switch` | Also `.custom-select` → `.form-select`, `.custom-range` → `.form-range`, `.custom-file`/`.form-control-file` → `.form-control`. |
| `.input-group-prepend`, `.input-group-append` | Direct children inside `.input-group` | Put `.input-group-text` or `.btn` directly inside. |
| `.btn-block` | Wrap in `.d-grid gap-2` (or `.w-100`) | Dropped block button modifier. |
| `.close` | `.btn-close` | Needs `aria-label="Close"` and `type="button"`. |
| `.no-gutters` | `.g-0` | Grid gutter utility. |
| `.thead-light`, `.thead-dark` | `.table-light`, `.table-dark` | Works on `<table>`, `<thead>`, `<tr>`, `<td>`. |
| `.jumbotron`, `.media` | Grid/spacing/flex utilities | Removed completely. |

### 2.3 Tabler `@tabler/core` `1.8.6` — Additions & Dashboard Components

Tabler styles every BS 5.3 component above (plus `.badge-list`, `.badge-pill`, `.bg-{color}-lt`, `.btn-list`, `.btn-icon`, `.btn-action`, `.btn-ghost-*`, `.btn-xl`, `.dropdown-menu-arrow`, `.list-inline-dots`, stacked modals in 1.8) and adds:

**Base & Layout (8):**
- **Colors** (`--tblr-{blue|azure|indigo|purple|pink|red|orange|yellow|lime|green|teal|cyan}`: e.g., blue `#066fd1`, green `#008424`, red `#d33637`, orange `#c14e00`, yellow `#f59f00` — note yellow dots/borders are only 2.1:1 on white, use `warning` or add text!). Use `text-{color}` / `link-{color}` (not raw `--tblr-primary`, which is only 3:1 on dark cards), `bg-{color}-lt` (backgrounds only, never text), `text-{color}-fg` on solid `bg-{color}`. Neutral fills: `--tblr-fill-primary` (16%), `-secondary` (8%), `-tertiary` (4%/6%), `-quaternary` (2%).
- **Prose** (`.prose`) & **Typography** (`--tblr-body-font-size`, `--tblr-font-size-h1`..`h6`, `--tblr-line-height-h1`..`h6`).
- **Page layouts:** `.page` > (`aside.navbar.navbar-vertical.navbar-expand-{bp}` or `header.navbar`) + `.page-wrapper` > `<main class="d-flex flex-column flex-fill">` > `.page-header` + `.page-body` + `.footer` (`.footer-transparent`), `.layout-fluid`, `.layout-boxed`.
- **Page headers:** `.page-header`, `.page-header-border`, `.page-pretitle`, `.page-title`, `.page-subtitle`.
- **Navbars:** `.navbar-vertical`, `.navbar-brand-autodark`, `.nav-link-icon`, `.nav-link-title`.
- **Bento grid:** `.grid-bento`, `.g-col-*`, `.g-row-*`.
- **Navs & tabs:** vertical/underline/overflow variants (paired with `nav-overflow`).

**Tabler-Specific Components (35+ beyond BS 5.3):**
`Avatar` (`.avatar`, `.avatar-xs/sm/md`, `.avatar-list`, `.avatar-list-stacked`) · `Banner` (`.banner`, `.banner-{color}`, `.banner-lt`, `.banner-start`, `data-bs-dismiss="banner"`, `data-bs-banner-id`, `Banner` JS: `close()`, `isClosed(id)`, `reset(id)`; `close.bs.banner`/`closed.bs.banner`) · `Card` extensions (`.card-sm/md/lg`, `.row-deck`, `.row-cards`, `.card-stamp`/`.card-stamp-icon`, `.card-table`, `.card-print-keep`, `.img-responsive-21x9`) · `Card gradient` · `Chat` · `Code block` · `Confetti` · `Data grid` (`.datagrid`, `.datagrid-item`, `.datagrid-title`, `.datagrid-content`, `.datagrid-horizontal`, `.datagrid-cols-{n}`; CSS vars `--tblr-datagrid-item-width: 15rem`, `--tblr-datagrid-padding: 1.5rem`, `--tblr-datagrid-title-width: 10rem`) · `Divider` · `Empty state` (`.empty`, `.empty-icon`, `.empty-img`, `.empty-title`, `.empty-subtitle`, `.empty-action`) · `File icon` · `Hover gallery` · `Icon` (`.icon`, `.icon-inline`) · `Icon list` · `Image label` · `Legend` · `Map` (`tabler-map.js`, MapLibre GL JS, `data-bs-toggle="map"`) · `Mention` · `Mockup browser` · `Nav overflow` · `Pricing` (core since 1.7) · `Progress steps` · `Ribbon` (`.ribbon`, `.ribbon-top`, `.ribbon-bottom`, `.ribbon-start`, `.ribbon-bookmark` — place near card title in DOM, `aria-label` if icon-only!) · `Segmented control` (`.nav.nav-segmented`, `.nav-segmented-vertical`) · `Shape` (core since 1.7) · `Signal` · `Sparkline` · `Star rating` · `Status` (`.status`, `.status-{color}`, `.status-lite`, `.status-dot`, `.status-dot-animated`, `.status-indicator`, `.status-indicator-animated`) · `Step` (`.steps`, `.step-item`, `.steps-{color}`, `.steps-counter`; use `<ol>` + `aria-current="step"`, never color alone!) · `Switch icon` · `Table` extensions (`.table-vcenter`, `.table-nowrap`, **`.table-mobile-{bp}`** requiring `data-label` on every `<td>`, `.table-sort` + `.asc`/`.desc`, `.table-selectable` + `.table-selectable-check`, `data-bs-toggle="select-all"` + `data-bs-select-all-check` + `.selection-toolbar` + `.on-checked`/`.on-unchecked` + `data-bs-select-all-count`/`-total`, `.table-center`, `.table-transparent`) · `Tag` (`.tag`, `.tag-list`, `.tag-icon`, `.tag-avatar`, `.tag-flag`, `.tag-payment`, `.tag-badge`, `.tag-check`, `.btn-close`) · `Text shimmer` · `Timeline` · `Toggler` · `Tracking` · `Trending`.

**Tabler Forms (14 docs pages):** Elements (`.form-control-flush`, `.input-icon`/`.input-icon-addon`, `.form-label.required` — asterisk hidden from SR in 1.8) · Fieldset · Floating labels · Helpers (`.form-help`) · Select group (`.form-selectgroup`) · Image check (`.form-imagecheck`) · Color check (`.form-colorinput`) · Password strength (`Strength`) · Validation (`.is-valid-lite`/`.is-invalid-lite`, `data-bs-validate="valid"` for CSS `:user-invalid`/`:user-valid` without JS; alias `data-tblr-validate`) · **OTP input** (`OtpInput`) · **Number input** (`NumberInput`) · **Dropzone** (`Dropzone`, `data-bs-toggle="dropzone"`, replaces deprecated Dropzone.js) · **Combobox** (`Combobox`, `data-bs-toggle="combobox"`, `.combobox-toggle`, `.combobox-value`, `.combobox-search`, `.combobox-search-input`, `.combobox-no-results`, `data-bs-name`, `data-bs-placeholder`, `data-bs-multiple="true"`, `data-bs-search-normalize="true"`, `.dropdown-item-content`/`.dropdown-item-description`/`.dropdown-item-check`) · **Phone input** (`PhoneInput`). Runtime form CSS tokens follow BS6 naming: `--tblr-btn-input-*` scale (`-sm`/`-lg`/`-xl`), `--tblr-control-*` per control (`.form-control`, `.form-select`), `--tblr-control-checked-bg`, `--tblr-control-disabled-bg`.

**Tabler JS Exports (`core/js/tabler.ts`):** Re-exports all Bootstrap JS plugins **plus** `Autosize`, `Banner`, `Clipboard`, `Combobox`, `Confetti`, `CountUp`, `Datepicker`, `Dropzone`, `InputMask` (native; IMask deprecated — pass `data-mask-type="pattern"` if IMask is still loaded), `NumberInput`, `OtpInput`, `PhoneInput`, `SelectAll`, `Sortable`, `Sparkline`, `Strength`, `SwitchIcon`, and `init`/`dispose`. Deprecated until 2.0: `tabler` namespace (`getColor()`, `hexToRgba()`, `prefix`).

**Tabler Separate 3rd-Party Docs / Add-ons** (not bundled in npm deps; install separately — see `core/libs.json`): Advanced select (Tom Select), Chart, Color picker, FullCalendar, Inline player, Lightbox, Range slider, Signature, Social icons (`tabler-socials.css`), Vector map (`tabler-vector-map.js`).

**Tabler Utilities (17 docs pages):** `background-blur`, `background-patterns`, `borders`, `container-queries`, `cursors`, `display`, `gradients`, `grid-columns`, `grid-auto-flow`, `grid-alignment`, `interactions`, `margins`, `printing`, `shadows`, `sizing`, `vertical-align`, `visually-hidden`.

---

## 3. Three Full Working Tutorials

### 3.1 Bootstrap 5.3 Validated Single-Column Form

Follows BS5.3's accessibility caveat: custom `:invalid` tooltips aren't exposed to assistive tech, so this example uses explicit `.is-invalid` + `aria-invalid="true"` + `aria-describedby` pointing to `.invalid-feedback` `id`, focuses the first invalid field on submit, validates on blur/submit (not every keystroke), uses a visible `<label for>` everywhere, keeps Submit **enabled**, uses `<fieldset><legend>` for 2–5 deferred options (not `<select>`), and a checkbox (not `.form-switch`) for deferred opt-in.

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Create API Key</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css"
        rel="stylesheet"
        integrity="sha384-yEPZ7jP9S0QKiUQ0m3jjsO4ProIW7wvR9gXkI7JOGa2XVsw53Yke2bsdkBbjmmiX"
        crossorigin="anonymous">
  <style>
    :root { --bs-primary: #0f766e; --bs-primary-rgb: 15, 118, 110; }
    .btn-primary {
      --bs-btn-bg: #0f766e; --bs-btn-border-color: #0f766e;
      --bs-btn-hover-bg: #115e59; --bs-btn-hover-border-color: #115e59;
    }
    /* SC 1.4.11: 4.02:1 interactive control boundary (stock #dee2e6 is 1.30:1 on #fff) */
    .form-control, .form-select, .form-check-input { border-color: #76808a; }
    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after { transition-duration: 0.01ms !important; animation-duration: 0.01ms !important; }
    }
  </style>
</head>
<body class="bg-body-tertiary">
  <main class="container py-5" style="max-width: 34rem;">
    <h1 class="h3 fw-semibold mb-4">Create API key</h1>

    <!-- novalidate disables native popups while keeping constraint validation API active -->
    <form id="api-key-form" novalidate>
      <div id="form-error-summary" class="alert alert-danger d-none" role="alert" tabindex="-1"></div>

      <div class="mb-3">
        <label for="key-name" class="form-label">Key name</label>
        <input type="text" class="form-control" id="key-name" name="keyName"
               required minlength="3" autocomplete="off" aria-describedby="key-name-help">
        <div id="key-name-help" class="form-text">3–40 characters, used in audit logs.</div>
        <div id="key-name-error" class="invalid-feedback">Enter a name with at least 3 characters.</div>
      </div>

      <div class="mb-3">
        <label for="owner-email" class="form-label">Owner email</label>
        <input type="email" class="form-control" id="owner-email" name="ownerEmail"
               required autocomplete="email" inputmode="email">
        <div id="owner-email-error" class="invalid-feedback">Enter a valid email address (for example, ops@example.com).</div>
      </div>

      <div class="mb-3">
        <label for="key-prefix" class="form-label">Environment prefix</label>
        <!-- .has-validation prevents square corners / border glitches inside .input-group -->
        <div class="input-group has-validation">
          <span class="input-group-text" id="prefix-addon">pk_</span>
          <input type="text" class="form-control" id="key-prefix" name="prefix"
                 required pattern="[a-z0-9_]{2,12}" autocomplete="off"
                 aria-describedby="prefix-addon">
          <div id="key-prefix-error" class="invalid-feedback">Use 2–12 lowercase letters, digits, or underscores.</div>
        </div>
      </div>

      <!-- 3 deferred choices -> radio group in <fieldset>, never <select> -->
      <fieldset class="mb-3">
        <legend class="col-form-label pt-0 fw-medium">Scope</legend>
        <div class="form-check">
          <input class="form-check-input" type="radio" name="scope" id="scope-read" value="read" checked>
          <label class="form-check-label" for="scope-read">Read-only</label>
        </div>
        <div class="form-check">
          <input class="form-check-input" type="radio" name="scope" id="scope-write" value="write">
          <label class="form-check-label" for="scope-write">Read and write</label>
        </div>
        <div class="form-check">
          <input class="form-check-input" type="radio" name="scope" id="scope-admin" value="admin">
          <label class="form-check-label" for="scope-admin">Admin</label>
        </div>
      </fieldset>

      <!-- Deferred save opt-in -> checkbox, never .form-switch -->
      <div class="mb-4">
        <div class="form-check">
          <input class="form-check-input" type="checkbox" id="confirm-rotation" name="confirmRotation" required>
          <label class="form-check-label" for="confirm-rotation">Store this key in a secret manager before closing</label>
          <div id="confirm-rotation-error" class="invalid-feedback">Confirm secret storage to create the key.</div>
        </div>
      </div>

      <!-- Keep Submit enabled so clicking exposes inline errors instead of a dead button -->
      <button type="submit" class="btn btn-primary">Create key</button>
    </form>
  </main>

  <script>
    const form = document.getElementById('api-key-form');
    const summary = document.getElementById('form-error-summary');
    const errorMap = new Map([
      ['key-name', 'key-name-error'],
      ['owner-email', 'owner-email-error'],
      ['key-prefix', 'key-prefix-error'],
      ['confirm-rotation', 'confirm-rotation-error'],
    ]);

    function syncField(el) {
      const errId = errorMap.get(el.id);
      if (!errId) return true;
      const base = (el.getAttribute('aria-describedby') || '').split(/\s+/).filter(id => id && id !== errId);
      const ok = el.checkValidity();
      el.classList.toggle('is-invalid', !ok);
      el.setAttribute('aria-invalid', String(!ok));
      if (!ok) base.push(errId);
      if (base.length) el.setAttribute('aria-describedby', base.join(' '));
      else el.removeAttribute('aria-describedby');
      return ok;
    }

    // Validate on blur (never spam screen readers on every keystroke)
    for (const id of errorMap.keys()) {
      document.getElementById(id).addEventListener('blur', (e) => syncField(e.target));
    }

    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const fields = [...errorMap.keys()].map((id) => document.getElementById(id));
      const invalid = fields.filter((el) => !syncField(el));
      if (invalid.length) {
        summary.textContent = `${invalid.length} field${invalid.length === 1 ? '' : 's'} need attention.`;
        summary.classList.remove('d-none');
        invalid[0].focus();
        return;
      }
      summary.classList.add('d-none');
      summary.textContent = '';
      // Proceed with fetch() submit...
    });
  </script>
</body>
</html>
```

### 3.2 Tabler 1.8 Admin Dashboard Shell + `.table-mobile-md`

Flat cards (`--tblr-shadow-card: none`), **no nested `.card > .card`**, inline `tabler-theme.min.js` first in `<body>`, skip link, `<th scope="col">`, `<caption>`, **mandatory `data-label` on every `<td>` inside `.table-mobile-md`**, `tabular-nums` on every numeric KPI/cell, and status dot + text (never color alone).

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Invoices — Billing Console</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@tabler/core@1.8.6/dist/css/tabler.min.css"
        integrity="sha384-/ea2u2a05L5X2HeqqL2ko3ZiUjGPXUttHj30rZ+RegStzVOyUTgHIBFs23OAoEZJ" crossorigin="anonymous">
  <style>
    :root {
      --tblr-primary: #0f766e;
      --tblr-primary-fg: #fff;
      --tblr-shadow-card: none;
      --tblr-focus-ring-color: var(--tblr-primary);
    }
    .form-control, .form-select, .form-check-input { --tblr-control-border-color: #76808a; }
    .num { font-variant-numeric: tabular-nums; }
  </style>
</head>
<body>
  <!-- First child of <body>, NO defer/async, prevents dark-mode FOUC -->
  <script src="https://cdn.jsdelivr.net/npm/@tabler/core@1.8.6/dist/js/tabler-theme.min.js"
          integrity="sha384-UFqE+rula9fs8TGfJGwJ5yQJWwQWqa1IKQ6+AYysnsREQsJtD2sryMjaIYjAdDiG" crossorigin="anonymous"></script>

  <a href="#content" class="visually-hidden-focusable skip-link">Skip to main content</a>

  <div class="page">
    <aside class="navbar navbar-vertical navbar-expand-md" aria-label="Primary navigation">
      <div class="container-fluid">
        <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#sidebar-menu"
                aria-controls="sidebar-menu" aria-expanded="false" aria-label="Toggle navigation">
          <span class="navbar-toggler-icon"></span>
        </button>
        <a href="/" class="navbar-brand navbar-brand-autodark fw-semibold">Northwind Ops</a>
        <div class="collapse navbar-collapse" id="sidebar-menu">
          <ul class="navbar-nav pt-lg-3">
            <li class="nav-item"><a class="nav-link" href="/overview">Overview</a></li>
            <li class="nav-item active"><a class="nav-link" href="/invoices" aria-current="page">Invoices</a></li>
            <li class="nav-item"><a class="nav-link" href="/customers">Customers</a></li>
            <li class="nav-item"><a class="nav-link" href="?theme=dark">Dark mode</a></li>
            <li class="nav-item"><a class="nav-link" href="?theme=light">Light mode</a></li>
          </ul>
        </div>
      </div>
    </aside>

    <div class="page-wrapper">
      <main id="content" class="d-flex flex-column flex-fill">
        <div class="page-header d-print-none">
          <div class="container-xl">
            <div class="row g-2 align-items-center">
              <div class="col">
                <div class="page-pretitle">Billing</div>
                <h1 class="page-title">Invoices</h1>
              </div>
              <div class="col-auto ms-auto">
                <a href="/invoices/new" class="btn btn-primary">New invoice</a>
              </div>
            </div>
          </div>
        </div>

        <div class="page-body">
          <div class="container-xl">
            <!-- Flat KPI cards: sibling grid items, never nested .card > .card -->
            <div class="row row-deck row-cards mb-4">
              <div class="col-sm-6 col-lg-3">
                <div class="card card-sm">
                  <div class="card-body">
                    <div class="subheader">Collected (30d)</div>
                    <div class="h1 mb-0 num">$48,920.00</div>
                  </div>
                </div>
              </div>
              <div class="col-sm-6 col-lg-3">
                <div class="card card-sm">
                  <div class="card-body">
                    <div class="subheader">Overdue</div>
                    <div class="h1 mb-0 num">4</div>
                  </div>
                </div>
              </div>
              <div class="col-sm-6 col-lg-3">
                <div class="card card-sm">
                  <div class="card-body">
                    <div class="subheader">Open balance</div>
                    <div class="h1 mb-0 num">$6,410.50</div>
                  </div>
                </div>
              </div>
              <div class="col-sm-6 col-lg-3">
                <div class="card card-sm">
                  <div class="card-body">
                    <div class="subheader">Median days to pay</div>
                    <div class="h1 mb-0 num">11.4</div>
                  </div>
                </div>
              </div>
            </div>

            <!-- table-mobile-md stacks below md; EVERY <td> requires data-label matching its <th> -->
            <div class="card">
              <div class="card-header">
                <h2 class="card-title">Recent invoices</h2>
              </div>
              <div class="table-responsive">
                <table class="table table-vcenter table-mobile-md card-table">
                  <caption class="visually-hidden">Recent customer invoices with status and amounts</caption>
                  <thead>
                    <tr>
                      <th scope="col">Invoice</th>
                      <th scope="col">Customer</th>
                      <th scope="col">Status</th>
                      <th scope="col">Due date</th>
                      <th scope="col" class="text-end">Amount</th>
                      <th scope="col" class="w-1"><span class="visually-hidden">Actions</span></th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr>
                      <td data-label="Invoice" class="num fw-medium">INV-1042</td>
                      <td data-label="Customer">Kestrel Freight</td>
                      <!-- Status dot + text label (never color alone) -->
                      <td data-label="Status"><span class="status status-green"><span class="status-dot"></span>Paid</span></td>
                      <td data-label="Due date" class="num text-secondary">2026-12-10</td>
                      <td data-label="Amount" class="num text-end">$2,400.00</td>
                      <td><a href="/invoices/1042" class="btn btn-sm">View</a></td>
                    </tr>
                    <tr>
                      <td data-label="Invoice" class="num fw-medium">INV-1043</td>
                      <td data-label="Customer">Harborline Labs</td>
                      <td data-label="Status"><span class="status status-red"><span class="status-dot"></span>Overdue</span></td>
                      <td data-label="Due date" class="num text-secondary">2026-12-01</td>
                      <td data-label="Amount" class="num text-end">$1,180.50</td>
                      <td><a href="/invoices/1043" class="btn btn-sm">View</a></td>
                    </tr>
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  </div>

  <!-- Contains Bootstrap JS already — NEVER load bootstrap.bundle.min.js too -->
  <script src="https://cdn.jsdelivr.net/npm/@tabler/core@1.8.6/dist/js/tabler.min.js"
          integrity="sha384-HD9AMGO2KW+tR+x5thD4GBig4+YkgIsWyvJ4ee6gVQ1Se6vp47lpPHCsVWEtsfuc" crossorigin="anonymous"></script>
</body>
</html>
```

*(If no rows match a filter, swap the table body for `.empty` with `.empty-title` + `.empty-action` inside the visible area instead of centering empty copy across a horizontally scrolling table.)*

### 3.3 Bootstrap 5.3 `.modal` + `.offcanvas` + `.toast` Container Outside Modal

Places `.modal`, `.offcanvas`, and `.toast-container` as **top-level siblings** outside fixed/overflow containers, wires `aria-labelledby`, focuses the first field via `shown.bs.modal` (because `autofocus` fails in BS modals), shows modal failures as an **inline `.alert`** inside `.modal-body`, and guards corner toasts so they never overlap an open modal.

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Webhook Rules</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css"
        rel="stylesheet"
        integrity="sha384-yEPZ7jP9S0QKiUQ0m3jjsO4ProIW7wvR9gXkI7JOGa2XVsw53Yke2bsdkBbjmmiX"
        crossorigin="anonymous">
  <style>
    .btn-primary { --bs-btn-bg: #0f766e; --bs-btn-border-color: #0f766e; --bs-btn-hover-bg: #115e59; }
    .form-control { border-color: #76808a; }
    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after { transition-duration: 0.01ms !important; animation-duration: 0.01ms !important; }
    }
  </style>
</head>
<body>
  <main class="container py-5">
    <div class="d-flex flex-wrap gap-2">
      <!-- logical-ignore: multiple-primary-buttons — 1 primary in page view, 1 primary inside separate modal dialog -->
      <button type="button" class="btn btn-primary" data-bs-toggle="modal" data-bs-target="#endpointModal">
        Add endpoint
      </button>
      <button type="button" class="btn btn-outline-secondary" data-bs-toggle="offcanvas"
              data-bs-target="#activityDrawer" aria-controls="activityDrawer">
        Delivery log
      </button>
    </div>
  </main>

  <!-- Modal: top-level sibling; .modal-title uses <h1> per BS5.3 docs; swap .modal-dialog for .modal-xxl (1320px, new in 5.3.9) if wide -->
  <div class="modal fade" id="endpointModal" tabindex="-1" aria-labelledby="endpointModalLabel" aria-hidden="true">
    <div class="modal-dialog modal-dialog-centered">
      <form class="modal-content" id="endpoint-form" novalidate>
        <div class="modal-header">
          <h1 class="modal-title fs-5" id="endpointModalLabel">Add webhook endpoint</h1>
          <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
        </div>
        <div class="modal-body">
          <!-- Modal errors live inline HERE, never as a corner .toast -->
          <div id="modal-alert" class="alert alert-danger d-none" role="alert"></div>
          <div class="mb-3">
            <label for="endpoint-url" class="form-label">Endpoint URL</label>
            <input type="url" class="form-control" id="endpoint-url" name="url"
                   required placeholder="https://example.com/webhooks" aria-describedby="endpoint-url-error">
            <div id="endpoint-url-error" class="invalid-feedback">Enter an https:// URL.</div>
          </div>
        </div>
        <div class="modal-footer">
          <button type="button" class="btn btn-outline-secondary" data-bs-dismiss="modal">Cancel</button>
          <button type="submit" class="btn btn-primary">Save endpoint</button>
        </div>
      </form>
    </div>
  </div>

  <!-- Offcanvas: never apply margin or transform to .offcanvas itself -->
  <div class="offcanvas offcanvas-end" tabindex="-1" id="activityDrawer" aria-labelledby="activityDrawerLabel">
    <div class="offcanvas-header">
      <h2 class="offcanvas-title fs-5" id="activityDrawerLabel">Delivery log</h2>
      <button type="button" class="btn-close" data-bs-dismiss="offcanvas" aria-label="Close"></button>
    </div>
    <div class="offcanvas-body">
      <ul class="list-group list-group-flush">
        <li class="list-group-item px-0 d-flex justify-content-between">
          <span class="text-body">200 OK</span>
          <span class="text-body-secondary" style="font-variant-numeric: tabular-nums;">142 ms</span>
        </li>
      </ul>
    </div>
  </div>

  <!-- Toast container OUTSIDE .modal/.offcanvas; use polite live region for non-urgent status -->
  <div class="toast-container position-fixed bottom-0 end-0 p-3">
    <div id="savedToast" class="toast align-items-center" role="status" aria-live="polite" aria-atomic="true">
      <div class="d-flex">
        <div class="toast-body" id="savedToastBody">Endpoint saved.</div>
        <button type="button" class="btn-close me-2 m-auto" data-bs-dismiss="toast" aria-label="Close"></button>
      </div>
    </div>
  </div>

  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/js/bootstrap.bundle.min.js"
          integrity="sha384-WyOxWvTyr1QaMPfiPJSv76iReVthorl5uWlFtZPyK0IEB0hGzo9y5Bp9mYanr8Bu"
          crossorigin="anonymous"></script>
  <script>
    const modalEl = document.getElementById('endpointModal');
    const urlInput = document.getElementById('endpoint-url');
    const modalAlert = document.getElementById('modal-alert');
    const modal = bootstrap.Modal.getOrCreateInstance(modalEl);
    const toastEl = document.getElementById('savedToast');
    const toast = bootstrap.Toast.getOrCreateInstance(toastEl, { delay: 5000 });

    // autofocus HTML attribute fails inside BS5 modals — focus manually after transition
    modalEl.addEventListener('shown.bs.modal', () => urlInput.focus());

    document.getElementById('endpoint-form').addEventListener('submit', (e) => {
      e.preventDefault();
      const valid = urlInput.checkValidity() && urlInput.value.startsWith('https://');
      urlInput.classList.toggle('is-invalid', !valid);
      urlInput.setAttribute('aria-invalid', String(!valid));
      if (!valid) {
        modalAlert.textContent = 'Fix the endpoint URL before saving.';
        modalAlert.classList.remove('d-none');
        urlInput.focus();
        return;
      }
      modalAlert.classList.add('d-none');
      // Show transient toast ONLY after modal finishes closing (never behind/over an open modal)
      modalEl.addEventListener('hidden.bs.modal', () => {
        if (!document.querySelector('.modal.show')) toast.show();
      }, { once: true });
      modal.hide();
    });
  </script>
</body>
</html>
```

---

## 4. `WRONG -> RIGHT` Agent Mistakes

| Wrong (Bug / Slop) | Right | Why |
|---|---|---|
| `<span class="badge badge-danger badge-pill">Failed</span>` (BS 5.3) | `<span class="badge text-bg-danger rounded-pill">Failed</span>` | BS 5.3 dropped `.badge-*` and `.badge-pill` (Tabler keeps `.badge-pill`, BS 5.3 does not). |
| `data-toggle="modal" data-target="#m" data-dismiss="modal"` | `data-bs-toggle="modal" data-bs-target="#m" data-bs-dismiss="modal"` | BS 5+ namespaces all JS plugin data attributes with `data-bs-*`. |
| `.ml-3 .mr-2 .pl-2 .text-right .float-left` | `.ms-3 .me-2 .ps-2 .text-end .float-start` | BS 4 directional classes were removed in BS 5 for RTL logical properties. |
| `<span class="visually-hidden visually-hidden-focusable">` | `<a class="visually-hidden-focusable" href="#content">` | `.visually-hidden-focusable` is standalone; combining hides it on focus. |
| `<table class="table table-mobile-md"><tr><td>Ada</td></tr></table>` | `<td data-label="Name">Ada</td>` on **every** `<td>` | Without `data-label`, stacked mobile rows render blank unlabelled values. |
| Loading `bootstrap.bundle.min.js` **and** `tabler.min.js` | Load **only** `tabler.min.js` (or `tabler.min.css` alone with BS JS) | Tabler 1.8 vendors Bootstrap JS; double load registers duplicate handlers and double modal backdrops. |
| `<script defer src="...tabler-theme.min.js"></script>` in `<head>` | Blocking `<script src="...tabler-theme.min.js">` first inside `<body>` | Deferring or putting it in `<head>` causes dark-mode FOUC and banner layout jump. |
| Compiling `@tabler/core/scss/tabler` without `postcss-prefix-custom-properties` | Configure `prefixCustomProperties({ prefix: 'tblr-' })` | Tabler SCSS writes unprefixed `--primary`; missing plugin breaks all `--tblr-*` lookups. |
| `color.adjust(tabler.$blue-100, $lightness: -5%)` (Tabler 1.8 Sass) | `tabler.shade-color(tabler.$blue-100, 10%)` or CSS `color-mix()` | In Tabler 1.8, shades & `$link-color` are CSS strings — Sass color functions throw. |
| `<div class="modal" tabindex="-1">` (no `aria-labelledby`) | `<div class="modal" tabindex="-1" aria-labelledby="mTitle" aria-hidden="true">` | Same for `.offcanvas` — omitting `aria-labelledby` leaves dialogs unnamed for SR users. |
| `<ul class="dropdown-menu" role="menu">` inside `.navbar` | Omit `role="menu"` / `role="menuitem"` on nav disclosure dropdowns | BS docs explicitly omit ARIA menu roles; nav links are disclosure lists, not desktop app menus. |
| `<a class="badge text-bg-primary" href="/x">` or `<span class="badge" onclick>` | `<button type="button">` for filter actions / `<a href>` with clear link styling | Badges are status/count labels, not unstyled buttons or fake links. |
| Triggering `.toast-container.position-fixed` while `.modal.show` is open | Inline `.alert` inside `.modal-body`; defer `.toast` until `hidden.bs.modal` | Modal traps focus and covers the viewport; corner toasts get obscured or ignored. |
| `<input autofocus>` inside `.modal` | Focus inside `shown.bs.modal` event listener | BS docs confirm HTML `autofocus` does not fire inside BS modals. |
| `<button type="submit" disabled>` until form is valid | Keep `<button type="submit">` enabled; show inline `.is-invalid` + `aria-describedby` | Disabled submit hides why a form won't submit and blocks keyboard error discovery. |
| `getbootstrap.com/llms.txt` or `md:d-none` in a BS 5.3 app | Always read `/docs/5.3/` and write `d-md-none` | Root `llms.txt` points to BS 6 alpha (`md:d-none`, Floating UI, ESM-only). |
| Keeping `#0d6efd` / `#066fd1`, default `#dee2e6` input borders, `.card > .card` | Set brand `$primary`/`--tblr-primary`, `>=3:1` input border, flatten nested cards | Avoids stock look, fixes SC 1.4.11 contrast failure, removes nested box clutter. |
| Tabler dark-mode `<input disabled>` assuming clear visual distinction | Test locally — reported identical to enabled in Tabler issue `#2607` (Feb 2026) | `.form-control:disabled` used `--tblr-bg-surface-secondary` (matches `--tblr-bg-forms` in dark mode). Verify on current `1.8.6` build before relying on fill alone. |
| `border-color` / `color.adjust` relying on `--tblr-link-color-rgb` | Use `color-mix(in srgb, var(--tblr-link-color) 50%, transparent)` | `--tblr-link-color-rgb` and `--tblr-link-hover-color-rgb` were removed in Tabler 1.8. |
| `data-bs-toggle="tooltip" data-bs-toggle="modal"` on one button | Wrap control in a `<span>` for tooltip and put modal trigger on inner `<button>` | Only one `data-bs-toggle` plugin works per DOM element. |
| `margin` or `transform` directly on `.offcanvas` | Apply spacing inside `.offcanvas-body` or wrap externally | Breaks offcanvas CSS slide transition positioning. |

**Unverified / late-2026 check-locally notes:**
- Tabler `1.8.2` fixed `.table-responsive` mobile horizontal expansion from `.visually-hidden` (`f6a1c95`), `1.8.x` fixed dark-mode blur border flash (`2ef3c54`) and carousel dark colors (`3d0ec07`). Whether Tabler issue `#2607` (disabled input dark bg) was closed in `1.8.6` was **not** confirmed — inspect rendered dark-mode disabled inputs locally.
- Bootstrap 5.3 `scss/_variables.scss` sets `$input-border-color: var(--#{$prefix}border-color)` and `$border-color: $gray-300` (`#dee2e6`); dark-mode exact computed value of `--bs-border-color` in `_root.scss` was truncated in our fetch — verify computed contrast in DevTools.
- Exact full `5.3.9` CVE check: ReleaseAlert incorrectly flags `CVE-2026-141468` and `CVE-2026-141416` on `5.3.9`; Cloudflare Radar, `npmscan.io`/GHSA, and `cve.circl.lu` confirm **only `6.0.0-alpha.1`** is affected.

---

## 5. Source URL Index (Actually Fetched)

### Bootstrap 5.3 & 6 Alpha Status
- `https://getbootstrap.com/docs/5.3/getting-started/introduction/`
- `https://getbootstrap.com/docs/5.3/getting-started/accessibility/`
- `https://getbootstrap.com/docs/5.3/getting-started/javascript/`
- `https://getbootstrap.com/docs/5.3/customize/sass/`
- `https://getbootstrap.com/docs/5.3/customize/color-modes/`
- `https://getbootstrap.com/docs/5.3/customize/options/`
- `https://getbootstrap.com/docs/5.3/layout/breakpoints/`
- `https://getbootstrap.com/docs/5.3/migration/`
- `https://getbootstrap.com/docs/5.3/components/modal/`
- `https://getbootstrap.com/docs/5.3/components/offcanvas/`
- `https://getbootstrap.com/docs/5.3/components/toasts/`
- `https://getbootstrap.com/docs/5.3/components/dropdowns/`
- `https://getbootstrap.com/docs/5.3/forms/validation/`
- `https://getbootstrap.com/llms.txt` *(verified points to v6.0 alpha)*
- `https://blog.getbootstrap.com/2026/11/11/bootstrap-5-3-9/`
- `https://raw.githubusercontent.com/twbs/bootstrap/v5.3.9/package.json`
- `https://raw.githubusercontent.com/twbs/bootstrap/v5.3.9/.browserslistrc`
- `https://raw.githubusercontent.com/twbs/bootstrap/v5.3.9/scss/bootstrap.scss`
- `https://raw.githubusercontent.com/twbs/bootstrap/v5.3.9/scss/_variables.scss`
- `https://raw.githubusercontent.com/twbs/bootstrap/v5.3.9/scss/_root.scss`
- `https://raw.githubusercontent.com/twbs/bootstrap/v5.3.9/scss/_forms.scss`
- `https://raw.githubusercontent.com/twbs/bootstrap/v5.3.9/scss/_helpers.scss`
- `https://raw.githubusercontent.com/twbs/bootstrap/v5.3.9/js/index.esm.js`
- `https://raw.githubusercontent.com/twbs/bootstrap/v5.3.9/js/index.umd.js`
- `https://raw.githubusercontent.com/twbs/bootstrap/main/package.json` *(v6.0.0-alpha.2)*

### Tabler `@tabler/core` `1.8.6`
- `https://docs.tabler.io/ui/getting-started`
- `https://docs.tabler.io/llms.txt`
- `https://docs.tabler.io/ui/getting-started/installation.md`
- `https://docs.tabler.io/ui/getting-started/download.md`
- `https://docs.tabler.io/ui/getting-started/customize.md`
- `https://docs.tabler.io/ui/getting-started/color-modes.md`
- `https://docs.tabler.io/ui/getting-started/accessibility.md`
- `https://docs.tabler.io/ui/getting-started/browser-support.md`
- `https://docs.tabler.io/ui/getting-started/license.md`
- `https://docs.tabler.io/ui/getting-started/upgrade/1-8.md`
- `https://docs.tabler.io/ui/getting-started/upgrade/1-7.md`
- `https://docs.tabler.io/ui/base/colors.md`
- `https://docs.tabler.io/ui/layout/navbars.md`
- `https://docs.tabler.io/ui/layout/page-layouts.md`
- `https://docs.tabler.io/ui/layout/page-headers.md`
- `https://docs.tabler.io/ui/components/table.md`
- `https://docs.tabler.io/ui/components/datagrid.md`
- `https://docs.tabler.io/ui/components/card.md`
- `https://docs.tabler.io/ui/components/step.md`
- `https://docs.tabler.io/ui/components/empty.md`
- `https://docs.tabler.io/ui/components/ribbon.md`
- `https://docs.tabler.io/ui/components/status.md`
- `https://docs.tabler.io/ui/components/segmented-control.md`
- `https://docs.tabler.io/ui/components/badge.md`
- `https://docs.tabler.io/ui/components/tag.md`
- `https://docs.tabler.io/ui/components/banner.md`
- `https://docs.tabler.io/ui/forms/validation.md`
- `https://docs.tabler.io/ui/forms/combobox.md`
- `https://docs.tabler.io/ui/forms/css-variables.md`
- `https://docs.tabler.io/icons/libraries.md`
- `https://docs.tabler.io/icons/libraries/react.md`
- `https://raw.githubusercontent.com/tabler/tabler/main/package.json`
- `https://raw.githubusercontent.com/tabler/tabler/main/core/package.json`
- `https://raw.githubusercontent.com/tabler/tabler/main/core/scss/tabler.scss`
- `https://raw.githubusercontent.com/tabler/tabler/main/core/scss/_variables.scss`
- `https://raw.githubusercontent.com/tabler/tabler/main/core/js/tabler.ts`

### Search-Snippet Verified Advisories & Issues (not full-page fetched)
- `https://blog.getbootstrap.com/2026/10/08/bootstrap-6-alpha` · `https://blog.getbootstrap.com` (Alpha 2 `2026-11-23`) · `https://npmjs.com/package/bootstrap`
- `https://radar.cloudflare.com/zero-wire/cves/CVE-2026-141468` · `https://npmscan.io/vuln/GHSA-hhp5-vh47-5858` · `https://cve.circl.lu/cve/CVE-2026-141468`
- `https://tabler.io/changelog/admin-template` · `https://tabler.io/changelog/admin-template/1.8.2` · `https://github.com/tabler/tabler/issues/2607` · `https://github.com/tabler/tabler/commit/9d5c83f` · `https://github.com/tabler/tabler/commit/9820d11`
