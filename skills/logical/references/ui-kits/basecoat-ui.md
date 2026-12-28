# Basecoat UI Manual (`basecoat-css`)

Verified as of Dec 2026 — check local package.json / node_modules docs / official llms.txt before assuming newer APIs.

> **Companion guides (read alongside this manual):** [ui-unslop-workflow.md](../ui-unslop-workflow.md) (de-slop/redesign passes) · [design-md-contract.md](../design-md-contract.md) + [DESIGN.template.md](../../resources/DESIGN.template.md) (lock tokens) · [component-catalog.md](../component-catalog.md) + [confused-pairs.md](../confused-pairs.md) (widget choice) · [microcopy-and-noise.md](../microcopy-and-noise.md) (Delete Test) · [accessibility-semantics.md](../accessibility-semantics.md) · [responsive-layout.md](../responsive-layout.md) · [modern-web-platform-and-perf.md](../modern-web-platform-and-perf.md) · [runtime-verification.md](../runtime-verification.md) · [systematic-debugging.md](../systematic-debugging.md) · [convergence-protocol.md](../convergence-protocol.md) (zero-finding stop) · [open-source-ui-kits.md](../open-source-ui-kits.md) (other kits).

**Scope:** `basecoat-css@1.5.2` (MIT, `https://basecoatui.com`, `https://github.com/hunvreus/basecoat`). shadcn/ui visual language in semantic HTML + Tailwind CSS v4 (or standalone zero-build CDN CSS) + small vanilla JS controllers. Zero React, Radix, Base UI, `asChild`, or `data-slot`. Primary fit: SSR stacks (Go `html/template`/`templ` + HTMX, Django/Jinja, Flask, Rails, Laravel, Nunjucks, static HTML).

| Fact | Verified Value (Dec 2026) |
|---|---|
| Latest npm / CDN | `basecoat-css@1.5.2` (`2026-12-23`), MIT license |
| Source build peer | **Tailwind CSS `>= 4.3`** (required since v1.2.0; prebuilt `.cdn.min.css` needs no build) |
| Style packs (8) | `vega` (default alias), `nova`, `maia`, `lyra`, `mira`, `luma`, `sera`, `rhea` — **standalone**, never layer two |
| Catalog size | **67** entries under Components (66 components + `Typography`/`typeset.md`) · **4** utilities · **21** AI Elements (v1.5.0) |
| JS runtime | `basecoat.min.js` + 19 core component scripts in `all.min.js` (+ 2 opt-in external-dep scripts: `chart.js`, `date-picker.js`) |
| Bundled macros | `node_modules/basecoat-css/templates/{jinja,nunjucks}/` (replaces deprecated `basecoat-cli`) |
| Dark mode selector | `@custom-variant dark (&:is(html.dark *));` — class `dark` on `<html>`, persisted as `localStorage.themeMode` |
| Icons / Fonts | Not bundled. Docs use inline Lucide SVGs; font tokens prefer `Geist` / `Geist Mono` with system fallbacks |
| **Breaking v0 → v1.x** | Root class + `data-variant`/`data-size` (no `btn-outline`/`btn-sm`/`badge-secondary`). Removed `.form`, `basecoat-cli`, and document command events (`basecoat:toast`, `basecoat:sidebar`, theme events) — use element methods. Removed `scrollbar-sm` in v1.2.0 (`scrollbar scrollbar-thin`). v1.4.3 moved Navigation Menu `<div data-popover>` inside `<li>` and changed Field choice cards to `<label>` wrapping direct `.field`. `toast()` escapes text by default since v1.1.0 (`html: true` for raw HTML). |

---

## 1. Quick Setup, Modes & De-Defaulting

### 1.1 Tailwind v4 Build Mode (Recommended for Production)

```bash
npm install basecoat-css tailwindcss@^4.3   # or pnpm / bun / yarn
```

```css
/* app.css — import Tailwind FIRST, then EXACTLY ONE standalone style bundle */
@import "tailwindcss";
@import "basecoat-css/nova";   /* or "basecoat-css" (vega), maia, lyra, mira, luma, sera, rhea */
@import "./theme.css";         /* token overrides AFTER Basecoat */
/* Optional add-ons: */
/* @import "basecoat-css/typeset.css";  — long-form Markdown/prose only */
/* @import "basecoat-css/compat";       — temporary pre-1.0 class aliases; do not use in new code */
```

- **Standalone Tailwind CLI without npm:** download `https://cdn.jsdelivr.net/npm/basecoat-css@1.5.2/dist/basecoat-{style}.bundle.css` and write `@import "tailwindcss"; @import "./basecoat-{style}.bundle.css";`.
- **Selective CSS imports (smaller bundle):** `@import "basecoat-css/base/base.css";` + `@import "basecoat-css/components/<name>.css";` + `@import "basecoat-css/styles/<style>.css";`.
- **Custom style pack:** import `basecoat-css/base` (tokens + structure, no style pack) followed by a copy of `basecoat-css/styles/<pack>.css` edited for your brand. Never import `basecoat-css/nova` and override it wholesale.
- **Order invariant:** never load another stylesheet emitting Tailwind preflight/base after Basecoat — it resets component borders and inputs.

| Style Pack | Verified Trait / Source Note |
|---|---|
| `vega` | Default bundle (`basecoat-css`, `basecoat.cdn.min.css`); balanced shadcn/ui baseline |
| `nova` | Docs site default since v1.3.0; compact row density |
| `maia` | Rounded/pill corners, taller rows (per third-party test report + CHANGELOG) |
| `lyra` | `--radius: 0px` verified in `src/css/styles/lyra.css`; compact text sizes kept below `md` |
| `mira` | Compact spacing and smaller text sizes kept below `md` (per CHANGELOG v1.1.0) |
| `luma` | Heavily rounded corners, elevated shadows (per CHANGELOG / secondary docs) |
| `sera` | `--radius: 0px` (CHANGELOG v1.4.2); uppercase labels (per third-party test report) |
| `rhea` | Rounded panel aesthetic (exact per-pack CSS not individually fetched; inspect `node_modules/basecoat-css/dist/styles/rhea.css`) |

### 1.2 Zero-Build CDN Mode (Static HTML / Prototypes)

```html
<!-- CSS: pick default (vega) OR one named style bundle -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/basecoat-css@1.5.2/dist/basecoat.cdn.min.css" />
<!-- Optional: dist/typeset.cdn.min.css (after Basecoat) -->

<!-- JS: all-in-one core runtime (excludes Chart.js & Flatpickr helpers) -->
<script src="https://cdn.jsdelivr.net/npm/basecoat-css@1.5.2/dist/js/all.min.js" defer></script>
<!-- OR runtime once + only needed component scripts:
<script src="https://cdn.jsdelivr.net/npm/basecoat-css@1.5.2/dist/js/basecoat.min.js" defer></script>
<script src="https://cdn.jsdelivr.net/npm/basecoat-css@1.5.2/dist/js/dropdown-menu.min.js" defer></script>
<script src="https://cdn.jsdelivr.net/npm/basecoat-css@1.5.2/dist/js/select.min.js" defer></script> -->
```

