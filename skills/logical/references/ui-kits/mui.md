# Material UI v9 (+ MUI X) — Agent Reference

Verified as of Dec 2026 — check local `package.json` / `node_modules` docs / official `llms.txt` before assuming newer APIs.

> **Companion guides (read alongside this manual):** [ui-unslop-workflow.md](../ui-unslop-workflow.md) (de-slop/redesign passes) · [design-md-contract.md](../design-md-contract.md) + [DESIGN.template.md](../../resources/DESIGN.template.md) (lock tokens) · [component-catalog.md](../component-catalog.md) + [confused-pairs.md](../confused-pairs.md) (widget choice) · [microcopy-and-noise.md](../microcopy-and-noise.md) (Delete Test) · [accessibility-semantics.md](../accessibility-semantics.md) · [responsive-layout.md](../responsive-layout.md) · [modern-web-platform-and-perf.md](../modern-web-platform-and-perf.md) · [runtime-verification.md](../runtime-verification.md) · [systematic-debugging.md](../systematic-debugging.md) · [convergence-protocol.md](../convergence-protocol.md) (zero-finding stop) · [open-source-ui-kits.md](../open-source-ui-kits.md) (other kits).

> **Version note:** Material UI jumped straight from **v7 → v9** (no v2, no v8) in April 2026 to align its major version with MUI X v9. Latest verified stable core: **`@mui/material@9.6.0`** (v10.0.0-alpha.0 started Oct 2026; do not use alpha in production). Latest verified Data Grid HEAD: **`@mui/x-data-grid@9.20.0`**.
>
> **Docs for agents:** `https://llms.mui.com/material-ui/9.6.0/llms.txt` · `https://mui.com/x/llms.txt` (there is no `https://mui.com/llms.txt` — returns 404).

---

## 1. Licensing, Runtime, Peers & Browser Baseline

| Package / Layer | License / Cost (mui.com/pricing, Dec 2026) | Peer Dependencies (verified from `package.json` & docs) |
|---|---|---|
| `@mui/material@9.6.0` | **MIT** (free) | `react` / `react-dom`: `^17 \|\| ^18 \|\| ^19` · optional: `@emotion/react@^11.5.0`, `@emotion/styled@^11.3.0`, `@mui/material-pigment-css`, `@types/react@^17 \|\| ^18 \|\| ^19` |
| `@mui/icons-material`, `@mui/material-nextjs`, `@mui/system`, `@mui/utils`, `@mui/lab` | **MIT** (free) | Match major **v9** (`9.x`). `@mui/lab` uses beta releases. |
| `@base-ui/react` | **MIT** (free) | Required **only** if copying MUI's `NumberField` or `Menubar` recipes. |
| `@mui/x-data-grid`, `@mui/x-date-pickers`, `@mui/x-charts`, `@mui/x-tree-view`, `@mui/x-scheduler`, `@mui/x-chat` | **MIT Community** (free forever) | `@mui/material: ^7.3.0 \|\| ^9.0.0`, `@mui/system: ^7.3.0 \|\| ^9.0.0`, `@emotion/react@^11.9.0`, `@emotion/styled@^11.8.1`, `react` / `react-dom`: `^17 \|\| ^18 \|\| ^19` *(verified on `x-data-grid@9.20.0`)* |
| MUI X **Pro** (`-pro` packages) | **Commercial** — **$299/dev/yr** *(perpetual model also offered)* | Adds Data Grid multi-sort/multi-filter/pinning/resizing/tree data/>100-row pages, Date/Time Range Pickers, Charts Pro, Tree View Pro. 30-day non-prod evaluation only. |
| MUI X **Premium** (`-premium` packages) | **Commercial** — **$599/dev/yr** | Everything in Pro + Data Grid row grouping, aggregation, pivoting, Excel export, cell selection, Charts integration, AI Assistant; Charts/Scheduler Premium. |
| MUI X **Enterprise** | **Commercial** — **$1,399/dev/yr** (15-seat min) | Everything in Premium + priority support, multi-app license, SLA, CSM. |

### Hard Architectural Constraints (Dec 2026)

- **Emotion RSC caveat:** Material UI v9 uses Emotion by default. Components ship with `"use client"` — they **SSR to HTML**, but they are **not React Server Components**. Keep `page.tsx` / `layout.tsx` as Server Components where possible and render MUI inside client subtrees or pass server-fetched data as serializable props.
- **Pigment CSS status — DO NOT ADOPT as default:** MUI officially put Pigment CSS **on hold** (alpha, paused, not actively developed; see `mui.com/blog/2026-and-beyond/`). Turbopack is unsupported in the docs. Stay on Emotion + `cssVariables: true`.
- **On-hold / retired siblings:** **Joy UI** (removed from `mui/material-ui` repo in v9, on hold), **Toolpad Core** (not actively maintained), **MUI Sync** (stopped 2024), **MUI Base** (replaced by `@base-ui/react`).
- **React 18 and below trap:** `@mui/material@9.6.0` depends on `react-is@^19.3.0`. On React 18 or older, install matching `react-is@18.x` and add `"overrides": { "react-is": "^18.x" }` (or yarn/pnpm resolutions) to prevent runtime prop-type crashes.
- **Browser floor (bumped in v9):** Chrome **117**, Edge **121**, Firefox **121**, Safari **17.0** (macOS & iOS).
- **Bundle & perf:** v9 trims ~3% bundle size vs v7 and improves heavy `sx` prop usage up to ~30%. Always use **one-level path imports** (`import Button from '@mui/material/Button'`), never barrel icon imports (`@mui/icons-material`).
- **Design language:** Implements **Material Design 2** (not M3). De-default aggressively so apps do not look like stock 2018 Google admin demos.

---

## 2. Quick Setup & De-Defaulting

### 2.1 Install

```bash
# Core + default Emotion engine
npm install @mui/material @emotion/react @emotion/styled

# Next.js App Router SSR cache (Pages Router also needs @emotion/server)
npm install @mui/material-nextjs @emotion/cache

# Optional icons (import per file: @mui/icons-material/DeleteOutlined)
npm install @mui/icons-material

# Optional MIT MUI X packages (pick only what you use)
npm install @mui/x-data-grid @mui/x-date-pickers dayjs @mui/x-charts
```

> **Skip** `@fontsource/roboto` unless your brand explicitly uses Roboto. Load your chosen font via `next/font` (variable mode) or Fontsource.

### 2.2 De-Defaulted Theme (`src/theme.ts`)

Material UI defaults scream stock template: `#1976d2` blue primary (`blue[700]`), `#9c27b0` purple secondary (`purple[500]`), Roboto + `letterSpacing`, ALL-CAPS `button` / `overline`, `borderRadius: 4`, 25 three-layer `rgba(0,0,0,0.2/0.14/0.12)` drop shadows, elevated `Card`, and a **`rgba(0, 0, 0, 0.23)`** light `OutlinedInput` border (~1.67:1 on white — **fails WCAG 2.2 SC 1.4.11 3:1 control contrast**).

Override all of them in **one** `createTheme()` call:

