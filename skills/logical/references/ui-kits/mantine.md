# Mantine v9 Reference Manual

Verified as of Dec 2026 — check local `package.json` / `node_modules` docs / official `llms.txt` before assuming newer APIs.

> **Companion guides (read alongside this manual):** [ui-unslop-workflow.md](../ui-unslop-workflow.md) (de-slop/redesign passes) · [design-md-contract.md](../design-md-contract.md) + [DESIGN.template.md](../../resources/DESIGN.template.md) (lock tokens) · [component-catalog.md](../component-catalog.md) + [confused-pairs.md](../confused-pairs.md) (widget choice) · [microcopy-and-noise.md](../microcopy-and-noise.md) (Delete Test) · [accessibility-semantics.md](../accessibility-semantics.md) · [responsive-layout.md](../responsive-layout.md) · [modern-web-platform-and-perf.md](../modern-web-platform-and-perf.md) · [runtime-verification.md](../runtime-verification.md) · [systematic-debugging.md](../systematic-debugging.md) · [convergence-protocol.md](../convergence-protocol.md) (zero-finding stop) · [open-source-ui-kits.md](../open-source-ui-kits.md) (other kits).

| Field | Value |
|---|---|
| Current stable | **Mantine `9.9.2`** (released 2026-12-24; `9.0.0` released 2026-03-31) |
| License | MIT (all `@mantine/*` packages and dependencies) |
| Runtime / peer floor | **React `19.2+`** · **Node.js `22+`** (since `9.6.0`) · Tiptap `3+` (`@mantine/tiptap`) · Recharts `3+` (`@mantine/charts`) · `dayjs` (`@mantine/dates`, `@mantine/schedule`) · `embla-carousel@^8.5.2` + `embla-carousel-react@^8.5.2` (`@mantine/carousel`, `@mantine/lightbox`) · `react-dropzone` `20` (`@mantine/dropzone`, since `9.6.0`) |
| Browser support | Chromium `108+`, Firefox `101+`, Safari `15.4+` (`:where()` and `@layer` require Chromium `99+`, Firefox `97+`, Safari `15.4+`; no IE) |
| Styling engine | **Zero runtime CSS-in-JS** — precompiled static CSS Modules (`@mantine/*/styles.css` or `@layer mantine`-wrapped `@mantine/*/styles.layer.css`). No Emotion, no `createStyles`, no `sx` prop (removed in v7). |
| PostCSS | `postcss-preset-mantine` is **not** required to consume shipped `styles.css`. Install it only when authoring `.module.css` using Mantine functions/mixins (`rem()`, `em()`, `light-dark()`, `@mixin dark`, `@mixin hover`, `$mantine-breakpoint-*`). |
| Official LLM index | `https://mantine.dev/llms.txt` (consolidated: `https://mantine.dev/llms-full.txt`; `@mantine/mcp-server` indexes 406 doc pages since `9.7.0`) |
| Pre-release trap | **Mantine v10 alpha exists at `alpha.mantine.dev` as of Dec 2026** (OKLCH default palettes, uncontrolled `useForm` default, `form.key` removed). Do **not** paste v10 alpha APIs into v9 projects. |

---

## 1. Quick Setup & De-Defaulting

### 1.1 Install

```bash
npm install @mantine/core @mantine/hooks @mantine/form
# Add only what you use (peer deps included):
npm install @mantine/dates dayjs @mantine/schedule          # dates & scheduling
npm install @mantine/notifications @mantine/modals @mantine/spotlight @mantine/dropzone @mantine/nprogress
npm install @mantine/charts recharts                        # Recharts 3+
npm install @mantine/code-highlight shiki                   # or highlight.js
npm install @mantine/tiptap @tiptap/react @tiptap/pm @tiptap/extension-link @tiptap/starter-kit  # Tiptap 3+
npm install @mantine/carousel @mantine/lightbox embla-carousel@^8.5.2 embla-carousel-react@^8.5.2
npm install @mantine/emoji @emoji-mart/data emojibase-data
npm install -D postcss postcss-preset-mantine postcss-simple-vars  # only for Mantine PostCSS mixins
```

### 1.2 `postcss.config.cjs` (optional unless writing Mantine mixins)

```js
module.exports = {
  plugins: {
    'postcss-preset-mantine': {},
    'postcss-simple-vars': {
      variables: {
        'mantine-breakpoint-xs': '36em', 'mantine-breakpoint-sm': '48em',
        'mantine-breakpoint-md': '62em', 'mantine-breakpoint-lg': '75em',
        'mantine-breakpoint-xl': '88em',
      },
    },
  },
};
```

- `autoRem: true` converts `px` properties to `calc(x * var(--mantine-scale))` automatically, except inside `@media`, `calc()`, `var()`, `clamp()`, `url()`, `content`, `rgb()/hsl()`.
- `light-dark(a, b)` does **not** work on `:root`/`html`; use `@mixin light-root` and `@mixin dark-root`.

### 1.3 CSS Import Order & `@layer mantine`

`@mantine/hooks`, `@mantine/form`, and `@mantine/modals` ship **no** CSS file. Every other package requires a CSS import **after** `@mantine/core`.

```tsx
// Standard apps (Vite, React Router, controlled bundler order):
import '@mantine/core/styles.css';           // 1. ALWAYS first
import '@mantine/dates/styles.css';          // 2. Companion packages after core
import '@mantine/notifications/styles.css';
import '@mantine/spotlight/styles.css';
import '@mantine/dropzone/styles.css';
import '@mantine/charts/styles.css';
import '@mantine/code-highlight/styles.css';
import '@mantine/tiptap/styles.css';
import '@mantine/schedule/styles.css';
import '@mantine/carousel/styles.css';
import '@mantine/lightbox/styles.css';
import '@mantine/emoji/styles.css';
import '@mantine/nprogress/styles.css';
import './app.css';                        // 3. App overrides LAST
```

**CSS Layers + Tailwind v4** (recommended for Next.js where bundler CSS order is not guaranteed):

```css
/* app/globals.css — drop-in replacement; NEVER import both styles.css and styles.layer.css */
@layer theme, base, mantine, components, utilities;

@import 'tailwindcss';
@import '@mantine/core/styles.layer.css';
@import '@mantine/dates/styles.layer.css';
/* Keep Tailwind v4 preflight ON: @layer base loses to @layer mantine; utilities beat mantine. */
/* Do NOT look for corePlugins: { preflight: false } — removed in Tailwind v4. */

/* Sync Tailwind dark: variant to Mantine's color scheme attribute */
@custom-variant dark (&:where([data-mantine-color-scheme=dark], [data-mantine-color-scheme=dark] *));
```

- Per-component CSS optimization (`@mantine/core` only): always import `baseline.css`, `default-css-variables.css`, `global.css` first, then dependency styles before dependents (e.g., `UnstyledButton.css` before `Button.css`).
- Unlayered app `.module.css` always beats `@layer mantine`, regardless of import order.
- Reported edge case: combining `globals.layer.css` + `NuqsAdapter` with `ColorSchemeScript` in Next.js App Router has a documented repro (`stefan-girlich/mre--nuqs-mantine-layer-order-issue`) where layer ordering can drop; verify computed specificity in DevTools if using `nuqs`.

### 1.4 Next.js App Router Setup

```tsx
// app/layout.tsx
import '@mantine/core/styles.layer.css';
import '@mantine/notifications/styles.layer.css';

import { ColorSchemeScript, MantineProvider, mantineHtmlProps } from '@mantine/core';
import { Notifications } from '@mantine/notifications';
import { theme } from './theme';

export const metadata = {
  title: 'Workspace',
  description: 'Operational dashboard',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    // mantineHtmlProps = { suppressHydrationWarning: true, 'data-mantine-color-scheme': 'light' }
    <html lang="en" {...mantineHtmlProps}>
      <head>
        {/* Match defaultColorScheme on ColorSchemeScript and MantineProvider or FART occurs */}
        <ColorSchemeScript defaultColorScheme="auto" />
      </head>
      <body>
        <MantineProvider theme={theme} defaultColorScheme="auto">
          {/* Sibling to children — NEVER wrap children inside <Notifications> */}
          <Notifications position="bottom-right" />
          {children}
        </MantineProvider>
      </body>
    </html>
  );
}
```

- **Pages Router:** render `<ColorSchemeScript defaultColorScheme="auto" />` + `{...mantineHtmlProps}` in `pages/_document.tsx`; wrap `<Component />` with `<MantineProvider>` in `pages/_app.tsx`.
- **Tree-shaking (`next.config.mjs`):** `experimental: { optimizePackageImports: ['@mantine/core', '@mantine/hooks'] }`.
- **RSC / compound components:** Mantine components require context and ship `'use client'` at package entrypoints. Dot-notation subcomponents (`<Popover.Target>`) **throw in Server Components** — either add `'use client'` or import flat names (`PopoverTarget`, `PopoverDropdown`).
- **CSP nonces:** pass `nonce="..."` to `<ColorSchemeScript>` and `getStyleNonce={() => nonce}` to `<MantineProvider>`.
- **Disabled JS:** manually set `data-mantine-color-scheme="light"` on `<html>`.
- **Color scheme toggle in JS:** read `useComputedColorScheme('light', { getInitialValueInEffect: true })` (always `'light' | 'dark'`), not `useMantineColorScheme().colorScheme` (can be `'auto'`). For icons/elements in SSR, hide with `@mixin light` / `@mixin dark` or `lightHidden` / `darkHidden` props to avoid hydration mismatch.
- **No Astro / non-React:** Astro lacks shared React context across islands; Mantine is React-only.

### 1.5 De-Defaulted `MantineProvider` Theme

Default Mantine v9 ships **system fonts**, Open Color **`blue` (`#228be6`)**, `defaultRadius: 'md'` (`8px`, changed from `'sm'`/`4px` in v8), `defaultGradient: { from: 'blue', to: 'cyan', deg: 45 }`, `respectReducedMotion: false`, and `autoContrast: false`. Override all six at project start:

