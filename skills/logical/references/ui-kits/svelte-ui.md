# Svelte 5 UI Ecosystem: Bits UI v2 + shadcn-svelte + Skeleton v5

> Verified as of Dec 2026 — check local `package.json` / `node_modules` docs / official `llms.txt` before assuming newer APIs.

> **Companion guides (read alongside this manual):** [ui-unslop-workflow.md](../ui-unslop-workflow.md) (de-slop/redesign passes) · [design-md-contract.md](../design-md-contract.md) + [DESIGN.template.md](../../resources/DESIGN.template.md) (lock tokens) · [component-catalog.md](../component-catalog.md) + [confused-pairs.md](../confused-pairs.md) (widget choice) · [microcopy-and-noise.md](../microcopy-and-noise.md) (Delete Test) · [accessibility-semantics.md](../accessibility-semantics.md) · [responsive-layout.md](../responsive-layout.md) · [modern-web-platform-and-perf.md](../modern-web-platform-and-perf.md) · [runtime-verification.md](../runtime-verification.md) · [systematic-debugging.md](../systematic-debugging.md) · [convergence-protocol.md](../convergence-protocol.md) (zero-finding stop) · [open-source-ui-kits.md](../open-source-ui-kits.md) (other kits).

## 1. Stack Matrix, Requirements & Routing

| Library | Version (Dec 2026) | License | Engine / Base | Peer Requirements | Role |
|---|---|---|---|---|---|
| `bits-ui` | `2.24.4` (`packages/bits-ui/package.json`) | MIT | Headless Svelte 5 runes (`@floating-ui/dom ^1.8.0`, `tabbable ^6.5.1`, `runed`, `svelte-toolbelt ^0.10.7`) | `svelte ^5.33.0`, `@internationalized/date ^3.8.1`, `node >=20` | Default headless primitive layer |
| `shadcn-svelte` | `1.8.2` CLI (`packages/cli/package.json`) | MIT | Copy-in source wrapping `bits-ui` + Tailwind v4 (`cn ^0.3.0`) | `svelte ^5.0.0`, Tailwind v4 (`@tailwindcss/vite`), `tw-animate-css` | Default styled copy-in kit |
| `@skeletonlabs/skeleton` | `5.0.7` (`packages/skeleton/package.json`) | MIT | CSS-first Tailwind v4 design system + 24 themes | `tailwindcss ^4.0.0` (`@tailwindcss/forms` required for form utilities) | Theme + CSS element layer |
| `@skeletonlabs/skeleton-svelte` | `5.0.7` (`packages/skeleton-svelte/package.json`) | MIT | Functional Svelte 5 components on 29 `@zag-js/*` machines + `@internationalized/date` | `svelte ^5.40.0` (raised from `^5.29.0` in v4) | Styled/headless Zag.js component kit |
| `@melt-ui/svelte` / `melt` | `0.86.6` (Mar 2025) / `0.44.0` (`packages/melt/package.json`) | MIT | Pre-1.0 builder library (`@melt-ui/svelte`: Svelte 4; `melt`: Svelte 5 runes rewrite, `svelte ^5.30.1`) | Pre-1.0; minor breaking changes allowed | Legacy / niche only |

**Choose the right layer (`Not for X: use Y`):**
- **Not for** Svelte 4 (`export let`, `on:click`, `let:`, `<slot>`): Bits UI v1+/v2, current `shadcn-svelte`, and Skeleton v5 require **Svelte 5 runes** (`$props`, `$state`, `$derived`, `$bindable`, `{#snippet}`). Svelte 4 projects are stuck on `bits-ui@0.x` (last updated Dec 2024) or `tw3.shadcn-svelte.com`.
- **Not for** greenfield headless primitives on Melt UI: both `@melt-ui/svelte` (`0.86.6`, stale since Mar 2025) and its runes rewrite `melt` (`0.44.0`, `next.melt-ui.com`) remain **pre-1.0**. Use **`bits-ui`** unless migrating existing Melt code.
- **Not for** Tailwind v4-less bespoke CSS: use **`bits-ui`** directly with `data-*` selectors or CSS Modules/scoped styles via `child` snippet.
- **Not for** mixing Skeleton with Flowbite Svelte or DaisyUI: Skeleton docs explicitly mark them unsupported due to overlapping Tailwind class names and color tokens. Skeleton **does** pair with headless `bits-ui`.
- **Not for** raw Bits UI `Pagination` expecting full screen-reader landmarks out of the box: Bits UI emits a `<div>` root with `data-selected` and no `aria-current`. Add `role="navigation"`, `aria-label`, and `aria-current="page"`, or use **`shadcn-svelte` `Pagination`** or **Skeleton `Pagination`** (`type="link"` + `getPageUrl` for real `<a href>`).
- **Not for** Tailwind v3 in `shadcn-svelte` / Skeleton v5: both assume **Tailwind CSS v4** (`@import "tailwindcss"`, `@theme`, `@custom-variant`, `@tailwindcss/vite`).

---

## 2. Quick Setup & De-Defaulting

### 2.1 Bits UI v2 (`bits-ui`)

```bash
npm install bits-ui @internationalized/date
```

- Subpath exports: `"bits-ui"` (all 43 components, utilities, types) and `"bits-ui/experimental/agent"` (tree-shaken WebMCP/agent bridge: `createAgent`, `registerTools`, `registerAgentControl`; supports 24 components via `snapshot`, `act`, `query`).
- Zero built-in visual theme — style via `class` prop, `style` prop (string or CSS object), or `[data-*]` selectors in global CSS (`app.css`). State hooks include `[data-state="open"|"closed"]`, `[data-disabled]`, `[data-highlighted]`, `[data-selected]`, plus mount-transition hooks `[data-starting-style]` and `[data-ending-style]`.
- Exposed sizing CSS vars follow `--bits-<component>-*` (e.g., `--bits-select-anchor-width`, `--bits-combobox-content-available-height`, `--bits-accordion-content-height`).

```css
/* src/app.css — global data-attribute styling + reduced-motion guard */
[data-accordion-content] {
  overflow: hidden;
  height: 0;
  transition: height 200ms ease-out;
}
[data-accordion-content][data-state="open"] {
  height: var(--bits-accordion-content-height);
}
[data-popover-content] {
  opacity: 1;
  transform: scale(1);
  transition: opacity 150ms ease, transform 150ms ease;
}
[data-popover-content][data-starting-style],
[data-popover-content][data-ending-style] {
  opacity: 0;
  transform: scale(0.96);
}
@media (prefers-reduced-motion: reduce) {
  [data-accordion-content],
  [data-popover-content] {
    transition: none;
  }
}
```

**Verified v2 packaging & build traps:**
- **Rollup/Vite `manualChunks` TDZ (`huntabyte/bits-ui#1972`):** forcing `svelte` + `bits-ui` into one manual vendor chunk triggers `ReferenceError: Cannot access '...' before initialization` due to internal circular imports. Exclude `svelte` and `bits-ui` from `manualChunks`.
- **Nested SvelteKit 2 peer audit noise (`runed`):** reported in Dec 2026 reviews against SvelteKit 3 apps (`bits-ui` pins an older `runed` whose optional peer pulls SvelteKit 2 copies into `node_modules`). Do not run `npm audit fix --force` (it can downgrade `bits-ui` to `2.11.7`).

### 2.2 `shadcn-svelte` (Tailwind v4 + OKLCH)

```bash
npx sv create my-app --add tailwindcss
npx shadcn-svelte@latest init
npx shadcn-svelte@latest add button field input select checkbox dialog alert-dialog
```