```ts
// src/theme.ts
'use client';

import { createTheme } from '@mui/material/styles';
import type {} from '@mui/material/themeCssVarsAugmentation'; // enables strict theme.vars types

export const theme = createTheme({
  cssVariables: {
    colorSchemeSelector: 'class', // matches <InitColorSchemeScript attribute="class" />
    // nativeColor: true, // opt-in for oklch()/display-p3/CSS-var aliases (modern browsers; relative color syntax)
  },
  // Required when mixing MUI with Tailwind v4 (uncomment if Tailwind v4 is installed):
  // modularCssLayers: '@layer theme, base, mui, components, utilities;',

  colorSchemes: {
    light: {
      palette: {
        // Replaces stock #1976d2 blue and #9c27b0 purple
        primary: { main: '#0F4C5C', light: '#1B6B7E', dark: '#093440', contrastText: '#FFFFFF' },
        secondary: { main: '#475569', light: '#64748B', dark: '#334155', contrastText: '#FFFFFF' },
        error: { main: '#B91C1C', contrastText: '#FFFFFF' },
        warning: { main: '#9A3412', contrastText: '#FFFFFF' },
        success: { main: '#166534', contrastText: '#FFFFFF' },
        info: { main: '#1D4ED8', contrastText: '#FFFFFF' },
        background: { default: '#F8FAFC', paper: '#FFFFFF' },
        text: { primary: '#0F172A', secondary: '#475569' }, // >=4.5:1 on both surfaces
        divider: '#CBD5E1',
      },
    },
    dark: {
      palette: {
        primary: { main: '#5EEAD4', light: '#99F6E4', dark: '#2DD4BF', contrastText: '#0F172A' },
        secondary: { main: '#CBD5E1', light: '#E2E8F0', dark: '#94A3B8', contrastText: '#0F172A' },
        error: { main: '#FCA5A5', contrastText: '#450A0A' },
        warning: { main: '#FDBA74', contrastText: '#431407' },
        success: { main: '#86EFAC', contrastText: '#052E16' },
        info: { main: '#93C5FD', contrastText: '#172554' },
        background: { default: '#0B1120', paper: '#111827' }, // replaces stock #121212
        text: { primary: '#F1F5F9', secondary: '#CBD5E1' },
        divider: '#334155',
      },
    },
  },

  shape: {
    borderRadius: 8, // replaces stock 4px
  },

  // Tame MUI's 25-step MD2 shadow ramp to flat + 2 restrained surface shadows (array length MUST stay 25)
  shadows: [
    'none',
    '0 1px 2px 0 rgb(15 23 42 / 0.06)',
    '0 4px 12px -2px rgb(15 23 42 / 0.10)',
    ...Array(22).fill('0 8px 24px -4px rgb(15 23 42 / 0.14)'),
  ] as unknown as ReturnType<typeof createTheme>['shadows'],

  typography: {
    fontFamily: 'var(--font-inter), system-ui, -apple-system, sans-serif', // non-Roboto disables Roboto kerning
    button: { textTransform: 'none', fontWeight: 600 }, // kills MD2 ALL-CAPS buttons
    overline: { textTransform: 'none', fontWeight: 600, letterSpacing: '0.02em' },
  },
  // v9.4+ opt-in WCAG keyboard focus ring (uses outline so forced-colors preserves it)
  focusVisible: { outlineWidth: 2, outlineOffset: 2, outlineColor: 'var(--mui-palette-primary-main)' },
  // v9.1+ native prefers-reduced-motion inside MUI transitions
  motion: { reducedMotion: 'system' },
  components: {
    MuiButton: { defaultProps: { disableElevation: true }, styleOverrides: { root: { minHeight: 36 } } },
    MuiCard: { defaultProps: { variant: 'outlined', elevation: 0 } }, // flat bordered cards, no shadow soup
    MuiPaper: { defaultProps: { elevation: 0 } },
    MuiAppBar: {
      defaultProps: { elevation: 0, color: 'inherit' },
      styleOverrides: {
        root: ({ theme }) => ({
          borderBottom: `1px solid ${(theme.vars || theme).palette.divider}`,
          backgroundColor: (theme.vars || theme).palette.background.paper,
        }),
      },
    },
    MuiOutlinedInput: {
      styleOverrides: {
        // Default light border rgba(0,0,0,0.23) is ~1.67:1 (fails SC 1.4.11 >=3:1)
        notchedOutline: ({ theme }) => ({
          borderColor: '#64748B', // 4.76:1 on #FFFFFF
          ...theme.applyStyles('dark', { borderColor: '#94A3B8' }), // >=5:1 on #111827
        }),
        root: ({ theme }) => ({
          '&:hover:not(.Mui-disabled):not(.Mui-error) .MuiOutlinedInput-notchedOutline': {
            borderColor: (theme.vars || theme).palette.text.primary,
          },
        }),
      },
    },
    MuiTableCell: { styleOverrides: { head: { fontWeight: 600 }, root: { fontVariantNumeric: 'tabular-nums' } } },
  },
});
```

> **Do NOT pass a custom `vars` key into `createTheme`.** `theme.vars` is reserved and autogenerated when `cssVariables` is set.
> **Optional v9.6 density enhancer:** Wrap `createTheme(...)` with `unstable_enhanceDensity(theme, { touchTarget: 36, iconSize: 18 })` — keep all `styleOverrides` *inside* the `createTheme` call passed into `enhanceDensity`, never in a second `createTheme(enhanced, ...)` call (which silently drops slot density rules). Call `enhanceHighContrast` *after* `createTheme` too.

### 2.3 Next.js App Router Wiring (`app/layout.tsx`)

```tsx
// app/layout.tsx (Server Component)
import type { ReactNode } from 'react';
import { Inter } from 'next/font/google';
import { AppRouterCacheProvider } from '@mui/material-nextjs/v15-appRouter';
// Match Next.js major: v14-appRouter / v15-appRouter / v16-appRouter (verify export in node_modules/@mui/material-nextjs/package.json)
import InitColorSchemeScript from '@mui/material/InitColorSchemeScript';
import { ThemeProvider } from '@mui/material/styles';
import CssBaseline from '@mui/material/CssBaseline';
import { theme } from '@/theme';

const inter = Inter({ subsets: ['latin'], display: 'swap', variable: '--font-inter' });

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    // suppressHydrationWarning is mandatory: InitColorSchemeScript sets color-scheme class before React hydrates
    <html lang="en" className={inter.variable} suppressHydrationWarning>
      <body>
        {/* Must run before main content; attribute must match cssVariables.colorSchemeSelector */}
        <InitColorSchemeScript attribute="class" />
        {/* Collects Emotion CSS during RSC streaming so styles land in <head>, not <body> */}
        <AppRouterCacheProvider options={{ enableCssLayer: true }}>
          {/* ThemeProvider supersedes deprecated CssVarsProvider */}
          <ThemeProvider theme={theme} defaultMode="system" disableTransitionOnChange>
            <CssBaseline enableColorScheme />
            {children}
          </ThemeProvider>
        </AppRouterCacheProvider>
      </body>
    </html>
  );
}
```

- **Tailwind v4 coexistence:** Add `@layer theme, base, mui, components, utilities;` at the top of `globals.css` (or use `modularCssLayers` in `createTheme` as shown above, which emits `mui.global, mui.components, mui.theme, mui.custom, mui.sx`).
- **Vite / SPA:** Replace `AppRouterCacheProvider` with `<StyledEngineProvider enableCssLayer>` from `@mui/material/styles` plus `<GlobalStyles styles="@layer theme, base, mui, components, utilities;" />`.
- **Pages Router:** Use `documentGetInitialProps` + `DocumentHeadTags` in `pages/_document.tsx` and `AppCacheProvider` in `pages/_app.tsx` from `@mui/material-nextjs/v15-pagesRouter` (and install `@emotion/server`).
- **Next.js v16 `Link` client wrapper:** Passing `next/link` directly to `component={Link}` inside a Server Component triggers `Functions cannot be passed directly to Client Components`. Wrap it:

```tsx
// src/components/NextLink.tsx
'use client';
import Link from 'next/link';
export default Link;
```

- **URL-driven UI (`useSearchParams`) + CLS:** Wrap only the client subtree using `useSearchParams()` in `<Suspense fallback={<ToolbarSkeleton />}>` using sized MUI `Skeleton`s — never `fallback={null}` on toolbars/tabs.
- **Mode switcher hook:** `const { mode, systemMode, setMode } = useColorScheme();` from `@mui/material/styles`. Guard `if (!mode) return null;` (hydration-safe).

### 2.4 Styling Strategy Order (Narrowest → Broadest)

1. **`sx`** — one-off layout/spacing/theme-token tweaks. Prefer array syntax for conditionals: `sx={[base, isActive && active]}` (avoids object-spread allocations). Use `theme.vars` in `sx` callbacks when `cssVariables: true`, and `theme.applyStyles('dark', ...)` instead of `theme.palette.mode === 'dark'`.
2. **`styled()`** — reusable primitives. **Gotcha:** `styled()` does **not** support `sx` shorthands (`p`, `m`, `gap` numeric multipliers become raw px); read `theme.spacing()` / `(theme.vars || theme).palette.*`.
3. **`createTheme({ components })`** — global `defaultProps` and `styleOverrides` targeting stable slot classes (`.MuiButton-root`, `.MuiOutlinedInput-notchedOutline`).
4. **`GlobalStyles` / `CssBaseline`** — `@layer` order, `@font-face`, app-wide resets.

---

## 3. Complete Component Catalog (v9)

Import every core component via **one-level path imports**: `import X from '@mui/material/X';` (reduces dev/build parse cost dramatically vs barrel imports for icons and components).

### 3.1 Inputs

