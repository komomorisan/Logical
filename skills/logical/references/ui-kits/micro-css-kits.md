# Micro CSS & Zero-Dependency HTML/CSS Kits — Reference Manual

Verified as of Dec 2026 — check local package.json / node_modules docs / official llms.txt before assuming newer APIs.

> **Companion guides (read alongside this manual):** [ui-unslop-workflow.md](../ui-unslop-workflow.md) (de-slop/redesign passes) · [design-md-contract.md](../design-md-contract.md) + [DESIGN.template.md](../../resources/DESIGN.template.md) (lock tokens) · [component-catalog.md](../component-catalog.md) + [confused-pairs.md](../confused-pairs.md) (widget choice) · [microcopy-and-noise.md](../microcopy-and-noise.md) (Delete Test) · [accessibility-semantics.md](../accessibility-semantics.md) · [responsive-layout.md](../responsive-layout.md) · [modern-web-platform-and-perf.md](../modern-web-platform-and-perf.md) · [runtime-verification.md](../runtime-verification.md) · [systematic-debugging.md](../systematic-debugging.md) · [convergence-protocol.md](../convergence-protocol.md) (zero-finding stop) · [open-source-ui-kits.md](../open-source-ui-kits.md) (other kits).

Unified manual for lightweight, CSS-first and minimal-JS HTML/CSS kits targeting static sites, internal tools, docs, SSR/HTMX apps, and prototypes. Skip heavy JS widget ecosystems (React Aria, MUI, Mantine, Ant Design, HeroUI) when server-rendered HTML, `<dialog>`, `<details>`, and `popover` cover the job.

---

## 1. Identity, Licenses, Sizes & Selection Matrix

| Kit | Package / Repo | Version (Dec 2026) | License | Size (min + gz) | JS Bundled | Dark Mode | Key Differentiator |
|---|---|---|---|---|---|---|---|
| **Oat** | `@knadh/oat` (`knadh/oat`) | `v1.1.1` (2026-12-21) | MIT | `~10 KB` total (`7 KB` CSS + `2.9 KB` JS) | 2.9 KB (`<ot-dropdown>`, `<ot-taginput>`, `<ot-upload>`, `<ot-tabs>` + sidebar/tooltip/toast) | Auto (`color-scheme: light dark` + `light-dark()`) | 26 semantic components, `@layer theme`, shadcn-like baseline; issues-only since Dec 21, 2026 |
| **µCSS** | `@digicreon/mucss` (`Digicreon/muCSS`) | `v2.0.0` | MIT | `~19 KB` (`/comparison`, early) / `~25 KB` (homepage v2) — measure local `dist/` | None | Auto + `[data-theme="light\|dark"]` | Independent Pico v2.1.1 fork; 20 themes, 11 roles, 3 densities, RTL, 12-col grid, 36+ components |
| **Bulma v1** | `bulma` (`jgthms/bulma`) | `v1.0.4` (Apr 2025) | MIT | **`~64.9–65.2 KB`** (`677,931 B` raw, `~36.3 KB` br); `themes` layer alone = `16.8 KB` gz | None | Auto + `[data-theme]` / `.theme-*` | Dart Sass (`@use`) + `--bulma-*` CSS vars; full class-based layout/component kit (**not** micro unless Sass-subsetted) |
| **Open Props** | `open-props` (`argyleink/open-props`) | `v1.7.23` (Jan 2026); `2.0.0-beta.4/.5` | MIT | `~7.7 KB` (`29,566 B` raw, `~6.3 KB` br) tokens-only | None | Opt-in packs (`normalize/dark`, `switch/*`) | Pure CSS custom properties + DTCG `2025.10` JSON; zero components unless opted in |
| **matcha.css** | `@lowlighter/matcha` (`lowlighter/matcha`) | `v3.0.0` (Sep 2025) | MIT | `~8.81 KB` default (`~5.59 KB` lite, `~3.43 KB` utils, `~1.94 KB` istanbul; README still says `~7 KB`) | None | Auto (`--light-*` / `--dark-*`) | Broadest classless element coverage + à la carte `@*` modules + zero `!important` |
| **Simple.css** | `simpledotcss` (`kevquirk/simple.css`) | `v2.3.7` (May 2025) | MIT | `~2.7 KB` (homepage cites `~10 KB` raw) | None | Auto (`prefers-color-scheme: dark`) | Classless + 2 opt-in classes (`.button`, `.notice`), `45rem` CSS Grid centered column |
| **MVP.css** | `mvp.css` (`andybrewer/mvp`) | `v1.18.0` (Sep 2026) | MIT | `~2.6 KB` (`10,264 B` raw; no `.min.css` published) | None | **Opt-in** (`<html color-mode="user">`) | Classless landing/MVP blocks via element combinators (`section aside`, `a b`) |
| **Chota** | `chota` (`jenil/chota`) | `v0.9.2` (`main/package.json`; GitHub Releases stop at `v0.8.1`) | MIT | `~3.0–3.5 KB` | None | Manual (`body.dark` + JS snippet) | 12-col fluid grid + small utility/nav/card/tab/tag set |

> Size notes: Oat and matcha figures come from official homepages; Bulma `v1.0.4` and Open Props `v1.7.23` come from Skeletonic / asoctemplates benchmarks (Apr–Oct 2026); Simple.css, MVP.css, and Chota gz figures come from LambdaTest measurements (Oct 2026). Always run `gzip -c <file> | wc -c` on your pinned build.

### Quick Selection Matrix by Job

| Job | Pick | Why | Not For X: Use Y |
|---|---|---|---|
| SSR / HTMX / Go / Rails admin tool needing tabs, dropdown, toast, dialog, tags, upload | **Oat** | Complete 26-component set in ~10 KB with native `<dialog>`/`popover` Web Components | Not for strict no-JS tabs/dropdowns or teams needing upstream PR merges: use **µCSS** |
| Zero-JS back-office, PHP/Python/SSR app wanting Pico-style HTML + 20 themes + density modes + RTL | **µCSS** | `data-density="compact\|comfortable"`, RTL mirroring, WCAG-computed theme generator, zero JS | Not for ultra-tiny `<5 KB` budgets: use **Simple.css** or **matcha.lite.css** |
| Large team familiar with classic Flexbox class grids, `.navbar`, `.card`, `.field`, Dart Sass theming | **Bulma v1** | Stable v1 CSS-var architecture, modular Sass imports, prebuilt `prefixed` / `no-dark-mode` variants | Not for zero-build `<15 KB` sites (full CSS is `~65 KB` gz): use **Oat** or **µCSS** |
| Bespoke CSS architecture needing consistent spacing, type, easing, shadow, radius, and color scales | **Open Props** | Sub-atomic `--*` tokens with DTCG `2025.10` resolver, zero class lock-in, shadow-DOM builds | Not for drop-in styled buttons/tables/forms: pair with your CSS or **Oat** |
| Markdown/docs/coverage report styling pure HTML elements including `<menu>`, `<meter>`, code blocks | **matcha.css** | Broadest native element coverage, à la carte `@*` CSS files, no `!important` | Not for multi-column app layouts/dashboards: use **Oat** or **µCSS** |
| Blog, personal site, README microsite, one-file doc | **Simple.css** | `2.7 KB` gz, auto dark, `45rem` readable measure, print styles included | Not for app dashboards or sidebars: use **Oat** or **µCSS** |
| Single-page product validation / afternoon prototype with hero + card row + form | **MVP.css** | Instant centered header, dropdown `<nav>`, flex card row (`section aside`), `<dialog>` | Not for long-lived apps (`a b` / `a em` hacks collide with rich prose): use **Simple.css** or **Oat** |
| Tiny micro-grid (`12-col`) + nav + buttons without preprocessor | **Chota** | `~3.5 KB` gz, `.col-N-md`/`-lg`, `.grouped` inputs, CSS vars | Not for automatic dark mode, RTL, or active upstream updates: use **µCSS** or **Oat** |

### Sunset & Legacy Table — Do Not Start New Projects Here

| Library | Status (Dec 2026) | License | Last Release | Replacement |
|---|---|---|---|---|
| **Pico CSS** (`picocss/pico`) | **Archived Oct 4, 2026** (read-only; 93 issues & 32 PRs frozen). npm, jsDelivr, and `picocss.com` stay online long-term | MIT code / CC BY-SA 4.0 docs | `v2.1.1` (Mar 15, 2025; `~11.7 KB` gz) | **µCSS** (expanded Pico fork), **Oat**, or community fork `@rusticstack/pico-reforged` (`2.0.x`) |
| **Franken UI** (`franken-ui/ui`) | **Deprecated** (last push Jun 14, 2026); rebranded to **0build** (`0build.dev`), still `<1.0` public preview with breaking changes & CDN-first off npm | MIT | Deprecated notice | **Oat** (if minimal zero-dep shadcn aesthetic) or Tailwind v4 + shadcn/ui; treat `0build` as unstable preview |
| **Milligram** (`milligram/milligram`) | **Effectively unmaintained** for releases (minor test-tooling commits Aug 2026, no release since 2020) | MIT | `v1.4.1` (Jun 2020; `~2.2 KB` gz) | **Simple.css** (classless), **Chota** (micro grid), or **Open Props** + custom CSS |
| **Pure.css** (`pure-css/pure`) | **Low maintenance** (`v3.1.0` updated build toolchain + npm provenance only; CSS unchanged since `v3.0.0` Oct 2022) | BSD-3-Clause | `v3.1.0` (Sep 2026; `~3.5 KB` gz) | **Chota** (if tiny modular grid/forms) or **Oat** / **µCSS** (if dark mode + modern primitives needed) |

---

## 2. Per-Kit Setup, De-Defaulting & Complete Reference

### 2.1 Oat (`@knadh/oat`, `v1.1.1`)

