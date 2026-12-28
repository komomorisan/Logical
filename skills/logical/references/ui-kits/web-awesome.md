# Web Awesome (v3.16.0) — Reference Manual

Verified as of Dec 2026 — check local package.json / node_modules docs / official llms.txt before assuming newer APIs.

> **Companion guides (read alongside this manual):** [ui-unslop-workflow.md](../ui-unslop-workflow.md) (de-slop/redesign passes) · [design-md-contract.md](../design-md-contract.md) + [DESIGN.template.md](../../resources/DESIGN.template.md) (lock tokens) · [component-catalog.md](../component-catalog.md) + [confused-pairs.md](../confused-pairs.md) (widget choice) · [microcopy-and-noise.md](../microcopy-and-noise.md) (Delete Test) · [accessibility-semantics.md](../accessibility-semantics.md) · [responsive-layout.md](../responsive-layout.md) · [modern-web-platform-and-perf.md](../modern-web-platform-and-perf.md) · [runtime-verification.md](../runtime-verification.md) · [systematic-debugging.md](../systematic-debugging.md) · [convergence-protocol.md](../convergence-protocol.md) (zero-finding stop) · [open-source-ui-kits.md](../open-source-ui-kits.md) (other kits).

## 1. Identity, Licensing & Core Platform Rules

| Layer | Package / Repo | License | Verified Release (Dec 2026) | Official Entry |
|---|---|---|---|---|
| **Web Awesome Core** (81 `<wa-*>` components, 3 themes, 3 palettes, `utilities.css`, `native.css`) | `@awesome.me/webawesome` (`shoelace-style/webawesome`, branch `next`) | **MIT** | **`3.16.0`** (published `2026-12-09`) | `https://webawesome.com/docs/` · `https://webawesome.com/llms.txt` |
| **Web Awesome Pro** (18 extra `<wa-*>` components, 8 themes, 6+ palettes, Theme Builder, Figma kit, Pattern Library, hosted CDN) | `@awesome.me/webawesome-pro` *(official `SKILL.md` also lists `@web.awesome.me/webawesome-pro` — verify workspace scope before installing)* | **Commercial** (separate from MIT Core) | Workspace-gated | `https://webawesome.com/purchase` · `https://webawesome.com/license/pro` |
| **Shoelace 2** *(predecessor — **SUNSET**)* | `@shoelace-style/shoelace` (`shoelace-style/shoelace`) | MIT | `2.20.1` (`2025-03-11`, final release) | **Do not start new projects on Shoelace.** Migrate via `https://webawesome.com/docs/resources/migrating-from-shoelace` |

**Runtime & package facts (`packages/webawesome/package.json` @ `3.16.0`):**
- Built on **Lit** (`lit: ^3.2.1`), `@floating-ui/dom: ^1.6.13`, `@lit-labs/ssr: ^4.1.0`, `@lit/react: ^1.0.8`, `@shoelace-style/localize: ^3.2.3`, `node >= 14.17.0`. ESM (`"type": "module"`).
- **Default icons:** **Font Awesome Free** (not Bootstrap Icons like Shoelace). `<wa-icon name="...">` takes Font Awesome Free icon names. Font Awesome Pro/Pro+ requires a kit code (`data-fa-kit-code` or `setKitCode()`).
- **Official agent skills shipped inside the npm package:**
  ```bash
  npx skills add ./node_modules/@awesome.me/webawesome/dist/skills/webawesome
  npx skills add ./node_modules/@awesome.me/webawesome/dist/skills/webawesome-design
  ```
- **API status badges:** `Stable` (breaking changes only in majors) vs `Experimental` (can change in any minor). 12 of the 81 Free Core components are `Experimental` (marked below).
- **Global facts that break output when guessed:**
  - **Form controls** use native `ElementInternals` (`FormData`, `checkValidity()`, `reportValidity()`, `form.reset()`). Native events have **no prefix** (`input`, `change`, `focus`, `blur`); custom events use `wa-` (`wa-show`, `wa-after-hide`, `wa-clear`, `wa-invalid`, `wa-select`).
  - **Sizes** are `xs`, `s`, `m` (default), `l`, `xl`. Long-form `small` / `medium` / `large` were deprecated in `3.6`.
  - **Variants** are `neutral` (default), `brand`, `success`, `warning`, `danger`. There is **no `primary`**.
  - **Boolean UI switches:** `with-*` adds optional UI (`with-clear`, `with-caret`, `with-remove`); `without-*` removes defaults (`without-arrow`, `without-header`). SSR slot hints (`with-label`, `with-hint`, `with-start`, `with-end`, `with-footer`, `with-icon`) reserve shadow slots pre-hydration.
  - **Never self-close custom elements in HTML:** write `<wa-input></wa-input>`, never `<wa-input />` (HTML parser swallows subsequent siblings).
  - **`<wa-button>` defaults to `type="button"`**, not `"submit"`. Always pass `type="submit"` on form submit buttons.
  - **Cascade layers** (`src/styles/layers.css`, weakest → strongest): `wa-native`, `wa-base`, `wa-utilities`, `wa-color-palette`, `wa-color-variant`, `wa-theme`, `wa-theme-dimension`, `wa-theme-overrides`. Unlayered app CSS overrides global WA styles without `!important`; shadow DOM internals still require `--wa-*` tokens or `::part()`.
  - **`::part(base)` is deprecated** in favor of component-named parts (`::part(button)`, `::part(dialog)`, `::part(input-wrapper)`). Existing `base` selectors still resolve until the next major, but never emit `::part(base)` in new code.
- **Predecessor status:** `shoelace-style/shoelace` accepts no new development, issues, or PRs; `juas.dev` (Dec 2026) notes the repo was archived on `2026-05-14`.

---

## 2. Quick Setup & De-Defaulting Tutorial

### 2.1 Choose Loading Mode: CDN Autoloader vs Sandbox vs npm Cherry-Pick

| Mode | When to Use | Assets / Base Path |
|---|---|---|
| **CDN Autoloader** (`ka-f.webawesome.com`) | Prototypes, static HTML, MPAs without a bundler | Auto-detected from `webawesome.loader.js` URL |
| **CSP-Sandbox CDN** (jsDelivr `dist-cdn`) | Sandboxed previews blocking `ka-f.webawesome.com` (e.g. Claude.ai artifacts) | Must use `dist-cdn` (not `dist`) **and** call `setIconPath(...)` to avoid blocked FA CDN |
| **npm Cherry-Pick** (`@awesome.me/webawesome/dist/*`) | Vite/Webpack/Rollup/framework production apps (smallest bundle) | Must set `data-webawesome` or `setBasePath()` for assets; do **not** barrel-import `dist/react` |
| **Self-Hosted** (`npm pack @awesome.me/webawesome`) | Air-gapped / strict CSP | Serve `dist-cdn/` without bundler or `dist/` with bundler; set `setBasePath()` |

**Option A — CDN Autoloader (`<head>`):**
```html
<!-- All-in-one CSS: pulls theme (default), utilities.css, and native.css -->
<link rel="stylesheet" href="https://ka-f.webawesome.com/webawesome@3.16.0/styles/webawesome.css" />
<!-- Or split stylesheets explicitly (drop native.css if you bring your own reset):
<link rel="stylesheet" href="https://ka-f.webawesome.com/webawesome@3.16.0/styles/themes/default.css" />
<link rel="stylesheet" href="https://ka-f.webawesome.com/webawesome@3.16.0/styles/utilities.css" />
<link rel="stylesheet" href="https://ka-f.webawesome.com/webawesome@3.16.0/styles/native.css" />
-->
<script type="module" src="https://ka-f.webawesome.com/webawesome@3.16.0/webawesome.loader.js"></script>
<!-- Optional: preload dynamically inserted components so autoloader skips a round-trip -->
<div data-wa-preload="dialog drawer callout"></div>
```

**Option B — CSP-Restricted Sandboxes (jsDelivr `dist-cdn`, Free Core only):**
```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@awesome.me/webawesome@3.16.0/dist-cdn/styles/webawesome.css" />
<script type="module" src="https://cdn.jsdelivr.net/npm/@awesome.me/webawesome@3.16.0/dist-cdn/webawesome.loader.js"></script>
<script type="module">
  import { setIconPath } from 'https://cdn.jsdelivr.net/npm/@awesome.me/webawesome@3.16.0/dist-cdn/webawesome.loader.js';
  // Default icons hit Font Awesome CDN; redirect to Font Awesome Free SVGs on jsDelivr.
  setIconPath('https://cdn.jsdelivr.net/npm/@fortawesome/fontawesome-free@7/svgs');
</script>
```

**Option C — npm Cherry-Pick (Vite / bundler):**
```ts
import '@awesome.me/webawesome/dist/styles/webawesome.css'; // or themes/default.css + utilities.css (+ native.css)
import { setBasePath, allDefined } from '@awesome.me/webawesome/dist/webawesome.js';
import '@awesome.me/webawesome/dist/components/button/button.js';
import '@awesome.me/webawesome/dist/components/input/input.js';

setBasePath('/assets/webawesome'); // or <html data-webawesome="/assets/webawesome"> (replaced data-shoelace)
// Wait before reading upgraded properties or calling component methods on initial load:
await allDefined({ timeout: 2000 }); // or await customElements.whenDefined('wa-button');
// Lit batches property -> attribute updates:
// el.checked = true; await el.updateComplete; el.hasAttribute('checked'); // true
```

**Editor completions:** VS Code `"html.customData": ["./node_modules/@awesome.me/webawesome/dist/vscode.html-custom-data.json"]`; JetBrains `"web-types": "./node_modules/@awesome.me/webawesome/dist/web-types.json"`.

**Optional `native.css` plain-HTML layer:** Themes native `<button>`, `<input>`, `<table>` (including `table.wa-tabular-nums`, `table.wa-zebra-rows`, `table.wa-hover-rows`), `<details>`, `<dialog>`, `<h1>`–`<h6>`, `<ul>`/`<ol>`, `<blockquote>`, `<kbd>`, `<code>`/`<pre>`, and `<a>` using `--wa-*` tokens inside `@layer wa-native`. Omit `native.css` when pairing with Tailwind Preflight or another reset.

### 2.2 FOUCE Prevention (`wa-cloak`)