| Component(s) | Exact Import | Key v9 Props / `slotProps` | Gotcha / `Not for X: use Y` |
|---|---|---|---|
| `Autocomplete` | `@mui/material/Autocomplete` | `options`, `value`, `onChange`, `renderInput`, `freeSolo`, `multiple`, `slotProps.{root,paper,popper,listbox,chip,clearIndicator,popupIndicator}` | Right-click no longer toggles listbox in v9. `ChipProps`/`ListboxComponent`/`renderTags` removed → use `slotProps.chip`, `slots.listbox`, `renderValue`. Loading/no-options sit in an `aria-live` `status` slot (v9.3+). *Not for ≤5 static options: use `RadioGroup`.* |
| `Button` | `@mui/material/Button` | `variant="contained\|outlined\|text"`, `color`, `size`, `startIcon`, `endIcon`, `nativeButton`, `component` | Max 1 `contained` primary per view. Always set `type="button"` unless submitting. Passing non-`<button>` via `component` requires `nativeButton={false}`. *Not for navigation: use `Link` (or `<Button component={NextLink} href="...">` with `nativeButton={false}` if custom wrapper).* |
| `ButtonGroup` | `@mui/material/ButtonGroup` | `variant`, `orientation`, `size`, `disableRipple` | Wrap with `role="group"` + `aria-label`. v9 removed `groupedHorizontal`/`groupedText*` classes → combine `.MuiButtonGroup-horizontal > .MuiButtonGroup-grouped`. |
| `Checkbox` | `@mui/material/Checkbox` | `checked`, `indeterminate`, `onChange`, `slotProps.input` (incl. `ref`) | v9 **removed** `inputProps` and `inputRef` → use `slotProps.input` and `slotProps.input.ref`. Sets `aria-checked="mixed"` when indeterminate. Pair with `FormControlLabel` + `FormGroup`. *Not for immediate live toggle: use `Switch`.* |
| `Fab` | `@mui/material/Fab` | `variant="circular\|extended"`, `color`, `size`, `nativeButton` | Icon-only circular `Fab` requires `aria-label`. Max 1 per mobile screen; avoid on dense desktop admin pages. |
| `RadioGroup` / `Radio` | `@mui/material/RadioGroup`, `Radio` | `RadioGroup`: `name`, `value`, `onChange`, `row`; `Radio`: `value`, `slotProps.input` (incl. `ref`) | v9 **removed** `Radio` `inputProps`/`inputRef`. Wrap in `<FormControl component="fieldset">` + `<FormLabel component="legend">`. *Not for >6–7 options: use `Select` or `Autocomplete`.* |
| `Rating` | `@mui/material/Rating` | `value`, `onChange`, `precision`, `readOnly`, `slotProps.icon.component` | v9 **removed** `IconContainerComponent` → use `slotProps.icon.component`. Provide `name` + accessible label (`getLabelText`). |
| `Select` / `NativeSelect` | `@mui/material/Select`, `NativeSelect` | `value`, `onChange`, `label`, `labelId`, `displayEmpty`, `native` | Pair with `FormControl` + `InputLabel id` + `label` prop matching text (for outlined notch). v9 removed `iconFilled`/`iconOutlined`/`iconStandard` classes. *Not for 1–4 choices: use `RadioGroup`. Not for >15: use `Autocomplete`.* |
| `Slider` | `@mui/material/Slider` | `value`, `onChange`, `min`, `max`, `step`, `marks`, `valueLabelDisplay`, `slots`/`slotProps` | v9 switched to **pointer events** (`onPointerDown`, not `onMouseDown`). `components`/`componentsProps` and `thumbColor*` classes removed. Accepts readonly tuple arrays. Always label via `aria-label` or `aria-labelledby`. |
| `Switch` | `@mui/material/Switch` | `checked`, `onChange`, `slotProps.input` (incl. `ref`) | v9 **removed** `inputProps`/`inputRef`. v9 adds border for high-contrast visibility. *Not for deferred form Save: use `Checkbox`.* |
| `TextField` (+ primitives) | `@mui/material/TextField` *(primitives: `FormControl`, `FormLabel`, `FormGroup`, `FormControlLabel`, `FormHelperText`, `InputLabel`, `InputBase`, `Input`, `FilledInput`, `OutlinedInput`, `InputAdornment`)* | `id`, `label`, `variant="outlined\|filled\|standard"`, `error`, `helperText`, `required`, `multiline`, `minRows`/`maxRows`, `select`, `inputRef` *(kept on `TextField`!)*, `slotProps.{input,htmlInput,inputLabel,formHelperText,select}` | v9 **removed** `InputProps`, `inputProps`, `InputLabelProps`, `FormHelperTextProps`, `SelectProps`! **`slotProps.input`** = wrapper `<OutlinedInput />`; **`slotProps.htmlInput`** = native `<input />`. In v9, `<TextField select>` renders `<InputLabel>` as a `<div>` instead of `<label>`. *Not for placeholder-only: always set visible `label`.* |
| `ToggleButtonGroup` / `ToggleButton` | `@mui/material/ToggleButtonGroup`, `ToggleButton` | `exclusive`, `value`, `onChange`, `size`, `aria-label` | v9.3+ uses roving tabindex keyboard nav. v9 removed `groupedHorizontal`/`groupedVertical` classes. *Not for switching distinct content panels/routes: use `Tabs` or links.* |
| Transfer List | *(pattern in docs, no single export)* | Compose `List` + `Checkbox` + `Button` | Docs recipe only. For large multi-select datasets, prefer `Autocomplete multiple` or dual-pane list with clear keyboard buttons. |
| `NumberField` *(recipe)* | `@base-ui/react` + MUI primitives | `min`, `max`, `format` (`Intl.NumberFormatOptions`), `error` | **Not built into `@mui/material`.** Requires `npm install @base-ui/react` + copying MUI's docs recipe (`react-number-field`). End adornment holds +/- buttons; pass currency/units via `format`. |

### 3.2 Data Display

| Component(s) | Exact Import | Key v9 Props / `slotProps` | Gotcha / `Not for X: use Y` |
|---|---|---|---|
| `Avatar` / `AvatarGroup` | `@mui/material/Avatar`, `AvatarGroup` | `src`, `alt`, `variant`, `max`, `slotProps.img` | v9 **removed** `imgProps` → use `slotProps.img`. Provide meaningful `alt` (or `aria-hidden` if purely decorative next to text). |
| `Badge` | `@mui/material/Badge` | `badgeContent`, `color`, `variant="standard\|dot"`, `max`, `invisible`, `slots`/`slotProps` | v9.1 adds `aria-hidden` to badge content — pair with visually hidden text on parent/label so screen readers announce counts. `components`/`componentsProps` removed. *Not for status words: use `Chip`.* |
| `Chip` | `@mui/material/Chip` | `label`, `variant="filled\|outlined"`, `color`, `onClick`, `onDelete`, `icon`, `avatar`, `size` | v9 removed `clickableColor*`, `deletableColor*`, `outlinedPrimary`, `labelSmall`, etc. → compound selectors (`.MuiChip-outlined.MuiChip-colorPrimary`). *Not for non-interactive status badges if clickable isn't needed — omit `onClick`.* |
| `Divider` | `@mui/material/Divider` | `orientation`, `variant`, `textAlign`, `component="li"` inside lists | Deprecated CSS classes removed in v9. Prefer spacing + hairlines over nested cards. |
| `Icon` / `SvgIcon` / Material Icons | `@mui/material/Icon`, `SvgIcon`, `@mui/icons-material/<Name>Outlined` | `fontSize`, `color`, `titleAccess` | **v9 removed 23 legacy `*Outline` icon exports** (no trailing `d`), e.g. `ErrorOutline` → `ErrorOutlineOutlined`, `InfoOutline` → `InfoOutlined`, `ModeEditOutline` → `ModeEdit`. Always path-import icons individually! |
| `List` *(+ 7 subcomponents)* | `@mui/material/List`, `ListItem`, `ListItemButton`, `ListItemIcon`, `ListItemAvatar`, `ListItemText`, `ListItemSecondaryAction`, `ListSubheader` | `dense`, `disablePadding`, `secondaryAction` on `ListItem`, `selected`, `component` | v9 changed `ListItemIcon` default `minWidth` from `56px` → **`36px`** (`theme.spacing`). Deprecated `ListItem`/`ListItemText` props removed in v9. *Not for multi-column comparable records: use `Table` or `DataGrid`.* |
| `Table` *(+ 8 subcomponents)* | `@mui/material/Table`, `TableContainer`, `TableHead`, `TableBody`, `TableFooter`, `TableRow`, `TableCell`, `TableSortLabel`, `TablePagination`, `TablePaginationActions` | `Table`: `stickyHeader`, `size`; `TableCell`: `align`, `scope`, `sortDirection`; `TablePagination`: `slotProps.{select,actions}` (`actions.previousButton`, `actions.nextButton`) | v9 **formats `TablePagination` numbers via `Intl.NumberFormat` by default** (override `labelDisplayedRows` to opt out). Removed `backIconButtonProps`/`nextIconButtonProps`/`SelectProps` → `slotProps.actions.*` / `slotProps.select`. *Not for large virtualized/filtered datasets: use `@mui/x-data-grid`.* |
| `Tooltip` | `@mui/material/Tooltip` | `title`, `describeChild`, `placement`, `arrow`, `slots`/`slotProps.{popper,transition}` | v9 removed `components`/`componentsProps`/`PopperComponent`/`PopperProps`/`TransitionComponent`/`TransitionProps`. Pass **`describeChild`** when the child already has visible text or `aria-label` (else Tooltip overwrites the accessible name, violating SC 2.5.3). Wrap disabled buttons in `<span>` for Safari/older versions (v9.4 added disabled-button improvements; check docs for your minor). *Not for required instructions or errors: render inline.* |
| `Typography` | `@mui/material/Typography` | `variant`, `component`, `color`, `noWrap`, `gutterBottom`, `sx` | v9 **removed** `paragraph` prop/class AND system props (`mt`, `fontWeight`, `textAlign` directly on `<Typography>`) → use `sx={{ mb: 2, fontWeight: 600 }}`. Decouple visual `variant` from semantic heading `component="h1".."h6"`. |

### 3.3 Feedback