**CLI commands & options:**
- `init` flags: `--preset <code>`, `--base-color <neutral|stone|zinc|mauve|olive|mist|taupe>`, `--css <path>`, `--lib-alias`, `--components-alias`, `--utils-alias`, `--hooks-alias`, `--ui-alias`, `--reinstall` / `--no-reinstall`, `--no-deps-install`, `--skip-preflight`, `--proxy <url>`.
- `add [components...]`: `-a/--all`, `-y/--yes`, `-o/--overwrite`, `--no-deps-install`, `--skip-preflight`, `--proxy`.
- `apply <preset>`: `--only theme` or `--only font` (updates tokens/fonts without overwriting components).
- `registry build [registry.json]`: `-o/--output <dir>` (default `./static/r`).
- **Config drift warning:** `docs/components-json.md` still lists `gray`/`slate` as `tailwind.baseColor` choices; CLI `preset.ts` & `cli.md` use `neutral | stone | zinc | mauve | olive | mist | taupe`. `default` style is deprecated; preset v2 styles (`PRESET_STYLES` in `packages/cli/src/preset/preset.ts`) are `nova` (index 0 default), `vega`, `maia`, `lyra`, `mira`, `luma`, `sera`, `rhea`.
- **Dark mode:** `npm i mode-watcher`, mount `<ModeWatcher />` in `src/routes/+layout.svelte`, call `toggleMode()` / `setMode("light"|"dark")` / `resetMode()`.
- **Icon imports:** use deep imports from `@lucide/svelte` (replaces deprecated `lucide-svelte` and `svelte-radix`): `import CheckIcon from "@lucide/svelte/icons/check";`. Never barrel-import from `@lucide/svelte`.

**De-defaulting & verified SC 1.4.11 contrast fixes (`src/routes/layout.css`):**
Stock defaults (`preset.ts` + `docs/theming.md` `neutral` scaffold):
- Default preset font (`PRESET_FONTS[0]`): `"inter"`.
- Default preset radius (`PRESET_RADII.default`): `0.5rem`; `docs/theming.md` neutral CSS scaffold uses `--radius: 0.625rem` (`--radius-sm`…`--radius-4xl` derive via `calc(var(--radius) * ...)`).
- **Computed WCAG 2.2 defects in stock `neutral` tokens:**
  - Light `--input: oklch(0.922 0 0)` (`#e5e5e5`) on `--background: oklch(1 0 0)` (`#fff`) = **1.26:1** (fails SC 1.4.11 `>=3:1`).
  - Dark `--input: oklch(1 0 0 / 15%)` (sRGB composite `#2f2f2f`) on `--background: oklch(0.145 0 0)` (`#0a0a0a`) = **1.47:1** (`#3a3a3a` on `--card` = **1.57:1**; fails SC 1.4.11).
  - Light `--ring: oklch(0.708 0 0)` (`#a1a1a1`) on `#fff` = **2.59:1** (fails SC 1.4.11 focus indicator contrast).
  - Light `--muted-foreground: oklch(0.556 0 0)` (`#737373`) = **4.73:1**; `--destructive: oklch(0.577 0.245 27.325)` (`#e7000b`) = **4.76:1** (both pass SC 1.4.3).

```css
/* src/routes/layout.css — de-defaulted tokens (no Inter, distinct radius, >=3:1 borders) */
@import "tailwindcss";
@import "tw-animate-css";
@import "shadcn-svelte/tailwind.css";
@import "@fontsource-variable/ibm-plex-sans";
@import "@fontsource-variable/ibm-plex-mono";
@custom-variant dark (&:is(.dark *));

@theme inline {
  --font-sans: "IBM Plex Sans Variable", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono Variable", ui-monospace, monospace;
  --color-background: var(--background); --color-foreground: var(--foreground);
  --color-card: var(--card); --color-card-foreground: var(--card-foreground);
  --color-popover: var(--popover); --color-popover-foreground: var(--popover-foreground);
  --color-primary: var(--primary); --color-primary-foreground: var(--primary-foreground);
  --color-secondary: var(--secondary); --color-secondary-foreground: var(--secondary-foreground);
  --color-muted: var(--muted); --color-muted-foreground: var(--muted-foreground);
  --color-accent: var(--accent); --color-accent-foreground: var(--accent-foreground);
  --color-destructive: var(--destructive); --color-border: var(--border);
  --color-input: var(--input); --color-ring: var(--ring);
  --radius-sm: calc(var(--radius) * 0.6); --radius-md: calc(var(--radius) * 0.8);
  --radius-lg: var(--radius); --radius-xl: calc(var(--radius) * 1.4);
}

:root {
  --radius: 0.375rem; /* overrides stock 0.5rem / 0.625rem */
  --background: oklch(0.99 0.003 95); --foreground: oklch(0.18 0.012 240);
  --card: oklch(1 0 0); --card-foreground: oklch(0.18 0.012 240);
  --popover: oklch(1 0 0); --popover-foreground: oklch(0.18 0.012 240);
  --primary: oklch(0.42 0.11 190); --primary-foreground: oklch(0.98 0 0); /* slate-teal, no stock purple */
  --secondary: oklch(0.94 0.008 95); --secondary-foreground: oklch(0.2 0.012 240);
  --muted: oklch(0.94 0.008 95); --muted-foreground: oklch(0.46 0.012 240);
  --accent: oklch(0.93 0.018 190); --accent-foreground: oklch(0.2 0.03 190);
  --destructive: oklch(0.51 0.2 26); --border: oklch(0.86 0.006 95); /* hairlines only */
  --input: oklch(0.55 0 0); /* #717171: 4.85:1 on #fff (SC 1.4.11) */
  --ring: oklch(0.42 0.11 190); /* matches primary, >=3:1 focus ring */
}

.dark {
  --background: oklch(0.145 0 0); --foreground: oklch(0.96 0.004 95);
  --card: oklch(0.205 0 0); --card-foreground: oklch(0.96 0.004 95);
  --popover: oklch(0.205 0 0); --popover-foreground: oklch(0.96 0.004 95);
  --primary: oklch(0.76 0.1 190); --primary-foreground: oklch(0.14 0.02 190);
  --secondary: oklch(0.26 0 0); --secondary-foreground: oklch(0.96 0.004 95);
  --muted: oklch(0.26 0 0); --muted-foreground: oklch(0.72 0 0);
  --accent: oklch(0.28 0.02 190); --accent-foreground: oklch(0.96 0.004 95);
  --destructive: oklch(0.704 0.191 22.216); --border: oklch(1 0 0 / 12%);
  --input: oklch(0.55 0 0); /* #717171: 4.08:1 on bg, 3.69:1 on card */
  --ring: oklch(0.76 0.1 190);
}
```

### 2.3 Skeleton v5 (`@skeletonlabs/skeleton` + `@skeletonlabs/skeleton-svelte`)

```bash
npm i -D @skeletonlabs/skeleton @skeletonlabs/skeleton-svelte @tailwindcss/forms
# Upgrading from v4? Raise svelte >=5.40.0 first, then run codemod:
npx skeleton@latest migrate skeleton-5
```

- **Attribute placement (v3+):** `data-theme="<name>"` goes on **`<html>`**, not `<body>`.
- **Scoped themes caveat (`skeletonlabs/skeleton#3984`, `#4301`):** preset themes match `[data-theme="<name>"]` and rely on root propagation; do not expect full isolated nested subtree theming without testing every variable.
- **Dark mode strategy:** media (`prefers-color-scheme`) is default. Switch to selector with `@custom-variant dark (&:where(.dark, .dark *));` or attribute with `@custom-variant dark (&:where([data-mode=dark], [data-mode=dark] *));`. Dual-tone pairings like `bg-surface-50-950` emit CSS `light-dark(...)`.
- **v4 -> v5 breaking token renames (all verified in `migrate-from-v4.md`):**
  - `--base-font-family` -> `--typo-base--font-family` (and `--base-font-size`, `--base-font-color`, `--base-font-color-dark`, `--base-line-height`, `--base-font-weight`, `--base-font-style`, `--base-letter-spacing` -> `--typo-base--*`)
  - `--heading-font-family` -> `--typo-heading--font-family` (`--heading-font-size` and `--heading-line-height` **removed**; derived from `--text-scaling`)
  - `--anchor-*` -> `--typo-anchor--*` (`--anchor-text-decoration*` -> `--typo-anchor--*--text-decoration-line`)
  - `--body-background-color` / `-dark` -> `--color-root-bg-light` / `--color-root-bg-dark`
  - Removed: `--default-divide-width`, `card-hover` (`card` auto-applies hover to `<a>`/`<button>`), `@variant theme-[name]` (use `[data-theme="name"]`). Input Group replaced by Field Group.