```tsx
// theme.ts — overrides stock system fonts, Open Color #228be6, 'md' radius, blue->cyan gradient, motion & contrast
import { Button, createTheme, type DefaultMantineColor, type MantineColorsTuple, virtualColor } from '@mantine/core';

const forest: MantineColorsTuple = [ // >= 10 shades required (0 = lightest, 9 = darkest); OKLCH/hex/rgb/hsl valid
  '#edf5f0', '#d4e6db', '#a9ccb8', '#7bb093', '#549773',
  '#39835c', '#2a6f4b', '#205b3d', '#184930', '#113724',
];
const amber: MantineColorsTuple = [
  '#fdf6e7', '#f7e6c1', '#efd394', '#e6be63', '#dda93c',
  '#cb9223', '#a97618', '#865b12', '#64430d', '#442d09',
];

export const theme = createTheme({
  colors: { forest, amber, brand: virtualColor({ name: 'brand', light: 'forest', dark: 'amber' }) },
  primaryColor: 'forest',                // key of theme.colors only — never a hex string
  primaryShade: { light: 6, dark: 7 },
  fontFamily: 'var(--font-body), system-ui, sans-serif',
  fontFamilyMonospace: 'var(--font-mono), ui-monospace, SFMono-Regular, Menlo, monospace',
  headings: { fontFamily: 'var(--font-display), var(--font-body), system-ui, sans-serif', fontWeight: '600', textWrap: 'balance' },
  defaultRadius: 'xs',                   // v9 default is 'md' (8px)
  defaultGradient: { from: 'forest.7', to: 'forest.5', deg: 135 },
  respectReducedMotion: true,            // default is false — always flip to true
  autoContrast: true,                    // adjusts filled text color at luminanceThreshold (0.3)
  focusRing: 'auto',                     // :focus-visible ring; never set 'never'
  cursorType: 'pointer',                 // opt-in pointer cursor on Checkbox/Radio/Switch
  components: { Button: Button.extend({ defaultProps: { variant: 'filled' } }) },
});

type ExtendedColors = 'forest' | 'amber' | 'brand' | DefaultMantineColor;
declare module '@mantine/core' {
  export interface MantineThemeColorsOverride { colors: Record<ExtendedColors, MantineColorsTuple>; }
}
```

- **SC 1.4.11 (>=3:1 control borders):** default subtle input/card borders can sit below `3:1` against light/dark backgrounds. In your global stylesheet (unlayered or after `@layer mantine`), darken `--mantine-color-default-border` or override `.mantine-Input-input` / `.mantine-Checkbox-input` / `.mantine-Radio-radio` borders with a `>=3:1` border shade (e.g., `var(--mantine-color-gray-6)` on light) and verify with Playwright / contrast checks.
- **Single-color tuple:** `colorsTuple('#184930')` repeats one hex across 10 indices (use only for flat black/white or exact solid tokens).
- **Dynamic palette generation:** `@mantine/colors-generator` (`generateColors(hex)`) + `chroma-js`; docs warn light hues (yellow/teal/orange) can lose contrast — prefer precomputed 10-shade tuples.

### 1.6 v8 → v9 Breaking Changes & Late-2026 Release Traps

| Area | v8 / Old | v9 (`9.0.0`–`9.9.2`) |
|---|---|---|
| Peer deps | React 18/19, Tiptap 2, Recharts 2, Node 20 | **React `19.2+`**, **Tiptap `3+`**, **Recharts `3+`**, **Node `22+`** (v9.6.0) |
| `Text` / `Anchor` | `color="red"` | Removed — use style prop **`c="red"`** |
| `TypographyStylesProvider` | `import { TypographyStylesProvider }` | Renamed to **`Typography`** |
| `Collapse` | `in={opened}` | Renamed to **`expanded={opened}`** (+ horizontal orientation added) |
| `Spoiler` | `initialState={false}` | Renamed to **`defaultExpanded={false}`** |
| `Grid` | `gutter="xl"` + `overflow="hidden"` | **`gap="xl"`** (`rowGap`/`columnGap`); native CSS gap, remove `overflow="hidden"` |
| `Popover` / `Tooltip` | `positionDependencies={[a, b]}` | Removed — position recalculates automatically |
| `defaultRadius` | `'sm'` (`4px`) | **`'md'` (`8px`)** — set explicitly to keep `'sm'` |
| `light` variant CSS vars | Transparent tints | **Solid color values** (opt back via `cssVariablesResolver={v8CssVariablesResolver}`) |
| `@mantine/form` resolvers | `zodResolver(schema)` | Removed — use **`schemaResolver(schema, { sync: true })`** (Standard Schema: Zod v4, Valibot, ArkType) |
| `useForm` 2nd generic | Transform function type | **Transformed output type**: `useForm<Values, TransformedValues>` |
| `@mantine/form` `isInRange` (9.8.2) | Accepted `NaN` / `Infinity` | Rejects non-finite range bounds |
| `useLocalStorage` / `useSessionStorage` | Typed as `string` w/o default | Typed as **`string \| undefined`** w/o `defaultValue` (same for `read*StorageValue`) |
| `useHeadroom` | Returned `boolean` | Returns **`{ pinned, scrollProgress }`** |
| `useFullscreen` | Single hook | Split: **`useFullscreenElement`** and **`useFullscreenDocument`** |
| `useMouse` | Document or ref | Split: **`useMouse`** (element ref) and **`useMousePosition`** (document) |
| `useMutationObserver` | 3rd arg external element | Callback ref only; use **`useMutationObserverTarget`** for external elements |
| Renamed hook types | `UseScrollSpyReturnType`, `StateHistory`, `OS` | `UseScrollSpyReturnValue`, `UseStateHistoryValue`, `UseOSReturnValue` |
| `keepMounted` | `display: none` | Uses **React 19 `<Activity>`** (`Transition`, `Collapse`, `Tabs.Panel`, `Stepper`, `Tree`, `ActionBar` in 9.7.0) — hidden subtree effects pause; pass `keepMountedMode="display-none"` (or `transitionProps={{ keepMountedMode: 'display-none' }}` on `ActionBar`) to revert |
| Hook event stability | Manual `useCallback` needed | `usePageLeave`, `useWindowEvent`, `useHotkeys`, `useClickOutside`, `useCollapse` use React 19 **`useEffectEvent`** |
| `Notifications` `pauseResetOnHover` | Default `'notification'` | Default **`'all'`** (hover pauses all visible timers); set `pauseResetOnHover="notification"` to revert |
| `Dropzone` (9.6.0) | `react-dropzone` < 20 | **`react-dropzone` `20`**: `maxFiles` sends accepted files to `onDrop` and excess to `onReject`; `FileWithPath.path` & `relativePath` required; `getFilesFromEvent` receives `DropEvent \| FileSystemFileHandle[]` |
| Lint/format config (9.5.0) | `eslint-config-mantine` | Replaced by **`oxc-config-mantine`** (`oxlint` + `oxfmt`) |

---

## 2. Complete Component Catalog

All `@mantine/core` components (130 total in `mantine.dev/llms.txt` as of `9.9.2`) import from `'@mantine/core'`.

### 2.1 `@mantine/core` — All 130 Components by Category

#### Layout & Shell (14)

| Component | Key Props / Subcomponents | Gotchas & `Not for X: use Y` |
|---|---|---|
| `AppShell` | `header`, `navbar`, `aside`, `footer`, `layout`, `mode`, `padding`, `resize` (v9.7), `withBorder`, `offsetScrollbars`; `.Header`, `.Navbar`, `.Aside`, `.Footer`, `.Main`, `.Section` (`grow`); `useAppShellResize` | Never nest `<main>` inside `AppShell.Main`. With `resize` or `mode="static"`, `--app-shell-*` vars sit on root, unavailable in portaled `Modal`/`Drawer`. Localize English default resize `aria-label`s (`Resize navbar`, etc.). |
| `Box` | Polymorphic `component`, style props (`m`, `p`, `c`, `bg`, `fz`, `fw`, `ta`, `hiddenFrom`, `visibleFrom`, `lightHidden`, `darkHidden`) | Base primitive for all components. Not for interactive actions: use `Button` / `UnstyledButton`. |
| `Center` | `inline` | Flex centering helper. |
| `Container` | `size`, `fluid` | Centered max-width wrapper. |
| `Flex` | `direction`, `gap`, `align`, `justify`, `wrap` | Low-level flex layout. Not for simple horizontal rows: use `Group`; vertical stacks: use `Stack`. |
| `Grid` | `gap` (v9, was `gutter`), `rowGap`, `columnGap`, `columns`, `grow`, `align`, `justify`; `.Col` (`span`, `offset`, `order`) | Native CSS `gap`; no `overflow="hidden"` needed. Not for equal-width auto columns: use `SimpleGrid`. |
| `Group` | `justify`, `align`, `gap`, `wrap`, `grow`, `preventGrowOverflow` | Horizontal flex row. |
| `SimpleGrid` | `cols` (responsive object), `spacing`, `verticalSpacing`, `type="container"` | Equal-column CSS Grid (supports container queries). |
| `Space` | `h`, `w` | Spacer element. Prefer `gap` on `Stack`/`Group`/`Flex`. |
| `Splitter` *(v9.3)* | `.Pane` (`defaultSize`, `min`, `max` — CSS units since v9.4), `.Resizer`, `resetOnDoubleClick` | Resizable split panes; paired hook `useSplitter`. |
| `Stack` | `align`, `justify`, `gap` | Vertical flex column. |
| `Affix` | `position`, `zIndex`, `withinPortal` | Fixed-position portaled wrapper (build FABs with `Affix` + `ActionIcon`). |
| `Divider` | `orientation`, `label`, `labelPosition`, `variant` | Visual rule / labeled section break. |
| `FloatingWindow` *(v9.0)* | `initialPosition`, `excludeDragHandleSelector`, `constrainToViewport`, `dimensions` (v9.5), `.ResizeHandle` (v9.5) | Draggable panel; backed by `useFloatingWindow`. Not for blocking decisions: use `Modal`. |

#### Inputs & Forms (25)

