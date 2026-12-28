# Open-Source UI Kits: Selection, Usage Tutorial & De-Defaulting (Dec 2026)

Pick a UI kit by **stack, ownership model, and accessibility depth** — then **override its stock defaults before building screens**, because untouched kit defaults are what make apps look generic or AI-generated. Pairs with [component-catalog.md](./component-catalog.md), [framework-mappings.md](./framework-mappings.md), and [visual-design-systems.md](./visual-design-systems.md).

*(Status and versions verified late Dec 2026 directly against official docs, `llms.txt`, and raw source. Always check local `package.json` / `node_modules` docs for newer breaking changes.)*

---

## Optional Deep Kit Manuals (`ui-kits/` — Load ONLY the 1 Matching File)

Do **not** load all 14 manuals at once. Pick the kit below, then read **only** its manual for full component APIs, setup/de-defaulting snippets, 3 `logical`-compliant working tutorials, and `WRONG -> RIGHT` traps:

| Stack / Library | Optional Manual | Verified Scope |
|---|---|---|
| **`shadcn/ui`** (all 3 bases) + extensions (`Bklit UI`, `coss ui`, `Dice UI`, `Kibo UI`, `Tremor Raw`, `Cult UI`, `ReUI`/`Tailark`/`blocks.so`/`basecn`/`assistant-ui`, `TanStack Table v9`/`Virtual`, `Sonner`, `cmdk`, `DayPicker v10`, `NumberFlow`) | [ui-kits/shadcn-ui.md](./ui-kits/shadcn-ui.md) | 67 core + 21 AI Elements + Bklit 25 charts + 61 Dice + 55 coss + 7 companions |
| **Mantine v9** (`9.9.2`, MIT, React 19.2+) | [ui-kits/mantine.md](./ui-kits/mantine.md) | 130 core + 20 dates + 22 charts + 11 schedule + hooks/form/x |
| **HeroUI v3** (`3.2.9`, Apache-2.0, React 19+ / TW v4) | [ui-kits/heroui.md](./ui-kits/heroui.md) | 84 exported modules + 10 hooks + `heroui-native` note |
| **React Aria Components** (`1.23.0`, Apache-2.0) + **Intent UI** (`4.0.0`, MIT) | [ui-kits/react-aria.md](./ui-kits/react-aria.md) | 63 RAC entries + 93 Intent UI components |
| **Material UI v9** (`9.6.0`, MIT core) + **MUI X** | [ui-kits/mui.md](./ui-kits/mui.md) | 60 categories + 6 MUI X suites (Community/Pro/Premium) |
| **Ant Design v6** (`6.7.5`, MIT, React 19 native) | [ui-kits/ant-design.md](./ui-kits/ant-design.md) | 72 components + `v5 -> v6` migrations & semantic keys |
| **Chakra UI v3** (`3.38.0`, MIT) + **Ark UI v5** (`5.40.3`/`5.25.4` Svelte) + Park UI | [ui-kits/chakra-and-ark.md](./ui-kits/chakra-and-ark.md) | 114 Chakra docs + 26 chart primitives + 61 Ark modules |
| **Vue 3:** **Nuxt UI v4** + **Reka UI v2** + **`shadcn-vue`** | [ui-kits/nuxt-ui-and-vue.md](./ui-kits/nuxt-ui-and-vue.md) | 135 Nuxt UI + 62 Reka + 64 `shadcn-vue` (+ 17 Prose) |
| **Svelte 5:** **Bits UI** (`2.24.4`) + **`shadcn-svelte`** (`1.8.2`) + **Skeleton v5** (`5.0.7`) | [ui-kits/svelte-ui.md](./ui-kits/svelte-ui.md) | 43 Bits UI + 66 `shadcn-svelte` + 31 Skeleton + 24 themes |
| **DaisyUI v5** (`5.8.3`, MIT, TW v4, 0 JS) | [ui-kits/daisyui.md](./ui-kits/daisyui.md) | 68 docs entries + 35 OKLCH themes + ARIA pairings |
| **Bootstrap `5.3.9`** + **Tabler `1.8.6`** (MIT) | [ui-kits/bootstrap-and-tabler.md](./ui-kits/bootstrap-and-tabler.md) | 24 BS5.3 + 56 Tabler docs + 12/17 JS exports |
| **Basecoat UI** (`1.5.2`, MIT, HTML/SSR/HTMX + TW v4) | [ui-kits/basecoat-ui.md](./ui-kits/basecoat-ui.md) | 66 components + Typography + 8 packs + 19 JS scripts |
| **Web Awesome** (`3.16.0`, MIT core / Pro paid, Lit WC) | [ui-kits/web-awesome.md](./ui-kits/web-awesome.md) | 81 free MIT + 18 Pro separated + Shoelace migration |
| **Micro & CSS-only:** `Oat`, `µCSS`, `Bulma v1`, `Open Props`, `matcha`, `Simple.css`, `MVP.css`, `Chota` | [ui-kits/micro-css-kits.md](./ui-kits/micro-css-kits.md) | 8 active micro-kits + 4 sunset/legacy replacements |

