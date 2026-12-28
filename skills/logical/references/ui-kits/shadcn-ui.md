# shadcn/ui Unified Manual (Core + Extensions + React Companions)

Verified as of Dec 2026 — check local package.json / node_modules docs / official llms.txt before assuming newer APIs.

> **Companion guides (read alongside this manual):** [ui-unslop-workflow.md](../ui-unslop-workflow.md) (de-slop/redesign passes) · [design-md-contract.md](../design-md-contract.md) + [DESIGN.template.md](../../resources/DESIGN.template.md) (lock tokens) · [component-catalog.md](../component-catalog.md) + [confused-pairs.md](../confused-pairs.md) (widget choice) · [microcopy-and-noise.md](../microcopy-and-noise.md) (Delete Test) · [accessibility-semantics.md](../accessibility-semantics.md) · [responsive-layout.md](../responsive-layout.md) · [modern-web-platform-and-perf.md](../modern-web-platform-and-perf.md) · [runtime-verification.md](../runtime-verification.md) · [systematic-debugging.md](../systematic-debugging.md) · [convergence-protocol.md](../convergence-protocol.md) (zero-finding stop) · [open-source-ui-kits.md](../open-source-ui-kits.md) (other kits).

**Scope:** Core `shadcn/ui` across all 3 primitive bases (`base` default since Jul 2, 2026 · `radix` · `aria` since Jul 17, 2026), key shadcn registries/extensions (`Bklit UI`, `coss ui`, `Dice UI`, `Kibo UI`, `Tremor Raw`, `Cult UI`, `ReUI`, `Tailark`, `blocks.so`, `basecn`, `assistant-ui`), and React companion primitives (`TanStack Table v9`, `TanStack Virtual`, `Sonner v2.0.8`, `cmdk v1.1.1`, `React DayPicker v10.0.3`, `NumberFlow`, `vaul` deprecation).

---

## 1. Compatibility, Peer Requirements & License Matrix