`src/styles/utilities/fouce.css` defines an opt-in CSS cloak (2 s failsafe prevents permanently blank pages on slow/failed networks):
```css
@layer wa-utilities {
  .wa-cloak:has(:not(:defined)) {
    animation: 2s step-end wa-fouce-cloak;
  }
}
```
- Apply `class="wa-cloak"` to `<html>` (or a narrower wrapper container) when using the autoloader.
- **Hotwire Turbo:** call `import { preventTurboFouce } from '@awesome.me/webawesome/dist/webawesome.js'; preventTurboFouce();`.
- **Gotcha (Issue `#2899`, Sep 2026):** `wa-cloak` on `<html>` + autoloader + cross-document View Transitions can flash a blank white frame between pages because the destination is revealed while still cloaked. Use render-blocking cherry-pick imports on view-transitioned MPAs, or scope `wa-cloak` below the shell chrome.

### 2.3 Themes, Palettes & Light/Dark Mode

| Tier | Themes (`.wa-theme-*`) | Palettes (`.wa-palette-*`) |
|---|---|---|
| **Free (MIT)** | `default`, `awesome`, `shoelace` | `default`, `bright`, `shoelace` |
| **Pro (Commercial)** | `active`, `brutalist`, `glossy`, `matter`, `mellow`, `playful`, `premium`, `tailspin` | `rudimentary`, `elegant`, `mild`, `natural`, `anodized`, `vogue` *(plus Theme Builder)* |

- Always put explicit scheme, theme, and palette classes on `<html>`:
  ```html
  <html lang="en" class="wa-theme-default wa-palette-default wa-brand-cyan wa-light wa-cloak">
  ```
- **Color scheme classes:** `.wa-light` (light), `.wa-dark` (dark), `.wa-invert` (flips scheme for a section). **Never add `wa-invert`, `wa-light`, or `wa-dark` directly onto a single component** — they reset variant tokens and override that component's own `variant`.
- **Multi-variant scoping:** If you override `wa-brand-{hue}` on a subsection, also repeat `wa-theme-*` on that element so the theme re-binds its variant tokens.
- **Available hues for `wa-{variant}-{hue}`:** `red`, `orange`, `yellow`, `green`, `cyan`, `blue`, `indigo`, `purple`, `pink`, `gray` for any of `brand`, `neutral`, `success`, `warning`, `danger`.
- **OS preference sync (WA does not auto-detect `prefers-color-scheme`):**
  ```js
  const applyScheme = (dark) => document.documentElement.classList.toggle('wa-dark', dark);
  const saved = localStorage.getItem('wa-color-scheme');
  applyScheme(saved !== null ? saved === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches);
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => {
    if (localStorage.getItem('wa-color-scheme') === null) applyScheme(e.matches);
  });
  ```

### 2.4 De-Defaulting + SC 1.4.11 Contrast & Motion Fixes

**Verified WCAG 2.1/2.2 contrast audit on `default.css` + `palettes/default.css` (`3.16.0`):**

| Default Token Pair | Resolved Hex | Contrast | Verdict |
|---|---|---|---|
| Light `--wa-form-control-border-color` (`neutral-60`) vs `surface-default` (`white`) | `#9194a2` / `#ffffff` | **`3.02:1`** | Borderline SC 1.4.11 |
| Light `--wa-form-control-border-color` (`neutral-60`) vs `surface-lowered` (`gray-95`) | `#9194a2` / `#f1f2f3` | **`2.69:1`** | **FAILS SC 1.4.11 (<3:1)** |
| Dark `--wa-form-control-border-color` (`neutral-40`) vs `surface-default` (`gray-05`) | `#545868` / `#101219` | **`2.65:1`** | **FAILS SC 1.4.11 (<3:1)** |
| Dark `--wa-form-control-border-color` (`neutral-40`) vs `surface-raised` (`gray-10`) | `#545868` / `#1b1d26` | **`2.38:1`** | **FAILS SC 1.4.11 (<3:1)** |
| Dark `--wa-form-control-placeholder-color` (`gray-50`) vs `surface-default` / `raised` | `#717584` / `#101219`, `#1b1d26` | **`4.08:1` / `3.66:1`** | **FAILS SC 1.4.3 (<4.5:1)** |
| Light `--wa-color-focus` (`blue-60`) vs `white` | `#3e96ff` / `#ffffff` | **`3.00:1`** | Borderline |

Put all overrides in one theme stylesheet (unlayered, so it wins cleanly over `@layer wa-theme`):