| Component | Key Props / Subcomponents | Gotchas & `Not for X: use Y` |
|---|---|---|
| `Input` | `loading` / `loadingPosition` (v9.0), `success` (v9.4), `error`, `leftSection`, `rightSection`; `.Wrapper`, `.Label`, `.Description`, `.Error`, `.Placeholder`, `.ClearButton` | Base input primitive. Native `required` works on native inputs (`TextInput`, `Textarea`, `NativeSelect`), **not** custom UI inputs (`Select`, `MultiSelect`, `Slider`, `DatePicker`). |
| `TextInput` | `label`, `description`, `error`, `withAsterisk`, `loading`, `success`, `leftSection`, `rightSection` | Always set visible `label` (or `aria-label` when paired with external label). |
| `Textarea` | `autosize`, `minRows`, `maxRows`, `bottomSection` (v9.3) | Multi-line text. |
| `PasswordInput` | `visible`, `onVisibilityChange`, `visibilityToggleFocusable` (v9.6) | Includes reveal button. |
| `NumberInput` | `min`, `max`, `step`, `smallStep`/`largeStep` (v9.9), `decimalScale`, `allowNegative`, `prefix`, `suffix`, `thousandSeparator` | Empty state is `''` (type `number \| string`), not `null`. Add `tabular-nums` style for aligned numeric entry. |
| `PinInput` | `length`, `type`, `oneTimeCode`, `mask`, `inputMode` | OTP / PIN verification codes. |
| `MaskInput` *(v9.1)* | `mask`, `resetRef`, `onChangeRaw` (v9.2) | Pattern-masked text; backed by `useMask`. |
| `PhoneInput` *(v9.8)* | `withExtension` (v9.9) | International phone input + country selector. |
| `JsonInput` | `validationError`, `formatOnBlur`, `autosize` | JSON textarea with parse validation. Not for read-only JSON inspection: use `JsonViewer` (`@mantine/code-highlight`). |
| `Mentions` *(v9.8)* | `.Mention` | `@`-mention textarea with suggestions dropdown. |
| `Checkbox` | `label`, `checked`, `indeterminate`, `variant="light"` (v9.7); `.Group` (`maxSelectedValues`, `name`, `hiddenInputValuesSeparator`), `.Card`, `.Indicator` | Deferred opt-in or multi-select. With `useForm`: pass `{ type: 'checkbox', withError: true }` so errors display! With `Tooltip`: set `refProp="rootRef"`. |
| `Radio` | `label`, `value`, `variant="light"` (v9.7); `.Group`, `.Card`, `.Indicator` | 2–5 mutually exclusive deferred choices. With `useForm`: `{ type: 'radio', value: '...' }`. |
| `Switch` | `label`, `onLabel`, `offLabel`, `thumbIcon`, `withThumbIndicator`, `readOnly`, `labelPosition`; `.Group` (`maxSelectedValues`, `name`, `hiddenInputValuesSeparator`) | **Immediate-effect** binary toggle only (`input[type="checkbox"]`). **Not for deferred form saves**: use `Checkbox`. Always set `label` or `aria-label`. With `Tooltip`: set `refProp="rootRef"`. |
| `Chip` | `checked`, `multiple`, `value`, `variant`; `.Group` | Inline filter/selection pill toggles. |
| `Fieldset` | `legend`, `disabled`, `variant` | Native `<fieldset>` — `disabled` disables all nested inputs in one prop. |
| `FileButton` | `onChange`, `accept`, `multiple`, `resetRef` | Render-prop trigger for native file dialog. See FAQ `q-file-button-in-menu.md` when nesting inside `Menu`. |
| `FileInput` | `accept`, `multiple`, `clearable`, `clearSectionMode` (v9.0), `valueComponent` | Form-styled file picker. Not for drag-and-drop zones: use `Dropzone` (`@mantine/dropzone`). |
| `ColorInput` | `format`, `swatches`, `eyeDropperIcon`, `disallowInput` | Hex/RGB/HSL/OKLCH text + swatch popover. |
| `ColorPicker` | `format`, `swatches`, `name`, `hiddenInputProps` (v9.0), `fullWidth` | Inline color picker surface. |
| `ColorWheel` *(v9.9)* | circular hue selector | Use with `ColorPicker` / custom pickers. |
| `AlphaSlider` / `HueSlider` | `value`, `onChange`, `color` (`AlphaSlider`) | Channel sliders (`0–1` alpha, `0–360` hue) for color pickers. (2 components.) |
| `AngleSlider` | `value`, `onChange`, `size`, `formatLabel` | `0–360°` circular angle input. |
| `Slider` / `RangeSlider` | `min`, `max`, `step`, `largeStep` (v9.9), `marks`, `label`, `startPointValue` (`Slider`, v9.1) | Numeric value / min-max range sliders. (2 components.) |
| `Rating` | `count`, `fractions`, `readOnly`, `value`, `onChange` | Star rating input or display. |

#### Buttons & Actions (8)

| Component | Key Props / Subcomponents | Gotchas & `Not for X: use Y` |
|---|---|---|
| `Button` | `variant` (`filled`, `light`, `outline`, `subtle`, `default`, `transparent`, `white`, `gradient`), `color`, `autoContrast`, `loading`, `leftSection`, `rightSection`, `fullWidth`, `component`; `.Group`, `.GroupSection` | Max 1 primary (`filled`) per view. For links/routes, pass `component="a"` or `component={Link}` + `href`. |
| `ActionIcon` | Same variants/color props as `Button`; `size`, `loading`; `.Group`, `.GroupSection` | Icon-only button — **always pass `aria-label`**. |
| `CloseButton` | `size`, `icon`, `aria-label` | Dismiss button; **always pass `aria-label`**. |
| `CopyButton` | `value`, `timeout`, render-prop `({ copied, copy })` | Clipboard copy state wrapper. |
| `DownloadTrigger` *(v9.9)* | client-side file download trigger | Wrap a button/action for Blob/data downloads. |
| `Toggle` *(v9.7)* | active/inactive toggleable button | Toolbar/stateful toggle buttons. |
| `Toolbar` *(v9.7)* | accessible toolbar + toggle groups + roving tabindex | Desktop-style editor/filter toolbars. |
| `UnstyledButton` | polymorphic `component` | Reset `<button type="button">` primitive. **Never** use `<div onClick>`. |

#### Selection, Combobox & Pickers (11)

| Component | Key Props / Subcomponents | Gotchas & `Not for X: use Y` |
|---|---|---|
| `NativeSelect` | `data`, `label`, `error`, `leftSection` | Native `<select>` (works with native HTML `required` & mobile OS pickers). Not for 1–4 options: use plain text / `Radio.Group`; not for >15: use `Select searchable` / `Combobox`. |
| `Select` | `data`, `value`, `onChange(value, option)`, `searchable`, `clearable`, `clearSectionMode`, `allowDeselect`, `nothingFoundMessage`, `autoSelectOnBlur`, `openOnFocus`, `filter`, `renderOption`, `floatingHeight="viewport"` (v9.3) | `onChange` passes **`(value \| null, option \| null)`**, NOT a DOM event! Without `nothingFoundMessage`, empty search hides the dropdown. `autoSelectOnBlur`/`openOnFocus` require `searchable`. Not for free text: use `Autocomplete`. |
| `MultiSelect` | `data`, `value: string[]`, `onChange`, `searchable`, `clearable`, `clearSectionMode`, `renderPill` (v9.0), `withPillsReorder` (v9.2), `maxValues`, `hidePickedOptions`, `floatingHeight="viewport"` | Fixed-option multi-select. Placeholder stays visible with values (override via FAQ CSS if unwanted). Not for free-form tags: use `TagsInput`. |
| `Autocomplete` | `data: string[]`, `value`, `onChange(value: string)`, `clearable`, `clearSectionMode`, `floatingHeight="viewport"` | Free-text input with suggestions; **preserves arbitrary text on blur**. Does **not** support `{ value, label }` objects — use `Select` when label ≠ value. |
| `TagsInput` | `data`, `value: string[]`, `onChange`, `renderPill` (v9.0), `withPillsReorder` (v9.2), `splitChars`, `acceptValueOnBlur`, `maxTags`, `floatingHeight="viewport"` | Free-form + suggested tag list. Same `value === label` constraint as `Autocomplete`. |
| `Combobox` | `store` (`useCombobox`), `onOptionSubmit`, `floatingHeight="viewport"`; `.Target`, `.Dropdown`, `.Options`, `.Option`, `.Search`, `.Empty`, `.Group`, `.Footer`, `.Header`, `.Chevron`, `.EventsTarget` | Headless/composable base for custom selects, async search, and command lists. |
| `ComboboxPopover` *(v9.4)* | `.Target`, `.Dropdown` | Combobox dropdown anchored to any button. |
| `PillsInput` | `.Field` | Base input wrapper for custom pill/tag inputs. |
| `Cascader` *(v9.5)* | hierarchical column path picker | Multi-column cascading selection (e.g., region/category trees). |
| `TreeSelect` *(v9.2)* | single, multiple, checkbox cascade modes; `renderPill` (v9.7) | Hierarchical dropdown picker. |
| `SegmentedControl` | `data`, `value`, `onChange`, `orientation`, `fullWidth`, `color` | 2–5 immediate view/mode switches. **Cannot have empty/deselected value** (auto-selects first item); use `Radio`/`Checkbox` if empty is needed. Not for distinct page routes: use `Tabs` / links. |

#### Navigation (8)

| Component | Key Props / Subcomponents | Gotchas & `Not for X: use Y` |
|---|---|---|
| `Anchor` | `href`, `underline`, `c` (v9 — `color` removed!), `component` | Styled `<a>` link. Use for URLs/routes/`#anchors`, never JS-only actions. |
| `Breadcrumbs` | `separator`, `separatorMargin` | Path hierarchy links. |
| `Burger` | `opened`, `onClick`, `size`, `hiddenFrom` | Mobile nav toggle button — **always pass `aria-label`**. |
| `NavLink` | `label`, `description`, `leftSection`, `rightSection`, `active`, `href`, `childrenOffset`, `defaultOpened`, `component` | Sidebar nav item (supports nested accordion links). |
| `Pagination` | `total`, `value`, `onChange`, `layout="responsive"` (v9.3), `siblings`, `boundaries`; `.Root`, `.Items`, `.Previous`, `.Next`, `.First`, `.Last`, `.Dots` | Server/table page navigation; paired hook `usePagination`. |
| `Stepper` | `active`, `onStepClick`, `orientation`, `keepMounted` (v9.0, uses `<Activity>`); `.Step`, `.Completed` | Multi-step wizard progress. |
| `Tabs` | `value`, `defaultValue`, `onChange`, `orientation`, `keepMounted`, `keepMountedMode` (v9.1); `.List`, `.Tab`, `.Panel` | Peer pane switcher (`role="tablist"`). Not for filtering one list: use `SegmentedControl`. |
| `TableOfContents` | `scrollSpyOptions`, `minDepthToOffset`, `depthOffset`, `getControlProps` | Viewport-tracking heading nav (uses `useScrollSpy`). |

