# Vue 3 + Reka UI Ecosystem: Nuxt UI v4, Reka UI v2, shadcn-vue

> Verified as of Dec 2026 — check local `package.json` / `node_modules` docs / official `llms.txt` before assuming newer APIs.

> **Companion guides (read alongside this manual):** [ui-unslop-workflow.md](../ui-unslop-workflow.md) (de-slop/redesign passes) · [design-md-contract.md](../design-md-contract.md) + [DESIGN.template.md](../../resources/DESIGN.template.md) (lock tokens) · [component-catalog.md](../component-catalog.md) + [confused-pairs.md](../confused-pairs.md) (widget choice) · [microcopy-and-noise.md](../microcopy-and-noise.md) (Delete Test) · [accessibility-semantics.md](../accessibility-semantics.md) · [responsive-layout.md](../responsive-layout.md) · [modern-web-platform-and-perf.md](../modern-web-platform-and-perf.md) · [runtime-verification.md](../runtime-verification.md) · [systematic-debugging.md](../systematic-debugging.md) · [convergence-protocol.md](../convergence-protocol.md) (zero-finding stop) · [open-source-ui-kits.md](../open-source-ui-kits.md) (other kits).

Three Vue 3 layers share **Reka UI** (`reka-ui`) as their WAI-ARIA primitive engine. Pick **one** UI layer per app; do not mix `radix-vue` with `reka-ui`, or `@nuxt/ui` v2/v3 patterns with v4.

## 1. Versions, Licenses, Requirements & Library Routing

| Package | Latest Seen (Dec 2026) | License | Requirements | Install Role |
|---|---|---|---|---|
| `@nuxt/ui` | `4.13.3` (npm, 2026-12-16; v4 unifies old UI + UI Pro) | MIT (`nuxt/ui` `LICENSE.md`) | Vue `^3.5.0` · Tailwind `^4` · Node `^20.19.0 \|\| >=22.12.0` · Nuxt `>=4.1` (if using Nuxt) · optional `vue-router` `^4.5.0 \|\| ^5`, `@inertiajs/vue3` `^2.0.7 \|\| ^3`, `zod` `^3.24.0 \|\| ^4`, `valibot` `^1`, `yup` `^1.7.0`, `joi` `^18`, `superstruct` `^2` | Batteries-included styled kit (135 components, 8 composables, 17 Prose components, Tailwind Variants, TanStack Table v8, Iconify) |
| `reka-ui` | `2.13.1` (`v2` branch `package.json`; release `v2.13.0` 2026-12-25; npm indexed `2.12.0`; `alpha`: `3.0.0-alpha.1`) | MIT (`unovue/reka-ui` `LICENSE`) | Vue `>= 3.5.22` (raised in v2.12; earlier v2.10/2.11 listed `>= 3.4.0`) · optional `@nuxt/kit` / `@nuxt/schema` `>=3.0.0` | Unstyled, accessible headless primitives (62 primitives, 8 utility components, 9 composables). Formerly `radix-vue` (frozen at `1.9.17`). |
| `shadcn-vue` | CLI `2.9.0` (npm, 2026-10-28) | MIT (per npm metadata; `unovue/shadcn-vue/dev/LICENSE.md` returned 404 — verify local repo) | Vue 3 + TypeScript + Tailwind CSS v4 + `reka-ui` `^2.10.5` + `cn` package (Oct 2026) | Copy-in source components owned in your repo (64 docs entries). Supports Vite, Nuxt, Astro, Laravel. |

### `Not for X: use Y`

- **Not for greenfield PrimeVue adoption:** `primefaces/primevue` is **security-fixes-only** (last MIT release `4.5.5`, 2026-04-08; read-only issues). Active development moved to PrimeUI (`5.0.0+` Jul 2026, `5.0.6` Nov 2026) under the **PrimeUI License** requiring a key via `@primeui/license-manager`. Use **`@nuxt/ui` v4**, **`shadcn-vue`**, or **`reka-ui`** (or pin PrimeVue `4.5.5` explicitly — block blind Dependabot 4→5 bumps; MIT community fork **OpenVue** exists via `npx @openvue/migrate`).
- **Not for owning/forking every component's source file:** `@nuxt/ui` ships as a versioned npm package. Use **`shadcn-vue`** if you must edit component `.vue` source in-repo.
- **Not for bespoke non-Tailwind design systems:** `@nuxt/ui` and `shadcn-vue` assume Tailwind CSS v4. Use **`reka-ui`** unstyled primitives directly (or note `@nuxt/ui` `theme.unstyled: true` in `4.9+` strips structural layout classes too).
- **Not for Vue `<3.5.22`:** `reka-ui` v2.12+ requires Vue `>=3.5.22`. Upgrade Vue before upgrading `reka-ui`.
- **Not for Nuxt 3:** `@nuxt/ui` v4 requires **Nuxt `>=4.1`**. Stay on Nuxt UI v3 only if locked to Nuxt 3 (and do not use v4 docs).
- **Not for React / Svelte / Angular / single-codebase mobile+desktop:** Vue only. For Material Design use Vuetify; for Ant Design use `ant-design-vue`; for cross-platform web+mobile+desktop use Quasar.

### Official Machine Entrypoints

| Tool | `llms.txt` | Notes |
|---|---|---|
| Nuxt UI | `https://ui.nuxt.com/llms.txt` (raw `.md` at `/raw/docs/...`) | Streamable HTTP MCP at `https://ui.nuxt.com/mcp` (`search-components`, `get-component`, `get-component-metadata`, `get-example`, `search-icons`) |
| Reka UI | `https://reka-ui.com/llms.txt` (raw `.md` at `/docs/...`) | Exports: `.`, `./namespaced`, `./nuxt`, `./resolver`, `./date`, `./constant`, `./agent`, `./vapor` (experimental), `./internal` |
| shadcn-vue | `https://shadcn-vue.com/llms.txt` | CLI docs lookup: `pnpm dlx shadcn-vue@latest docs <component> --json` |

---

## 2. Quick Setup & De-Defaulting

Default `@nuxt/ui` ships **green** primary + **slate** neutral + **Lucide** icons + `--ui-radius: 0.25rem` + input ring `ring-accented` (`slate-300` `#cbd5e1` on `#fff` = **1.48:1**, `slate-700` `#334155` on `#0f172a` = **1.72:1** — **fails WCAG 2.2 SC 1.4.11 ≥3:1**). Default `shadcn-vue` ships neutral monochrome OKLCH + `--input: oklch(0.922 0 0)` (also fails ≥3:1). Override all defaults at project init.

### 2A. Nuxt UI v4 — Nuxt (`>=4.1`)

```bash
pnpm add @nuxt/ui tailwindcss @iconify-json/tabler zod
# Install @iconify-json/{collection} locally so icons bundle offline/SSR (do not rely on runtime Iconify API)
```

```ts
// nuxt.config.ts
export default defineNuxtConfig({
  modules: ['@nuxt/ui'], // auto-registers @nuxt/icon, @nuxt/fonts, @nuxtjs/color-mode — do not duplicate them
  css: ['~/assets/css/main.css'],
  ui: {
    // Trim generated --ui-color-* CSS; keep 'error' because UForm validation relies on it
    theme: {
      colors: ['primary', 'secondary', 'success', 'info', 'warning', 'error'],
      defaultVariants: { color: 'primary', size: 'md' }
    }
  },
  icon: {
    clientBundle: {
      scan: {
        // Default scan skips .ts/.js (e.g. nav link arrays)
        globInclude: ['**/*.{vue,jsx,tsx,md,mdc,mdx,yml,yaml,ts,js}']
      }
    }
  }
})
```

```ts
// app/app.config.ts — swap off green + slate + Lucide
export default defineAppConfig({
  ui: {
    colors: {
      primary: 'teal',     // never 'black' or 'white' here (no 50–950 shades); set --ui-primary in CSS instead
      secondary: 'amber',
      neutral: 'stone'
    },
    // Complete verified keys from src/theme/icons.ts (swap all if dropping Lucide to avoid lucide:* warnings, issue #6755/#6763)
    icons: {
      arrowDown: 'i-tabler-arrow-down', arrowLeft: 'i-tabler-arrow-left',
      arrowRight: 'i-tabler-arrow-right', arrowUp: 'i-tabler-arrow-up',
      caution: 'i-tabler-alert-circle', check: 'i-tabler-check',
      chevronDoubleLeft: 'i-tabler-chevrons-left', chevronDoubleRight: 'i-tabler-chevrons-right',
      chevronDown: 'i-tabler-chevron-down', chevronLeft: 'i-tabler-chevron-left',
      chevronRight: 'i-tabler-chevron-right', chevronUp: 'i-tabler-chevron-up',
      close: 'i-tabler-x', copy: 'i-tabler-copy', copyCheck: 'i-tabler-copy-check',
      dark: 'i-tabler-moon', drag: 'i-tabler-grip-vertical', edit: 'i-tabler-pencil',
      ellipsis: 'i-tabler-dots', error: 'i-tabler-circle-x', external: 'i-tabler-arrow-up-right',
      eye: 'i-tabler-eye', eyeOff: 'i-tabler-eye-off', file: 'i-tabler-file',
      folder: 'i-tabler-folder', folderOpen: 'i-tabler-folder-open', hash: 'i-tabler-hash',
      info: 'i-tabler-info-circle', light: 'i-tabler-sun', loading: 'i-tabler-loader-2',
      menu: 'i-tabler-menu-2', minus: 'i-tabler-minus',
      panelClose: 'i-tabler-layout-sidebar-left-collapse', panelOpen: 'i-tabler-layout-sidebar-left-expand',
      plus: 'i-tabler-plus', reload: 'i-tabler-rotate', search: 'i-tabler-search',
      stop: 'i-tabler-square', star: 'i-tabler-star', success: 'i-tabler-circle-check',
      system: 'i-tabler-device-desktop', tip: 'i-tabler-bulb', trash: 'i-tabler-trash',
      upload: 'i-tabler-upload', warning: 'i-tabler-alert-triangle'
    }
  }
})
```