**Maintainer policy (Dec 21, 2026, `knadh/oat#74`):** Kailash Nadh accepts **bug reports and feature requests only — no external code PRs** (closed to PRs due to LLM PR volume). Treat Oat as a tiny self-contained asset you can vendor and patch locally; do not plan upstream PR fixes.

**Known open/recent defects to design around (Dec 2026):**
- `#199`: `<dialog>` may close on backdrop tap on touch devices even without `closedby="any"`. Test touch flows with unsaved edits.
- `#201`: Arrow keys do not skip `disabled` items in `<ot-dropdown>` and `<ot-tabs>`. Omit disabled items from critical keyboard paths or patch locally.
- `#202`: `<ot-taginput>` does not automatically serialize/submit tags in a native `<form>`. Mirror `el.value` into a hidden `<input>` on `input`/`submit`.
- `package.json` on `master` carries placeholder `"version-0.0.0"` — pin releases by Git tag / npm version (`@knadh/oat@1.1.1`), not raw `master`.
- Recent fixes already in `v1.1.1`: Home/End + RTL arrow directions in `<ot-tabs>` (`#196`), dropdown focus-stealing fix (`#192`), `fieldset.group` label children (`#179`).

**Install:**
```html
<!-- CDN (pin exact version in production) -->
<link rel="stylesheet" href="https://unpkg.com/@knadh/oat@1.1.1/oat.min.css">
<script src="https://unpkg.com/@knadh/oat@1.1.1/oat.min.js" defer></script>
```
```bash
npm install @knadh/oat
# JS/bundler: import '@knadh/oat/oat.min.css'; import '@knadh/oat/oat.min.js';
# Selective: always include 00-base.css, 01-theme.css, base.js first (@knadh/oat/css, @knadh/oat/js)
# Self-host: wget https://raw.githubusercontent.com/knadh/oat/refs/heads/gh-pages/oat.min.{css,js}
```
> Oat docs site (`oat.ink`) uses Zola + esbuild (`make dist`) and has **no** `/llms.txt` (404 as of Dec 2026).

**Theme Variables (`src/css/01-theme.css`, inside `@layer theme`) & De-Defaulting:**

| Category | Exact Variables & Defaults |
|---|---|
| Scheme & Surfaces | `color-scheme: light dark`; `--background: light-dark(#fff, #09090b)`, `--foreground: light-dark(#262626, #e5e5e5)`, `--card: light-dark(#fff, #18181b)`, `--card-foreground` |
| Semantic Colors | `--primary: light-dark(#262626, #e5e5e5)`, `--primary-foreground: light-dark(#fafafa, #18181b)`, `--secondary`, `--secondary-foreground`, `--muted`, `--muted-foreground: light-dark(#71717a, #a1a1aa)`, `--faint`, `--faint-foreground`, `--accent` |
| Status Colors | `--danger: light-dark(#d32f2f, #f4807b)`, `--danger-foreground`, `--success: light-dark(#008032, #6cc070)`, `--success-foreground`, `--warning: light-dark(#a65b00, #f0a030)`, `--warning-foreground: #09090b` |
| Borders & Focus | `--border: light-dark(#e4e4e7, #303036)`, `--input: light-dark(#e4e4e7, #3f3f46)`, `--ring: light-dark(#71717a, #a1a1aa)` |
| Space & Radius | `--space-1` (`0.25rem`) … `--space-6` (`1.5rem`), `--space-8`…`--space-18` (step 2); `--radius-small` (`0.125rem`), `--radius-medium` (`0.25rem`), `--radius-large` (`0.5rem`), `--radius-full` (`9999px`); `--bar-height: 0.5rem` |
| Typography | `--font-sans: system-ui, sans-serif`, `--font-mono: ui-monospace, Consolas, monospace`, `--text-1`…`--text-4` (`clamp()`), `--text-5` (`1.125rem`)…`--text-8` (`0.75rem`), `--text-regular: var(--text-6)`, `--leading-normal: 1.5`, `--font-normal: 400`, `--font-medium: 500`, `--font-semibold`/`--font-bold: 600` |
| Motion, Shadows, Z | `--shadow-small/medium/large`, `--transition-fast: 120ms ...`, `--transition: 300ms ...`, `--z-dropdown: 50`, `--z-modal: 200` |

**De-defaulting & SC 1.4.11 fix (load AFTER `oat.min.css`):** Default `--input` (`#e4e4e7` on `#fff`) fails WCAG 1.4.11 (`>=3:1` control boundary contrast). Always pair `--primary` + `--primary-foreground` in `light-dark()` together, and darken `--input`:
```css
:root {
  --primary: light-dark(#1d2b4f, #c7d3f0);
  --primary-foreground: light-dark(#fafafa, #141824);
  --input: light-dark(#76767e, #8a8a96);   /* >=3:1 boundary on --background */
  --border: light-dark(#d4d4d8, #3f3f46);
  --ring: light-dark(#1d2b4f, #93b4f5);
}
/* Force a theme: document.body.style.colorScheme = 'dark' | 'light'; or scope [data-theme="dark"] */
@media (prefers-reduced-motion: reduce) {
  :root { --transition-fast: 0ms; --transition: 0ms; }
}
```

**All 26 Documented Oat Components (`oat.ink/components/`):**

| # | Component | JS? | Exact Markup / Classes / Attributes | Gotcha / Note |
|---|---|---|---|---|
| 1 | **Typography** | No | Native `h1`–`h6`, `p`, `strong`, `em`, `a`, `code`, `pre > code`, `blockquote`, `hr`, `ul`, `ol` | Zero classes needed |
| 2 | **Accordion** | No | `<details><summary>…</summary><p class="p-4">…</p></details>`; exclusive group: `<details name="same">` | `name` uses native exclusive `<details>` |
| 3 | **Alert** | No | `<div role="alert" data-variant="success\|warning\|error">` (default = info) | Notice `error` (not `danger`) on alert; CSS maps both `danger` and `error` to `--danger` |
| 4 | **Avatar** | No | `<figure data-variant="avatar" class="small\|large" aria-label="Name">` wrapping `<img>`, `<abbr>`, or icon; group: `<figure data-variant="avatar" role="group">` | Put `alt=""` on inner `<img>` when `figure` carries `aria-label` |
| 5 | **Badge** | No | `<span class="badge" data-variant="secondary\|success\|warning\|danger">` + optional `.outline` | Add `.visually-hidden` context for bare numeric counts |
| 6 | **Breadcrumb** | No | `<nav aria-label="Breadcrumb"><ol class="unstyled hstack">` with `<li aria-current="page">` / `<a aria-current="page">` | Separators: `<li aria-hidden="true">/</li>` |
| 7 | **Button** | No | `<button>` (primary), `data-variant="secondary\|danger"`, `.outline`, `.ghost`, `.small`, `.large`, `a.button`; group: `<menu class="buttons"><li><button>…</button></li></menu>` | Always set explicit `type="button"` or `type="submit"` |
| 8 | **Card** | No | `<article class="card"><header>…</header><p>…</p><footer class="hstack">…</footer></article>` | Never nest `.card > .card` |
| 9 | **Dialog** | No* | `<button commandfor="d" command="show-modal">` + `<dialog id="d" closedby="any"><form method="dialog"><header>`, `<footer><button type="button" commandfor="d" command="close">Cancel</button><button value="confirm">Confirm</button></footer></form></dialog>` | Uses Invoker Commands API (`commandfor`); check browser baseline & add `showModal()` fallback if targeting older engines. See `#199` touch backdrop bug |
| 10 | **Dropdown** | **JS** | `<ot-dropdown><button popovertarget="m">` + `<menu popover id="m"><button role="menuitem" class="ghost">…</button></menu></ot-dropdown>` (or `<article class="card" popover>`) | Requires `oat.min.js` + Popover API. `#201`: arrows don't skip disabled items |
| 11 | **TagInput** | **JS** | `<ot-taginput value="a, b" disabled><input list="dl" /></ot-taginput>` (`datalist` autocomplete via `option.data`); `.value` array, `.add(v)`, `.disabled`, bubbles `input` event w/ `e.detail` | `#202`: does **not** submit with native `<form>` — sync to hidden `<input>` |
| 12 | **Form elements** | No | `<label data-field>` or `<div data-field><label>`, `<small data-hint>`, `aria-invalid="true"` + `<div class="error" role="status">`, `<fieldset class="group">` (input group), `<fieldset class="hstack">` (radios) | Keep `<label>` visible; never replace with `placeholder` |
| 13 | **Upload** | **JS** | `<ot-upload><div data-field class="vstack"><input type="file" name="attachments" multiple hidden /><button type="button" class="ghost" aria-label="Choose files">…</button><div data-files>…</div></div></ot-upload>` | Fires `change` on select, drop, and remove |
| 14 | **Meter** | No | `<meter value="0.8" min="0" max="1" low="0.3" high="0.7" optimum="1">` | Native gauge; color depends on low/high/optimum |
| 15 | **Pagination** | No | `<nav aria-label="Pagination"><menu class="buttons"><li><a class="button outline small">…</a></li><li><a class="button small" aria-current="page">3</a></li></menu></nav>` | Reuses `<menu class="buttons">` |
| 16 | **Progress** | No | `<progress value="60" max="100"></progress>` | Known % progress only |
| 17 | **Spinner** | No | `aria-busy="true"` + `data-spinner="small\|large\|overlay\|large overlay"` | Wait indicator; combine with `<button disabled aria-busy="true">` only *after* submit starts |
| 18 | **Skeleton** | No | `<div role="status" class="skeleton line"></div>` or `.skeleton.box` | Add visually hidden `"Loading"` text if standalone |
| 19 | **Sidebar** | **JS** | `<body data-sidebar-layout>` (or `="always"`), optional `<header data-topnav>`, `<button data-sidebar-toggle>`, `<aside data-sidebar>`, `<main>`; JS sets `data-sidebar-open`; width var `--sidebar-width` | `"always"` keeps toggle visible & collapsible on desktop too |
| 20 | **Switch** | No | `<label><input type="checkbox" role="switch"> Notifications</label>` | Immediate-effect settings only; deferred saves use checkbox |
| 21 | **Table** | No | `<div class="table"><table><thead>…<tbody>…<tfoot>…</table></div>` | Wrapper adds horizontal scroll on narrow screens; add `tabular-nums` to numeric cells |
| 22 | **Tabs** | **JS** | `<ot-tabs data-anchor="tab-key"><div role="tablist"><button role="tab" id="pw">Password</button></div><div role="tabpanel">…</div></ot-tabs>` | Supports RTL arrows + Home/End (`v1.1.1`). `#201`: arrows don't skip disabled tabs |
| 23 | **Tooltip** | **JS** | `title="Hint"` + `data-tooltip-placement="top\|bottom\|left\|right"` (wrap `<img>`/`<iframe>` in `<span title="…">`) | Never put critical instructions or errors in hover tooltips |
| 24 | **Toast** | **JS** | `ot.toast(msg, title?, { variant: 'info\|success\|danger\|warning', placement: 'top-right\|top-left\|top-center\|bottom-left\|bottom-center\|bottom-right', duration: 4000 })`; `ot.toast.el(el, opts?)`; `ot.toast.clear(placement?)` | `duration: 0` = persistent. **Never** call inside an open `<dialog>` (use inline alert) |
| 25 | **Grid** | No | `.container`, `.row`, `.col` / `.col-1`…`.col-12`, `.offset-{n}`, `.col-end` | CSS Grid 12-col layout |
| 26 | **Utils & helpers** | No | `utilities.css`: `.align-left\|center\|right`, `.text-light\|lighter`, `.flex`, `.flex-col`, `.items-center`, `.justify-center\|between\|end`, `.hstack`, `.vstack`, `.gap-1\|2\|4\|6`, `.mt-2\|4\|6\|8`, `.mb-2\|4\|6\|8`, `.p-4`, `.w-100`, `ul/ol.unstyled`, `a.unstyled` | Uses logical `text-align: start/end` and `margin-block-start/end` |