#### Data Display & Feedback (27)

| Component | Key Props / Subcomponents | Gotchas & `Not for X: use Y` |
|---|---|---|
| `Accordion` | `multiple`, `variant`, `chevronPosition`, `disableCollapse` (v9.5); `.Item`, `.Control`, `.Panel` | Collapsible FAQ/sections. |
| `Alert` | `title`, `color`, `variant`, `icon`, `withCloseButton`, `onClose` | Persistent inline status/error/warning (preferred over corner toast inside modals!). |
| `Badge` | `variant`, `color`, `size`, `circle`, `leftSection`, `rightSection` | Status/category/count label. Not clickable by default — use `Chip` or `Button` for interactive filters. |
| `Card` | `withBorder`, `padding`, `radius`, `shadow`, `orientation="horizontal"` (v9.0); `.Section` (`inheritPadding`, `withBorder`) | Avoid nesting `Card > Card`; flatten with spacing, `Divider`, or `DataList`. |
| `DataList` *(v9.4)* | `.Item`, `.ItemLabel`, `.ItemValue` | Semantic key-value description list (`<dl>/<dt>/<dd>`) for one entity. |
| `EmptyState` *(v9.4)* | `.Indicator`, `.Title`, `.Description`, `.Actions` | Zero-data / no-search-results / first-run placeholder. |
| `Indicator` | `position`, `color`, `processing`, `inline`, `label`, `offset` | Corner dot/count anchored to another element (e.g., `Avatar`). |
| `List` | `type="ordered" \| "unordered"`, `icon`, `spacing`, `withPadding`; `.Item` | Styled `<ul>`/`<ol>`. |
| `Loader` | `size`, `color`, `type` (`oval`, `bars`, `dots`) | Indeterminate wait spinner. Not for known %: use `Progress`; not for known layout: use `Skeleton`. |
| `LoadingOverlay` | `visible`, `overlayProps`, `loaderProps`, `zIndex` | Scoped wait overlay over a relative-positioned container. |
| `Notification` | `title`, `color`, `icon`, `loading`, `withBorder`, `withCloseButton`, `onClose` | Static visual component used by `@mantine/notifications`. Not the toast manager — use `<Notifications>` + `notifications.show()`. |
| `NumberFormatter` | `value`, `prefix`, `suffix`, `thousandSeparator`, `decimalScale`, `fixedDecimalScale` | Locale-safe display formatting (no input). |
| `Paper` | `withBorder`, `p`, `radius`, `shadow`, `component` | Neutral surface matching light/dark theme. |
| `Persona` *(v9.9)* | avatar + presence badge + stacked text lines | User/contact identity lockup. |
| `Pill` | `size`, `withRemoveButton`, `onRemove`; `.Group` | Removable/static token inside `MultiSelect`/`TagsInput`. |
| `Progress` | `value`, `color`, `size`, `striped`, `animated`; `.Root`, `.Section`, `.Label` | Determinate 0–100% progress bar (multi-section supported). |
| `RingProgress` | `sections`, `size`, `thickness`, `roundCaps`, `label` | Circular progress / ratio ring. |
| `RollingNumber` *(v9.2)* | animated rolling digit transitions | Respect `respectReducedMotion: true`. |
| `SemiCircleProgress` | `value`, `fillDirection`, `orientation`, `label` | Half-circle gauge indicator. |
| `Skeleton` | `visible`, `height`, `width`, `circle`, `radius`, `animate` | Content layout placeholder while loading. |
| `Spoiler` | `maxHeight`, `showLabel`, `hideLabel`, `defaultExpanded` (v9, was `initialState`), `expanded`, `onExpandedChange` | Expandable truncated text block. |
| `Stat` *(v9.9)* | `label`, `value`, `diff`, `prefix`, `suffix`, `thousandSeparator`, `decimalScale`, `fixedDecimalScale`, `loading`, `animate`, `positiveDirection`, `withDiffIcon`, `icon`, `color`; `.Label`, `.Value`, `.Diff`, `.Icon`, `.Countdown` | KPI metric card content (`Stat.Countdown` accepts `value: number \| Date`, `format`, `onFinish`, `onTick`). Pair with `tabular-nums`. |
| `Table` | `data: TableData`, **`tabularNums`**, `striped` (`boolean \| 'odd' \| 'even'`), `highlightOnHover`, `stickyHeader`, `stickyHeaderOffset`, `withTableBorder`, `withColumnBorders`, `withRowBorders`, `captionSide`, `layout`, `horizontalSpacing`, `verticalSpacing`; `.Thead`, `.Tbody`, `.Tfoot`, `.Tr`, `.Th`, `.Td`, `.Caption`, `.ScrollContainer` (`minWidth`) | Always wrap wide tables in `<Table.ScrollContainer minWidth={...}>` for 320px/mobile reflow. Community DataGrids (per FAQ `q-data-grid-i-need.md`): `mantine-datatable`, `mantine-react-table`. |
| `ThemeIcon` | `variant`, `color`, `size`, `radius` | Non-interactive icon container. Not for clickable icons: use `ActionIcon`. |
| `Timeline` | `active`, `bulletSize`, `lineWidth`, `align`; `.Item` (`bullet`, `title`, `opposite`, `alternate` — v9.5) | Chronological event list. |
| `Tree` | `data`, `tree` (`useTree`), `checkOnSpace`, `withLines` (v9.1), `onDragDrop` (v9.1), `allowDrop`/`withDragHandle` (v9.2), `keepMounted` (v9.0, `<Activity>`) | Hierarchical list/checkbox tree. Utilities: `filterTreeData`, `mergeAsyncChildren`, `flattenTreeData`. |
| `ActionBar` *(v9.6)* | fixed-position bottom bar for bulk selection actions; `.Divider`, `.CloseButton`; `transitionProps={{ keepMountedMode: 'display-none' }}` | Uses `<Activity>` when `keepMounted` (v9.7.0) — effects pause while closed. |

#### Overlays & Portals (11)

| Component | Key Props / Subcomponents | Gotchas & `Not for X: use Y` |
|---|---|---|
| `Modal` | `opened`, `onClose`, `title` (sets `aria-labelledby`), `centered`, `size` (`'auto'` supported), `fullScreen`, `withCloseButton`, `closeButtonProps`, `overlayProps`, `scrollAreaComponent`, `xOffset`, `yOffset`, `trapFocus`, `closeOnEscape`, `closeOnClickOutside`, `returnFocus`, `removeScrollProps`, `onEnterTransitionEnd`, `onExitTransitionEnd`, `stackId`; `.Root`, `.Overlay`, `.Content`, `.Header`, `.Title`, `.CloseButton`, `.Body`, `.Stack` | Max 1 modal open (avoid stacked modals unless strictly required; `Modal.Stack` works **only** with `<Modal>`, not `<Modal.Root>`). Use `closeButtonProps={{ 'aria-label': 'Close modal' }}`. **No corner toast inside modal** — render inline `<Alert>`. Fixed external elements need `RemoveScroll.classNames.fullWidth`/`zeroRight`. |
| `Drawer` | `opened`, `onClose`, `title`, `position`, `size`, `offset`, `padding`, `keepMounted`, `keepMountedMode`, `trapFocus`, `returnFocus`, `withOverlay`, `closeButtonProps`, `stackId`; `.Root`, `.Overlay`, `.Content`, `.Header`, `.Title`, `.CloseButton`, `.Body`, `.Stack` | Side detail/filter panel (`useDrawersStack` + `Drawer.Stack` work only with `<Drawer>`, not `<Drawer.Root>`). Add `data-autofocus` or `<FocusTrap.InitialFocus />` to control focus. |
| `Dialog` | `opened`, `withCloseButton`, `onClose`, `position`, `size` | Non-modal fixed corner overlay (no focus trap / backdrop). Not for blocking confirmations: use `Modal`. |
| `Popover` | `opened`, `onChange`, `position`, `width`, `withArrow`, `arrowPosition="merge"` (v9.3), `preventPositionChangeWhenVisible` (v9.3), `clickOutsideEvents`; `.Target`, `.Dropdown`, `.ContextMenu` (v9.3) | `positionDependencies` removed in v9. In Next.js RSC use flat `PopoverTarget` / `PopoverDropdown` or `'use client'`. Nested popovers close outer on click-outside unless handled. |
| `HoverCard` | `openDelay`, `closeDelay`, `withArrow`, `events`, `interactive`, `role`, `returnFocus`, `onDismiss` (v9.7); `.Target`, `.Dropdown` | Pointer/interactive rich preview card. Never put critical info or errors only on hover. |
| `Menu` | `trigger`, `position`, `shadow`, `alignItemsLabels` (v9.3); `.Target`, `.Dropdown`, `.Label`, `.Item`, `.Divider`, `.Sub`, `.Search` (v9.3, `clearSearchOnClose`), `.CheckboxItem`, `.RadioItem`, `.RadioGroup`, `.ContextMenu` (v9.3) | Action menu (`role="menu"`). **Not for site navigation links**: use disclosure + `<a href>` / `NavLink`. |
| `Menubar` *(v9.4)* | `.Menu`, `.Target`, `.Dropdown` | Desktop-app menu trigger row. |
| `Tooltip` | `label`, `position`, `withArrow`, `multiline`, `interactive` (v9.5), `hideDetached` (v9.7), `arrowPosition="merge"` (v9.3), `refProp` | `positionDependencies` removed in v9. **Never** hide required instructions, errors, or form hints in tooltips. For `Checkbox`/`Switch`, pass `refProp="rootRef"`. |
| `Tour` *(v9.7)* | interactive step-by-step product walkthrough | Fixed tooltip-width update bug in `9.9.2`. |
| `Overlay` | `color`, `backgroundOpacity`, `blur`, `gradient`, `center`, `fixed`, `zIndex` | Backdrop dimmer layer. |
| `Portal` | `target`, `reuseTargetNode`, `withinPortal` | Renders subtree outside parent DOM (used by `Modal`, `Drawer`, `Popover`, `Notifications`). Fixed in `9.8.2` when `document.body` is temporarily absent. |