**Gotcha (Issue #103):** `.cdn.min.css` only compiles utilities Basecoat itself uses — `bg-primary`, `text-muted-foreground`, `bg-background` are missing. If prototyping with Tailwind Play CDN, add this **after** Basecoat to map tokens and undo Play CDN's `currentColor` border reset (use CLI + `.bundle.css` in production):

```html
<script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
<style type="text/tailwindcss">
  @theme inline {
    --color-background: var(--background);
    --color-foreground: var(--foreground);
    --color-primary: var(--primary);
    --color-primary-foreground: var(--primary-foreground);
    --color-muted: var(--muted);
    --color-muted-foreground: var(--muted-foreground);
    --color-accent: var(--accent);
    --color-accent-foreground: var(--accent-foreground);
    --color-destructive: var(--destructive);
    --color-border: var(--border);
  }
  @layer base {
    *, ::before, ::after { border-color: var(--border); }
  }
</style>
```

### 1.3 De-Defaulting Tokens (`theme.css`) & SC 1.4.11 Borders

Basecoat's stock `src/css/base/base.css` ships monochrome near-black `--primary: oklch(0.205 0 0)` with **1.26:1** light `--input: oklch(0.922 0 0)` (fails WCAG 2.2 SC 1.4.11 `>= 3:1`!) and translucent dark `--input: oklch(1 0 0 / 15%)`. **Always override `--input`, `--primary`, surface neutrals, and SVG icon data-URIs** (`--chevron-down-icon`, `--chevron-down-icon-50`, `--check-icon` hardcode stock gray strokes and ignore `--muted-foreground` changes).

```css
/* theme.css — imported AFTER basecoat-css/<style>; warm paper + slate ink + mineral teal (no stock zinc/purple) */
:root {
  --radius: 0.5rem;
  --background: oklch(0.985 0.004 85);          /* #fbfaf7 */
  --foreground: oklch(0.21 0.015 245);          /* #13191f — 16.95:1 on bg */
  --card: oklch(0.995 0.002 85);
  --card-foreground: var(--foreground);
  --popover: var(--card);
  --popover-foreground: var(--foreground);
  --primary: oklch(0.44 0.11 195);              /* #006465 — 6.69:1 on bg */
  --primary-foreground: oklch(0.985 0.005 195); /* 6.70:1 on primary */
  --secondary: oklch(0.945 0.008 85);
  --secondary-foreground: var(--foreground);
  --muted: oklch(0.955 0.006 85);
  --muted-foreground: oklch(0.48 0.015 245);    /* 6.25:1 on bg, 5.72:1 on muted */
  --accent: oklch(0.935 0.016 195);
  --accent-foreground: oklch(0.26 0.04 195);
  --destructive: oklch(0.50 0.19 25);           /* 6.35:1 on bg */
  --border: oklch(0.86 0.008 245);              /* decorative hairlines only */
  --input: oklch(0.61 0.012 245);               /* SC 1.4.11: 3.62:1 bg / 3.73:1 card / 3.32:1 muted */
  --ring: oklch(0.44 0.11 195);                 /* 6.69:1 on bg */
  --sidebar: oklch(0.965 0.005 85);
  --sidebar-foreground: var(--foreground);
  --sidebar-primary: var(--primary);
  --sidebar-primary-foreground: var(--primary-foreground);
  --sidebar-accent: oklch(0.925 0.014 195);
  --sidebar-accent-foreground: var(--foreground);
  --sidebar-border: var(--border);
  --sidebar-ring: var(--ring);
  --chart-1: #006465; --chart-2: #2a7b9b; --chart-3: #b45309; --chart-4: #4d7c0f; --chart-5: #575f66;
  /* Re-tint native select chevron & check icons to match --muted-foreground (base.css hardcodes gray!) */
  --chevron-down-icon: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="oklch(0.48 0.015 245)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>');
  --chevron-down-icon-50: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="oklch(0.48 0.015 245 / 0.5)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>');
  --check-icon: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="oklch(0.48 0.015 245)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>');
  /* Fonts — Basecoat ships none; override after installing @fontsource/* or self-hosted woff2 */
  --font-sans: "IBM Plex Sans", ui-sans-serif, system-ui, sans-serif;
  --font-heading: var(--font-sans); /* Typeset headings only */
  --font-mono: "IBM Plex Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
}

.dark {
  --background: oklch(0.17 0.012 245);          /* #0b1014 */
  --foreground: oklch(0.94 0.008 85);           /* 16.03:1 on bg */
  --card: oklch(0.21 0.014 245);                /* #13191e */
  --card-foreground: var(--foreground);
  --popover: var(--card);
  --popover-foreground: var(--foreground);
  --primary: oklch(0.72 0.11 190);              /* #39bab4 — 8.09:1 on bg */
  --primary-foreground: oklch(0.15 0.02 200);   /* 8.30:1 on primary */
  --secondary: oklch(0.26 0.014 245);
  --secondary-foreground: var(--foreground);
  --muted: oklch(0.25 0.014 245);
  --muted-foreground: oklch(0.72 0.012 245);    /* 7.15:1 on card, 6.45:1 on muted */
  --accent: oklch(0.28 0.028 195);
  --accent-foreground: var(--foreground);
  --destructive: oklch(0.72 0.17 25);           /* 6.62:1 on card, 7.15:1 on bg */
  --border: oklch(0.32 0.014 245);
  --input: oklch(0.57 0.015 245);               /* SC 1.4.11: 3.97:1 card / 3.59:1 muted */
  --ring: oklch(0.68 0.10 190);                 /* 6.43:1 on card */
  --sidebar: oklch(0.19 0.013 245);
  --sidebar-border: var(--border);
  --chevron-down-icon: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="oklch(0.72 0.012 245)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>');
  --chevron-down-icon-50: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="oklch(0.72 0.012 245 / 0.5)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>');
  --check-icon: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="oklch(0.72 0.012 245)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>');
  color-scheme: dark;
}

@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto !important; } /* overrides base.css html { @apply scroll-smooth; } */
  *, ::before, ::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
}
```

- **Other base tokens:** `--sidebar-width` (`16rem`), `--sidebar-mobile-width` (`18rem`), `--scrollbar-track` (`transparent`), `--scrollbar-thumb` (`var(--border)`), `--scrollbar-width` (`0.625rem`), `--scrollbar-sm-width` (`0.375rem`), `--scrollbar-radius` (`9999px`).
- **Dark-mode FOUC guard:** run an external (CSP-safe) or nonce-allowed synchronous `<script>` before stylesheets checking `localStorage.getItem("themeMode")` with `matchMedia("(prefers-color-scheme: dark)").matches` fallback; toggle `html.dark`. Avoid inline `onclick` under strict CSP (`script-src 'self'`).
- **Motion:** Basecoat v1.4.2 honors `prefers-reduced-motion: reduce` on Popover, Dropdown Menu, Hover Card, Menubar, Navigation Menu, Tooltip, Dialog, Command, Skeleton, Shimmer, Transition Details, Drawer, and Sheet; keep `motion-reduce:transition-none` on custom transitions.

### 1.4 JS Lifecycle, HTMX, Turbo & DOM Morphing

`basecoat.js` auto-initializes on `DOMContentLoaded` and watches DOM additions/removals via `MutationObserver` (cleaning up detached roots with `element._destroy()`). It exposes `window.basecoat`:

| API | Behavior / When to Call |
|---|---|
| `window.basecoat.initAll()` | Initializes **uninitialized** components only after manual DOM injection |
| `window.basecoat.init(name)` | Same, scoped to one registered name (e.g. `"select"`, `"popover"`) |
| `initAll({ force: true })` / `init(name, { force: true })` | Destroys & reinitializes matching instances — **required** for HTMX/Turbo cached history restores; resets open menus, focus, active interactions |
| `window.basecoat.refresh(el)` | Restores `data-*-initialized` / `data-basecoat-component` markers stripped by DOM morphs (v1.4.5) and invokes component `refresh()` |
| `window.basecoat.deferMutations()` | Returns `release()` lease; pauses auto-init/cleanup during multi-step swaps (e.g. swap → settle), then reconciles once final |
| `window.basecoat.start()` / `.stop()` | Toggle `MutationObserver` (during deferral, `stop()` preserves queued removals) |
| `window.basecoat.theme.{get,set,toggle}` | `get()` → `"dark"\|"light"`, `set(mode)` writes `localStorage.themeMode` and dispatches `basecoat:themechange` (`detail.mode`) on `document` |
| Event: `basecoat:initialized` | Dispatched on the initialized component element (not bubbling) once wired |

```js
// app.js — HTMX / Turbo lifecycle hookup (v1.x)
document.addEventListener("htmx:historyRestore", () => {
  window.basecoat?.initAll({ force: true }); // cache restore carries stale data-*-initialized flags
});
document.addEventListener("htmx:afterSettle", () => {
  window.basecoat?.initAll(); // idempotent safety net for any uninitialized swapped fragments
});
// Turbo Drive snapshot cache restore:
document.addEventListener("turbo:load", (e) => {
  if (e.detail?.restoration) window.basecoat?.initAll({ force: true });
});
// Multi-step manual morph:
async function morphFragment(fn) {
  const release = window.basecoat.deferMutations();
  try { await fn(); } finally { release(); }
}
```

### 1.5 Server-Rendered Templates (Jinja, Nunjucks & Go/Rails/Django)

```bash
cp -R node_modules/basecoat-css/templates/jinja ./templates/basecoat     # .html.jinja
cp -R node_modules/basecoat-css/templates/nunjucks ./templates/basecoat  # .njk
```

17 macros ship across 10 files: `alert_dialog`, `dialog`, `drawer`, `sheet` (`dialog`), `combobox`, `command`, `command_dialog`, `context_menu`, `dropdown_menu`, `menubar`, `navigation_menu`, `popover`, `select`, `sidebar`, `tabs`, `toast`, `toaster`. `context_menu` and `menubar` import `dropdown-menu` (pass `menu_template` if loader path differs; Nunjucks needs a synchronous loader).

**XSS / Escaping invariant:** Enable autoescaping on `.html.jinja`. These slots intentionally render raw HTML — pass trusted or pre-escaped markup only: `trigger`, `title`, `description`, `footer` (Dialog/Alert Dialog/Sheet/Drawer), Alert Dialog `media`, Context Menu `target`, Popover/Dropdown triggers, Select/Command/Menu item labels & icons, Navigation Menu icons, Sidebar headers/footers/labels/icons, Tabs labels/panels, Toast `icon`.

**Go `html/template` / `templ` / Rails / Laravel:** Basecoat has zero JS coupling to Jinja/Nunjucks; emit the exact semantic HTML + `data-*` + `aria-*` in Section 2 directly.

---

## 2. Complete Component Catalog (67 Entries + 4 Utilities + 21 AI Elements)

**Mode legend:** `CSS` = stylesheet only · `Native` = native HTML behavior (`<dialog>`, `<details>`, `<hr>`) · `JS` = requires `all.min.js` or `basecoat.min.js` + named script · `JS (opt)` = works without JS, script enhances · `Ext JS` = requires external library + opt-in Basecoat script (NOT in `all.min.js`) · `Recipe` = no dedicated component CSS file.

### A. Actions, Triggers & Navigation (14)

| Component | Mode | Root & Hierarchy | Key `data-*` / ARIA / Notes |
|---|---|---|---|
| **Button** | `CSS` | `<button type="button\|submit" class="btn">` or `<a href class="btn">` | `data-variant="primary\|secondary\|outline\|ghost\|link\|destructive"` · `data-size="xs\|sm\|default\|lg\|icon\|icon-xs\|icon-sm\|icon-lg"` · `data-icon="inline-start\|inline-end"`. Icon-only buttons **must** have `aria-label`. Flip directional SVGs in RTL. |
| **Button Group** | `CSS` | `<div class="button-group" role="group">` > buttons/links/inputs/nested group/`<hr role="separator">` | `data-orientation="vertical"` · `aria-label` on group. Can embed `.dropdown-menu`, `.popover`, `.select`. |
| **Toggle** | `CSS` | `<label class="btn">` > `<input type="checkbox">` + text/icon | Native checkbox semantics (not `aria-pressed`). Icon-only needs `aria-label` on `<input>`. Uses `data-variant="outline\|ghost"`, `data-size="sm\|default\|lg"`. |
| **Toggle Group** | `CSS` | `<fieldset>` > `<legend>` + wrapper > `<label class="btn">` > `<input type="checkbox\|radio">` | Native radio arrow keys / checkbox Space. Selected radio cannot be unchecked by clicking again. Disable via `<fieldset disabled>`. |
| **Breadcrumb** | `CSS` | `<nav class="breadcrumb" aria-label="Breadcrumb">` > `<ol>` > `<li>` > `<a>` / `<span aria-current="page">` | Separator `<li aria-hidden="true">` w/ SVG (`data-rtl-flip`). Overflow menu embeds `.dropdown-menu`. |
| **Dropdown Menu** | `JS` (`dropdown-menu.js`) | `<div class="dropdown-menu">` > `<button aria-haspopup="menu" aria-controls aria-expanded>` + `<div data-popover aria-hidden="true">` > `<div role="menu" aria-labelledby>` | Items: `role="menuitem\|menuitemcheckbox\|menuitemradio"` (+ `aria-checked`, `<span data-indicator>`), `role="group"` + `<div data-group-label aria-hidden="true">`, `<hr role="separator">`, `data-inset`, `data-variant="destructive"`, `aria-disabled="true"`, `<kbd>`. Popover: `data-side="top\|right\|bottom\|left\|inline-start\|inline-end"`, `data-align="start\|center\|end"`. **No submenus.** Inline-positioned. |
| **Context Menu** | `JS` (`context-menu.js`) | `<div class="context-menu">` > `<div tabindex="0" aria-controls>` + `<div role="menu" popover="manual" hidden>` | Uses same item roles/`data-indicator`/`data-inset` as Dropdown Menu. Opens on right-click, `Shift+F10`, or Menu key. Native popover escapes ancestor clipping. |
| **Menubar** | `JS` (`menubar.js`) | `<div class="menubar" role="menubar" aria-label>` > `<div role="none">` > `<button role="menuitem">` + `<div role="menu" data-popover>` | Single Tab stop; Left/Right switch open menus (RTL-aware), Home/End, Escape. Panel links/buttons use `tabindex="-1"`. **No nested submenus.** Not for site nav (use Navigation Menu). |
| **Navigation Menu** | `JS` (`navigation-menu.js`) | `<nav class="navigation-menu" aria-label="Main navigation">` > `<ul>` > `<li>` > `<a>` OR (`<button aria-controls aria-expanded>` + `<div data-popover aria-hidden="true" inert>`) | **v1.4.3 breaking:** `<div data-popover>` must sit inside the **same `<li>`** as its trigger. One dropdown level only. Trailing `<svg>` auto-rotates. Supports `data-side`, `data-align`. |
| **Pagination** | `Recipe` (`button.css`) | `<nav role="navigation" aria-label="pagination">` > `<ul>` > `<li>` > `<a class="btn" data-variant="ghost\|outline" data-size="icon">` | Active page uses `aria-current="page"`. Ellipsis inside non-interactive `<div>` (`aria-hidden="true"`). No dedicated CSS file. |
| **Sidebar** | `JS` (`sidebar.js`) | `<aside class="sidebar">` > `<nav aria-label>` > optional `<header>`, `<section class="scrollbar scrollbar-thin">` (`<div role="group">` > `<h3>` + `<ul>` + native `<details>`), optional `<footer>` | Direct sibling `<main>`. `data-side="left\|right"`, `data-initial-open="false"`, `data-initial-mobile-open="true"`, `data-breakpoint` (default `768`), `data-active="true"`, `data-keep-mobile-sidebar-open`, `aria-current="page"`. **v1.4.4:** mobile overlay does **NOT** set siblings `inert` (use **Sheet** for modal screen-reader isolation). Direct child `.sidebar > nav` scoped only. No rail/inset/floating variants. |
| **Tabs** | `JS` (`tabs.js`) / `CSS` (links) | Panels: `<div class="tabs">` > `<nav role="tablist" aria-label aria-orientation>` > `<button role="tab" aria-controls aria-selected tabindex="0\|-1">` + `<div role="tabpanel" aria-labelledby hidden>` | `data-variant="line"`. Links variant (v1.5.0, no JS): `<nav class="tabs">` > `<a aria-current="page">`. Disabled: `disabled` or `aria-disabled="true"`. Call `tabs.refresh()` after mutating tabs. |
| **Command** | `JS` (`command.js`) | Optional `<dialog class="command-dialog">` > `<div class="command">` > `<header>` (`<input type="text" role="combobox" aria-expanded="true" aria-controls aria-autocomplete="list">`) + `<div role="listbox" aria-orientation="vertical" data-empty="...">` | Options: `<div role="option">` (action) or `<a role="option">` (nav), `data-keywords`, `data-filter="manual"` (root/item), `data-force`, `data-keep-command-open`, `data-disabled="true"`, `aria-disabled="true"`, `<span data-shortcut>`, `<span data-indicator data-checked="true">`. Give `<dialog>` `aria-label`/`aria-labelledby`. |
| **Theme Switcher** | `JS` (`basecoat.js`) | `<button class="btn" data-variant="outline" data-size="icon-sm" data-tooltip="Toggle dark mode">` + `sr-only` sun/moon labels | Calls `window.basecoat.theme.toggle()` (wire via `addEventListener`, not inline `onclick`, under strict CSP). Composes `button.css` + `tooltip.css`. |

### B. Forms & Inputs (14)

| Component | Mode | Root & Hierarchy | Key `data-*` / ARIA / Notes |
|---|---|---|---|
| **Label** | `CSS` | `<label class="label" for="...">` | Pair with every native control; supports `dir="rtl"`. |
| **Input** | `CSS` | `<input class="input" type="...">` | Styled automatically inside `.field`. Invalid: `aria-invalid="true"`. Uses `text-base` below `md` to stop iOS auto-zoom (except Lyra/Mira). |
| **Textarea** | `CSS` | `<textarea class="textarea">` | Auto-styled inside `.field`. Use `aria-invalid="true"` and native `disabled`. |
| **Checkbox** | `CSS` | `<input type="checkbox" class="input">` | Invalid: `aria-invalid="true"` + `data-invalid` on `.field`. Table selection recipes use `data-checkbox-table`, `data-state="selected"`. |
| **Radio Group** | `CSS` | `<fieldset class="fieldset">` or `<div role="radiogroup">` > `<input type="radio" class="input">` + `<label>` | Choice card (v1.4.3): `<label>` > direct `<span class="field" data-orientation="horizontal">`. Bare `<label><input>` is NOT card-styled. |
| **Switch** | `CSS` | `<div role="group" class="field" data-orientation="horizontal">` > `<input type="checkbox" role="switch" class="input">` + `<label>` | `data-size="sm"`, `data-disabled="true"`, `data-invalid="true"` (+ `aria-invalid="true"` on input). Immediate effect only — not for deferred form saves. |
| **Slider** | `JS` (`range.js`) | `<input type="range" class="input" aria-label="...">` | `range.js` syncs filled track + form reset. Native single-thumb horizontal only (no multi-thumb/vertical). |
| **Native Select** | `CSS` | `<select class="select">` > `<option>` / `<optgroup>` | `data-size="sm"`, `aria-invalid="true"`. Prefer for mobile pickers, simple 5–12 option forms, zero JS. |
| **Select** | `JS` (`select.js`) | `<div class="select" data-placeholder="...">` > `<button type="button" aria-haspopup="listbox" aria-expanded aria-controls>` + `<div data-popover aria-hidden="true">` > `<div role="listbox" aria-orientation="vertical" aria-labelledby>` + `<input type="hidden" name>` | Options: `<div role="option" data-value="..." data-label="...">`, `role="group"` + `<span data-group-label>`, `<hr role="separator">`. Multi: `aria-multiselectable="true"` on listbox, `data-close-on-select="true"`, `data-format="object"`. Runtime adds `combobox` role. Space picks, Tab commits single & closes, typeahead enabled. No search header (use Combobox). |
| **Combobox** | `JS` (`combobox.js`) | `<div class="combobox">` > `<input type="text" role="combobox" autocomplete="off" aria-autocomplete="list" aria-expanded="false" aria-controls>` + `<div data-popover aria-hidden="true">` > `<div role="listbox" data-empty="...">` + `<input type="hidden" name>` | **v1.x input-first:** visible input filters; hidden input submits string (single) or JSON array (multiple). Multi uses `aria-multiselectable="true"` (NOT removed `data-multiple`). Flags: `data-auto-highlight="true"`, `data-close-on-select="true"`, `data-format="object"`, `data-filter="manual"`, `data-clear` (+ `<button data-clear>`), `data-keywords`, `data-force`. Escape closes popup without closing enclosing `<dialog>`. |
| **Input Group** | `CSS` | `<div class="input-group">` > control (`<input>`/`<textarea>`/`<select>`/`[data-control]`) + addons (`<span>`, `<svg>`, `<kbd>`, `<button>`, `<div role="group">`) | `data-orientation="vertical"` (uses `<header>`/`<footer>` addon rows), `data-align="start\|end"`. Compact icon button: `data-size="icon-xs"`. |
| **Input OTP** | `JS` (`input-otp.js`) | `<div class="input-otp">` > `<input type="text" class="input" maxlength="N" name>` + `<div aria-hidden="true">` > `<div>` > `<span>` × N | Use `type="text"` (preserves leading zeros). Total `<span>` count must equal `maxlength`. `data-filter` enforces `pattern`. Degrades to plain input without JS. Call `el.refresh()` after programmatic `.value`. |
| **Field** | `CSS` | `<fieldset class="fieldset">` (`<legend>`, `<p>`) or `<div role="group" class="field">` (`<label>`, control, `<p>` hint/error) | `data-orientation="horizontal\|responsive"`, `data-variant="label"` (on `<legend>`), `data-invalid`, `data-disabled="true"`. `.field-separator` wraps `<hr role="separator">` + `<span>`. **Put `aria-invalid="true"` on the control, not only `.field`.** Add `role="alert"` on dynamic errors; link static errors with `aria-describedby`. |
| **Questionnaire** | `Recipe` (inline JS) | `<form class="questionnaire" data-shortcuts="letters\|numbers">` > `<output>`, `<fieldset data-required\|data-optional>`, `<footer>` (`data-previous`, `data-skip`, `data-next`) | Multi-step wizard pattern. Uses `aria-keyshortcuts`, `form.noValidate = true` to reveal failing step before native reporting; demo submits to `#toaster`. Copyable example, no library script. |

### C. Dates, Data & Display (15)

| Component | Mode | Root & Hierarchy | Key `data-*` / ARIA / Notes |
|---|---|---|---|
| **Calendar** | `Ext JS` (`date-picker.js` + **Flatpickr**) | `<div class="calendar">` > `<input hidden>` | `data-fixed-weeks`. Load Flatpickr before Basecoat; npm assigns default export to `window.flatpickr`. API: `basecoat.calendar(el, opts)`, `instance.setDate(d, true)`. Fires `basecoat:initialized`. Gregorian only. |
| **Date Picker** | `Ext JS` (`date-picker.js` + **Flatpickr** + `popover.js`) | `<div class="date-picker">` > 1–2 `<input type="date">` + `.popover` (`button[aria-haspopup="dialog"]` + `div[data-popover][role="dialog"]` > `.calendar` > `<input hidden>`) | **NOT in `all.min.js`.** Range = 2 `<input type="date">` (start/end); unfinished range submits empty end. `data-stay-open`, `data-empty`, `data-date-format`, `data-month-selector-type="dropdown"`, `data-shorthand-current-month="true"`. Fires native `input`/`change` + `basecoat:initialized`. |
| **Table** | `CSS` | `<div class="table-container">` > `<table class="table">` (`<caption>`, `<thead>`, `<tbody>`, `<tfoot>`) | **Clip warning:** `.table-container` scrolls horizontally and **clips inline `.popover`/`.dropdown-menu`/`.select`/`.tooltip`**. Keep overlays outside `.table-container` or omit wrapper when non-scrolling. Use `text-end tabular-nums` on numbers. |
| **Data Table** | `Ext JS` (`simple-datatables`) | `div[data-payments-example]` > controls (`input[type="search"]`, `.dropdown-menu` column toggles) + `.table-container > table.table` + pagination/count footer | Example recipe pairing Basecoat controls with client-side `simple-datatables`. If sorting/filtering/paging happens on the server (HTMX/SSR), use plain **Table**. |
| **Card** | `CSS` | `<div class="card">` > `<header>` (`<h2>`/`<h3>`, `<p>`, optional `.card-action`), `<div>` body, optional `<footer>` | `data-size="sm"` for denser layout. Use `<menu class="card-action">` for command lists. Avoid nesting `.card > .card`. |
| **Item** | `CSS` | `<ul class="item-group" role="list">` > `<li class="item">` (or `<article>` / `<a>`) > `<figure>`, `<section>` (`<h2>`–`<h4>`, `<p>`), trailing `<div>` | `data-variant="outline\|muted"`, `data-size="sm\|xs"`. Place `<a>` inside `<li>` to keep link semantics. Use **Field** for form controls, **Item** for display/action rows. |
| **Avatar** | `CSS` | `<div class="avatar-group">` > `<span class="avatar">` > `<img>` + fallback `<span>` + optional `<span class="avatar-badge">` | `data-size="sm\|lg"`. Group end count: `<span data-count>`. Provide meaningful `alt` (or `aria-hidden="true"` when purely decorative beside name). |
| **Badge** | `CSS` | `<span class="badge">` | `data-variant="secondary\|outline\|ghost\|link\|destructive"`, `data-icon="inline-start\|inline-end"`. Use `role="status"` when dynamically updating. |
| **Marker** | `CSS` | `<div\|a\|button class="marker">` > optional `<svg aria-hidden="true">` + `<span>` | `data-variant="separator\|border"`. Labeled separator needs no `role="separator"`. Add `role="status"` only for live updates; pair `.shimmer` for ongoing work. |
| **Kbd** | `CSS` | `<kbd class="kbd">⌘K</kbd>` | Direction-neutral keycap; use logical spacing utilities around groups. |
| **Code Block** | `JS (opt)` (`code-block.js`) | `<div class="code-block">` > optional `<header>`, `<pre class="scrollbar" aria-label tabindex="0">` > `<code>`, optional `<footer>` | `data-copy` on copy button, `data-wrap` / `data-line-numbers` on `<pre>`, `data-size="sm"`. Always reads LTR. Clipboard API requires HTTPS/localhost; announces failures without faking success. |
| **Chart** | `Ext JS` (`chart.js` + **Chart.js**) | `<canvas role="img" aria-label="...">` | **Beta API** — NOT in `all.min.js`. `basecoat.chart(selector, config)` wraps canvas in `.chart` (`aspect-video`). Legend is display-only by default. Always supply text summary or data table alternative. |
| **Empty** | `CSS` | `<section class="empty">` > `<header>` (`<figure>`, `<h2>`–`<h4>`, `<p>`) + `<div>`/`<footer>` | Decorative icons get `aria-hidden="true"`. |
| **Separator** | `Native` (`base.css`) | `<hr role="separator" />` (or `role="none"` when decorative) | Vertical: `<hr role="separator" aria-orientation="vertical" />` (1px logical inline-start border filling row height). No dedicated CSS file. |
| **Typography** | `CSS` (`typeset.css`) | `<article class="typeset">` (`typeset-docs`, `typeset-chat`, `typeset-scroll`) | Opt-in prose/Markdown stylesheet; opt out subtree with `data-not-typeset` or `.not-typeset`. Does NOT set `max-width` — layout owns measure. |

### D. Overlays, Feedback & Loading (12)

| Component | Mode | Root & Hierarchy | Key `data-*` / ARIA / Notes |
|---|---|---|---|
| **Dialog** | `Native` (`dialog.css`) | `<dialog class="dialog" aria-labelledby aria-describedby>` > `<div>` > `<header>`, `<section>`, `<footer>`, close `<button aria-label="Close dialog">` | Open/close via `el.showModal()` / `el.close()`. Native focus trap, inert backdrop, Escape close, CSS scroll lock (`html:has(:is(.dialog,.alert-dialog):modal)`). `data-backdrop-press="true\|false"` guards drag-out backdrop close (fixed v1.1.0). |
| **Alert Dialog** | `Native` (`dialog.css`) | `<dialog class="alert-dialog" role="alertdialog" aria-labelledby aria-describedby>` > `<div>` > `<header>` (opt `<figure>`, `<h2>`, `<p>`) + `<footer>` | `data-size="sm"` (compact centered layout). Omit close button & backdrop-click close so user chooses an explicit action. |
| **Drawer** | `JS` (`drawer.js`) | `<dialog class="drawer" aria-labelledby aria-describedby>` > `<div>` > `<header>`, `<section>`, `<footer>` | `data-side="top\|right\|bottom\|left"` (default `bottom`). Native modal `<dialog>`. No swipe-to-close, snap points, or drag handles. Bottom drawer tracks visual viewport above mobile keyboard (v1.4.0). |
| **Sheet** | `JS` (`drawer.js`) | `<dialog class="sheet" aria-labelledby aria-describedby>` > `<div>` > `<header>`, `<section tabindex="0" aria-label>`, `<footer>`, optional close `<button>` | `data-side="top\|right\|bottom\|left"` (default `right`). Shares `drawer.js` for backdrop click & animated close. Use instead of mobile Sidebar when modal `inert` isolation is required. |
| **Popover** | `JS` (`popover.js`) | `<div class="popover">` > `<button type="button" aria-expanded="false" aria-controls>` + `<div data-popover aria-hidden="true">` | `data-side="top\|right\|bottom\|left\|inline-start\|inline-end"`, `data-align="start\|center\|end"`. Closed panel starts `inert`. Tabbing out closes & keeps focus on next control; Escape closes inner popup only; `[autofocus]` receives focus on open. `el.refresh()` syncs `inert`. Inline-positioned. |
| **Hover Card** | `CSS` | `<span\|div class="hover-card">` > `<a href>`/`<button>` + `<span\|div data-popover>` | CSS-only; use `<span>` inline or `w-fit` block. Supports `data-side`, `data-align`. Never hide essential data here (unusable on touch). |
| **Tooltip** | `CSS` | Element with `data-tooltip="Short hint"` | `data-side` (default `top`), `data-align` (default `center`). **Single-line ellipsis**, visual hint only — icon-only controls still **require `aria-label`**. Appears on hover & keyboard focus. |
| **Alert** | `CSS` | `<div class="alert">` > opt `<svg>`, `<h2>`, opt `<p>`/`<div>`, opt `<footer>` | `data-variant="destructive"` (errors). Inline links underlined. Use inside `<dialog>` for errors instead of corner `.toast`. |
| **Toast** | `JS` (`toast.js`) | `<ol class="toaster" role="list" aria-label="Notifications" data-align="start\|center\|end">` > `<li class="toast" data-category data-duration>` > `<div class="toast-content" role="status\|alert" aria-atomic="true">` | **Single global toaster only** (`if (toaster?.isConnected) return;`). Categories: `success`, `info`, `warning`, `error` (`role="alert"`, 5000ms), `loading` (`-1` sticky); default 3000ms. 3-toast stack; hover/focus expands & pauses; swipe-dismiss. **Escapes text by default** (v1.1.0); `html: true`, `icon`, `onclick` are raw. API: `toaster.toast(cfg)`, `toaster.closeAll()`, `toast.close()`, `toast.update(changes)`. Auto-initializes appended backend/HTMX `<li>`. |
| **Progress** | `CSS` | `<div class="progress" role="progressbar" aria-label aria-valuenow aria-valuemin aria-valuemax>` > `<span style="width: 60%">` | Width must match `aria-valuenow`. Supports `dir="rtl"`. |
| **Skeleton** | `CSS` | `<div class="skeleton h-4 w-48">` | Sizing via Tailwind utilities; honors `prefers-reduced-motion`. |
| **Spinner** | `Recipe` | `<svg role="status" aria-label="Loading" class="animate-spin lucide lucide-loader-circle size-4">` | Pure HTML + Tailwind utility; no dedicated CSS file. `role="status"` + `aria-label` required. |

### E. Layout, Disclosure & Conversation (12)

| Component | Mode | Root & Hierarchy | Key `data-*` / ARIA / Notes |
|---|---|---|---|
| **Accordion** | `JS` (`accordion.js`) | `<section class="accordion">` > `<details>` > `<summary>` + `<section>` | `data-multiple` allows >1 open; omit for exclusive mode. `aria-disabled="true"` on `<details>` blocks toggle. Add `transition-details` on `<details>` to animate height. |
| **Collapsible** | `Native` | `<details>` > `<summary class="btn">` + content | Pure browser open/close (no JS, instant unless `transition-details` added). |
| **Carousel** | `JS (opt)` (`carousel.js`) | `<div class="carousel" role="region" aria-roledescription="carousel" aria-label>` > `<ul class="scrollbar" role="list" aria-label="Slides" tabindex="0">` (`<li>`) + optional Prev/Next `<button hidden>` | Native scroll-snap (no Embla, autoplay, looping, or mouse drag). `data-orientation="vertical"`. Arrow keys respect RTL; hides scrollbar when controls init. |
| **Resizable** | `JS` (`resizable.js`) | `<div class="resizable">` > `<div id="p1">` + `<div role="separator" aria-controls="p1" aria-label>` + `<div>` (or nested `.resizable`) | Exactly 3 direct children. `--resizable-size` (`0–100`, default `50`). `aria-valuenow` overrides default; `aria-valuemin`/`aria-valuemax` set limits; `aria-orientation="horizontal"` stacks vertically. Arrows step 5%, Home/End hit limits. Closed panel is `inert`. API: `group.setSize(pct)`, `group.refresh()`. |
| **Scroll Area** | `CSS` | `<div class="scrollbar overflow-y-auto" role="region" tabindex="0" aria-label>` | Always make viewport focusable (`tabindex="0"`) with label for keyboard scrolling. Add `scrollbar-thin` for compact track. |
| **Aspect Ratio** | `Recipe` | `<div class="aspect-video overflow-hidden">` > `<img class="size-full object-cover">` | Pure Tailwind utilities; no dedicated CSS file. |
| **Direction** | `Native` | `dir="rtl"` on `<html>` or region, `dir="auto"` on user content | Pair with logical utilities (`ps-*`, `pe-*`, `ms-*`, `me-*`, `start-*`, `end-*`, `text-start`, `text-end`). |
| **Attachment** | `CSS` | `<ul class="attachment-group" role="list" aria-label>` > `<li class="attachment">` > opt `<figure>`, `<section>`, action `<button>`/`<a>` | `data-orientation="vertical"`, `data-state="idle\|uploading\|processing\|error\|done"`, `data-size="sm\|xs"`. Uses `shimmer.css` on uploading/processing titles. Move focus to next item or file input on removal. |
| **Bubble** | `CSS` | `<div class="bubble">` (first child = content, opt second `<div>` = reactions) · `.bubble-group` | `data-align="end"`, `data-variant="secondary\|muted\|tinted\|outline\|ghost\|destructive"`. Conversation list: `<ol role="list">` inside named `role="log"`; sender labels in `sr-only`. Avatars/timestamps sit outside `.bubble`. |
| **Message** | `CSS` | `<ol class="message-group" role="list" aria-label="Conversation">` > `<li class="message">` > opt `<span class="avatar">`, content `<div>` (`<header>`, `.bubble`/`.bubble-group`/`.attachment`, `<footer>`) | `data-align="end"`. Layout only; app owns delivery/retry. Include sender text (`sr-only` if hidden). |
| **Message Scroller** | `Recipe` (inline JS) | `section` (scroll container) > `div[role="log" aria-relevant="additions" aria-busy]` > `.message`/`.marker`/`.bubble` | Copyable streaming-chat anchor recipe (`overflow-anchor: none`, `scrollbar-gutter: stable`). No package script. |
| **Trace** | `CSS` | `<ol class="trace" role="list" aria-label="Activity">` > `<li>` > `<p\|a\|button class="trace-line">` or `<details><summary class="trace-line">` | Supports nested `<ol class="trace">` and `.code-block[data-size="sm"]`. Add `transition-details` for animated expand. |

### F. Utilities (4) & AI Elements (21, added v1.5.0)

- **Utilities** (`https://basecoatui.com/utils/*.md`):
  - `transition-details` — add to `<details>` to animate disclosure height (included in full bundles or `accordion.css`/`sidebar.css`/`trace.css`; respects reduced motion).
  - `scrollbar` / `scrollbar scrollbar-thin` — themed native scrollbar (`scrollbar.css`; **`scrollbar-sm` removed in v1.2.0**).
  - `scroll-fade` — scroll-driven edge-fade mask (disabled on focus / forced-colors; RTL-aware; graceful fallback).
  - `shimmer` — text highlight sweep (`shimmer.css`; `--shimmer-duration` default `2s`, `--shimmer-color`, `--shimmer-spread`, `--shimmer-angle`; static in reduced-motion / forced-colors).
- **AI Elements** (index verified in `llms.txt`, pages not individually fetched; copyable compositions under `https://basecoatui.com/ai-elements/<slug>.md`): `chain-of-thought`, `chat`, `checkpoint`, `confirmation`, `context`, `file-tree`, `inline-citation`, `message`, `model-selector`, `plan`, `prompt-input`, `queue`, `reasoning`, `sources`, `stack-trace`, `subagent`, `suggestion`, `task`, `terminal`, `test-results`, `tool`.

### G. JS Instance API Cheat-Table

| Component | Instance Methods / Properties | Events |
|---|---|---|
| `select` | `.value`, `.selected`, `.open()`, `.close()`, `.togglePopover()`, `.select(v)` / `.selectByValue(v)`, `.deselect(v)`, `.toggle(v)`, `.selectAll()`, `.selectNone()`, `.refresh()` | `change` (`detail.value`, `detail.selected`) |
| `combobox` | `.value`, `.selected`, `.setValue(v)`, `.clear()`, `.close()`, `.select(v)` / `.selectByValue(v)`, `.deselect(v)`, `.toggle(v)`, `.selectAll()`, `.selectNone()`, `.refresh()` | `change` (`detail.value`, `detail.selected`) |
| `command` | `.refresh()` | native click / link nav |
| `dropdown-menu` | `.open()`, `.close()`, `.toggle()`, `.refresh()` | — |
| `context-menu` | `.open()`, `.close()`, `.refresh()` | — |
| `menubar` | `.close()`, `.refresh()` | — |
| `tabs` | `.select(tab)`, `.refresh()` | — |
| `sidebar` | `.open()`, `.close()`, `.toggle()` | `basecoat:initialized` |
| `popover` | `.refresh()` (syncs `inert` state with `aria-hidden`) | `basecoat:initialized`, internal `basecoat:popover` |
| `resizable` | `.setSize(percent)`, `.refresh()` | — |
| `input-otp` | `.refresh()` (after setting `.value` in JS) | native `input`, `change`, `reset` |
| `toast` / `toaster` | `toaster.toast(cfg)`, `toaster.closeAll()`, `toast.close()`, `toast.update(changes)` | `basecoat:initialized` |
| `calendar` | `basecoat.calendar(el, opts)`, `instance.setDate(date, triggerChange)` | `basecoat:initialized` |
| `date-picker` | native `input[type="date"]` value & events | `input`, `change`, `basecoat:initialized` |
| `chart` (beta) | `basecoat.chart(selector, config)` (Chart.js config) | — |

---

## 3. Three Full Working Tutorials

### Tutorial 1: Validated `.field` / `.fieldset` Form (Enabled Submit + Inline Errors)

No removed `.form` wrapper; visible `<label for>`, `aria-invalid="true"` directly on the failing control (not only `.field`), `aria-describedby` + `role="alert"` on dynamic errors, Submit **stays enabled** so users can trigger validation and read errors.

```html
<!-- Works identically in static HTML, Go html/template, Jinja, Rails, Laravel -->
<form id="api-key-form" action="/settings/keys" method="post" novalidate class="max-w-lg space-y-6">
  <fieldset class="fieldset">
    <legend data-variant="label">Create API key</legend>

    <div role="group" class="field" id="field-key-name">
      <label for="key-name">Key name</label>
      <input id="key-name" name="name" type="text" autocomplete="off" required minlength="3"
        aria-describedby="key-name-hint key-name-error" />
      <p id="key-name-hint">3–40 characters identifying the service using this key.</p>
      <p id="key-name-error" role="alert" class="text-destructive text-sm" hidden></p>
    </div>

    <fieldset class="fieldset" id="field-key-env" aria-describedby="key-env-error">
      <legend data-variant="label">Environment</legend>
      <div role="radiogroup" class="flex flex-col gap-2">
        <div role="group" class="field" data-orientation="horizontal">
          <input id="key-env-staging" name="environment" type="radio" class="input" value="staging" />
          <label for="key-env-staging" class="font-normal">Staging</label>
        </div>
        <div role="group" class="field" data-orientation="horizontal">
          <input id="key-env-prod" name="environment" type="radio" class="input" value="production" />
          <label for="key-env-prod" class="font-normal">Production</label>
        </div>
      </div>
      <p id="key-env-error" role="alert" class="text-destructive text-sm" hidden></p>
    </fieldset>

    <div role="group" class="field" data-orientation="horizontal">
      <input id="key-readonly" name="readonly" type="checkbox" class="input" value="1" />
      <section>
        <label for="key-readonly" class="font-normal">Read-only scope</label>
        <p>Restricts this key to GET endpoints.</p>
      </section>
    </div>
  </fieldset>

  <div id="key-form-summary" class="alert" data-variant="destructive" role="alert" hidden>
    <h2>Fix the highlighted fields before creating the key.</h2>
  </div>

  <!-- Enabled Submit: never disable submit to hide validation rules -->
  <div class="flex justify-end gap-2">
    <a href="/settings/keys" class="btn" data-variant="outline">Cancel</a>
    <button type="submit" class="btn">Create key</button>
  </div>
</form>

<script>
  const form = document.getElementById("api-key-form");
  const summary = document.getElementById("key-form-summary");
  const nameInput = document.getElementById("key-name");
  const nameField = document.getElementById("field-key-name");
  const nameErr = document.getElementById("key-name-error");
  const envField = document.getElementById("field-key-env");
  const envErr = document.getElementById("key-env-error");
  const envRadios = [...form.querySelectorAll('input[name="environment"]')];

  const setFieldError = (controls, field, err, msg) => {
    for (const el of controls) {
      if (msg) el.setAttribute("aria-invalid", "true"); // must sit on control itself
      else el.removeAttribute("aria-invalid");
    }
    field.toggleAttribute("data-invalid", Boolean(msg));
    err.textContent = msg;
    err.hidden = !msg;
  };

  form.addEventListener("submit", (event) => {
    const nameMsg = nameInput.value.trim().length >= 3 ? "" : "Enter at least 3 characters for the key name.";
    const envMsg = envRadios.some((r) => r.checked) ? "" : "Select an environment.";
    setFieldError([nameInput], nameField, nameErr, nameMsg);
    setFieldError(envRadios, envField, envErr, envMsg);

    const firstInvalid = nameMsg ? nameInput : envMsg ? envRadios[0] : null;
    summary.hidden = !firstInvalid;
    if (firstInvalid) {
      event.preventDefault();
      firstInvalid.focus();
    }
  });
</script>
```

### Tutorial 2: SSR Dashboard Shell (`.sidebar` + `.table` w/ `tabular-nums` + HTMX Swap)

Direct `.sidebar > nav` child, no overlay menus inside `.table-container` (prevents clipping), `tabular-nums` on every numeric column, CSP-safe toggle listener, and HTMX `historyRestore` re-initialization (`{ force: true }`).

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Invoices — Ledger</title>
  <link rel="stylesheet" href="/assets/app.css" />
  <script src="/assets/theme-init.js"></script><!-- synchronous: reads localStorage.themeMode -->
  <script src="/assets/js/all.min.js" defer></script>
  <script src="/assets/htmx.min.js" defer></script>
  <script src="/assets/dashboard.js" defer></script>
</head>
<body>
  <aside id="app-sidebar" class="sidebar" data-side="left" data-breakpoint="768">
    <nav aria-label="Workspace navigation">
      <header class="flex items-center justify-between px-3 py-2">
        <a href="/" class="font-semibold">Ledger</a>
      </header>
      <section class="scrollbar scrollbar-thin">
        <div role="group" aria-labelledby="nav-ops">
          <h3 id="nav-ops">Operations</h3>
          <ul>
            <li><a href="/invoices" aria-current="page">Invoices</a></li>
            <li><a href="/customers">Customers</a></li>
            <li>
              <details class="transition-details" open>
                <summary>Reports</summary>
                <ul>
                  <li><a href="/reports/aging">Aging</a></li>
                  <li><a href="/reports/tax">Tax summary</a></li>
                </ul>
              </details>
            </li>
          </ul>
        </div>
      </section>
      <footer class="p-3">
        <button type="button" id="theme-toggle" class="btn w-full" data-variant="outline" data-size="sm">
          Toggle color scheme
        </button>
      </footer>
    </nav>
  </aside>

  <main class="min-w-0 flex-1">
    <header class="flex items-center gap-3 border-b px-4 py-3">
      <button type="button" id="sidebar-toggle" class="btn" data-variant="outline" data-size="icon-sm"
        aria-controls="app-sidebar" aria-expanded="true" aria-label="Toggle navigation">
        <svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 12h18M3 6h18M3 18h18"/></svg>
      </button>
      <h1 class="text-lg font-semibold">Invoices</h1>
    </header>

    <div class="space-y-4 p-4">
      <form class="flex flex-wrap items-end gap-3"
        hx-get="/partials/invoices" hx-target="#invoices-table" hx-swap="outerHTML" hx-push-url="false">
        <div role="group" class="field">
          <label for="inv-q">Search</label>
          <input id="inv-q" name="q" type="search" class="w-56" placeholder="Customer or invoice ID" />
        </div>
        <div role="group" class="field">
          <label for="inv-status">Status</label>
          <select id="inv-status" name="status" class="select w-44">
            <option value="">All statuses</option>
            <option value="draft">Draft</option>
            <option value="sent">Sent</option>
            <option value="pending">Pending</option>
            <option value="paid">Paid</option>
            <option value="overdue">Overdue</option>
            <option value="void">Void</option>
          </select>
        </div>
        <button type="submit" class="btn" data-variant="outline">Apply</button>
      </form>

      <!-- HTMX replaces this whole fragment; no inline .popover/.dropdown-menu inside .table-container! -->
      <div id="invoices-table" class="table-container rounded-md border">
        <table class="table">
          <caption class="sr-only">Recent invoices</caption>
          <thead>
            <tr>
              <th>Invoice</th>
              <th>Customer</th>
              <th>Status</th>
              <th class="text-end">Amount</th>
              <th class="text-end"><span class="sr-only">Actions</span></th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td class="font-mono tabular-nums">INV-1042</td>
              <td>Northwind Freight</td>
              <td><span class="badge" data-variant="secondary">Paid</span></td>
              <td class="text-end font-medium tabular-nums">$1,480.00</td>
              <td class="text-end">
                <a href="/invoices/INV-1042" class="btn" data-variant="ghost" data-size="sm">View</a>
              </td>
            </tr>
          </tbody>
          <tfoot>
            <tr>
              <td colspan="3">Total</td>
              <td class="text-end font-semibold tabular-nums">$1,480.00</td>
              <td></td>
            </tr>
          </tfoot>
        </table>
      </div>
    </div>
  </main>
</body>
</html>
```

```js
// dashboard.js — CSP-safe wiring + HTMX re-initialization
document.getElementById("sidebar-toggle")?.addEventListener("click", () => {
  document.getElementById("app-sidebar")?.toggle();
});
document.getElementById("theme-toggle")?.addEventListener("click", () => {
  window.basecoat.theme.toggle();
});
// Cached HTMX history carries stale data-*-initialized flags — force: true tears down & rebinds cleanly
document.addEventListener("htmx:historyRestore", () => window.basecoat?.initAll({ force: true }));
document.addEventListener("htmx:afterSettle", () => window.basecoat?.initAll());
```

### Tutorial 3: `<dialog>` Confirmation + `.popover` / `.dropdown-menu` + Single Global `.toaster`

**Critical rule:** place the single `<ol class="toaster">` **outside** `<dialog>` (top-layer modals hide corner toasts AND `toast.js` refuses a second connected `.toaster`). Report errors occurring while `<dialog>` is open with an inline `.alert[data-variant="destructive"]` inside `<dialog>`.

```html
<!-- Trigger row: Popover + Dropdown Menu + Dialog trigger -->
<div class="flex items-center gap-2">
  <div class="popover">
    <button type="button" class="btn" data-variant="outline"
      aria-expanded="false" aria-controls="key-meta-popover">Key details</button>
    <div id="key-meta-popover" data-popover data-align="start" aria-hidden="true" class="w-64">
      <header>
        <h3 class="font-medium">prod-ingest-02</h3>
        <p class="text-muted-foreground text-sm tabular-nums">Last used 2026-12-28 09:14 UTC</p>
      </header>
    </div>
  </div>

  <div class="dropdown-menu">
    <button type="button" id="row-actions-btn" class="btn" data-variant="outline"
      aria-haspopup="menu" aria-controls="row-actions-menu" aria-expanded="false">Actions</button>
    <div data-popover data-align="end" aria-hidden="true" class="w-48">
      <div role="menu" id="row-actions-menu" aria-labelledby="row-actions-btn">
        <a role="menuitem" href="/settings/keys/prod-ingest-02">Inspect logs</a>
        <hr role="separator" />
        <button type="button" role="menuitem" data-variant="destructive" data-open-dialog="revoke-dialog">
          Revoke key
        </button>
      </div>
    </div>
  </div>
</div>

<!-- Native modal Alert Dialog — no close X, no backdrop close -->
<dialog id="revoke-dialog" class="alert-dialog" role="alertdialog"
  aria-labelledby="revoke-title" aria-describedby="revoke-desc">
  <div>
    <header>
      <h2 id="revoke-title">Revoke prod-ingest-02?</h2>
      <p id="revoke-desc">Requests using this key fail immediately with HTTP 401.</p>
    </header>
    <!-- Inline error slot for in-modal failures (NEVER a corner .toast inside <dialog>) -->
    <div id="revoke-error" class="alert" data-variant="destructive" role="alert" hidden>
      <h2 id="revoke-error-text"></h2>
    </div>
    <footer>
      <button type="button" class="btn" data-variant="outline" data-close-dialog="revoke-dialog">Cancel</button>
      <button type="button" class="btn" data-variant="destructive" id="confirm-revoke-btn">Revoke key</button>
    </footer>
  </div>
</dialog>

<!-- SINGLE global toaster OUTSIDE all <dialog> elements -->
<ol id="toaster" class="toaster" role="list" aria-label="Notifications" data-align="end"></ol>

<script>
  const dialog = document.getElementById("revoke-dialog");
  const errorBox = document.getElementById("revoke-error");
  const errorText = document.getElementById("revoke-error-text");
  const toaster = document.getElementById("toaster");

  document.querySelectorAll("[data-open-dialog]").forEach((btn) => {
    btn.addEventListener("click", () => {
      errorBox.hidden = true;
      document.getElementById(btn.dataset.openDialog)?.showModal();
    });
  });
  document.querySelectorAll("[data-close-dialog]").forEach((btn) => {
    btn.addEventListener("click", () => document.getElementById(btn.dataset.closeDialog)?.close());
  });

  document.getElementById("confirm-revoke-btn")?.addEventListener("click", async () => {
    const res = await fetch("/api/keys/prod-ingest-02", { method: "DELETE" }).catch(() => null);
    if (!res?.ok) {
      // Keep user in modal with concrete inline alert instead of an invisible corner toast
      errorText.textContent = "Key was not revoked (server error). Try again.";
      errorBox.hidden = false;
      return;
    }
    dialog.close();
    // Safe post-close toast: text is escaped by default (do not pass html: true with server/user strings)
    const t = toaster.toast({ category: "loading", title: "Propagating revocation…" });
    setTimeout(() => t?.update({ category: "success", title: "prod-ingest-02 revoked", duration: 4000 }), 800);
  });
</script>
```

---

## 4. `WRONG -> RIGHT` Agent Mistakes Table

| `WRONG` | `RIGHT` | Why |
|---|---|---|
| `<button class="btn btn-outline btn-sm">` | `<button type="button" class="btn" data-variant="outline" data-size="sm">` | v0 modifier classes removed in v1.0; use `data-variant` / `data-size` |
| `<form class="form">` | `<fieldset class="fieldset">` + `.field` / `.label` / `.input` | `.form` selector was removed in v1.0.0 |
| Importing `basecoat-css/vega` + `basecoat-css/maia` | Import Tailwind v4 + **exactly one** style bundle | Style packs are standalone; layering breaks radii/states/borders |
| Loading CSS only for `.select`, `.combobox`, `.tabs`, `.dropdown-menu`, `.popover`, `.sidebar`, `.toaster`, `.accordion`, `.drawer`, `.sheet`, `.command`, `.resizable`, `.menubar`, `.context-menu`, `.navigation-menu`, `.input-otp`, `input[type="range"]` | Load `all.min.js` (or `basecoat.min.js` + each component script); add `chart.js`/`date-picker.js` separately | Those controls need JS initialization; `chart.js` & `date-picker.js` are NOT in `all.min.js` |
| `document.dispatchEvent(new CustomEvent("basecoat:toast", ...))` | `document.getElementById("toaster")?.toast(config)` / `sidebar.toggle()` / `window.basecoat.theme.toggle()` | Document command events removed in v1.0.0 |
| Skipping `initAll({ force: true })` on `htmx:historyRestore` | Call `initAll({ force: true })` on history/cache restores, `initAll()` after manual swaps | Restored HTML retains stale `data-*-initialized` flags; components appear dead |
| Putting `<ol class="toaster">` inside `<dialog>` or mounting 2 toasters | One global `<ol class="toaster">` outside `<dialog>`; use inline `.alert` inside modals | Native modal top layer hides global toasts; `toast.js` ignores a 2nd toaster while first `isConnected` |
| `<div class="combobox" data-multiple>` | `<div role="listbox" aria-multiselectable="true">` inside `.combobox` | `data-multiple` removed in v1.0; `aria-multiselectable="true"` drives chips |
| Navigation Menu `<div data-popover>` outside `<li>` | Nest `<div data-popover>` inside the **same `<li>`** as its trigger button | v1.4.3 dropped the shared-panel structure; old markup fails to initialize |
| `<dialog class="dialog">` with no `aria-labelledby` | Add `aria-labelledby="title-id"` (+ `aria-describedby="desc-id"`) | Native `<dialog>` lacks an accessible name without it |
| `<button class="btn" data-size="icon" data-tooltip="Delete">` | Add `aria-label="Delete"` alongside `data-tooltip` | CSS tooltips are visual hints (v1.4.0); never rely on them as accessible names |
| `data-invalid` only on `.field` wrapper | Put `aria-invalid="true"` on the `<input>`/`<select>`/`<textarea>` **and** `data-invalid` on `.field` | Focus/error styling and screen readers inspect `aria-invalid` on the control |
| `<button type="submit" disabled>` until valid | Keep Submit enabled; validate on submit with inline `role="alert"` errors | Disabled submit hides why a form cannot proceed |
| `.dropdown-menu` / `.popover` / `.select` inside `.table-container` | Place overlay menus outside `.table-container` or drop wrapper if non-scrolling | `.table-container` horizontal overflow clips positioned overlays |
| `<div class="scrollbar-sm">` | `<div class="scrollbar scrollbar-thin">` | `scrollbar-sm` was removed in v1.2.0 |
| Expecting `<aside class="sidebar">` to make background `inert` on mobile | Use `<dialog class="sheet">` when modal `inert` screen-reader isolation is required | Mobile Sidebar `inert` behavior was reverted in v1.4.4 so dialogs/toasts stay usable |
| Overriding `--muted-foreground` only | Also override `--chevron-down-icon`, `--chevron-down-icon-50`, `--check-icon` + `--input` (`>=3:1`) | `base.css` hardcodes stock gray strokes in data-URIs and `1.26:1` `--input` |
| Passing user strings to `toast({ html: true })`, `icon`, or `action.onclick` | Leave default escaping (`html` omitted/`false`) and bind actions via `addEventListener` | `html: true`, `icon`, and `onclick` are injected as raw markup/JS (XSS + CSP break) |
| Inline `onclick="window.basecoat.theme.toggle()"` / `showModal()` under CSP | Bind handlers in an external JS file with `addEventListener` | Strict CSP (`script-src 'self'`) blocks inline event handler attributes |
| Play CDN `<script src=".../browser@4">` alone with Basecoat CDN | Add `@theme inline` color map + `border-color: var(--border)` after Basecoat (or use CLI build) | Play CDN misses custom tokens and resets borders to `currentColor` (#103) |

---

## 5. Source URL Index (Actually Fetched)

- **Core docs & indexes:** `https://basecoatui.com/llms.txt` · `https://basecoatui.com/introduction/` · `https://basecoatui.com/installation/` · `https://basecoatui.com/installation.md` · `https://basecoatui.com/customization.md` · `https://basecoatui.com/templates.md` · `https://basecoatui.com/typeset.md`
- **GitHub repo, manifest & raw source:** `https://raw.githubusercontent.com/hunvreus/basecoat/main/package.json` · `https://raw.githubusercontent.com/hunvreus/basecoat/main/CHANGELOG.md` · `https://raw.githubusercontent.com/hunvreus/basecoat/main/src/css/base/base.css` · `https://raw.githubusercontent.com/hunvreus/basecoat/main/src/css/components/dialog.css` · `https://raw.githubusercontent.com/hunvreus/basecoat/main/src/css/styles/lyra.css` · `https://raw.githubusercontent.com/hunvreus/basecoat/main/src/js/basecoat.js` · `https://raw.githubusercontent.com/hunvreus/basecoat/main/src/js/toast.js` · `https://raw.githubusercontent.com/hunvreus/basecoat/main/src/js/sidebar.js` · `https://raw.githubusercontent.com/hunvreus/basecoat/main/src/js/popover.js`
- **Component pages (`https://basecoatui.com/components/<slug>.md`, all 66 fetched):** `accordion`, `alert`, `alert-dialog`, `aspect-ratio`, `attachment`, `avatar`, `badge`, `breadcrumb`, `bubble`, `button`, `button-group`, `calendar`, `card`, `carousel`, `chart`, `checkbox`, `code-block`, `collapsible`, `combobox`, `command`, `context-menu`, `data-table`, `date-picker`, `dialog`, `direction`, `drawer`, `dropdown-menu`, `empty`, `field`, `hover-card`, `input`, `input-group`, `input-otp`, `item`, `kbd`, `label`, `marker`, `menubar`, `message`, `message-scroller`, `native-select`, `navigation-menu`, `pagination`, `popover`, `progress`, `questionnaire`, `radio-group`, `resizable`, `scroll-area`, `select`, `separator`, `sheet`, `sidebar`, `skeleton`, `slider`, `spinner`, `switch`, `table`, `tabs`, `textarea`, `theme-switcher`, `toast`, `toggle`, `toggle-group`, `tooltip`, `trace`
- **Utility pages (`https://basecoatui.com/utils/<slug>.md`, all 4 fetched):** `transition-details`, `scrollbar`, `scroll-fade`, `shimmer`
- **Search snippets consulted (not full-fetched):** `github.com/hunvreus/basecoat/releases/tag/1.0.0`, `issues/103`, `issues/133`, `issues/187`, `tailkits.com/components/basecoat-ui`, `deepwiki.com/hunvreus/basecoat/3.3-style-packs-and-theming`