---

## 1. Quick Decision Tree

1. **Building a custom product UI on Tailwind?** → **Copy-in components** over headless primitives: `shadcn/ui` (React: `--base base` default, `--base radix`, or `--base aria`), `shadcn-vue` (Vue), or `shadcn-svelte` (Svelte).
2. **Need strict audited a11y, i18n, RTL, date/color pickers, trees, or DnD?** → **React Aria Components** (React) or **HeroUI v3** (if you want styled Tailwind v4 on top of React Aria).
3. **Internal tool / admin dashboard where speed > bespoke branding?** → **Mantine v9** (React, zero runtime CSS-in-JS), **Tabler** (HTML/Bootstrap 5), **Nuxt UI** (Vue), or **Ant Design / MUI** (only if you accept their look or need MUI X DataGrid).
4. **One design system across multiple JS frameworks?** → **Ark UI** (Zag.js state machines: React, Vue, Solid, Svelte) or **Web Awesome** (Web Components, successor to Shoelace).
5. **No JS framework / server-rendered HTML (Go, Django, Rails, HTMX, static)?** → **DaisyUI v5** (Tailwind CSS-only), **Basecoat UI** (shadcn look in plain HTML + tiny JS), **Bootstrap 5.3** / **Tabler**, or **Open Props** (tokens only).
6. **Avoid for new projects (watch / sunset / license trap):**
   - **Pico CSS** (`picocss/pico`): **archived Oct 4, 2026** (`v2.1.1` final, no fixes).
   - **Shoelace** (`shoelace.style`): **sunset** — migrate to **Web Awesome**.
   - **Franken UI** (`franken-ui/ui`): repo redirects to `0build`; stability uncertain.
   - **Melt UI** (Svelte): pre-1.0; prefer **Bits UI** + **shadcn-svelte**.
   - **PrimeVue**: security-fixes only as work shifts to PrimeUI — verify license before adopting.
   - **MUI / Chakra UI v3** on Next.js App Router: still use **runtime Emotion CSS-in-JS** (extra client boundary / cache provider overhead).
   - **Magic UI / React Bits**: effect catalogs stuffed with AI tells (`#5227FF` gradients, glows, marquees); note **React Bits uses MIT + Commons Clause** (bars reselling components).
   - **Ariakit**: verify LICENSE terms directly in repo before commercial use.
   - **Vercel UI SDK (`@ui-sdk/core`)**: `0.1.0-beta` (Nov 2026) — experimental; do not bet production on it yet.

---

## 2. React Kits: Headless, Copy-In & Styled