```css
/* theme.css — unlayered overrides beat @layer wa-theme without !important */
:where(:root),
.wa-light,
.wa-dark,
.wa-invert {
  /* De-default typography, radius, and spacing scales (avoid stock blue/purple slop) */
  --wa-font-family-body: 'IBM Plex Sans', ui-sans-serif, system-ui, sans-serif;
  --wa-font-family-heading: 'Space Grotesk', var(--wa-font-family-body);
  --wa-font-family-code: 'IBM Plex Mono', ui-monospace, monospace;
  --wa-border-radius-scale: 0.5; /* crisper 3px controls, 6px panels */
  --wa-space-scale: 1;
}

/* Light scheme: deep teal brand (#0f766e on white = 5.47:1) + >=4:1 control borders */
:where(:root),
.wa-light,
.wa-dark .wa-invert {
  --wa-color-brand-fill-loud: #0f766e;    /* 5.47:1 vs white */
  --wa-color-brand-fill-normal: #ccfbf1;
  --wa-color-brand-fill-quiet: #f0fdfa;
  --wa-color-brand-border-loud: #0d9488;
  --wa-color-brand-on-loud: #ffffff;
  --wa-color-brand-on-normal: #115e59;
  --wa-color-brand-on-quiet: #115e59;
  --wa-color-text-link: #115e59;          /* 7.58:1 vs white */
  --wa-color-focus: #0f766e;              /* 5.47:1 vs white */
  --wa-form-control-border-color: var(--wa-color-neutral-50); /* 4.59:1 white, 4.09:1 lowered */
}

/* Dark scheme: fix SC 1.4.11 borders & SC 1.4.3 placeholder contrast */
.wa-dark,
.wa-invert {
  --wa-color-brand-fill-loud: #0f766e;    /* 5.47:1 vs white label */
  --wa-color-brand-on-loud: #ffffff;
  --wa-color-text-link: #2dd4bf;          /* 10.05:1 vs #101219 */
  --wa-color-focus: #2dd4bf;
  --wa-form-control-border-color: var(--wa-color-neutral-50);      /* 4.08:1 default, 3.66:1 raised */
  --wa-form-control-placeholder-color: var(--wa-color-neutral-60); /* 6.20:1 default, 5.57:1 raised */
}

/* Keep figures aligned in KPIs, timers, invoices, and tables */
.tabular-nums { font-variant-numeric: tabular-nums; }

/* Respect reduced motion on custom rules and tokens (v3.16 also respects it in overlay components) */
@media (prefers-reduced-motion: reduce) {
  :where(:root), .wa-light, .wa-dark, .wa-invert {
    --wa-transition-fast: 0ms;
    --wa-transition-normal: 0ms;
    --wa-transition-slow: 0ms;
  }
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

**Built-in CSS layout & companion utilities (`utilities.css`):**
`wa-stack` (vertical), `wa-cluster` (wrapping inline), `wa-grid` (`--min-column-size`, default `20ch`, span with `wa-span-grid`), `wa-flank` (`wa-flank:end`, `--flank-size`), `wa-split` (`wa-split:column`), `wa-frame` (`:square`, `:landscape`, `:portrait`), `wa-gap-3xs`..`wa-gap-5xl`, `wa-align-items-*`, `wa-justify-content-*`, `wa-text-start`/`-center`/`-end`/`-balance`/`-pretty`, `wa-color-text-normal`/`-quiet`/`-link`, `wa-heading-*`, `wa-body-*`, `wa-caption-*`, `wa-longform-*`, `wa-visually-hidden`. Scale tokens: `--wa-space-3xs` (`2px`) → `--wa-space-5xl` (`80px`), `--wa-font-size-3xs` (`10px`) → `--wa-font-size-5xl` (`66px`), `--wa-border-radius-s`/`m`/`l`/`pill`/`circle`/`square`, `--wa-shadow-s`/`m`/`l`.

### 2.5 Shoelace 2 (`sl-*`) → Web Awesome 3 (`wa-*`) Migration Map

| Area | Shoelace 2 | Web Awesome 3 |
|---|---|---|
| Package | `@shoelace-style/shoelace` | `@awesome.me/webawesome` |
| Tags / Vars / Events / TS | `<sl-*>`, `--sl-*`, `'sl-*'`, `Sl*Event` | `<wa-*>`, `--wa-*`, `'wa-*'` *(native events unprefixed!)*, `Wa*Event` |
| Theme / Dark classes | `sl-theme-light` / `sl-theme-dark` | `wa-theme-shoelace` (soft landing) + `wa-light` / `wa-dark` |
| Variants / Base path | `variant="primary"` / `data-shoelace` | `variant="brand"` / `data-webawesome` (`setBasePath` from `dist/webawesome.js`) |
| Renamed elements | `<sl-alert>` · `<sl-range>` · `<sl-image-comparer>` · `<sl-menu>`+`<sl-menu-item>` | `<wa-callout>` (inline) / `<wa-toast>` (toast) · `<wa-slider>` · `<wa-comparison>` · `<wa-dropdown>`+`<wa-dropdown-item>` |
| Removed elements | `<sl-icon-button>` · `<sl-menu-label>` · `<sl-radio-button>` · `<sl-visually-hidden>` | `<wa-button>` + 1 `<wa-icon>` · `<wa-divider>` + heading · `<wa-radio appearance="button">` · `.wa-visually-hidden` |
| Moved to **Pro** | Third-party add-ons / combos / charts | `<wa-combobox>`, `<wa-file-input>`, `<wa-chart>` + 8 subclasses, `<wa-sparkline>`, `<wa-data-grid>`, `<wa-date-input>`, `<wa-date-picker>`, `<wa-rich-text-editor>`, `<wa-video>`, `<wa-video-playlist>` |
| Slots & attrs | `slot="prefix"/"suffix"`, `help-text`, `clearable`, `outline`, `filled`, `circle`, `caret`, `removable`, `noHeader` | `slot="start"/"end"`, `hint`, `with-clear`, `appearance="outlined"/"filled"/"plain"`, auto icon-button (+ `pill`), `with-caret`, `with-remove`, `without-header` |
| Events (**silent break!**) | `sl-input`/`sl-change`/`sl-focus`/`sl-blur` · `sl-clear` · `sl-request-close` · `sl-initial-focus` | Native `input`/`change`/`focus`/`blur` · `input` (or `wa-clear`) · cancellable `wa-hide` (`event.detail.source`) · `wa-initial-focus` |
| Key tokens | `--sl-color-primary-*`, `--sl-spacing-*`, `--sl-input-*`, `--sl-font-mono`/`sans`/`serif`, `--sl-z-index-*`, scale `50`..`950` | `--wa-color-brand-*`, `--wa-space-*`, `--wa-form-control-*`, `--wa-font-family-code`/`body`/`longform`, cascade layers, scale **`95`..`05` (inverted!)** |

---

## 3. Complete Component Catalog (99 Total: 81 Free MIT + 18 Pro)

All **Free MIT Core** imports: `import '@awesome.me/webawesome/dist/components/<name>/<name>.js';` (React 18 wrapper: `import Wa<Name> from '@awesome.me/webawesome/dist/react/<name>/index.js';`). `Exp` = `Experimental` API status; unmarked = `Stable`.

### 3.1 Actions (5 Free MIT)

| Tag | Key Attrs / Props | Slots | Events (`native` / `wa-*`) & Methods | Key `::part()` | `sl-*` Note | Not for X: use Y |
|---|---|---|---|---|---|---|
| `<wa-button>` | `variant`, `appearance` (`accent`/`filled`/`filled-outlined`/`outlined`/`plain`), `size`, `type` (def `'button'`), `pill`, `loading`, `disabled`, `with-caret`, `with-start`/`with-end`, `href`/`target`/`rel`/`download`, `form*`, `name`/`value` | `(default)`, `start`, `end` | `blur`, `focus` / `wa-invalid` · `click()`, `focus()`, `blur()`, `setCustomValidity()` | `button`, `start`, `label`, `end`, `caret`, `spinner` *(not `base`)* | Replaces `sl-icon-button`, `outline`, `circle`, `variant="text"` | Not for pure nav links when plain styled link suffices: use `<a href>` (or `<wa-button href>`) |
| `<wa-button-group>` | `label`, `orientation` | `(default)` | — | `button-group` | `sl-button-group` | Not for page/pane navigation: use `<wa-tab-group>` |
| `<wa-copy-button>` | `value`, `from`, `disabled`, `copy-label`, `success-label`, `error-label`, `feedback-duration`, `tooltip-placement`, `tooltip` | `(default)`, `copy-icon`, `success-icon`, `error-icon` | `wa-copy`, `wa-error` | `copy-button`, `button`, `copy-icon`, `success-icon`, `error-icon`, `feedback` | `sl-copy-button` | Not for general actions: use `<wa-button>` |
| `<wa-dropdown>` | `open`, `size`, `placement`, `distance`, `skidding` | `(default)`, `trigger` | `wa-show`, `wa-after-show`, `wa-hide`, `wa-after-hide`, `wa-select` (`event.detail.item`) | `menu` | Absorbs `sl-menu` (gone) | Not for picking form values: use `<wa-select>` (or Pro `<wa-combobox>`) |
| `<wa-dropdown-item>` | `variant`, `value`, `type` (`normal`/`checkbox`), `checked`, `disabled`, `submenuOpen`, `href`/`target`/`rel`/`download` | `(default)`, `icon`, `details`, `submenu` | `blur`, `focus` · `openSubmenu()`, `closeSubmenu()` | `checkmark`, `icon`, `label`, `details`, `submenu-icon`, `submenu` | Was `sl-menu-item` | Not for `<wa-select>` options: use `<wa-option>` |

### 3.2 Feedback (10 Free MIT)

| Tag | Key Attrs / Props | Slots | Events (`native` / `wa-*`) & Methods | Key `::part()` | `sl-*` Note | Not for X: use Y |
|---|---|---|---|---|---|---|
| `<wa-badge>` | `variant`, `appearance`, `pill`, `attention` | `(default)`, `start`, `end` | — | `badge`, `start`, `end` | `sl-badge` | Not for interactive/removable chips: use `<wa-tag>` |
| `<wa-callout>` | `variant`, `appearance`, `size` | `(default)`, `icon` | — | `icon`, `message` | Replaces static `sl-alert` (no `open`/`closable`/`duration`) | Not for ephemeral corner alerts: use `<wa-toast>` |
| `<wa-progress-bar>` | `value`, `indeterminate`, `label` | `(default)` | — | `progress-bar`, `indicator`, `label` | `sl-progress-bar` | Not for unknown duration inline spinner: use `<wa-spinner>` |
| `<wa-progress-ring>` | `value`, `label` | `(default)` | — | `progress-ring`, `label`, `track`, `indicator` | `sl-progress-ring` | Not for wide upload/multi-step progress: use `<wa-progress-bar>` |
| `<wa-skeleton>` | `effect` | — | — | `indicator` | `sl-skeleton` | Not for unknown layout waits: use `<wa-spinner>` |
| `<wa-spinner>` | *(CSS vars `--track-width`, `--track-color`, `--indicator-color`, `--speed`)* | — | — | `spinner` | `sl-spinner` | Not for known `%` progress: use `<wa-progress-bar>` / `<wa-progress-ring>` |
| `<wa-tag>` | `variant`, `appearance`, `size`, `pill`, `with-remove` | `(default)` | `wa-remove` | `content`, `remove-button`, `remove-button__button` | `removable` → `with-remove` | Not for non-interactive status counts: use `<wa-badge>` |
| `<wa-toast>` | `placement` (`top-start`/`top-center`/`top-end`/`bottom-start`/`bottom-center`/`bottom-end`) | `(default)` | `create(message: string, options: ToastCreateOptions)` | `stack` | Replaces `sl-alert.toast()` | Not for open modals or critical errors: use inline `<wa-callout>` |
| `<wa-toast-item>` | `variant`, `size`, `duration`, `with-icon` | `(default)`, `icon` | `wa-show`, `wa-after-show`, `wa-hide`, `wa-after-hide` · `hide()` | `toast-item`, `accent`, `icon`, `content`, `close-button`, `progress-ring`, `close-icon` | New in WA 3 | Not for persistent inline errors: use `<wa-callout>` |
| `<wa-tooltip>` | `for`, `placement`, `disabled`, `distance`, `skidding`, `open`, `showDelay`, `hideDelay`, `trigger`, `without-arrow` | `(default)` | `wa-show`, `wa-after-show`, `wa-hide`, `wa-after-hide` · `show()`, `hide()` | `tooltip`, `tooltip__popup`, `tooltip__arrow`, `body` | `sl-tooltip` | Not for rich HTML, links, or critical errors: use `<wa-popover>` / inline hint |

### 3.3 Forms (17 Free MIT)

| Tag | Key Attrs / Props | Slots | Events (`native` / `wa-*`) & Methods | Key `::part()` | `sl-*` Note | Not for X: use Y |
|---|---|---|---|---|---|---|
| `<wa-checkbox>` | `name`, `value`, `checked`, `defaultChecked`, `indeterminate`, `disabled`, `required`, `size`, `hint`, `form` | `(default)`, `hint` | `input`, `change`, `focus`, `blur` / `wa-invalid` · `click()`, `focus()`, `blur()`, `setCustomValidity()` | `checkbox`, `control`, `checked-icon`, `indeterminate-icon`, `label`, `hint` | `help-text` → `hint` | Not for immediate-apply toggles: use `<wa-switch>` |
| `<wa-checkbox-group>` | `label`, `hint`, `orientation`, `size`, `required`, `with-label`, `with-hint` | `(default)`, `label`, `hint` | — | `form-control`, `form-control-label`, `form-control-input`, `hint` | New in WA 3 | Not for mutually exclusive choice: use `<wa-radio-group>` |
| `<wa-color-picker>` | `name`, `value`, `defaultValue`, `format`, `swatches`, `opacity`, `uppercase`, `without-format-toggle`, `open`, `placement`, `size`, `label`, `hint`, `disabled`, `required`, `with-label`, `with-hint`, `form` | `label`, `hint` | `input`, `change`, `focus`, `blur` / `wa-show`, `wa-after-show`, `wa-hide`, `wa-after-hide`, `wa-invalid` · `getHexString()`, `getFormattedValue()`, `show()`, `hide()`, `reportValidity()`, `setCustomValidity()` | `color-picker`, `trigger`, `grid`, `hue-slider`, `opacity-slider`, `preview`, `input`, `swatches`, `swatch`, `format-button`, `eyedropper-button` | `sl-color-picker` | Not for 2–5 fixed theme presets: use `<wa-radio-group>` |
| `<wa-input>` | `type`, `name`, `value`, `defaultValue`, `size`, `appearance`, `pill`, `label`, `hint`, `placeholder`, `with-clear`, `password-toggle`, `password-visible`, `without-spin-buttons`, `readonly`, `disabled`, `required`, `pattern`, `minlength`/`maxlength`, `min`/`max`/`step`, `autocomplete`, `inputmode`, `enterkeyhint`, `with-label`/`with-hint`, `form` | `label`, `start`, `end`, `clear-icon`, `show-password-icon`, `hide-password-icon`, `hint` | `input`, `change`, `focus`, `blur` / `wa-clear`, `wa-invalid` · `focus()`, `blur()`, `select()`, `setSelectionRange()`, `setRangeText()`, `showPicker()`, `stepUp()`, `stepDown()`, `setCustomValidity()` | `form-control-label`, `hint`, `input-wrapper`, `input`, `start`, `end`, `clear-button`, `password-toggle-button` | `prefix`/`suffix` → `start`/`end`, `clearable` → `with-clear`, `help-text` → `hint`, `filled` → `appearance="filled"` | Not for numeric steppers or multi-line text: use `<wa-number-input>` / `<wa-textarea>` |
| `<wa-known-date>` | `name`, `value`, `defaultValue`, `valueAsDate`, `min`, `max`, `locale`, `autocomplete`, `label`, `hint`, `size`, `appearance`, `pill`, `disabled`, `readonly`, `required`, `with-label`, `with-hint`, `form` | `label`, `hint` | `input`, `change`, `focus`, `blur` / `wa-invalid` · `focus()`, `blur()`, `setCustomValidity()` | `known-date`, `fieldset`, `legend`, `fields`, `field`, `field-day`, `field-month`, `field-year`, `field-label`, `field-input` | New in WA 3 | Not for scheduling/calendar pickers: use Pro `<wa-date-input>` / native `<input type="date">` |
| `<wa-number-input>` | `name`, `value`, `defaultValue`, `min`, `max`, `step`, `without-steppers`, `size`, `appearance`, `pill`, `label`, `hint`, `placeholder`, `readonly`, `disabled`, `required`, `autocomplete`, `inputmode`, `with-label`/`with-hint`, `form` | `label`, `start`, `end`, `increment-icon`, `decrement-icon`, `hint` | `beforeinput`, `input`, `change`, `focus`, `blur` / `wa-invalid` · `focus()`, `blur()`, `select()`, `stepUp()`, `stepDown()`, `setCustomValidity()` | `form-control-label`, `hint`, `number-input`, `input`, `start`, `end`, `stepper`, `stepper-increment`, `stepper-decrement` | New in WA 3 | Not for card numbers/ZIP/OTP codes: use `<wa-input inputmode="numeric">` / `<wa-otp-input>` |
| `<wa-option>` | `value`, `disabled`, `defaultSelected`, `label`, `defaultLabel` | `(default)`, `start`, `end` | — | `checked-icon`, `label`, `start`, `end` | `sl-option` | Not for action menus: use `<wa-dropdown-item>` |
| `<wa-otp-input>` | `name`, `value`, `defaultValue`, `length`, `effectiveLength`, `type`, `mask`, `with-mask`, `case`, `format`, `autosubmit`, `autofocus`, `autocomplete`, `size`, `appearance`, `label`, `hint`, `readonly`, `disabled`, `required`, `form` | `label`, `hint` | `input`, `change`, `focus`, `blur` / `wa-complete`, `wa-clear`, `wa-invalid` · `clear()`, `focus()`, `blur()`, `select()`, `setCustomValidity()` | `label`, `hint`, `segments`, `segment`, `segment-literal` | New in WA 3 | Not for passwords: use `<wa-input type="password">` |
| `<wa-radio>` | `value`, `appearance` (`button` replaces `sl-radio-button`), `size`, `disabled`, `name`, `form` | `(default)` | `focus`, `blur` · `setCustomValidity()` | `control`, `checked-icon`, `label` | Absorbs `sl-radio-button` | Not for multi-select: use `<wa-checkbox>` |
| `<wa-radio-group>` | `name`, `value`, `defaultValue`, `label`, `hint`, `orientation`, `size`, `disabled`, `required`, `with-label`, `with-hint`, `form` | `(default)`, `label`, `hint` | `input`, `change` / `wa-invalid` · `focus()`, `setCustomValidity()` | `form-control`, `form-control-label`, `form-control-input`, `hint` | `help-text` → `hint` | Not for >6–7 options: use `<wa-select>` (or Pro `<wa-combobox>` for >15) |
| `<wa-rating>` | `name`, `label`, `value`, `defaultValue`, `max`, `precision`, `readonly`, `disabled`, `required`, `getSymbol`, `size`, `form` | — | `change` / `wa-hover`, `wa-invalid` · `setCustomValidity()` | `rating` | `sl-rating` | Not for numeric quantities: use `<wa-number-input>` / `<wa-slider>` |
| `<wa-select>` | `name`, `value`, `size`, `placeholder`, `multiple`, `maxOptionsVisible`, `with-clear`, `open`, `placement`, `appearance`, `pill`, `label`, `hint`, `with-label`/`with-hint`, `disabled`, `required`, `getTag`, `form` | `(default)`, `label`, `start`, `end`, `clear-icon`, `expand-icon`, `hint` | `input`, `change`, `focus`, `blur` / `wa-clear`, `wa-show`, `wa-after-show`, `wa-hide`, `wa-after-hide`, `wa-invalid` · `show()`, `hide()`, `focus()`, `blur()`, `setCustomValidity()` | `form-control`, `combobox`, `display-input`, `listbox`, `tags`, `tag`, `tag__content`, `tag__remove-button`, `clear-button`, `expand-icon`, `start`, `end`, `hint` | `help-text` → `hint`, `clearable` → `with-clear` | Not for 2–5 options (`<wa-radio-group>`), >15 searchable (Pro `<wa-combobox>` / `<input list>`), or actions (`<wa-dropdown>`) |
| `<wa-slider>` | `name`, `value`, `range`, `isRange`, `min-value`, `max-value`, `min`, `max`, `step`, `orientation`, `indicator-offset`, `with-markers`, `with-tooltip`, `tooltip-placement`, `tooltip-distance`, `valueFormatter`, `label`, `hint`, `size`, `disabled`, `readonly`, `autofocus`, `with-label`/`with-hint`, `form` | `label`, `hint`, `reference` | `input`, `change`, `focus`, `blur` / `wa-invalid` · `focus()`, `blur()`, `stepUp()`, `stepDown()`, `setCustomValidity()` | `label`, `hint`, `slider`, `track`, `indicator`, `markers`, `marker`, `references`, `thumb`, `thumb-min`, `thumb-max`, `tooltip` | Was `sl-range` | Not when exact typed value is primary: pair with `<wa-number-input>` |
| `<wa-switch>` | `name`, `value`, `checked`, `defaultChecked`, `size`, `disabled`, `required`, `hint`, `with-hint`, `form` | `(default)`, `hint` | `input`, `change`, `focus`, `blur` / `wa-invalid` · `click()`, `focus()`, `blur()`, `setCustomValidity()` | `switch`, `control`, `thumb`, `label`, `hint` | `help-text` → `hint` | Not for deferred form saves: use `<wa-checkbox>` |
| `<wa-tag-input>` *(Exp)* | `name`, `value`, `defaultValue`, `inputValue`, `delimiter`, `maxTags`, `minTags`, `allowDuplicates`, `with-clear`, `placeholder`, `label`, `hint`, `size`, `appearance`, `pill`, `readonly`, `disabled`, `required`, `with-label`/`with-hint`, `form` | `label`, `start`, `end`, `clear-icon`, `hint` | `input`, `change`, `focus`, `blur` / `wa-create`, `wa-clear`, `wa-invalid` · `focus()`, `blur()`, `setCustomValidity()` | `form-control-label`, `tag-input`, `tags`, `tag`, `input`, `clear-button`, `start`, `end`, `hint` | New in WA 3 | Not for picking from predefined enum: use `<wa-select multiple>` |
| `<wa-textarea>` | `name`, `value`, `defaultValue`, `rows`, `resize`, `with-count`, `size`, `appearance`, `label`, `hint`, `placeholder`, `disabled`, `readonly`, `required`, `minlength`/`maxlength`, `autocomplete`, `with-label`/`with-hint`, `form` | `label`, `hint` | `input`, `change`, `focus`, `blur` / `wa-invalid` · `focus()`, `blur()`, `select()`, `scrollPosition()`, `setSelectionRange()`, `setRangeText()`, `setCustomValidity()` | `form-control-label`, `hint`, `textarea-wrapper`, `textarea`, `textarea-adjuster`, `count` | `help-text` → `hint` | Not for single-line text (`<wa-input>`) or WYSIWYG HTML (Pro `<wa-rich-text-editor>`) |
| `<wa-time-input>` | `name`, `value`, `defaultValue`, `valueAsDate`, `valueAsNumber`, `min`, `max`, `step`, `hourFormat`, `with-clear`, `with-now`, `open`, `placement`, `distance`, `size`, `appearance`, `pill`, `label`, `hint`, `autocomplete`, `disabled`, `readonly`, `required`, `with-label`/`with-hint`, `form` | `label`, `hint`, `start`, `end`, `clear-icon`, `expand-icon`, `footer` | `input`, `change`, `focus`, `blur` / `wa-clear`, `wa-show`, `wa-after-show`, `wa-hide`, `wa-after-hide`, `wa-invalid` · `focus()`, `blur()`, `show()`, `hide()`, `setCustomValidity()` | `time-input`, `input-wrapper`, `input`, `segment`, `segment-literal`, `popup`, `columns`, `column`, `column-item`, `column-item-selected`, `now-button` | New in WA 3 | Not for calendar dates: use `<wa-known-date>` or Pro `<wa-date-input>` |

### 3.4 Helpers (15 Free MIT)

| Tag | Key Attrs / Props | Slots | Events (`wa-*`) & Methods | Key `::part()` | `sl-*` Note | Not for X: use Y |
|---|---|---|---|---|---|---|
| `<wa-ambiance>` *(Exp)* | `recolor`, `palette`, `accent`, `lightest`, `darkest` | `(default)` | `wa-load`, `wa-error` | — *(sets `--ambiance-*` & `--ambiance-on-*`)* | New in WA 3 | Not for app-wide branding: use `.wa-brand-*` / theme CSS |
| `<wa-animation>` | `name`, `play`, `delay`, `direction`, `duration`, `endDelay`, `fill`, `iterations`, `iterationStart`, `keyframes`, `playbackRate`, `currentTime` | `(default)` | `wa-start`, `wa-finish`, `wa-cancel` · `cancel()`, `finish()` | — | `sl-animation` | Not for ignoring `prefers-reduced-motion`: gate `play` on motion media query |
| `<wa-counter>` *(Exp)* | `date`, `duration`, `direction`, `label`, `largestUnit`, `smallestUnit`, `format`, `without-labels`, `delimiter`, `paused`, `valueFormatter` | `years`, `months`, `days`, `hours`, `minutes`, `seconds`, `finished` | `wa-finish` | `unit`, `value`, `label`, `delimiter` | New in WA 3 | Not for static relative timestamps: use `<wa-relative-time>` |
| `<wa-format-bytes>` | `value`, `unit`, `display` | — | — | — | `sl-format-bytes` | Not for general currencies/percents: use `<wa-format-number>` |
| `<wa-format-date>` | `date`, `weekday`, `era`, `year`, `month`, `day`, `hour`, `minute`, `second`, `timeZoneName`, `timeZone`, `hourFormat` | — | — | — | `sl-format-date` | Not for live "3h ago" strings: use `<wa-relative-time>` |
| `<wa-format-number>` | `value`, `type`, `without-grouping`, `currency`, `currencyDisplay`, `minimumIntegerDigits`, `minimumFractionDigits`, `maximumFractionDigits`, `minimumSignificantDigits`, `maximumSignificantDigits` | — | — | — | `sl-format-number` | Always pair with `tabular-nums` in tables/KPIs |
| `<wa-include>` | `src`, `mode`, `allow-scripts`, `without-fragment` | — | `wa-load`, `wa-include-error` | — | `sl-include` | Not for untrusted third-party HTML: sanitize server-side; never enable `allow-scripts` casually |
| `<wa-intersection-observer>` | `root`, `rootMargin`, `threshold`, `intersectClass`, `once`, `disabled` | `(default)` | `wa-intersect` | — | New in WA 3 | Not for JS-only observers where native `IntersectionObserver` is simpler |
| `<wa-mutation-observer>` | `attr`, `attr-old-value`, `char-data`, `char-data-old-value`, `child-list`, `disabled` | `(default)` | `wa-mutation` | — | `sl-mutation-observer` | — |
| `<wa-number-ticker>` *(Exp)* | `value`, `start-value`, `duration`, `delay`, `easing`, `eager`, `type`, `without-grouping`, `currency`, `currency-display`, `*Digits`, `valueFormatter` | — | `wa-finish` · `restart()` | — | New in WA 3 | Not for dense tables/rapid updates: use `<wa-format-number>` (honor reduced motion) |
| `<wa-popover>` | `for`, `anchor`, `placement`, `open`, `distance`, `skidding`, `without-arrow` | `(default)` | `wa-show`, `wa-after-show`, `wa-hide`, `wa-after-hide` · `show()`, `hide()` | `dialog`, `body`, `popup`, `popup__popup`, `popup__arrow` | New in WA 3 | Not for short hover hints (`<wa-tooltip>`) or command menus (`<wa-dropdown>`) |
| `<wa-popup>` | `popup`, `anchor`, `active`, `placement`, `boundary`, `distance`, `skidding`, `arrow`, `arrow-placement`, `arrow-padding`, `flip`, `shift`, `auto-size`, `sync`, `hover-bridge` | `(default)`, `anchor` | `wa-reposition` · `reposition()` | `arrow`, `popup`, `hover-bridge` | `sl-popup` | Low-level Floating UI primitive; prefer `<wa-popover>` / `<wa-tooltip>` / `<wa-dropdown>` |
| `<wa-random-content>` | `items`, `mode`, `autoplay`, `autoplay-interval`, `animation` | `(default)` | `wa-content-change` · `randomize()` | — | New in WA 3 | Not for critical UI or A/B tests |
| `<wa-relative-time>` | `date`, `format`, `numeric`, `sync` | — | — | — | `sl-relative-time` | Not for exact audit timestamps alone: pair with `<wa-format-date>` |
| `<wa-resize-observer>` | `disabled` | `(default)` | `wa-resize` | — | `sl-resize-observer` | Not for responsive styling: use CSS `@container` queries first |

### 3.5 Layout (12 Free MIT)

| Tag | Key Attrs / Props | Slots | Events (`wa-*`) & Methods | Key `::part()` | `sl-*` Note | Not for X: use Y |
|---|---|---|---|---|---|---|
| `<wa-accordion>` | `mode`, `iconPlacement`, `headingLevel`, `appearance` | `(default)` | `wa-expand`, `wa-after-expand`, `wa-collapse`, `wa-after-collapse` · `expandAll()`, `collapseAll()` | — | New in WA 3 | Not for a single disclosure: use `<wa-details>` |
| `<wa-accordion-item>` | `label`, `expanded`, `disabled` | `(default)`, `label`, `icon` | `expand()`, `collapse()`, `toggle()`, `focus()` | `accordion-item`, `heading`, `button`, `label`, `icon`, `panel`, `content` | New in WA 3 | Must live inside `<wa-accordion>` |
| `<wa-card>` | `appearance`, `orientation`, `with-header`, `with-media`, `with-footer`, `with-header-actions`, `with-footer-actions` | `(default)`, `header`, `footer`, `media`, `actions`, `header-actions`, `footer-actions` | — | `media`, `header`, `body`, `footer`, `actions` *(host styling documented)* | `sl-card` | Never nest `<wa-card>` inside `<wa-card>`: flatten with `<wa-divider>` or `<dl>` |
| `<wa-details>` | `open`, `summary`, `name`, `disabled`, `appearance`, `iconPlacement` | `(default)`, `summary`, `expand-icon`, `collapse-icon` | `wa-show`, `wa-after-show`, `wa-hide`, `wa-after-hide` · `show()`, `hide()` | `details`, `header`, `summary`, `icon`, `content` | `sl-details` | Not for 3+ stacked FAQs: use `<wa-accordion>` |
| `<wa-dialog>` | `open`, `label`, `without-header`, `light-dismiss`, `with-footer`, `with-label` | `(default)`, `label`, `header-actions`, `footer` | `wa-show`, `wa-after-show`, `wa-hide` *(cancellable; `event.detail.source`)*, `wa-after-hide` | `dialog`, `header`, `header-actions`, `title`, `close-button`, `close-button__button`, `body`, `footer` | `noHeader` → `without-header`, `sl-request-close` → `wa-hide` | Not for filters/nav drawers (`<wa-drawer>`) or max >1 stacked modal |
| `<wa-divider>` | `orientation`, `with-label`, `label-placement` | `(default)` | — | `label` | `sl-divider` | Not for layout spacing: use `wa-gap-*` |
| `<wa-drawer>` | `open`, `label`, `placement` (`start`/`end`/`top`/`bottom`), `without-header`, `light-dismiss`, `with-footer`, `with-label` | `(default)`, `label`, `header-actions`, `footer` | `wa-show`, `wa-after-show`, `wa-hide` *(cancellable; `event.detail.source`)*, `wa-after-hide` | `dialog`, `header`, `header-actions`, `title`, `close-button`, `close-button__button`, `body`, `footer` | `sl-request-close` → `wa-hide` | Not for persistent desktop sidebars: use `<wa-page>` `slot="navigation"` or `slot="aside"` |
| `<wa-page>` | `view` (`desktop`/`mobile`), `nonce`, `navOpen`, `mobileBreakpoint`, `disableSticky`, `navigationPlacement`, `disableNavigationToggle` | `(default)` *(NOT `slot="main"`!)*, `banner`, `header`, `subheader`, `menu`, `navigation` *(NOT `slot="nav"`!)*, `navigation-header`, `navigation-footer`, `navigation-toggle`, `navigation-toggle-icon`, `main-header`, `main-footer`, `aside`, `skip-to-content`, `footer` | `showNavigation()`, `hideNavigation()`, `toggleNavigation()` | `page`, `banner`, `header`, `subheader`, `body`, `menu`, `navigation`, `navigation-desktop`, `drawer`, `main`, `main-header`, `main-content`, `main-footer`, `aside`, `skip-to-content`, `footer` | New in WA 3 | Not for in-page cards/sections/embeds: use `wa-stack`/`wa-grid`/`wa-cluster` |
| `<wa-scroller>` | `orientation`, `without-scrollbar`, `without-shadow` | `(default)` | — | `content`, `start-shadow`, `end-shadow` | New in WA 3 | Not for hiding clipped mobile layouts: fix reflow at `320px` first |
| `<wa-split-panel>` | `position`, `position-in-pixels`, `orientation`, `disabled`, `primary`, `snap`, `snap-threshold` | `start`, `end`, `divider` | `wa-reposition` | `start`, `end`, `panel`, `divider` | `sl-split-panel` | Not for simple static columns: use `wa-grid` / `wa-flank` |
| `<wa-timeline>` *(Exp)* | `orientation`, `marker-placement`, `marker-alignment`, `label` | `(default)` | — | `timeline` | New in WA 3 | Not for numbered wizards: use `<wa-stepper>` |
| `<wa-timeline-item>` *(Exp)* | `variant`, `with-opposite`, `with-icon` | `(default)`, `opposite`, `icon` | — | `timeline-item`, `marker`, `connector`, `content`, `opposite` | New in WA 3 | Must live inside `<wa-timeline>` |

### 3.6 Media (12 Free MIT)

| Tag | Key Attrs / Props | Slots | Events (`native` / `wa-*`) & Methods | Key `::part()` | `sl-*` Note | Not for X: use Y |
|---|---|---|---|---|---|---|
| `<wa-animated-image>` | `src`, `alt`, `play` | `play-icon`, `pause-icon` | `wa-load`, `wa-error` | `control-box` | `sl-animated-image` | Not for full video playback: use native `<video controls>` or Pro `<wa-video>` |
| `<wa-avatar>` | `image`, `label`, `initials`, `loading`, `shape` | `icon` | `wa-error` | `icon`, `initials`, `image` | `sl-avatar` | Not for product photos: use `<img>` in `wa-frame` |
| `<wa-carousel>` *(Exp)* | `loop`, `navigation`, `pagination`, `autoplay`, `autoplayInterval`, `slidesPerPage`, `slidesPerMove`, `orientation`, `mouseDragging` | `(default)`, `next-icon`, `previous-icon` | `wa-slide-change` · `previous()`, `next()`, `addSlide()`, `removeSlide()`, `goToSlide()` | `carousel`, `scroll-container`, `pagination`, `pagination-item`, `pagination-item-active`, `navigation`, `navigation-button`, `navigation-button-previous`, `navigation-button-next` | `sl-carousel` | Avoid autoplay unless user-pausable (`prefers-reduced-motion` / WCAG 2.2.2) |
| `<wa-carousel-item>` *(Exp)* | *(CSS `--aspect-ratio`)* | `(default)` | — | — | `sl-carousel-item` | Must live inside `<wa-carousel>` |
| `<wa-code-highlighter>` *(Exp)* | `code`, `language`, `label`, `without-copy`, `without-dedent`, `wrap` | `(default)` | `wa-load`, `wa-error` | `pre`, `code`, `copy-button`, `copy-button__button` | New in WA 3 | Not for inline code spans: use `<code>` |
| `<wa-comparison>` | `position` | `before`, `after`, `handle` | `change` *(unprefixed)* | `comparison`, `before`, `after`, `divider`, `handle` | Was `sl-image-comparer` | Not for unrelated side-by-side cards: use `wa-grid` |
| `<wa-icon>` | `name`, `family`, `variant`, `canvas`, `swap-opacity`, `src`, `label`, `library`, `rotate`, `flip`, `animation` | — | `wa-load`, `wa-error` | `svg`, `use` | Switched default from Bootstrap Icons to Font Awesome Free | Set `label` on meaningful standalone/icon-only icons; omit `label` on decorative icons |
| `<wa-lightbox>` *(Exp)* | `open`, `index`, `label`, `loop`, `with-thumbnails`, `without-navigation`, `without-counter`, `without-zoom`, `items`, `currentItem` | `(default)`, `actions`, `close-icon`, `previous-icon`, `next-icon`, `zoom-in-icon`, `zoom-out-icon` | `wa-show`, `wa-after-show`, `wa-hide`, `wa-after-hide`, `wa-item-change` · `next()`, `previous()`, `zoomIn()`, `zoomOut()` | `dialog`, `backdrop`, `scroll-container`, `slide`, `image`, `video`, `toolbar`, `counter`, `zoom-button`, `close-button`, `caption`, `thumbnails` | New in WA 3 | Not for general form modals: use `<wa-dialog>` |
| `<wa-lightbox-item>` *(Exp)* | `type`, `src`, `srcset`, `sizes`, `alt`, `caption`, `thumbnail`, `width`, `height` | `(default)`, `play-icon` | `focus()` | `trigger`, `play-button` | New in WA 3 | Must live inside `<wa-lightbox>` |
| `<wa-markdown>` *(Exp)* | `tab-size`, `marked` | — | `renderMarkdown()` | — | New in WA 3 | Do not pass unsanitized untrusted user markdown without DOMPurify/escaping (verify XSS posture) |
| `<wa-qr-code>` | `value`, `label`, `size`, `radius`, `error-correction`, `image`, `image-background`, `image-coverage` | — | — | `qr-code` | `sl-qr-code` | Always set `label` describing the encoded destination |
| `<wa-zoomable-frame>` | `src`, `srcdoc`, `allow`, `allowfullscreen`, `loading`, `name`, `referrerpolicy`, `sandbox`, `label`, `zoom`, `zoom-levels`, `without-controls`, `without-interaction`, `with-theme-sync` | `zoom-in-icon`, `zoom-out-icon` | `load`, `error` · `zoomIn()`, `zoomOut()` | `iframe`, `controls`, `zoom-in-button`, `zoom-out-button` | New in WA 3 | Set `sandbox`, `allow`, and `label` **before** load (changing after has no effect until navigation) |

### 3.7 Navigation (10 Free MIT)

| Tag | Key Attrs / Props | Slots | Events (`wa-*`) & Methods | Key `::part()` | `sl-*` Note | Not for X: use Y |
|---|---|---|---|---|---|---|
| `<wa-breadcrumb>` | `label` | `(default)`, `separator` | — | `breadcrumb` | `sl-breadcrumb` | Not for multi-step wizards: use `<wa-stepper>` |
| `<wa-breadcrumb-item>` | `href`, `target`, `rel` | `(default)`, `start`, `end`, `separator` | — | `label`, `start`, `end`, `separator` | `sl-breadcrumb-item` | Not for switching tabs/filters: use `<wa-tab-group>` |
| `<wa-pagination>` | `total`, `pageSize`, `page`, `siblingCount`, `boundaryCount`, `without-nav`, `with-edges`, `with-summary`, `format`, `hrefTemplate`, `hideSinglePage`, `label`, `appearance`, `disabled`, `totalPages` | `previous-icon`, `next-icon`, `first-icon`, `last-icon` | `wa-before-page-change`, `wa-page-change` | `pagination`, `button`, `previous-button`, `next-button`, `first-button`, `last-button`, `pages`, `page`, `page-current`, `ellipsis`, `summary`, `label` | New in WA 3 | Pass `hrefTemplate` when pages map to real URLs so links stay shareable |
| `<wa-step>` | `name`, `completed`, `loading`, `disabled`, `variant`, `attention`, `with-description`, `active` | `(default)`, `description`, `icon` | — | `step`, `connector`, `button`, `marker`, `spinner`, `content`, `label`, `status`, `description` | New in WA 3 | Must live inside `<wa-stepper>` |
| `<wa-stepper>` | `active`, `orientation`, `linear`, `clickable`, `label` | `(default)` | `wa-before-step-change`, `wa-step-change` · `goTo()`, `next()`, `previous()` | `stepper`, `summary`, `steps` | New in WA 3 | Not for chronological activity logs: use `<wa-timeline>` |
| `<wa-tab>` | `panel`, `disabled` | `(default)` | — | `tab` | `sl-tab` | Not for route navigation bars: use `<a href>` |
| `<wa-tab-group>` | `active`, `placement`, `activation`, `without-scroll-controls` | `(default)`, `nav` | `wa-tab-show`, `wa-tab-hide` | `tab-group`, `nav`, `tabs`, `body`, `scroll-button`, `scroll-button-start`, `scroll-button-end`, `scroll-button__button` | `sl-tab-group` | Not for filtering the same list in place: use `<wa-radio-group>` / `<wa-button-group>` |
| `<wa-tab-panel>` | `name`, `active` | `(default)` | — | `tab-panel` | `sl-tab-panel` | Must match a `<wa-tab panel="...">` |
| `<wa-tree>` | `selection` | `(default)`, `expand-icon`, `collapse-icon` | `wa-selection-change` | `tree` | `sl-tree` | Not for flat option lists: use `<wa-select>` / `<wa-radio-group>` |
| `<wa-tree-item>` | `expanded`, `selected`, `disabled`, `lazy` | `(default)`, `expand-icon`, `collapse-icon` | `wa-expand`, `wa-after-expand`, `wa-collapse`, `wa-after-collapse`, `wa-lazy-change`, `wa-lazy-load` · `getChildrenItems()` | `tree-item`, `item`, `indentation`, `expand-button`, `spinner`, `label`, `children`, `checkbox` | `sl-tree-item` | Must live inside `<wa-tree>` |

### 3.8 PRO-Only Components (18 — Commercial License Required, NOT in MIT Core)

Never emit these tags unless the user's `package.json` or workspace confirms Web Awesome Pro.

| Category | Tag(s) | Purpose | MIT Core / Native Alternative |
|---|---|---|---|
| **Forms & Input (5)** | `<wa-combobox>` | Typeahead / async / multi-select combobox | `<wa-select>` (<=15 items) or native `<input list="...">` + `<datalist>` / accessible custom combobox |
| | `<wa-date-input>` | Segmented date input with calendar popup | `<wa-known-date>` (birthdays/expiry) or native `<input type="date">` |
| | `<wa-date-picker>` | Inline month calendar grid / range | Native `<input type="date">` / separate start+end date inputs |
| | `<wa-file-input>` | Drag-and-drop file upload dropzone | Native `<input type="file">` styled via `native.css` + accessible label |
| | `<wa-rich-text-editor>` | Toolbar WYSIWYG editor submitting HTML | `<wa-textarea>` (plain/Markdown) or OSS editor (Tiptap/CodeMirror) |
| **Data (1)** | `<wa-data-grid>` | Sortable/filterable/virtualized grid + CSV | Native `<table>` (`table.wa-tabular-nums wa-hover-rows`) + `<wa-pagination>` (or TanStack Table) |
| **Charts (10)** | `<wa-chart>`, `<wa-bar-chart>`, `<wa-bubble-chart>`, `<wa-doughnut-chart>`, `<wa-line-chart>`, `<wa-pie-chart>`, `<wa-polar-area-chart>`, `<wa-radar-chart>`, `<wa-scatter-chart>`, `<wa-sparkline>` | Chart.js wrappers themed with WA tokens | Direct Chart.js / ECharts / lightweight SVG reading `--wa-color-*` via `getComputedStyle` |
| **Media (2)** | `<wa-video>`, `<wa-video-playlist>` | Custom-control video player & playlist | Native `<video controls playsinline>` + `<track kind="captions">` |

---

## 4. Three Working Tutorials

### 4.1 Validated HTML `<form>` (Enabled Submit + Inline Errors, Native `FormData`)

Obeys `logical` laws: visible `label` on every control, `autocomplete`, **enabled** `<wa-button type="submit">` (never mysteriously disabled), `novalidate` with inline error feedback + summary `<wa-callout>` (no native popup flicker), `<wa-select>` used only for 6+ options (2–5 options would use `<wa-radio-group>`), `<wa-checkbox>` for deferred form acceptance (never `<wa-switch>`).

```html
<!doctype html>
<html lang="en" class="wa-theme-default wa-palette-default wa-brand-cyan wa-light wa-cloak">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Create API Token</title>
  <link rel="stylesheet" href="https://ka-f.webawesome.com/webawesome@3.16.0/styles/webawesome.css" />
  <link rel="stylesheet" href="./theme.css" />
  <script type="module" src="https://ka-f.webawesome.com/webawesome@3.16.0/webawesome.loader.js"></script>
  <style>
    .token-form { max-inline-size: 42ch; margin-inline: auto; padding: var(--wa-space-l); }
    wa-input:state(user-invalid)::part(input-wrapper),
    wa-select:state(user-invalid)::part(combobox),
    wa-checkbox:state(user-invalid)::part(control) { border-color: var(--wa-color-danger-border-loud); }
    .field-error { color: var(--wa-color-danger-on-quiet); font-size: var(--wa-font-size-s); margin-block-start: var(--wa-space-2xs); }
    .field-error:empty { display: none; }
  </style>