---

### 2.2 µCSS (`@digicreon/mucss`, `v2.0.0`)

Independent CSS-only fork of Pico CSS v2.1.1 (no longer depends on Pico since `v2.0.0`). Ships 20 color themes + `mu.css` (alias of `azure`) = 21 standalone files, PHP build tooling (no Node/Sass needed), 3 density modes, full `dir="rtl"` mirroring, and zero JS. Official AI entry points: `https://mucss.org/llms.txt` and `https://mucss.org/llms-install.md`.

**Install & Stale SRI Trap:**
```html
<!-- Pin exact v2.x version — check latest via jsDelivr resolved endpoint first! -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@digicreon/mucss@2/dist/mu.slate.min.css">
```
```bash
# Resolve exact v2 version & compute SHA-384 (DO NOT copy the stale @1.4.6 SRI hashes on mucss.org/documentation/installation!)
curl -s "https://data.jsdelivr.com/v1/packages/npm/@digicreon/mucss/resolved?specifier=2"
curl -fsL https://cdn.jsdelivr.net/npm/@digicreon/mucss@<ver>/dist/mu.slate.min.css | openssl dgst -sha384 -binary | openssl base64 -A
npm install @digicreon/mucss   # import '@digicreon/mucss/dist/mu.slate.min.css';
```
> CSP note (`llms-install.md`): requires `style-src 'self'` (+ CDN origin) and `img-src data:` for SVG checkbox/chevron/search/close icons.

**Global `<html>` Settings & Density Modes:**

| Attribute | Values | Effect |
|---|---|---|
| `data-theme` | omitted / `light` / `dark` | Omitted follows `prefers-color-scheme`; also works scoped on any element (`<div data-theme="dark">`) |
| `data-density` | omitted (`100%` / `16px`) · `compact` (`87.5%` / `14px`) · `comfortable` (`112.5%` / `18px`) | Scales `--mu-font-size`, `--mu-spacing`, field/button/card/table/nav paddings, heading sizes (only works fully on `<html>` because sizes use `rem`) |
| `dir` | `ltr` / `rtl` | Mirrors fields, navs, dropdowns, modal close, alerts, and grid |

**20 Color Themes (`dist/mu.{theme}.min.css`, default `mu.min.css` = `azure`):**
`red` (`#dd3727`), `pumpkin` (`#ff9500`), `orange` (`#d2471b`), `amber` (`#eeb30b`), `yellow` (`#ebd930`), `lime` (`#a0d20b`), `green` (`#65de2a`), `jade` (`#0ee097`), `cyan` (`#18d8d8`), `azure` (`#007cbc`, default), `blue` (`#125ff5`), `indigo` (`#5742d3`), `violet` (`#8650cc`), `purple` (`#b445ca`), `fuchsia` (`#d8259c`), `pink` (`#e02865`), `sand` (`#58554d`), `grey` (`#555555`), `zinc` (`#4c5569`), `slate` (`#43557e`). *(For non-slop B2B/tool UIs, default to `slate`, `zinc`, `grey`, `sand`, or custom WCAG-computed theme via `https://mucss.org/generator`.)*

**11 Color Roles:** `primary`, `secondary`, `tertiary`, `contrast`, `spark`, `accent`, `pop`, `success`, `info`, `warning`, `error`. Utilities: `.c-{role}`, `.bg-{role}` (auto-contrast text), `.border-{role}`, `.c-inverse`, `.btn-{role}`, `.alert-{role}`, `.badge-{role}`, `.card-{role}`, `.hero-{role}`.

**Pico CSS → µCSS v2 Renames (breaking):**

| Pico CSS v2 Class | µCSS v2 Replacement |
|---|---|
| `.secondary`, `.contrast`, `.outline` | `.btn-secondary`, `.btn-contrast`, `.btn-outline` |
| `.grid` | `.row` + `.col-{n}` / `.col-{sm\|md\|lg\|xl\|xxl}-{n}` (`576`, `768`, `1024`, `1280`, `1536px`), `offset-*`, `order-*`, `d-*` |
| `table.striped` | `table.table-striped` (also `.table-hover`, `.table-bordered`; wrap in `<div class="overflow-auto">`) |

**Complete µCSS Docs Component Index (36 pages + `<var>` = 37):**

| Category | Components & Key Classes / Attributes |
|---|---|
| **Layout (3)** | **Container** (`.container`, `.container-fluid`) · **Grid** (`.row`, `.col-*`, `offset-*`, `order-*`, `d-*`) · **Group** (`role="group"` on `<div>`/`<fieldset>`) |
| **Typography (4)** | **Typography** (`h1`–`h6`, `blockquote`, lists, `mark`, `ins`, `del`) · **Code** (`code`, `kbd`, `samp`, `pre`) · **Var** (`<var>`) · **Link** (`a`, `.c-{role}`) |
| **Navigation (5)** | **Nav** (`<nav>` + `<ul>` brand/links, CSS-only mobile burger: `.navbar-toggle`, `.navbar-burger`, `.navbar-menu`; colored/sticky/fixed) · **Breadcrumb** (4 separators, boxed; var `--mu-nav-breadcrumb-divider`) · **Pagination** (aligned, sized, borderless, responsive) · **Tabs** (`.tabs`, `.tabs-pills`, `.tabs-centered`, `.tabs-end`, `.tabs-fullwidth` — **zero JS**) · **Dropdown** (`<details class="dropdown">`) |
| **Forms (5)** | **Forms** (`.input-sm`, `.input-lg`, `aria-invalid="true\|false"`, `<small>` inline error/hint) · **Forms (advanced)** (color, date, time, file, search) · **Checkbox & Radio** (indeterminate, validation) · **Switch** (`<input type="checkbox" role="switch">`) · **Range** (`<input type="range">`) |
| **Components (9)** | **Button** (`.btn` on `<a>` only; `.btn-{role}`, `.btn-outline`, `.btn-cancel`, `.btn-link`, `.btn-sm`, `.btn-lg`) · **Card** (`<article>` w/ `<header>`/`<footer>`, `.card-{role}`) · **Table** (`.table-hover`, `.table-striped`, `.table-bordered`, compact via density) · **Accordion** (`<details>`) · **Modal** (`<dialog>` + `<article>`; `.modal-sm` 400px, default 510/700px, `.modal-lg` 900px, `.modal-fullscreen`, `.modal-close`; page classes on `<html>`: `.modal-is-open`, `.modal-is-opening`, `.modal-is-closing`; `--mu-scrollbar-width`) · **Tooltip** (`data-tooltip`, `data-placement`) · **Hero** (`.hero-{role}`, gradient) · **Figure** (`<figure>` + `<figcaption>`) · **Embedded** (img, video, iframe) |
| **Feedback (7)** | **Alert** (`.alert.alert-{role}`, dismissible) · **Badge** (`.badge.badge-{role}`, pills, outline, attached) · **Progress** (`<progress>`) · **Spinner** (11 roles, 3 sizes) · **Loading** (`aria-busy="true"`) · **Skeleton** (text, title, avatar, image) · **Toast** (`.toast.toast-top-right` etc., 6 positions, 11 roles) |
| **Core / Utility** | **Colors**, **Dark mode**, **Density**, **RTL**, **Variables**, **Utilities** (`d-*`, positioning, overflow, cursor) |