| Component(s) | Exact Import | Key v9 Props / `slotProps` | Gotcha / `Not for X: use Y` |
|---|---|---|---|
| `Alert` / `AlertTitle` | `@mui/material/Alert`, `AlertTitle` | `severity="error\|warning\|info\|success"`, `variant="standard\|outlined\|filled"`, `onClose`, `action`, `slots`/`slotProps.{closeButton,closeIcon}` | v9 removed `components`/`componentsProps` and `standardSuccess`-style classes → `.MuiAlert-standard.MuiAlert-colorSuccess`. Use inline inside forms and modals for persistent/blocking messages. |
| `Backdrop` | `@mui/material/Backdrop` | `open`, `onClick`, `invisible`, `slots`/`slotProps.transition` | **v9 no longer adds `aria-hidden="true"` to root by default.** Use only for full-screen blocking waits, never instead of `Dialog`. |
| `Dialog` *(+ 4 subcomponents)* | `@mui/material/Dialog`, `DialogTitle`, `DialogContent`, `DialogContentText`, `DialogActions` | `open`, `onClose(event, reason)`, `maxWidth`, `fullWidth`, `fullScreen`, `scroll="paper\|body"`, `role="alertdialog"`, `aria-labelledby`, `aria-describedby`, `slotProps.{paper,backdrop,transition}` | v9 **removed** `disableEscapeKeyDown`, `PaperProps`, `BackdropComponent`/`BackdropProps`, `TransitionComponent`/`TransitionProps`! Check `reason !== 'escapeKeyDown'` inside `onClose`. Never stack 2 dialogs or render a corner `Snackbar` inside a `Dialog`. |
| `CircularProgress` / `LinearProgress` | `@mui/material/CircularProgress`, `LinearProgress` | `variant="determinate\|indeterminate"`, `value` (0–100), `size`, `color` | Add `aria-label` when standalone. Deprecated `LinearProgress` classes removed in v9. *Not for known card/list layouts: use `Skeleton`.* |
| `Skeleton` | `@mui/material/Skeleton` | `variant="text\|circular\|rectangular\|rounded"`, `width`, `height`, `animation="pulse\|wave\|false"` | Match loaded layout dimensions to prevent CLS (especially inside React `<Suspense>` fallbacks). |
| `Snackbar` / `SnackbarContent` | `@mui/material/Snackbar`, `SnackbarContent` | `open`, `autoHideDuration`, `onClose(event, reason)`, `anchorOrigin`, `message`, `action`, `slots.transition`, `slotProps.{clickAwayListener,content,transition}` | v9 **removed** `ClickAwayListenerProps`, `ContentProps`, `TransitionComponent`, `TransitionProps`. Ensure enough `autoHideDuration` (≥5–6s) and Escape dismissal. *Not for critical errors, form validation, or inside a `Dialog`: use inline `Alert`.* |

### 3.4 Surface

| Component(s) | Exact Import | Key v9 Props / `slotProps` | Gotcha / `Not for X: use Y` |
|---|---|---|---|
| `Accordion` *(+ 3 subcomponents)* | `@mui/material/Accordion`, `AccordionSummary`, `AccordionDetails`, `AccordionActions` | `expanded`, `defaultExpanded`, `onChange`, `disableGutters`, `slots`/`slotProps.transition` | v9 **removed** `TransitionComponent`/`TransitionProps` and `AccordionSummary`'s `contentGutters` class → `.MuiAccordionSummary-gutters .MuiAccordionSummary-content`. v9.6 inherits font inside `AccordionSummary`. *Not for hiding primary form fields or errors.* |
| `AppBar` / `Toolbar` | `@mui/material/AppBar`, `Toolbar` | `position="fixed\|sticky\|static"`, `color`, `enableColorOnDark`; `Toolbar`: `variant="regular\|dense"` | `position="fixed"` overlays content unless you add a spacer `<Toolbar />` or `theme.mixins.toolbar` offset. In dark mode, `color` is ignored unless `enableColorOnDark` is set. Use `<AppBar>` with `borderBottom` + `elevation={0}` to de-default. |
| `Card` *(+ 5 subcomponents)* | `@mui/material/Card`, `CardHeader`, `CardMedia`, `CardContent`, `CardActions`, `CardActionArea` | `variant="outlined\|elevation"`, `elevation`; `CardMedia`: `component="img"`, `src`, `alt` | Default `Card` uses shadow elevation — override to `variant="outlined"` globally. `CardHeader` deprecated props removed in v9. Keep supplemental actions *outside* `CardActionArea`. *Never nest `<Card>` inside `<Card>`.* |
| `Paper` | `@mui/material/Paper` | `variant="elevation\|outlined"`, `elevation` (0–24), `square` | Base surface primitive. Note: `DataGrid` inside `Paper` still requires explicit container `height`. |

### 3.5 Navigation

| Component(s) | Exact Import | Key v9 Props / `slotProps` | Gotcha / `Not for X: use Y` |
|---|---|---|---|
| `BottomNavigation` / `BottomNavigationAction` | `@mui/material/BottomNavigation`, `BottomNavigationAction` | `value`, `onChange`, `showLabels`, `label`, `icon` | Mobile-only (3–5 primary destinations). Always show visible text labels, not icons alone. |
| `Breadcrumbs` | `@mui/material/Breadcrumbs` | `separator`, `maxItems`, `aria-label="breadcrumb"` | Set `aria-current="page"` on the last `<Typography>` item; render ancestors as `Link`. |
| `Drawer` / `SwipeableDrawer` | `@mui/material/Drawer`, `SwipeableDrawer` | `variant="temporary\|persistent\|permanent"`, `anchor="left\|right\|top\|bottom"`, `open`, `onClose`, `slotProps.{paper,backdrop,transition}` | v9 **removed** `BackdropComponent`/`BackdropProps`, `PaperProps`, `SlideProps`, `TransitionComponent`, and `paperAnchor*` classes. `SwipeableDrawer` adds ~2 kB gzipped; on iOS set `disableDiscovery` (conflicts with edge back-swipe). |
| `Link` | `@mui/material/Link` | `href`, `underline="hover\|always\|none"`, `color`, `component` | Use for URL navigation. In Next.js 16 Server Components, pass a `'use client'` wrapper of `next/link`. *Not for JS actions without URL: use `Button`.* |
| `Menu` / `MenuList` / `MenuItem` | `@mui/material/Menu`, `MenuList`, `MenuItem` | `open`, `anchorEl`, `onClose`, `variant="menu\|selectedMenu"`, `slotProps.{list,paper,transition}` | v9 **removed** `MenuListProps` → `slotProps.list`, `PaperProps` → `slotProps.paper`, `TransitionProps` → `slotProps.transition`. **v9 throws if `MenuItem` renders outside `Menu`/`MenuList`!** `variant="selectedMenu"` uses roving tabindex. Custom `role="menuitem"` children unsupported. *Not for primary site navigation links: use a disclosure popover/links.* |
| `Pagination` / `PaginationItem` | `@mui/material/Pagination`, `PaginationItem` | `count`, `page`, `onChange`, `color`, `variant`, `slots` | v9 removed `PaginationItem` `components` prop and `textPrimary`/`outlinedPrimary` classes. Use `renderItem` with `Link` for URL-backed pagination. |
| `SpeedDial` *(+ `SpeedDialAction`, `SpeedDialIcon`)* | `@mui/material/SpeedDial`, `SpeedDialAction`, `SpeedDialIcon` | `ariaLabel` (required!), `icon`, `open`, `onOpen`/`onClose`, `slotProps` | Mobile-first quick-create pattern. Avoid hiding critical desktop actions inside a SpeedDial. |
| `Stepper` *(+ 6 subcomponents + `MobileStepper`)* | `@mui/material/Stepper`, `Step`, `StepLabel`, `StepButton`, `StepContent`, `StepConnector`, `StepIcon`, `MobileStepper` | `activeStep`, `orientation`, `alternativeLabel`, `nonLinear` | **v9 breaking DOM:** `Stepper` renders `<ol>`, `Step` renders `<li>`. With `StepButton`, `Stepper` gets `role="tablist"` + `aria-orientation`, and `StepButton` gets `role="tab"`, `aria-selected` (replaced `aria-current`), `aria-setsize`, `aria-posinset`, and roving tabindex. |
| `Tabs` / `Tab` / `TabScrollButton` | `@mui/material/Tabs`, `Tab`, `TabScrollButton` | `value`, `onChange`, `variant="standard\|scrollable\|fullWidth"`, `slots`/`slotProps.{indicator,scrollButtons,startScrollButtonIcon,endScrollButtonIcon}` | **v9 throws if `<Tab>` renders outside `<Tabs>`!** v9 removed `ScrollButtonComponent`, `TabIndicatorProps`, `TabScrollButtonProps`, PascalCase `slots.StartScrollButtonIcon`. Roving tabindex updated on Arrow/Home/End. Pair with `role="tabpanel"` + `aria-controls`/`aria-labelledby` (or `@mui/lab` `TabContext`). *Not for filtering the same list: use `ToggleButtonGroup`.* |
| `Menubar` *(recipe)* | `@base-ui/react` + MUI primitives | Submenus, checkbox/radio menu items, shortcut `hint` | **Not built into `@mui/material`.** Requires `npm install @base-ui/react` + copying MUI's docs recipe (`react-menubar`). |

### 3.6 Layout, Lab & Utils