</head>
<body>
  <main class="token-form">
    <h1>Create API token</h1>
    <form id="token-form" class="wa-stack wa-gap-m" novalidate>
      <wa-callout id="form-summary" variant="danger" hidden role="alert">
        <wa-icon slot="icon" name="circle-exclamation"></wa-icon>
        <span id="form-summary-text"></span>
      </wa-callout>

      <div>
        <wa-input id="token-name" name="name" label="Token name" hint="3 to 40 lowercase letters, numbers, or hyphens." minlength="3" maxlength="40" pattern="[a-z0-9-]+" autocomplete="off" required with-clear></wa-input>
        <p id="token-name-error" class="field-error" aria-live="polite"></p>
      </div>
      <div>
        <wa-input id="owner-email" name="email" type="email" label="Owner email" autocomplete="email" required></wa-input>
        <p id="owner-email-error" class="field-error" aria-live="polite"></p>
      </div>
      <div>
        <!-- 6 options -> wa-select is appropriate; for 2-5 options use wa-radio-group -->
        <wa-select id="token-scope" name="scope" label="Scope" placeholder="Select scope" required>
          <wa-option value="read:metrics">Read metrics</wa-option>
          <wa-option value="read:logs">Read logs</wa-option>
          <wa-option value="read:billing">Read billing</wa-option>
          <wa-option value="write:deploys">Trigger deploys</wa-option>
          <wa-option value="write:webhooks">Manage webhooks</wa-option>
          <wa-option value="admin:keys">Rotate keys</wa-option>
        </wa-select>
        <p id="token-scope-error" class="field-error" aria-live="polite"></p>
      </div>
      <div>
        <wa-checkbox id="confirm-rotation" name="confirmRotation" value="yes" required>I will store this token in a secret manager.</wa-checkbox>
        <p id="confirm-rotation-error" class="field-error" aria-live="polite"></p>
      </div>
      <div class="wa-cluster wa-gap-s">
        <!-- Always explicit type="submit" (wa-button defaults to "button") and stay enabled -->
        <wa-button type="submit" variant="brand">Create token</wa-button>
        <wa-button type="reset" appearance="outlined">Reset</wa-button>
      </div>
    </form>
  </main>

  <script type="module">
    const form = document.querySelector('#token-form');
    const summary = document.querySelector('#form-summary');
    const summaryText = document.querySelector('#form-summary-text');
    const rules = [
      { id: 'token-name', err: 'Enter 3-40 lowercase letters, numbers, or hyphens.' },
      { id: 'owner-email', err: 'Enter a valid email address.' },
      { id: 'token-scope', err: 'Choose a token scope.' },
      { id: 'confirm-rotation', err: 'Confirm secret-manager storage before continuing.' },
    ];
    const clearFieldError = ({ id }) => {
      document.getElementById(id).setCustomValidity('');
      document.getElementById(`${id}-error`).textContent = '';
    };
    for (const rule of rules) {
      const el = document.getElementById(rule.id);
      el.addEventListener('input', () => clearFieldError(rule));
      el.addEventListener('change', () => clearFieldError(rule));
    }
    form.addEventListener('reset', () => { rules.forEach(clearFieldError); summary.hidden = true; });
    form.addEventListener('submit', (event) => {
      event.preventDefault();
      let firstInvalid = null;
      let count = 0;
      for (const rule of rules) {
        const el = document.getElementById(rule.id);
        el.setCustomValidity('');
        if (!el.checkValidity()) {
          count += 1;
          document.getElementById(`${rule.id}-error`).textContent = rule.err;
          firstInvalid ??= el;
        } else {
          document.getElementById(`${rule.id}-error`).textContent = '';
        }
      }
      if (firstInvalid) {
        summaryText.textContent = `${count} field${count === 1 ? '' : 's'} need attention.`;
        summary.hidden = false;
        firstInvalid.focus();
        return;
      }
      summary.hidden = true;
      console.log('Submit payload:', Object.fromEntries(new FormData(form).entries())); // native ElementInternals FormData
    });
  </script>