- **Computed SC 1.4.11 defect in `cerberus` (`form-inputs.css` & `form-selects.css`):** `.input` and `.select` set `border-width: 0` and draw an **inset `box-shadow` ring** using `--tw-ring-color: var(--color-surface-300-700)`. In `cerberus.css`:
  - Light `surface-300` (`oklch(0.72 0 0)`) on `surface-50` (`oklch(0.99 0 0)`) = **2.41:1** (fails SC 1.4.11).
  - Dark `surface-700` (`oklch(0.39 0 0)`) on `surface-950` (`oklch(0.18 0 0)`) = **1.96:1** (fails SC 1.4.11).
  - Light anchor `--color-primary-500` on `surface-50` = **4.48:1** (just below SC 1.4.3 `4.5:1`).
  - Fix: `--tw-ring-color: light-dark(var(--color-surface-500), var(--color-surface-400))` gives **5.59:1** light (`4.40:1` on `surface-100` card) and **5.16:1** dark (`4.39:1` on `surface-900` card). For inputs sitting on `surface-100-900` cards, use an explicit darker/lighter border (`>=3:1`).
- **Descender clipping bug (`skeletonlabs/skeleton#4540`):** v5 `.select` sets `line-height: var(--field-size)` (= `1`), clipping `g`/`y`/`p` descenders in `system-ui`, `Segoe UI`, `Montserrat`. Override `.select { line-height: 1.5; }`.

```html
<!-- src/app.html — switch off default data-theme="cerberus" -->
<html lang="en" data-theme="pine">
  <head>%sveltekit.head%</head>
  <body><div>%sveltekit.body%</div></body>
</html>
```