#### Typography & Media (12)

| Component | Key Props / Subcomponents | Gotchas & `Not for X: use Y` |
|---|---|---|
| `Text` | `size`/`fz`, `fw`, `c` (**`color` removed in v9!**), `lh`, `ta`, `truncate`, `lineClamp`, `textWrap` (v9.3), `span`, `inherit`, `component` | VS Code may auto-import native DOM `Text` constructor instead of `@mantine/core`. |
| `Title` | `order` (`1`–`6`), `size`, `textWrap`, `c` | Semantic `<h1>`–`<h6>`. Never skip heading levels for visual size — use `order` for outline and `size` for visuals. |
| `Blockquote` | `cite`, `icon`, `color`, `textWrap` (v9.3) | Quoted content with attribution. |
| `Code` | `block`, `color` | Inline `<code>` or `<pre><code>` without syntax highlighting. For highlighted code / diffs / JSON tree: use `@mantine/code-highlight`. |
| `Highlight` | `highlight`, `highlightStyles`, `caseInsensitive`/`accentInsensitive` (v9.3) | Wraps matched substrings in `<mark>`. |
| `Kbd` | `size` | Keyboard shortcut keycap (e.g., `<Kbd>⌘</Kbd>` + `<Kbd>K</Kbd>`). |
| `Mark` | `color` | Semantic `<mark>` text highlight. |
| `Typography` *(renamed in v9)* | replaces `TypographyStylesProvider` | Styles raw HTML (CMS/markdown/Tiptap output) with Mantine heading/table/list/code rules. |
| `Avatar` | `src`, `alt`, `name` (auto-initials), `color="initials"`, `size`, `radius`; `.Group` | User image/initials. |
| `BackgroundImage` | `src`, `radius` | CSS `background-image` container. Not for content images needing `alt`: use `Image`. |
| `Image` | `src`, `alt`, `h`, `w`, `fit`, `radius`, `fallbackSrc` | Always pass meaningful `alt` (or `alt=""` if decorative). |
| `AspectRatio` | `ratio` | Intrinsic aspect ratio wrapper (CSS `aspect-ratio`). |

#### Color, Scroll, Transitions & Utilities (14)

| Component | Key Props / Subcomponents | Gotchas & `Not for X: use Y` |
|---|---|---|
| `ColorSwatch` | `color`, `size`, `radius`, `withShadow`, `component` | Displays color chip with checkerboard alpha overlay. |
| `CompareSlider` *(v9.9)* | before/after split comparison | Image/layer diff slider. |
| `Marquee` *(v9.0)* | continuous horizontal/vertical scroll animation | Pause/disable under `prefers-reduced-motion` (`respectReducedMotion: true`). |
| `OverflowList` *(v9.0)* | `collapseFrom` (v9.3) | Collapses overflowing items into one overflow element. |
| `QRCode` *(v9.9)* | QR code generator & renderer | Client-side QR rendering. |
| `ScrollArea` | `h`, `w`, `type`, `offsetScrollbars`, `verticalScrollbarPosition` (v9.5), `scrollFade`/`scrollFadeSize` (v9.9); `.Autosize` | Custom scrollbar container (`--scrollarea-offset-size` in v9.8). |
| `Scroller` *(v9.0)* | horizontal scroll container + prev/next controls | Backed by `useScroller`. |
| `FloatingIndicator` | `target`, `parent`, `displayAfterTransitionEnd` | Animated sliding active indicator (powers `SegmentedControl`/`Tabs`). |
| `Collapse` | **`expanded`** (v9, was `in`), `orientation` (v9 horizontal), `keepMounted` (`<Activity>`) | Smooth height/width collapse; backed by `useCollapse` / `useHorizontalCollapse`. |
| `Transition` | `mounted`, `transition`, `duration`, `timingFunction`, `keepMounted` (`<Activity>`), `onEntered`, `onExited` | Enter/exit animation wrapper. |
| `Tilt` *(v9.9)* | `.Layer` | 3D pointer/device tilt effect; backed by `useTilt`. Respect `prefers-reduced-motion`. |
| `FocusTrap` | `active`; `.InitialFocus` | Traps Tab focus inside child node. |
| `VisuallyHidden` | children | Screen-reader-only text (e.g., accessible count labels on icon/badge controls). |

---

### 2.2 Companion Packages

| Package | Install & CSS (after core) | Key Exports (verified in `llms.txt` / docs) | Gotchas & `Not for X: use Y` |
|---|---|---|---|
| `@mantine/hooks` | `npm i @mantine/hooks` (no CSS) | 85 hooks — see §2.3 | Split/renamed hooks in v9 (`useFullscreenElement`, `useMousePosition`, `useMutationObserverTarget`, `useHeadroom` object). |
| `@mantine/form` | `npm i @mantine/form` (no CSS) | `useForm`, `useField`, `createFormContext`, `schemaResolver`, `isNotEmpty`, `isEmail`, `isInRange`, `hasLength`, `matches`, `isUrl` (v9), `isOneOf` (v9), `form.useWatchValue` | **`zodResolver` removed in v9** — use `schemaResolver(schema, { sync: true })`. Uncontrolled mode needs `key={form.key('path')}` in v9 (removed only in v10 alpha!). `{ type: 'checkbox' }` defaults `withError: false` — pass `withError: true`! `isInRange` rejects `NaN`/`Infinity` (v9.8.2). `form.initialize()` runs only once. List-of-strings limitations exist (FAQ). |
| `@mantine/dates` | `npm i @mantine/dates dayjs` + `@mantine/dates/styles.css` | `DatesProvider` (`settings`: `locale`, `firstDayOfWeek`, `weekendDays`, `consistentWeeks`), `Calendar`, `DateInput`, `DatePicker`, `DatePickerInput`, `DateTimePicker`, `InlineDateTimePicker` (v9.2), `MaskedDateInput` (v9.8), `MiniCalendar`, `MonthPicker`, `MonthPickerInput`, `QuarterPicker`, `QuarterPickerInput` (v9.8), `TimeGrid`, `TimeInput`, `TimePicker` (`type="duration"` v9.1), `TimeValue`, `WeekPicker`, `WeekPickerInput` (v9.8), `YearPicker`, `YearPickerInput` | `clearSectionMode` on picker inputs (`'both' \| 'rightSection' \| 'clear'`). `withNativeLevelSelect` + `yearsSelectRange` (v9.5). `getTimeRange` endless loop with `<= 0` interval fixed in `9.9.2`. Missing CSS breaks grid layout. |
| `@mantine/notifications` | `npm i @mantine/notifications` + `@mantine/notifications/styles.css` | `<Notifications>`, `notifications` (`.show`, `.update`, `.hide`, `.clean`, `.cleanQueue`, `.promise` v9.7), `createNotificationsStore`, `useNotifications`, `showNotification`, `updateNotification`, `hideNotification`, `promiseNotification`, `cleanNotifications`, `cleanNotificationsQueue`, `updateNotificationsState` | **Never wrap `<App />` in `<Notifications>`** (blank screen!). Render only **once**. Missing CSS pins toasts to bottom. `pauseResetOnHover` defaults to `'all'` in v9. `layout="stacked"` (v9.6) marks background items `inert`. **Never fire corner toasts for errors inside an open `Modal`.** |
| `@mantine/modals` | `npm i @mantine/modals` (no CSS) | `ModalsProvider` (`labels`, `modalProps`, `modals`), `modals` (`.open`, `.openConfirmModal`, `.openContextModal`, `.updateModal`, `.updateContextModal`, `.closeAll`), `openContextModal`, `closeModal`, `type ContextModalProps`, `MantineModalsOverride` | Wrap inside `<MantineProvider>`. Use `openConfirmModal` for imperative confirmations; for forms or complex state with inline errors, `<Modal>` gives tighter local control. |
| `@mantine/charts` | `npm i @mantine/charts recharts` (Recharts **3+**) + `@mantine/charts/styles.css` | `AreaChart`, `BarChart`, `BarsList` (v9.0), `BubbleChart`, `BulletChart` (v9.5), `CandlestickChart` (v9.6), `CompositeChart`, `DonutChart`, `FunnelChart`, `GaugeChart` (v9.6), `Heatmap`, `LineChart`, `MatrixChart` (v9.6), `PieChart`, `RadarChart`, `RadialBarChart`, `SankeyChart` (v9.2), `ScatterChart`, `Sparkline`, `SunburstChart` (v9.5), `Treemap` (v9.1), `WaffleChart` (v9.6), `ChartBrush` (v9.5) | `accessibilityLayer` defaults to `true` (v9.5). `withBrush`/`brushProps` on XY charts. `AreaChart` `referenceLines` render on top of areas (v9.6). `Heatmap` invalid date hang fixed in `9.9.2`. Recharts 3+ required, no extra migration needed. |
| `@mantine/spotlight` | `npm i @mantine/spotlight` + `@mantine/spotlight/styles.css` | `Spotlight` (`actions`, `limit`, `shortcut`, `scrollable`, `maxHeight`, `filter`, `nothingFound`, `highlightQuery`, `store`); `.Root`, `.Search`, `.ActionsList`, `.Action`, `.ActionsGroup`, `.Empty` + `spotlight` store (`open`/`close` via docs) | Without `scrollable`, list grows unbounded — always set `limit` or `scrollable` + `maxHeight`. With `scrollable`, height locks to `maxHeight` even with few actions. Fixed elements need `RemoveScroll.classNames.fullWidth`/`zeroRight`. |
| `@mantine/dropzone` | `npm i @mantine/dropzone` + `@mantine/dropzone/styles.css` | `Dropzone` (`accept`, `maxSize`, `maxFiles`, `multiple`, `loading`, `onDrop`, `onReject`, `onDropAny`, `openRef`, `validator`, `getFilesFromEvent`), `.Accept`, `.Reject`, `.Idle`, `.FullScreen`, `MIME_TYPES` | **Inner buttons/links are non-clickable by default** — set `style={{ pointerEvents: 'all' }}`. v9.6 uses `react-dropzone` 20: `maxFiles` splits excess to `onReject` instead of rejecting whole batch; `FileWithPath.path`/`relativePath` required. `loading` disables drop/picker. |
| `@mantine/tiptap` | `npm i @mantine/tiptap @tiptap/react @tiptap/pm @tiptap/extension-link @tiptap/starter-kit` (Tiptap **3+**) + `@mantine/tiptap/styles.css` | `RichTextEditor` (`.Toolbar`, `.ControlsGroup`, `.Control`, `.Content`, formatting/heading/list/align/color/task/table/details/source/image controls), `Link`, `useRichTextEditorContext`, `getTaskListExtension`, `getUploadImageExtension`, `type ImageUploadResult` | **Tiptap 3 traps:** pass **`shouldRerenderOnTransaction: true`** (active button highlights), **`immediatelyRender: false`** (SSR/Next.js hydration), and **`StarterKit.configure({ link: false })`** with `@mantine/tiptap`'s `Link` (for `Ctrl+K`; StarterKit v3 bundles underline + link!). Plain `@tiptap/extension-image` fails with `ImageUpload` — wrap with `getUploadImageExtension`, and return `{ alt }` from `onImageUpload`. Floating/bubble menus import from **`@tiptap/react/menus`**. |
| `@mantine/code-highlight` | `npm i @mantine/code-highlight shiki` (or `highlight.js`) + `@mantine/code-highlight/styles.css` | `CodeHighlightAdapterProvider`, `createShikiAdapter`, `createHighlightJsAdapter`, `plainTextAdapter`, `stripShikiCodeBlocks`, `CodeHighlight` (`withLineNumbers` v9.3), `Diff` (v9.8), `JsonViewer` (v9.7) | Shiki loads async. Unsupported languages fall back to plain text + dev warning. Highlight.js requires importing a hljs theme CSS. |
| `@mantine/schedule` *(new v9.0)* | `npm i @mantine/schedule @mantine/dates dayjs` + `@mantine/dates/styles.css` + `@mantine/schedule/styles.css` | `Schedule`, `DayView`, `WeekView`, `MonthView`, `YearView`, `MobileMonthView`, `AgendaView`, `ResourcesSchedule`, `ResourcesDayView`, `ResourcesWeekView` (`layout="days"` v9.9), `ResourcesMonthView`, `ScheduleEventData` | Uses CSS container queries. Drag/drop + resize (`withEventsDragAndDrop`, `withEventResize`, `preventEventOverlap`). RTL arrows & MonthView fixed in `9.9.2`. |
| `@mantine/carousel` | `npm i embla-carousel@^8.5.2 embla-carousel-react@^8.5.2 @mantine/carousel` + `@mantine/carousel/styles.css` | `Carousel`, `Carousel.Slide` | Missing CSS stacks slides vertically! |
| `@mantine/lightbox` *(v9.6)* | `npm i embla-carousel@^8.5.2 embla-carousel-react@^8.5.2 @mantine/lightbox` + `@mantine/lightbox/styles.css` | `Lightbox` (`.Provider`, `.Root`, `.Toolbar`, `.Slides`, `.Slide`, `.Thumbnails`, `.Navigation`, `.Caption`, `.CloseButton`), `createLightbox`, `useLightboxStore`, `lightboxStore` | Full-screen zoom/thumbnail media viewer. |
| `@mantine/emoji` *(v9.8)* | `npm i @mantine/emoji @emoji-mart/data emojibase-data` + `@mantine/emoji/styles.css` | `EmojiPicker`, `EmojiPickerInput`, `EmojiPickerPopover`, `emojiMartAdapter`, `emojibaseAdapter` | Virtualized emoji grid + skin tones. |
| `@mantine/nprogress` | `npm i @mantine/nprogress` + `@mantine/nprogress/styles.css` | `NavigationProgress`, `nprogress` | Top route transition progress bar. |