```css
/* app/assets/css/main.css */
@import "tailwindcss";
@import "@nuxt/ui";

@theme {
  /* Explicit font — @nuxt/fonts loads/optimizes automatically in Nuxt */
  --font-sans: 'IBM Plex Sans', system-ui, sans-serif;
  --font-mono: 'IBM Plex Mono', ui-monospace, monospace;
  /* Optional custom 50–950 scale (define ALL 11 shades with @theme static if adding a brand color) */
}

:root {
  --ui-radius: 0.375rem; /* warning: overrides Tailwind rounded-xs..rounded-3xl globally too */
  --ui-container: 80rem;
  --ui-header-height: 4rem;
  /* SC 1.4.11 >=3:1 control border fix (UInput/USelect/UCheckbox use ring-accented; default neutral-300 fails at ~1.48:1) */
  --ui-border-accented: var(--ui-color-neutral-500); /* stone-500 #78716c on #fff = 4.80:1 */
  /* Primary shade tuned for stronger text/button contrast */
  --ui-primary: var(--ui-color-primary-700);
}

.dark {
  --ui-primary: var(--ui-color-primary-300);
  --ui-border-accented: var(--ui-color-neutral-400); /* stone-400 #a8a29e on #1c1917 = 6.93:1 */
}

/* Tailwind v4 Preflight sets button cursor to default; restore pointer if desired */
@layer base {
  button:not(:disabled), [role="button"]:not(:disabled) { cursor: pointer; }
}
```

```vue
<!-- app/app.vue — NO top-level await before <UApp> (see issue #6674 Toaster desync) -->
<template>
  <UApp :toaster="{ position: 'bottom-right', max: 3 }">
    <NuxtLayout><NuxtPage /></NuxtLayout>
  </UApp>
</template>
```

> Key CSS variables (Nuxt UI v4): `--ui-primary`, `--ui-secondary`, `--ui-success`, `--ui-info`, `--ui-warning`, `--ui-error` · text: `--ui-text-dimmed`, `--ui-text-muted`, `--ui-text-toned`, `--ui-text`, `--ui-text-highlighted`, `--ui-text-inverted` · bg: `--ui-bg`, `--ui-bg-muted`, `--ui-bg-elevated`, `--ui-bg-accented`, `--ui-bg-inverted` · border: `--ui-border`, `--ui-border-muted`, `--ui-border-accented`, `--ui-border-inverted` · chart (`4.12+`): `--ui-chart-1`..`--ui-chart-6` · layout: `--ui-radius`, `--ui-container`, `--ui-header-height`. Overlays auto-fade under `prefers-reduced-motion`, and `UTable` swaps its loading bar to a pulse.

### 2B. Nuxt UI v4 — Standalone Vite Vue (or Inertia.js)

No `app.config.ts` in Vite: pass `ui: { colors, icons, button: ... }` directly to `@nuxt/ui/vite`.

```bash
pnpm add @nuxt/ui tailwindcss vue-router @iconify-json/tabler zod
```

```ts
// vite.config.ts
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import ui from '@nuxt/ui/vite'

export default defineConfig({
  plugins: [
    vue(),
    ui({
      // router: 'inertia' | false (plain <a>) | true (default RouterLink)
      ui: {
        colors: { primary: 'teal', secondary: 'amber', neutral: 'stone' },
        icons: { close: 'i-tabler-x', check: 'i-tabler-check' /* ...same keys as 2A */ }
      },
      icon: { mode: 'svg', clientBundle: { scan: true } }
      // autoImport: false / components: false if disabling unplugin auto-imports
    })
  ]
})
```

```ts
// src/main.ts — import CSS first, register @nuxt/ui/vue-plugin
import './assets/css/main.css'
import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import ui from '@nuxt/ui/vue-plugin'
import App from './App.vue'

createApp(App).use(createRouter({ routes: [], history: createWebHistory() })).use(ui).mount('#app')
```

```html
<!-- index.html — REQUIRED: class="isolate" creates stacking context for overlays -->
<div id="app" class="isolate"></div>
```

```json
// tsconfig.app.json (add auto-generated d.ts + #build/ui path alias; run build BEFORE vue-tsc!)
{
  "include": ["src/**/*.ts", "src/**/*.tsx", "src/**/*.vue", "auto-imports.d.ts", "components.d.ts"],
  "compilerOptions": { "paths": { "#build/ui/*": ["./node_modules/.nuxt-ui/ui/*"] } }
}
```

- `package.json`: change `create-vue`'s parallel `run-p type-check "build-only {@}"` to **`run-s build-only type-check`** — otherwise clean CI checkouts fail with `Cannot find name 'useToast'` before Vite writes `auto-imports.d.ts`. Add `auto-imports.d.ts` and `components.d.ts` to `.gitignore`.
- `tsconfig.node.json`: add `"paths": { "#build/ui": ["./node_modules/.nuxt-ui/ui"] }`.
- Color mode in Vite uses `@vueuse/core` (`useColorMode` / `useDark`), auto-registered unless `colorMode: false`.
- **Dash-named icon collections in Vite (`@iconify/vue`):** use a colon (`i-simple-icons:github` or `simple-icons:github`), NOT `i-simple-icons-github`.
- **Optional `theme.prefix` (`4.2+`):** must match `@import "tailwindcss" prefix(tw);`.

### 2C. Reka UI v2 — Headless Primitives

```bash
pnpm add reka-ui
# Nuxt auto-import: modules: ['reka-ui/nuxt'] (config key `reka: { prefix, components, composables }`; `useId` NOT auto-imported)
# Vite auto-import: Components({ resolvers: [RekaResolver()] }) from 'reka-ui/resolver'
# Grouped imports: import { Dialog, Combobox } from 'reka-ui/namespaced'
```

- **State styling (`data-*`):** Reka UI ships zero CSS and exposes state via `data-state="open|closed|checked|unchecked|active|inactive"`, `data-highlighted`, `data-disabled`, `data-empty`, `data-expanded` (`Toast`), and `data-nested-dialog-open` + `--nested-dialogs` (`Dialog`/`AlertDialog` v2.12+). CSS vars use `--reka-*` (e.g. `--reka-accordion-content-width`, `--reka-select-trigger-width`, `--reka-tabs-indicator-thickness`, `--reka-toast-*`).
- **Scoped CSS + Teleport:** Portaled layers (`DialogContent`, `DropdownMenuContent`, `ComboboxContent`) mount under `body`; target them from `<style scoped>` with `:deep(.MyContent)`.
- **Global config:** wrap root with `<ConfigProvider :dir="dir" :locale="locale" :teleport-to="target" :translations="translations">`.
- **`as` vs `asChild`:** `as` changes the rendered tag/component directly (`as="a"`). `asChild` merges props, listeners, refs, and ARIA onto the **single first child** (useful to compose `TooltipTrigger asChild` + `DialogTrigger asChild` + `<MyButton>`). Never put `asChild` on a `div` for a trigger — keep it focusable/semantic.

### 2D. `shadcn-vue` — Copy-In Tailwind v4 + Reka UI

```bash
pnpm add tailwindcss @tailwindcss/vite
pnpm dlx shadcn-vue@latest init --base reka --style nova --base-color stone --icon-library lucide --font inter
# Presets (-p): reka-vega, reka-nova, reka-maia, reka-lyra, reka-mira, reka-luma, reka-sera
# Styles: vega, nova, maia, lyra, mira, luma, sera · Icons: lucide, tabler, hugeicons, phosphor, remixicon
# Base colors: neutral, gray, zinc, stone, slate · Fonts: inter, figtree, jetbrains-mono, geist, geist-mono
# Optional flags: --rtl, --pointer, --no-css-variables
pnpm dlx shadcn-vue@latest add button input field dialog data-table sonner
# Migrations (Oct 2026+): `migrate cn` (Tailwind v4 only — drops clsx + tailwind-merge for `cn`), `migrate icons`, `migrate rtl`
```