**De-defaulting (`--mu-*` custom properties, loaded AFTER `mu.*.min.css`):** Override mode-specific source tokens (`--mu-{name}-light` and `--mu-{name}-dark`), **not** just `--mu-primary` directly (so dark mode stays synchronized):
```css
:root {
  --mu-font-family: "IBM Plex Sans", system-ui, sans-serif;
  --mu-border-radius: 0.25rem;
  --mu-primary-light: #1e3a5f;
  --mu-primary-dark: #93b4f5;
  --mu-form-element-border-color-light: #71717a; /* verify >=3:1 on background */
  --mu-modal-overlay-backdrop-filter: none;       /* optional: drop blur for crisp/fast overlays */
}
[data-density="compact"] { --mu-table-cell-spacing-vertical: 0.25rem; }
```
> **Accessibility warning:** Official `mu.tabs.md` shows `<a href="#" role="tab">`. Do **not** copy that pattern for tab panels: use `<button type="button" role="tab" aria-selected="..." aria-controls="...">` with arrow-key roving `tabindex` JS (or plain `<a href="...">` with `aria-current="page"` and **no** `role="tab"` for route navigation). Likewise, `.modal-close` needs `aria-label="Close"`, and `<dialog>` needs JS `.showModal()` + backdrop-click handler (µCSS ships zero JS).

---

### 2.3 Bulma v1 (`bulma`, `v1.0.4`)

Full Dart Sass rewrite using `@use`/`@forward` and `--bulma-*` CSS variables. **Zero JS bundled.**

**Size reality check:** Precompiled `bulma.min.css` is **`677,931 B` raw / `~64.9–65.2 KB` gzipped** (`~36.3 KB` br). The `themes` layer alone is **`16.8 KB` gz** (`base` `1.3 KB` + `themes` `16.8 KB` + `button` `3.1 KB` + `form` `4.0 KB` = **`25.3 KB` gz**). Use Sass modular imports to trim bloat, or switch to Oat/µCSS when targeting `<15 KB`.

**Install & Alternative Prebuilt Versions (`css/versions/`):**
```bash
npm install bulma && npm install -D sass
```
Prebuilt variants: `bulma.min.css` (complete) · `bulma-prefixed.min.css` (`bulma-*` class prefix) · `bulma-no-helpers.min.css` (library only) · `bulma-no-helpers-prefixed.min.css` · `bulma-no-dark-mode.min.css` (light theme only).

> **Tag/version & RTL gotchas (verified Dec 2026):**
> - The `1.0.4` release exists (and `main/package.json` is `1.0.4`), though some registries note the `1.0.4` Git tag's `package.json` carried `1.0.3`. Check `node_modules/bulma/package.json`.
> - **Known RTL defect in `v1.0.4`:** `.menu-list a` ships physical `text-align: left` (reported in Dec 2026 BiDi study), aligning menu links to the wrong edge under `dir="rtl"`. Override: `.menu-list a { text-align: start; }`.
> - **Contrast trap:** Plain `.has-text-success` / `.has-text-danger` can fall below 4.5:1 on white. Use `-on-scheme` CSS vars (`--bulma-success-on-scheme`, `--bulma-danger-on-scheme`) or pair soft+bold (`has-background-primary-soft has-text-primary-bold`) which invert cleanly in dark mode.
> - **Zero-JS trap:** `.navbar-burger`, `.modal`, `.dropdown` (non-hoverable), `.tabs`, and `.notification .delete` ship **no** JS. Wire click, `Escape`, `aria-expanded`, and focus return yourself — or prefer native `<dialog>` styled inside `.modal` / custom CSS.

**De-Defaulting Bulma v1 (mandatory — stock Bulma screams "Inter + turquoise + soft-shadow card"):**
Defaults in `sass/utilities/initial-variables`: `$turquoise: hsl(171, 100%, 41%)`, `$family-sans-serif: "Inter", "SF Pro", ...`, cool slate greys (`hsl(221, 14%, ...)`), `$radius: 4px`, `$radius-large: 6px`, `0.75rem` cards with soft drop shadows. Override via Dart Sass `@use ... with (...)` (**never** v0.9 `@import` after variables!):
```scss
@use "sass:color";
@use "bulma/sass" with (
  $family-primary: '"IBM Plex Sans", system-ui, sans-serif',
  $family-secondary: '"Newsreader", Georgia, serif',
  $family-code: '"JetBrains Mono", ui-monospace, monospace',
  $primary: #1f4e5f,
  $link: #1c568c,
  $radius: 3px,
  $radius-large: 4px,
  $cssvars-prefix: "bulma-", // change to "app-" if coexisting with other CSS
  $input-border-width: 1px,
  $input-shadow: none
);
// Remove stock card drop shadow & fix RTL menu-list bug
.card, .box { --bulma-card-shadow: none; --bulma-box-shadow: none; border: 1px solid var(--bulma-border); }
.menu-list a { text-align: start; }
```
**Plain-CSS Runtime Overrides (no Sass):** Override HSL components so derived shades recompute:
```css
:root {
  --bulma-primary-h: 196deg;
  --bulma-primary-s: 51%;
  --bulma-primary-l: 25%;
  --bulma-family-primary: "IBM Plex Sans", system-ui, sans-serif;
  --bulma-border-l: 62%; /* verify SC 1.4.11 >=3:1 on inputs against scheme-main */
}
/* Force dark/light globally or per container: <html data-theme="dark"> or class="theme-dark" */
```

**Complete Bulma v1 Index (`bulma.io/documentation/`):**

| Category | Modules |
|---|---|
| **Features** | CSS Variables (`--bulma-*`), Themes (`[data-theme=*]` / `.theme-*`), Dark Mode (`prefers-color-scheme` + manual), Color Palettes (7 colors → soft/bold/light/dark/invert + 21 shades), Skeletons (`.is-skeleton`, `.skeleton-block`, `.skeleton-lines`) |
| **Elements (12)** | `block`, `box`, `button`, `content`, `delete`, `icon`, `image`, `notification`, `progress`, `table`, `tag`, `title` |
| **Components (10)** | `breadcrumb`, `card`, `dropdown`, `menu`, `message`, `modal`, `navbar`, `pagination`, `panel`, `tabs` |
| **Form (7)** | `general` (`.field`, `.control`, `.label`, `.help`), `input`, `textarea`, `select`, `checkbox`, `radio`, `file` |
| **Columns (6)** | `basics`, `sizes`, `responsiveness`, `nesting`, `gap`, `options` (Flexbox 12-col `.columns` / `.column`) |
| **Grid (4)** | `smart-grid` (`.grid` responsive CSS Grid), `fixed-grid` (`.fixed-grid`), `grid-cells` (`.cell`), `playground` |
| **Layout (6)** | `container`, `hero`, `section`, `level`, `media-object`, `footer` |
| **Helpers (7)** | `color` (`.has-text-*`, `.has-background-*`), `color-palette` (`-soft`, `-bold`, `-on-scheme`), `spacing` (`m-*`, `p-*`), `typography` (incl. `v1.0.4` `.has-text-weight-extrabold`), `visibility`, `flexbox`, `other` |
| **Sass Tools (4)** | `mixins`, `responsive-mixins`, `form-control-mixins`, `extends` (`%control`, `%unselectable`, `%arrow`, `%block`, `%delete`, `%loader`, `%overlay`) |

---

### 2.4 Open Props (`open-props`, `v1.7.23`)

Sub-atomic CSS custom properties library (`v1.7.23` `latest`; `2.0.0-beta.4` / `2.0.0-beta.5` exist on npm — do not adopt betas for prod without testing breaking changes). Ships **DTCG 2025.10** resolver (`open-props.resolver.json`), legacy token JSON (`open-props.tokens.json`), Figma sync JSON, Style Dictionary JSON, and Shadow DOM `:host` builds (`open-props/shadow/*`).

**Install (import ONLY tokens — skip `normalize`!):**
```bash
npm install open-props
```
```css
/* All core token packs (~7.7 KB gz) — NO element rules, NO resets */
@import "open-props/style";

/* Or import only needed packs (minimal bytes) */
@import "open-props/sizes";
@import "open-props/fonts";
@import "open-props/borders";
@import "open-props/shadows";
@import "open-props/easings";
@import "open-props/gray-hd";   /* OKLCH gray scale (gray-oklch.min.css) */
@import "open-props/colors-hd"; /* OKLCH colors (colors-oklch.min.css) */
/* CDN: <link rel="stylesheet" href="https://unpkg.com/open-props@1.7.23/open-props.min.css"> */
```
*(In JS/build pipelines using DTCG: `import 'open-props/resolver'`.)*

**Core `src/index.css` Token Packs (12) & Notable Extras:**

| Pack / Subpath | Key Token Prefixes / Examples (from fetched source) |
|---|---|
| `media` (`props.media.css`) | `@custom-media` (requires PostCSS): `--motionOK`, `--motionNotOK`, `--opacityOK`, `--OSdark`, `--OSlight`, `--highContrast`, `--forcedColors`, `--HDcolor`, `--touch`, `--mouse`, `--xs`..`--xxl` (`-only`, `-n-above`, `-n-below`) |
| `fonts` (`props.fonts.css`) | Named stacks: `--font-system-ui`, `--font-transitional`, `--font-old-style`, `--font-humanist`, `--font-geometric-humanist`, `--font-classical-humanist`, `--font-neo-grotesque`, `--font-industrial`, `--font-rounded-sans`, `--font-slab-serif`, `--font-antique`, `--font-didone`, `--font-handwritten`, `--font-monospace-slab-serif`, `--font-monospace-code`, `--font-sans`, `--font-serif`, `--font-mono`; `--font-weight-1`..`9`; `--font-lineheight-00`, `0`..`5`; `--font-letterspacing-0`..`7`; `--font-size-00`, `0`..`8`, `--font-size-fluid-0`..`3` |
| `sizes` | `--size-*`, `--size-relative-*`, `--size-fluid-*`, `--size-content-1/2/3`, `--size-header-1/2/3` |
| `borders` (`props.borders.css`) | `--border-size-1`..`5`, `--radius-1`..`6`, `--radius-round`, `--radius-drawn-1`..`6`, `--radius-blob-1`..`5`, `--radius-conditional-1`..`6` |
| `easing` / `animations` | `--ease-*` (e.g. `--ease-2`, `--ease-out-3`), keyframe/animation tokens |
| `zindex` / `aspects` | Z-index layer scale, aspect-ratio scale |
| `shadows` / `gradients` | `--shadow-*`, `--shadow-color`, `--shadow-strength`, `--gradient-*` (+ `shadows/light`, `shadows/dark`) |
| `colors` / `palette` | Named scales (`red`, `pink`, `purple`, `violet`, `indigo`, `blue`, `cyan`, `teal`, `green`, `lime`, `yellow`, `orange`, `gray`, `stone`, `sand`, `brown`, `choco`, `camo`, `jungle`) + `-hsl`, `-oklch` (`colors-hd`, `gray-hd`, `oklch-hues`), `brand-colors` |
| **Opt-in extras** *(audit before use)* | `buttons` (`buttons/light`, `buttons/dark`), `utilities`, `switch/light`, `switch/dark`, `masks/edges`, `masks/corner-cuts`, `shadow/*` (`:host`), **`normalize`** (**SKIP — see below**) |