### 2.3 Top `@mantine/hooks` (curated from 85 hooks in v9.9.2)

| Group | Hooks | v9 Notes / Gotchas |
|---|---|---|
| State & toggles | `useDisclosure`, `useToggle`, `useCounter` (`step` v9.1), `useListState`, `useSetState`, `useMap`, `useSet`, `useQueue`, `useStateHistory`, `useSelection`, `useUncontrolled`, `useValidatedState` | `useDisclosure(false)` → `[opened, { open, close, toggle }]`. `useListState` index typing fixed in `9.9.2`. |
| Timing & async | `useDebouncedValue` (`flush` v9.1), `useDebouncedCallback` (`maxWait`, `isPending()` v9.1), `useDebouncedState`, `useThrottledValue`, `useThrottledCallback`, `useThrottledState`, `useInterval`, `useTimeout`, `useCountdown` (v9.9), `useFetch` | `useDebouncedValue`/`State`/`useThrottledValue` preserve function values (`9.9.2`). |
| DOM, events & keys | `useClickOutside` (`enabled` v9.1, `clickOutsideCapture` v9.8), `useHotkeys`, `useWindowEvent`, `useEventListener`, `usePageLeave`, `useHover`, `useFocusWithin`, `useFocusTrap`, `useFocusReturn`, `useActiveElement` (v9.8), `useLongPress` (`onTouchCancel` v9.4), `useClipboard`, `useIdle` | 5 hooks (`usePageLeave`, `useWindowEvent`, `useHotkeys`, `useClickOutside`, `useCollapse`) use React 19 `useEffectEvent` — no `useCallback` needed. |
| Layout, scroll & observers | `useMediaQuery`, `useViewportSize`, `useElementSize`, `useResizeObserver`, `useMutationObserver` / `useMutationObserverTarget`, `useIntersection`, `useInViewport`, `useWindowScroll`, `useScrollIntoView` (`scrolling`, `onScrollCancel` v9.1), `useScrollSpy`, `useScrollDirection`, `useHeadroom`, `useScroller` (v9.0), `useCollapse` / `useHorizontalCollapse` (v9.0), `useSplitter` (v9.3), `useFloatingWindow` (v9.0) | `useHeadroom` returns `{ pinned, scrollProgress }`. `useMutationObserverTarget` for external DOM nodes. `useScrollDirection` init/resize fixed in `9.8.2`. |
| Storage, env & a11y | `useLocalStorage`, `useSessionStorage`, `useReducedMotion`, `useColorScheme`, `useBrowserLanguage` (v9.8), `useOs`, `useNetwork`, `useDocumentVisibility`, `useDocumentTitle`, `useFavicon`, `useMounted`, `useId`, `useMergedRef`, `useFullscreenElement` / `useFullscreenDocument` | `useLocalStorage` returns real value only after mount (SSR-safe); type includes `undefined` when `defaultValue` is omitted. |
| Input & interaction | `useInputState`, `useMask` (v9.1), `useDrag` (v9.2), `useMove`, `useRadialMove`, `useMouse` / `useMousePosition`, `useTilt` (v9.9), `useRovingIndex` (v9.1), `usePagination`, `useFileDialog`, `useEyeDropper` | `useMouse` tracks ref element; `useMousePosition` tracks document. |

---

## 3. Three Full Working Tutorials

All three examples follow `logical` rules: visible `<label>`s, enabled Submit with inline errors, no corner toast inside modals, `tabular-nums` on numbers, `Checkbox` for deferred saves, single `<main>`, clean copy (no filler or greetings).

### 3.1 Validated Form (`useForm` uncontrolled + Zod v4 `schemaResolver` + inline errors)