```css
/* src/assets/css/tailwind.css (Nuxt: app/assets/css/tailwind.css + vite.plugins: [tailwindcss()]) */
@import "tailwindcss";
@custom-variant dark (&:is(.dark *));

@theme inline {
  --color-background: var(--background); --color-foreground: var(--foreground);
  --color-card: var(--card); --color-card-foreground: var(--card-foreground);
  --color-popover: var(--popover); --color-popover-foreground: var(--popover-foreground);
  --color-primary: var(--primary); --color-primary-foreground: var(--primary-foreground);
  --color-secondary: var(--secondary); --color-secondary-foreground: var(--secondary-foreground);
  --color-muted: var(--muted); --color-muted-foreground: var(--muted-foreground);
  --color-accent: var(--accent); --color-accent-foreground: var(--accent-foreground);
  --color-destructive: var(--destructive);
  --color-border: var(--border); --color-input: var(--input); --color-ring: var(--ring);
  --color-chart-1: var(--chart-1); --color-chart-2: var(--chart-2); --color-chart-3: var(--chart-3);
  --color-chart-4: var(--chart-4); --color-chart-5: var(--chart-5);
  --color-sidebar: var(--sidebar); --color-sidebar-foreground: var(--sidebar-foreground);
  --color-sidebar-primary: var(--sidebar-primary); --color-sidebar-primary-foreground: var(--sidebar-primary-foreground);
  --color-sidebar-accent: var(--sidebar-accent); --color-sidebar-accent-foreground: var(--sidebar-accent-foreground);
  --color-sidebar-border: var(--sidebar-border); --color-sidebar-ring: var(--sidebar-ring);
  --radius-sm: calc(var(--radius) * 0.6); --radius-md: calc(var(--radius) * 0.8); --radius-lg: var(--radius);
  --radius-xl: calc(var(--radius) * 1.4); --radius-2xl: calc(var(--radius) * 1.8);
  --radius-3xl: calc(var(--radius) * 2.2); --radius-4xl: calc(var(--radius) * 2.6);
}

:root {
  --radius: 0.375rem;
  --background: oklch(1 0 0); --foreground: oklch(0.145 0 0);
  --primary: oklch(0.45 0.11 195); --primary-foreground: oklch(0.985 0 0); /* de-defaulted teal */
  --border: oklch(0.922 0 0); --ring: oklch(0.45 0.11 195);
  --input: oklch(0.553 0.013 58.071); /* ~stone-500: SC 1.4.11 >=3:1 on #fff (default 0.922 fails!) */
}

.dark {
  --background: oklch(0.145 0 0); --foreground: oklch(0.985 0 0);
  --primary: oklch(0.75 0.11 195); --primary-foreground: oklch(0.145 0 0);
  --border: oklch(1 0 0 / 10%); --ring: oklch(0.75 0.11 195);
  --input: oklch(0.709 0.01 56.259); /* ~stone-400: SC 1.4.11 >=3:1 on dark surface */
}

@layer base {
  * { @apply border-border outline-ring/50; }
  body { @apply bg-background text-foreground; }
}
```

- Nuxt UI styling precedence: `app.config.ts` / `vite.config.ts` `ui` → `UTheme` → `ui` prop → `class` prop. Passing a function to a slot **replaces** defaults instead of merging (in `app.config.ts`, set it in ONE layer only — `defuFn` flattens it to a string across Nuxt layers).

---

## 3. Complete Component Catalog

Exact inventory from `ui.nuxt.com/llms.txt` (**135** components + **8** composables + **17** `Prose*` components), `reka-ui.com/llms.txt` (**62** primitives + **8** utility components + **9** composables), and `shadcn-vue.com/llms.txt` (**64** entries).

### 3A. Nuxt UI v4 — All 135 Components (`U` prefix; configurable via `ui.prefix`)

| Domain | Components (all 135) | Selection Rules (`Not for X: use Y`) |
|---|---|---|
| **App, Theme & Utility** (9) | `App`, `Theme`, `Icon`, `Kbd`, `Link`, `User`, `ColorModeAvatar`, `ColorModeButton`, `ColorModeImage` | Wrap root in `<UApp>` once (required for `Toast`, `Tooltip`, `useOverlay`). `Link` and `Icon` have **no `ui` prop** — use `class`. |
| **Color Mode & Locale** (3) | `ColorModeSelect`, `ColorModeSwitch`, `LocaleSelect` | Use `ColorModeSwitch` only when theme flips immediately; in a Settings form with Save, use `ColorModeSelect` or `URadioGroup`. |
| **Actions & Navigation** (9) | `Button`, `FieldGroup`, `Toggle`, `ToggleGroup`, `DropdownMenu`, `ContextMenu`, `NavigationMenu`, `Breadcrumb`, `Tabs` | `Button`: max 1 `solid` primary per view; navigation uses `to`/`href` (renders link). `FieldGroup` replaces v3 `ButtonGroup`. Never use `DropdownMenu` (`role="menu"`) for site nav — use `NavigationMenu` / disclosure. Never use `Tabs` to filter one list — use `ToggleGroup` / segmented control. |
| **Forms & Inputs** (22) | `Form`, `FormField`, `AuthForm`, `Input`, `Textarea`, `InputNumber`, `InputDate`, `InputTime`, `InputMenu`, `InputTags`, `InputRating`, `PinInput`, `Checkbox`, `CheckboxGroup`, `RadioGroup`, `Switch`, `Select`, `SelectMenu`, `Listbox`, `Slider`, `FileUpload`, `ColorPicker` | `Switch` = **immediate** binary toggle only; deferred form saves use `Checkbox`. `RadioGroup` for 2–5 options; `Select` for ~6–10 tight; `SelectMenu`/`InputMenu` (Combobox) for >15 or searchable. `InputMenu` allows free-form/autocomplete; `SelectMenu` selects from items. `Form` requires external validator (Zod/Valibot/Regle/Yup/Joi/Superstruct). |
| **Data & Display** (17) | `Table`, `Tree`, `Calendar`, `Pagination`, `Progress`, `ProgressGroup`, `Chart`, `Avatar`, `AvatarGroup`, `Badge`, `Chip`, `Card`, `Empty`, `Error`, `Skeleton`, `Timeline`, `Stepper` | `Table` wraps TanStack Table v8 (`@select="(e, row)"` since v4.1). `Chart` (`4.12+`) uses `--ui-chart-1`..`6` + `@tanstack/charts`. Never nest `Card > Card`. `Chip` is a numeric/status indicator dot/count on another element (not a clickable filter pill!). `Empty` added in v4.1. |
| **Overlays & Feedback** (8) | `Modal`, `Slideover`, `Drawer`, `Popover`, `Tooltip`, `Alert`, `Toast`, `ScrollArea` | Max 1 modal at a time; never fire corner `Toast` for errors inside an open `Modal` — use inline `Alert`. `Tooltip` never holds critical instructions/errors. `Slideover` = side panel dialog; `Drawer` = swipeable edge sheet. |
| **Layout & Structural** (9) | `Container`, `Main`, `Header`, `Footer`, `FooterColumns`, `Separator`, `Splitter`, `Collapsible`, `Accordion` | `Accordion` replaces removed v3 `PageAccordion` (`:unmount-on-hide="false"`). `Splitter` = resizable split panes. `CommandPalette` / `Carousel` / `Marquee` live below. |
| **Command & Media** (3) | `CommandPalette`, `Carousel`, `Marquee` | `CommandPalette` uses Fuse.js (`children-icon` since v4.1, not `trailing-icon`). `Marquee` replaces v3 `PageMarquee`. `Carousel` uses Embla. |
| **Dashboard Shell** (11) | `DashboardGroup`, `DashboardNavbar`, `DashboardPanel`, `DashboardResizeHandle`, `DashboardSearch`, `DashboardSearchButton`, `DashboardSidebar`, `DashboardSidebarCollapse`, `DashboardSidebarToggle`, `DashboardToolbar`, `Sidebar` | Use **`DashboardSidebar`** inside `DashboardGroup`; use standalone **`Sidebar`** only outside `DashboardGroup`. Set unique `id` on multiple `DashboardPanel`s. |
| **Marketing, Page & Pricing** (23) | `Banner`, `BlogPost`, `BlogPosts`, `ChangelogVersion`, `ChangelogVersions`, `Page`, `PageAnchors`, `PageAside`, `PageBody`, `PageCard`, `PageColumns`, `PageCTA`, `PageFeature`, `PageGrid`, `PageHeader`, `PageHero`, `PageLinks`, `PageList`, `PageLogos`, `PageSection`, `PricingPlan`, `PricingPlans`, `PricingTable` | Unified from old `@nuxt/ui-pro` into free MIT `@nuxt/ui` v4. Do not invent `UPageAccordion` (removed) or `UPageMarquee` (now `UMarquee`). |
| **Docs / Content** (5) | `ContentNavigation`, `ContentSearch`, `ContentSearchButton`, `ContentSurround`, `ContentToc` | Auto-enabled when `@nuxt/content` is installed or `ui.content: true`. |
| **AI Chat** (10) | `Chat`, `ChatAttachment`, `ChatMessage`, `ChatMessages`, `ChatPalette`, `ChatPrompt`, `ChatPromptSubmit`, `ChatReasoning`, `ChatShimmer`, `ChatTool` | Built for Vercel AI SDK v7 (`@ai-sdk/vue` v4, `parts` instead of `content`) + Comark `<Markdown>` streaming. |
| **Rich Text Editor** (6) | `Editor`, `EditorDragHandle`, `EditorEmojiMenu`, `EditorMentionMenu`, `EditorSuggestionMenu`, `EditorToolbar` | Built on TipTap v3 (`@tiptap/*` optional peers); supports markdown, HTML, JSON. |