</body>
</html>
```

### 4.2 `<wa-dialog>` Confirm + `<wa-drawer>` Filters + `<wa-dropdown>` Actions

Errors inside the dialog stay inline (`<wa-callout>`) — never a corner `<wa-toast>` behind/over a modal. Notice `with-footer` on dialog/drawer (guards against dynamic CSR slot bugs `#2369` / `#2287`), declarative `data-dialog="open|close"` / `data-drawer="open|close"`, cancellable `wa-hide` using `event.detail.source`, and `<wa-dropdown>` strictly for commands (not value picking).

```html
<div class="wa-cluster wa-gap-s">
  <wa-button appearance="outlined" data-drawer="open filter-drawer">Filters</wa-button>

  <wa-dropdown id="row-actions">
    <wa-button slot="trigger" appearance="outlined" with-caret>Actions</wa-button>
    <wa-dropdown-item value="duplicate">
      <wa-icon slot="icon" name="copy"></wa-icon>
      Duplicate
    </wa-dropdown-item>
    <wa-dropdown-item value="export">
      <wa-icon slot="icon" name="download"></wa-icon>
      Export CSV
      <span slot="details">Ctrl+E</span>
    </wa-dropdown-item>
    <wa-divider></wa-divider>
    <wa-dropdown-item value="delete" variant="danger">
      <wa-icon slot="icon" name="trash"></wa-icon>
      Delete deployment
    </wa-dropdown-item>
  </wa-dropdown>
</div>

<!-- Confirm dialog: no corner toast inside modal; block dismissal only while destructive request is in flight -->
<wa-dialog id="delete-dialog" label="Delete deployment" with-footer>
  <div class="wa-stack wa-gap-m">
    <p>Deleting <strong>prod-api-14</strong> removes all active routes immediately.</p>
    <wa-callout id="delete-error" variant="danger" hidden role="alert">
      <wa-icon slot="icon" name="circle-exclamation"></wa-icon>
      <span id="delete-error-text"></span>
    </wa-callout>
  </div>
  <div slot="footer" class="wa-cluster wa-gap-s">
    <wa-button appearance="outlined" data-dialog="close">Cancel</wa-button>
    <wa-button id="confirm-delete" variant="danger">Delete</wa-button>
  </div>
</wa-dialog>

<!-- Side drawer: filters / secondary panel -->
<wa-drawer id="filter-drawer" label="Filter deployments" placement="end" light-dismiss with-footer>
  <form id="filter-form" class="wa-stack wa-gap-m">
    <wa-radio-group name="env" label="Environment" value="prod">
      <wa-radio value="prod">Production</wa-radio>
      <wa-radio value="staging">Staging</wa-radio>
      <wa-radio value="preview">Preview</wa-radio>
    </wa-radio-group>
    <wa-checkbox name="onlyFailed" value="1">Show failed only</wa-checkbox>
  </form>
  <div slot="footer" class="wa-cluster wa-gap-s">
    <wa-button appearance="plain" data-drawer="close">Close</wa-button>
    <wa-button form="filter-form" type="submit" variant="brand">Apply filters</wa-button>
  </div>
</wa-drawer>

<script type="module">
  const actions = document.getElementById('row-actions');
  const dialog = document.getElementById('delete-dialog');
  const drawer = document.getElementById('filter-drawer');
  const confirmBtn = document.getElementById('confirm-delete');
  const deleteError = document.getElementById('delete-error');
  const deleteErrorText = document.getElementById('delete-error-text');
  let deleting = false;

  document.getElementById('filter-form').addEventListener('submit', (event) => {
    event.preventDefault();
    const filters = Object.fromEntries(new FormData(event.target).entries());
    console.log('Applied filters:', filters);
    drawer.open = false;
  });

  actions.addEventListener('wa-select', (event) => {
    const cmd = event.detail.item.value;
    if (cmd === 'delete') {
      deleteError.hidden = true;
      dialog.open = true;
    }
  });

  // Cancel wa-hide only during active request so Escape/overlay cannot orphan destructive work
  dialog.addEventListener('wa-hide', (event) => {
    if (deleting) {
      event.preventDefault();
      // event.detail.source === dialog for Escape or programmatic close
    }
  });

  confirmBtn.addEventListener('click', async () => {
    deleting = true;
    confirmBtn.loading = true;
    deleteError.hidden = true;
    try {
      const res = await fetch('/api/deployments/prod-api-14', { method: 'DELETE' });
      if (!res.ok) throw new Error(`Server returned ${res.status}. Retry or check status.`);
      deleting = false;
      dialog.open = false;
    } catch (err) {
      // Inline feedback inside dialog; do NOT call wa-toast.create() while modal is open
      deleteErrorText.textContent = err.message;
      deleteError.hidden = false;
    } finally {
      deleting = false;
      confirmBtn.loading = false;
    }
  });
</script>
```