```tsx
'use client';
import { useState } from 'react';
import { z } from 'zod/v4';
import { Alert, Button, Checkbox, Collapse, Group, NumberInput, Select, Stack, TextInput } from '@mantine/core';
import { schemaResolver, useForm } from '@mantine/form';

const memberSchema = z
  .object({
    fullName: z.string().trim().min(2, { error: 'Enter at least 2 characters' }),
    email: z.email({ error: 'Enter a valid email address' }),
    role: z.enum(['viewer', 'editor', 'admin'], { error: 'Choose a role' }),
    seatLimit: z.number({ error: 'Enter a seat count' }).int({ error: 'Use a whole number' })
      .min(1, { error: 'Minimum 1 seat' }).max(500, { error: 'Maximum 500 seats' }),
    customQuota: z.boolean(),
    monthlyBudgetUsd: z.number().nonnegative({ error: 'Budget cannot be negative' }).optional(),
    acceptPolicy: z.literal(true, { error: 'Confirm the access policy' }),
  })
  .refine((v) => !v.customQuota || (v.monthlyBudgetUsd ?? 0) > 0, {
    path: ['monthlyBudgetUsd'],
    error: 'Set a budget above 0 when custom quota is enabled',
  });

type MemberValues = z.infer<typeof memberSchema>;

export function InviteMemberForm({ onSave }: { onSave: (v: MemberValues) => Promise<void> }) {
  const [serverError, setServerError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);

  const form = useForm<MemberValues>({
    mode: 'uncontrolled',
    initialValues: {
      fullName: '', email: '', role: 'viewer', seatLimit: 5,
      customQuota: false, monthlyBudgetUsd: undefined, acceptPolicy: false as unknown as true,
    },
    validate: schemaResolver(memberSchema, { sync: true }), // { sync: true } for sync Zod/Valibot
    validateInputOnBlur: true,
  });

  // Uncontrolled mode does not rerender on typing; subscribe only to UI-driving fields
  const customQuota = form.useWatchValue('customQuota');

  const handleSubmit = form.onSubmit(
    async (values) => {
      setServerError(null);
      setSubmitting(true);
      try {
        await onSave(values);
        form.reset();
      } catch (err) {
        setServerError(err instanceof Error ? err.message : 'Request failed. Try again.');
      } finally {
        setSubmitting(false);
      }
    },
    (errors) => {
      const firstPath = Object.keys(errors)[0]; // focus first invalid input on failed submit
      if (firstPath) form.getInputNode(firstPath)?.focus();
    }
  );

  return (
    <form onSubmit={handleSubmit} noValidate>
      <Stack gap="md" maw={480}>
        {serverError && <Alert color="red" role="alert" title="Could not send invite">{serverError}</Alert>}
        <TextInput label="Full name" autoComplete="name" withAsterisk key={form.key('fullName')} {...form.getInputProps('fullName')} />
        <TextInput label="Work email" type="email" autoComplete="email" withAsterisk key={form.key('email')} {...form.getInputProps('email')} />
        {/* Select onChange emits (value | null, option | null); getInputProps adapts it */}
        <Select
          label="Role" allowDeselect={false} withAsterisk
          data={[{ value: 'viewer', label: 'Viewer' }, { value: 'editor', label: 'Editor' }, { value: 'admin', label: 'Admin' }]}
          key={form.key('role')} {...form.getInputProps('role')}
        />
        <NumberInput
          label="Seat limit" min={1} max={500}
          styles={{ input: { fontVariantNumeric: 'tabular-nums' } }}
          key={form.key('seatLimit')} {...form.getInputProps('seatLimit')}
        />
        {/* Deferred save uses Checkbox (not Switch). Pass withError: true so errors render! */}
        <Checkbox
          label="Set custom monthly quota"
          key={form.key('customQuota')} {...form.getInputProps('customQuota', { type: 'checkbox', withError: true })}
        />
        <Collapse expanded={customQuota}> {/* v9 uses expanded=, not in= */}
          <NumberInput
            label="Monthly budget (USD)" prefix="$" thousandSeparator="," decimalScale={2} fixedDecimalScale
            styles={{ input: { fontVariantNumeric: 'tabular-nums' } }}
            key={form.key('monthlyBudgetUsd')} {...form.getInputProps('monthlyBudgetUsd')}
          />
        </Collapse>
        <Checkbox
          label="I confirm this person needs workspace access"
          key={form.key('acceptPolicy')} {...form.getInputProps('acceptPolicy', { type: 'checkbox', withError: true })}
        />
        <Group justify="flex-end" mt="xs">
          <Button type="submit" loading={submitting}>Send invite</Button> {/* keep enabled */}
        </Group>
      </Stack>
    </form>
  );
}
```

### 3.2 `AppShell` Dashboard + `Table` (`tabularNums`) + Destructive `Modal` Confirm

```tsx
'use client';
import { useState } from 'react';
import {
  Alert, AppShell, Badge, Burger, Button, Group, Modal, NavLink,
  Paper, SimpleGrid, Stack, Stat, Table, Text, Title,
} from '@mantine/core';
import { useDisclosure } from '@mantine/hooks';
import { notifications } from '@mantine/notifications';

interface Invoice { id: string; customer: string; amountUsd: number; status: 'paid' | 'open' | 'overdue'; }
const statusColor: Record<Invoice['status'], string> = { paid: 'forest', open: 'gray', overdue: 'red' };

export function BillingShell({
  initialInvoices,
  onDeleteInvoice,
}: {
  initialInvoices: Invoice[];
  onDeleteInvoice: (id: string) => Promise<void>;
}) {
  const [navOpened, { toggle: toggleNav }] = useDisclosure(false);
  const [invoices, setInvoices] = useState(initialInvoices);
  const [pendingDelete, setPendingDelete] = useState<Invoice | null>(null);
  const [deleteError, setDeleteError] = useState<string | null>(null);
  const [deleting, setDeleting] = useState(false);

  const openTotal = invoices.filter((i) => i.status !== 'paid').reduce((sum, i) => sum + i.amountUsd, 0);
  const closeConfirm = () => { if (!deleting) { setPendingDelete(null); setDeleteError(null); } };

  const confirmDelete = async () => {
    if (!pendingDelete) return;
    setDeleteError(null);
    setDeleting(true);
    try {
      await onDeleteInvoice(pendingDelete.id);
      const removed = pendingDelete;
      setInvoices((prev) => prev.filter((i) => i.id !== removed.id));
      setPendingDelete(null);
      notifications.show({ title: `Invoice ${removed.id} deleted`, message: removed.customer }); // post-close only
    } catch (err) {
      setDeleteError(err instanceof Error ? err.message : 'Delete failed. Retry.'); // inline inside modal
    } finally {
      setDeleting(false);
    }
  };

  return (
    <AppShell header={{ height: 56 }} navbar={{ width: 220, breakpoint: 'sm', collapsed: { mobile: !navOpened } }} padding="lg">
      <AppShell.Header>
        <Group h="100%" px="md" justify="space-between">
          <Group gap="sm">
            <Burger opened={navOpened} onClick={toggleNav} hiddenFrom="sm" size="sm" aria-label="Toggle navigation" />
            <Text fw={600}>Ledger</Text>
          </Group>
          <Text size="sm" c="dimmed" style={{ fontVariantNumeric: 'tabular-nums' }}>{invoices.length} invoices</Text>
        </Group>
      </AppShell.Header>
      <AppShell.Navbar p="sm">
        <AppShell.Section grow>
          <NavLink href="/invoices" label="Invoices" active />
          <NavLink href="/customers" label="Customers" />
          <NavLink href="/settings" label="Settings" />
        </AppShell.Section>
      </AppShell.Navbar>
      <AppShell.Main> {/* IS <main> — never nest another <main> inside it */}
        <Stack gap="lg">
          <Title order={1} size="h2">Invoices</Title>
          <SimpleGrid cols={{ base: 1, sm: 3 }} spacing="md"> {/* flat bordered surfaces, never Card > Card */}
            <Paper withBorder p="md" style={{ fontVariantNumeric: 'tabular-nums' }}>
              <Stat label="Open balance" value={openTotal} prefix="$" thousandSeparator="," decimalScale={2} fixedDecimalScale />
            </Paper>
            <Paper withBorder p="md" style={{ fontVariantNumeric: 'tabular-nums' }}>
              <Stat label="Total count" value={invoices.length} />
            </Paper>
            <Paper withBorder p="md" style={{ fontVariantNumeric: 'tabular-nums' }}>
              <Stat label="Overdue" value={invoices.filter((i) => i.status === 'overdue').length} />
            </Paper>
          </SimpleGrid>
          <Paper withBorder>
            <Table.ScrollContainer minWidth={560}>
              <Table tabularNums highlightOnHover verticalSpacing="sm" horizontalSpacing="md" captionSide="bottom">
                <Table.Caption>Current billing cycle</Table.Caption>
                <Table.Thead>
                  <Table.Tr>
                    <Table.Th>ID</Table.Th><Table.Th>Customer</Table.Th><Table.Th>Status</Table.Th>
                    <Table.Th ta="right">Amount (USD)</Table.Th><Table.Th ta="right">Actions</Table.Th>
                  </Table.Tr>
                </Table.Thead>
                <Table.Tbody>
                  {invoices.map((inv) => (
                    <Table.Tr key={inv.id}>
                      <Table.Td fw={500}>{inv.id}</Table.Td>
                      <Table.Td>{inv.customer}</Table.Td>
                      <Table.Td><Badge variant="light" color={statusColor[inv.status]}>{inv.status}</Badge></Table.Td>
                      <Table.Td ta="right">{inv.amountUsd.toLocaleString('en-US', { minimumFractionDigits: 2 })}</Table.Td>
                      <Table.Td ta="right">
                        <Button variant="subtle" color="red" size="xs" onClick={() => setPendingDelete(inv)}>Delete</Button>
                      </Table.Td>
                    </Table.Tr>
                  ))}
                </Table.Tbody>
              </Table>
            </Table.ScrollContainer>
          </Paper>
        </Stack>
        <Modal
          opened={pendingDelete !== null} onClose={closeConfirm} centered
          title={pendingDelete ? `Delete ${pendingDelete.id}?` : 'Delete invoice'}
          closeButtonProps={{ 'aria-label': 'Close confirmation dialog' }}
        >
          <Stack gap="md">
            <Text size="sm">Removes {pendingDelete?.customer} from this billing cycle. Cannot be undone.</Text>
            {deleteError && <Alert color="red" role="alert" title="Delete failed">{deleteError}</Alert>}
            <Group justify="flex-end" gap="sm">
              <Button variant="default" onClick={closeConfirm} disabled={deleting}>Cancel</Button>
              <Button color="red" loading={deleting} onClick={confirmDelete}>Delete invoice</Button>
            </Group>
          </Stack>
        </Modal>
      </AppShell.Main>
    </AppShell>
  );
}
```

*Imperative alternative:* wrap root with `<ModalsProvider>` and call `modals.openConfirmModal({ title, children, labels: { confirm, cancel }, confirmProps: { color: 'red' }, onConfirm })` for static confirms without inline retry state.

### 3.3 `Spotlight` (`Cmd+K`) + `Drawer` Filter Panel + `Notifications` (`promise`)