Count check: `9+3+9+22+17+8+9+3+11+23+5+10+6 = 135`.

- **Nuxt UI Composables (8):** `defineLocale`, `extendLocale`, `defineShortcuts`, `extractShortcuts`, `useOverlay`, `useScrollShadow`, `useToast` (`add`, `update`, `promise` `4.13+`, `remove`, `clear`, `toasts`), `useTour`.
- **Nuxt UI Prose / Typography Components (17, enabled via `ui.prose: true` or `@nuxt/content` / `@nuxtjs/mdc` / `@comark/nuxt`):** `ProseAccordion`, `ProseBadge`, `ProseCallout`, `ProseCard`, `ProseCardGroup`, `ProseCodeCollapse`, `ProseCodeGroup`, `ProseCodePreview`, `ProseCodeTree`, `ProseCollapsible`, `ProseField`, `ProseFieldGroup`, `ProseIcon`, `ProseKbd`, `ProsePrompt`, `ProseSteps`, `ProseTabs`. *(Plus 5 prose element styling guides: Headers/text, Lists/tables, Images/embeds, Code, Introduction.)*

### 3B. Reka UI v2 — All 62 Primitives, 8 Utilities, 9 Composables

| Category | Primitives / Exports (exact names from `reka-ui.com/llms.txt`) |
|---|---|
| **Form** (20) | `Autocomplete` (free-form text + suggestions; v2.9), `Checkbox` (`parent` + `allValues` v2.12), `Combobox` (selected item; `max`/`invalid`/`focusOnOpen`/`clearValue` v2.12), `Editable`, `Field` (alpha v2.11), `Form` (alpha v2.11), `Listbox` (virtualizable), `Number Field` (`Field`-aware v2.13), `Label`, `Pin Input` (`requireComplete` v2.12), `Radio Group`, `Rating` (alpha v2.10), `Select`, `SliderArea` (2D, v2.12), `Slider`, `Switch`, `Tag Group` (alpha v2.11), `Tags Input`, `Toggle`, `Toggle Group` |
| **Color** (5, v2.9+) | `Color Area`, `Color Field`, `Color Slider`, `Color Swatch`, `Color Swatch Picker` |
| **Dates & Times** (12) | `Calendar`, `Date Field`, `Date Picker`, `Date Range Field`, `Date Range Picker`, `RangeCalendar`, `Time Field`, `Time Range Field` (`allowWrap` v2.12), `MonthPicker`, `MonthRangePicker`, `YearPicker`, `YearRangePicker` *(backed by `@internationalized/date`)* |
| **General / Overlay / Layout** (25) | `Accordion`, `Alert Dialog`, `Aspect Ratio`, `Avatar`, `Carousel` (alpha v2.12), `Collapsible`, `Context Menu`, `Dialog`, `Drawer` (alpha v2.10, swipe/snap/nested), `Dropdown Menu` (`DropdownMenuFilter` v2.9), `Hover Card`, `Menubar`, `Navigation Menu`, `Pagination`, `Popover`, `Progress`, `Scroll Area` (`ScrollAreaVirtualizer` v2.12), `Separator`, `Splitter`, `Stepper`, `Tabs`, `Toast` (`createToastManager`/`useToastManager`/`ToastPositioner`/`ToastArrow` v2.11), `Toolbar`, `Tooltip`, `Tree` |
| **Utility Components** (8) | `Config Provider`, `Dismissable Layer Branch`, `Focus Scope`, `Presence`, `Primitive`, `Roving Focus`, `Slot`, `Visually Hidden` *(no `aria-hidden` by default since v2.11; pass `feature="fully-hidden"` to hide from AT)* |
| **Composables** (9) | `useId`, `useDateFormatter`, `useDirection`, `useLocale`, `useEmitAsProps`, `useFilter`, `useForwardExpose` *(v3 deprecates in favor of element-first ref/expose)*, `useForwardProps`, `useForwardPropsEmits` |

Count check: `20+5+12+25 = 62` primitives + `8` utilities + `9` composables.

### 3C. `shadcn-vue` — All 64 Components Mapped to Reka UI & Nuxt UI

| Group | `shadcn-vue` Component (64) | Reka UI / Underlying | Nuxt UI v4 Equivalent | Key Differences / Late-2026 Status |
|---|---|---|---|---|
| **Form & Input** (18) | `Form` ⚠️ | `vee-validate` wrapper | `UForm` | **Deprecated / unmaintained.** `@vee-validate/zod@4.15.1` requires **Zod 3** (`GHSA-mrhx-c7xc-m3w5`). Use `Field` instead. |
| | `Field` | Native HTML + slots | `UFormField` | Recommended form pattern (`Field`, `FieldLabel`, `FieldDescription`, `FieldError`, `FieldSet`, `FieldLegend`, `FieldGroup`). |
| | `Button`, `Button Group` | Native `<button>` / wrapper | `UButton`, `UFieldGroup` | Uses `class-variance-authority` + `cn`. |
| | `Input`, `Input Group`, `Textarea` | Native `<input>` / `<textarea>` | `UInput`, `UFieldGroup`+`UInput`, `UTextarea` | `Input Group` bundles prefix/suffix addons. |
| | `Input OTP`, `Pin Input` | `Pin Input` | `UPinInput` | Dedicated `Pin Input` plus `Input OTP` slot layout. |
| | `Checkbox`, `Radio Group`, `Switch`, `Slider`, `Number Field`, `Select`, `Combobox`, `Label` | Direct 1:1 Reka UI primitives | `UCheckbox`, `URadioGroup`, `USwitch`, `USlider`, `UInputNumber`, `USelect`, `USelectMenu`/`UInputMenu`, `UFormField` | Same Reka `v-model` contract (NOT `v-model:checked`). |
| | `Native Select` | Native `<select>` | None (use `<select>` or `USelect`) | Styled native HTML select — best for mobile/simple lists. |
| **Date & Time** (4) | `Calendar`, `Range Calendar`, `Date Picker`, `Tags Input` | `Calendar`, `RangeCalendar`, `Popover`+`Calendar`, `Tags Input` | `UCalendar`, `UCalendar range`, `UPopover`+`UCalendar`, `UInputTags` | Uses `@internationalized/date`. |
| **Layout & Nav** (9) | `Accordion`, `Navigation Menu`, `Tabs`, `Stepper`, `Separator`, `Scroll Area` | Direct 1:1 Reka UI primitives | `UAccordion`, `UNavigationMenu`, `UTabs`, `UStepper`, `USeparator`, `UScrollArea` | — |
| | `Breadcrumb` | Native `<nav>`/`<ol>` | `UBreadcrumb` | — |
| | `Sidebar` | Custom Vue layout | `USidebar` / `UDashboardSidebar` | — |
| | `Resizable` | `Splitter` | `USplitter` | — |
| **Overlays** (11) | `Dialog`, `Alert Dialog`, `Popover`, `Tooltip`, `Hover Card`, `Context Menu`, `Dropdown Menu`, `Menubar` | Direct 1:1 Reka UI primitives | `UModal`, `UModal` (custom non-dismissible), `UPopover`, `UTooltip`, none (use Popover), `UContextMenu`, `UDropdownMenu`, none | Reka `Dialog` `as-child` triggers stay semantic. |
| | `Sheet` | `Dialog` | `USlideover` | Slide-out modal panel. |
| | `Drawer` | **Reka UI `Drawer`** (breaking change!) | `UDrawer` | Replaced `vaul-vue` in 2026. Do not follow old `vaul-vue` snippets. |
| | `Command` | `Listbox` / `cmdk` port | `UCommandPalette` | Keyboard command palette. |
| **Feedback & Status** (8) | `Alert`, `Badge`, `Empty`, `Progress`, `Spinner`, `Skeleton` | HTML / `Progress` | `UAlert`, `UBadge`, `UEmpty`, `UProgress`, `UButton loading`/`UIcon`, `USkeleton` | `Progress` uses Reka `Progress`. |
| | `Toast` ⚠️ | `Toast` | `UToast` / `useToast` | **Deprecated** in `shadcn-vue`. Use `Sonner`. |
| | `Sonner` | `vue-sonner` | `UToast` + `UApp :toaster="{ expand: false }"` | Recommended toast in `shadcn-vue`. |
| **Display & Media** (10) | `Avatar`, `Aspect Ratio`, `Carousel` | `Avatar`, `Aspect Ratio`, Embla Carousel | `UAvatar`, native CSS `aspect-*`, `UCarousel` | — |
| | `Card`, `Table`, `Typography`, `Item`, `Kbd` | Native HTML / Tailwind | `UCard`, `UTable`, Prose CSS, none, `UKbd` | `Item` is a generic list/menu row wrapper. |
| | `Data Table` | **TanStack Table v9** (`tableFeatures`, `useTable`, `FlexRender`) | `UTable` (TanStack Table **v8**) | Breaking difference vs Nuxt UI: `shadcn-vue` v9 tree-shakes features explicitly! |
| | `Chart` | Unovis | `UChart` (`@tanstack/charts`) | Different chart engine than React shadcn (`recharts`). |
| **Misc** (4) | `Collapsible`, `Toggle`, `Toggle Group`, `Pagination` | Direct 1:1 Reka UI primitives | `UCollapsible`, `UToggle`, `UToggleGroup`, `UPagination` | `PaginationRoot` requires `:items-per-page`. |