| Category | Component(s) | Exact Import | Key v9 Props / Gotchas |
|---|---|---|---|
| **Layout** | `Box` | `@mui/material/Box` | Generic wrapper with `sx` + `component`. **v9 removed ALL system props (`mt`, `p`, `display`, `color`, `bgcolor`, etc.) → put inside `sx={{ ... }}`.** |
| **Layout** | `Container` | `@mui/material/Container` | `maxWidth="xs\|sm\|md\|lg\|xl\|false"`, `disableGutters`, `fixed`. Centers page content. |
| **Layout** | `Grid` | `@mui/material/Grid` | Flexbox 12-col layout using CSS `gap`. **v9 removed `@mui/material/GridLegacy`, `item`, `xs`/`sm`/`md` props, system props, AND `direction="column"` / `"column-reverse"`.** Use `<Grid container spacing={2}><Grid size={{ xs: 12, md: 6 }}>` (`size="grow"` / `size="auto"`, `offset={{ md: 2 }}`, `columns={16}`). *Not for vertical stacks: use `Stack`. Not for data tables: use `Table`/`DataGrid`.* |
| **Layout** | `Stack` | `@mui/material/Stack` | 1D vertical/horizontal flexbox (`direction`, `spacing`, `useFlexGap`, `divider`). **v9 removed system props → use `sx`.** |
| **Layout** | `ImageList` (+ `ImageListItem`, `ImageListItemBar`) | `@mui/material/ImageList`, `ImageListItem`, `ImageListItemBar` | `variant="standard\|quilted\|woven\|masonry"`, `cols`, `gap`. Deprecated `ImageListItemBar` classes removed in v9. |
| **Lab** | `Masonry`, `Timeline` *(+ `TimelineItem`, `TimelineSeparator`, `TimelineConnector`, `TimelineContent`, `TimelineOppositeContent`, `TimelineDot`)* | `@mui/lab/Masonry`, `@mui/lab/Timeline` | Requires `npm install @mui/lab`. For TS theme overrides, add `import type {} from '@mui/lab/themeAugmentation';`. *(Note: `TabContext`/`TabList`/`TabPanel` also appear in v9.6 `llms.txt`; verify exact import path in `node_modules/@mui/lab` before use.)* |
| **Utils** | `ClickAwayListener` | `@mui/material/ClickAwayListener` | Fires `onClickAway` outside child ref. Child must forward ref to a DOM element. |
| **Utils** | `CssBaseline` / `ScopedCssBaseline` / `GlobalStyles` | `@mui/material/CssBaseline`, `ScopedCssBaseline`, `GlobalStyles` | Pass `enableColorScheme` on `CssBaseline` with `colorSchemes`. `GlobalStyles` handles `@layer` order in SPAs/Pages Router. |
| **Utils** | `Modal` | `@mui/material/Modal` | Low-level overlay + focus trap. v9 **removed** `disableEscapeKeyDown`, `BackdropComponent`/`BackdropProps`, `components`/`componentsProps`. *Prefer `Dialog` or `Drawer`.* |
| **Utils** | `NoSsr` | `@mui/material/NoSsr` | Defers child render to client (`defer`, `fallback`). Use sparingly; hurts SSR/LCP. |
| **Utils** | `Popover` / `Popper` | `@mui/material/Popover`, `Popper` | `Popover` = modal-ish anchored panel (traps/focuses, click-away; v9 removed `PaperProps`/`BackdropProps`/`TransitionComponent`). `Popper` = non-blocking Floating/Popper.js anchor. |
| **Utils** | `Portal` | `@mui/material/Portal` | Mounts children into another DOM container (`container`, `disablePortal`). |
| **Utils** | `TextareaAutosize` | `@mui/material/TextareaAutosize` | Unstyled auto-growing `<textarea>` (`minRows`, `maxRows`). *Prefer `<TextField multiline>` for labeled forms.* |
| **Utils** | `Collapse`, `Fade`, `Grow`, `Slide`, `Zoom` | `@mui/material/Collapse` (etc.) | Single child only (no `Fragment`), must forward `ref` AND `style`. Honor `motion: { reducedMotion: 'system' }`; override with `disablePrefersReducedMotion` only when essential. |
| **Utils** | `useMediaQuery`, `InitColorSchemeScript` | `@mui/material/useMediaQuery`, `InitColorSchemeScript` | `useMediaQuery` takes `(theme) => theme.breakpoints.down('md')` (beware SSR mismatch unless using `noSsr`/CSS media queries). `InitColorSchemeScript` prevents dark-mode flash with `cssVariables`. |

### 3.7 MUI X v9 — Community (MIT) vs Pro vs Premium

| Suite | Community Package (**MIT**) | Free MIT Features | Paid **Pro** (`-pro`) | Paid **Premium** (`-premium`) |
|---|---|---|---|---|
| **Data Grid** | `@mui/x-data-grid` *(import `{ DataGrid, type GridColDef, type GridRowsProp }`)* | Sorting, single-column filter, pagination (**max `pageSize` = 100 rows!**), row selection, CSV export, print, inline edit, `rowHeader: true` | Multi-sort, multi-filter, header filters, column/row pinning & reordering, column resizing, detail row panels, tree data, list view, server-side lazy loading, `pageSize > 100` | Row grouping, aggregation, pivoting, Excel export, cell selection, undo/redo, Charts integration (`chartsIntegration`), AI Assistant & Prompt Field |
| **Date & Time Pickers** | `@mui/x-date-pickers` *(+ `LocalizationProvider` + `AdapterDayjs` / `date-fns` / `Luxon` / `Moment`)* | `DatePicker`, `TimePicker`, `DateTimePicker`, Desktop/Mobile/Static variants, single-date calendars, accessible fields | `DateRangePicker`, `TimeRangePicker`, `DateTimeRangePicker`, range calendars & single/multi-input range fields | — |
| **Charts** | `@mui/x-charts` *(import e.g. `@mui/x-charts/BarChart`)* | Self-contained `BarChart`, `LineChart`, `PieChart`, `ScatterChart`, `RadarChart`, composable `ChartsContainer`/`ChartsLayerContainer`, tooltips, legends | Heatmap, Sankey, Funnel, Zoom & Pan (`ChartsZoomSlider`), Image/Print export triggers, `*ChartPro` | Range bar, Candlestick, Radial Bar/Line, Map/Geo plots, Excel export trigger, Data Grid integration, `*ChartPremium` |
| **Tree View** | `@mui/x-tree-view` | `SimpleTreeView`, `RichTreeView` (dynamic data, editing) | `RichTreeViewPro` (virtualization, lazy loading, drag-and-drop reordering) | — |
| **Scheduler** | `@mui/x-scheduler` *(alpha/v9 cycle)* | Community calendar/timeline primitives | — | Recurring events, lazy loading (`EventCalendarPremium`, `EventTimelinePremium`, standalone views) |
| **Chat** | `@mui/x-chat` *(alpha/v9 cycle)* | All documented Chat features (MIT) | — | — |

**MUI X Quick Gotchas:**
- **`DataGrid` height:** Parent element **must** have an intrinsic height (e.g. `sx={{ height: 420, width: '100%' }}`), or the grid collapses to 0px.
- **`DataGrid` MIT 100-row limit:** Passing `pageSize > 100` throws `MUI X: pageSize cannot exceed 100 in the MIT version of the DataGrid.`
- **`DatePicker` provider:** Mount **one** `<LocalizationProvider dateAdapter={AdapterDayjs}>` near app root (never one per field). Import `import type {} from '@mui/x-date-pickers/AdapterDayjs';` if `PickerValidDate` resolves to `any`.
- **`Charts` SSR:** Always pass explicit numeric `width` and `height` plus `skipAnimation` when SSR-ing charts.
- **MUI X Theme TS Augmentation:** Import `import type {} from '@mui/x-data-grid/themeAugmentation';` (or `x-date-pickers`, `x-charts`; add `-pro`/`-premium` suffix for paid packages). Never import `@mui/x-data-grid-generator` or `<DemoContainer>`/`<DemoItem>` in production.

---

## 4. Three Full Working Tutorials (`logical`-Compliant)

### Tutorial 1 — Validated Form (Inline Errors + Enabled Submit)

Laws enforced: visible `<label>`s via `TextField label` / `FormLabel`, **never** disable Submit to hide validation, inline `error` + `helperText` per field, `role="alert"` summary announcing failure count, `slotProps.htmlInput` (not removed `inputProps`), `Checkbox` `slotProps.input` (not removed `inputProps`), clean copy.