### 4.3 React 19 + Legacy React 18 Wrapper & Vue 3 (`::part()` + `tabular-nums`)

**React 19+ (native custom elements, no wrapper needed):**
```json
// tsconfig.json
{
  "compilerOptions": {
    "types": ["node_modules/@awesome.me/webawesome/dist/custom-elements-jsx.d.ts"]
  }
}
```
```tsx
// QuotaRow.tsx — React 19 native custom element
import { useState } from 'react';
import '@awesome.me/webawesome/dist/components/input/input.js';
import '@awesome.me/webawesome/dist/components/button/button.js';
import '@awesome.me/webawesome/dist/components/format-number/format-number.js';
import type WaInputElement from '@awesome.me/webawesome/dist/components/input/input.js';
import './quota.css';

export function QuotaRow({ unitPrice }: { unitPrice: number }) {
  const [seats, setSeats] = useState('12');
  const total = Math.max(0, Number(seats) || 0) * unitPrice;

  return (
    <div className="wa-cluster wa-gap-m quota-row">
      <wa-input
        name="seats"
        type="number"
        min="1"
        label="Seats"
        value={seats}
        // Native DOM event -> onInput; for wa-* custom events use ref + addEventListener or React 18 wrapper below
        onInput={(e) => setSeats((e.target as WaInputElement).value)}
      ></wa-input>
      <output className="quota-total tabular-nums">
        <wa-format-number value={total} type="currency" currency="USD"></wa-format-number>
      </output>
      <wa-button className="quota-apply" variant="brand" appearance="outlined">Apply</wa-button>
    </div>
  );
}
```