**Why to SKIP `open-props/normalize` (`src/extra/normalize.src.css`):**
Every line below was verified directly in `src/extra/normalize.src.css` and creates surprising bugs in app UIs:
- `h1–h6` forced to **`font-weight: var(--font-weight-9)`** (900-weight headings everywhere).
- `a:where([href])` forced to **`text-decoration-color: var(--indigo-2)`** and `:visited` to **`var(--purple-2)`**.
- `svg:not([width]) { inline-size: var(--size-10); }` — blows up inline icons without a `width` attribute.
- `:is(td,th):not([align]) { text-align: center; }` — centers every data-table column and header.
- `table { width: fit-content; }` and `p { max-inline-size: var(--size-content-3); }`.
- `textarea, select` use `field-sizing: content` — unexpected auto-growth/shrink across supporting browsers.
- `border-width: 0` on `:where(:not(fieldset, progress, meter))` + inputs styled with `background-color: var(--surface-2)` only (**SC 1.4.11** control-border failure risk).
- `small { font-size: max(.5em, var(--font-size-0)); }`; `:where(:not(dialog)) { margin: 0; }`.

**De-defaulting Open Props:** Pair a distinctive non-system stack (e.g. `--font-transitional` or `--font-industrial` for headings) with a palette-tinted `--shadow-color`, explicit `>=3:1` input borders, and skip `--radius-blob-*` in serious product UIs.

---

### 2.5 matcha.css (`@lowlighter/matcha`, `v3.0.0`)

Classless semantic CSS library using zero `!important` rules and modern selectors (`:user-valid`, `:user-invalid`, nested `<menu>` submenus, required `*` marker when `<label>` pairs with `<input required>`).

```html
<!-- Pin version under /v/! Unprefixed URL tracks main branch -->
<link rel="stylesheet" href="https://matcha.mizu.sh/v/3.0.0/matcha.css">
<!-- Presets: matcha.css (~8.81 KB) · matcha.lite.css (~5.59 KB) · matcha.utilities.css (~3.43 KB) · matcha.istanbul.css (~1.94 KB) -->
<!-- npm: npm install @lowlighter/matcha -->
<!-- À la carte: https://matcha.mizu.sh/@syntax-highlighting.css (+ @root.css required for vars) -->
```
- **Semantic styling groups:** Sectioning, Navigation (nested `<menu>` submenus), Headings, Flow, Collapsibles (`<details>`), Modals (`<dialog>`), Anchors, Abbreviations, Styling & emphasis, Annotations, Computing, Forms, Bars (`<progress>`/`<meter>`), Lists, Tables, Media.
- **Modular extras:** `@root`, `@layouts` (`.layout-simple`), `@utilities`, `@syntax-highlighting` (for `highlight.js`), `@code-editor` (`.editor`), `@istanbul-coverage`, `@form-validation` (`:user-valid` / `:user-invalid`), `@break-words`, `@discrete-scrollbars`.
- **Breaking changes (`v2.0.1` → `v3.0.0`):** `v2.0.1` prefixed scheme-dependent CSS variables with `--light-` / `--dark-`. `v3.0.0` allows `.layout-simple` on elements other than `<body>`, and moved `:user-valid` / `:user-invalid` into `@form-validation` (still on in default build, opt-out in custom builder at `matcha.mizu.sh/build`).
- **Gotcha:** Note `matcha.css` shows `~8.81 KB` on the live site vs `~7 KB` in the README; verify pinned preset size.

---

### 2.6 Simple.css (`simpledotcss`, `v2.3.7`)

Mostly classless stylesheet (~`2.7 KB` gz) built around a centered CSS Grid (`body { grid-template-columns: 1fr min(45rem, 90%) 1fr; }`, `body > * { grid-column: 2; }`, `body > header { grid-column: 1 / -1; }`).

```html
<link rel="stylesheet" href="https://unpkg.com/simpledotcss@2.3.7/simple.min.css">
<!-- Or auto-updating: https://cdn.simplecss.org/simple.min.css | npm install simpledotcss -->
```
- **Exact `:root` vars (`simple.css`):** `--sans-font`, `--serif-font`, `--mono-font`, `--standard-border-radius` (`5px`), `--border-width` (`1px`), `--bg` (`#fff` / dark `#212121`), `--accent-bg` (`#f5f7ff` / `#2b2b2b`), `--text` (`#212121` / `#dcdcdc`), `--text-light` (`#585858` / `#ababab`), `--border` (`#898EA4`), `--accent` (`#0d47a1` / `#ffb300`), `--accent-hover` (`#1266e2` / `#ffe099`), `--accent-text` (`var(--bg)`), `--code` (`#d81b60` / `#f06292`), `--preformatted` (`#444` / `#ccc`), `--marked` (`#ffdd33`), `--disabled` (`#efefef` / `#111`).
- **Only 2 extra classes (+ nav current):** `.button` (`<a class="button">`), `.notice` (`<p class="notice">`), and `a.current` (prefer `aria-current="page"`, styled identically).
- **Gotchas & de-defaulting:**
  1. `html { scroll-behavior: smooth; }` has **no** `prefers-reduced-motion` guard — add `@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } }`.
  2. Dark mode sets `img, video { opacity: 0.8; }` — override to `opacity: 1` for charts/screenshots/logos.
  3. `--border: #898EA4` passes SC 1.4.11 (`~3.3:1` on `#fff`), stays unchanged in dark mode.
  4. `textarea, select, input, progress { appearance: none; }` replaces native checkboxes/radios with `::after` shapes (`v2.3.7` switched to relative sizing). Test zoom/high-contrast (`forced-colors`).
  5. `v2.3.5` (`#232`) removed the direct-child `header > nav` requirement, leaving `header nav` — `<nav>` must still sit inside `<header>` (nested wrappers allowed).

---

### 2.7 MVP.css (`mvp.css`, `v1.18.0`)

Classless landing/prototype stylesheet (`10,264 B` raw, ~`2.6 KB` gz; no `.min.css` published).

```html
<!-- Add color-mode="user" to respect OS dark mode; omit = light only! -->
<html lang="en" color-mode="user">
<link rel="stylesheet" href="https://unpkg.com/mvp.css@1.18.0/mvp.css">
```
- **Element combinator rules (do NOT add classes!):**
  - `<a><b>` / `<a><strong>` = solid link button · `<a><em>` / `<a><i>` = outlined link button
  - `<section><aside>` = card (`width: var(--width-card)`, flex-wrapped inside `<section>`) · `<article><aside>` = left-bordered callout
  - `<nav><ul><li><ul><li>` = hover/focus-within CSS dropdown · `<sup>` = purple pill badge · `<blockquote><footer>` = quote attribution · `<dialog>` = styled popup (`max-height: 85dvh`, `::backdrop`) · `<details><summary>` · `<table>` (`display: inline-block; overflow-x: auto; white-space: nowrap`) · `<form>` (`input`, `label`, `select`, `textarea`).
- **Exact `:root` vars:** `--active-brightness`, `--border-radius` (`5px`), `--box-shadow`, `--color-accent`, `--color-bg`, `--color-bg-secondary` (`#e9e9e9`), `--color-link` (`#118bee`), `--color-secondary` (`#920de9`), `--color-secondary-accent`, `--color-shadow`, `--color-table`, `--color-text`, `--color-text-secondary` (`#999`), `--color-scrollbar`, `--font-family`, `--hover-brightness`, `--justify-important` (`center`), `--justify-normal` (`left`), `--line-height`, `--width-card` (`285px`), `--width-card-medium` (`460px`), `--width-card-wide` (`800px`), `--width-content` (`1080px`).
- **Mandatory de-defaulting & fixes:**
  1. Replace **`--color-secondary: #920de9`** (stock purple) and dark-mode `#e20de9`.
  2. Darken `--color-text-secondary` (default `#999` on `#fff` fails 4.5:1 AA) and input/select border (uses `--color-bg-secondary: #e9e9e9` → fails SC 1.4.11 >=3:1).
  3. Add `@media (prefers-reduced-motion: reduce) { dialog { animation: none; } }` (`scroll-behavior` already guarded, `dialog` keyframe is not).
  4. Remove `scrollbar-width: none` on `dialog` if long forms scroll inside it (users need scroll affordance).
  5. Do not use `<b>`/`<em>` inside navigation prose expecting inline emphasis — MVP turns `a b` and `a em` into padded buttons.

---

### 2.8 Chota (`chota`, `v0.9.2` main / `v0.8.1` releases)

Ultra-tiny (`~3.0–3.5 KB` gz) micro framework with a 12-col fluid grid and plug-and-play CSS variables.