```tsx
'use client';

import * as React from 'react';
import Alert from '@mui/material/Alert';
import Box from '@mui/material/Box';
import Button from '@mui/material/Button';
import Checkbox from '@mui/material/Checkbox';
import FormControl from '@mui/material/FormControl';
import FormControlLabel from '@mui/material/FormControlLabel';
import FormHelperText from '@mui/material/FormHelperText';
import FormLabel from '@mui/material/FormLabel';
import Radio from '@mui/material/Radio';
import RadioGroup from '@mui/material/RadioGroup';
import Stack from '@mui/material/Stack';
import TextField from '@mui/material/TextField';
import Typography from '@mui/material/Typography';

type Errors = { email?: string; seats?: string; plan?: string; terms?: string };

export function WorkspaceInviteForm({ onSuccess }: { onSuccess?: (email: string) => void }) {
  const [email, setEmail] = React.useState('');
  const [seats, setSeats] = React.useState('5');
  const [plan, setPlan] = React.useState<'starter' | 'team' | ''>('');
  const [accepted, setAccepted] = React.useState(false);
  const [errors, setErrors] = React.useState<Errors>({});
  const [submitting, setSubmitting] = React.useState(false);
  const errorCount = Object.keys(errors).length;

  function validate(): Errors {
    const next: Errors = {};
    if (!email.trim() || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) next.email = 'Enter a valid work email address.';
    const n = Number(seats);
    if (!Number.isInteger(n) || n < 1 || n > 500) next.seats = 'Enter a whole number between 1 and 500.';
    if (!plan) next.plan = 'Select a billing plan.';
    if (!accepted) next.terms = 'Confirm you agree to the service terms.';
    return next;
  }

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault(); // custom inline validation, keep Enter-to-submit
    const next = validate();
    setErrors(next);
    if (Object.keys(next).length > 0) return;
    setSubmitting(true);
    try {
      await new Promise((r) => setTimeout(r, 300)); // replace with API call
      onSuccess?.(email.trim());
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <Box component="form" noValidate onSubmit={handleSubmit} sx={{ maxWidth: 440 }}>
      <Stack spacing={2.5}>
        <Typography variant="h6" component="h1">Create workspace</Typography>
        {errorCount > 0 && (
          <Alert severity="error" role="alert">
            Fix {errorCount} {errorCount === 1 ? 'error' : 'errors'} below before continuing.
          </Alert>
        )}
        <TextField
          id="ws-email" name="email" type="email" label="Owner email" required fullWidth
          value={email} onChange={(e) => setEmail(e.target.value)}
          error={Boolean(errors.email)} helperText={errors.email} autoComplete="email"
          slotProps={{ htmlInput: { inputMode: 'email' } }} // v9: replaces removed inputProps
        />
        <TextField
          id="ws-seats" name="seats" type="number" label="Initial seats" required fullWidth
          value={seats} onChange={(e) => setSeats(e.target.value)}
          error={Boolean(errors.seats)} helperText={errors.seats ?? 'Whole number from 1 to 500.'}
          slotProps={{ htmlInput: { min: 1, max: 500, step: 1, style: { fontVariantNumeric: 'tabular-nums' } } }}
        />
        <FormControl component="fieldset" error={Boolean(errors.plan)} required>
          <FormLabel component="legend">Billing plan</FormLabel>
          <RadioGroup name="plan" value={plan} onChange={(e) => setPlan(e.target.value as 'starter' | 'team')}>
            <FormControlLabel value="starter" control={<Radio />} label="Starter ($19/month)" />
            <FormControlLabel value="team" control={<Radio />} label="Team ($49/month)" />
          </RadioGroup>
          {errors.plan && <FormHelperText>{errors.plan}</FormHelperText>}
        </FormControl>
        <FormControl error={Boolean(errors.terms)} required>
          <FormControlLabel
            control={
              <Checkbox
                checked={accepted} onChange={(e) => setAccepted(e.target.checked)}
                slotProps={{ input: { 'aria-describedby': errors.terms ? 'ws-terms-err' : undefined } }} // v9: replaces inputProps/inputRef
              />
            }
            label="I agree to the service terms"
          />
          {errors.terms && <FormHelperText id="ws-terms-err">{errors.terms}</FormHelperText>}
        </FormControl>
        <Box>
          {/* Keep Submit enabled so users always get actionable inline errors */}
          <Button type="submit" variant="contained" aria-busy={submitting}>
            {submitting ? 'Creating...' : 'Create workspace'}
          </Button>
        </Box>
      </Stack>
    </Box>
  );
}
```

### Tutorial 2 — Responsive `AppBar` / `Drawer` Shell + `Table` (and `DataGrid` Variant)

Laws enforced: semantic `<nav>` inside `<Drawer>`, fixed `<AppBar>` offset via spacer `<Toolbar />`, `scope="col"` on headers, `tabular-nums` + right-aligned numbers, `TableSortLabel` + v9 `TablePagination` `slotProps.actions`, zero nested cards, MIT-safe `DataGrid` variant (`height`, `pageSize <= 100`, `rowHeader: true`).

```tsx
'use client';

import * as React from 'react';
import AppBar from '@mui/material/AppBar';
import Box from '@mui/material/Box';
import Drawer from '@mui/material/Drawer';
import IconButton from '@mui/material/IconButton';
import List from '@mui/material/List';
import ListItem from '@mui/material/ListItem';
import ListItemButton from '@mui/material/ListItemButton';
import ListItemText from '@mui/material/ListItemText';
import Paper from '@mui/material/Paper';
import Table from '@mui/material/Table';
import TableBody from '@mui/material/TableBody';
import TableCell from '@mui/material/TableCell';
import TableContainer from '@mui/material/TableContainer';
import TableHead from '@mui/material/TableHead';
import TablePagination from '@mui/material/TablePagination';
import TableRow from '@mui/material/TableRow';
import TableSortLabel from '@mui/material/TableSortLabel';
import Toolbar from '@mui/material/Toolbar';
import Typography from '@mui/material/Typography';
import MenuIcon from '@mui/icons-material/Menu';
import { DataGrid, type GridColDef, type GridRowsProp } from '@mui/x-data-grid';

const DRAWER_WIDTH = 220;
interface Invoice { id: string; customer: string; amount: number; status: 'Paid' | 'Pending' | 'Overdue'; }
const INVOICES: Invoice[] = [
  { id: 'INV-1042', customer: 'Northwind Freight', amount: 4280.5, status: 'Paid' },
  { id: 'INV-1043', customer: 'Helios Labs', amount: 1290.0, status: 'Pending' },
  { id: 'INV-1044', customer: 'Harbor Health', amount: 9450.75, status: 'Overdue' },
];
const usd = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' });
const NAV_ITEMS = [
  { label: 'Invoices', href: '/invoices', active: true },
  { label: 'Customers', href: '/customers', active: false },
  { label: 'Settings', href: '/settings', active: false },
];

export function BillingShell() {
  const [mobileOpen, setMobileOpen] = React.useState(false);
  const [order, setOrder] = React.useState<'asc' | 'desc'>('desc');
  const [page, setPage] = React.useState(0);
  const [rowsPerPage, setRowsPerPage] = React.useState(10);
  const sorted = React.useMemo(
    () => [...INVOICES].sort((a, b) => (order === 'asc' ? a.amount - b.amount : b.amount - a.amount)),
    [order],
  );

  const navContent = (
    <>
      <Toolbar /> {/* Spacer matches fixed AppBar height */}
      <Box component="nav" aria-label="Primary navigation" sx={{ p: 1 }}>
        <List disablePadding>
          {NAV_ITEMS.map((item) => (
            <ListItem key={item.href} disablePadding>
              <ListItemButton
                component="a" href={item.href} selected={item.active}
                aria-current={item.active ? 'page' : undefined} sx={{ borderRadius: 1 }}
              >
                <ListItemText primary={item.label} />
              </ListItemButton>
            </ListItem>
          ))}
        </List>
      </Box>
    </>
  );

  return (
    <Box sx={{ display: 'flex', minHeight: '100dvh' }}>
      <AppBar position="fixed" sx={{ zIndex: (t) => (t.vars || t).zIndex.drawer + 1 }}>
        <Toolbar>
          <IconButton
            edge="start" aria-label="Open navigation menu"
            onClick={() => setMobileOpen((p) => !p)} sx={{ mr: 1.5, display: { sm: 'none' } }}
          >
            <MenuIcon />
          </IconButton>
          <Typography variant="h6" component="span" noWrap>Billing</Typography>
        </Toolbar>
      </AppBar>
      <Box component="aside" sx={{ width: { sm: DRAWER_WIDTH }, flexShrink: { sm: 0 } }}>
        <Drawer
          variant="temporary" open={mobileOpen} onClose={() => setMobileOpen(false)}
          sx={{ display: { xs: 'block', sm: 'none' } }}
          slotProps={{ paper: { sx: { width: DRAWER_WIDTH } } }} // v9: replaces PaperProps
        >
          {navContent}
        </Drawer>
        <Drawer
          variant="permanent" open sx={{ display: { xs: 'none', sm: 'block' } }}
          slotProps={{ paper: { sx: (t) => ({ width: DRAWER_WIDTH, boxSizing: 'border-box', borderRight: `1px solid ${(t.vars || t).palette.divider}` }) } }}
        >
          {navContent}
        </Drawer>
      </Box>
      <Box component="main" sx={{ flexGrow: 1, minWidth: 0, p: { xs: 2, sm: 3 } }}>
        <Toolbar /> {/* Spacer prevents heading from hiding under fixed AppBar */}
        <Typography variant="h5" component="h1" sx={{ mb: 2 }}>Invoices</Typography>
        <Paper variant="outlined">
          <TableContainer>
            <Table aria-label="Invoices" size="small">
              <TableHead>
                <TableRow>
                  <TableCell scope="col">Invoice</TableCell>
                  <TableCell scope="col">Customer</TableCell>
                  <TableCell scope="col">Status</TableCell>
                  <TableCell scope="col" align="right" sortDirection={order}>
                    <TableSortLabel active direction={order} onClick={() => setOrder((p) => (p === 'asc' ? 'desc' : 'asc'))}>
                      Amount
                    </TableSortLabel>
                  </TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {sorted.slice(page * rowsPerPage, page * rowsPerPage + rowsPerPage).map((row) => (
                  <TableRow key={row.id} hover>
                    <TableCell sx={{ fontVariantNumeric: 'tabular-nums' }}>{row.id}</TableCell>
                    <TableCell>{row.customer}</TableCell>
                    <TableCell>{row.status}</TableCell>
                    <TableCell align="right" sx={{ fontVariantNumeric: 'tabular-nums' }}>{usd.format(row.amount)}</TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </TableContainer>
          <TablePagination
            component="div" count={sorted.length} page={page} rowsPerPage={rowsPerPage}
            rowsPerPageOptions={[10, 25, 50]} onPageChange={(_, p) => setPage(p)}
            onRowsPerPageChange={(e) => { setRowsPerPage(parseInt(e.target.value, 10)); setPage(0); }}
            slotProps={{ actions: { previousButton: { 'aria-label': 'Previous page' }, nextButton: { 'aria-label': 'Next page' } } }} // v9
          />
        </Paper>
      </Box>
    </Box>
  );
}

// Option B: Swap <Table> for MIT @mui/x-data-grid when sorting/filtering/CSV export are needed
const gridCols: GridColDef<Invoice>[] = [
  { field: 'id', headerName: 'Invoice', width: 120, rowHeader: true },
  { field: 'customer', headerName: 'Customer', flex: 1, minWidth: 180 },
  { field: 'status', headerName: 'Status', width: 120 },
  { field: 'amount', headerName: 'Amount', type: 'number', width: 140, valueFormatter: (v: number) => usd.format(v) },
];

export function InvoicesDataGrid({ rows }: { rows: GridRowsProp<Invoice> }) {
  return (
    <Box sx={{ height: 420, width: '100%' }}> {/* intrinsic height mandatory */}
      <DataGrid
        rows={rows} columns={gridCols}
        initialState={{ pagination: { paginationModel: { page: 0, pageSize: 25 } } }}
        pageSizeOptions={[10, 25, 50, 100]} // MIT limit: max 100 rows/page
        sx={{ '& .MuiDataGrid-cell--textRight': { fontVariantNumeric: 'tabular-nums' } }}
      />
    </Box>
  );
}
```