**React 18 & below (cherry-picked wrapper — NEVER barrel-import `dist/react`):**
```tsx
import { useCallback, useState } from 'react';
import type WaInputElement from '@awesome.me/webawesome/dist/components/input/input.js';
import WaInput, { type WaClearEvent } from '@awesome.me/webawesome/dist/react/input/index.js';

export function SearchField() {
  const [query, setQuery] = useState('');
  // Native events stay onInput/onChange; wa-* custom events get camelCase React props + typed events
  const onWaClear = useCallback((_e: WaClearEvent) => setQuery(''), []);

  return (
    <WaInput
      label="Filter packages"
      value={query}
      withClear
      onInput={(e) => setQuery((e.target as WaInputElement).value)}
      onWaClear={onWaClear}
    />
  );
}
```

**Vue 3 (`vite.config.ts` sets `isCustomElement: (tag) => tag.startsWith('wa-')`; `tsconfig.json` adds `"types": ["@awesome.me/webawesome/dist/types/vue/index.d.ts"]`):**
```vue
<script setup lang="ts">
import { ref } from 'vue';
import '@awesome.me/webawesome/dist/components/input/input.js';
import '@awesome.me/webawesome/dist/components/color-picker/color-picker.js';
import '@awesome.me/webawesome/dist/components/format-number/format-number.js';

const name = ref('');
const swatches = ['#0f766e', '#0369a1', '#b45309', '#be123c'];
</script>

<template>
  <div class="wa-stack wa-gap-m">
    <!-- Explicit :value + @input (do NOT rely on v-model on custom elements) -->
    <wa-input
      label="Workspace name"
      :value="name"
      @input="name = ($event.target as HTMLInputElement).value"
    ></wa-input>
    <!-- Arrays/objects require .prop modifier so Vue assigns a JS property, not an HTML attribute -->
    <wa-color-picker label="Accent" :swatches.prop="swatches"></wa-color-picker>
    <p class="tabular-nums">
      <wa-format-number :value="148920.5" type="currency" currency="USD"></wa-format-number>
    </p>
  </div>
</template>
```