```html
<link rel="stylesheet" href="https://unpkg.com/chota@0.9.2/dist/chota.min.css">
<!-- npm install chota -->
```
- **Exact `:root` vars:** `--bg-color` (`#fff`), `--bg-secondary-color` (`#f3f3f6`), `--color-primary` (`#14854F`), `--color-lightGrey` (`#d2d6dd`), `--color-grey` (`#747681`), `--color-darkGrey` (`#3f4144`), `--color-error` (`#d43939`), `--color-success` (`#28bd14`), `--grid-maxWidth` (`120rem` = 1200px), `--grid-gutter` (`2rem`), `--font-size` (`1.6rem`), `--font-color` (`#333333`), `--font-family-sans`, `--font-family-mono`.
- **Dark mode:** **Manual only** — CSS does NOT include `@media (prefers-color-scheme: dark)`. Define `body.dark { ... }` and toggle `.dark` via JS.
- **Grid:** `.container`, `.row` (`.reverse` supported), `.col` (auto equal-width), `.col-1`…`.col-12` (`>=600px`), `.col-N-md` (`>=900px`), `.col-N-lg` (`>=1200px`), all `100%` `<600px`. Line break: `<div class="is-full-width"></div>`.
- **Components:** Buttons (`.button` + `.primary`, `.secondary`, `.dark`, `.error`, `.success`, `.outline`, `.clear`, `.icon`, `.icon-only`), `.nav` (`.nav-left`, `.nav-center`, `.nav-right`, `.brand`, `.active` / `[aria-current="page"]`), `.card` (`<header>`), `.tabs` (`.is-full`, `> a[aria-current="page"]` — link navigation only, **not** ARIA tab panels), `.tag` (`.is-small`, `.is-large`), `details.dropdown` (absolute `:last-child` at `left: 0`, no collision logic or click-outside close), `.grouped` (horizontal inputs), striped tables.
- **Utilities (`src/_util.css`):** `.bg-{primary|light|dark|grey|error|success}`, `.bd-*`, `.text-{primary|light|dark|grey|error|success|white}`, `.text-{center|left|right|justify|uppercase|lowercase|capitalize}`, `.pull-{left|right}`, `.is-full-screen`, `.is-full-width`, `.is-full-height`, `.is-{vertical-align|horizontal-align|center|right|left}`, `.is-fixed`, `.is-paddingless`, `.is-marginless`, `.is-pointer`, `.is-rounded`, `.clearfix`, `.is-hidden`, `.hide-{xs|sm|md|lg|pr}`.
- **Gotchas:** Heavy `!important` usage across `_util.css` makes overrides painful; `.text-left/right` and `.pull-left/right` are physical (not RTL-logical); `--color-lightGrey` (`#d2d6dd`) borders fail SC 1.4.11; `v0.9.2` is stale from 2023 (last GitHub Release tag is `v0.8.1`).

---

## 3. Four Compact Working Tutorials

### 3.1 Oat — Semantic Form, Native `<dialog>` & Anchor-Linked `<ot-tabs>`