### Tutorial 3 — Confirmation `Dialog` + External `Snackbar`

Laws enforced: `role="alertdialog"`, `aria-labelledby` + `aria-describedby`, v9 `onClose` `reason` check (replaces removed `disableEscapeKeyDown`), `slotProps.paper` (replaces removed `PaperProps`), **inline `Alert` inside the dialog for failure**, and **`Snackbar` mounted outside `<Dialog>`** (never corner-toast inside a modal).

```tsx
'use client';

import * as React from 'react';
import Alert from '@mui/material/Alert';
import Button from '@mui/material/Button';
import Dialog from '@mui/material/Dialog';
import DialogActions from '@mui/material/DialogActions';
import DialogContent from '@mui/material/DialogContent';
import DialogContentText from '@mui/material/DialogContentText';
import DialogTitle from '@mui/material/DialogTitle';
import Snackbar from '@mui/material/Snackbar';

export function DeleteProjectControl({ projectName, onConfirmDelete }: { projectName: string; onConfirmDelete: () => Promise<void> }) {
  const [dialogOpen, setDialogOpen] = React.useState(false);
  const [pending, setPending] = React.useState(false);
  const [dialogError, setDialogError] = React.useState<string | null>(null);
  const [toastOpen, setToastOpen] = React.useState(false);
  const titleId = React.useId();
  const descId = React.useId();

  // v9: disableEscapeKeyDown was removed; guard `reason` in onClose
  function handleDialogClose(_event: object, reason: 'backdropClick' | 'escapeKeyDown') {
    if (pending && (reason === 'backdropClick' || reason === 'escapeKeyDown')) return;
    setDialogError(null);
    setDialogOpen(false);
  }

  async function handleConfirm() {
    setDialogError(null);
    setPending(true);
    try {
      await onConfirmDelete();
      setDialogOpen(false);
      setToastOpen(true); // transient confirmation only AFTER dialog closes
    } catch (err) {
      setDialogError(err instanceof Error ? err.message : 'Deletion failed. Retry.'); // inline inside modal
    } finally {
      setPending(false);
    }
  }

  return (
    <>
      <Button variant="outlined" color="error" onClick={() => setDialogOpen(true)}>Delete project</Button>
      <Dialog
        open={dialogOpen} onClose={handleDialogClose} role="alertdialog"
        aria-labelledby={titleId} aria-describedby={descId} maxWidth="xs" fullWidth
        slotProps={{ paper: { sx: { p: 0.5 } } }} // v9: replaces removed PaperProps
      >
        <DialogTitle id={titleId}>Delete “{projectName}”?</DialogTitle>
        <DialogContent>
          <DialogContentText id={descId}>
            This removes all environments and deploy history. This cannot be undone.
          </DialogContentText>
          {dialogError && <Alert severity="error" role="alert" sx={{ mt: 2 }}>{dialogError}</Alert>}
        </DialogContent>
        <DialogActions>
          <Button type="button" variant="text" onClick={() => setDialogOpen(false)} disabled={pending}>Cancel</Button>
          <Button type="button" variant="contained" color="error" onClick={handleConfirm} aria-busy={pending} disabled={pending}>
            {pending ? 'Deleting...' : 'Delete project'}
          </Button>
        </DialogActions>
      </Dialog>
      {/* Sibling OUTSIDE <Dialog> — never nest Snackbar inside a Dialog */}
      <Snackbar
        open={toastOpen} autoHideDuration={6000} anchorOrigin={{ vertical: 'bottom', horizontal: 'left' }}
        onClose={(_, reason) => { if (reason !== 'clickaway') setToastOpen(false); }}
      >
        <Alert severity="success" variant="filled" onClose={() => setToastOpen(false)}>Deleted “{projectName}”.</Alert>
      </Snackbar>
    </>
  );
}
```

---

## 5. `WRONG -> RIGHT` Agent Mistakes Table (MUI v9)