Count check: `18+4+9+11+8+10+4 = 64`.

---

## 4. Three Full Working Tutorials

### Tutorial 1 — Nuxt UI v4 Validated `UForm` + Zod v4 (Enabled Submit, Inline Errors)

Laws enforced: visible `<UFormField label=...>` (never placeholder-as-label), **enabled Submit** (`loading-auto` only during active submit, never `:disabled="!isValid"`), inline error focus on `@error`, `error-pattern` for array fields, `URadioGroup` for 3 choices (not `<select>`), `UCheckbox` (not `USwitch`) for deferred opt-in, `v4` note that schema `.transform()` runs on `@submit` `event.data` only and does NOT mutate `state`.

```vue
<!-- src/components/InviteMemberForm.vue (works in Nuxt & Vite Vue; ensure `zod` v4 is installed) -->
<script setup lang="ts">
import * as z from 'zod'
import type { FormErrorEvent, FormSubmitEvent } from '@nuxt/ui'

const emit = defineEmits<{ saved: [email: string] }>()

const schema = z.object({
  email: z.email('Enter a valid email address'),
  role: z.enum(['viewer', 'editor', 'admin'], { message: 'Select a role' }),
  tags: z.array(z.string().regex(/^[a-z0-9-]+$/, 'Lowercase letters, digits, and dashes only'))
    .min(1, 'Add at least one tag'),
  sendWelcome: z.boolean()
}).transform(data => ({ ...data, email: data.email.trim().toLowerCase() })) // v4: transforms event.data only, NOT state

type FormInput = z.input<typeof schema>
type FormOutput = z.output<typeof schema>

const state = reactive<Partial<FormInput>>({
  email: '',
  role: 'editor',
  tags: [],
  sendWelcome: true
})

const serverError = ref('')
const roleItems = [
  { label: 'Viewer', value: 'viewer', description: 'Read-only access' },
  { label: 'Editor', value: 'editor', description: 'Create and edit records' },
  { label: 'Admin', value: 'admin', description: 'Manage members and billing' }
]

const toast = useToast()

async function onSubmit(event: FormSubmitEvent<FormOutput>) {
  serverError.value = ''
  try {
    // Replace with $fetch / fetch POST using event.data (already transformed)
    await new Promise(resolve => setTimeout(resolve, 400))
    toast.add({ title: `Invited ${event.data.email}`, color: 'success' })
    emit('saved', event.data.email)
  } catch (err) {
    // Show submit failure inline above the form instead of only a disappearing toast
    serverError.value = err instanceof Error ? err.message : 'Invitation failed. Retry.'
  }
}

function onError(event: FormErrorEvent) {
  const firstId = event.errors[0]?.id
  if (!firstId) return
  const el = document.getElementById(firstId)
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  el?.focus()
  el?.scrollIntoView({ behavior: reduced ? 'auto' : 'smooth', block: 'center' })
}
</script>

<template>
  <!-- Nested UForm inside another UForm? Add `nested` + `:name="subpath"` and omit `:state` -->
  <UForm :schema="schema" :state="state" class="max-w-lg space-y-5" @submit="onSubmit" @error="onError">
    <UAlert v-if="serverError" color="error" variant="subtle" icon="i-tabler-alert-circle" :title="serverError" role="alert" />

    <UFormField label="Work email" name="email" required>
      <UInput v-model="state.email" type="email" autocomplete="email" class="w-full" />
    </UFormField>

    <!-- 3 mutually exclusive choices -> URadioGroup inside legend, never USelect -->
    <UFormField name="role" required>
      <URadioGroup v-model="state.role" legend="Role" :items="roleItems" />
    </UFormField>

    <!-- Array item errors emit as tags.0, tags.1 -> capture with :error-pattern -->
    <UFormField label="Team tags" name="tags" description="Press Enter after each lowercase tag." :error-pattern="/^tags\..+/" required>
      <UInputTags v-model="state.tags" class="w-full" />
    </UFormField>

    <!-- Deferred boolean opt-in saved on Submit -> UCheckbox, never USwitch -->
    <UFormField name="sendWelcome">
      <UCheckbox v-model="state.sendWelcome" label="Email invite link after saving" />
    </UFormField>

    <div class="flex items-center gap-3 pt-2">
      <!-- Keep Submit enabled so clicking triggers inline validation errors -->
      <UButton type="submit" loading-auto label="Send invite" />
    </div>
  </UForm>
</template>
```

*Gotcha:* `@nuxt/ui` v4.13.3 type bug `#7696`: `CheckboxGroupItem.value` is typed as `string` only (narrower than `SelectItem.value` and `RadioGroupItem.value`, which accept numbers). Keep `UCheckboxGroup` values as strings.

### Tutorial 2 — Nuxt UI Dashboard Shell + `UTable` (`tabular-nums`) + `UModal` Confirm + Toast Outside Modal

Layout uses `UDashboardGroup` + `UDashboardSidebar` + `UDashboardPanel` (for a standalone sidebar outside `DashboardGroup`, use `USidebar` instead). Enforces: `tabular-nums` + `text-right` on numeric columns, `@select="(e, row)"` v4.1+ argument order, `UModal` confirm with inline `<UAlert>` on failure (zero corner toast while modal is open!), and `useToast()` firing **after** the modal closes (hosted by root `<UApp>`).