**Shadow DOM `::part()` styling (`quota.css` — target named parts, never host visuals or deprecated `base`):**
```css
.quota-apply::part(button) {
  border-color: var(--wa-color-brand-fill-loud);
  color: var(--wa-color-brand-on-normal);
}
.quota-row wa-input::part(input-wrapper) {
  background-color: var(--wa-color-surface-raised);
}
.quota-row wa-input::part(input),
.quota-total {
  font-variant-numeric: tabular-nums;
}
```

---

## 5. `WRONG -> RIGHT` Agent Mistakes Table

| WRONG | RIGHT | Why |
|---|---|---|
| `<sl-button variant="primary" outline>` | `<wa-button variant="brand" appearance="outlined">` | Shoelace 2 is sunset; WA renamed `sl-*` → `wa-*`, `primary` → `brand`, `outline` → `appearance="outlined"`. |
| `el.addEventListener('sl-show', fn)` / `'sl-request-close'` | `el.addEventListener('wa-show', fn)` / cancellable `'wa-hide'` | Fails silently with zero console error. `sl-change`/`sl-input`/`sl-focus`/`sl-blur` are now unprefixed native events. |
| `<wa-input size="small">` / `wa-size-large` | `<wa-input size="s">` / `wa-size-l` | Long-form size names deprecated since `3.6`. Scale is `xs`, `s`, `m`, `l`, `xl`. |
| `<wa-input label="Email" />` in HTML | `<wa-input label="Email"></wa-input>` | Custom elements cannot self-close in HTML; following siblings get swallowed inside the element. |
| `<wa-button>Save</wa-button>` inside `<form>` | `<wa-button type="submit" variant="brand">Save</wa-button>` | `<wa-button>` defaults to `type="button"`, unlike native `<button>`. |
| `wa-button { background: #0f766e; }` or `::part(base)` | `wa-button::part(button) { ... }` + `--wa-*` tokens | Shadow DOM blocks host visual overrides on `wa-button`; `::part(base)` is deprecated in favor of component-named parts. |
| `import { WaButton } from '@awesome.me/webawesome/dist/react';` | `import WaButton from '@awesome.me/webawesome/dist/react/button/index.js';` | Barrel import defeats tree-shaking and bloats bundles. |
| `<WaInput onWaInput={...} />` / `onClick` for select | `<WaInput onInput={...} onWaClear={...} />` / `onWaSelect` | Form inputs emit native `input`/`change`; only component-specific events use `wa-*`. |
| `<wa-input v-model="x">` (Vue) / `bind:value={x}` (Svelte) | `:value="x" @input="x = $event.target.value"` (Vue) / `value={x} oninput={...}` (Svelte) | Custom-element two-way directives break intermittently in Vue 3 and fail in Svelte; add `.prop` for arrays/objects in Vue. |
| Loading `ka-f.webawesome.com` or `/dist/` in CSP sandbox | Load `cdn.jsdelivr.net/npm/@awesome.me/webawesome@3.16.0/dist-cdn/` + `setIconPath(...)` | Blocked CDN fails silently unstyled; `dist/` requires a bundler; default FA icon CDN is also blocked. |
| Omitting `setBasePath()` / `data-webawesome` on npm/self-host | Set `<html data-webawesome="/assets/webawesome">` or `setBasePath(...)` | Broken local icon/asset fetches; old `data-shoelace` attribute is ignored. |
| Adding `<wa-combobox>`, `<wa-data-grid>`, `<wa-file-input>`, `<wa-date-input>`, `<wa-chart>` to MIT-only app | Use `<wa-select>`, native `<table>` + `<wa-pagination>`, `<input type="file">`, `<wa-known-date>` / `<input type="date">`, Chart.js | All 18 listed components require commercial Web Awesome Pro. |
| `<wa-dropdown>` for choosing a form value / `<wa-switch>` for deferred save | `<wa-select>` for value picking / `<wa-checkbox>` for deferred form submit | `<wa-dropdown>` is an action menu; `<wa-switch>` is immediate-apply settings. |
| Calling `waToast.create(...)` while `<wa-dialog>` is open | Render inline `<wa-callout variant="danger">` inside the dialog body | Corner toasts inside/behind modal dialogs break focus and visibility. |
| Dynamic CSR `<wa-dialog>`/`<wa-input>` missing `with-footer`/`with-label`/`with-hint` | Always pass `with-footer`, `with-label`, `with-hint`, `with-icon` when slotting dynamically | Issues `#2369` & `#2287`: conditional shadow slots can stay permanently hidden without hint attrs. |
| `<wa-card class="wa-invert">` | Wrap in `<section class="wa-invert"><wa-card>...</wa-card></section>` | Color-scheme classes directly on components reset variant tokens and clobber `variant`. |
| `<wa-page>` with `slot="main"` or `slot="nav"` | Default slot for main content + `slot="navigation"` for nav (once!) | `main` and `nav` slots do not exist; fix mobile sticky header gap with `wa-page::part(header) { background-color: var(--wa-color-surface-default); }` (`#2666`). |
| `<html class="wa-cloak">` + autoloader + `@view-transition` | Use cherry-pick imports or scope `wa-cloak` below shell chrome | Issue `#2899`: full-page cloak flashes a blank white frame during cross-document View Transitions. |
| Leaving dark `--wa-form-control-border-color` default | Override `--wa-form-control-border-color: var(--wa-color-neutral-50)` + placeholder `neutral-60` | Default dark border is `2.65:1` / `2.38:1` (fails SC 1.4.11); placeholder is `3.66:1` (fails SC 1.4.3). |
| `<wa-select>` inside a React portal (`createPortal`) without checking form submit | Avoid portaling form-associated `<wa-select>` away from its `<form>`, or sync hidden input | Issue `#1704`: `name` property is dropped inside React portals. |

---

## 6. Source URL Index

**Directly fetched via Keenable (`fetch_page_content`):**
- `https://webawesome.com/llms.txt`
- `https://webawesome.com/docs/`
- `https://webawesome.com/docs/components`
- `https://webawesome.com/docs/themes`
- `https://webawesome.com/docs/customizing`
- `https://webawesome.com/docs/form-controls`
- `https://webawesome.com/docs/tokens/color`
- `https://webawesome.com/docs/tokens/typography`
- `https://webawesome.com/docs/tokens/component-groups`
- `https://webawesome.com/docs/utilities/fouce`
- `https://webawesome.com/docs/frameworks/react`
- `https://webawesome.com/docs/frameworks/vue`
- `https://webawesome.com/docs/frameworks/svelte`
- `https://webawesome.com/docs/frameworks/angular`
- `https://webawesome.com/docs/resources/migrating-from-shoelace`
- `https://webawesome.com/docs/resources/migration-checklist`
- `https://webawesome.com/dist/skills/webawesome/SKILL.md`
- `https://webawesome.com/dist/skills/webawesome/references/installation.md`
- `https://webawesome.com/dist/skills/webawesome/references/usage.md`
- `https://webawesome.com/dist/skills/webawesome/references/choosing-components.md`
- `https://webawesome.com/dist/skills/webawesome-design/SKILL.md`
- `https://webawesome.com/dist/skills/webawesome-design/references/theming.md`
- `https://webawesome.com/dist/skills/webawesome-design/references/composition.md`
- `https://webawesome.com/dist/skills/webawesome/references/components/*.md` (all 81 Free Core components — `accordion.md` through `zoomable-frame.md`)
- `https://webawesome.com/docs/components/{dialog,drawer,dropdown,select,checkbox,input}`
- `https://raw.githubusercontent.com/shoelace-style/webawesome/next/package.json`
- `https://raw.githubusercontent.com/shoelace-style/webawesome/next/packages/webawesome/package.json`
- `https://raw.githubusercontent.com/shoelace-style/webawesome/next/packages/webawesome/src/styles/themes/default.css`
- `https://raw.githubusercontent.com/shoelace-style/webawesome/next/packages/webawesome/src/styles/color/palettes/default.css`
- `https://raw.githubusercontent.com/shoelace-style/webawesome/next/packages/webawesome/src/styles/layers.css`
- `https://raw.githubusercontent.com/shoelace-style/webawesome/next/packages/webawesome/src/styles/native.css`
- `https://raw.githubusercontent.com/shoelace-style/webawesome/next/packages/webawesome/src/styles/utilities/fouce.css`
- `https://shoelace.style/`

**Verified via Keenable search snippets (not full-page fetched):**
- `https://www.npmjs.com/package/@awesome.me/webawesome` (`3.16.0`, `2026-12-09`)
- `https://webawesome.com/docs/resources/changelog` (`v3.16.0`, PRs `#2423`, `#2428`, `#2437`, `#2472`, `#2634`/`#2653`, `#2771`/`#3085`, `#2778`/`#2851`, `#2813`/`#2814`, `#2846`, `#2887`/`#2888`, `#2963`/`#2965`, `#3074`)
- `https://github.com/shoelace-style/shoelace/tree/next` (Shoelace sunset notice)
- `https://blog.fontawesome.com/how-does-web-awesome-stack-up-against-shoelace` (Shoelace 2.20.1 final date, MIT Core vs Pro comparison)
- `https://juas.dev/blog/web-components-dec-2026-web-awesome-3-15-stencil-5-rc-lit-3-3` (repo archive date `2026-05-14`)
- `https://github.com/shoelace-style/webawesome/issues/{1704,2287,2369,2388,2666,2899}`
- `https://webawesome.com/license` · `https://webawesome.com/license/pro` · `https://webawesome.com/support`