| WRONG (Hallucinated / v4–v7) | RIGHT (Material UI v9) | Why It Breaks |
|---|---|---|
| `import Grid from '@mui/material/Grid2'` or `GridLegacy` or `<Grid item xs={12} sm={6}>` | `import Grid from '@mui/material/Grid';` + `<Grid size={{ xs: 12, sm: 6 }}>` | `GridLegacy` & `Grid2` path removed in v7/v9 (`ERR_PACKAGE_PATH_NOT_EXPORTED`); `item`/`xs` ignored in v9 layouts. |
| `<Grid container direction="column" spacing={2}>` | `<Stack spacing={2}>` | `direction="column"` / `"column-reverse"` removed from `Grid` types and validation in v9. |
| `<Box mt={2} p={3} color="primary.main">` / `<Typography paragraph fontWeight={700}>` | `<Box sx={{ mt: 2, p: 3, color: 'primary.main' }}>` / `<Typography sx={{ mb: 2, fontWeight: 700 }}>` | System props removed from `Box`, `Stack`, `Grid`, `Typography`, plus `paragraph` prop removed from `Typography`. |
| `<TextField InputProps={...} inputProps={...} InputLabelProps={...} FormHelperTextProps={...} SelectProps={...} />` | `<TextField slotProps={{ input: ..., htmlInput: ..., inputLabel: ..., formHelperText: ..., select: ... }} />` | Legacy PascalCase/camelCase slot props removed in v9. (`inputRef` stays on `TextField`.) |
| `<Checkbox inputProps={...} inputRef={ref} />` (also `Radio`, `Switch`) | `<Checkbox slotProps={{ input: { ...props, ref } }} />` | `inputProps` and `inputRef` removed on `Checkbox`/`Radio`/`Switch` in v9. |
| `<Dialog PaperProps={...} BackdropComponent={...} TransitionComponent={...} disableEscapeKeyDown />` | `<Dialog slotProps={{ paper: ..., backdrop: ..., transition: ... }} slots={{ backdrop: ..., transition: ... }} onClose={(_, r) => { if (r !== 'escapeKeyDown') close(); }} />` | All removed in v9 (`Modal`, `Drawer`, `Popover`, `Menu`, `Snackbar`, `Tooltip`, `Accordion`, `Autocomplete` follow same `slots`/`slotProps` migration). |
| `<Menu MenuListProps={...}>` or standalone `<MenuItem>` outside `<Menu>`/`<MenuList>` | `<Menu slotProps={{ list: ... }}>` with `MenuItem` inside `Menu`/`MenuList` | `MenuListProps` removed; standalone `MenuItem` (and standalone `Tab` outside `Tabs`) now **throws** at runtime in v9. |
| `<Slider onMouseDown={(e) => e.preventDefault()} />` | `<Slider onPointerDown={(e) => e.preventDefault()} />` | `Slider` switched to pointer events in v9. |
| `<TablePagination backIconButtonProps={...} nextIconButtonProps={...} SelectProps={...} />` | `<TablePagination slotProps={{ actions: { previousButton: ..., nextButton: ... }, select: ... }} />` | Removed in v9. Also `labelDisplayedRows` numbers now localize via `Intl.NumberFormat`. |
| `import ErrorOutlineIcon from '@mui/icons-material/ErrorOutline'` | `import ErrorOutlineIcon from '@mui/icons-material/ErrorOutlineOutlined'` *(or `InfoOutlined`, `ModeEdit`)* | 23 legacy `*Outline` (no `d`) icon exports removed in v9. |
| `import { Delete, Edit } from '@mui/icons-material'` | `import DeleteOutlined from '@mui/icons-material/DeleteOutlined'` | Barrel import massively inflates dev/build transform times. |
| Leaving `AppRouterCacheProvider` out in Next.js App Router | Wrap `<body>` children in `<AppRouterCacheProvider options={{ enableCssLayer: true }}>` | Emotion CSS streams into `<body>` instead of `<head>`, causing FOUC and Tailwind v4 override wars. |
| Using `InitColorSchemeScript` without `suppressHydrationWarning` on `<html>` | `<html lang="en" suppressHydrationWarning>` + `<InitColorSchemeScript attribute="class" />` | Causes React hydration mismatch warning `"Extra attributes from the server"`. |
| `CssVarsProvider` or `typography.fontFamily: 'var(--font-roboto)'` | `ThemeProvider` + `className={roboto.className}` (if using Roboto) or `'var(--font-inter)'` (custom font) | `CssVarsProvider` superseded by `ThemeProvider`. Setting `--font-roboto` breaks MUI's exact-string Roboto kerning check. |
| `sx={(t) => ({ bgcolor: t.palette.mode === 'dark' ? '#000' : '#fff' })}` with `cssVariables: true` | `sx={[{ bgcolor: '#fff' }, (t) => t.applyStyles('dark', { bgcolor: '#000' })]}` + `t.vars` | Branching on `palette.mode` causes SSR dark-mode flicker; use `applyStyles('dark', ...)` and `theme.vars`. |
| Passing `next/link` directly to `<Button component={Link}>` in Next.js 16 RSC | Wrap `next/link` in a `'use client'` file and pass that wrapper | Triggers `Functions cannot be passed directly to Client Components`. |
| Leaving `typography.button.textTransform` default or `MuiOutlinedInput` border `rgba(0,0,0,0.23)` | Set `button: { textTransform: 'none' }` and override `notchedOutline` border to `#64748B` / `#94A3B8` | Default ALL-CAPS hurts scannability; default light border (~1.67:1) fails WCAG SC 1.4.11 (3:1). |
| `focusVisible: { outline: 'none', boxShadow: '...' }` | `focusVisible: { outlineColor: 'transparent', boxShadow: '...' }` | `outline: 'none'` erases focus rings in Windows High Contrast / `forced-colors` mode. |
| `<DataGrid rows={r} columns={c} pageSizeOptions={[200]} />` with no parent height | Parent `<Box sx={{ height: 420, width: '100%' }}>` + `pageSize <= 100` (MIT) | Collapses to 0px height; `pageSize > 100` throws licensing error on MIT DataGrid. |
| Adopting Pigment CSS (`@mui/material-pigment-css`) as new default | Stay on Emotion + `cssVariables: true` | Pigment CSS is officially paused in alpha; Turbopack unsupported. |
| Nesting `<Snackbar>` inside `<Dialog>` or passing `vars` into `createTheme({ vars: ... })` | Put `<Snackbar>` as sibling outside `<Dialog>`; show inline `<Alert>` inside dialogs; never pass `vars` to `createTheme` | Toasts over modals get hidden/escape-trapped; `theme.vars` is autogenerated and reserved. |
| `npx @mui/codemod@latest` grid codemod while still importing `GridLegacy` | Rename import to `@mui/material/Grid` first, then run codemod *(v7 grid codemod name `UNVERIFIED` here — check `mui.com/material-ui/migration/upgrade-to-grid-v2/`)* | Codemod skips files still importing `@mui/material/GridLegacy`. |

### Official v9 Migration Codemods (verified from `upgrade-to-v9.md`)

```bash
# Run on source folder after upgrading @mui/* packages to 9.x
npx @mui/codemod@latest v9.0.0/system-props src
for c in text-field-props checkbox-props radio-props switch-props dialog-props drawer-props \
  modal-props menu-props popover-props snackbar-props tooltip-props tabs-props \
  table-pagination-props accordion-props alert-props alert-classes avatar-props autocomplete-props \
  badge-props button-classes chip-classes dialog-classes drawer-classes filled-input-props \
  input-props pagination-item-props pagination-item-classes rating-props select-classes \
  slider-props slider-classes table-sort-label-classes toggle-button-group-classes \
  typography-props accordion-summary-classes; do npx @mui/codemod@latest "deprecations/$c" src; done
```

---

## 6. Source URL Index (Fetched Only)

- **Core install, migration & Next.js**
  - `https://mui.com/material-ui/getting-started/installation/`
  - `https://mui.com/material-ui/migration/upgrade-to-v9.md`
  - `https://mui.com/material-ui/integrations/nextjs.md`
  - `https://mui.com/blog/2026-and-beyond/` *(Pigment CSS, Joy UI, Toolpad, MUI Sync paused/on-hold status)*
  - `https://mui.com/blog/introducing-material-ui-v9/` *(v7→v9 jump, `color-mix()`, Base UI recipes, `sx` perf)*
  - `https://raw.githubusercontent.com/mui/material-ui/v9.6.0/packages/mui-material/package.json`
  - `https://raw.githubusercontent.com/mui/material-ui/master/skills/material-ui-styling/AGENTS.md`
  - `https://raw.githubusercontent.com/mui/material-ui/master/skills/material-ui-theming/AGENTS.md`
- **Core v9.6.0 `llms.txt` & theming/API docs**
  - `https://llms.mui.com/material-ui/9.6.0/llms.txt`
  - `https://llms.mui.com/material-ui/9.6.0/all-components.md`
  - `https://llms.mui.com/material-ui/9.6.0/customization/typography.md`
  - `https://llms.mui.com/material-ui/9.6.0/customization/shape.md`
  - `https://llms.mui.com/material-ui/9.6.0/customization/css-layers.md`
  - `https://llms.mui.com/material-ui/9.6.0/customization/focus-visible.md`
  - `https://llms.mui.com/material-ui/9.6.0/customization/css-theme-variables/native-color.md`
  - `https://mui.com/material-ui/customization/css-theme-variables/configuration.md`
  - `https://llms.mui.com/material-ui/9.6.0/experimental-api/enhance-density.md`
  - `https://llms.mui.com/material-ui/9.6.0/about-the-lab.md`
  - `https://llms.mui.com/material-ui/9.6.0/transitions.md`
  - `https://llms.mui.com/material-ui/9.6.0/react-text-field.md`
  - `https://llms.mui.com/material-ui/9.6.0/api/text-field.md`
  - `https://llms.mui.com/material-ui/9.6.0/react-dialog.md`
  - `https://llms.mui.com/material-ui/9.6.0/react-snackbar.md`
  - `https://llms.mui.com/material-ui/9.6.0/react-grid.md`
  - `https://llms.mui.com/material-ui/9.6.0/react-tooltip.md`
  - `https://llms.mui.com/material-ui/9.6.0/react-number-field.md`
  - `https://llms.mui.com/material-ui/9.6.0/react-menubar.md`
  - `https://llms.mui.com/material-ui/9.6.0/react-drawer.md`
  - `https://llms.mui.com/material-ui/9.6.0/react-app-bar.md`
  - `https://llms.mui.com/material-ui/9.6.0/react-card.md`
  - `https://llms.mui.com/material-ui/9.6.0/react-table.md`
  - `https://raw.githubusercontent.com/mui/material-ui/v9.6.0/packages/mui-material/src/styles/createTypography.js`
  - `https://raw.githubusercontent.com/mui/material-ui/v9.6.0/packages/mui-material/src/styles/shadows.js`
  - `https://raw.githubusercontent.com/mui/material-ui/v9.6.0/packages/mui-material/src/styles/createPalette.js`
  - `https://raw.githubusercontent.com/mui/material-ui/v9.6.0/packages/mui-material/src/OutlinedInput/OutlinedInput.js`
- **MUI X v9 & pricing**
  - `https://mui.com/x/llms.txt`
  - `https://mui.com/x/react-data-grid/quickstart.md`
  - `https://mui.com/x/react-data-grid/pagination.md`
  - `https://mui.com/x/react-date-pickers/quickstart.md`
  - `https://mui.com/x/react-charts/quickstart.md`
  - `https://mui.com/pricing/`
  - `https://raw.githubusercontent.com/mui/mui-x/HEAD/packages/x-data-grid/package.json`

*(Also fetched `https://mui.com/material-ui/all-components.md` — empty category bodies, superseded by `llms.mui.com/material-ui/9.6.0/all-components.md`; `https://mui.com/llms.txt` and `https://llms.mui.com/llms.txt` returned 404.)*