```vue
<!-- src/pages/invoices.vue (requires <UApp> at app root, NO top-level await before <UApp>) -->
<script setup lang="ts">
import { h, resolveComponent } from 'vue'
import type { NavigationMenuItem, TableColumn, TableRow } from '@nuxt/ui'

interface Invoice {
  id: string
  customer: string
  status: 'paid' | 'pending' | 'overdue'
  amountCents: number
}

const UBadge = resolveComponent('UBadge')
const UButton = resolveComponent('UButton')
const UCheckbox = resolveComponent('UCheckbox')

const navItems: NavigationMenuItem[] = [
  { label: 'Overview', icon: 'i-tabler-layout-grid', to: '/' },
  { label: 'Invoices', icon: 'i-tabler-receipt', to: '/invoices', active: true }
]

const invoices = ref<Invoice[]>([
  { id: 'INV-1042', customer: 'Northwind Freight', status: 'paid', amountCents: 184500 },
  { id: 'INV-1043', customer: 'Kestrel Labs', status: 'pending', amountCents: 42000 },
  { id: 'INV-1044', customer: 'Bramwell Co', status: 'overdue', amountCents: 91250 }
])

const table = useTemplateRef('table')
const toast = useToast()
const pendingDelete = ref<Invoice | null>(null)
const deleteOpen = ref(false)
const deleteError = ref('')
const deleting = ref(false)

function formatMoney(cents: number) {
  return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' }).format(cents / 100)
}

function requestDelete(row: Invoice) {
  pendingDelete.value = row
  deleteError.value = ''
  deleteOpen.value = true
}

const columns: TableColumn<Invoice>[] = [
  {
    id: 'select',
    header: ({ table }) => h(UCheckbox, {
      modelValue: table.getIsSomePageRowsSelected() ? 'indeterminate' : table.getIsAllPageRowsSelected(),
      'onUpdate:modelValue': (val: boolean | 'indeterminate') => table.toggleAllPageRowsSelected(!!val),
      'aria-label': 'Select all invoices'
    }),
    cell: ({ row }) => h(UCheckbox, {
      modelValue: row.getIsSelected(),
      'onUpdate:modelValue': (val: boolean | 'indeterminate') => row.toggleSelected(!!val),
      'aria-label': `Select ${row.original.id}`
    }),
    enableSorting: false,
    enableHiding: false
  },
  {
    accessorKey: 'id',
    header: 'Invoice',
    meta: { class: { td: 'font-mono tabular-nums text-highlighted' } }
  },
  { accessorKey: 'customer', header: 'Customer' },
  {
    accessorKey: 'status',
    header: 'Status',
    cell: ({ row }) => {
      const status = row.original.status
      const color = { paid: 'success', pending: 'warning', overdue: 'error' }[status] as 'success' | 'warning' | 'error'
      return h(UBadge, { color, variant: 'subtle', class: 'capitalize' }, () => status)
    }
  },
  {
    accessorKey: 'amountCents',
    header: 'Amount',
    // tabular-nums + right-aligned numbers prevent column jitter during updates/sorting
    meta: { class: { th: 'text-right', td: 'text-right font-medium tabular-nums' } },
    cell: ({ row }) => formatMoney(row.original.amountCents)
  },
  {
    id: 'actions',
    enableHiding: false,
    meta: { class: { td: 'text-right' } },
    cell: ({ row }) => h(UButton, {
      color: 'error',
      variant: 'ghost',
      size: 'sm',
      icon: 'i-tabler-trash',
      'aria-label': `Delete ${row.original.id}`,
      onClick: (e: MouseEvent) => {
        e.stopPropagation() // avoid triggering UTable @select
        requestDelete(row.original)
      }
    })
  }
]

// v4.1+ breaking change: @select args are (event, row), NOT (row, event)
function onRowSelect(_event: Event, row: TableRow<Invoice>) {
  // Navigate to invoice detail or open non-destructive drawer
  console.info('Selected', row.original.id)
}

async function confirmDelete() {
  if (!pendingDelete.value) return
  deleting.value = true
  deleteError.value = ''
  try {
    const target = pendingDelete.value
    await new Promise(resolve => setTimeout(resolve, 250)) // replace with DELETE request
    invoices.value = invoices.value.filter(item => item.id !== target.id)
    // Close modal FIRST, then emit transient toast via root <UApp> (never show errors in a corner toast inside an open modal)
    deleteOpen.value = false
    pendingDelete.value = null
    toast.add({
      id: `deleted-${target.id}`,
      title: `Deleted ${target.id}`,
      color: 'neutral',
      actions: [{
        label: 'Undo',
        color: 'neutral',
        variant: 'outline',
        onClick: () => { invoices.value.unshift(target) }
      }]
    })
  } catch (err) {
    // Modal stays open -> error stays INLINE inside the modal
    deleteError.value = err instanceof Error ? err.message : 'Delete failed. Try again.'
  } finally {
    deleting.value = false
  }
}
</script>

<template>
  <!-- Wrap in <div class="flex flex-1"> if using Vue transitions with resizable DashboardSidebar/Panel (multi-root!) -->
  <UDashboardGroup storage="local" storage-key="billing-shell">
    <UDashboardSidebar collapsible resizable :ui="{ footer: 'border-t border-default' }">
      <template #header="{ collapsed }">
        <span v-if="!collapsed" class="font-semibold text-highlighted">Ledger</span>
        <UIcon v-else name="i-tabler-receipt" class="size-5 mx-auto text-primary" />
      </template>

      <template #default="{ collapsed }">
        <UNavigationMenu :collapsed="collapsed" :items="navItems" orientation="vertical" />
      </template>
    </UDashboardSidebar>

    <UDashboardPanel id="invoices-panel">
      <template #header>
        <UDashboardNavbar title="Invoices">
          <template #leading>
            <UDashboardSidebarCollapse />
          </template>
        </UDashboardNavbar>
      </template>

      <template #body>
        <div class="flex items-center gap-3">
          <UInput
            :model-value="(table?.tableApi?.getColumn('customer')?.getFilterValue() as string)"
            placeholder="Filter customers"
            aria-label="Filter customers"
            class="max-w-xs"
            @update:model-value="table?.tableApi?.getColumn('customer')?.setFilterValue($event)"
          />
          <span class="ms-auto text-sm text-muted tabular-nums">
            {{ table?.tableApi?.getFilteredSelectedRowModel().rows.length || 0 }} of
            {{ table?.tableApi?.getFilteredRowModel().rows.length || 0 }} selected
          </span>
        </div>

        <UTable
          ref="table"
          :data="invoices"
          :columns="columns"
          sticky
          class="max-h-[32rem]"
          @select="onRowSelect"
        />
      </template>
    </UDashboardPanel>
  </UDashboardGroup>

  <!-- Confirm modal sits outside the table; declarative here, or use useOverlay().create(ConfirmModal) -->
  <UModal
    v-model:open="deleteOpen"
    :title="pendingDelete ? `Delete ${pendingDelete.id}?` : 'Delete invoice?'"
    description="This removes the invoice record. You can undo from the confirmation notice."
    :dismissible="!deleting"
    :ui="{ footer: 'justify-end' }"
  >
    <template #body>
      <UAlert
        v-if="deleteError"
        color="error"
        variant="subtle"
        icon="i-tabler-alert-circle"
        :title="deleteError"
        role="alert"
      />
      <p v-if="pendingDelete" class="text-sm text-default tabular-nums">
        {{ pendingDelete.customer }} — {{ formatMoney(pendingDelete.amountCents) }}
      </p>
    </template>
    <template #footer="{ close }">
      <UButton label="Cancel" color="neutral" variant="outline" :disabled="deleting" @click="close" />
      <UButton label="Delete invoice" color="error" :loading="deleting" @click="confirmDelete" />
    </template>
  </UModal>
</template>
```