Demonstrates: de-defaulted `light-dark()` tokens with SC 1.4.11 `--input` contrast, visible `<label>`s, enabled Submit + inline `aria-invalid` error, **inline error inside `<dialog>` (no corner toast!)**, `tabular-nums`, `<ot-tabs data-anchor>`, and hidden-input sync for `<ot-taginput>` (`#202`).

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Service Quotas</title>
  <link rel="stylesheet" href="https://unpkg.com/@knadh/oat@1.1.1/oat.min.css">
  <script src="https://unpkg.com/@knadh/oat@1.1.1/oat.min.js" defer></script>
  <style>
    :root {
      --primary: light-dark(#1d2b4f, #c7d3f0);
      --primary-foreground: light-dark(#fafafa, #141824);
      --input: light-dark(#76767e, #8a8a96); /* SC 1.4.11 >=3:1 border */
      --border: light-dark(#d4d4d8, #3f3f46);
      --ring: light-dark(#1d2b4f, #93b4f5);
    }
    .num { font-variant-numeric: tabular-nums; text-align: end; }
    @media (prefers-reduced-motion: reduce) {
      :root { --transition-fast: 0ms; --transition: 0ms; }
    }
  </style>
</head>
<body class="container p-4">
  <header class="hstack justify-between mb-6">
    <h1>Service quotas</h1>
    <button type="button" commandfor="invite-dialog" command="show-modal">Invite member</button>
  </header>

  <ot-tabs data-anchor="section">
    <div role="tablist">
      <button type="button" role="tab" id="usage">Usage</button>
      <button type="button" role="tab" id="alerts">Alert routing</button>
    </div>

    <div role="tabpanel">
      <div class="table mt-4">
        <table>
          <thead>
            <tr><th>Metric</th><th class="num">Used</th><th class="num">Limit</th><th>Status</th></tr>
          </thead>
          <tbody>
            <tr><td>Requests / min</td><td class="num">4,120</td><td class="num">10,000</td><td><span class="badge" data-variant="success">Healthy</span></td></tr>
            <tr><td>Storage (GB)</td><td class="num">8.2</td><td class="num">10.0</td><td><span class="badge" data-variant="warning">82%</span></td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div role="tabpanel">
      <form id="routing-form" class="vstack mt-4" novalidate>
        <div data-field>
          <label for="webhook-url">Webhook URL</label>
          <input id="webhook-url" name="webhook" type="url" autocomplete="url" aria-describedby="webhook-err">
          <div id="webhook-err" class="error" role="status" hidden>Enter an https:// URL.</div>
        </div>
        <div data-field>
          <label for="tag-entry">Escalation tags</label>
          <!-- #202 workaround: mirror ot-taginput array into a hidden field -->
          <ot-taginput id="tag-widget" value="on-call, billing">
            <input id="tag-entry" placeholder="Add tag, press Enter">
          </ot-taginput>
          <input type="hidden" name="tags" id="tags-hidden" value="on-call,billing">
        </div>
        <div class="hstack">
          <!-- Always enabled; validate inline on submit -->
          <button type="submit">Save routing</button>
        </div>
      </form>
    </div>
  </ot-tabs>

  <dialog id="invite-dialog" aria-labelledby="invite-title">
    <form id="invite-form" novalidate>
      <header><h2 id="invite-title">Invite member</h2></header>
      <div class="vstack">
        <div id="invite-err" role="alert" data-variant="error" hidden>Enter a valid work email.</div>
        <label data-field>
          Email address
          <input id="invite-email" name="email" type="email" autocomplete="email" aria-describedby="invite-err">
        </label>
      </div>
      <footer class="hstack justify-end mt-4">
        <button type="button" commandfor="invite-dialog" command="close" class="outline">Cancel</button>
        <button type="submit">Send invite</button>
      </footer>
    </form>
  </dialog>

  <script>
    const tags = document.getElementById('tag-widget');
    const tagsHidden = document.getElementById('tags-hidden');
    tags.addEventListener('input', (e) => { tagsHidden.value = e.detail.join(','); });

    // Inline error inside modal — never trigger ot.toast() while <dialog> is open
    const inviteForm = document.getElementById('invite-form');
    const inviteEmail = document.getElementById('invite-email');
    const inviteErr = document.getElementById('invite-err');
    inviteForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const valid = inviteEmail.value.includes('@') && inviteEmail.checkValidity();
      inviteEmail.setAttribute('aria-invalid', String(!valid));
      inviteErr.hidden = valid;
      if (!valid) { inviteEmail.focus(); return; }
      document.getElementById('invite-dialog').close('invited');
      ot.toast('Invitation sent.', '', { variant: 'success' }); // Safe: dialog is now closed
    });

    // Routing form validation
    document.getElementById('routing-form').addEventListener('submit', (e) => {
      e.preventDefault();
      const url = document.getElementById('webhook-url');
      const err = document.getElementById('webhook-err');
      const ok = url.value.startsWith('https://');
      url.setAttribute('aria-invalid', String(!ok));
      err.hidden = ok;
      if (!ok) url.focus();
    });
  </script>
</body>
</html>
```

### 3.2 µCSS — Zero-JS Compact Admin / Tool Page (`slate` theme)

Demonstrates: zero JS shipped, `data-density="compact"`, `slate` neutral theme, link `<nav>` (`aria-current="page"`, **not** `role="tab"`), `<details class="dropdown">`, `table.table-striped.table-hover` inside `.overflow-auto`, `tabular-nums`, server-rendered inline error state (`aria-invalid="true"`), and visible `<label>`s. *(Pin exact `@2.x.x` + generated SHA-384 SRI hash in production.)*

```html
<!DOCTYPE html>
<html lang="en" data-density="compact">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Job Queue — Ops</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@digicreon/mucss@2/dist/mu.slate.min.css">
  <style>
    :root {
      --mu-font-family: "IBM Plex Sans", system-ui, sans-serif;
      --mu-border-radius: 0.25rem;
      --mu-primary-light: #1e3a5f;
      --mu-primary-dark: #93b4f5;
    }
    .num { font-variant-numeric: tabular-nums; text-align: end; }
    @media (prefers-reduced-motion: reduce) {
      :root { --mu-transition: 0ms; }
    }
  </style>
</head>
<body>
  <header class="container">
    <nav aria-label="Primary">
      <ul><li><strong>Ops Console</strong></li></ul>
      <ul>
        <li><a href="/jobs" aria-current="page">Jobs</a></li>
        <li><a href="/workers">Workers</a></li>
        <li>
          <details class="dropdown">
            <summary>Actions</summary>
            <ul>
              <li><a href="/jobs/export.csv">Export CSV</a></li>
              <li><a href="/settings">Settings</a></li>
            </ul>
          </details>
        </li>
      </ul>
    </nav>
  </header>

  <main class="container">
    <div class="row">
      <div class="col-12 col-lg-8">
        <h1>Queue jobs</h1>
        <div class="overflow-auto">
          <table class="table-striped table-hover table-bordered">
            <thead>
              <tr><th>ID</th><th>Queue</th><th class="num">Retries</th><th class="num">Duration (ms)</th><th>State</th></tr>
            </thead>
            <tbody>
              <tr>
                <td><code>job_91a</code></td><td>mail</td><td class="num">0</td><td class="num">142</td>
                <td><span class="badge badge-success">Done</span></td>
              </tr>
              <tr>
                <td><code>job_91b</code></td><td>billing</td><td class="num">3</td><td class="num">4,820</td>
                <td><span class="badge badge-error">Failed</span></td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <div class="col-12 col-lg-4">
        <article>
          <header><h2>Retry job</h2></header>
          <!-- Server-rendered error example (zero JS): POST returns aria-invalid + <small> -->
          <form method="post" action="/jobs/retry" novalidate>
            <label for="job-id">Job ID</label>
            <input id="job-id" name="job_id" value="job_??" aria-invalid="true" aria-describedby="job-id-err">
            <small id="job-id-err" class="c-error">Unknown job ID. Use format job_xxx.</small>
            <label>
              <input type="checkbox" name="reset_backoff" value="1"> Reset backoff timer
            </label>
            <footer>
              <button type="submit" class="btn-primary">Queue retry</button>
            </footer>
          </form>
        </article>
      </div>
    </div>
  </main>
</body>
</html>
```

### 3.3 Bulma v1 — De-Defaulted SaaS Layout + Validated Form

Demonstrates: Dart Sass `@use ... with (...)` stripping Inter/turquoise/card shadow defaults, `.menu-list a` RTL fix, `.grid` smart grid, `--bulma-*-on-scheme` / soft+bold dark-mode-safe colors, visible `<label>`s, enabled Submit, `tabular-nums`, and minimal accessible JS for `.navbar-burger` (Bulma ships zero JS).

```scss
// styles.scss — compile with Dart Sass: npx sass styles.scss styles.css --style=compressed
@use "bulma/sass" with (
  $family-primary: '"IBM Plex Sans", system-ui, sans-serif',
  $family-code: '"JetBrains Mono", ui-monospace, monospace',
  $primary: #1f4e5f,
  $link: #1c568c,
  $radius: 3px,
  $radius-large: 4px,
  $input-shadow: none
);
.card, .box { --bulma-card-shadow: none; --bulma-box-shadow: none; border: 1px solid var(--bulma-border); }
.menu-list a { text-align: start; } /* fixes Bulma 1.0.4 physical text-align: left RTL bug */
.is-num { font-variant-numeric: tabular-nums; text-align: end; }
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { transition-duration: 0.01ms !important; animation-duration: 0.01ms !important; }
}
```
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Billing — Acme Cloud</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <nav class="navbar" style="border-bottom: 1px solid var(--bulma-border)" aria-label="Main navigation">
    <div class="navbar-brand">
      <a class="navbar-item has-text-weight-bold" href="/">Acme Cloud</a>
      <button type="button" class="navbar-burger" aria-label="Menu" aria-expanded="false" data-target="nav-menu">
        <span aria-hidden="true"></span><span aria-hidden="true"></span><span aria-hidden="true"></span><span aria-hidden="true"></span>
      </button>
    </div>
    <div id="nav-menu" class="navbar-menu">
      <div class="navbar-start">
        <a class="navbar-item" href="/billing" aria-current="page">Billing</a>
        <a class="navbar-item" href="/keys">API keys</a>
      </div>
    </div>
  </nav>

  <main class="section">
    <div class="container">
      <div class="grid is-col-min-12 mb-5">
        <div class="cell box"><p class="has-text-weight-medium">Month-to-date</p><p class="title is-4 is-num">$1,240.00</p></div>
        <div class="cell box"><p class="has-text-weight-medium">Seats used</p><p class="title is-4 is-num">14 / 20</p></div>
        <div class="cell box">
          <p class="has-text-weight-medium">Status</p>
          <span class="tag has-background-success-soft has-text-success-bold">Active</span>
        </div>
      </div>

      <form id="billing-form" class="box" style="max-width: 36rem" novalidate>
        <h1 class="title is-4">Invoice contact</h1>
        <div class="field">
          <label class="label" for="bill-email">Billing email</label>
          <div class="control">
            <input class="input" id="bill-email" type="email" autocomplete="email" aria-describedby="bill-email-err">
          </div>
          <p id="bill-email-err" class="help is-danger" role="status" hidden>Enter a valid email address.</p>
        </div>
        <div class="field">
          <button type="submit" class="button is-primary">Save contact</button>
        </div>
      </form>
    </div>
  </main>

  <script>
    // Bulma ships zero JS: wire burger aria-expanded + class toggle yourself
    const burger = document.querySelector('.navbar-burger');
    burger?.addEventListener('click', () => {
      const target = document.getElementById(burger.dataset.target);
      const open = burger.classList.toggle('is-active');
      target?.classList.toggle('is-active', open);
      burger.setAttribute('aria-expanded', String(open));
    });
    document.getElementById('billing-form').addEventListener('submit', (e) => {
      e.preventDefault();
      const input = document.getElementById('bill-email');
      const err = document.getElementById('bill-email-err');
      const ok = input.value.includes('@') && input.checkValidity();
      input.classList.toggle('is-danger', !ok);
      input.setAttribute('aria-invalid', String(!ok));
      err.hidden = ok;
      if (!ok) input.focus();
    });
  </script>
</body>
</html>
```

### 3.4 Open Props + Native `<dialog>` / `popover` Starter (NO `normalize`)

Demonstrates: token-only Open Props imports (`open-props/style` — **no** `extra/normalize`), custom minimal reset, non-system heading stack (`--font-transitional`), tinted `--shadow-color`, SC 1.4.11 control borders, `light-dark()` + `color-scheme: light dark`, `prefers-reduced-motion`, native `popover` info panel, and native `<dialog>` with inline error state.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Token Starter</title>
  <!-- Load tokens ONLY — skip open-props/normalize.min.css -->
  <link rel="stylesheet" href="https://unpkg.com/open-props@1.7.23/open-props.min.css">
  <style>
    :root {
      color-scheme: light dark;
      --bg: light-dark(var(--sand-0), var(--gray-11));
      --surface: light-dark(#fff, var(--gray-10));
      --ink: light-dark(var(--gray-9), var(--gray-1));
      --control-border: light-dark(var(--gray-6), var(--gray-5)); /* SC 1.4.11 >=3:1 */
      --brand: light-dark(#1d4d4f, #7fd1c9);
      --brand-ink: light-dark(#fff, #0d2224);
      --shadow-color: 185 30% 15%; /* overrides stock 220 3% 15% */
    }
    *, *::before, *::after { box-sizing: border-box; }
    body {
      margin: 0; padding: var(--size-5);
      background: var(--bg); color: var(--ink);
      font-family: var(--font-humanist); line-height: var(--font-lineheight-3);
    }
    h1, h2 { font-family: var(--font-transitional); font-weight: var(--font-weight-6); line-height: var(--font-lineheight-1); }
    button, input {
      font: inherit; padding: var(--size-2) var(--size-3);
      border-radius: var(--radius-2); border: var(--border-size-1) solid var(--control-border);
      background: var(--surface); color: var(--ink);
    }
    button.primary { background: var(--brand); border-color: var(--brand); color: var(--brand-ink); cursor: pointer; }
    [popover], dialog {
      background: var(--surface); color: var(--ink);
      border: var(--border-size-1) solid var(--control-border);
      border-radius: var(--radius-2); padding: var(--size-4);
      box-shadow: var(--shadow-3);
      max-inline-size: min(30rem, calc(100vw - var(--size-6)));
    }
    dialog::backdrop { background: rgb(0 0 0 / 0.5); }
    .num { font-variant-numeric: tabular-nums; }
    .err { color: light-dark(var(--red-9), var(--red-3)); margin-block-start: var(--size-1); }
    @media (prefers-reduced-motion: no-preference) {
      button { transition: background-color 140ms var(--ease-2); }
    }
  </style>
</head>
<body>
  <main style="max-inline-size: 48rem; margin-inline: auto;">
    <h1>Deployment token</h1>
    <p>Active keys: <strong class="num">3</strong></p>

    <div style="display: flex; gap: var(--size-3); flex-wrap: wrap;">
      <button type="button" class="primary" id="open-key-dialog">Create token</button>
      <button type="button" popovertarget="scope-info">Scope details</button>
    </div>

    <div id="scope-info" popover>
      <p style="margin: 0;">Read-only tokens cannot trigger deploys or modify billing.</p>
    </div>

    <dialog id="key-dialog" aria-labelledby="key-dialog-title">
      <form id="key-form" novalidate>
        <h2 id="key-dialog-title" style="margin-block-start: 0;">Create token</h2>
        <label for="key-name" style="display: block; margin-block-end: var(--size-1);">Token name</label>
        <input id="key-name" name="name" style="inline-size: 100%;" aria-describedby="key-err">
        <p id="key-err" class="err" role="alert" hidden>Enter at least 3 characters.</p>
        <div style="display: flex; gap: var(--size-2); justify-content: flex-end; margin-block-start: var(--size-4);">
          <button type="button" id="close-key-dialog">Cancel</button>
          <button type="submit" class="primary">Create</button>
        </div>
      </form>
    </dialog>
  </main>

  <script>
    const dlg = document.getElementById('key-dialog');
    document.getElementById('open-key-dialog').addEventListener('click', () => dlg.showModal());
    document.getElementById('close-key-dialog').addEventListener('click', () => dlg.close());
    document.getElementById('key-form').addEventListener('submit', (e) => {
      e.preventDefault();
      const name = document.getElementById('key-name');
      const err = document.getElementById('key-err');
      const ok = name.value.trim().length >= 3;
      name.setAttribute('aria-invalid', String(!ok));
      err.hidden = ok;
      if (!ok) { name.focus(); return; }
      dlg.close('created');
    });
  </script>
</body>
</html>
```

---

## 4. `WRONG -> RIGHT` Agent Mistakes Table

| # | WRONG (Common Agent Mistake) | RIGHT (Verified Fix) |
|---|---|---|
| 1 | Adding `.btn`, `.card`, `.form-control`, `.grid` classes to classless kits (`Simple.css`, `MVP.css`, `matcha.css`) | Write raw semantic HTML (`<button>`, `<article>`, `<section><aside>`, `<label>+<input>`); only use documented opt-in classes (Simple.css: `.button`/`.notice`; matcha: `.layout-simple`) |
| 2 | Dropping `@picocss/pico@latest` CDN link into new projects as "maintained minimal CSS" | Pico CSS was **archived Oct 4, 2026** (`v2.1.1` final). Use **`@digicreon/mucss@2`** or **`@knadh/oat@1.1.1`** for new work |
| 3 | Importing `open-props/normalize` (`normalize.min.css`) alongside `open-props` tokens by default | Import **`open-props/style`** only (or individual token packs) + your minimal reset; `extra/normalize` forces 900-weight headings, indigo/purple links, centered `td`/`th`, `svg:not([width])` blowout, and borderless inputs |
| 4 | Shipping Bulma `.modal`, `.navbar-burger`, `.dropdown`, or µCSS `<dialog>` / `.tabs` with zero JS and assuming click/Esc/focus work | Bulma and µCSS bundle **zero JS**. Wire `.showModal()`, `Escape`, backdrop click, `aria-expanded`, and focus return — or use native `<details>`/`<dialog>`/`popover` |
| 5 | Using stock Bulma defaults (`Inter`, `#00d1b2` turquoise, soft drop-shadow cards) or legacy v0.9 `@import` overrides | Customize via Dart Sass **`@use "bulma/sass" with (...)`** overriding `$family-primary`, `$primary`, `$radius`, and strip `.card`/`.box` shadow |
| 6 | Treating Bulma `bulma.min.css` as a "tiny ~5 KB micro framework" | Full `bulma.min.css` is **`~65 KB` gz** (`themes` layer alone = `16.8 KB` gz). Use modular Sass `@use` or pick **Oat**/`µCSS`/`Simple.css` |
| 7 | Copying Pico CSS classes (`.secondary`, `.contrast`, `.outline`, `.grid`, `table.striped`) into µCSS v2 | Use µCSS classes: **`.btn-secondary`**, **`.btn-contrast`**, **`.btn-outline`**, **`.row` + `.col-*`**, **`.table-striped`** |
| 8 | Copying the `@1.4.6` SRI hashes from `mucss.org/documentation/installation` onto `@digicreon/mucss@2` CDN tags | Compute SHA-384 dynamically for your exact pinned `2.x.x` version (`openssl dgst -sha384 -binary \| openssl base64 -A`) |
| 9 | Copying `mu.tabs.md`'s `<a href="#" role="tab">` for tab panels | Use `<button type="button" role="tab" aria-selected aria-controls>` with roving `tabindex` + arrow keys for panels; use plain `<a href>` + `aria-current="page"` (no `role="tab"`) for page nav |
| 10 | Leaving Oat's default `--input: light-dark(#e4e4e7, #3f3f46)` or MVP's `#e9e9e9` input border and `#999` muted text | Darken control borders to `>=3:1` against background (**SC 1.4.11**) and muted text to `>=4.5:1` (**SC 1.4.3**); replace MVP's `--color-secondary: #920de9` |
| 11 | Expecting `<ot-taginput>` inside an Oat `<form>` to include tags in `FormData` automatically | Known issue `knadh/oat#202`: mirror `e.detail` into a hidden `<input type="hidden">` on `input` |
| 12 | Calling `ot.toast(...)` to report validation errors while an Oat `<dialog>` is open | Never put corner toasts over/inside modals. Show inline `role="alert"` / `aria-invalid="true"` inside the `<dialog>`, and only fire `ot.toast` *after* closing |
| 13 | Forgetting `<html color-mode="user">` on MVP.css or assuming automatic OS dark mode on Chota | MVP defaults to **light-only** unless `color-mode="user"` is set; Chota requires **`body.dark`** toggled via your own JS |
| 14 | Using `<b>`/`<em>` inside MVP.css links expecting bold/italic text | MVP turns `<a><b>`, `<a><strong>` into solid buttons and `<a><em>`, `<a><i>` into outlined buttons |
| 15 | Assuming Bulma 1.0.4 `.menu-list` mirrors in RTL, or disabling Submit until a form looks valid | Override `.menu-list a { text-align: start; }` in Bulma 1.0.4 RTL apps. Always keep `<button type="submit">` **enabled** and render inline errors on submit |
| 16 | Ignoring `prefers-reduced-motion` on Simple.css `scroll-behavior` or MVP.css `dialog` animation | Override `html { scroll-behavior: auto; }` (Simple.css) and `dialog { animation: none; }` (MVP.css) inside `@media (prefers-reduced-motion: reduce)` |
| 17 | Setting `--mu-primary` only instead of `--mu-primary-light` / `--mu-primary-dark` in µCSS | Override the `-light` and `-dark` source tokens on `:root` so theme switching stays aligned |
| 18 | Shipping `Franken UI` (`franken-ui/ui`) on new builds or expecting PR merges on `knadh/oat` | `franken-ui/ui` is deprecated in favor of `<1.0` preview `0build`; `knadh/oat` accepts issues only (no external PRs since Dec 21, 2026) |

---

## 5. Source URL Index (Directly Fetched)

- **Oat:** `https://oat.ink/` · `https://oat.ink/usage/` · `https://oat.ink/components/` · `https://oat.ink/components/table/` · `https://oat.ink/components/tabs/` · `https://oat.ink/components/toast/` · `https://oat.ink/components/tooltip/` · `https://oat.ink/customizing/` · `https://raw.githubusercontent.com/knadh/oat/master/README.md` · `https://raw.githubusercontent.com/knadh/oat/master/package.json` · `https://raw.githubusercontent.com/knadh/oat/master/src/css/01-theme.css` · `https://raw.githubusercontent.com/knadh/oat/master/src/css/utilities.css` · `https://github.com/knadh/oat/releases` · `https://github.com/knadh/oat/issues/74`
- **µCSS:** `https://mucss.org/` · `https://mucss.org/llms.txt` · `https://mucss.org/llms-install.md` · `https://mucss.org/documentation` · `https://mucss.org/documentation/installation` · `https://mucss.org/themes` · `https://raw.githubusercontent.com/Digicreon/muCSS/main/README.md` · `https://raw.githubusercontent.com/Digicreon/muCSS/main/package.json` · `https://raw.githubusercontent.com/Digicreon/muCSS/main/documentation/mu.variables.md` · `https://raw.githubusercontent.com/Digicreon/muCSS/main/documentation/mu.dark-mode.md` · `https://raw.githubusercontent.com/Digicreon/muCSS/main/documentation/mu.density.md` · `https://raw.githubusercontent.com/Digicreon/muCSS/main/documentation/mu.modal.md` · `https://raw.githubusercontent.com/Digicreon/muCSS/main/documentation/mu.tabs.md`
- **Bulma v1:** `https://bulma.io/documentation/` · `https://bulma.io/documentation/start/alternative-versions/` · `https://bulma.io/documentation/features/dark-mode/` · `https://bulma.io/documentation/grid/smart-grid/` · `https://raw.githubusercontent.com/jgthms/bulma/main/package.json`
- **Open Props:** `https://open-props.style/` · `https://raw.githubusercontent.com/argyleink/open-props/main/src/index.css` · `https://raw.githubusercontent.com/argyleink/open-props/main/src/extra/normalize.src.css` · `https://raw.githubusercontent.com/argyleink/open-props/main/src/props.fonts.css` · `https://raw.githubusercontent.com/argyleink/open-props/main/src/props.borders.css` · `https://raw.githubusercontent.com/argyleink/open-props/main/src/props.media.css` · `https://raw.githubusercontent.com/argyleink/open-props/main/src/props.colors.css` · `https://raw.githubusercontent.com/argyleink/open-props/main/src/props.shadows.css`
- **matcha.css:** `https://matcha.mizu.sh/` · `https://github.com/lowlighter/matcha/releases`
- **Simple.css:** `https://simplecss.org/` · `https://raw.githubusercontent.com/kevquirk/simple.css/main/simple.css` · `https://github.com/kevquirk/simple.css/releases`
- **MVP.css:** `https://andybrewer.github.io/mvp/` · `https://raw.githubusercontent.com/andybrewer/mvp/master/mvp.css` · `https://raw.githubusercontent.com/andybrewer/mvp/master/package.json`
- **Chota:** `https://jenil.github.io/chota/` · `https://raw.githubusercontent.com/jenil/chota/main/package.json` · `https://github.com/jenil/chota/releases` · `https://raw.githubusercontent.com/jenil/chota/main/src/chota.css` · `https://raw.githubusercontent.com/jenil/chota/main/src/_util.css` · `https://raw.githubusercontent.com/jenil/chota/main/src/_card.css` · `https://raw.githubusercontent.com/jenil/chota/main/src/_tab.css` · `https://raw.githubusercontent.com/jenil/chota/main/src/_tag.css` · `https://raw.githubusercontent.com/jenil/chota/main/src/_dropdown.css` · `https://raw.githubusercontent.com/jenil/chota/main/src/_nav.css`
- **Legacy:** `https://raw.githubusercontent.com/pure-css/pure/main/LICENSE`

*(Secondary search-indexed evidence used only for release/benchmark/archive/issue verification: `picocss.com/docs/maintenance`, `github.com/picocss/pico`, `github.com/franken-ui/ui`, `opensourcedrop.com/tools/franken-ui/ui`, `github.com/milligram/milligram`, `npmjs.com/package/purecss`, `npmjs.com/package/open-props`, `mucss.org/comparison`, `skeletonic.com/benchmarks`, `asoctemplates.com/blog/bulma-vs-sass`, `lambdatest.com/blog/responsive-lightweight-css-frameworks`, `arxiv.org/pdf/2610.32934.pdf`, `reporadar.spreix.com/repos/knadh/oat`.)*