```tsx
'use client';
import { useState } from 'react';
import { Button, Checkbox, Drawer, Group, Kbd, Stack } from '@mantine/core';
import { useDisclosure } from '@mantine/hooks';
import { notifications } from '@mantine/notifications';
import { Spotlight, spotlight, type SpotlightActionData } from '@mantine/spotlight';

export function CommandAndFilters({
  onExportCsv,
  onApplyFilters,
}: {
  onExportCsv: () => Promise<number>;
  onApplyFilters: (statuses: string[]) => void;
}) {
  const [drawerOpened, { open: openDrawer, close: closeDrawer }] = useDisclosure(false);
  const [statuses, setStatuses] = useState<string[]>(['open', 'overdue']);

  const runExport = () =>
    notifications.promise(onExportCsv(), {
      loading: { title: 'Exporting CSV', message: 'Preparing rows' },
      success: (count) => ({ title: 'Export ready', message: `${count} rows exported` }),
      error: (err) => ({ title: 'Export failed', message: err instanceof Error ? err.message : 'Retry from the toolbar', color: 'red' }),
    });

  const actions: SpotlightActionData[] = [
    { id: 'filters', label: 'Open status filters', description: 'Filter invoices in the side drawer', keywords: ['filter', 'drawer', 'status'], onClick: openDrawer },
    { id: 'export', label: 'Export invoices CSV', description: 'Download visible records', keywords: ['csv', 'download', 'export'], onClick: runExport },
  ];

  return (
    <>
      <Group gap="sm">
        <Button variant="default" onClick={spotlight.open} rightSection={<Group gap={4} wrap="nowrap"><Kbd size="xs">Ctrl</Kbd><Kbd size="xs">K</Kbd></Group>}>
          Commands
        </Button>
        <Button variant="default" onClick={openDrawer}>Filters ({statuses.length})</Button>
      </Group>
      {/* Always bound list height via limit or scrollable + maxHeight */}
      <Spotlight
        actions={actions} shortcut={['mod + K', '/']} limit={7} highlightQuery
        nothingFound="No matching command" searchProps={{ placeholder: 'Search commands' }}
      />
      <Drawer
        opened={drawerOpened} onClose={closeDrawer} title="Filter invoices" position="right"
        closeButtonProps={{ 'aria-label': 'Close filters drawer' }}
      >
        <Stack gap="md">
          <Checkbox.Group label="Status" value={statuses} onChange={setStatuses}>
            <Stack gap="xs" mt="xs">
              <Checkbox value="paid" label="Paid" />
              <Checkbox value="open" label="Open" />
              <Checkbox value="overdue" label="Overdue" />
            </Stack>
          </Checkbox.Group>
          <Group justify="flex-end" mt="md">
            <Button variant="default" onClick={closeDrawer}>Cancel</Button>
            <Button onClick={() => {
              onApplyFilters(statuses);
              closeDrawer();
              notifications.show({ title: 'Filters updated', message: statuses.length ? statuses.join(', ') : 'Showing all' });
            }}>
              Apply filters
            </Button>
          </Group>
        </Stack>
      </Drawer>
    </>
  );
}
```

> Mount `<Notifications />` once as a sibling inside `<MantineProvider>` (§1.4) and import `@mantine/spotlight/styles.css` + `@mantine/notifications/styles.css` after `@mantine/core/styles.css`.

---

## 4. `WRONG -> RIGHT` Agent Mistakes

| WRONG | RIGHT | Why |
|---|---|---|
| Omit `@mantine/core/styles.css` or import `@mantine/dates/styles.css` before core | Import `@mantine/core/styles.css` first, companions next, app CSS last | Unstyled components, broken date grids, notifications stuck at bottom, Carousel slides stacked vertically. |
| Import both `styles.css` and `styles.layer.css` | Pick **one** globally (`styles.layer.css` for Next.js / Tailwind v4) | Duplicate rules and unpredictable cascade precedence. |
| Use Tailwind v4 `corePlugins: { preflight: false }` or mix TW v4 with unlayered Mantine `styles.css` | `@layer theme, base, mantine, components, utilities;` + `@import 'tailwindcss';` + `@import '@mantine/core/styles.layer.css';` | `corePlugins` was removed in Tailwind v4. Unlayered Mantine beats layered TW utilities so `p-4`/`mt-2` silently fail; once layered, preflight loses to `mantine` harmlessly. |
| Omit `<ColorSchemeScript />` / `{...mantineHtmlProps}` in Next.js App Router, or mismatch `defaultColorScheme` | Put matching `defaultColorScheme` on both `<ColorSchemeScript>` and `<MantineProvider>` + spread `mantineHtmlProps` on `<html>` | Prevents dark/light flash (FART) and React hydration mismatch on `data-mantine-color-scheme`. |
| `<MantineProvider><Notifications><App /></Notifications></MantineProvider>` | `<MantineProvider><Notifications /><App /></MantineProvider>` | `<Notifications>` ignores `children` → completely blank screen! |
| Use `<Switch>` for deferred form fields / save-button forms | Use `<Checkbox>` (or `Checkbox.Group`); keep `<Switch>` only for immediate-effect toggles | `logical` UX law + users expect switches to apply instantly. |
| `{...form.getInputProps('agree')}` or `{...form.getInputProps('agree', { type: 'checkbox' })}` expecting inline error | `{...form.getInputProps('agree', { type: 'checkbox', withError: true })}` | Missing `type: 'checkbox'` binds `value` instead of `checked`. With `type: 'checkbox'`, `withError` defaults to **`false`** so validation errors stay silent! |
| `onChange={(e) => setVal(e.currentTarget.value)}` on `<Select>` | `onChange={(value, option) => setVal(value)}` | `<Select>` passes `(value \| null, option \| null)`, never a DOM `ChangeEvent`. |
| Read `form.values.x` or `form.getValues().x` during render in uncontrolled `useForm` | Call `form.useWatchValue('x')` (and keep `key={form.key('x')}` on inputs in v9) | Uncontrolled mode stores values in a ref and does not rerender; `form.key` is required in v9 (only removed in v10 alpha). |
| `<Button type="submit" disabled={!form.isValid()}>` | Keep Submit **enabled**; validate in `form.onSubmit(ok, errors => form.getInputNode(first)?.focus())` | Mysteriously disabled Submit hides what is wrong (`logical` form law). |
| Call `notifications.show({ color: 'red', ... })` for errors inside an open `<Modal>` | Render inline `<Alert color="red" role="alert">` inside the modal body | Corner toasts hide behind overlays/outside focal attention; reserve toasts for background/post-close feedback. |
| Use v8 APIs: `<Text color="red">`, `<Collapse in={x}>`, `<Spoiler initialState={false}>`, `<Grid gutter="md">`, `zodResolver`, `TypographyStylesProvider` | `<Text c="red">`, `<Collapse expanded={x}>`, `<Spoiler defaultExpanded={false}>`, `<Grid gap="md">`, `schemaResolver(schema, { sync: true })`, `Typography` | All removed/renamed in Mantine v9.0.0. |
| `<Popover><Popover.Target>...</Popover.Target></Popover>` inside a Next.js Server Component | Add `'use client'` or import flat `PopoverTarget` / `PopoverDropdown` | Dot-notation compound subcomponents throw in RSC. |
| `<AppShell.Main><main>...</main></AppShell.Main>` | Put page content directly inside `<AppShell.Main>` | `AppShell.Main` already renders `<main>`; nested `<main>` violates HTML landmarks. |
| `<Dropzone><Button>Browse</Button></Dropzone>` | `<Dropzone><Button style={{ pointerEvents: 'all' }}>Browse</Button></Dropzone>` | Dropzone disables pointer events on children by default. |
| Import `Link` from `@tiptap/extension-link` or omit `StarterKit.configure({ link: false })` / `shouldRerenderOnTransaction: true` / `immediatelyRender: false` | Import `Link` from `@mantine/tiptap`, disable StarterKit's bundled `link`, set `shouldRerenderOnTransaction: true`, and `immediatelyRender: false` for SSR | Breaks `Ctrl+K`, toolbar active states, duplicate extension warnings, and SSR hydration in Tiptap 3+. |
| Leave `respectReducedMotion: false`, Open Color `#228be6`, or `blue -> cyan` default gradient | Set `respectReducedMotion: true`, custom 10-shade `primaryColor`, custom fonts, `defaultRadius`, `defaultGradient` | Stock Mantine look + ignores OS `prefers-reduced-motion`. |
| Check `useMantineColorScheme().colorScheme === 'dark'` when `defaultColorScheme="auto"` | Use `useComputedColorScheme('light', { getInitialValueInEffect: true })` | `colorScheme` can be `'auto'`, breaking toggle and icon logic. |
| `<SegmentedControl value="" />` expecting nothing selected | Always provide a valid option value, or use `Radio`/`Checkbox` for deselectable controls | `SegmentedControl` auto-selects the first item and cannot be empty. |
| `<Autocomplete data={[{ value: 'us', label: 'United States' }]} />` | Use `<Select searchable data={[...]} />` | `Autocomplete` is free-text with identical `value`/`label` strings only. |

---

## 5. Source URL Index

Only URLs actually fetched during verification (Dec 2026):

| Group | URLs |
|---|---|
| Index & HTML docs | `https://mantine.dev/llms.txt` · `https://mantine.dev/getting-started/` · `https://mantine.dev/changelog/9-0-0/` · `https://mantine.dev/guides/next/` · `https://mantine.dev/theming/theme-object/` |
| Guides & browser | `https://mantine.dev/llms/guides-8x-to-9x.md` · `guides-next.md` · `guides-tiptap-3-migration.md` · `browser-support.md` *(all under `https://mantine.dev/llms/`)* |
| Styles & theming | `styles-mantine-styles.md` · `styles-postcss-preset.md` · `styles-global-styles.md` · `styles-css-files-list.md` · `theming-color-schemes.md` · `theming-colors.md` · `theming-default-props.md` · `theming-mantine-provider.md` · `theming-typography.md` |
| Forms | `form-use-form.md` · `form-schema-validation.md` · `form-get-input-props.md` · `form-uncontrolled.md` |
| Core components | `core-app-shell.md` · `core-button.md` · `core-modal.md` · `core-drawer.md` · `core-select.md` · `core-switch.md` · `core-table.md` · `core-stat.md` · `core-data-list.md` · `core-empty-state.md` · `core-action-bar.md` · `core-toolbar.md` |
| Companion packages | `dates-getting-started.md` · `charts-getting-started.md` · `schedule-getting-started.md` · `code-highlight-getting-started.md` · `emoji-getting-started.md` · `x-notifications.md` · `x-spotlight.md` · `x-modals.md` · `x-dropzone.md` · `x-tiptap.md` · `x-carousel.md` · `x-lightbox.md` · `x-nprogress.md` |
| Changelogs & FAQs | `changelog-9-1-0.md` … `changelog-9-9-0.md` (all 9) · `q-styles-order.md` · `q-third-party-styles.md` · `q-color-scheme-hydration-warning.md` · `q-color-scheme-flickering.md` · `q-notifications-empty-screen.md` · `q-focus-first-input-with-error.md` · `q-segmented-control-no-value.md` · `q-select-autocomplete-difference.md` · `q-native-required.md` · `q-how-to-use-dropzone-with-form.md` · `q-server-components.md` |