*Real late-2026 caveats on this pattern:*
- **`useResizable` crash `#6517`:** if the persisted cookie/localStorage entry equals literal JSON `null`, `UDashboardSidebar` throws `Cannot read properties of null (reading 'collapsed')`. Guard/clear corrupted `dashboard-*` keys if migrating storage schemas.
- **Root `<UApp>` desync `#6674`:** do not put top-level `await` inside `app.vue` above `<UApp>` (Nuxt wraps it in `<Suspense>`, which can desync `Toaster`'s `useState('toasts')` from `useToast().add()`).
- **Programmatic `useOverlay` caveat:** overlay components mount under `<UApp>`, so they cannot `inject()` values provided inside page components — pass data via `props` in `overlay.create(Comp, { props })`. Also `UTable` grouping issue `#6030` (v4.4.0 regression where adding rows collapsed expanded groups) — check your patch level.
- **Sidebar layout variant:** for a simple non-`DashboardGroup` collapsible sidebar, use `<USidebar v-model:open="open" collapsible="icon" rail>` instead of `<UDashboardSidebar>`.

### Tutorial 3 — Reka UI v2 Headless `Dialog` + `Combobox` (No Nuxt UI Needed)

Demonstrates exact Reka UI v2 anatomy: `searchTerm` via `v-model` and `:display-value` on **`ComboboxInput`** (NOT `ComboboxRoot`), `position="popper"` when using `ComboboxPortal`, explicit `<label for>`, SC 1.4.11 borders (`border-stone-500` / `dark:border-stone-400`), `data-[state=open]` / `data-[highlighted]` Tailwind styling, and `motion-reduce:animate-none`.

```vue
<!-- src/components/AssigneePickerDialog.vue -->
<script setup lang="ts">
import { ref } from 'vue'
import {
  ComboboxAnchor, ComboboxCancel, ComboboxContent, ComboboxEmpty,
  ComboboxInput, ComboboxItem, ComboboxItemIndicator, ComboboxPortal,
  ComboboxRoot, ComboboxTrigger, ComboboxViewport,
  DialogClose, DialogContent, DialogDescription, DialogOverlay,
  DialogPortal, DialogRoot, DialogTitle, DialogTrigger
} from 'reka-ui'

interface Member { id: string; name: string; team: string }

const members: Member[] = [
  { id: 'u1', name: 'Mina Park', team: 'Infra' },
  { id: 'u2', name: 'Tomasz Nowak', team: 'Payments' },
  { id: 'u3', name: 'Priya Nair', team: 'Search' },
  { id: 'u4', name: 'Owen Brooks', team: 'Docs' }
]

const open = ref(false)
const search = ref('')
const selected = ref<Member | null>(null)
const error = ref('')

function handleSave() {
  if (!selected.value) {
    error.value = 'Select an assignee before saving.'
    return
  }
  error.value = ''
  open.value = false
}
</script>

<template>
  <DialogRoot v-model:open="open">
    <!-- asChild merges ARIA + click handler onto native <button type="button"> -->
    <DialogTrigger as-child>
      <button
        type="button"
        class="inline-flex items-center rounded-md border border-stone-500 px-3 py-1.5 text-sm font-medium text-stone-900 hover:bg-stone-100 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-teal-700 dark:border-stone-400 dark:text-stone-100 dark:hover:bg-stone-800"
      >
        Assign owner
      </button>
    </DialogTrigger>

    <DialogPortal>
      <DialogOverlay class="dialog-overlay fixed inset-0 z-40 bg-stone-950/50" />
      <DialogContent class="fixed left-1/2 top-1/2 z-50 w-[min(28rem,calc(100vw-2rem))] -translate-x-1/2 -translate-y-1/2 rounded-lg border border-stone-300 bg-white p-6 shadow-xl focus:outline-none dark:border-stone-700 dark:bg-stone-900">
        <div class="flex items-start justify-between gap-4">
          <div>
            <DialogTitle class="text-base font-semibold text-stone-900 dark:text-stone-50">Assign owner</DialogTitle>
            <DialogDescription class="mt-1 text-sm text-stone-600 dark:text-stone-400">
              Choose the person responsible for this incident.
            </DialogDescription>
          </div>
          <DialogClose aria-label="Close dialog" class="rounded p-1 text-stone-600 hover:bg-stone-100 focus-visible:outline-2 focus-visible:outline-teal-700 dark:text-stone-300 dark:hover:bg-stone-800">
            ✕
          </DialogClose>
        </div>

        <form class="mt-5 space-y-4" @submit.prevent="handleSave">
          <div>
            <label for="assignee-search" class="block text-sm font-medium text-stone-900 dark:text-stone-100">Owner</label>

            <!-- v2 API: by="id" on Root; v-model search + :display-value on ComboboxInput (NO filter-function prop!) -->
            <ComboboxRoot v-model="selected" by="id" open-on-focus class="mt-1.5">
              <ComboboxAnchor class="flex items-center rounded-md border border-stone-500 bg-white focus-within:outline-2 focus-within:outline-offset-0 focus-within:outline-teal-700 dark:border-stone-400 dark:bg-stone-950">
                <ComboboxInput
                  id="assignee-search"
                  v-model="search"
                  :display-value="(m: Member) => m?.name ?? ''"
                  autocomplete="off"
                  placeholder="Type a name"
                  :aria-invalid="Boolean(error)"
                  :aria-describedby="error ? 'assignee-error' : undefined"
                  class="w-full bg-transparent px-3 py-2 text-sm text-stone-900 focus:outline-none dark:text-stone-100"
                />
                <ComboboxCancel v-if="search" aria-label="Clear search" class="px-2 text-stone-600 dark:text-stone-300">×</ComboboxCancel>
                <ComboboxTrigger aria-label="Toggle members list" class="px-2.5 text-stone-600 dark:text-stone-300">▾</ComboboxTrigger>
              </ComboboxAnchor>

              <ComboboxPortal>
                <!-- position="popper" required inside ComboboxPortal; matches trigger width via --reka-combobox-trigger-width -->
                <ComboboxContent position="popper" :side-offset="4" class="z-[60] max-h-60 w-(--reka-combobox-trigger-width) overflow-hidden rounded-md border border-stone-300 bg-white shadow-lg dark:border-stone-700 dark:bg-stone-900">
                  <ComboboxViewport class="p-1">
                    <ComboboxEmpty class="px-3 py-2 text-sm text-stone-600 dark:text-stone-400">No matching members</ComboboxEmpty>
                    <ComboboxItem
                      v-for="member in members"
                      :key="member.id"
                      :value="member"
                      class="flex cursor-pointer items-center justify-between rounded px-2.5 py-1.5 text-sm text-stone-900 outline-none data-[disabled]:opacity-50 data-[highlighted]:bg-teal-50 data-[highlighted]:text-teal-900 dark:text-stone-100 dark:data-[highlighted]:bg-teal-950 dark:data-[highlighted]:text-teal-100"
                    >
                      <span>{{ member.name }} <span class="text-xs text-stone-500 dark:text-stone-400">{{ member.team }}</span></span>
                      <ComboboxItemIndicator aria-hidden="true">✓</ComboboxItemIndicator>
                    </ComboboxItem>
                  </ComboboxViewport>
                </ComboboxContent>
              </ComboboxPortal>
            </ComboboxRoot>

            <p v-if="error" id="assignee-error" role="alert" class="mt-1.5 text-sm text-red-700 dark:text-red-400">{{ error }}</p>
          </div>

          <div class="flex justify-end gap-2 pt-2">
            <DialogClose as-child>
              <button type="button" class="rounded-md border border-stone-500 px-3 py-1.5 text-sm font-medium text-stone-900 hover:bg-stone-100 dark:border-stone-400 dark:text-stone-100 dark:hover:bg-stone-800">Cancel</button>
            </DialogClose>
            <!-- Enabled Submit so empty click surfaces inline error above -->
            <button type="submit" class="rounded-md bg-teal-700 px-3 py-1.5 text-sm font-medium text-white hover:bg-teal-800 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-teal-700">Save owner</button>
          </div>
        </form>
      </DialogContent>
    </DialogPortal>
  </DialogRoot>
</template>

<style>
/* Unscoped: DialogOverlay renders inside DialogPortal under <body> */
@keyframes reka-fade-in { from { opacity: 0 } to { opacity: 1 } }
.dialog-overlay[data-state='open'] { animation: reka-fade-in 150ms ease-out; }
@media (prefers-reduced-motion: reduce) { .dialog-overlay[data-state='open'] { animation: none; } }
</style>
```

*Reka UI v2.12–2.13 behavior notes:*
- In `v2.13.0`, `Combobox` **no longer hides the rest of the page from assistive technology** while open, and closing a layer on `Escape` calls **`event.preventDefault()`** (so outer `Escape` handlers checking `defaultPrevented` skip closing the parent dialog — pressing `Escape` closes the Combobox dropdown first, not the Dialog).
- To use a custom filter (e.g. fuzzy or async server search), pass `ignore-filter` on `ComboboxRoot` and filter `members` yourself (or use Reka's `useFilter()` composable).

---

## 5. `WRONG -> RIGHT` Agent Mistakes Table

| # | WRONG (Breaks or Violates Laws) | RIGHT (Verified Dec 2026) |
|---|---|---|
| 1 | Rendering pages/toasts/tooltips/overlays without wrapping root in `<UApp>` | Wrap once in `<UApp>` (`app.vue` or `src/App.vue`). Required for `useToast()`, `useOverlay()`, and `UTooltip`. |
| 2 | Putting top-level `await` inside `app.vue` above `<UApp>` (Nuxt UI `#6674`) | Keep `app.vue` synchronous around `<UApp>`; fetch inside layouts/pages so `<Suspense>` does not desync `Toaster` `useState`. |
| 3 | Nuxt UI v2 `UButton` color props: `<UButton color="red">`, `color="black"`, `color="gray"`, `color="white"` | Use semantic aliases only: `color="error"`, `color="neutral"`, `color="neutral" variant="subtle"`, `color="neutral" variant="outline"`. |
| 4 | `<UButtonGroup>`, `<UPageMarquee>`, `<UPageAccordion>` in Nuxt UI v4 | Renamed/removed: `<UFieldGroup>`, `<UMarquee>`, `<UAccordion :unmount-on-hide="false">`. |
| 5 | `<UInput v-model.nullify="v" />` or `@nuxt/ui-pro` / `uiPro` config in v4 | Use `v-model.nullable` (for `null`) or `v-model.optional` (for `undefined`); replace all `@nuxt/ui-pro` → `@nuxt/ui` and `uiPro` → `ui`. |
| 6 | Standalone Vite Vue without `ui()` plugin from `@nuxt/ui/vite`, `app.use(ui)` from `@nuxt/ui/vue-plugin`, or `class="isolate"` on `#app` | Configure **all three** + `@import "tailwindcss"; @import "@nuxt/ui";` in CSS imported from `src/main.ts`. |
| 7 | `create-vue` parallel build script `run-p type-check "build-only {@}"` on `@nuxt/ui` Vite | Use `run-s build-only type-check` so Vite generates `auto-imports.d.ts` and `components.d.ts` before `vue-tsc` runs. |
| 8 | `app.config.ts`: `ui: { colors: { primary: 'black' } }` | Solid black/white have no `50–950` shade scale; set `--ui-primary: black;` / `.dark { --ui-primary: white; }` in `main.css`. |
| 9 | `i-simple-icons-github` in standalone Vite Vue (`@iconify/vue`) | Dash-named Iconify collections require a colon in Vite: `i-simple-icons:github` (or `simple-icons:github`). |
| 10 | `<UTable @select="(row, e) => ..." />` in Nuxt UI `>=4.1.0` | Argument order flipped in `v4.1.0`: `@select="(e, row) => ..."`. |
| 11 | `<UForm :state="item" :schema="subSchema">` nested inside parent `UForm`, or expecting Zod `.transform()` to mutate `state` | v4 requires `nested` + `:name="items.0"` (inherits parent `state`); `.transform()` applies to `@submit` `event.data` only. |
| 12 | `<USidebar>` inside `<UDashboardGroup>`, or `<UDashboardSidebar resizable>` inside `<Transition>` without wrapper | Use `<UDashboardSidebar>` inside `<UDashboardGroup>`. Wrap resizable sidebar/panel in `<div class="flex flex-1">` for single-root transitions. |
| 13 | `<UCommandPalette :trailing-icon="icon" />` for submenu arrows (`>=4.1.0`) | `trailing-icon` styles the input; use `:children-icon="icon"` for child items. |
| 14 | Using `<USwitch>` inside a form that saves on Submit, or disabling Submit until valid | Use `<UCheckbox>` for deferred saves (`<USwitch>` = immediate effect only). Keep Submit enabled and display inline `<UFormField>` errors. |
| 15 | Calling `useToast().add({ color: 'error', ... })` for validation/API errors inside an open `<UModal>` | Render inline `<UAlert color="error" role="alert">` inside the modal body. Call `useToast()` only **after** the modal closes. |
| 16 | Mixing `radix-vue` + `reka-ui` imports, or styling `--radix-*` / `[data-radix-*]` | Replace all `radix-vue` → `reka-ui`, `radix-vue/nuxt` → `reka-ui/nuxt`, `--radix-` → `--reka-`, `data-radix-` → `data-reka-`. |
| 17 | Reka UI v2 `<ComboboxRoot :filter-function="fn" v-model:search-term="q" :display-value="d">` | Removed `filter-function` (use `ignore-filter` + own filter/`useFilter()`). Move `v-model` and `:display-value` onto `<ComboboxInput>`. |
| 18 | Reka UI v2 `<CheckboxRoot v-model:checked="v">` / `<DropdownMenuCheckboxItem v-model:checked="v">` | Use `v-model` (and `:model-value="true"` instead of `checked`). |
| 19 | Reka UI v2 `<PaginationRoot />` without `:items-per-page`, `<CalendarPrev step="year">`, `<TabsContent force-mount>` without `:hidden` | `:items-per-page` is required; use `:prev-page`/`:next-page` functions; add `:hidden="modelValue !== 'tab'"` with `force-mount`. |
| 20 | Swapping `v-if` branches directly inside `PopoverTrigger as-child` / `TooltipTrigger as-child` (`#3667`), or `TooltipTrigger as-child` losing `type="button"` on v2.12.0 (`#3665`) | Upgrade to `reka-ui >=2.13.0` (fixes `#3666` `type="button"` loss). Avoid `v-if` swapping the root element inside an `as-child` trigger on v2 (use a single wrapper or wait for v3). |
| 21 | `shadcn-vue`: installing deprecated `Form` + `@vee-validate/zod@4.15.1` with Zod 4, or old `Toast`, or `vaul-vue` for `Drawer` | Use `Field` (avoid Zod 3 `GHSA-mrhx-c7xc-m3w5`), `Sonner` (instead of `Toast`), and Reka UI-backed `Drawer` (`add drawer`). |
| 22 | `shadcn-vue` `Data Table`: copying TanStack v8 `getCoreRowModel()` / `getSortedRowModel()` code into v9 scaffold | Use v9 `tableFeatures({ rowSortingFeature, sortedRowModel: createSortedRowModel(), ... })` + `createColumnHelper<typeof features, T>()` + `useTable`. |
| 23 | Passing numbers to `UCheckboxGroup` `items[].value` under strict TS (`@nuxt/ui` 4.13.3 `#7696`) | `CheckboxGroupItem.value` is typed `string` only (narrower than `Select`/`RadioGroup`). Use string values. |
| 24 | Letting Dependabot bump `primevue` `4.5.5` → `5.x` in an OSS/MIT repo | PrimeVue 5 requires a PrimeUI license key (`@primeui/license-manager`). Pin `4.5.5` or migrate to Nuxt UI / `shadcn-vue` / Reka UI. |

---

## 6. Source URL Index (52 Pages Fetched via Keenable `fetch_page_content`)

| Group | Fetched URLs |
|---|---|
| **Nuxt UI v4 Setup & Theme** (11) | `https://ui.nuxt.com/llms.txt` · `https://ui.nuxt.com/raw/docs/getting-started/installation/nuxt.md` · `https://ui.nuxt.com/raw/docs/getting-started/installation/vue.md` · `https://ui.nuxt.com/raw/docs/getting-started/migration.md` · `https://ui.nuxt.com/raw/docs/getting-started/theme/design-system.md` · `https://ui.nuxt.com/raw/docs/getting-started/theme/css-variables.md` · `https://ui.nuxt.com/raw/docs/getting-started/theme/components.md` · `https://ui.nuxt.com/raw/docs/getting-started/integrations/icons/nuxt.md` · `https://ui.nuxt.com/raw/docs/getting-started/integrations/icons/vue.md` · `https://ui.nuxt.com/raw/docs/getting-started/integrations/color-mode/vue.md` · `https://ui.nuxt.com/raw/docs/getting-started/integrations/i18n/vue.md` |
| **Nuxt UI v4 Components & Composables** (17) | `https://ui.nuxt.com/raw/docs/components/app.md` · `https://ui.nuxt.com/raw/docs/components/form.md` · `https://ui.nuxt.com/raw/docs/components/form-field.md` · `https://ui.nuxt.com/raw/docs/components/button.md` · `https://ui.nuxt.com/raw/docs/components/input.md` · `https://ui.nuxt.com/raw/docs/components/switch.md` · `https://ui.nuxt.com/raw/docs/components/checkbox.md` · `https://ui.nuxt.com/raw/docs/components/dashboard-group.md` · `https://ui.nuxt.com/raw/docs/components/dashboard-sidebar.md` · `https://ui.nuxt.com/raw/docs/components/dashboard-panel.md` · `https://ui.nuxt.com/raw/docs/components/dashboard-navbar.md` · `https://ui.nuxt.com/raw/docs/components/sidebar.md` · `https://ui.nuxt.com/raw/docs/components/table.md` · `https://ui.nuxt.com/raw/docs/components/modal.md` · `https://ui.nuxt.com/raw/docs/components/toast.md` · `https://ui.nuxt.com/raw/docs/composables/use-toast.md` · `https://ui.nuxt.com/raw/docs/composables/use-overlay.md` |
| **Nuxt UI v4 GitHub Source** (4) | `https://raw.githubusercontent.com/nuxt/ui/v4/src/theme/input.ts` · `https://raw.githubusercontent.com/nuxt/ui/v4/src/theme/select.ts` · `https://raw.githubusercontent.com/nuxt/ui/v4/src/theme/icons.ts` · `https://raw.githubusercontent.com/nuxt/ui/v4/LICENSE.md` |
| **Reka UI v2 Docs & Source** (11) | `https://reka-ui.com/llms.txt` · `https://reka-ui.com/docs/overview/installation.md` · `https://reka-ui.com/docs/overview/releases.md` · `https://reka-ui.com/docs/guides/migration.md` · `https://reka-ui.com/docs/guides/styling.md` · `https://reka-ui.com/docs/guides/composition.md` · `https://reka-ui.com/docs/guides/namespaced-components.md` · `https://reka-ui.com/docs/components/combobox.md` · `https://reka-ui.com/docs/components/dialog.md` · `https://raw.githubusercontent.com/unovue/reka-ui/v2/packages/core/package.json` · `https://raw.githubusercontent.com/unovue/reka-ui/v2/LICENSE` |
| **`shadcn-vue` Docs** (9) | `https://shadcn-vue.com/llms.txt` · `https://shadcn-vue.com/docs/installation/vite` · `https://shadcn-vue.com/docs/installation/nuxt` · `https://shadcn-vue.com/docs/theming` · `https://shadcn-vue.com/docs/cli` · `https://shadcn-vue.com/docs/components-json` · `https://shadcn-vue.com/docs/components/form` · `https://shadcn-vue.com/docs/components/field` · `https://shadcn-vue.com/docs/components/data-table` |

*(Note on `search_web_pages` corroboration: `@nuxt/ui` `4.13.3` npm/GitHub metadata, `v4.1.0` `@select`/`children-icon` breaking notes, issues `#6030`/`#6517`/`#6674`/`#6755`/`#6763`/`#7696`, `reka-ui` `v2.13.0` release notes and issues `#3665`/`#3666`/`#3667`, `shadcn-vue` `2.9.0` npm metadata & Oct 2026 changelog, and PrimeVue `4.5.5` security-fixes-only / PrimeUI `5.0.6` licensing were verified via search snippets rather than full-page fetch. `https://raw.githubusercontent.com/unovue/shadcn-vue/dev/LICENSE.md` returned 404; `https://reka-ui.com/docs/components/field.md` was fetched in a batch but truncated past the read window and is not relied on for API details.)*