| Kit | Type / License | Late-2026 Status & Key Install / Usage | Stock Tells to Override Immediately |
|---|---|---|---|
| **Base UI** (`@base-ui/react`) | Headless · MIT | Default `shadcn/ui` base since **Jul 2, 2026** (v1.9). `npm i @base-ui/react` *(NOT deprecated `@base-ui-components/react`!)*. Uses `render={<Button />}` (`nativeButton={false}` if non-`<button>`). 37 components; **no date picker or data table**. | Zero styles (you control tokens). |
| **React Aria Components** (`react-aria-components`) | Headless · Apache-2.0 | Adobe (v1.22–1.23); 3rd `shadcn/ui` base since **Jul 17, 2026** (`--base aria`). ~54 components, **36 locales**, named screen-reader test matrix, date/color/table/tree/DnD. Wrap in `'use client'` for RSC. | Zero styles (don't blindly copy `starters/tailwind` `bg-blue-600`). |
| **Radix Primitives** (`radix-ui`) | Headless · MIT | Still supported (`--base radix`), smallest bundle, bursty maintenance (WorkOS). Uses `asChild` — **never mix with Base UI `render={}`!** | Zero styles. *If using **Radix Themes**: change `accentColor` away from indigo/violet, pick `grayColor`, set `panelBackground="solid"` to remove 64px blur!* |
| **Ark UI** (`@ark-ui/react` etc.) | Headless · MIT | Chakra team (Zag.js, v5.40); React, Vue, Solid, Svelte. 52 components. *(Paid Ark UI Plus optional.)* | Zero styles. Pair with **Park UI** (Panda CSS copy-in) if desired — check Park UI activity (last push Apr 2026). |
| **shadcn/ui** (`ui.shadcn.com`) | Copy-in · MIT | `npx shadcn@latest init` (`--base base\|radix\|aria`). Copies source into your repo (you own upgrades). Tailwind v4. | Replace `--primary` & grey ramp in `globals.css` (`:root` + `.dark`); swap **Inter/Geist**; lower `--radius` (or `lyra`); thin Lucide stroke (`1.5`) or swap icons. |
| **Mantine v9** (`@mantine/core`) | Styled · MIT | 120+ components, 70–80+ hooks, forms/dates/charts/RTE; **React 19.2+**; plain CSS modules (**no runtime CSS-in-JS**, no paid component tier). | In `MantineProvider` theme: replace `primaryColor` (`#228be6`), `fontFamily` + `headings.fontFamily`, `defaultRadius`, and `defaultGradient` (default blue-to-cyan!). |
| **HeroUI v3** (`@heroui/react` + `@heroui/styles`) | Styled · Apache-2.0 | Rewritten Mar 2026 (`3.2.9`) on **React 19+**, **Tailwind v4 mandatory** (breaks on v3!), and **React Aria**. No `<Provider>` wrapper. Compound API (`Card.Header`; **`Select` uses `ListBox.Item`, NOT `Select.Item`!**). **Use `onPress`, not `onClick`**. Always `@import "tailwindcss";` **before** `@import "@heroui/styles";`. Docs ship inside `node_modules/@heroui/react/docs/llms.txt`! | Lower `--radius` (cards are `24px`), override `--field-border: transparent` (SC 1.4.11!), `--accent` & hue-286 zinc greys, explicit font. |
| **Chakra UI v3** | Styled · MIT | Built on Ark UI; runtime Emotion CSS-in-JS (extra friction in RSC). | Replace Inter, zinc greys, and near-black solid buttons in `tokens` / `globalCss`. |
| **Ant Design v6 / MUI v9** | Styled · MIT *(MUI X Pro paid)* | Enterprise consoles / MUI X DataGrid. MUI uses Emotion (needs `@mui/material-nextjs` cache provider). | **MUI:** `textTransform: 'none'` on buttons, replace `#1976d2` + `#9c27b0`, drop layered shadows. **Ant:** set `ConfigProvider` `colorPrimary`, `fontFamily`, `borderRadius`. |
| **Carbon / GOV.UK Frontend** | Design system · Apache-2.0 / MIT | High-discipline reference systems (IBM data UI / public-service forms). | Replace IBM Plex / GDS Transport and brand blues/greens so you don't impersonate IBM or UK gov. |

*(Companion library trap — **Motion**: `motiondivision/motion` defaults `reducedMotion` to `'never'`. Always wrap apps in `<MotionConfig reducedMotion="user">`!)*

---

## 3. Vue, Svelte, CSS-Only & Web Components

| Kit | Stack / License | Usage & Key Gotchas | Stock Tells to Override |
|---|---|---|---|
| **Reka UI** (`reka-ui`) | Vue 3 headless · MIT | Formerly Radix Vue; base under Nuxt UI & shadcn-vue. | Zero styles. |
| **Nuxt UI** (`@nuxt/ui`) | Vue / Nuxt · MIT | 125+ components on Reka UI + Tailwind (works in plain Vite Vue too). | In `app.config.ts`, change `ui.colors.primary`/`neutral` off green+slate, adjust `--ui-radius`, swap `ui.icons` off Lucide, set `--font-sans`. |
| **shadcn-vue** | Vue 3 copy-in · MIT | Same CLI/copy-in ownership model as React shadcn/ui on Reka UI. | Same as `shadcn/ui`. |
| **Bits UI** + **shadcn-svelte** | Svelte 5 headless / copy-in · MIT | Runes-native default primitive layer (`bits-ui`) + Tailwind v4 copy-in (`shadcn-svelte` v1.8). | Change `--primary`, `--radius` (`0.625rem` Vega), font off Inter, icon library off Lucide. |
| **Skeleton v5** (`skeleton.dev`) | Svelte / React + Tailwind · MIT | Built on Zag.js; 24 built-in themes. | Switch `data-theme` off default `Cerberus`; set `--typo-heading--font-family` & `--typo-base--font-family`. |
| **DaisyUI v5** (`daisyui`) | Any + Tailwind v4 · MIT | Pure CSS plugin (**0 JS**); `btn`, `card`, `modal` + 35 OKLCH themes. Pair interactive overlays with native `<dialog>` / `popover`. | **Default theme uses indigo (hue 277) + pink!** Write a custom `@plugin "daisyui/theme"` block (`--color-primary`, `--color-base-*`, `--depth: 0`, smaller `--radius-box`). |
| **Basecoat UI** (`basecoat-css`) | HTML / Tailwind v4.3+ · MIT | `shadcn/ui` aesthetic (`1.5.2`) for SSR/HTMX/Django/Go (**no React**); 66 components + Typography, 8 style packs, 19 core JS scripts, 21 AI Elements. | Override CSS variables (`--primary`, neutrals, `--radius`, font) + light `--input` border (`1.26:1` stock fails SC 1.4.11!). |
| **Bootstrap 5.3** | Any HTML/CSS/JS · MIT | Reliable baseline for server-rendered apps. Watch dropped BS4 classes (`.badge-*`, `.badge-pill`). | Override `$primary` (`#0d6efd`), `$font-family-sans-serif`, `$headings-font-weight`, `$border-radius` before Sass import (or `--bs-*` vars). |
| **Tabler** (`@tabler/core`) | HTML / BS 5.3.8 vendored · MIT | Admin dashboards (`1.8.6`) & 100+ layouts + 6k Tabler Icons (**never load `bootstrap.bundle.min.js` alongside `tabler.min.js`!**). **Mobile table trap:** mobile hides `<thead>` — **put `data-label="..."` on every `<td>`!** | Tune `$table-cell-padding-y` for density; set `$card-box-shadow: none` for flatter tables. |
| **Bulma v1** | CSS-only · MIT | Flexbox + CSS vars, light/dark themes, zero JS. | Override `$family-sans-serif` (default Inter), `$primary` (turquoise), `$card-radius`, and shared shadow. |
| **Web Awesome** (`@awesome.me/webawesome`) | Web Components (Lit) · MIT core *(Pro paid)* | Successor to Shoelace (Font Awesome). Works identically in HTML/React/Vue/Svelte; `native.css` styles plain HTML; 3px focus ring. | Apply custom `.wa-brand-*` / `--wa-color-brand-*`, set `--wa-font-family-heading`, adjust `--wa-border-radius-scale`. |
| **Open Props** | CSS tokens · MIT | Framework-free custom properties (`--size-*`, `--font-*`, `--shadow-color`). **Skip `extra/normalize`** (900-weight headings, indigo links). | Pick a non-system display stack (e.g., `--font-transitional` / `--font-industrial`) and tint `--shadow-color` to your palette. |

---

## 4. Smaller Focused Open-Source Libraries & Specialist Registries

When a full kit is overkill — or misses one hard widget (charts, Gantt/Kanban, command palette, animated numbers, lightweight HTML pages) — pair **1 base kit + at most 1–2 focused specialists**.

### A. Focused `shadcn`/Tailwind Registries & Widgets

| Library | Focus / License | Usage & Gotchas (Late 2026) |
|---|---|---|
| **Bklit UI** (`bklit/bklit-ui`) | **Charts** (25 types) · **MIT components** *(Studio proprietary!)* | `npx shadcn@latest add @bklit/line-chart` (d3 + Motion + Tailwind v4; Expo React Native beta uses Skia + Reanimated). Ships `bklit.com/llms.txt` & `npx skills add bklit/bklit-ui`. Check `LICENSE-STUDIO.md` — **do not assume Studio code/assets are MIT**. Override default gradients/glows on gauges/funnels. |
| **Tremor Raw** (`tremorlabs/tremor`) | **Dashboard KPIs & charts** · Apache-2.0 | 35+ copy-in React/Tailwind/Radix components. Prefer **copy-in Tremor Raw** over `@tremor/react` npm package. Keep KPIs flat (skip decorative sparklines). |
| **coss ui** (`cosscom/ui`, `cosscom/coss`) | **Base UI controls & forms** · **Mixed license!** | Cal.com's design system; **`originui.com` redirects here** (legacy Origin UI snapshot lightly maintained). **License trap:** standalone **`cosscom/ui` is MIT**; **`cosscom/coss`** is AGPL-3.0-only (only historical `apps/ui` / `apps/origin` carve-outs were MIT). Choose `coss ui` *or* `shadcn/ui` as base, don't mix both. |
| **Dice UI** (`sadmann7/diceui`) | **Advanced accessible widgets** · MIT | Comboboxes, tags, sortable lists, and controls beyond core `shadcn/ui`. |
| **Kibo UI** (`shadcnblocks/kibo`) | **Hard app widgets** · MIT | 41 composable widgets (Kanban, Gantt, dropzone, editor, color picker, QR, credit-card input); inherits `shadcn/ui` CSS vars. Acquired by shadcnblocks (still MIT); check open issues against your React version (last push May 2026). |
| **Intent UI** (`intentui/intentui`) | **Forms, dates & collections** · MIT | Copy-in React components on **React Aria Components** + Tailwind CSS (v4 branch). Good when you want polished React Aria widgets without hand-styling from scratch. |
| **Cult UI** (`nolly-studio/cult-ui`) | **Expressive / visual pieces** · MIT | 150+ copy-in components (all free since Sep 2026). Use **sparingly** — pick 1 focal element, not 5 animated widgets per screen. |
| **ReUI / Tailark / `blocks.so`** | **Grids / marketing / app blocks** · MIT free tiers | **ReUI** free MIT grid/kanban/calendar (Pro paid); **Tailark** MIT free marketing blocks; **`blocks.so`** MIT app blocks; **`basecn`** Base UI port of shadcn; **`assistant-ui`** MIT AI chat UI. |

### B. Single-Job Micro-Primitives (React / Multi-Framework)

| Job | Library (License, Late-2026 Status) | Rule / Trap |
|---|---|---|
| **Data tables** | **TanStack Table v9** (MIT) | Headless (`useTable({ features, columns, data })` + `alien-signals`). You still write semantic `<table>`/`aria-*` & pagination/virtualization (**TanStack Virtual**, MIT). |
| **Live / high-point charts** | **uPlot** (MIT) · **Recharts v3** · **ECharts v6** | **Recharts** for standard app charts; **uPlot** for thousands of streaming points/sec; **ECharts** for heatmaps/Sankey/maps. |
| **Toasts** | **Sonner v2.0.8** (MIT; also `vue-sonner` / `svelte-sonner`) | Supports multiple `<Toaster />` + modal top-layer fix. Still follow `logical`: **never show corner toasts for form errors or while a modal is open!** |
| **Mobile bottom drawers** | **Base UI `Drawer`** / **React Aria `Sheet`** (MIT / Apache-2.0) | **Avoid `vaul` for new projects** — README marked **unmaintained since Oct 4, 2025**! |
| **Command palette (`Cmd+K`)** | **cmdk v1.1.1** (MIT) | Unstyled; keep grouped results & visible nav fallback ([complex-app-patterns.md](./complex-app-patterns.md) §4). |
| **Date picker** | **React DayPicker v10.0.3** (MIT) | Remember GOV.UK rule: use 3 numeric fields for known dates (DOB), calendar only for scheduling. |
| **Animated numbers** | **NumberFlow** (`barvian/number-flow`, MIT) | React/Vue/Svelte/vanilla; **respects `prefers-reduced-motion` by default**; keep `tabular-nums`. |

### C. Ultra-Lightweight HTML / CSS Micro-Kits (No JS Framework)

| Micro-Kit | Size (min+gz) / License | Best For & Watch-Out |
|---|---|---|
| **Oat** (`knadh/oat`) | **~10 KB** (7 KB CSS + 2.9 KB JS) · MIT | 26 semantic zero-dep HTML components. *Note: Dec 2026 — maintainer accepts issues/requests, no external PRs.* |
| **matcha.css** (`lowlighter/matcha`) | **~7 KB** CSS · MIT | Drop-in classless styling for prototypes/simple apps; zero JS, zero build. |
| **Simple.css** (`kevquirk/simple.css`) | **~2.7 KB** CSS · MIT | Classless blogs/docs/tools; automatic system dark mode. |
| **MVP.css** (`andybrewer/mvp`) | **~3 KB** CSS · MIT | Classless semantic landing/doc prototypes; dark mode. |
| **Chota** (`jenil/chota`) | **~3.5 KB** CSS · MIT | Micro 12-col grid + tabs/cards + CSS vars + dark mode. |
| **µCSS** (`@digicreon/mucss`) | **~19 KB** CSS · MIT | Semantic + classless fork of archived **Pico CSS v2.1.1** (published Dec 2026); 20 themes, zero JS. |
| **Milligram / Pure.css** | **~2–3.5 KB** · MIT / BSD | Tiny legacy resets — low/no active maintenance; prefer `Oat` or `Simple.css` for new work. |

*(Rule: use **small focused libraries** to fill concrete gaps — **not** to stack 6 overlapping component kits in one repo!)*

---

## 5. Tutorial: How an Agent Should Adopt & Use Any UI Kit (5 Steps)

1. **Read installed docs first, never memory.** Check `package.json`, Tailwind version (`v3` vs `v4` — HeroUI v3 & DaisyUI v5 require v4!), React version (`19+` for Mantine v9 / HeroUI v3), and **copy-in base** (`Base UI` vs `Radix` vs `React Aria`). If the package ships local docs (e.g. `node_modules/@heroui/react/docs/llms.txt`), read them first.
2. **Write a short `DESIGN.md` (or token file) BEFORE building screens.** Define 5–8 core values + rationale: canvas, surface step, hairline border vs. `≥3:1` control border, primary/muted text, **one** brand accent, 1–2 chosen font families, radius scale, and density. See [design-md-contract.md](./design-md-contract.md) and starter [DESIGN.template.md](../resources/DESIGN.template.md) *(in `dailydotdev/slop-bench` Dec 2026 across 1,600 pages, Google's `DESIGN.md` format ranked **#1 on Opus 5.6 (`4.8` vs `9.3`) and GPT-6.2 Sol (`7.3` vs `19.0`)** — lintable via `npx @google/design.md lint DESIGN.md`)*. For cleaning up an *already-built* sloppy UI, run [ui-unslop-workflow.md](./ui-unslop-workflow.md).
3. **De-default the kit on day one (single edit).** Apply the kit's *"Stock Tells to Override"* column above **before** writing page #1 — replace stock blue/indigo/emerald, Inter/Geist defaults, oversized radii, blur panels, and heavy card shadows. Leave `className` for **layout only** (never ad-hoc per-screen color overrides!).
4. **Compose strictly from kit primitives + verify contracts.**
   - Don't hand-roll `<div onClick>` dialogs, tabs, selects, or switches alongside a UI kit.
   - Respect framework event/prop quirks (`render={}` vs `asChild`, `onPress` vs `onClick`, `data-label` on Tabler mobile tables, `reducedMotion="user"` on Motion).
   - Follow [component-catalog.md](./component-catalog.md) cardinality rules (`1–4` options → radios, `>15` → combobox) and [microcopy-and-noise.md](./microcopy-and-noise.md) Delete Test (`"Let the layout do the explaining"`).
5. **Run deterministic + rendered phone check before finishing.**
   - Run `python3 skills/logical/scripts/ui_audit.py <path>` (markup) + kit/framework linter + contrast check.
   - Open at **`1440px` and `390px` (plus `320px` reflow)** — even top design skills regularly shipped horizontal phone overflow when skipping a real viewport check!

---

## 6. `Not for X: use Y` Anti-Slop Reminders

- **Not for a bespoke SaaS look:** leaving `shadcn/ui`, `DaisyUI`, `Nuxt UI`, or `Mantine` on factory palette + Inter + Lucide 2px → **override tokens, font, radius, and icon stroke once in theme setup**.
- **Not for copy-pasting third-party effect demos:** dropping 5 Magic UI / React Bits animations per section → **keep motion quiet, `reducedMotion="user"`, one focal moment max**.
- **Not for mixing primitive bases:** pasting Radix `asChild` snippets into a Base UI (`render={}`) or React Aria project → **check `package.json` / `components.json` first**.
- **Not for Tailwind v3 projects:** blindly running `npm i @heroui/styles @heroui/react` or `daisyui@5` → **check Tailwind version first**.
- **Not for "fixing" UI with bloated prompt packs:** adding huge style-list skills blindly often *raises* AI tells (`dailydotdev/slop-bench`: 11/18 skills hurt Opus 5.6!) → **use a concrete `DESIGN.md` + de-defaulted kit + Delete Test + real viewport check**.

---

## 7. Connected UI Context
- **De-slop or redesign an existing screen:** [ui-unslop-workflow.md](./ui-unslop-workflow.md) (9 ordered passes; routes right back to your chosen `ui-kits/*.md`!).
- **Lock tokens & contrast before coding:** [design-md-contract.md](./design-md-contract.md) + [DESIGN.template.md](../resources/DESIGN.template.md) · [visual-design-systems.md](./visual-design-systems.md).
- **Component choice, copy & UX laws:** [component-catalog.md](./component-catalog.md) · [confused-pairs.md](./confused-pairs.md) · [microcopy-and-noise.md](./microcopy-and-noise.md) · [ux-principles-and-flows.md](./ux-principles-and-flows.md) · [framework-mappings.md](./framework-mappings.md).
- **Verify, debug & converge:** [accessibility-semantics.md](./accessibility-semantics.md) · [responsive-layout.md](./responsive-layout.md) · [runtime-verification.md](./runtime-verification.md) · [systematic-debugging.md](./systematic-debugging.md) · [convergence-protocol.md](./convergence-protocol.md).