| Ecosystem / Package | License | Current Baseline & Peers | Critical License / Maintenance Warning |
|---|---|---|---|
| **shadcn/ui** (`ui.shadcn.com`) | MIT | CLI `shadcn@latest` (v4.x; `eject` ref v4.8.3), **Tailwind CSS v4** (`@theme inline`), **React 19** (no `forwardRef`; `data-slot`), `tw-animate-css`, **`cn`** pkg (since Sep 2026), `@/` or `package.json#imports` | Copy-in source: you own upgrades. One base per repo (`base` / `radix` / `aria`); never mix `render={}` and `asChild`. |
| **@base-ui/react** | MIT | Default `shadcn/ui` base since Jul 2, 2026 (`--base base`) | Add `body { position: relative; }` in CSS for iOS Safari `Drawer` overlay. Do NOT install deprecated `@base-ui-components/react`. |
| **radix-ui** | MIT | Unified single pkg (`--base radix`); Tailwind v4 `new-york` migrated off `@radix-ui/react-*` | Still supported; `radix/drawer.md` still pulls unmaintained `vaul`. |
| **react-aria-components** | Apache-2.0 | 3rd `shadcn/ui` base since Jul 17, 2026 (`--base aria`) | Wrap interactive trees in `'use client'` for RSC. Different compound nesting (`DialogTrigger > Button + Dialog`). |
| **Bklit UI** (`bklit/bklit-ui`) | **MIT components · PROPRIETARY Studio** | `@bklit/*`, `npx @bklit/add`, `@bklit/ui@beta` (no TW), Expo RN beta (Skia + Reanimated); `d3-*` + `@types/d3-*` + `motion` | **`LICENSE-STUDIO.md` forbids copying, modifying, redistributing, or reselling `packages/studio` or hosted Studio.** Only chart/registry components are MIT. |
| **coss ui** (`cosscom/ui`) | **MIXED HISTORY — verify source repo!** | Standalone `cosscom/ui` is **MIT** (11.4k stars, `@coss/*`). `originui.com` redirects to `coss.com/ui`. Tailwind v4 + Base UI | **`cosscom/coss` (Cal.com platform monorepo, Oct 2026) is AGPL-3.0-only** (MIT only for `packages/sdk`, `mcp`, `cli`, `kloq`; fonts OFL-1.1). In legacy/forked `cosscom/coss` UI snapshots, `LICENSING.md` made ONLY `apps/ui/` and `apps/origin/` MIT — rest AGPLv3. **Never copy Cal.com app code.** |
| **Dice UI** (`sadmann7/diceui`) | MIT | `@diceui/*`, static JSON registry, Base UI default + Radix | Copy-in. Skip deprecated `@diceui/kbd` & `@diceui/direction-provider` (use `shadcn/ui` equivalents). |
| **Kibo UI** (`shadcnblocks/kibo`) | MIT | `@kibo-ui/*`, acquired by shadcnblocks Oct 2025 | **Activity warning:** `CHANGELOG.md` latest release is `v1.1.5` (Oct 29, 2025); external tracker notes last push slowing (~May 2026). Audit open issues against React 19 before vendoring heavy widgets. |
| **Tremor Raw** (`tremorlabs/tremor`) | Apache-2.0 | 35+ copy-in components; Radix UI + Tailwind CSS | Copy-in Tremor Raw rather than legacy `@tremor/react`. |
| **Cult UI** (`nolly-studio/cult-ui`) | MIT | `@cult-ui/*`, Tailwind v4 + Motion, 150+ free components | Site `/r/*.json` can 429; fallback: raw GitHub `nolly-studio/cult-ui/main/apps/www/public/r/<name>.json`. |
| **ReUI** (`keenthemes/reui`) | MIT free · **Paid Pro/Ultimate** | `@reui/*`, Base UI + Radix; 27 custom + 60 standard + 648 Pro blocks | Free items only unless licensed. Audit `scrollspy` and `frame` before shipping. |
| **Tailark** (`tailark/blocks`) | MIT OSS · **Paid tiers** | `@tailark-oss/*`, `oss-tailark.com/r/{name}` (Base UI default) & `/r/radix/{name}` | Paid tiers on `tailark.com`. Strip `tailwindcss-animate` and un-reduced-motion sliders on import. |
| **blocks.so** (`ephraimduncan/blocks`) | MIT | `@blocks-so/*`, `https://blocks.so/r/{name}.json` | Check base compatibility per block after installing with `--dry-run`. |
| **basecn** (`akash3444/basecn`) | MIT | `@basecn/*`, `https://basecn.dev/r/{name}.json`, Base UI | Core `shadcn/ui` now defaults to Base UI; use `@basecn` only for extra variants. |
| **assistant-ui** | MIT *(Cloud optional)* | `@assistant-ui/react`, `@assistant-ui/ai-sdk`, `ai` | **Do NOT install retired `@assistant-ui/react-ui` or `@assistant-ui/styles`.** |
| **TanStack Table v9** | MIT | `@tanstack/react-table` (`9.3.x`, stable Aug 4, 2026), React 18+, `alien-signals` store | Breaking rewrite from v8 (`useTable`, `tableFeatures`, `start`/`end` pinning). |
| **TanStack Virtual** | MIT | `@tanstack/react-virtual` (`3.15.x`), React 16.8–19 | Pair with TanStack Table for >500 rows. Internal `isScrollingResetDelay` defaults to `150ms`. |
| **Sonner** | MIT | `sonner` `v2.0.8` (Aug 9, 2026) | Fixes React Aria modal top-layer stacking (#699) + multiple `<Toaster />`. Still never show corner toasts for form errors or inside open modals. |
| **cmdk** | MIT | `cmdk` `v1.1.1` (repo moved `pacocoursey/cmdk` -> `dip/cmdk`, npm unchanged), React 18+ | Client-only; pass `open={false}` on SSR; unique `key`+`value` per `Command.Item`. |
| **React DayPicker** | MIT | `v10.0.3` (Dec 13, 2026); **preferred `@daypicker/react`** (`react-day-picker` v10 compat) | Non-Gregorian calendars moved to `@daypicker/persian|hijri|hebrew|buddhist|ethiopic`. |
| **NumberFlow** | MIT | `@number-flow/react` (`0.6.x`), React 18/19 | ShadowRoot per instance — avoid on hundreds of feed cards. Respects reduced motion by default. |
| **vaul** (`emilkowalski/vaul`) | MIT | **UNMAINTAINED** (README banner) | **Do not use for new work.** Migrate to Base UI `Drawer` or React Aria `Sheet`. |

---

## 2. Setup, CLI & De-Defaulting Tutorial

### 2.1 CLI Reference (`npx shadcn@latest` / `pnpm dlx shadcn@latest`)

| Command | Key Flags / Behavior |
|---|---|
| `init` (alias: `create`) | `-t, --template <next\|vite\|start\|react-router\|laravel\|astro>` · `-b, --base <base\|radix\|aria>` · `-p, --preset [name]` · `-d, --defaults` (`next` + `nova`) · `--rtl` / `--no-rtl` · `--pointer` / `--no-pointer` · `--monorepo` · `--reinstall` · `--css-variables` · `-f, --force` · `-c, --cwd` · `-n, --name` · `-y, --yes` |
| `add [components...]` | Names, URLs, `@namespace/item`, or `owner/repo/item` (GitHub registries — private repos use `gh auth login` or `GH_TOKEN`). Flags: `--dry-run`, `--diff [path]`, `--view [path]`, `-a, --all`, `-o, --overwrite`, `-p, --path`, `-y` |
| `apply [preset]` | Apply preset code to existing project; `--only theme` or `--only font` avoids reinstalling components |
| `preset <subcmd>` | `decode <code> --json` · `resolve` (alias: `info`) `--json` · `url <code>` · `open <code>` |
| `view <items...>` | Inspect registry JSON (files, deps) without installing |
| `search` (alias: `list`) | `search @bklit @diceui -q "chart" -l 100 -o 0` (names must start with `@`) |
| `docs <component>` | Print docs & API refs; `-b <base\|radix\|aria>`, `--json` |
| `info` | Inspect detected project setup, base, aliases (`--json`) |
| `build [registry]` | Compile `registry.json` -> `./public/r` (`-o, --output <path>`) |
| `migrate <name>` | `cn` (moves `clsx`+`tailwind-merge` -> `cn` pkg) · `icons` (`--from` `--to`) · `base-color` · `radix` · `rtl` (`-l` lists all) |

```bash
# Always preview before writing when adding from third-party registries
pnpm dlx shadcn@latest init -t next -b base --rtl
pnpm dlx shadcn@latest add @bklit/line-chart --dry-run
pnpm dlx shadcn@latest add @bklit/line-chart --diff
pnpm dlx shadcn@latest add acme/internal-toolkit/auth-kit  # uses `gh` auth or GH_TOKEN
```

### 2.2 `components.json` Schema (Tailwind v4)

```json
{
  "$schema": "https://ui.shadcn.com/schema.json",
  "style": "base-nova",
  "rsc": true,
  "tsx": true,
  "tailwind": {
    "config": "",
    "css": "app/globals.css",
    "baseColor": "stone",
    "cssVariables": true,
    "prefix": ""
  },
  "aliases": {
    "components": "@/components",
    "ui": "@/components/ui",
    "lib": "@/lib",
    "hooks": "@/hooks",
    "utils": "@/lib/utils"
  },
  "registries": {
    "@bklit": "https://bklit.com/r/{name}.json",
    "@diceui": "https://diceui.com/r/{name}.json",
    "@coss": "https://coss.com/ui/r/{name}.json",
    "@cult-ui": "https://www.cult-ui.com/r/{name}.json",
    "@blocks-so": "https://blocks.so/r/{name}.json",
    "@tailark-oss": "https://oss-tailark.com/r/{name}",
    "@private": {
      "url": "https://api.company.com/registry/{name}.json",
      "headers": { "Authorization": "Bearer ${REGISTRY_TOKEN}" }
    }
  }
}
```

- **Immutable after `init`:** `style` (`{base|radix|aria}-{vega|nova|maia|lyra|mira|luma|rhea|sera}`), `tailwind.baseColor` (`neutral|stone|zinc|mauve|olive|mist|taupe`), and `tailwind.cssVariables`.
- **Tailwind v4 rule:** leave `tailwind.config` as `""`. Set `rsc: true` for `"use client"` directives; `tsx: false` emits `.jsx`.
- **Gotcha (`cn` package, Sep 2026):** `shadcn init` installs `cn` (drop-in replacing `clsx` + `tailwind-merge`) and generates `export { cn } from "cn"` in `lib/utils.ts`. Run `shadcn migrate cn` on older repos.
- **Gotcha (`package.json#imports`):** `#components/*` requires `"moduleResolution": "bundler"` and `"resolvePackageJsonImports": true` in `tsconfig.json`. Target `"./src/components/*.tsx"` strips extensions; `"./src/components/*"` keeps `.tsx`.
- **Gotcha (`shadcn/tailwind.css`):** `init` adds `@import "shadcn/tailwind.css";` (provides `data-open:` variants & accordion animations). `eject` inlines it and drops the `shadcn` dep (irreversible).

### 2.3 De-Defaulted `globals.css` (Override Stock AI Tells Day One)

Stock `shadcn/ui` ships Inter/Geist, pure neutral/zinc greys, near-black `--primary`, oversized `--radius: 0.625rem`, low-contrast `--input: oklch(0.922 0 0)` (~1.2:1 — **fails WCAG SC 1.4.11**), and 2px Lucide icons. Override these in one edit before writing page #1.

```css
/* app/globals.css — Tailwind v4 + de-defaulted tokens */
@import "tailwindcss";
@import "tw-animate-css";        /* replaces deprecated tailwindcss-animate */
@import "shadcn/tailwind.css";

@custom-variant dark (&:is(.dark *));

@theme inline {
  --font-sans: var(--font-app-sans), system-ui, sans-serif;   /* bind IBM Plex Sans / Instrument Sans, NOT Inter/Geist */
  --font-mono: var(--font-app-mono), ui-monospace, monospace; /* bind JetBrains Mono / Berkeley Mono */

  --color-background: var(--background);
  --color-foreground: var(--foreground);
  --color-card: var(--card);
  --color-card-foreground: var(--card-foreground);
  --color-popover: var(--popover);
  --color-popover-foreground: var(--popover-foreground);
  --color-primary: var(--primary);
  --color-primary-foreground: var(--primary-foreground);
  --color-secondary: var(--secondary);
  --color-secondary-foreground: var(--secondary-foreground);
  --color-muted: var(--muted);
  --color-muted-foreground: var(--muted-foreground);
  --color-accent: var(--accent);
  --color-accent-foreground: var(--accent-foreground);
  --color-destructive: var(--destructive);
  --color-destructive-foreground: var(--destructive-foreground);
  --color-warning: var(--warning);
  --color-warning-foreground: var(--warning-foreground);
  --color-success: var(--success);
  --color-success-foreground: var(--success-foreground);
  --color-border: var(--border);
  --color-input: var(--input);
  --color-ring: var(--ring);
  --color-chart-1: var(--chart-1);
  --color-chart-2: var(--chart-2);
  --color-chart-3: var(--chart-3);
  --color-chart-4: var(--chart-4);
  --color-chart-5: var(--chart-5);
  --color-sidebar: var(--sidebar);
  --color-sidebar-foreground: var(--sidebar-foreground);
  --color-sidebar-primary: var(--sidebar-primary);
  --color-sidebar-primary-foreground: var(--sidebar-primary-foreground);
  --color-sidebar-accent: var(--sidebar-accent);
  --color-sidebar-accent-foreground: var(--sidebar-accent-foreground);
  --color-sidebar-border: var(--sidebar-border);
  --color-sidebar-ring: var(--sidebar-ring);

  --radius-sm: calc(var(--radius) * 0.6);
  --radius-md: calc(var(--radius) * 0.8);
  --radius-lg: var(--radius);
  --radius-xl: calc(var(--radius) * 1.4);
  --radius-2xl: calc(var(--radius) * 1.8);
}

/* Keep :root and .dark OUTSIDE @layer base for Tailwind v4 @theme inline */
:root {
  --radius: 0.375rem;                          /* tighter than stock 0.625rem (or use lyra style) */
  --background: oklch(0.985 0.004 80);         /* warm paper off-white, not pure #fff + zinc */
  --foreground: oklch(0.18 0.01 60);           /* ink, high contrast */
  --card: oklch(1 0 0);
  --card-foreground: oklch(0.18 0.01 60);
  --popover: oklch(1 0 0);
  --popover-foreground: oklch(0.18 0.01 60);
  --primary: oklch(0.42 0.10 198);             /* single restrained deep teal, NOT AI purple/indigo */
  --primary-foreground: oklch(0.985 0.004 80);
  --secondary: oklch(0.945 0.006 80);
  --secondary-foreground: oklch(0.22 0.01 60);
  --muted: oklch(0.945 0.006 80);
  --muted-foreground: oklch(0.46 0.012 65);    /* >= 4.5:1 on --background */
  --accent: oklch(0.935 0.009 80);
  --accent-foreground: oklch(0.18 0.01 60);
  --destructive: oklch(0.51 0.20 26);
  --destructive-foreground: oklch(0.99 0 0);
  --warning: oklch(0.84 0.15 84);
  --warning-foreground: oklch(0.26 0.07 46);
  --success: oklch(0.46 0.13 156);
  --success-foreground: oklch(0.99 0 0);
  --border: oklch(0.87 0.008 75);              /* hairline structural divider */
  --input: oklch(0.58 0.01 70);                /* SC 1.4.11 >= 3:1 control border vs --background! */
  --ring: oklch(0.42 0.10 198);
  --chart-1: oklch(0.48 0.11 198);             /* teal */
  --chart-2: oklch(0.58 0.14 55);              /* ochre */
  --chart-3: oklch(0.42 0.08 245);             /* slate blue */
  --chart-4: oklch(0.55 0.12 150);             /* sage */
  --chart-5: oklch(0.48 0.03 70);              /* warm taupe */
  --sidebar: oklch(0.968 0.005 80);
  --sidebar-foreground: oklch(0.18 0.01 60);
  --sidebar-primary: oklch(0.42 0.10 198);
  --sidebar-primary-foreground: oklch(0.985 0.004 80);
  --sidebar-accent: oklch(0.925 0.008 80);
  --sidebar-accent-foreground: oklch(0.18 0.01 60);
  --sidebar-border: oklch(0.87 0.008 75);
  --sidebar-ring: oklch(0.42 0.10 198);
}

.dark {
  --background: oklch(0.155 0.007 70);
  --foreground: oklch(0.94 0.005 80);
  --card: oklch(0.195 0.008 70);
  --card-foreground: oklch(0.94 0.005 80);
  --popover: oklch(0.21 0.008 70);
  --popover-foreground: oklch(0.94 0.005 80);
  --primary: oklch(0.68 0.11 195);
  --primary-foreground: oklch(0.14 0.02 200);
  --secondary: oklch(0.25 0.009 70);
  --secondary-foreground: oklch(0.94 0.005 80);
  --muted: oklch(0.25 0.009 70);
  --muted-foreground: oklch(0.70 0.008 75);
  --accent: oklch(0.27 0.01 70);
  --accent-foreground: oklch(0.94 0.005 80);
  --destructive: oklch(0.68 0.19 24);
  --destructive-foreground: oklch(0.15 0.02 24);
  --warning: oklch(0.43 0.11 48);
  --warning-foreground: oklch(0.97 0.02 90);
  --success: oklch(0.68 0.13 156);
  --success-foreground: oklch(0.14 0.02 156);
  --border: oklch(1 0 0 / 12%);
  --input: oklch(0.55 0.01 70);                /* >= 3:1 control border vs dark --background */
  --ring: oklch(0.68 0.11 195);
  --chart-1: oklch(0.68 0.11 195);
  --chart-2: oklch(0.74 0.14 68);
  --chart-3: oklch(0.68 0.10 245);
  --chart-4: oklch(0.70 0.12 150);
  --chart-5: oklch(0.68 0.02 75);
  --sidebar: oklch(0.175 0.008 70);
  --sidebar-foreground: oklch(0.94 0.005 80);
  --sidebar-primary: oklch(0.68 0.11 195);
  --sidebar-primary-foreground: oklch(0.14 0.02 200);
  --sidebar-accent: oklch(0.25 0.009 70);
  --sidebar-accent-foreground: oklch(0.94 0.005 80);
  --sidebar-border: oklch(1 0 0 / 12%);
  --sidebar-ring: oklch(0.68 0.11 195);
}

@layer base {
  body {
    position: relative; /* required by Base UI Drawer overlay on iOS Safari */
    @apply bg-background text-foreground antialiased;
  }
  button:not(:disabled),
  [role="button"]:not(:disabled) {
    cursor: pointer;    /* Tailwind v4 defaults buttons to cursor: default */
  }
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

**Icon de-defaulting:** If keeping Lucide, pass `strokeWidth={1.5}` globally or swap to `@tabler/icons-react` / Phosphor via `shadcn migrate icons`. Always mark leading/trailing button icons with `data-icon="inline-start"` or `data-icon="inline-end"` for correct spacing.

---

## 3. Primitive Base API Matrix (`base` vs `radix` vs `aria`)

Check `components.json#style` prefix (`base-*`, `radix-*`, `aria-*`) before writing a single JSX line.

| Surface / Concept | Base UI (`--base base`, default) | Radix UI (`--base radix`) | React Aria (`--base aria`) |
|---|---|---|---|
| **Pkg dependency** | `@base-ui/react` | `radix-ui` | `react-aria-components` |
| **Trigger polymorphism** | `render={<Button variant="outline" />}` *(children stay on Trigger)* | `asChild` wrapping `<Button>` | Direct `<Button>` child inside `<DialogTrigger>` |
| **Link styled as button** | **`<a href="/" className={buttonVariants({ variant: "outline" })} />`** *(NO `<Button render={<a />} nativeButton={false} />` — Base UI always forces `role="button"`!)* | `<Button asChild><Link href="/">Home</Link></Button>` | **`<a href="/" className={buttonVariants(...)} />`** *(NO `<Button>` — always forces `role="button"`!)* |
| **Non-button trigger** | `nativeButton={false}` on trigger ONLY if non-`<button>` (prefer real `<button>` to avoid extra tab stop) | `asChild` on semantic interactive child | Native RAC `PressResponder` target |
| **Dialog tree** | `Dialog > DialogTrigger + DialogContent > DialogHeader (DialogTitle, DialogDescription) + DialogFooter` | Same tree as Base UI (`asChild` on Trigger/Close) | **`DialogTrigger > Button + Dialog`** (no `DialogContent` wrapper!) |
| **Select API** | `items={[{label, value}]}` + `value`/`onValueChange` + `alignItemWithTrigger` on `SelectContent` | `value`/`defaultValue`/`onValueChange` + `position="item-aligned"\|"popper"` on `SelectContent` | `value`/`onChange` + `placeholder` + `isDisabled`/`isInvalid` + extra `SelectList`/`SelectPopover`/`SelectEmpty`/`SelectInput` |
| **Drawer primitive** | **`@base-ui/react` Drawer** (`swipeDirection="up\|right\|down\|left"`, `snapPoint`/`onSnapPointChange`, `disablePointerDismissal`, `showSwipeHandle`, `onOpenChangeComplete`, `initialFocus={false}`) | **Still `vaul`!** (`direction="top\|right\|bottom\|left"`, `dismissible={false}`) — avoid for new apps | **Uses `@base-ui/react` Drawer** in `aria/drawer.md`! Or use `aria/sheet.md` (RAC) |
| **Toast primitive** | Native `@base-ui/react` `toast` (`toast.add`, `toast.close`, `toast.promise`) OR `sonner` | `sonner` (`toast` component deprecated) | `sonner` (`v2.0.8` fixes RAC modal top layer) |
| **Tooltip setup** | Root `<TooltipProvider>` required (`delay = 0` caveat: `#13061` quick-click flash) | `<TooltipProvider>` | Built-in RAC focus/hover |
| **Open / invalid attrs** | `data-open` / `group-data-open/*` · `aria-invalid` · `data-swipe-direction` | `data-[state=open]` / `group-data-[state=open]/*` · `aria-invalid` | `isInvalid` / `isDisabled` · RAC state attrs |
| **Anchor width var** | `--anchor-width` (default on Base UI `DropdownMenuContent`) | `--radix-popper-anchor-width` / `--radix-dropdown-menu-trigger-width` | RAC `--trigger-width` |

**Verified late-2026 shadcn/ui Base UI gotchas (GitHub issues):**
- `shadcn-ui/ui#13233` (Dec 2026): Base UI `CalendarDayButton` drops `ref` when rendering `<Button>`, breaking arrow-key focus movement after clicking a day — patch `ref={ref}` onto `<Button>` after `add calendar`.
- `shadcn-ui/ui#11489`: Base UI `PaginationLink` nests `data-slot="pagination-link"` inside `<Button>` (`data-slot="button"`) causing SSR hydration mismatch — verify `data-slot` in generated `pagination.tsx`.
- `shadcn-ui/ui#9428`: `button.tsx` with `'use client'` prevents calling `buttonVariants()` in Server Components — extract `buttonVariants` to a non-client module if needed.
- `shadcn-ui/ui#11303`: Some Base UI wrappers type `React.ComponentProps<"input">` instead of `InputPrimitive.Props`, hiding `render`, `onValueChange`, and state-fn `className`/`style`.
- `shadcn-ui/ui#13061`: Base UI `TooltipProvider` defaults `delay = 0`, causing quick-click flash — pass an explicit hover delay (e.g. `delay={300}`) when supported.
- `mui/base-ui#4021` + `BlockNote#3324`: Never pass `<div onClick>` inside `PopoverTrigger` (creates double tab stop + wrong `aria-expanded` owner) and never pass `<a>` to `Button`.

---

## 4. Complete Core `shadcn/ui` Catalog (66 Index + `sonner`)

Install any item with `npx shadcn@latest add <slug>`. All examples target **Base UI** (`render={}`); swap for `asChild` on Radix.

### 4.1 Form & Input (19)

| Component (`slug`) | Key Exports / Props / Deps | Gotcha / `Not for X: use Y` |
|---|---|---|
| `button` | `Button`, `buttonVariants` · `variant`: `default\|outline\|ghost\|destructive\|secondary\|link` · `size`: `default\|xs\|sm\|lg\|icon\|icon-xs\|icon-sm\|icon-lg` | Add `data-icon="inline-start\|end"` on icons/spinners. **Not for links:** use `<a className={buttonVariants()}>`. |
| `button-group` | `ButtonGroup` + separators/text | Group related actions; keep one primary action per view. |
| `checkbox` | `Checkbox` · `indeterminate`, `checked`, `onCheckedChange` | Always pair with `<FieldLabel htmlFor>`. **Not for immediate toggles:** use `switch`. |
| `combobox` | `Combobox`, `ComboboxInput`, `ComboboxContent`, `ComboboxItem`, `ComboboxEmpty` (Base UI native) | Use when options >15 or async search. **Not for ≤4 options:** use `radio-group`. |
| `calendar` | `Calendar`, `CalendarDayButton` (`react-day-picker` / `@daypicker/react` + `date-fns`) | Detect `timeZone` in `useEffect` (not render) to prevent hydration mismatch. Patch `ref={ref}` (`#13233`). **Not for DOB:** use 3 numeric inputs. |
| `date-picker` | Composed `Popover` + `Calendar` + `Button` | Scheduling/ranges only; include explicit label and format string. |
| `field` | `Field` (`orientation`: `vertical\|horizontal\|responsive`, `data-invalid`), `FieldGroup` (`@container/field-group`), `FieldSet`, `FieldLegend` (`variant`: `legend\|label`), `FieldLabel`, `FieldTitle`, `FieldDescription`, `FieldContent`, `FieldSeparator`, `FieldError` (`errors`) | `Field` emits `role="group"`. Set BOTH `data-invalid` on `Field` and `aria-invalid` on input. `FieldLabel` wraps plain `<label>` (no `render`/`asChild`). |
| `input` | `Input` (`type`, `aria-invalid`) | Pair with `FieldLabel htmlFor`. Verify `--input` ≥3:1 border contrast. |
| `input-group` | `InputGroup`, `InputGroupInput`, `InputGroupTextarea`, `InputGroupAddon` (`align="block-end\|inline-start\|inline-end"`), `InputGroupText` | Use for prefix/suffix units, char counters (`tabular-nums`), or inline clear button. |
| `input-otp` | `InputOTP`, `InputOTPGroup`, `InputOTPSlot`, `InputOTPSeparator` (`input-otp`) | Support paste & `autoComplete="one-time-code"`. |
| `label` | `Label` (`htmlFor`) | Always visible; never placeholder-as-label. |
| `native-select` | Styled native `<select>` | Prefer over `select` for mobile ergonomics or simple <7-option lists with no rich rows. |
| `radio-group` | `RadioGroup`, `RadioGroupItem` | Best for **2–4** mutually exclusive options. |
| `select` | `Select` (`items`), `SelectTrigger`, `SelectValue`, `SelectContent` (`alignItemWithTrigger`), `SelectGroup`, `SelectLabel`, `SelectItem`, `SelectSeparator` | On Base UI pass `items` to `Select` so `SelectValue` resolves labels before open. **Not for >15 items:** use `combobox`. |
| `slider` | `Slider` | Pair with numeric output or input for exact entry (`tabular-nums`). |
| `switch` | `Switch` (`checked`, `onCheckedChange`) | Immediate binary setting only. **Not inside Save-gated forms where checkbox semantics fit:** use `checkbox`. |
| `textarea` | `Textarea` | Set explicit `rows` or `min-h-*`; avoid disabling resize if users paste long text unless autosizing. |
| `toggle` | `Toggle` (`pressed`, `onPressedChange`) | Single on/off toolbar button. **Not for persistent binary settings:** use `switch`. |
| `toggle-group` | `ToggleGroup`, `ToggleGroupItem` | Group of 2–5 formatting/mode toggles. **Not for page switching:** use `tabs`. |

### 4.2 Layout & Navigation (11)

| Component (`slug`) | Key Exports / Props / Deps | Gotcha / `Not for X: use Y` |
|---|---|---|
| `accordion` | `Accordion`, `AccordionItem`, `AccordionTrigger`, `AccordionContent` | Vertical FAQ/sections. **Not for sibling view switching:** use `tabs`. |
| `breadcrumb` | `Breadcrumb`, `BreadcrumbList`, `BreadcrumbItem`, `BreadcrumbLink`, `BreadcrumbPage`, `BreadcrumbSeparator` | Use `<BreadcrumbPage>` (not link) on current leaf item. |
| `collapsible` | `Collapsible`, `CollapsibleTrigger`, `CollapsibleContent` | Single expand/collapse block. On Base UI use `group-data-open/collapsible:`. |
| `direction` | `DirectionProvider` | RTL provider (`dir="rtl"`). Replaces deprecated `@diceui/direction-provider`. |
| `navigation-menu` | `NavigationMenu`, `NavigationMenuList`, `NavigationMenuItem`, `NavigationMenuTrigger`, `NavigationMenuContent`, `NavigationMenuLink` | Top-level site mega-menus only. **Not for app sidebars:** use `sidebar`. |
| `pagination` | `Pagination`, `PaginationContent`, `PaginationItem`, `PaginationLink`, `PaginationPrevious`, `PaginationNext`, `PaginationEllipsis` | Watch `#11489` hydration mismatch on Base UI `data-slot`. |
| `resizable` | `ResizablePanelGroup`, `ResizablePanel`, `ResizableHandle` (`react-resizable-panels`) | IDE/split-pane views; provide keyboard-accessible handle. |
| `scroll-area` | `ScrollArea`, `ScrollBar` | Only when custom thin scrollbars are required; prefer native `overflow-y-auto` on mobile. |
| `separator` | `Separator` (`orientation`) | Visual hairline (`--border`). Use sparingly inside `FieldSet`. |
| `sidebar` | `SidebarProvider` (`defaultOpen`, `open`, `onOpenChange`), `Sidebar` (`side`, `variant`, `collapsible`, `dir`), `SidebarHeader`, `SidebarContent`, `SidebarFooter`, `SidebarGroup`, `SidebarGroupLabel`, `SidebarGroupAction`, `SidebarGroupContent`, `SidebarMenu`, `SidebarMenuItem`, `SidebarMenuButton` (`isActive`, `tooltip`), `SidebarMenuAction`, `SidebarMenuBadge`, `SidebarMenuSub`, `SidebarMenuSubItem`, `SidebarMenuSubButton`, `SidebarMenuSkeleton`, `SidebarRail`, `SidebarInset`, `SidebarTrigger`, `useSidebar` | Always wrap app shell in `SidebarProvider` + `<main>` inside `SidebarInset` with `min-w-0`. On Base UI, `SidebarMenuSubButton render={<a href={...} />}` and `DropdownMenuContent` uses `--anchor-width` (ignore stale `--radix-dropdown-menu-trigger-width` snippets). |
| `tabs` | `Tabs`, `TabsList`, `TabsTrigger`, `TabsContent` | Equal-weight sibling views in same context. **Not for multi-step wizard:** use stepper/URL route. |

### 4.3 Overlays & Dialogs (11)

| Component (`slug`) | Key Exports / Props / Deps | Gotcha / `Not for X: use Y` |
|---|---|---|
| `alert-dialog` | `AlertDialog`, `AlertDialogTrigger`, `AlertDialogContent` (`size="sm"`), `AlertDialogHeader`, `AlertDialogMedia`, `AlertDialogTitle`, `AlertDialogDescription`, `AlertDialogFooter`, `AlertDialogCancel`, `AlertDialogAction` | Blocks Escape/outside dismiss for destructive/irreversible confirms. **Not for general forms:** use `dialog`. |
| `command` | `Command`, `CommandDialog`, `CommandInput`, `CommandList`, `CommandEmpty`, `CommandGroup`, `CommandItem`, `CommandSeparator`, `CommandShortcut` (`cmdk`) | Always keep visible nav fallback; `open={false}` on SSR. |
| `context-menu` | `ContextMenu`, `ContextMenuTrigger`, `ContextMenuContent`, `ContextMenuItem`, `ContextMenuGroup`, `ContextMenuSeparator` | Secondary shortcut only — never hide the sole action in right-click. |
| `dialog` | `Dialog`, `DialogTrigger`, `DialogContent` (`showCloseButton`), `DialogHeader`, `DialogTitle`, `DialogDescription`, `DialogFooter`, `DialogClose` | **Mandatory `DialogTitle`** (use `sr-only` if visually hidden). Wrap `<form>` around content cleanly; keep scroll region `max-h-[50vh] overflow-y-auto`. |
| `drawer` | `Drawer` (`swipeDirection`, `showSwipeHandle`, `modal`, `disablePointerDismissal`, `snapPoints`, `snapPoint`, `onSnapPointChange`, `onOpenChangeComplete`), `DrawerTrigger`, `DrawerContent` (`initialFocus`), `DrawerHeader`, `DrawerTitle`, `DrawerDescription`, `DrawerFooter`, `DrawerClose`, `DrawerPortal`, `DrawerOverlay`, `DrawerSwipeHandle` | **Base UI replaces `vaul`** (`body { position: relative; }`). Use `flex-1 overflow-y-auto`, **never `h-full`**. CSS vars: `--drawer-inset`, `--drawer-bleed-background`, `--drawer-overlay-min-opacity`. |
| `dropdown-menu` | `DropdownMenu`, `DropdownMenuTrigger`, `DropdownMenuContent`, `DropdownMenuGroup`, `DropdownMenuLabel`, `DropdownMenuItem`, `DropdownMenuCheckboxItem`, `DropdownMenuSeparator`, `DropdownMenuShortcut` | Action menus. **Not for form value selection:** use `select`. |
| `hover-card` | `HoverCard`, `HoverCardTrigger`, `HoverCardContent` | Non-essential sighted preview only (unreliable on touch/keyboard). |
| `menubar` | `Menubar`, `MenubarMenu`, `MenubarTrigger`, `MenubarContent`, `MenubarItem` | Desktop app top menu bars only (rare on web). |
| `popover` | `Popover`, `PopoverTrigger`, `PopoverContent` | Rich interactive non-modal popup. **Not for plain 1-line hints:** use `tooltip`. |
| `sheet` | `Sheet`, `SheetTrigger`, `SheetContent` (`side`: `top\|right\|bottom\|left`, `showCloseButton`), `SheetHeader`, `SheetTitle`, `SheetDescription`, `SheetFooter`, `SheetClose` | Side detail/filter/edit panels. Keep `dir={dir}` and flip `side` for RTL. |
| `tooltip` | `TooltipProvider`, `Tooltip`, `TooltipTrigger`, `TooltipContent` (`side`: `top\|right\|bottom\|left\|inline-start\|inline-end`) | Wrap app in `TooltipProvider` (set non-zero delay). Disabled button needs `TooltipTrigger render={<span className="inline-block w-fit" />}`. Never put essential instructions solely in tooltip. |

### 4.4 Feedback & Status (8)

| Component (`slug`) | Key Exports / Props / Deps | Gotcha / `Not for X: use Y` |
|---|---|---|
| `alert` | `Alert`, `AlertTitle`, `AlertDescription` | Inline persistent status/error callout. Use `role="alert"` for urgent errors, `role="status"` for passive updates. |
| `badge` | `Badge` (`variant`) | Short status tags (1–2 words). Never make decorative badges look clickable. |
| `empty` | `Empty` (+ header/media/title/desc/content subparts) | Actionable zero-data state — include clear cause + primary action. |
| `progress` | `Progress` (`value`) | Determinate progress bar (0–100%). Add accessible label (`aria-label`). |
| `skeleton` | `Skeleton` | Match final layout dimensions to prevent CLS; respects `prefers-reduced-motion`. |
| `spinner` | `Spinner` | Indeterminate brief wait; use `data-icon="inline-start"` inside `Button`. |
| `sonner` | `Toaster`, `toast` (`sonner` v2.0.8) | Transient non-modal confirmations only. **Never for form errors or while modal/sheet is open.** |
| `toast` | `Toaster`, `toast.add`, `toast.close`, `toast.promise` (`@base-ui/react`, Jul 2026) | Native Base UI toast (`type`: `success\|info\|warning\|error\|loading`, `actionProps`, `priority: "high"`). Same rule: never inside modals or for form errors. |

### 4.5 Display, Media & Agentic / Chat (18)

| Component (`slug`) | Key Exports / Props / Deps | Gotcha / `Not for X: use Y` |
|---|---|---|
| `aspect-ratio` | `AspectRatio` (`ratio`) | Media framing to stop CLS; modern CSS `aspect-video` often suffices. |
| `attachment` | `Attachment` *(added Jun 2026)* | File attachments on chat messages. |
| `avatar` | `Avatar`, `AvatarImage`, `AvatarFallback`, `AvatarBadge`, `AvatarGroup`, `AvatarGroupCount` | **Always include `AvatarFallback`** (initials) so broken/slow images don't collapse. |
| `bubble` | `Bubble` *(added Jun 2026)* | User-sent message bubble in chat threads. |
| `card` | `Card`, `CardHeader`, `CardTitle`, `CardDescription`, `CardContent`, `CardFooter` | Avoid nested card-in-card soup; keep flat borders over stacked shadows. |
| `carousel` | `Carousel` (`embla-carousel-react`) | User-driven slides only; never auto-advance without pause + reduced-motion stop. |
| `chart` | `ChartContainer`, `ChartTooltip`, `ChartTooltipContent`, `ChartLegend`, `ChartLegendContent`, `ChartConfig` (**Recharts v3**) | **Must set `min-h-[VALUE]` or `aspect-*` on `ChartContainer`**. Use `var(--chart-1)` (NOT `hsl(var(--chart-1))`). Remove `layout` from `<Bar>` if parent `<BarChart>` sets it. For 25+ chart types or Bollinger/Gantt/Sankey, prefer **Bklit UI**. |
| `code-block` | `CodeBlock` *(added Oct 2026)* | Code, terminal logs, diffs, highlighted/wrapped lines, small variant for `Trace`. |
| `data-table` | Guide composing `table` + **TanStack Table v9** (`useTable`, `tableFeatures`) | Register features explicitly; use `<table.FlexRender />`; add `tabular-nums` on numbers. |
| `item` | `Item` | Generic row/list item primitive for structured lists and menus. |
| `kbd` | `Kbd` | Inline keyboard shortcut badge. Replaces deprecated `@diceui/kbd`. |
| `marker` | `Marker` *(added Jun 2026)* | Notes and dividers between chat turns. |
| `message` | `Message` *(added Jun 2026)* | One chat turn with avatar, header, action footer. |
| `message-scroller` | `MessageScroller` (wraps `@shadcn/react/message-scroller`) | Anchors turns, auto-follows streaming, preserves history scroll position. |
| `questionnaire` | `Questionnaire` (wraps `@shadcn/react/questionnaire`) | Multi-step clarification prompts, onboarding, intake flows. |
| `table` | `Table`, `TableHeader`, `TableBody`, `TableFooter`, `TableRow`, `TableHead`, `TableCell`, `TableCaption` | Semantic HTML `<table>`. Wrap in `overflow-x-auto` container; add `tabular-nums` + `text-right` on numbers. |
| `trace` | `Trace` *(added Oct 2026)* | Collapsible agent steps (`running`, `error`, `pending`, nested lines, opens dialog/sheet). |
| `typography` | Prose utility class recipes | For streaming markdown / long-form docs, prefer **`shadcn/typeset`** (`@import "./typeset.css"` after Tailwind; classes `.typeset`, `.typeset-docs`, `.typeset-chat`, `.typeset-reading`, `.typeset-compact`, `.typeset-large`, `.typeset-scroll`, `.not-typeset`; vars `--typeset-font-body`, `--typeset-font-heading`, `--typeset-font-mono`, `--typeset-size`, `--typeset-leading`, `--typeset-flow`). |

**Exact core count:** 66 components on `https://ui.shadcn.com/docs/components` (verified Dec 2026) + `sonner` in `llms.txt` (`toast` replaced `sonner` on the `/docs/components` index; 19 + 11 + 11 + 8 + 18 = 67 rows).
**21 AI Elements patterns** (`https://ui.shadcn.com/docs/ai-elements`, Oct 2026): copy-in compositions built on `Trace`/`CodeBlock`/`Message` (`chain-of-thought`, `chat`, `checkpoint`, `confirmation`, `context`, `file-tree`, `inline-citation`, `message`, `model-selector`, `plan`, `prompt-input`, `queue`, `reasoning`, `sources`, `stack-trace`, `subagent`, `suggestion`, `task`, `terminal`, `test-results`, `tool`). Replaces deprecated AI SDK Elements (`elements.ai-sdk.dev`).

---

## 5. Extension Registries & Companion Libraries

### 5.1 Bklit UI (`bklit/bklit-ui`) — Animated Composable Charts

- **License split:** Chart & registry components are **MIT** (`LICENSE`). **`packages/studio` and hosted Studio are proprietary (`LICENSE-STUDIO.md`)** — never copy Studio source/assets.
- **Install:**
  - With shadcn/ui: `npx shadcn@latest add @bklit/line-chart` (auto-adds `@bklit`: `https://bklit.com/r/{name}.json`; `ui.bklit.com` redirects here).
  - Tailwind without shadcn/ui: `npx @bklit/add area-chart bar-chart` (`--list`, `--yes`).
  - Without Tailwind (beta): `npm install @bklit/ui@beta`. React Native (Expo beta): Skia + Reanimated (`https://bklit.com/docs/react-native`).
  - Deps copied/installed: `d3-shape`, `d3-scale`, `d3-array` + `@types/d3-*` + `motion`.
- **All 25 chart types (`@bklit/<slug>`):**
  - Time-series / Cartesian: `area-chart`, `bar-chart` (incl. `BarSquares`, `BarColumnTrack`, `BarLollipop`, stacked, horizontal, range bars, `showValue`), `box-plot-chart`, `candlestick-chart`, `composed-chart` (mix `SeriesBar`, `Line`, `Area`, `Scatter`, `Candlestick`, `ProfitLossLine`, `Band` on one axis), `gantt-chart`, `line-chart`, `live-line-chart`, `profit-loss-line`, `scatter-chart`, `waterfall-chart`
  - Part-to-whole / Radial / Hierarchy: `funnel-chart`, `gauge-chart`, `pie-chart` (donut/pie), `radar-chart`, `radial-chart` (24h clocks/arcs), `ring-chart`, `sunburst-chart`, `treemap-chart`, `violin-chart`
  - Spatial / Density / Flow / Inline: `choropleth-chart`, `globe-chart` (3D-to-flat morph), `heatmap-chart`, `sankey-chart`, `sparkline` (inline Line/Area/Bar; `explorer: false` by default so table rows don't gain tab stops!)
- **Effects (3):** `shader-reveal`, `particle-reveal`, `particle-line` *(avoid glowing WebGL effects on calm analytical dashboards unless explicitly requested!)*.
- **Utilities (20):** `legend`, `grid`, `background`, `patterns` (`PatternPreset`, `PatternTile`), `dither`, `reference-area`, `projection-line`, `band` (also ships `withBollingerBands`, `negativeFill` gap fills), `weekends`, `deadline`, `trend-line`, `markers`, `callout`, `tooltip` (`ChartTooltip`), `brush`, `axis` (`x-axis` / `y-axis`), `use-chart` (`useChart`), `custom-indicator`.
- **Tokens & theming:** `@bklit/chart-context` merges `--chart-1..5`, `--chart-positive`, `--chart-negative`, `--chart-background`, `--chart-foreground`, `--chart-label`, `--chart-grid`, `--chart-crosshair`, `--chart-tooltip-*` (linked to `--popover`!). Existing app `--chart-*` vars are preserved. Import type-safe refs via `chartCssVars` from `@/components/charts/chart-context` (also `heatmapCssVars`, `pieCssVars`, `radarCssVars`, `sankeyCssVars`, etc.).
- **Built-in Accessibility & Agents:** Enabled by default (`accessibility={{ label, summary, table: "hidden"|"toggle", explorer, names, formatValue, formatRow, maxRows: 100 }}`). Renders `<table>` in SSR HTML + keyboard arrow navigation. Set globally via `<ChartConfigProvider value={{ accessibility: { table: "toggle" } }}>`. Pass `accessibility={false}` if identical table is already visible on page.
- **Gotchas:**
  - Put `formatValue` and `rows` callbacks inside `"use client"` (functions cannot cross RSC boundary).
  - Declare row data as **`type`, not `interface`** (TS rejects `interface` against `Record<string, unknown>[]`).
  - Use noon UTC (`new Date("2026-01-01T12:00:00Z")`) so midnight UTC doesn't shift back a day in Americas timezones.
  - Never mutate `revealSignature` on data refresh — `yDomainTween` (default `true`) morphs smoothly.
  - `animationDuration` (default `1100`ms) auto-becomes `0` under `prefers-reduced-motion`.

### 5.2 Other shadcn/ui Extensions (Pick 1 Base + At Most 1–2 Specialists)

| Registry | Install & Namespace | Strengths / Unique Components | Warnings / Gotchas |
|---|---|---|---|
| **coss ui** (`cosscom/ui`) | New: `npx shadcn@latest init @coss/style`<br>Existing: `add @coss/ui` or `@coss/colors-neutral` | Base UI design system (Cal.com); ~53–57 primitives + 508–531 "particles" (examples): `Autocomplete`, `Checkbox Group`, `Fieldset`, `Form`, `Frame`, `Group`, `Menu`, `Meter`, `Number Field`, `OTP Field`, `Preview Card`, `Toolbar`, `useMediaQuery`, `useCopyToClipboard`, Chat UI. Re-exports `useRender`/`mergeProps`/`CSPProvider`/`DirectionProvider` at `@coss/ui/base-ui/*`. | **License:** copy from `cosscom/ui` (MIT) or `apps/ui`/`apps/origin` only — never `cosscom/coss` AGPLv3 app code! **Font trap:** Next.js starters emit `--font-geist-sans`, but coss expects `--font-sans` (`--font-heading` aliases it). Extra tokens required if copying manually: `--destructive-foreground`, `--info`, `--success`, `--warning` (+ `-foreground`). Legacy Origin UI is maintenance-only. |
| **Dice UI** (`sadmann7/diceui`) | `npx shadcn@latest add @diceui/<slug>` | MIT, Base UI (default) + Radix, static JSON registry. Active slugs: `action-bar`, `angle-slider`, `avatar-group`, `badge-overflow`, `banner`, `checkbox-group`, `circular-progress`, `color-picker`, `color-swatch`, `combobox`, `command-stack`, `compare-slider`, `cropper`, `data-grid` (editable spreadsheet), `data-table`, `editable`, `editor` (Tiptap), `faceted`, `file-upload`, `fps`, `gauge`, `kanban`, `key-value`, `listbox`, `marquee`, `mask-input`, `masonry`, `media-player`, `mention`, `phone-input`, `presentation`, `qr-code`, `query-builder`, `rating`, `relative-time-card`, `responsive-dialog`, `scroll-spy`, `scroller`, `segmented-input`, `selection-toolbar`, `shortcuts-dialog`, `sortable`, `speed-dial`, `stack`, `stat`, `status`, `stepper`, `swap`, `tags-input`, `tail-view`, `time-picker`, `timeline`, `tour`, `client-only`, `hitbox`, `pending`, `portal`, `presence`, `skip-nav`, `visually-hidden`, `visually-hidden-input`. | **Deprecated:** `kbd` (use shadcn `kbd`), `direction-provider` (use shadcn `direction`). |
| **Kibo UI** (`shadcnblocks/kibo`) | `npx shadcn@latest add @kibo-ui/<slug>` (or `npx kibo-ui add`) | MIT, 41 composite widgets inheriting shadcn CSS vars; best for `snippet`, RSC `code-block`, `kanban`. | Slowing maintenance (`v1.1.5` Oct 29, 2025; last push ~May 2026). Heavy deps (`shiki`, `dnd-kit`, `tiptap` v3, Sandpack, `jotai`) — audit bundle size and React 19 issues; skip heavy `editor`/`sandbox` unless strictly needed. |
| **Tremor Raw** (`tremorlabs/tremor`) | Copy-paste from site (Apache-2.0, not in CLI directory) | 35+ dashboard/KPI/chart components on Radix UI + Tailwind. | Prefer Tremor Raw copy-in over `@tremor/react`. Keep KPI cards flat (drop decorative sparklines). |
| **Cult UI** (`nolly-studio/cult-ui`) | `npx shadcn@latest add @cult-ui/<slug>` | MIT, 150+ Tailwind v4 + Motion pieces (`shift-card`, `dynamic-island`, `folded-card`, `kanban`, `analytics-chart`, AI SDK agent patterns). | Pick **1** focal piece per view (not 5 animated gimmicks). If `cult-ui.com/r/*.json` returns 429, pull raw GitHub JSON. |
| **ReUI** (`keenthemes/reui`) | `npx shadcn@latest add @reui/<slug>` (e.g. `data-grid`, `c-filters-5`) | Dual Base UI + Radix. 27 custom MIT components: `Alert`, `Autocomplete`, `Badge`, `Cascader`, `Code Block`, `Color Picker`, `Data Grid`, `Date Selector`, `Emoji Picker`, `Event Calendar`, `File Type`, `Filters`, `Frame`, `Gantt`, `Icon Stack`, `Icon Tile`, `Kanban`, `Number Field`, `Phone Input`, `Rating`, `Scrollspy`, `Signature Pad`, `Sortable`, `Stepper`, `Time Picker`, `Timeline`, `Tree`. | Free MIT only; Pro/Ultimate blocks (648) require license. Test `scrollspy` and `frame` before shipping. |
| **Tailark** (`tailark/blocks`) | `npx shadcn@latest add @tailark-oss/dusk-hero-section-one` | MIT marketing sections (`oss-tailark.com/r/{name}` Base UI default; `/r/radix/{name}` Radix). | Paid tiers separate on `tailark.com`. Remove `tailwindcss-animate`, multi-layer backdrop blurs, and ungated infinite marquees. |
| **blocks.so** (`ephraimduncan/blocks`) | `npx shadcn@latest add @blocks-so/login-01` (`dialog-01`, `sidebar-01`) | MIT plain app/auth blocks (`https://blocks.so/r/{name}.json`). | Run `--dry-run` to confirm primitive base matches your `components.json`. |
| **basecn** (`akash3444/basecn`) | `npx shadcn@latest add @basecn/<slug>` (`https://basecn.dev/r/{name}.json`) | MIT shadcn components with extra Base UI variants. | Redundant for default Base UI shadcn projects unless you need its extra variants. |
| **assistant-ui** (`assistant-ui/assistant-ui`) | `npm i @assistant-ui/react @assistant-ui/ai-sdk ai` | MIT AI chat primitives: `AssistantRuntimeProvider`, `useChatRuntime`, `useLangGraphRuntime`, `useDataStreamRuntime`, `ThreadPrimitive`, `ComposerPrimitive`, `MessagePrimitive`, `ActionBarPrimitive`, `BranchPickerPrimitive`. | **Do NOT install retired `@assistant-ui/react-ui` or `@assistant-ui/styles`.** Optional Assistant Cloud is paid/managed. |

### 5.3 React Companion Primitives

- **TanStack Table v9 (`@tanstack/react-table`, MIT, `9.3.x`, stable Aug 4, 2026):**
  - Headless; **every feature is opt-in & tree-shaken** via `tableFeatures({ ... })`. `useReactTable` -> **`useTable`**.
  - State backed by TanStack Store + **`alien-signals`**: read `table.state` (accepts selector as 2nd arg to `useTable`), subscribe locally via `<table.Subscribe>` or `table.atoms.*`.
  - Features: `columnFacetingFeature`, `columnFilteringFeature`, `columnGroupingFeature`, `columnOrderingFeature`, `columnPinningFeature` (**`start`/`end`, no `left`/`right` alias!**), `columnResizingFeature` (split from `columnSizingFeature`), `columnSizingFeature`, `columnVisibilityFeature`, `globalFilteringFeature`, `rowAggregationFeature` (split from grouping), `rowExpandingFeature`, `rowPaginationFeature`, `rowPinningFeature`, `rowSelectionFeature` (supports Shift range), `rowSortingFeature`.
  - Row model slots: `filteredRowModel: createFilteredRowModel()`, `sortedRowModel: createSortedRowModel()`, `paginatedRowModel: createPaginatedRowModel()`, `expandedRowModel`, `groupedRowModel`, `facetedRowModel`, `facetedMinMaxValues`, `facetedUniqueValues`. Core row model is automatic.
  - Register `filterFns` (e.g. `filterFn_includesString`) and `sortFns` (e.g. `sortFn_alphanumeric`, `sortFn_text`) or they are tree-shaken out. Use `createColumnHelper<typeof features, T>()` + `<table.FlexRender header={h} />` / `cell={c}`.
- **TanStack Virtual (`@tanstack/react-virtual`, MIT, `3.15.x`):**
  - `useVirtualizer({ count, getScrollElement, estimateSize, overscan })`. Only render visible ~30 rows on tables >500 rows. Note internal `isScrollingResetDelay` defaults to `150`ms.
- **Sonner (`sonner`, MIT, `v2.0.8`, Aug 9, 2026):**
  - Supports multiple scoped `<Toaster />` instances (`v2.0.7+`), custom ARIA labels, React Aria modal top-layer fix (#699). **Rule:** keep toasts for transient background confirmations ONLY — never for form errors or while a modal/drawer/sheet is open.
- **cmdk (`cmdk`, MIT, `v1.1.1`, repo `dip/cmdk`):**
  - Exports `Command`, `Command.Dialog`, `Command.Input`, `Command.List`, `Command.Item`, `Command.Group`, `Command.Separator`, `Command.Empty`, `Command.Loading`, `useCommandState`. Client-only; pass `open={false}` on SSR; unique `key` + `value` on every `Command.Item`; never rely on `Cmd+K` without visible nav fallback.
- **React DayPicker (`v10.0.3`, MIT, Dec 13, 2026):**
  - **Preferred package: `@daypicker/react`** (`import "@daypicker/react/style.css";`). `react-day-picker` v10 stays as compat alias (do NOT install unscoped `daypicker` — unrelated package!). Non-Gregorian add-ons: `@daypicker/persian`, `@daypicker/hijri`, `@daypicker/hebrew`, `@daypicker/buddhist`, `@daypicker/ethiopic`. Uses `date-fns` subpath imports; v10.0.3 fixes SSR `useLayoutEffect` and DST `@date-fns/tz`.
- **NumberFlow (`@number-flow/react`, MIT, `0.6.x`):**
  - Props: `value`, `format` (`Intl.NumberFormatOptions`), `locales`, `prefix`/`suffix`, `trend` (`+1|0|-1`), `digits`, `transformTiming`/`spinTiming`/`opacityTiming`, `plugins={[continuous]}`, `isolate`, `animated`, `willChange`, `respectMotionPreference` (**keep default `true`**!), `nonce` + `import { styles } from "@number-flow/react"` for strict CSP. Always add `tabular-nums`. Spawns a custom element + ShadowRoot per instance — reserve for KPI headers, not dense table cells or 200 feed cards.
- **`vaul` (MIT — UNMAINTAINED):**
  - Migration table -> Base UI `Drawer` (`@base-ui/react`): `direction="bottom"|"top"` -> `swipeDirection="down"|"up"` · `asChild` -> `render={...}` · `activeSnapPoint`/`setActiveSnapPoint` -> `snapPoint`/`onSnapPointChange` · `snapToSequentialPoint` -> `snapToSequentialPoints` · `onAnimationEnd` -> `onOpenChangeComplete` · `onOpenAutoFocus` -> `initialFocus={false}` · `dismissible={false}` -> `disablePointerDismissal` · `data-vaul-drawer-direction` -> `data-swipe-direction`. `handleOnly`/`repositionInputs`/`shouldScaleBackground` have no 1:1 replacement.

---

## 6. Three Complete Working Tutorials

### Tutorial 1: Validated Form (`Field` + RHF + Zod, Enabled Submit, Inline Errors)

*Laws applied:* visible `<FieldLabel htmlFor>`, enabled Submit (never mysteriously disabled), inline `<FieldError>` + `aria-invalid` + `data-invalid`, `tabular-nums` counter, `role="status"` inline confirmation (**no corner toast**), `flex gap-2` (no `space-y-*`).

```tsx
"use client"

import * as React from "react"
import { zodResolver } from "@hookform/resolvers/zod"
import { Controller, useForm } from "react-hook-form"
import * as z from "zod"

import { Alert, AlertDescription } from "@/components/ui/alert"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardFooter, CardHeader, CardTitle } from "@/components/ui/card"
import { Field, FieldDescription, FieldError, FieldGroup, FieldLabel, FieldLegend, FieldSet } from "@/components/ui/field"
import { Input } from "@/components/ui/input"
import { InputGroup, InputGroupAddon, InputGroupText, InputGroupTextarea } from "@/components/ui/input-group"
import { Select, SelectContent, SelectGroup, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"

const severityItems = [
  { label: "Select severity", value: "" },
  { label: "Low — cosmetic or workaround exists", value: "low" },
  { label: "Medium — degraded workflow", value: "medium" },
  { label: "High — blocked or data risk", value: "high" },
]

const issueSchema = z.object({
  title: z.string().trim().min(5, "Enter at least 5 characters.").max(64, "Keep under 64 characters."),
  severity: z.enum(["low", "medium", "high"], { message: "Choose a severity level." }),
  details: z.string().trim().min(20, "Describe steps to reproduce (at least 20 characters).").max(400),
})
type IssueValues = z.infer<typeof issueSchema>

export function IssueReportForm() {
  const [submittedId, setSubmittedId] = React.useState<string | null>(null)
  const form = useForm<IssueValues>({
    resolver: zodResolver(issueSchema),
    mode: "onSubmit",           // validate on submit so fields aren't noisy before typing
    reValidateMode: "onChange", // clear error as user fixes it
    shouldFocusError: true,     // focus first invalid control on submit
    defaultValues: { title: "", severity: undefined, details: "" },
  })

  function onSubmit(values: IssueValues) {
    setSubmittedId(`ISS-${values.severity.slice(0, 1).toUpperCase()}-1042`)
    form.reset()
  }

  return (
    <Card className="w-full max-w-lg border-border">
      <CardHeader><CardTitle>Report issue</CardTitle></CardHeader>
      <CardContent>
        {submittedId && (
          <Alert role="status" className="mb-4">
            <AlertDescription>Logged as <span className="font-mono tabular-nums">{submittedId}</span>.</AlertDescription>
          </Alert>
        )}
        {/* noValidate lets inline <FieldError> own messages; Submit stays enabled */}
        <form id="issue-report-form" noValidate onSubmit={form.handleSubmit(onSubmit)}>
          <FieldSet>
            <FieldLegend>Incident details</FieldLegend>
            <FieldGroup>
              <Controller name="title" control={form.control} render={({ field, fieldState }) => (
                <Field data-invalid={fieldState.invalid}>
                  <FieldLabel htmlFor="issue-title">Summary</FieldLabel>
                  <Input {...field} id="issue-title" aria-invalid={fieldState.invalid}
                    aria-describedby={fieldState.invalid ? "issue-title-err" : undefined} autoComplete="off" className="border-input" />
                  {fieldState.invalid && <FieldError id="issue-title-err" errors={[fieldState.error]} />}
                </Field>
              )} />
              <Controller name="severity" control={form.control} render={({ field, fieldState }) => (
                <Field data-invalid={fieldState.invalid}>
                  <FieldLabel htmlFor="issue-severity">Severity</FieldLabel>
                  {/* Base UI Select needs `items` so closed trigger displays label. For <7 plain options, NativeSelect is lighter. */}
                  <Select items={severityItems} value={field.value ?? ""} onValueChange={(v) => field.onChange(v || undefined)}>
                    <SelectTrigger id="issue-severity" aria-invalid={fieldState.invalid} className="w-full border-input">
                      <SelectValue />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectGroup>
                        {severityItems.slice(1).map((item) => (
                          <SelectItem key={item.value} value={item.value}>{item.label}</SelectItem>
                        ))}
                      </SelectGroup>
                    </SelectContent>
                  </Select>
                  {fieldState.invalid && <FieldError errors={[fieldState.error]} />}
                </Field>
              )} />
              <Controller name="details" control={form.control} render={({ field, fieldState }) => (
                <Field data-invalid={fieldState.invalid}>
                  <FieldLabel htmlFor="issue-details">Reproduction steps</FieldLabel>
                  <InputGroup className="border-input">
                    <InputGroupTextarea {...field} id="issue-details" rows={5} maxLength={400}
                      aria-invalid={fieldState.invalid} className="min-h-24 resize-y" />
                    <InputGroupAddon align="block-end">
                      <InputGroupText className="tabular-nums">{field.value.length}/400</InputGroupText>
                    </InputGroupAddon>
                  </InputGroup>
                  <FieldDescription>Include expected vs actual output.</FieldDescription>
                  {fieldState.invalid && <FieldError errors={[fieldState.error]} />}
                </Field>
              )} />
            </FieldGroup>
          </FieldSet>
        </form>
      </CardContent>
      <CardFooter className="flex justify-end gap-2">
        <Button type="button" variant="outline" onClick={() => { setSubmittedId(null); form.reset() }}>Reset</Button>
        {/* Always enabled so users can trigger inline errors and focus the first issue */}
        <Button type="submit" form="issue-report-form">Submit report</Button>
      </CardFooter>
    </Card>
  )
}
```

### Tutorial 2: App Shell + `Sidebar` + **TanStack Table v9**

*Laws applied:* Base UI `render={}` (never `asChild`), `SidebarProvider` + `SidebarInset` + `min-w-0`, TanStack Table v9 `tableFeatures()` + `useTable()` + `<table.FlexRender />`, explicit `<Label htmlFor>` on filter input, `tabular-nums` on amounts/counts, `flex gap-2` (no `space-x-*`), `strokeWidth={1.5}` icons, `aria-label` on icon-only controls.

```tsx
"use client"

import * as React from "react"
import {
  columnFilteringFeature, columnVisibilityFeature, createColumnHelper,
  createFilteredRowModel, createPaginatedRowModel, createSortedRowModel,
  filterFn_includesString, rowPaginationFeature, rowSelectionFeature, rowSortingFeature,
  sortFn_alphanumeric, sortFn_text, tableFeatures, useTable,
  type ColumnFiltersState, type ColumnVisibilityState, type SortingState,
} from "@tanstack/react-table"
import { ArrowUpDown, FileText, MoreHorizontal, Receipt, Settings } from "lucide-react"

import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { Checkbox } from "@/components/ui/checkbox"
import { DropdownMenu, DropdownMenuCheckboxItem, DropdownMenuContent, DropdownMenuGroup, DropdownMenuItem, DropdownMenuLabel, DropdownMenuTrigger } from "@/components/ui/dropdown-menu"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Separator } from "@/components/ui/separator"
import { Sidebar, SidebarContent, SidebarGroup, SidebarGroupContent, SidebarGroupLabel, SidebarHeader, SidebarInset, SidebarMenu, SidebarMenuButton, SidebarMenuItem, SidebarProvider, SidebarRail, SidebarTrigger } from "@/components/ui/sidebar"
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table"

// v9: unregistered features/fns are tree-shaken out
const features = tableFeatures({
  columnFilteringFeature,
  columnVisibilityFeature,
  rowPaginationFeature,
  rowSelectionFeature,
  rowSortingFeature,
  filteredRowModel: createFilteredRowModel(),
  paginatedRowModel: createPaginatedRowModel(),
  sortedRowModel: createSortedRowModel(),
  filterFns: { includesString: filterFn_includesString },
  sortFns: { alphanumeric: sortFn_alphanumeric, text: sortFn_text },
})

export type Invoice = {
  id: string
  customer: string
  status: "paid" | "pending" | "overdue"
  amount: number
}

const INVOICES: Invoice[] = [
  { id: "INV-2041", customer: "billing@northwind.example", status: "paid", amount: 1240.0 },
  { id: "INV-2042", customer: "ap@kestrel.example", status: "pending", amount: 860.5 },
  { id: "INV-2043", customer: "finance@harbor.example", status: "overdue", amount: 4210.0 },
]

const currency = new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" })
const columnHelper = createColumnHelper<typeof features, Invoice>()

const columns = columnHelper.columns([
  columnHelper.display({
    id: "select",
    header: ({ table }) => (
      <Checkbox
        checked={table.getIsAllPageRowsSelected()}
        indeterminate={table.getIsSomePageRowsSelected() && !table.getIsAllPageRowsSelected()}
        onCheckedChange={(v) => table.toggleAllPageRowsSelected(!!v)}
        aria-label="Select all invoices"
      />
    ),
    cell: ({ row }) => (
      <Checkbox
        checked={row.getIsSelected()}
        onCheckedChange={(v) => row.toggleSelected(!!v)}
        aria-label={`Select ${row.original.id}`}
      />
    ),
    enableSorting: false,
    enableHiding: false,
  }),
  columnHelper.accessor("id", {
    header: "Invoice",
    cell: ({ row }) => <span className="font-mono text-xs tabular-nums">{row.original.id}</span>,
  }),
  columnHelper.accessor("customer", {
    header: ({ column }) => (
      <Button
        variant="ghost"
        size="sm"
        onClick={() => column.toggleSorting(column.getIsSorted() === "asc")}
      >
        Customer
        <ArrowUpDown data-icon="inline-end" strokeWidth={1.5} />
      </Button>
    ),
    cell: ({ row }) => <span className="lowercase">{row.original.customer}</span>,
  }),
  columnHelper.accessor("status", {
    header: "Status",
    cell: ({ row }) => (
      <Badge variant={row.original.status === "overdue" ? "destructive" : "secondary"}>
        {row.original.status}
      </Badge>
    ),
  }),
  columnHelper.accessor("amount", {
    header: () => <div className="text-right">Amount</div>,
    cell: ({ row }) => (
      <div className="text-right font-medium tabular-nums">
        {currency.format(row.original.amount)}
      </div>
    ),
  }),
  columnHelper.display({
    id: "actions",
    enableHiding: false,
    cell: ({ row }) => (
      <DropdownMenu>
        <DropdownMenuTrigger
          render={<Button variant="ghost" size="icon-xs" aria-label={`Actions for ${row.original.id}`} />}
        >
          <MoreHorizontal strokeWidth={1.5} />
        </DropdownMenuTrigger>
        <DropdownMenuContent align="end" className="w-40">
          <DropdownMenuGroup>
            <DropdownMenuLabel>Invoice</DropdownMenuLabel>
            <DropdownMenuItem onClick={() => navigator.clipboard.writeText(row.original.id)}>
              Copy ID
            </DropdownMenuItem>
          </DropdownMenuGroup>
        </DropdownMenuContent>
      </DropdownMenu>
    ),
  }),
])

const nav = [
  { title: "Invoices", href: "/invoices", icon: Receipt, active: true },
  { title: "Reports", href: "/reports", icon: FileText, active: false },
  { title: "Settings", href: "/settings", icon: Settings, active: false },
]

export function BillingShell() {
  const [sorting, setSorting] = React.useState<SortingState>([])
  const [columnFilters, setColumnFilters] = React.useState<ColumnFiltersState>([])
  const [columnVisibility, setColumnVisibility] = React.useState<ColumnVisibilityState>({})
  const [rowSelection, setRowSelection] = React.useState({})

  const table = useTable({
    features,
    data: INVOICES,
    columns,
    onSortingChange: setSorting,
    onColumnFiltersChange: setColumnFilters,
    onColumnVisibilityChange: setColumnVisibility,
    onRowSelectionChange: setRowSelection,
    state: { sorting, columnFilters, columnVisibility, rowSelection },
  })

  return (
    <SidebarProvider>
      <Sidebar collapsible="icon">
        <SidebarHeader className="px-4 py-3 font-semibold tracking-tight">Ledger</SidebarHeader>
        <SidebarContent>
          <SidebarGroup>
            <SidebarGroupLabel>Billing</SidebarGroupLabel>
            <SidebarGroupContent>
              <SidebarMenu>
                {nav.map((item) => (
                  <SidebarMenuItem key={item.href}>
                    <SidebarMenuButton isActive={item.active} tooltip={item.title} render={<a href={item.href} />}>
                      <item.icon strokeWidth={1.5} />
                      <span>{item.title}</span>
                    </SidebarMenuButton>
                  </SidebarMenuItem>
                ))}
              </SidebarMenu>
            </SidebarGroupContent>
          </SidebarGroup>
        </SidebarContent>
        <SidebarRail />
      </Sidebar>

      <SidebarInset className="min-w-0">
        <header className="flex h-12 items-center gap-3 border-b border-border px-4">
          <SidebarTrigger aria-label="Toggle navigation" />
          <Separator orientation="vertical" className="h-5" />
          <h1 className="text-sm font-semibold">Invoices</h1>
        </header>

        <main className="flex flex-col gap-4 p-6">
          <div className="flex flex-wrap items-end justify-between gap-3">
            <div className="flex flex-col gap-1.5">
              <Label htmlFor="invoice-filter">Filter customer</Label>
              <Input id="invoice-filter" className="w-64 border-input" autoComplete="off"
                value={(table.getColumn("customer")?.getFilterValue() as string) ?? ""}
                onChange={(e) => table.getColumn("customer")?.setFilterValue(e.target.value)} />
            </div>

            <DropdownMenu>
              <DropdownMenuTrigger render={<Button variant="outline" size="sm" />}>Columns</DropdownMenuTrigger>
              <DropdownMenuContent align="end" className="w-40">
                <DropdownMenuGroup>
                  {table.getAllColumns().filter((col) => col.getCanHide()).map((col) => (
                    <DropdownMenuCheckboxItem key={col.id} className="capitalize"
                      checked={col.getIsVisible()} onCheckedChange={(v) => col.toggleVisibility(!!v)}>
                      {col.id}
                    </DropdownMenuCheckboxItem>
                  ))}
                </DropdownMenuGroup>
              </DropdownMenuContent>
            </DropdownMenu>
          </div>

          <div className="overflow-x-auto rounded-md border border-border">
            <Table>
              <TableHeader>
                {table.getHeaderGroups().map((hg) => (
                  <TableRow key={hg.id}>
                    {hg.headers.map((h) => (
                      <TableHead key={h.id}>{h.isPlaceholder ? null : <table.FlexRender header={h} />}</TableHead>
                    ))}
                  </TableRow>
                ))}
              </TableHeader>
              <TableBody>
                {table.getRowModel().rows.length ? table.getRowModel().rows.map((row) => (
                  <TableRow key={row.id} data-state={row.getIsSelected() && "selected"}>
                    {row.getVisibleCells().map((cell) => (
                      <TableCell key={cell.id}><table.FlexRender cell={cell} /></TableCell>
                    ))}
                  </TableRow>
                )) : (
                  <TableRow>
                    <TableCell colSpan={columns.length} className="h-24 text-center text-muted-foreground">No matching invoices.</TableCell>
                  </TableRow>
                )}
              </TableBody>
            </Table>
          </div>

          <div className="flex items-center justify-between gap-2">
            <p className="text-sm text-muted-foreground tabular-nums">
              {table.getFilteredSelectedRowModel().rows.length} of {table.getFilteredRowModel().rows.length} selected
            </p>
            <div className="flex gap-2">
              <Button variant="outline" size="sm" onClick={() => table.previousPage()} disabled={!table.getCanPreviousPage()}>Previous</Button>
              <Button variant="outline" size="sm" onClick={() => table.nextPage()} disabled={!table.getCanNextPage()}>Next</Button>
            </div>
          </div>
        </main>
      </SidebarInset>
    </SidebarProvider>
  )
}
```

*(For >500 rows, replace pagination with `@tanstack/react-virtual`'s `useVirtualizer` inside a fixed-height scroll container; for column pinning use `start`/`end`, never `left`/`right`.)*

### Tutorial 3: Bklit UI Composable Chart (`LineChart` + `Band`) + `Sheet` / `AlertDialog` Flow

*Install:* `npx shadcn@latest add @bklit/line-chart @bklit/y-axis @bklit/tooltip sheet alert-dialog alert button`

*Laws applied:* `"use client"` boundary (formatters stay client-side), `type` (not `interface`) for data rows, noon UTC dates, `accessibility={{ table: "toggle" }}` + plain HTML `tabular-nums` summary figure, `prefers-reduced-motion` handled by Bklit (`animationDuration` auto-zero), **inline error inside `AlertDialog` (zero corner toast while modal/sheet is open!)**.

```tsx
"use client"

import * as React from "react"
import { Band } from "@/components/charts/band"
import { Grid } from "@/components/charts/grid"
import { Line, LineChart } from "@/components/charts/line-chart"
import { ChartTooltip } from "@/components/charts/tooltip"
import { XAxis } from "@/components/charts/x-axis"
import { YAxis } from "@/components/charts/y-axis"
import { Alert, AlertDescription } from "@/components/ui/alert"
import { AlertDialog, AlertDialogCancel, AlertDialogContent, AlertDialogDescription, AlertDialogFooter, AlertDialogHeader, AlertDialogTitle, AlertDialogTrigger } from "@/components/ui/alert-dialog"
import { Button } from "@/components/ui/button"
import { Sheet, SheetClose, SheetContent, SheetDescription, SheetFooter, SheetHeader, SheetTitle, SheetTrigger } from "@/components/ui/sheet"

// Use `type`, NOT `interface` — Bklit data expects Record<string, unknown>[]
export type LatencyPoint = { date: Date; p50: number; p95: number; p10: number }

const SAMPLE_DATA: LatencyPoint[] = [
  { date: new Date("2026-12-01T12:00:00Z"), p10: 42, p50: 68, p95: 138 },
  { date: new Date("2026-12-02T12:00:00Z"), p10: 40, p50: 64, p95: 129 },
  { date: new Date("2026-12-03T12:00:00Z"), p10: 45, p50: 71, p95: 152 },
  { date: new Date("2026-12-04T12:00:00Z"), p10: 43, p50: 66, p95: 141 },
]

export function LatencyMonitor({ data = SAMPLE_DATA }: { data?: LatencyPoint[] }) {
  const [confirmOpen, setConfirmOpen] = React.useState(false)
  const [resetError, setResetError] = React.useState<string | null>(null)
  const [resetting, setResetting] = React.useState(false)
  const [statusMessage, setStatusMessage] = React.useState<string | null>(null)
  const latest = data[data.length - 1]

  async function handleResetBaseline() {
    setResetError(null)
    setResetting(true)
    try {
      // Replace with real API call; reject triggers inline modal error, NO corner toast
      await new Promise<void>((resolve) => window.setTimeout(resolve, 250))
      setConfirmOpen(false)
      setStatusMessage("Baseline reset for next 30-day window.")
    } catch {
      setResetError("Could not reset baseline. Check connection and retry.")
    } finally {
      setResetting(false)
    }
  }

  return (
    <section className="flex flex-col gap-4 rounded-lg border border-border bg-card p-5">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div className="flex flex-col gap-1">
          <h2 className="text-sm font-medium text-muted-foreground">API latency (p10–p95)</h2>
          {/* Primary metric in HTML text paints before SVG measurement */}
          <p className="text-2xl font-semibold tabular-nums">{latest ? `${latest.p50} ms` : "—"}</p>
        </div>

        <Sheet>
          <SheetTrigger render={<Button variant="outline" size="sm" />}>Thresholds</SheetTrigger>
          <SheetContent side="right">
            <SheetHeader>
              <SheetTitle>Latency baseline</SheetTitle>
              <SheetDescription>Inspect or reset the rolling 30-day alert band.</SheetDescription>
            </SheetHeader>
            <div className="flex flex-1 flex-col gap-4 px-4">
              <dl className="grid grid-cols-2 gap-2 text-sm">
                <dt className="text-muted-foreground">Current p50</dt>
                <dd className="text-right font-medium tabular-nums">{latest?.p50 ?? "—"} ms</dd>
                <dt className="text-muted-foreground">Current p95</dt>
                <dd className="text-right font-medium tabular-nums">{latest?.p95 ?? "—"} ms</dd>
              </dl>
              {statusMessage && <Alert role="status"><AlertDescription>{statusMessage}</AlertDescription></Alert>}
              <AlertDialog open={confirmOpen} onOpenChange={(next) => { setConfirmOpen(next); if (!next) setResetError(null) }}>
                <AlertDialogTrigger render={<Button variant="destructive" className="w-fit" />}>Reset baseline</AlertDialogTrigger>
                <AlertDialogContent>
                  <AlertDialogHeader>
                    <AlertDialogTitle>Reset latency baseline?</AlertDialogTitle>
                    <AlertDialogDescription>Existing p10–p95 bounds are cleared immediately and recomputed from incoming traffic.</AlertDialogDescription>
                  </AlertDialogHeader>
                  {resetError && <Alert variant="destructive" role="alert"><AlertDescription>{resetError}</AlertDescription></Alert>}
                  <AlertDialogFooter>
                    <AlertDialogCancel>Cancel</AlertDialogCancel>
                    {/* Controlled <Button> keeps modal open if async action fails; disable only while in flight */}
                    <Button variant="destructive" onClick={handleResetBaseline} disabled={resetting}>
                      {resetting ? "Resetting..." : "Confirm reset"}
                    </Button>
                  </AlertDialogFooter>
                </AlertDialogContent>
              </AlertDialog>
            </div>
            <SheetFooter><SheetClose render={<Button variant="outline" />}>Close</SheetClose></SheetFooter>
          </SheetContent>
        </Sheet>
      </div>

      {/* Format callbacks stay in client component; animationDuration auto-zeroes under reduced-motion */}
      <LineChart data={data} margin={{ top: 16, right: 16, bottom: 32, left: 56 }}
        accessibility={{ label: "API latency p50 with p10 to p95 band", names: { p50: "Median (p50)", p95: "p95", p10: "p10" }, formatValue: (v) => `${v} ms`, table: "toggle" }}>
        <Grid horizontal />
        {/* Render <Band> BEFORE <Line> so line paints on top */}
        <Band upperKey="p95" lowerKey="p10" label="p10–p95" fill="var(--chart-1)" fillOpacity={0.18} strokeWidth={0} />
        <Line dataKey="p50" stroke="var(--chart-1)" strokeWidth={2} />
        <XAxis />
        <YAxis formatValue={(v) => `${v} ms`} />
        <ChartTooltip />
      </LineChart>
    </section>
  )
}
```

---

## 7. `WRONG -> RIGHT` Agent Mistakes Table

| WRONG (Breaks or Violates `logical`) | RIGHT | Why |
|---|---|---|
| `<Button asChild><Link href="/">Home</Link></Button>` on Base UI | `<a href="/" className={buttonVariants()}>Home</a>` | `asChild` leaks as unknown DOM prop on Base UI (`#10465`); Base UI & RAC `Button` force `role="button"` on `<a>` (`mui/base-ui#4021`). |
| `<Button render={<a href="/" />} nativeButton={false}>Home</Button>` | `<a href="/" className={buttonVariants()}>Home</a>` | Base UI docs explicitly forbid `Button` for links (`role="button"` breaks link semantics). |
| `<PopoverTrigger><div onClick={...}><Button /></div></PopoverTrigger>` | `<PopoverTrigger render={<Button variant="outline" />}>Open</PopoverTrigger>` | Non-button wrapper creates extra tab stop and misplaces `aria-expanded` (`BlockNote#3324`). |
| `w-(--radix-dropdown-menu-trigger-width)` / `group-data-[state=open]:` on Base UI | Default `--anchor-width` / `group-data-open:` | Mixing Radix attributes in Base UI fails silently (fixed in `shadcn-ui/ui` PR `#11478`). |
| `bg-white dark:bg-zinc-900 border-zinc-200 dark:border-zinc-800` | `bg-card text-card-foreground border-border` | Manual `dark:` bypasses token overrides and locks app to stock zinc slop. |
| `<div className="space-y-4">` / `<div className="space-x-2">` | `<div className="flex flex-col gap-4">` / `<div className="flex gap-2">` | `space-*` uses fragile sibling margins that break with conditional nodes, RTL, and wrapping. |
| `<DialogContent><p>Are you sure?</p></DialogContent>` (no title) | Include `<DialogTitle>` (`className="sr-only"` if hidden) | Missing accessible name fails WCAG / screen readers and triggers runtime warnings. |
| `<Avatar><AvatarImage src={url} /></Avatar>` | Include `<AvatarFallback>JD</AvatarFallback>` | Failed/slow image collapses avatar to empty circle. |
| `npm i vaul` / `<Drawer direction="bottom">` for new project | Base UI `Drawer` (`swipeDirection="down"`) or React Aria `Sheet` | `vaul` README explicitly states unmaintained. |
| `<DrawerContent className="h-full overflow-y-auto">` | `<DrawerContent><div className="flex-1 overflow-y-auto">` | `h-full` does not resolve inside content-sized Base UI `Drawer`. |
| Missing `body { position: relative; }` with Base UI `Drawer` | Add `position: relative;` on `body` in `globals.css` | iOS Safari overlay fails to cover scrolled viewport without positioned `body`. |
| `<Button type="submit" disabled={!form.formState.isValid}>` | Keep Submit enabled; validate on submit + `<FieldError>` + `shouldFocusError: true` | Disabled Submit hides *why* user cannot proceed. |
| Calling `toast.error(...)` for form validation or inside open Modal/Sheet | Render `<FieldError>` or inline `<Alert role="alert">` inside the form/modal | Corner toast can render behind/detached from top-layer modal and disappears before fix. |
| `useReactTable({ data, columns, getSortedRowModel: getSortedRowModel() })` | TanStack Table v9: `useTable({ features, data, columns })` + `tableFeatures(...)` | v8 API removed/renamed; unregistered features/fns tree-shake out. |
| `columnPinning: { left: [...], right: [...] }` in TanStack Table v9 | `{ start: [...], end: [...] }` | v9 removed `left`/`right` aliases. |
| `interface Row { date: Date; value: number }` passed to Bklit chart | `type Row = { date: Date; value: number }` | TS rejects `interface` for `Record<string, unknown>[]`. |
| Passing `formatValue={...}` from Next.js Server Component to Bklit chart | Wrap chart + callbacks in `"use client"` component | Functions cannot cross RSC boundary. |
| `hsl(var(--chart-1))` in `ChartConfig` / Recharts v3 | `var(--chart-1)` directly | Tailwind v4 shadcn tokens store full `oklch(...)` / `hsl(...)` values. |
| `<ChartContainer config={cfg}>` with no height class | Add `min-h-[240px] w-full` or `aspect-video` | `ResponsiveContainer` measures 0px on first render without explicit constraint. |
| `npm i daypicker` (unscoped) | `npm i @daypicker/react` (or `react-day-picker` v10 compat) | Unscoped `daypicker` is an unrelated package. |
| Detecting calendar timezone during render | Detect `Intl.DateTimeFormat().resolvedOptions().timeZone` inside `useEffect` | Server/client timezone mismatch causes hydration errors and off-by-1 day highlight. |
| `<NumberFlow value={n} respectMotionPreference={false} />` without `tabular-nums` | Default `respectMotionPreference={true}` + `className="tabular-nums"` | Violates `prefers-reduced-motion` and causes horizontal layout jitter. |
| `<Command.Dialog open>` on SSR or items without unique `value` | Default `open={false}` on SSR; unique `key` + `value` | Hydration mismatch and wrong keyboard filtering/selection. |
| `npm i @assistant-ui/react-ui @assistant-ui/styles` | `npm i @assistant-ui/react @assistant-ui/ai-sdk ai` | Both legacy packages are retired. |
| `@plugin "tailwindcss-animate";` in Tailwind v4 `globals.css` | `@import "tw-animate-css";` | `tailwindcss-animate` deprecated for Tailwind v4 (Mar 2025). |
| Copying `cosscom/coss` app code or `bklit/bklit-ui/packages/studio` | Copy only `cosscom/ui` (MIT) / `apps/ui`/`apps/origin` and Bklit chart registry items | Avoids AGPLv3 copyleft and proprietary `LICENSE-STUDIO.md` contamination. |
| Keeping stock `--input: oklch(0.922 0 0)`, Inter/Geist, Lucide 2px, `#5227FF` | Override `--input` ≥3:1, swap font + icon weight/pack, pick one non-purple accent | Stock defaults fail SC 1.4.11 and scream unedited template slop. |
| Calling `buttonVariants()` in Server Component from `'use client'` `button.tsx` | Move `buttonVariants` to shared non-client helper (`#9428`) | Fails RSC build with client-function invocation error. |

---

## 8. Source URL Index (Fetched Primary Docs)

- **Core `shadcn/ui`:** `https://ui.shadcn.com/llms.txt` · `https://ui.shadcn.com/docs/cli` · `https://ui.shadcn.com/docs/components-json` · `https://ui.shadcn.com/docs/theming` · `https://ui.shadcn.com/docs/tailwind-v4` · `https://ui.shadcn.com/docs/changelog` · `https://ui.shadcn.com/docs/changelog/2026-07-toast` · `https://ui.shadcn.com/docs/typeset` · `https://ui.shadcn.com/docs/components` · `https://ui.shadcn.com/docs/registry/registry-index` · `https://raw.githubusercontent.com/shadcn-ui/ui/main/LICENSE.md`
- **Core components (3-base verification):** `https://ui.shadcn.com/docs/components/base/button` · `https://ui.shadcn.com/docs/components/radix/button` · `https://ui.shadcn.com/docs/components/aria/button` · `https://ui.shadcn.com/docs/components/base/dialog.md` · `https://ui.shadcn.com/docs/components/radix/dialog.md` · `https://ui.shadcn.com/docs/components/aria/dialog.md` · `https://ui.shadcn.com/docs/components/base/drawer.md` · `https://ui.shadcn.com/docs/components/radix/drawer.md` · `https://ui.shadcn.com/docs/components/aria/drawer.md` · `https://ui.shadcn.com/docs/components/base/sheet.md` · `https://ui.shadcn.com/docs/components/aria/sheet.md` · `https://ui.shadcn.com/docs/components/base/alert-dialog.md` · `https://ui.shadcn.com/docs/components/base/field.md` · `https://ui.shadcn.com/docs/components/base/sidebar.md` · `https://ui.shadcn.com/docs/components/base/toast.md` · `https://ui.shadcn.com/docs/components/base/select.md` · `https://ui.shadcn.com/docs/components/radix/select.md` · `https://ui.shadcn.com/docs/components/aria/select.md` · `https://ui.shadcn.com/docs/components/base/tooltip.md` · `https://ui.shadcn.com/docs/components/base/avatar.md` · `https://ui.shadcn.com/docs/components/base/command.md` · `https://ui.shadcn.com/docs/components/base/combobox.md` · `https://ui.shadcn.com/docs/components/base/calendar.md` · `https://ui.shadcn.com/docs/components/base/data-table.md` · `https://ui.shadcn.com/docs/components/base/chart.md` · `https://ui.shadcn.com/docs/forms/react-hook-form.md`
- **Bklit UI:** `https://bklit.com/llms.txt` · `https://bklit.com/docs/installation.md` · `https://bklit.com/docs/theming.md` · `https://bklit.com/docs/accessibility.md` · `https://bklit.com/docs/components/line-chart.md` · `https://bklit.com/docs/components/bar-chart.md` · `https://bklit.com/docs/components/sparkline.md` · `https://bklit.com/docs/utility/band.md` · `https://bklit.com/docs/utility/axis.md` · `https://raw.githubusercontent.com/bklit/bklit-ui/main/LICENSE` · `https://raw.githubusercontent.com/bklit/bklit-ui/main/LICENSE-STUDIO.md`
- **Extensions:** `https://github.com/cosscom/ui` · `https://github.com/cosscom/coss` · `https://coss.com/ui/llms.txt` · `https://coss.com/ui/docs/get-started.md` · `https://diceui.com/llms.txt` · `https://github.com/sadmann7/diceui` · `https://github.com/shadcnblocks/kibo` · `https://raw.githubusercontent.com/shadcnblocks/kibo/main/README.md` · `https://raw.githubusercontent.com/shadcnblocks/kibo/main/CHANGELOG.md` · `https://github.com/tremorlabs/tremor` · `https://github.com/nolly-studio/cult-ui` · `https://github.com/keenthemes/reui` · `https://github.com/tailark/blocks` · `https://github.com/ephraimduncan/blocks` · `https://github.com/akash3444/basecn` · `https://github.com/assistant-ui/assistant-ui`
- **React Companions:** `https://tanstack.com/table/latest/docs/installation.md` · `https://tanstack.com/virtual/latest/docs/introduction` · `https://tanstack.com/virtual/latest/docs/installation` · `https://github.com/emilkowalski/sonner` · `https://github.com/emilkowalski/sonner/releases` · `https://github.com/emilkowalski/vaul` · `https://raw.githubusercontent.com/emilkowalski/vaul/main/README.md` · `https://github.com/dip/cmdk` · `https://daypicker.dev/` · `https://github.com/gpbl/react-day-picker` · `https://number-flow.barvian.me/` · `https://github.com/barvian/number-flow`