```css
/* src/routes/layout.css — Skeleton v5 de-defaulted setup */
@import "tailwindcss";
@plugin "@tailwindcss/forms";                    /* required for .input, .select, .textarea */
@import "@skeletonlabs/skeleton";
@import "@skeletonlabs/skeleton-svelte";
@import "@skeletonlabs/skeleton/themes/pine";    /* swap off default cerberus; import only used themes */
@import "@fontsource/ibm-plex-sans/400.css";
@import "@fontsource/ibm-plex-sans/600.css";
@import "@fontsource/newsreader/600.css";

@custom-variant dark (&:where(.dark, .dark *));

/* Override Skeleton v5 theme tokens (NOT v4 --base-font-family / --heading-font-family) */
[data-theme="pine"] {
  --typo-base--font-family: "IBM Plex Sans", system-ui, sans-serif;
  --typo-heading--font-family: "Newsreader", Georgia, serif;
  --typo-anchor--font-family: inherit;
  --typo-anchor--color-light: var(--color-primary-800);
  --typo-anchor--color-dark: var(--color-primary-200);
  --radius-base: 0.25rem;
  --radius-container: 0.5rem;
}

/* SC 1.4.11 >=3:1 resting control outline (Skeleton uses inset ring, not border) + #4540 descender fix */
.input,
.select,
.textarea {
  --tw-ring-color: light-dark(var(--color-surface-500), var(--color-surface-400));
}
.select {
  line-height: 1.5;
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

---

## 3. Complete Component Catalog

### 3.1 Bits UI v2 (`bits-ui` `2.24.4`) — 43 Components, 5 Utilities, 4 Type Helpers

| Category | Components (ALL 43 from `bits-ui.com/llms.txt`) |
|---|---|
| **Form & Input (14)** | `Button`, `Checkbox`, `Combobox`, `Input`, `Label`, `PinInput`, `RadioGroup`, `RatingGroup`, `Select`, `Slider`, `Switch`, `Textarea`, `Toggle`, `ToggleGroup` |
| **Date & Time (8)** | `Calendar`, `DateField`, `DatePicker`, `DateRangeField`, `DateRangePicker`, `RangeCalendar`, `TimeField`, `TimeRangeField` *(all use immutable `@internationalized/date` `DateValue`, 1-indexed months)* |
| **Overlays & Menus (9)** | `AlertDialog`, `Command`, `ContextMenu`, `Dialog`, `DropdownMenu`, `LinkPreview`, `Menubar`, `Popover`, `Tooltip` |
| **Disclosure & Layout (8)** | `Accordion`, `AspectRatio`, `Collapsible`, `NavigationMenu`, `ScrollArea`, `Separator`, `Tabs`, `Toolbar` |
| **Display & Feedback (4)** | `Avatar`, `Meter`, `Pagination`, `Progress` |

*Exact count verification: 14 (Form/Input) + 8 (Date/Time) + 9 (Overlays/Menus) + 8 (Disclosure/Layout) + 4 (Display/Feedback) = **43**.*

- **Utilities (5):** `BitsConfig`, `IsUsingKeyboard`, `mergeProps`, `Portal`, `useId`.
- **Type helpers (4):** `WithElementRef`, `WithoutChild`, `WithoutChildrenOrChild`, `WithoutChildren`.
- **Experimental subpath (`bits-ui/experimental/agent`):** `createAgent`, `registerTools`, `registerAgentControl` (24 components auto-register: `Input`, `Textarea`, `PinInput`, `Checkbox`, `Switch`, `Slider`, `RatingGroup`, `Select`, `Combobox`, `RadioGroup`, `Toggle`, `ToggleGroup`, `Command`, `Dialog`, `AlertDialog`, `Popover`, `DropdownMenu`, `ContextMenu`, `Menubar`, `Tabs`, `Accordion`, `Collapsible`, `Pagination`, `Button`).
- **Floating `*.Content` requiring two-level `{ wrapperProps, props, open }` in `child` snippet:** `Combobox.Content`, `DatePicker.Content`, `DateRangePicker.Content`, `DropdownMenu.Content`, `LinkPreview.Content`, `Menubar.Content`, `Popover.Content`, `Select.Content`, `Tooltip.Content`.
- **Discriminated `type="single" | "multiple"` root prop (replaced v0 `multiple`):** `Accordion.Root`, `Combobox.Root`, `Select.Root`, `ToggleGroup.Root`, `Slider` (multi-thumb).

### 3.2 `shadcn-svelte` (`1.8.2`) — 66 Core Components, 21 AI Elements, 2 Utilities

| Category | Components (ALL 66 from `shadcn-svelte.com/llms.txt`) |
|---|---|
| **Form & Input (17)** | `Button`, `Button Group`, `Calendar`, `Checkbox`, `Combobox` *(composition of `Popover` + `Command`)*, `Date Picker`, `Field`, `Input`, `Input Group`, `Input OTP`, `Label`, `Native Select`, `Radio Group`, `Select`, `Slider`, `Switch`, `Textarea` |
| **Layout & Navigation (8)** | `Accordion`, `Breadcrumb`, `Navigation Menu`, `Resizable` *(`paneforge`)*, `Scroll Area`, `Separator`, `Sidebar`, `Tabs` |
| **Overlays & Dialogs (11)** | `Alert Dialog` *(adds `size="sm"` + `AlertDialog.Media`)*, `Command`, `Context Menu`, `Dialog` *(adds `showCloseButton`)*, `Drawer` *(`vaul-svelte`)*, `Dropdown Menu`, `Hover Card`, `Menubar`, `Popover`, `Sheet`, `Tooltip` |
| **Feedback & Status (7)** | `Alert`, `Badge`, `Empty`, `Progress`, `Skeleton`, `Sonner` *(`svelte-sonner`)*, `Spinner` |
| **Display & Media (14)** | `Aspect Ratio`, `Attachment`, `Avatar`, `Bubble`, `Card`, `Carousel` *(Embla)*, `Chart` *(LayerChart)*, `Data Table` *(`@tanstack/svelte-table`)*, `Item`, `Kbd`, `Marker`, `Message`, `Table`, `Typography` |
| **Misc (9)** | `Code Block`, `Collapsible`, `Message Scroller`, `Pagination`, `Questionnaire`, `Range Calendar`, `Toggle`, `Toggle Group`, `Trace` |

- **AI Elements (21 patterns, Oct 2026 release):** `Chain of Thought`, `Chat`, `Checkpoint`, `Confirmation`, `Context`, `File Tree`, `Inline Citation`, `Message`, `Model Selector`, `Plan`, `Prompt Input`, `Queue`, `Reasoning`, `Sources`, `Stack Trace`, `Subagent`, `Suggestion`, `Task`, `Terminal`, `Test Results`, `Tool`.
- **Utilities (2):** `scroll-fade`, `shimmer`.
- **Theme presets (`preset.ts`):** 8 styles (`nova`, `vega`, `maia`, `lyra`, `mira`, `luma`, `sera`, `rhea`), 7 base colors (`neutral`, `stone`, `zinc`, `mauve`, `olive`, `mist`, `taupe`), 24 theme accents, 26 fonts (`inter` default), 5 radii (`default: 0.5rem`, `none: 0rem`, `small: 0.45rem`, `medium: 0.625rem`, `large: 0.875rem`).
- **Built-in `Select.Value` difference vs raw Bits UI:** Bits UI v1+ removed `Select.Value`; `shadcn-svelte`'s wrapper **provides** `<Select.Value placeholder="..." />`, which reads labels from `Select.Item` only when open — **always pass `items={options}` to `Select.Root`** or closed triggers display the raw `value` string.

### 3.3 Skeleton v5 (`@skeletonlabs/skeleton` + `@skeletonlabs/skeleton-svelte` `5.0.7`)

**Framework Components (31 module exports in `packages/skeleton-svelte/src/index.ts`; 32 docs pages since `progress` splits into Linear + Circular):**

| Category | Exports (`@skeletonlabs/skeleton-svelte`) |
|---|---|
| **Forms & Pickers (9)** | `Combobox`, `DatePicker`, `FileUpload`, `Listbox`, `RatingGroup`, `SegmentedControl`, `Slider`, `Switch`, `TagsInput` |
| **Overlays & Menus (6)** | `Dialog` *(use `role="alertdialog"` for alert dialogs; position `Content` for Drawer)*, `FloatingPanel`, `Menu`, `Popover`, `Portal`, `Tooltip` |
| **Navigation & Layout (5)** | `AppBar`, `Navigation` *(`layout="bar" \| "rail" \| "sidebar"`)*, `Pagination` *(`type="link"` + `getPageUrl`)*, `Steps`, `Tabs` |
| **Disclosure & Structure (3)** | `Accordion`, `Collapsible`, `TreeView` |
| **Display & Feedback (7)** | `Avatar`, `Carousel`, `Marquee`, `Progress` *(Linear + Circular docs)*, `QrCode`, `Toast`, `ToggleGroup` |
| **Utilities & Hooks (2)** | `LocaleProvider`, `useListCollection` *(hook)* |

*Note: `Dialog` is intentionally headless in Skeleton v5 (no default styles). Use `element` snippet (`{#snippet element(attributes)}`) to swap root elements such as rendering `<a>` inside `Tabs.Trigger`.*

**Tailwind CSS Components (10 docs pages, `@skeletonlabs/skeleton`):**
`Badges` (`.badge`), `Buttons` (`.btn`, `.btn-icon`, `.btn-{xs..9xl}`, `.btn-group`), `Cards` (`.card`), `Chips` (`.chip`), `Dialogs` (native `<dialog>`), `Disclosures` (`<details>`), `Dividers` (`.hr`, `.vr`), `Forms and Inputs` (`.fieldset`, `.legend`, `.label`, `.label-text`, `.input`, `.input-ghost`, `.select`, `.textarea`, `.field-{xs..9xl}`, meter/progress/radio/check), `Placeholders` (`.placeholder`), `Tables` (`.table-wrap`, `.table`, `.table-zebra`).

**Tailwind Utilities (3):** `Corner Shapes` (`--corner-shape-base`, `--corner-shape-container` — progressive enhancement), `Masks`, `Presets` (`preset-filled`, `preset-tonal`, `preset-outlined`, plus `-brand` and `-{color}-{light}-{dark}` pairings).

**Official Built-In Themes (ALL 24 in `packages/skeleton/src/themes/`):**
`catppuccin`, `cerberus` *(docs default)*, `concord`, `crimson`, `dracula` *(v5)*, `fennec`, `hamlindigo`, `legacy`, `mint`, `modern`, `mona`, `nosh`, `nouveau`, `pine`, `reign`, `rocket`, `rose`, `rosepine` *(v5)*, `sahara`, `seafoam`, `terminus`, `vintage`, `vox`, `wintry`.
*Themes bundle structural tokens (`--text-scaling`, `--radius-base`, `--radius-container`, `--typo-*`), not just colors. Import via `@import "@skeletonlabs/skeleton/themes/<name>";`.*

**Color tokens:** 7 palettes (`primary`, `secondary`, `tertiary`, `success`, `warning`, `error`, `surface`) × 11 shades (`50`–`950`) + `-contrast-{shade}` + light/dark pairings (`{prop}-{color}-{light}-{dark}`, excluding `500`) + `brand` (`--color-brand-light`/`-dark`, `-contrast-*`).

---

## 4. Working Tutorials (Svelte 5 Runes + `logical` Laws)

### 4.1 `shadcn-svelte` Validated Form (Visible Labels, Enabled Submit, Inline Errors)

*Requires `npx shadcn-svelte@latest add field input select checkbox button`. Laws applied: visible `<Field.Label for>`, `Checkbox` (not `Switch`) for deferred save, **enabled Submit** (`novalidate` prevents native tooltip bubbles so inline `<Field.Error>` always explains failures), SC 1.4.11 `--input` from §2.2, zero corner toast.*

```svelte
<script lang="ts">
  import * as Field from "$lib/components/ui/field/index.js";
  import * as Select from "$lib/components/ui/select/index.js";
  import { Button } from "$lib/components/ui/button/index.js";
  import { Checkbox } from "$lib/components/ui/checkbox/index.js";
  import { Input } from "$lib/components/ui/input/index.js";

  const roles = [
    { value: "viewer", label: "Viewer (read only)" },
    { value: "editor", label: "Editor (write drafts)" },
    { value: "admin", label: "Admin (manage members)" },
  ];
  type Errors = Partial<Record<"name" | "email" | "role" | "terms", string>>;
  let fullName = $state(""), email = $state(""), role = $state(""), statusMessage = $state("");
  let acceptedTerms = $state(false), submitted = $state(false), saving = $state(false);
  let errors = $state<Errors>({});

  function validate(): Errors {
    const next: Errors = {};
    if (!fullName.trim()) next.name = "Enter a full name.";
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.trim())) next.email = "Enter a valid email address, such as alex@example.com.";
    if (!role) next.role = "Choose a workspace role.";
    if (!acceptedTerms) next.terms = "Confirm workspace access terms before sending.";
    return next;
  }
  const revalidate = () => { if (submitted) errors = validate(); };

  async function handleSubmit(e: SubmitEvent) {
    e.preventDefault();
    if (saving) return; // guards double-submit since aria-disabled keeps focusability
    submitted = true;
    statusMessage = "";
    errors = validate();
    if (Object.keys(errors).length > 0) {
      const k = Object.keys(errors)[0];
      document.getElementById(k === "role" ? "invite-role" : `invite-${k}`)?.focus();
      return;
    }
    saving = true;
    try {
      const res = await fetch("/api/invites", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ name: fullName.trim(), email: email.trim(), role }),
      });
      if (!res.ok) throw new Error(`Request failed (${res.status}). Try again.`);
      statusMessage = `Invite sent to ${email.trim()}.`;
      fullName = ""; email = ""; role = ""; acceptedTerms = false; submitted = false; errors = {};
    } catch (err) {
      statusMessage = err instanceof Error ? err.message : "Could not send invite. Try again.";
    } finally {
      saving = false;
    }
  }
</script>

<!-- novalidate lets custom inline Field.Error render instead of browser bubbles -->
<form class="w-full max-w-md space-y-6" novalidate onsubmit={handleSubmit}>
  <Field.Set>
    <Field.Legend>Invite member</Field.Legend>
    <Field.Group>
      <Field.Field data-invalid={errors.name ? "" : undefined}>
        <Field.Label for="invite-name">Full name</Field.Label>
        <Input id="invite-name" name="name" autocomplete="name" bind:value={fullName} oninput={revalidate}
          aria-invalid={errors.name ? "true" : undefined} aria-describedby={errors.name ? "invite-name-error" : undefined} />
        {#if errors.name}
          <!-- Verify generated field-error.svelte forwards ...restProps so id attaches -->
          <Field.Error id="invite-name-error">{errors.name}</Field.Error>
        {/if}
      </Field.Field>

      <Field.Field data-invalid={errors.email ? "" : undefined}>
        <Field.Label for="invite-email">Work email</Field.Label>
        <Input id="invite-email" name="email" type="email" autocomplete="email" bind:value={email} oninput={revalidate}
          aria-invalid={errors.email ? "true" : undefined} aria-describedby={errors.email ? "invite-email-error" : undefined} />
        {#if errors.email}
          <Field.Error id="invite-email-error">{errors.email}</Field.Error>
        {/if}
      </Field.Field>

      <Field.Field data-invalid={errors.role ? "" : undefined}>
        <Field.Label for="invite-role">Role</Field.Label>
        <!-- Pass items so Select.Value renders label (not raw value) while menu is closed -->
        <Select.Root type="single" name="role" items={roles} bind:value={role} onValueChange={revalidate}>
          <Select.Trigger id="invite-role" class="w-full" aria-invalid={errors.role ? "true" : undefined}
            aria-describedby={errors.role ? "invite-role-error" : undefined}>
            <Select.Value placeholder="Choose role" />
          </Select.Trigger>
          <!-- Gotcha #2877: ensure select-content.svelte keeps max-h-(--bits-select-content-available-height) -->
          <Select.Content>
            <Select.Group>
              {#each roles as item (item.value)}
                <Select.Item value={item.value} label={item.label}>{item.label}</Select.Item>
              {/each}
            </Select.Group>
          </Select.Content>
        </Select.Root>
        {#if errors.role}
          <Field.Error id="invite-role-error">{errors.role}</Field.Error>
        {/if}
      </Field.Field>

      <!-- Deferred opt-in uses Checkbox, never Switch -->
      <Field.Field data-invalid={errors.terms ? "" : undefined}>
        <div class="flex items-start gap-2">
          <Checkbox id="invite-terms" name="terms" bind:checked={acceptedTerms} onCheckedChange={revalidate}
            aria-invalid={errors.terms ? "true" : undefined} aria-describedby={errors.terms ? "invite-terms-error" : undefined} />
          <Field.Label for="invite-terms" class="font-normal">Grant access under workspace security terms</Field.Label>
        </div>
        {#if errors.terms}
          <Field.Error id="invite-terms-error">{errors.terms}</Field.Error>
        {/if}
      </Field.Field>
    </Field.Group>
  </Field.Set>

  {#if statusMessage}
    <p role="status" aria-live="polite" class="text-sm text-foreground">{statusMessage}</p>
  {/if}

  <!-- Keep Submit enabled until submitting; never disable to hide missing fields -->
  <div class="flex items-center gap-3">
    <Button type="submit" aria-disabled={saving}>{saving ? "Sending…" : "Send invite"}</Button>
    <Button type="reset" variant="outline" onclick={() => { errors = {}; submitted = false; statusMessage = ""; }}>Reset</Button>
  </div>
</form>
```

### 4.2 Bits UI v2 `Dialog`, `AlertDialog` & `Combobox` with `{#snippet child({ props })}`

*Demonstrates `bind:open`, `type="single"`, **two-level `{ wrapperProps, props, open }` for floating `Combobox.Content`**, `forceMount` + reduced-motion-safe Svelte transitions, non-auto-closing `AlertDialog.Action`, and inline modal errors (no corner toast inside modals).*

```svelte
<script lang="ts">
  import { AlertDialog, Combobox, Dialog, Label } from "bits-ui";
  import { fade, scale } from "svelte/transition";
  import CheckIcon from "@lucide/svelte/icons/check";
  import ChevronsUpDownIcon from "@lucide/svelte/icons/chevrons-up-down";
  import XIcon from "@lucide/svelte/icons/x";

  const regions = [
    { value: "eu-central-1", label: "Frankfurt (eu-central-1)" },
    { value: "eu-west-1", label: "Ireland (eu-west-1)" },
    { value: "us-east-1", label: "Virginia (us-east-1)" },
    { value: "ap-northeast-1", label: "Tokyo (ap-northeast-1)" },
    { value: "ap-southeast-1", label: "Singapore (ap-southeast-1)" },
    { value: "sa-east-1", label: "São Paulo (sa-east-1)" },
  ];

  let editOpen = $state(false), deleteOpen = $state(false), deleting = $state(false), reducedMotion = $state(false);
  let selectedRegion = $state("eu-central-1"), search = $state(""), deleteError = $state("");

  $effect(() => {
    const mq = window.matchMedia("(prefers-reduced-motion: reduce)");
    reducedMotion = mq.matches;
    const onChange = (e: MediaQueryListEvent) => (reducedMotion = e.matches);
    mq.addEventListener("change", onChange);
    return () => mq.removeEventListener("change", onChange);
  });

  const filteredRegions = $derived(
    search.trim() === "" ? regions : regions.filter((r) => r.label.toLowerCase().includes(search.trim().toLowerCase())),
  );
  const animMs = $derived(reducedMotion ? 0 : 140);

  async function confirmDelete() {
    if (deleting) return;
    deleting = true; deleteError = "";
    try {
      const res = await fetch("/api/clusters/primary", { method: "DELETE" });
      if (!res.ok) throw new Error(`Delete failed (${res.status}). Retry or cancel.`);
      deleteOpen = false; // AlertDialog.Action does NOT auto-close in Bits UI v1+/v2
    } catch (err) {
      deleteError = err instanceof Error ? err.message : "Delete failed. Retry."; // inline alert, no corner toast
    } finally {
      deleting = false;
    }
  }
</script>

<div class="flex flex-wrap gap-3">
  <Dialog.Root bind:open={editOpen}>
    <!-- Custom trigger element: ALWAYS spread {...props} so ARIA, ref, and handlers attach -->
    <Dialog.Trigger>
      {#snippet child({ props })}
        <button {...props} type="button"
          class="rounded border border-zinc-500 px-3 py-2 text-sm font-medium hover:bg-zinc-100 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-teal-700">
          Change region
        </button>
      {/snippet}
    </Dialog.Trigger>
    <Dialog.Portal>
      <Dialog.Overlay forceMount>
        {#snippet child({ props, open })}
          {#if open}<div {...props} transition:fade={{ duration: animMs }} class="fixed inset-0 z-50 bg-black/50"></div>{/if}
        {/snippet}
      </Dialog.Overlay>
      <Dialog.Content forceMount>
        {#snippet child({ props, open })}
          {#if open}
            <div {...props} transition:scale={{ start: 0.96, duration: animMs }}
              class="fixed top-1/2 left-1/2 z-50 w-full max-w-md -translate-x-1/2 -translate-y-1/2 rounded-md border border-zinc-300 bg-white p-6 shadow-lg">
              <div class="flex items-start justify-between gap-4">
                <Dialog.Title class="text-lg font-semibold">Primary region</Dialog.Title>
                <Dialog.Close aria-label="Close dialog" class="rounded p-1 hover:bg-zinc-100 focus-visible:outline-2 focus-visible:outline-teal-700">
                  <XIcon class="size-4" />
                </Dialog.Close>
              </div>
              <Dialog.Description class="mt-1 text-sm text-zinc-700">Select the region for new writes.</Dialog.Description>
              <div class="mt-4 space-y-1.5">
                <Label.Root for="region-input" class="text-sm font-medium">Region</Label.Root>
                <Combobox.Root type="single" name="region" items={regions} bind:value={selectedRegion}
                  onOpenChangeComplete={(o) => { if (!o) search = ""; }}>
                  <div class="relative">
                    <Combobox.Input id="region-input" oninput={(e) => (search = e.currentTarget.value)} placeholder="Filter regions"
                      class="w-full rounded border border-zinc-500 bg-white py-2 pr-9 pl-3 text-sm focus-visible:outline-2 focus-visible:outline-teal-700" />
                    <Combobox.Trigger aria-label="Toggle region list" class="absolute inset-y-0 right-0 flex items-center px-2.5 text-zinc-700">
                      <ChevronsUpDownIcon class="size-4" />
                    </Combobox.Trigger>
                  </div>
                  <Combobox.Portal>
                    <!-- Floating Content MUST wrap unstyled wrapperProps around styled props -->
                    <Combobox.Content forceMount sideOffset={6}>
                      {#snippet child({ wrapperProps, props: contentProps, open: listOpen })}
                        {#if listOpen}
                          <div {...wrapperProps}>
                            <div {...contentProps} transition:fade={{ duration: animMs }}
                              class="z-[60] max-h-[var(--bits-combobox-content-available-height)] w-[var(--bits-combobox-anchor-width)] overflow-y-auto rounded border border-zinc-400 bg-white p-1 shadow-md">
                              <Combobox.Viewport>
                                {#each filteredRegions as r (r.value)}
                                  <Combobox.Item value={r.value} label={r.label}
                                    class="flex cursor-default items-center justify-between rounded px-2.5 py-2 text-sm outline-none data-[highlighted]:bg-zinc-100">
                                    {#snippet children({ selected })}
                                      <span>{r.label}</span>
                                      {#if selected}<CheckIcon class="size-4" />{/if}
                                    {/snippet}
                                  </Combobox.Item>
                                {:else}
                                  <p class="px-2.5 py-2 text-sm text-zinc-600">No matching regions.</p>
                                {/each}
                              </Combobox.Viewport>
                            </div>
                          </div>
                        {/if}
                      {/snippet}
                    </Combobox.Content>
                  </Combobox.Portal>
                </Combobox.Root>
              </div>
              <div class="mt-6 flex justify-end gap-2">
                <Dialog.Close class="rounded border border-zinc-500 px-3 py-1.5 text-sm">Cancel</Dialog.Close>
                <Dialog.Close class="rounded bg-teal-800 px-3 py-1.5 text-sm font-medium text-white">Save region</Dialog.Close>
              </div>
            </div>
          {/if}
        {/snippet}
      </Dialog.Content>
    </Dialog.Portal>
  </Dialog.Root>

  <AlertDialog.Root bind:open={deleteOpen}>
    <AlertDialog.Trigger>
      {#snippet child({ props })}
        <button {...props} type="button"
          class="rounded border border-red-700 px-3 py-2 text-sm font-medium text-red-800 hover:bg-red-50 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-red-700">
          Delete cluster
        </button>
      {/snippet}
    </AlertDialog.Trigger>
    <AlertDialog.Portal>
      <AlertDialog.Overlay class="fixed inset-0 z-50 bg-black/50" />
      <AlertDialog.Content
        class="fixed top-1/2 left-1/2 z-50 w-full max-w-sm -translate-x-1/2 -translate-y-1/2 rounded-md border border-zinc-300 bg-white p-6 shadow-lg">
        <AlertDialog.Title class="text-lg font-semibold">Delete primary cluster?</AlertDialog.Title>
        <AlertDialog.Description class="mt-1 text-sm text-zinc-700">Deletes all replicas and backups permanently.</AlertDialog.Description>
        {#if deleteError}
          <p role="alert" class="mt-3 rounded border border-red-700 bg-red-50 px-3 py-2 text-sm text-red-900">{deleteError}</p>
        {/if}
        <div class="mt-6 flex justify-end gap-2">
          <AlertDialog.Cancel disabled={deleting} class="rounded border border-zinc-500 px-3 py-1.5 text-sm">Cancel</AlertDialog.Cancel>
          <!-- Action stays open on click so async validation/errors remain visible inside the modal -->
          <AlertDialog.Action disabled={deleting} onclick={confirmDelete}
            class="rounded bg-red-700 px-3 py-1.5 text-sm font-medium text-white disabled:opacity-60">
            {deleting ? "Deleting…" : "Delete cluster"}
          </AlertDialog.Action>
        </div>
      </AlertDialog.Content>
    </AlertDialog.Portal>
  </AlertDialog.Root>
</div>
```

### 4.3 Skeleton v5 Themed Dashboard (`data-theme="pine"`, `tabular-nums`, Reduced Motion)

*Pair with `app.html` + `layout.css` from §2.3 (off `cerberus`, custom font tokens, SC 1.4.11 `.input`/`.select` ring fix, `.select` descender fix, `prefers-reduced-motion`). No nested `.card > .card`; table rows stay non-interactive with explicit action link in the final cell.*

```svelte
<script lang="ts">
  import ActivityIcon from "@lucide/svelte/icons/activity";
  import ServerIcon from "@lucide/svelte/icons/server";
  import SettingsIcon from "@lucide/svelte/icons/settings";
  import { Navigation, Progress, Tabs } from "@skeletonlabs/skeleton-svelte";

  const navItems = [
    { label: "Overview", href: "/dashboard", icon: ActivityIcon },
    { label: "Services", href: "/services", icon: ServerIcon },
    { label: "Settings", href: "/settings", icon: SettingsIcon },
  ];
  const kpis = [
    { label: "Monthly spend", value: "$14,280.40", delta: "+3.2%" },
    { label: "Requests (24h)", value: "1,842,901", delta: "-1.1%" },
    { label: "Error rate", value: "0.14%", delta: "-0.04 pp" },
    { label: "Quota used", value: "68%", delta: "680 / 1,000 GB" },
  ];
  const services = [
    { id: "api-gw", name: "API Gateway", region: "eu-central-1", p95Ms: 42, reqPerSec: 1240, state: "Healthy" },
    { id: "billing", name: "Billing Worker", region: "eu-west-1", p95Ms: 118, reqPerSec: 84, state: "Degraded" },
    { id: "search", name: "Search Index", region: "us-east-1", p95Ms: 63, reqPerSec: 492, state: "Healthy" },
  ];
  let query = $state(""), regionFilter = $state("all");
  const filtered = $derived(services.filter((s) =>
    s.name.toLowerCase().includes(query.trim().toLowerCase()) && (regionFilter === "all" || s.region === regionFilter)
  ));
</script>

<div class="grid min-h-dvh grid-cols-1 md:grid-cols-[14rem_1fr]">
  <Navigation layout="sidebar" class="border-b border-surface-300-700 p-3 md:border-r md:border-b-0">
    <Navigation.Header class="px-2 pb-4">
      <a href="/dashboard" class="h5 font-bold">Northwind Ops</a>
    </Navigation.Header>
    <Navigation.Content>
      <Navigation.Group>
        <Navigation.Menu>
          {#each navItems as item (item.href)}
            {@const Icon = item.icon}
            <Navigation.TriggerAnchor href={item.href}>
              <Icon class="size-4" />
              <Navigation.TriggerText>{item.label}</Navigation.TriggerText>
            </Navigation.TriggerAnchor>
          {/each}
        </Navigation.Menu>
      </Navigation.Group>
    </Navigation.Content>
  </Navigation>

  <main class="mx-auto w-full max-w-6xl space-y-6 p-4 md:p-8">
    <header class="flex flex-wrap items-end justify-between gap-4 border-b border-surface-300-700 pb-4">
      <h1 class="h2">Operations</h1>
      <div class="flex flex-wrap items-end gap-3">
        <label class="label w-52">
          <span class="label-text">Filter service</span>
          <input class="input" type="search" bind:value={query} placeholder="Service name" />
        </label>
        <label class="label w-44">
          <span class="label-text">Region</span>
          <select class="select" bind:value={regionFilter}>
            <option value="all">All regions</option>
            <option value="eu-central-1">eu-central-1</option>
            <option value="eu-west-1">eu-west-1</option>
            <option value="us-east-1">us-east-1</option>
          </select>
        </label>
      </div>
    </header>

    <!-- Flat hairlined KPI band — avoids card-inside-card clutter -->
    <section aria-label="Key metrics" class="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
      {#each kpis as kpi (kpi.label)}
        <div class="card border border-surface-300-700 bg-surface-50-950 p-4">
          <p class="text-xs font-medium text-surface-700-300">{kpi.label}</p>
          <p class="mt-1 text-2xl font-semibold tabular-nums">{kpi.value}</p>
          <p class="mt-1 text-xs tabular-nums text-surface-700-300">{kpi.delta}</p>
        </div>
      {/each}
    </section>

    <Tabs defaultValue="services">
      <Tabs.List>
        <Tabs.Trigger value="services">Services</Tabs.Trigger>
        <Tabs.Trigger value="capacity">Storage quota</Tabs.Trigger>
        <Tabs.Indicator />
      </Tabs.List>

      <Tabs.Content value="services" class="pt-4">
        <div class="table-wrap">
          <table class="table table-zebra">
            <thead>
              <tr>
                <th scope="col">Service</th><th scope="col">Region</th>
                <th scope="col" class="text-right">p95 (ms)</th><th scope="col" class="text-right">Req / s</th>
                <th scope="col">Status</th><th scope="col"><span class="sr-only">Actions</span></th>
              </tr>
            </thead>
            <tbody>
              {#each filtered as svc (svc.id)}
                <tr>
                  <td class="font-medium">{svc.name}</td>
                  <td>{svc.region}</td>
                  <td class="text-right tabular-nums">{svc.p95Ms}</td>
                  <td class="text-right tabular-nums">{svc.reqPerSec.toLocaleString("en-US")}</td>
                  <td><span class="badge {svc.state === 'Healthy' ? 'preset-tonal-success' : 'preset-tonal-warning'}">{svc.state}</span></td>
                  <!-- Rows are non-interactive; put navigation in an explicit link -->
                  <td class="text-right"><a class="btn btn-xs preset-tonal" href="/services/{svc.id}">Inspect</a></td>
                </tr>
              {:else}
                <tr><td colspan="6" class="text-center text-sm text-surface-700-300">No services match the current filters.</td></tr>
              {/each}
            </tbody>
          </table>
        </div>
      </Tabs.Content>

      <Tabs.Content value="capacity" class="pt-4">
        <Progress value={68} class="grid max-w-lg grid-cols-[1fr_auto] items-center gap-3">
          <Progress.Track class="h-3 bg-surface-200-800">
            <Progress.Range class="bg-primary-500 motion-reduce:transition-none" />
          </Progress.Track>
          <Progress.Label class="text-sm font-medium tabular-nums">68% used</Progress.Label>
        </Progress>
      </Tabs.Content>
    </Tabs>
  </main>
</div>
```

---

## 5. `WRONG -> RIGHT` Agent Mistakes Table

| WRONG (Breaks / Regresses) | RIGHT (Verified Dec 2026) | Why / Source |
|---|---|---|
| `<Dialog.Trigger asChild let:builder><Button builders={[builder]}>Open</Button></Dialog.Trigger>` | `<Dialog.Trigger>{#snippet child({ props })}<Button {...props}>Open</Button>{/snippet}</Dialog.Trigger>` | `asChild`, `let:`, and `builders` removed in Bits UI v1+/v2 |
| `<Dialog.Trigger>{#snippet child({ props })}<button>Open</button>{/snippet}</Dialog.Trigger>` | Spread `{...props}` onto `<button {...props} type="button">` | Missing `{...props}` strips ARIA, refs, and keyboard/click handlers |
| `<Popover.Content>{#snippet child({ props, open })}<div {...props}>…</div>{/snippet}</Popover.Content>` | `<div {...wrapperProps}><div {...props}>…</div></div>` inside `{#snippet child({ wrapperProps, props, open })}` | Floating UI positioning lives on unstyled `wrapperProps` (`child-snippet` docs) |
| `<Accordion.Root multiple value={[]}>` or `on:click={...}` or `bind:el={node}` | `<Accordion.Root type="multiple" bind:value>`, `onclick={...}`, `bind:ref={node}` | `multiple` -> `type`, `on:*` -> event props, `el` -> `ref` in Bits UI v1+/v2 |
| `<Dialog.Content transition={fly}>` | `<Dialog.Content forceMount>{#snippet child({ props, open })}{#if open}<div {...props} transition:fly>…</div>{/if}{/snippet}</Dialog.Content>` | Transition props removed in Bits UI v1+/v2 |
| `AlertDialog.Action` assumed to close dialog automatically | Set `open = false` explicitly after async action resolves | Changed in Bits UI v1+ so form/async errors stay inside modal |
| `shadcn-svelte`: `<Select.Root type="single" bind:value>` without `items` | Pass `items={options}` to `Select.Root` | Closed menu unmounts `Select.Item`; without `items`, `Select.Value` prints raw `value` |
| `data-active:bg-sidebar-accent` on `Sidebar.MenuButton` | `data-[active=true]:bg-sidebar-accent` | Tailwind v4 shorthand matches `data-active="false"` (`shadcn-svelte#2619`) |
| `data-open:animate-in` / `data-closed:animate-out` on Bits UI `Sheet.Content` | `data-[state=open]:animate-in` / `data-[state=closed]:animate-out` (+ `fill-mode-forwards` for Vega rebound) | Bits UI sets `data-state="open"\|"closed"`, not boolean `data-open` (`#2815`, `#2918`) |
| `Select.Content` / `DropdownMenu.Content` with `overflow-y-auto` and no `max-h` | Keep `max-h-(--bits-select-content-available-height)` | Long lists overflow viewport unscrollable (`shadcn-svelte#2877`) |
| `Drawer.Content` upgraded blind after `#2870` | Verify `inset-x-0` / `bottom-0` / direction layout classes exist | Sync dropped direction layout from `.cn-drawer-content` (`shadcn-svelte#2875`) |
| `import { Check } from "@lucide/svelte"` | `import CheckIcon from "@lucide/svelte/icons/check"` | Deep imports avoid Vite optimizing entire icon set |
| `createSvelteTable({ data: myRows })` | `createSvelteTable({ get data() { return myRows; } })` | Svelte 5 runes require getter accessors for reactive updates |
| Putting `svelte` + `bits-ui` in Vite `manualChunks` | Let Rollup auto-chunk `svelte` and `bits-ui` | Internal circular imports cause runtime TDZ error (`bits-ui#1972`) |
| Mixing `melt-ui` (`createDialog`, `use:melt={$trigger}`) with `bits-ui` | Use `bits-ui` v2 compound components exclusively | `@melt-ui/svelte` (`0.86.6`) stale; `melt` (`0.44.0`) pre-1.0 |
| Skeleton `<body data-theme="cerberus">` + `--base-font-family` | `<html data-theme="pine">` + `--typo-base--font-family` & `--typo-heading--font-family` | `data-theme` moved to `<html>` in v3+; tokens renamed in v5 |
| Leaving `cerberus` + `inter` + stock `--input` (`1.26:1` / `2.41:1`) defaults | Override theme/fonts/radius + set `--input: oklch(0.55 0 0)` / Skeleton `--tw-ring-color` | Stock inputs fail WCAG SC 1.4.11 (`>=3:1`) and look like stock demos |
| Skeleton `.select` with default v5 `line-height: var(--field-size)` | `.select { line-height: 1.5; }` | Prevents clipped descenders (`g`, `y`, `p`) (`skeleton#4540`) |
| `let { children } = $props()` in wrappers | `let { children = undefined, ...restProps } = $props()` | Uninitialized destructured props can be inferred required (`shadcn-svelte#2836`) |
| Disabled Submit button or corner `.toast` inside modals | Enabled Submit + inline `Field.Error` / inline `role="alert"` inside modal | Hides why submit failed; toasts clip behind/distract from blocking dialogs |
| `<Switch>` for deferred form opt-in | `<Checkbox>` for deferred saves; `<Switch>` only for immediate toggles | Semantics match `logical` form laws |

**Known open library caveats (verify before shipping):**
- `bits-ui#2090` (Jul 2026): `Menu.Separator` and `Menu.GroupHeading` emit `role="group"` in spread props; check accessibility tree when auditing menus.
- `bits-ui#1979` (Mar 2026): `Tooltip` `SafePolygon` leave check can close early if a pointer-events element sits between trigger and portaled content.
- `bits-ui` Date Picker (Dec 2026 test report): non-date-format labels default to English (`"Previous"`, `"Next"`, `calendarLabel="Event"`); keyboard grid lacked Home/End/PageUp/PageDown; Svelte `5.58.1+` focused Previous button instead of selected day — test on your exact `svelte` patch.

---

## 6. Source URL Index (Fetched via Keenable)

**Bits UI**
- `https://bits-ui.com/llms.txt`
- `https://bits-ui.com/docs/introduction/llms.txt`
- `https://bits-ui.com/docs/getting-started/llms.txt`
- `https://bits-ui.com/docs/child-snippet/llms.txt`
- `https://bits-ui.com/docs/styling/llms.txt`
- `https://bits-ui.com/docs/state-management/llms.txt`
- `https://bits-ui.com/docs/transitions/llms.txt`
- `https://bits-ui.com/docs/migration-guide/llms.txt`
- `https://bits-ui.com/docs/dates/llms.txt`
- `https://bits-ui.com/docs/agents/overview/llms.txt`
- `https://bits-ui.com/docs/components/dialog/llms.txt`
- `https://bits-ui.com/docs/components/alert-dialog/llms.txt`
- `https://bits-ui.com/docs/components/combobox/llms.txt`
- `https://raw.githubusercontent.com/huntabyte/bits-ui/main/packages/bits-ui/package.json`

**shadcn-svelte**
- `https://shadcn-svelte.com/llms.txt`
- `https://shadcn-svelte.com/docs/installation/sveltekit.md`
- `https://shadcn-svelte.com/docs/components-json.md`
- `https://shadcn-svelte.com/docs/theming.md`
- `https://shadcn-svelte.com/docs/cli.md`
- `https://shadcn-svelte.com/docs/changelog.md`
- `https://shadcn-svelte.com/docs/migration/tailwind-v4.md`
- `https://shadcn-svelte.com/docs/dark-mode/svelte.md`
- `https://shadcn-svelte.com/docs/components/field.md`
- `https://shadcn-svelte.com/docs/components/input.md`
- `https://shadcn-svelte.com/docs/components/select.md`
- `https://shadcn-svelte.com/docs/components/checkbox.md`
- `https://shadcn-svelte.com/docs/components/dialog.md`
- `https://shadcn-svelte.com/docs/components/alert-dialog.md`
- `https://shadcn-svelte.com/docs/components/combobox.md`
- `https://raw.githubusercontent.com/huntabyte/shadcn-svelte/main/packages/cli/package.json`
- `https://raw.githubusercontent.com/huntabyte/shadcn-svelte/main/packages/cli/src/preset/preset.ts`
- `https://raw.githubusercontent.com/huntabyte/shadcn-svelte/main/docs/content/changelog.md`

**Skeleton v5**
- `https://www.skeleton.dev/llms.txt`
- `https://www.skeleton.dev/docs/svelte/get-started/introduction.md`
- `https://www.skeleton.dev/docs/svelte/get-started/installation.md`
- `https://www.skeleton.dev/docs/svelte/get-started/installation/sveltekit.md`
- `https://www.skeleton.dev/docs/svelte/get-started/core-api.md`
- `https://www.skeleton.dev/docs/svelte/get-started/migrate-from-v4.md`
- `https://www.skeleton.dev/docs/svelte/guides/mode.md`
- `https://www.skeleton.dev/docs/svelte/design/themes.md`
- `https://www.skeleton.dev/docs/svelte/design/typography.md`
- `https://www.skeleton.dev/docs/svelte/design/colors.md`
- `https://www.skeleton.dev/docs/svelte/tailwind-utilities/presets.md`
- `https://www.skeleton.dev/docs/svelte/tailwind-components/buttons.md`
- `https://www.skeleton.dev/docs/svelte/tailwind-components/cards.md`
- `https://www.skeleton.dev/docs/svelte/tailwind-components/forms.md`
- `https://www.skeleton.dev/docs/svelte/tailwind-components/tables.md`
- `https://www.skeleton.dev/docs/svelte/framework-components/combobox.md`
- `https://www.skeleton.dev/docs/svelte/framework-components/dialog.md`
- `https://www.skeleton.dev/docs/svelte/framework-components/navigation.md`
- `https://www.skeleton.dev/docs/svelte/framework-components/progress-linear.md`
- `https://www.skeleton.dev/docs/svelte/framework-components/tabs.md`
- `https://raw.githubusercontent.com/skeletonlabs/skeleton/main/packages/skeleton/package.json`
- `https://raw.githubusercontent.com/skeletonlabs/skeleton/main/packages/skeleton-svelte/package.json`
- `https://raw.githubusercontent.com/skeletonlabs/skeleton/main/packages/skeleton-svelte/src/index.ts`
- `https://raw.githubusercontent.com/skeletonlabs/skeleton/main/packages/skeleton/src/index.css`
- `https://raw.githubusercontent.com/skeletonlabs/skeleton/main/packages/skeleton/src/themes/cerberus.css`
- `https://raw.githubusercontent.com/skeletonlabs/skeleton/main/packages/skeleton/src/themes/pine.css`
- `https://raw.githubusercontent.com/skeletonlabs/skeleton/main/packages/skeleton/src/utilities/form-core.css`
- `https://raw.githubusercontent.com/skeletonlabs/skeleton/main/packages/skeleton/src/utilities/form-inputs.css`
- `https://raw.githubusercontent.com/skeletonlabs/skeleton/main/packages/skeleton/src/utilities/form-selects.css`
- `https://api.github.com/repos/skeletonlabs/skeleton/contents/packages/skeleton/src/themes`
- `https://api.github.com/repos/skeletonlabs/skeleton/contents/packages/skeleton/src/utilities`

**Melt UI (status check)**
- `https://raw.githubusercontent.com/melt-ui/next-gen/main/packages/melt/package.json`

**GitHub Issues / Release Checks (Keenable search snippets, not full-page fetched)**
- `https://github.com/huntabyte/bits-ui/issues/1972`, `#1979`, `#2090`
- `https://github.com/huntabyte/shadcn-svelte/issues/2619`, `#2815`, `#2836`, `#2875`, `#2877`, `#2918`
- `https://github.com/skeletonlabs/skeleton/issues/3984`, `#4301`, `#4540`
- `https://github.com/melt-ui/melt-ui/releases` (`v0.86.6`)
- `https://tailkits.com/components/bits-ui` (Date Picker / `runed` peer-dep test notes)
