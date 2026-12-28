# Chakra UI v3 + Ark UI v5 (+ Park UI Pointer)

> Verified as of Dec 2026 — check local `package.json` / `node_modules` docs / official `llms.txt` before assuming newer APIs.

> **Companion guides (read alongside this manual):** [ui-unslop-workflow.md](../ui-unslop-workflow.md) (de-slop/redesign passes) · [design-md-contract.md](../design-md-contract.md) + [DESIGN.template.md](../../resources/DESIGN.template.md) (lock tokens) · [component-catalog.md](../component-catalog.md) + [confused-pairs.md](../confused-pairs.md) (widget choice) · [microcopy-and-noise.md](../microcopy-and-noise.md) (Delete Test) · [accessibility-semantics.md](../accessibility-semantics.md) · [responsive-layout.md](../responsive-layout.md) · [modern-web-platform-and-perf.md](../modern-web-platform-and-perf.md) · [runtime-verification.md](../runtime-verification.md) · [systematic-debugging.md](../systematic-debugging.md) · [convergence-protocol.md](../convergence-protocol.md) (zero-finding stop) · [open-source-ui-kits.md](../open-source-ui-kits.md) (other kits).

## 1. Stack Matrix, Architecture & Hard Tradeoffs

| Library | Version (Dec 2026) | License | Runtime / Engine | Frameworks | Repo Activity (`pushed_at`) |
|---|---|---|---|---|---|
| `@chakra-ui/react` | `3.38.0` (2026-11-03) | MIT | **Emotion runtime** (`@emotion/react >=11`) + `@ark-ui/react@5.40.3` | React `>=18` | Active (`2026-12-28`, 40.8k ★) |
| `@chakra-ui/cli` / `codemod` / `charts` | `3.38.0` (2026-11-03) | MIT | Snippets/typegen · jscodeshift · Recharts wrapper | React `>=18` | Same monorepo |
| `@ark-ui/react` | `5.40.3` (2026-12-10) | MIT | Headless **Zag.js `1.49.5`** state machines | React `>=18` | Active (`2026-12-28`, 5.5k ★) |
| `@ark-ui/vue` | `5.40.3` (2026-12-10) | MIT | Headless **Zag.js `1.49.5`** state machines | Vue `>=3.5` | Same monorepo |
| `@ark-ui/solid` | `5.40.3` (2026-12-10) | MIT | Headless **Zag.js `1.49.5`** state machines | Solid `>=1.6` | Same monorepo |
| `@ark-ui/svelte` | `5.25.4` (main `package.json`) | MIT | Headless **Zag.js `1.49.5`** state machines | Svelte `>=5.29` | Lags React/Vue/Solid version tags |
| Park UI (`chakra-ui/park-ui`, moved from `cschroeter/park-ui`) | Copy-in CLI (`@park-ui/cli` 1.0.x); `@park-ui/panda-preset` frozen at `0.43.1` (2024-11-22) | MIT | Ark UI + Panda CSS copy-in recipes (no published preset) | React, Solid (`bun.lock` pins Ark `5.30.0`, Panda `1.8.1`) | Low feature velocity: `2026-12-15` was `chore: update bun`; last code fix `2026-02-21`; last feature `2026-01-25` (`fea270c`); open issue `#577` asks about Panda v2 |

**Emotion / RSC reality check (Chakra UI v3):**
- Chakra v3 mirrors Panda CSS's **config API** (`createSystem`, tokens, recipes, slot recipes), **not** zero-runtime build-time CSS. `@emotion/react` serializes styles at runtime.
- Zero-Emotion build-time Chakra v4 is an **open draft RFC** (`chakra-ui/chakra-ui#10957`), not shipped.
- Next.js App Router (15 & 16): recipes need `"use client"`. Streaming UI through `<Suspense>` (default under Next.js 16 `cacheComponents: true`) fails hydration without `@emotion/cache` + `EmotionRegistry` (`chakra-ui/chakra-ui#10942`). If Turbopack emits `+<div className="chakra-xxx">` / `-<style data-emotion="css-global xxx">`, switch scripts to `next dev --webpack` and `next build --webpack`.
- **v2 → v3 is a rewrite:** mixed v2 + v3 installs are unsupported (`#9853`); v2 is maintenance-only. Run `npx @chakra-ui/codemod upgrade` (`--dry-run` first), then audit manually.

**Choose the right layer (`Not for X: use Y`):**
- **Not for** zero-runtime CSS inside strict RSC trees: use **Ark UI** + Tailwind v4 / CSS modules / Panda CSS (or wait for Chakra v4).
- **Not for** Vue, Solid, or Svelte apps: use **Ark UI** (`@ark-ui/vue`, `@ark-ui/solid`, `@ark-ui/svelte`).
- **Not for** Park UI expecting `@park-ui/panda-preset`: use `@park-ui/cli` 1.0.x copy-in recipes (and check Ark `5.30.0` vs `5.40.3` / Panda v2 status first).
- **Not for** drop-in Chakra v2 upgrades: run `npx @chakra-ui/codemod upgrade` on a separate branch.
- **Not for** React apps wanting style props without Tailwind: use **Chakra UI v3**.

---

## 2. Quick Setup & De-Defaulting

### 2.1 Chakra UI v3 Install & CLI

```bash
# Node >=20.x. Drop @emotion/styled, framer-motion, @chakra-ui/next-js, @chakra-ui/icons (removed in v3)
npm i @chakra-ui/react @emotion/react
npm i -D @chakra-ui/cli

npx @chakra-ui/cli snippet list                                    # inspect available closed snippets
npx @chakra-ui/cli snippet add                                     # core snippets (or: snippet add --all)
npx @chakra-ui/cli snippet add dialog tooltip toaster --outdir ./src/components/ui
npx @chakra-ui/cli typegen ./src/theme.ts                          # regenerate TS types after theme edits (run in postinstall/CI)
npx @chakra-ui/cli eject --outdir ./src/theme                      # only if replacing defaultConfig completely
```

### 2.2 De-Defaulted Theme (`src/theme.ts`)

Verified Chakra v3 defaults (`packages/react/src/theme/`):
- `fonts.ts`: `heading` and `body` both default to `Inter, -apple-system, ...`.
- `colors.ts`: `gray` is **already zinc** (`50: #fafafa` … `900: #18181b`, `950: #111111`); `black` is `#09090B`.
- `global-css.ts`: `html { colorPalette: "gray" }`, `"*": { fontFeatureSettings: '"cv11"' }`.
- **Contrast defects in stock tokens (computed WCAG ratios):**
  - `border.DEFAULT`: `gray.200` on `#ffffff` (**1.27:1**) / `gray.800` on `#09090b` (**1.34:1**) → fails SC 1.4.11 (`>=3:1`).
  - `border.emphasized`: `gray.300` on `#ffffff` (**1.48:1**) / `gray.700` on `#09090b` (**1.91:1**) → fails SC 1.4.11.
  - `fg.subtle`: `gray.400` on `#ffffff` (**2.56:1**) / `gray.500` on `#09090b` (**4.12:1**) → fails SC 1.4.3 (`4.5:1`).
  - `fg.error`: `red.500` (`#ef4444`) on `#ffffff` (**3.76:1**) → fails SC 1.4.3 text; swap to `red.600` (**4.83:1**).

```ts
import { createSystem, defaultConfig, defineConfig, defineRecipe, defineSlotRecipe } from "@chakra-ui/react"
import { fieldAnatomy } from "@chakra-ui/react/anatomy"

// Control border: zinc.500 (#71717a) gives 4.83:1 on #fff and 4.12:1 on #09090b (passes SC 1.4.11)
const inputRecipe = defineRecipe({
  base: { "--error-color": "colors.border.error" },
  variants: {
    variant: { outline: { borderColor: "border.control", _hover: { borderColor: "fg.muted" } } },
  },
})

const buttonRecipe = defineRecipe({
  variants: {
    // Stock outline button uses colorPalette.border (gray.200 = 1.27:1)
    variant: { outline: { "--outline-color": "colors.border.control" } },
  },
})

const fieldRecipe = defineSlotRecipe({
  slots: fieldAnatomy.keys(), // always import slots from @chakra-ui/react/anatomy
  base: {
    label: { fontWeight: "medium", color: "fg" },
    errorText: { color: "fg.error", fontWeight: "medium" },
    helperText: { color: "fg.muted" },
  },
})

export const system = createSystem(
  defaultConfig,
  defineConfig({
    globalCss: {
      html: { colorPalette: "brand", fontVariantNumeric: "lining-nums" },
      // Stock dialog/drawer/popover recipes run keyframes with no reduced-motion guard
      "@media (prefers-reduced-motion: reduce)": {
        "*, *::before, *::after": {
          animationDuration: "0.01ms !important",
          animationIterationCount: "1 !important",
          transitionDuration: "0.01ms !important",
          scrollBehavior: "auto !important",
        },
      },
    },
    theme: {
      tokens: {
        fonts: {
          heading: { value: `"Geist", system-ui, -apple-system, "Segoe UI", sans-serif` },
          body: { value: `"Geist", system-ui, -apple-system, "Segoe UI", sans-serif` },
          mono: { value: `"Geist Mono", ui-monospace, SFMono-Regular, Menlo, monospace` },
        },
        colors: {
          zinc: {
            50: { value: "#fafafa" }, 100: { value: "#f4f4f5" }, 200: { value: "#e4e4e7" },
            300: { value: "#d4d4d8" }, 400: { value: "#a1a1aa" }, 500: { value: "#71717a" },
            600: { value: "#52525b" }, 700: { value: "#3f3f46" }, 800: { value: "#27272a" },
            900: { value: "#18181b" }, 950: { value: "#09090b" },
          },
        },
      },
      semanticTokens: {
        colors: {
          fg: {
            subtle: { value: { _light: "{colors.zinc.600}", _dark: "{colors.zinc.400}" } }, // 7.73:1 / 7.76:1
            error: { value: { _light: "{colors.red.600}", _dark: "{colors.red.400}" } },   // 4.83:1 / 7.19:1
          },
          border: {
            control: { value: { _light: "{colors.zinc.500}", _dark: "{colors.zinc.500}" } },
            error: { value: { _light: "{colors.red.600}", _dark: "{colors.red.400}" } },
          },
          // Full semantic contract required so custom colorPalette works across all recipes
          brand: {
            solid: { value: { _light: "{colors.zinc.900}", _dark: "{colors.zinc.50}" } },
            contrast: { value: { _light: "{colors.white}", _dark: "{colors.zinc.950}" } },
            fg: { value: { _light: "{colors.zinc.900}", _dark: "{colors.zinc.100}" } },
            muted: { value: { _light: "{colors.zinc.200}", _dark: "{colors.zinc.800}" } },
            subtle: { value: { _light: "{colors.zinc.100}", _dark: "{colors.zinc.900}" } },
            emphasized: { value: { _light: "{colors.zinc.300}", _dark: "{colors.zinc.700}" } },
            border: { value: { _light: "{colors.zinc.500}", _dark: "{colors.zinc.500}" } },
            focusRing: { value: { _light: "{colors.zinc.900}", _dark: "{colors.zinc.100}" } },
          },
        },
      },
      recipes: { input: inputRecipe, button: buttonRecipe },
      slotRecipes: { field: fieldRecipe },
    },
  }),
)
```

### 2.3 Provider & Next.js App Router Setup

```tsx
// src/components/ui/provider.tsx — keep "use client" here, NOT on app/layout.tsx
"use client"
import { ChakraProvider } from "@chakra-ui/react"
import { ColorModeProvider, type ColorModeProviderProps } from "@/components/ui/color-mode"
import { system } from "@/theme"

export function Provider(props: ColorModeProviderProps) {
  return (
    <ChakraProvider value={system}> {/* omitting `value` throws TS2741 in v3 */}
      <ColorModeProvider {...props} />
    </ChakraProvider>
  )
}
```

```tsx
// app/layout.tsx — wrap with EmotionRegistry ONLY when streaming via <Suspense> / Next 16 Cache Components
import { EmotionRegistry } from "@/components/ui/emotion-registry" // npm i @emotion/cache; copy official singleton snippet
import { Provider } from "@/components/ui/provider"

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" suppressHydrationWarning> {/* required for next-themes class attribute */}
      <body><EmotionRegistry><Provider>{children}</Provider></EmotionRegistry></body>
    </html>
  )
}
// next.config.mjs: export default { experimental: { optimizePackageImports: ["@chakra-ui/react"] } }
```

### 2.4 Ark UI v5 Install & Cross-Framework Conventions

```bash
npm i @ark-ui/react   # React >=18  (5.40.3)
npm i @ark-ui/vue     # Vue >=3.5   (5.40.3)
npm i @ark-ui/solid   # Solid >=1.6 (5.40.3)
npm i @ark-ui/svelte  # Svelte >=5.29 (5.25.4 on main — verify changelog before assuming 5.40.x fixes)
```

Always use subpath imports (`@ark-ui/react/select`, `@ark-ui/react/anatomy`).

| Concern | React (`@ark-ui/react`) | Vue (`@ark-ui/vue`) | Solid (`@ark-ui/solid`) | Svelte (`@ark-ui/svelte`) |
|---|---|---|---|---|
| Class prop | `className` | `:class` / `class` | `class` | `class` |
| Portal | `<Portal>` (`@ark-ui/react/portal`) | `<Teleport to="body">` | `<Portal>` (`solid-js/web`) | `UNVERIFIED` |
| Event handler | `onInputValueChange={fn}` | `@input-value-change="fn"` | `onInputValueChange={fn}` | `onInputValueChange={fn}` |
| Composition | `asChild` + single JSX child | `:as-child="true"` + child | `asChild` + single child | `asChild`: `Snippet<[PropsFn<'button'>]>` |
| Reactive hook props | plain object | getter `useCombobox(() => ({ ... }))` (5.40.0+) | plain/reactive accessor | `UNVERIFIED` |
| Filter helper | `const { contains } = useFilter(...)` | `const f = useFilter(...); f.value.contains` | `useFilter(...)` | `useFilter(...)` |

**Ark UI CSS styling & stacking contract:**
- Parts emit `data-scope="<cmp>"`, `data-part="<part>"`, `data-state="open|closed"`, and `data-side="top|bottom|left|right"` (`5.39.x+`).
- Nested overlays emit `data-nested`, `data-has-nested`, `--nested-layer-count`, and `--layer-index` (zero-based).
- Define **one** shared `--z-index-overlay` base token and add `var(--layer-index, 0)` to it. Never write `z-index: var(--layer-index)` bare (`0`, `1`, `2` drop under page chrome). After `5.40.1`, `FloatingPanel.Positioner` omits inline `z-index` — set `z-index: var(--z-index)` explicitly.

---

## 3. Complete Component Catalog

### 3.1 Chakra UI v3 (`@chakra-ui/react@3.38.0` — 114 Doc Pages + Internal Primitives)

All imports from `"@chakra-ui/react"` unless marked `[snippet]` (`npx @chakra-ui/cli snippet add <slug>`, import `@/components/ui/<slug>`), `[ext]`, or `[internal]` (in `packages/react/src/components/`, no standalone MDX page).

#### Layout & Surfaces
| Component | Anatomy | Gotchas |
|---|---|---|
| `AbsoluteCenter` | `AbsoluteCenter` | `axis="both"\|"horizontal"\|"vertical"`. |
| `AspectRatio` | `AspectRatio` | Single child constrained to `ratio`. |
| `Bleed` | `Bleed` | Negative-margin breakout inside padded container. |
| `Box` | `Box` | Use `asChild` for Next.js `Image`. |
| `Card` | `Card.Root`, `Header`, `Title`, `Description`, `Body`, `Footer` | Never nest `Card.Root > Card.Root`; flatten with spacing/hairlines. |
| `Center` / `Circle` / `Square` | `Center`; `Circle`, `Square` `[internal]` | `Float` + `Circle` replaces v2 `AvatarBadge`. |
| `Container` / `Flex` / `Float` | `Container`, `Flex`, `Float` | `Float` anchors corner badge/dot onto another element. |
| `Grid` / `SimpleGrid` | `Grid`, `GridItem`; `SimpleGrid` | Use `gap` (not `spacing`); `columns={{ base: 1, md: 3 }}`. |
| `Group` | `Group` | Inline cluster with optional `attached` border merge. |
| `ScrollArea` | `ScrollArea.Root`, `Viewport`, `Content`, `Scrollbar`, `Thumb`, `Corner` | Single-axis overflow fix landed in `3.38.0`. |
| `Separator` | `Separator` | Replaces v2 `Divider`. |
| `Spacer` / `Sticky` | `Spacer`, `Sticky` `[internal]` | Flex spacer / sticky helper. |
| `Splitter` | `Splitter.Root`, `Panel`, `ResizeTrigger`, `ResizeTriggerSeparator`, `ResizeTriggerIndicator` | Resizable split panes (Ark UI). |
| `Stack` / `Wrap` | `Stack`, `HStack`, `VStack`; `Wrap`, `WrapItem` | `gap` replaces `spacing`; v2 `StackItem` removed (use `Box`). |

#### Typography & Formatting
| Component | Anatomy | Gotchas |
|---|---|---|
| `Blockquote` | `Blockquote.Root`, `Icon`, `Content`, `Caption` | Quoted text + citation. |
| `Code` / `CodeBlock` | `Code`; `CodeBlock.AdapterProvider`, `Root`, `Header`, `Title`, `Control`, `CopyTrigger`, `CopyIndicator`, `CollapseTrigger`, `CollapseText`, `CollapseIndicator`, `Content`, `Code`, `CodeText`, `Overlay` | Adapter package list `UNVERIFIED`. |
| `Em` / `Strong` / `Span` | `Em`; `Strong`, `Span` `[internal]` | Semantic inline primitives. |
| `FormatByte` / `FormatNumber` | `FormatByte`, `FormatNumber` | `Intl` wrappers; pair with `fontVariantNumeric="tabular-nums"`. |
| `Heading` / `Text` | `Heading`, `Text` | Set `as="h1".."h6"`. `lineClamp` / `truncate` replace `noOfLines` / `truncated`. |
| `Highlight` / `Mark` | `Highlight`, `Mark` | Substring highlight / `<mark>`. |
| `Kbd` | `Kbd`, `KbdGroup` (`3.38.0`) | `size`/`variant` cascade from `KbdGroup`. |
| `Link` / `LinkOverlay` | `Link`; `LinkBox`, `LinkOverlay` | Explicit `target="_blank" rel="noopener noreferrer"` (no `isExternal`). |
| `List` | `List.Root`, `Item`, `Indicator` | Replaces `OrderedList`/`UnorderedList` (`as="ol"\|"ul"`). |
| `Prose` | `Prose` `[snippet]` | Sanitize untrusted HTML before `dangerouslySetInnerHTML`. |

#### Actions & Triggers
| Component | Anatomy | Gotchas |
|---|---|---|
| `ActionBar` | `ActionBar.Root`, `Positioner`, `Content`, `SelectionTrigger`, `Separator`, `CloseTrigger` | Contextual bulk-action bar. |
| `Button` / `ButtonGroup` | `Button`, `ButtonGroup` | `loading`/`disabled`; icons as children (no `leftIcon`/`rightIcon`). Disabled links need `preventDefault` + `data-disabled`. |
| `Clipboard` | `Clipboard.Root`, `Label`, `Input`, `Trigger`, `Indicator`, `CopyText`, `ValueText` | Copy-to-clipboard machine. |
| `CloseButton` / `IconButton` | `CloseButton`, `IconButton` | Set `aria-label`; icon as child (no `icon`); `borderRadius="full"` (no `isRound`). |
| `DownloadTrigger` | `DownloadTrigger` | Client Blob/data file download. |
| `SkipNav` | `SkipNavLink`, `SkipNavContent` | Render `SkipNavLink` as first child inside `<body>`. |

#### Forms & Inputs
| Component | Anatomy | Gotchas |
|---|---|---|
| `Calendar` / `DatePicker` | `DatePicker.Root`, `Label`, `Control`, `Input`, `IndicatorGroup`, `Trigger`, `Positioner`, `Content`, `View`, `Header`, `DayTable`, `MonthTable`, `YearTable` | Inline `Calendar` reuses `DatePicker`; uses `@internationalized/date`. |
| `Checkbox` / `CheckboxGroup` / `Checkmark` | `Checkbox.Root`, `HiddenInput`, `Control`, `Indicator`, `Label`, `RootProvider`; `CheckboxGroup`; `Checkmark` | `checked="indeterminate"` (no `isIndeterminate`). |
| `CheckboxCard` | `CheckboxCard.Root`, `HiddenInput`, `Control`, `Content`, `Label`, `Description`, `Indicator`, `Addon` | Rich selectable card checkbox. |
| `ColorPicker` / `ColorSwatch` | `ColorPicker.Root`, `HiddenInput`, `Label`, `Control`, `Input`, `Trigger`, `Positioner`, `Content`, `Area`, `EyeDropper`, `Sliders`, `ChannelSlider`, `ChannelInput`, `ChannelText`, `FormatSelect`, `SwatchGroup`, `SwatchTrigger`, `Swatch`, `ValueSwatch`, `ValueText`, `SwatchIndicator`, `RootProvider`; `ColorSwatch`, `ColorSwatchMix` | Note `EyeDropper` vs Ark `EyeDropperTrigger`. |
| `Combobox` | `Combobox.Root`, `Label`, `Control`, `Input`, `IndicatorGroup`, `ClearTrigger`, `Trigger`, `Positioner`, `Content`, `Empty`, `ItemGroup`, `ItemGroupLabel`, `Item`, `ItemText`, `ItemIndicator`, `RootProvider` | Use for >15 options or filterable/async lists. |
| `DateInput` | `DateInput.Root`, `Label`, `Control`, `SegmentGroup`, `Segment`, `Segments`, `HiddenInput` | Locale-aware segmented date input (`@internationalized/date`). |
| `Editable` | `Editable.Root`, `Preview`, `Input` | `onValueCommit`/`onValueRevert`/`submitMode="enter"`. |
| `Field` / `Fieldset` | `Field.Root`, `Label`, `RequiredIndicator`, `HelperText`, `ErrorText`, `ErrorIcon`; `Fieldset.Root`, `Legend`, `Content` | Replaces `FormControl`. `invalid` drives `aria-invalid` + error visibility. |
| `FileUpload` | `FileUpload.Root`, `HiddenInput`, `Label`, `Dropzone`, `DropzoneContent`, `Trigger`, `ItemGroup`, `Item`, `ItemPreview`, `ItemFileName`, `ItemSizeText`, `ItemDeleteTrigger` | Note `ItemFileName` vs Ark `ItemName`. |
| `Input` / `InputGroup` / `Textarea` | `Input`, `Textarea`; `InputGroup`, `InputAddon`, `InputElement` `[internal]` | `variant="outline"\|"subtle"\|"flushed"`. |
| `Listbox` | `Listbox.Root`, `Label`, `Content`, `Item`, `ItemText`, `ItemIndicator` | Inline selectable list (no popup). |
| `NativeSelect` / `Select` | `NativeSelect.Root`, `Field`, `Indicator`; `Select.Root`, `HiddenSelect`, `Label`, `Control`, `Trigger`, `ValueText`, `IndicatorGroup`, `Indicator`, `ClearTrigger`, `Positioner`, `Content`, `ItemGroup`, `ItemGroupLabel`, `Item` | `NativeSelect` replaces v2 `<Select>`. Compound `Select` needs `createListCollection`. |
| `NumberInput` | `NumberInput.Root`, `Label`, `ValueText`, `Scrubber`, `Input`, `Control`, `IncrementTrigger`, `DecrementTrigger` | `allowOverflow` replaces inverted `keepWithinRange`; overlap fixed in `3.38.0`. |
| `PasswordInput` | `PasswordInput`, `PasswordStrengthMeter` `[snippet]` | Closed snippet (separate from Ark `PasswordInput.*`). |
| `PinInput` | `PinInput.Root`, `HiddenInput`, `Control`, `Input` | `value`/`defaultValue` is `string[]`. |
| `RadioGroup` / `RadioCard` / `Radiomark` | `RadioGroup.Root`, `Item`, `ItemHiddenInput`, `ItemIndicator`, `ItemText`; `RadioCard.Root`, `Label`, `Item`, `ItemHiddenInput`, `ItemControl`, `ItemContent`, `ItemText`, `ItemDescription`, `ItemIndicator`; `Radiomark` | Prefer for 2–5 deferred single choices inside `Fieldset.Root`. |
| `RatingGroup` | `RatingGroup.Root`, `Label`, `HiddenInput`, `Control`, `Item`, `ItemIndicator` | Star/icon rating input. |
| `RichTextEditor` | `RichTextEditor.Root`, `Toolbar`, `ControlGroup`, `Content`, `Control.*` `[snippet][ext]` | Requires `@tiptap/starter-kit` (+ optional Tiptap extensions). |
| `Slider` | `Slider.Root`, `Label`, `ValueText`, `Control`, `Track`, `Range`, `Thumb`, `DraggingIndicator`, `HiddenInput`, `MarkerGroup`, `Marker` | Replaces both v2 `Slider` & `RangeSlider` (`number[]`). |
| `Switch` / `Toggle` | `Switch.Root`, `HiddenInput`, `Control`, `Thumb`, `Label`; `Toggle` `[internal]` | `Switch` = immediate effect only; use `Checkbox` for Save forms. |
| `TagsInput` | `TagsInput.Root`, `Label`, `Control`, `Item`, `ItemPreview`, `ItemText`, `ItemDeleteTrigger`, `ItemInput`, `Input` | Multi-value chip input. |

#### Navigation, Disclosure & Overlays
| Component | Anatomy | Gotchas |
|---|---|---|
| `Accordion` | `Accordion.Root`, `Item`, `ItemTrigger`, `ItemIndicator`, `ItemContent`, `ItemBody` | `ItemBody` inside `ItemContent` (not in Ark). |
| `Breadcrumb` | `Breadcrumb.Root`, `List`, `Item`, `Link`, `CurrentLink`, `Separator`, `Ellipsis` | Explicit `<Breadcrumb.Separator />` (no `separator` prop). |
| `Collapsible` | `Collapsible.Root`, `Trigger`, `Indicator`, `Content`, `Context` | Replaces v2 `Collapse`; `open` replaces `in`. |
| `Command` | `Command.Provider`, `Dialog`, `DialogTrigger`, `DialogBackdrop`, `DialogContent`, `Root`, `Control`, `Indicator`, `Input`, `List`, `ItemGroup`, `ItemGroupLabel`, `Item`, `ItemText`, `ItemCommand`, `Separator`, `Empty`, `Loading`, `Footer`, `RootProvider` | `Cmd+K` palette. |
| `Menu` / `NavigationMenu` | `Menu.Root`, `Trigger`, `Positioner`, `Content`, `Arrow`, `Item`, `ItemGroup`, `Separator`, `CheckboxItem`, `RadioItemGroup`, `RadioItem`, `ItemIndicator`; `NavigationMenu.Root`, `List`, `Item`, `Trigger`, `TriggerIndicator`, `Content`, `Link`, `Indicator`, `ViewportPositioner`, `Viewport` | Never use `Menu` (`role="menu"`) for site nav; use `NavigationMenu` / disclosure `<button>`. |
| `Pagination` | `Pagination.Root`, `PrevTrigger`, `Item`, `Items`, `Ellipsis`, `PageText`, `NextTrigger`, `Context` | Set `type="link"` + `getPageUrl` for `<a>` links (Ark `5.40.0+`). |
| `SegmentGroup` (`segmented-control.mdx`) | `SegmentGroup.Root`, `Indicator`, `Item`, `ItemText`, `ItemHiddenInput` | Immediate filter/mode switch (2–5 options). |
| `Steps` | `Steps.Root`, `List`, `Item`, `Trigger`, `Indicator`, `Title`, `Description`, `Separator`, `Content`, `CompletedContent`, `PrevTrigger`, `NextTrigger` | Replaces `Stepper`; `step` replaces `index`. |
| `Tabs` | `Tabs.Root`, `List`, `Trigger`, `Indicator`, `Content` | Distinct peer panes; not for filtering one list. |
| `TreeView` | `TreeView.Root`, `Label`, `Tree`, `Branch`, `BranchControl`, `BranchIndicator`, `BranchText`, `BranchContent`, `BranchIndentGuide`, `Item` | Requires `createTreeCollection`. |
| `Dialog` / `Drawer` / `OverlayManager` | `Dialog.Root`, `Trigger`, `Backdrop`, `Positioner`, `Content`, `CloseTrigger`, `Header`, `Title`, `Body`, `Description`, `Footer`; `Drawer.*` (same core parts); `createOverlay` (`overlay.Viewport`) | Max 1 modal. `Dialog` `size={{ mdDown: "full", md: "lg" }}` (not `base`); supports single `Root` + `value` on triggers. `Drawer` uses `placement="start"\|"end"`. |
| `FloatingPanel` / `HoverCard` | `FloatingPanel.Root`, `Trigger`, `Positioner`, `Content`, `Header`, `DragTrigger`, `Title`, `Control`, `StageTrigger`, `CloseTrigger`, `Body`, `ResizeTriggers`; `HoverCard.Root`, `Trigger`, `Positioner`, `Content`, `Arrow`, `ArrowTip` | `HoverCard` replaces `Popover trigger="hover"`. |
| `Popover` / `Portal` / `Tooltip` / `ToggleTip` / `Tour` | `Popover.Root`, `Trigger`, `Positioner`, `Content`, `CloseTrigger`, `Arrow`, `ArrowTip`, `Body`, `Title`; `Portal`; `Tooltip` `[snippet]`; `ToggleTip` `[snippet]`; `Tour.Root`, `Backdrop`, `Spotlight`, `Positioner`, `Content`, `Arrow`, `ArrowTip`, `CloseTrigger`, `Title`, `Description`, `Control`, `ProgressText`, `Actions`, `ActionTrigger` | `Popover.Trigger` requires `asChild`. Never hide critical errors/instructions in `Tooltip`. |

#### Data Display, Feedback, Utilities & Charts
| Component | Anatomy | Gotchas |
|---|---|---|
| `Alert` | `Alert.Root`, `Indicator`, `Content`, `Title`, `Description` | Use inside `Dialog.Body` instead of corner `Toaster`. |
| `Avatar` / `Badge` / `Tag` / `Status` | `Avatar.Root`, `Fallback`, `Image`, `Icon`, `Group`, `RootProvider`; `Badge`; `Tag.Root`, `StartElement`, `Label`, `EndElement`, `CloseTrigger`; `Status.Root`, `Indicator` | Pair `Status` dot with text (never color alone); add `VisuallyHidden` for bare `Badge` counts. |
| `Carousel` / `Marquee` / `QrCode` | `Carousel.Root`, `ItemGroup`, `Item`, `Control`, `PrevTrigger`, `NextTrigger`, `Indicators`, `IndicatorGroup`, `Indicator`, `AutoplayTrigger`, `AutoplayIndicator`, `ProgressText`, `RootProvider`; `Marquee.Root`, `Viewport`, `Content`, `Item`; `QrCode.Root`, `Frame`, `Pattern`, `Overlay`, `DownloadTrigger` | `Carousel` requires `slideCount`. `Marquee` needs pause control + reduced-motion stop (WCAG 2.2.2). |
| `DataList` / `EmptyState` / `Timeline` | `DataList.Root`, `Item`, `ItemLabel`, `ItemValue`; `EmptyState.Root`, `Content`, `Indicator`, `Title`, `Description`; `Timeline.Root`, `Item`, `Connector`, `Separator`, `Indicator`, `Content`, `Title`, `Description` | `DataList` renders `<dl>/<dt>/<dd>` entity metadata. |
| `Icon` / `Image` / `Stat` | `Icon`; `Image`; `Stat.Root`, `Label`, `ValueText`, `HelpText`, `UpIndicator`, `DownIndicator` | `objectFit`/`objectPosition` replace `fit`/`align`. Put `tabular-nums` on `Stat.ValueText`. |
| `Progress` / `ProgressCircle` / `Skeleton` / `Spinner` | `Progress.Root`, `Label`, `ValueText`, `Track`, `Range`; `ProgressCircle.Root`, `Circle`, `Track`, `Range`, `ValueText`; `Skeleton`, `SkeletonCircle`, `SkeletonText`; `Spinner` | `striped`/`animated` (Progress); `loading` replaces inverted `isLoaded` (Skeleton); `borderWidth`/`animationDuration` (Spinner). |
| `Table` | `Table.ScrollArea`, `Root`, `Caption`, `ColumnGroup`, `Header`, `Body`, `Footer`, `Row`, `ColumnHeader`, `Cell` | `Table.Root native` cuts Emotion overhead on large tables. `ColumnGroup` accepts `htmlWidth` only. |
| `Toast` | `Toaster` `[snippet]` (`createToaster`, `Toaster`, `Toast.Root`, `Indicator`, `Title`, `Description`, `ActionTrigger`, `CloseTrigger`) | Transient undo/non-blocking only; **never** inside an open modal. |
| Utilities / Providers | `ClientOnly`, `For`, `Show`, `Presence`, `Theme`, `EnvironmentProvider`, `LocaleProvider`, `VisuallyHidden`, `FocusTrap` `[internal]`, `Loader` `[internal]` | `Presence` replaces `Fade`/`ScaleFade`/`Slide`/`SlideFade` (`present`). `Show`/`Hide` breakpoint helpers removed → `hideFrom`/`hideBelow`. |
| `@chakra-ui/charts` `[ext]` | `Chart`, `BarList`, `BarSegment` + Recharts (`Area`, `AreaChart`, `Bar`, `BarChart`, `CartesianGrid`, `ErrorBar`, `Legend`, `Line`, `LineChart`, `Pie`, `PieChart`, `PolarAngleAxis`, `PolarGrid`, `PolarRadiusAxis`, `Radar`, `RadarChart`, `Rectangle`, `ReferenceArea`, `ReferenceDot`, `ReferenceLine`, `Scatter`, `ScatterChart`, `Sector`, `Tooltip`, `XAxis`, `YAxis`) | Requires `recharts`. Provide accessible caption or table fallback. |

### 3.2 Ark UI v5 Module Index (`61` Modules in `packages/react/src/components/index.ts` + `Hotkeys` + `Collections`)

Import path: `import { Foo } from '@ark-ui/<fw>/<slug>'`.

#### Ark-Only / Distinct Primitives & Utilities
| Module (`slug`) | Anatomy / Export | Notes |
|---|---|---|
| `AngleSlider` (`angle-slider`) | `Root`, `Label`, `Control`, `Thumb`, `MarkerGroup`, `Marker`, `ValueText`, `HiddenInput` | Dial / azimuth input. |
| `ImageCropper` (`image-cropper`) | `Root`, `Viewport`, `Image`, `Selection`, `Handle`, `Grid` | Interactive cropper. |
| `JsonTreeView` (`json-tree-view`) | `Root`, `Tree` (`defaultExpandedDepth`, `data`, `arrow`) | JSON inspector. |
| `PasswordInput` (`password-input`) | `Root`, `Label`, `Control`, `Input`, `VisibilityTrigger`, `Indicator` | First-class machine (Chakra uses snippet). |
| `SignaturePad` (`signature-pad`) | `Root`, `Label`, `Control`, `Segment`, `ClearTrigger`, `Guide` | `5.40.2` added `invalid` & `data-readonly`. |
| `Swap` (`swap`) | `Root`, `Indicator` | Animated 2-state swap. |
| `Timer` (`timer`) | `Root`, `Area`, `Item`, `Separator`, `Control`, `ActionTrigger` | Use `tabular-nums`. |
| `Toc` (`toc`) | `Root`, `Content`, `Nav`, `Title`, `List`, `Indicator`, `Item`, `Link` | **`5.40.0`:** `Toc.Nav` emits `data-part="nav"` (was `"root"`). |
| `Toggle` / `ToggleGroup` | `Toggle.Root`, `Indicator`; `ToggleGroup.Root`, `Item` | Pressable button / toolbar group. |
| `Frame` / `Hotkeys` | `Frame` (`title`, `head`); `useHotkey`, `useHotkeys`, `useFormatHotkey` | Iframe portal / `@zag-js/hotkeys` (`mod+K`, `G > H`). |
| `Format` / `Collections` / `Factory` | `Format.{Byte,Number,Time,RelativeTime}`; `createListCollection`, `useListCollection`, `createTreeCollection`, `AsyncList`, `ListSelection`; `ark.<tag>` | `Format.Time` uses separate `amLabel`/`pmLabel` (`5.34.1+`). |

#### Shared Ark UI Modules (exact subpath & anatomy)
`accordion` (`Root`, `Item`, `ItemTrigger`, `ItemIndicator`, `ItemContent` — **no** `ItemBody`), `avatar` (`Root`, `Fallback`, `Image`), `carousel` (`Root`, `Control`, `PrevTrigger`, `NextTrigger`, `ItemGroup`, `Item`, `IndicatorGroup`, `Indicator`), `checkbox` (`Root`, `Control`, `Indicator`, `Label`, `HiddenInput`), `client-only`, `clipboard` (`Root`, `Label`, `Control`, `Input`, `Trigger`, `Indicator`), `collapsible` (`Root`, `Trigger`, `Indicator`, `Content`), `color-picker` (`Root`, `Label`, `Control`, `ChannelInput`, `Trigger`, `ValueSwatch`, `Positioner`, `Content`, `Area`, `AreaBackground`, `AreaThumb`, `EyeDropperTrigger`, `ChannelSlider`, `ChannelSliderTrack`, `ChannelSliderThumb`, `SwatchGroup`, `SwatchTrigger`, `Swatch`, `HiddenInput`), `combobox` (`Root`, `Label`, `Control`, `Input`, `Trigger`, `ClearTrigger`, `Positioner`, `Content`, `Empty`, `ItemGroup`, `ItemGroupLabel`, `Item`, `ItemText`, `ItemIndicator`, `Context`, `RootProvider`), `date-input` (`Root`, `Label`, `Control`, `SegmentGroup`, `Segment`, `HiddenInput`), `date-picker` (`Root`, `Label`, `Control`, `Input`, `Trigger`, `ClearTrigger`, `Positioner`, `Content`, `View`, `ViewControl`, `PrevTrigger`, `ViewTrigger`, `RangeText`, `NextTrigger`, `Table`, `TableHead`, `TableRow`, `TableHeader`, `TableBody`, `TableCell`, `TableCellTrigger`), `dialog` (`Root`, `Trigger`, `Backdrop`, `Positioner`, `Content`, `Title`, `Description`, `CloseTrigger`, `Context`, `RootProvider`), `download-trigger`, `drawer` (`Root`, `Trigger`, `Backdrop`, `Positioner`, `Content`, `Grabber`, `GrabberIndicator`, `Title`, `Description`, `CloseTrigger`), `editable` (`Root`, `Label`, `Area`, `Input`, `Preview`, `Control`, `EditTrigger`, `SubmitTrigger`, `CancelTrigger`), `field` (`Root`, `Label`, `Input`, `Textarea`, `Select`, `HelperText`, `ErrorText`), `fieldset` (`Root`, `Legend`, `HelperText`, `ErrorText`), `file-upload` (`Root`, `Label`, `Dropzone`, `Trigger`, `ItemGroup`, `Item`, `ItemPreview`, `ItemPreviewImage`, `ItemName`, `ItemSizeText`, `ItemDeleteTrigger`, `ClearTrigger`, `HiddenInput`), `floating-panel` (`Root`, `Trigger`, `Positioner`, `Content`, `DragTrigger`, `Header`, `Title`, `Control`, `StageTrigger`, `CloseTrigger`, `Body`, `ResizeTrigger`), `focus-trap`, `highlight`, `hover-card` (`Root`, `Trigger`, `Positioner`, `Arrow`, `ArrowTip`, `Content`), `listbox` (`Root`, `Label`, `Content`, `ItemGroup`, `ItemGroupLabel`, `Item`, `ItemText`, `ItemIndicator`, `ValueText`), `marquee` (`Root`, `Edge`, `Viewport`, `Content`, `Item`), `menu` (`Root`, `Trigger`, `Indicator`, `Positioner`, `Content`, `Arrow`, `ArrowTip`, `Item`, `ItemGroup`, `ItemGroupLabel`, `Separator`, `ContextTrigger`), `navigation-menu` (`Root`, `List`, `Item`, `Trigger`, `ItemIndicator`, `Content`, `Link`, `Indicator`, `Arrow`, `ViewportPositioner`, `Viewport`), `number-input` (`Root`, `Label`, `Scrubber`, `Control`, `Input`, `IncrementTrigger`, `DecrementTrigger`), `pagination` (`Root`, `PrevTrigger`, `Item`, `Ellipsis`, `NextTrigger`, `FirstTrigger`, `LastTrigger`), `pin-input` (`Root`, `Label`, `Control`, `Input`, `HiddenInput`), `popover` (`Root`, `Trigger`, `Anchor`, `Positioner`, `Arrow`, `ArrowTip`, `Content`, `Title`, `Description`, `CloseTrigger`), `portal`, `presence`, `progress` (linear: `Root`, `Label`, `ValueText`, `Track`, `Range`; circular: `Circle`, `CircleTrack`, `CircleRange`), `qr-code` (`Root`, `Frame`, `Pattern`, `Overlay`, `DownloadTrigger`), `radio-group` (`Root`, `Label`, `Indicator`, `Item`, `ItemControl`, `ItemText`, `ItemHiddenInput`), `rating-group` (`Root`, `Label`, `Control`, `Item`, `ItemContext`, `HiddenInput`), `scroll-area` (`Root`, `Viewport`, `Content`, `Scrollbar`, `Thumb`, `Corner`), `segment-group` (`Root`, `Indicator`, `Item`, `ItemText`, `ItemControl`, `ItemHiddenInput`), `select` (`Root`, `Label`, `Control`, `Trigger`, `ValueText`, `ClearTrigger`, `Indicator`, `Positioner`, `Content`, `ItemGroup`, `ItemGroupLabel`, `Item`, `ItemText`, `ItemIndicator`, `HiddenSelect`, `Context`, `RootProvider`), `slider` (`Root`, `Label`, `ValueText`, `Control`, `Track`, `Range`, `Thumb`, `HiddenInput`, `MarkerGroup`, `Marker`), `splitter` (`Root`, `Panel`, `ResizeTrigger`, `ResizeTriggerIndicator`), `steps` (`Root`, `List`, `Item`, `Trigger`, `Indicator`, `Separator`, `Content`, `CompletedContent`, `PrevTrigger`, `NextTrigger`), `switch` (`Root`, `Control`, `Thumb`, `Label`, `HiddenInput`), `tabs` (`Root`, `List`, `Trigger`, `Indicator`, `Content`), `tags-input` (`Root`, `Label`, `Control`, `Item`, `ItemPreview`, `ItemText`, `ItemDeleteTrigger`, `ItemInput`, `Input`, `ClearTrigger`, `HiddenInput`), `toast` (`Toast.Root`, `Title`, `Description`, `ActionTrigger`, `CloseTrigger`, `Toaster`, `createToaster`), `tooltip` (`Root`, `Trigger`, `Positioner`, `Arrow`, `ArrowTip`, `Content`), `tour` (`Root`, `Backdrop`, `Spotlight`, `Positioner`, `Content`, `Arrow`, `ArrowTip`, `Title`, `Description`, `ProgressText`, `CloseTrigger`, `Actions`, `ActionTrigger`), `tree-view` (`Root`, `Label`, `Tree`, `NodeProvider`, `Branch`, `BranchControl`, `BranchIndicator`, `BranchText`, `BranchContent`, `BranchIndentGuide`, `Item`, `ItemText`).

---

## 4. Three Working Tutorials

### Tutorial 1 — Chakra UI v3: Validated `Field` Form + `Dialog` Confirm (No Corner Toast in Modal)

```tsx
"use client"
import { Alert, Box, Button, Dialog, Field, Fieldset, HStack, Input, NativeSelect, Portal, Stack } from "@chakra-ui/react"
import { useRef, useState } from "react"

type Errors = Partial<Record<"name" | "email", string>>

export function MemberForm({ onRevoke }: { onRevoke: (email: string) => Promise<void> }) {
  const [name, setName] = useState("")
  const [email, setEmail] = useState("")
  const [role, setRole] = useState("viewer")
  const [errors, setErrors] = useState<Errors>({})
  const [saving, setSaving] = useState(false)
  const [dialogOpen, setDialogOpen] = useState(false)
  const [revokeError, setRevokeError] = useState<string | null>(null)
  const [revoking, setRevoking] = useState(false)

  const nameRef = useRef<HTMLInputElement>(null)
  const emailRef = useRef<HTMLInputElement>(null)
  const cancelRef = useRef<HTMLButtonElement>(null)

  function handleSubmit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault()
    const next: Errors = {}
    if (name.trim().length < 2) next.name = "Enter at least 2 characters."
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.trim())) next.email = "Enter a valid email address."
    setErrors(next)
    if (next.name) { nameRef.current?.focus(); return } // move keyboard focus to first error
    if (next.email) { emailRef.current?.focus(); return }
    setSaving(true)
    setTimeout(() => setSaving(false), 300) // replace with API call; map server errors via setErrors
  }

  async function confirmRevoke() {
    setRevoking(true)
    setRevokeError(null)
    try {
      await onRevoke(email || "member@example.com")
      setDialogOpen(false)
    } catch {
      setRevokeError("Revoke failed. Check permissions and retry.") // never fire toaster.create() inside an open Dialog
    } finally {
      setRevoking(false)
    }
  }

  return (
    <Box as="form" noValidate onSubmit={handleSubmit} maxW="md">
      <Fieldset.Root size="md">
        <Fieldset.Legend fontWeight="semibold">Member access</Fieldset.Legend>
        <Stack gap="4" mt="3">
          <Field.Root required invalid={Boolean(errors.name)}>
            <Field.Label>Full name <Field.RequiredIndicator /></Field.Label>
            <Input ref={nameRef} name="name" value={name} onChange={(e) => setName(e.target.value)} autoComplete="name" />
            {errors.name && <Field.ErrorText><Field.ErrorIcon />{errors.name}</Field.ErrorText>}
          </Field.Root>

          <Field.Root required invalid={Boolean(errors.email)}>
            <Field.Label>Work email <Field.RequiredIndicator /></Field.Label>
            <Input ref={emailRef} type="email" name="email" value={email} onChange={(e) => setEmail(e.target.value)} autoComplete="email" />
            <Field.HelperText>Invites expire in 7 days.</Field.HelperText>
            {errors.email && <Field.ErrorText><Field.ErrorIcon />{errors.email}</Field.ErrorText>}
          </Field.Root>

          <Field.Root>
            <Field.Label>Role</Field.Label>
            <NativeSelect.Root> {/* 3 fixed options -> NativeSelect, not portal Select */}
              <NativeSelect.Field name="role" value={role} onChange={(e) => setRole(e.target.value)}>
                <option value="viewer">Viewer</option>
                <option value="editor">Editor</option>
                <option value="admin">Admin</option>
              </NativeSelect.Field>
              <NativeSelect.Indicator />
            </NativeSelect.Root>
          </Field.Root>

          <HStack gap="3" pt="2">
            {/* Keep Submit enabled so users discover inline validation errors */}
            <Button type="submit" loading={saving} loadingText="Saving">Save changes</Button>
            <Button type="button" variant="outline" colorPalette="red" onClick={() => setDialogOpen(true)}>Revoke access</Button>
          </HStack>
        </Stack>
      </Fieldset.Root>

      <Dialog.Root
        role="alertdialog"
        open={dialogOpen}
        onOpenChange={(e) => { setDialogOpen(e.open); if (!e.open) setRevokeError(null) }}
        placement="center"
        size={{ mdDown: "full", md: "sm" }} // mdDown prevents base->md style leak
        initialFocusEl={() => cancelRef.current} // safe action receives initial focus
      >
        <Portal>
          <Dialog.Backdrop />
          <Dialog.Positioner>
            <Dialog.Content>
              <Dialog.Header><Dialog.Title>Revoke workspace access?</Dialog.Title></Dialog.Header>
              <Dialog.Body>
                <Stack gap="3">
                  <Dialog.Description>Sessions end immediately and API tokens owned by this member stop working.</Dialog.Description>
                  {revokeError && <Alert.Root status="error"><Alert.Indicator /><Alert.Description>{revokeError}</Alert.Description></Alert.Root>}
                </Stack>
              </Dialog.Body>
              <Dialog.Footer>
                <Dialog.CloseTrigger asChild><Button ref={cancelRef} variant="outline">Cancel</Button></Dialog.CloseTrigger>
                <Button colorPalette="red" loading={revoking} loadingText="Revoking" onClick={confirmRevoke}>Revoke</Button>
              </Dialog.Footer>
            </Dialog.Content>
          </Dialog.Positioner>
        </Portal>
      </Dialog.Root>
    </Box>
  )
}
```

### Tutorial 2 — Chakra UI v3: Dashboard `Stat` + `Table` w/ `tabular-nums`

```tsx
"use client"
import { Box, Card, EmptyState, FormatNumber, Heading, SimpleGrid, Stack, Stat, Status, Table, Text, VisuallyHidden } from "@chakra-ui/react"

interface Invoice { id: string; customer: string; status: "paid" | "pending" | "overdue"; seats: number; amountUsd: number }

const STATUS_MAP = {
  paid: { colorPalette: "green", label: "Paid" },
  pending: { colorPalette: "orange", label: "Pending" },
  overdue: { colorPalette: "red", label: "Overdue" },
} as const

export function BillingDashboard({ invoices }: { invoices: Invoice[] }) {
  const mrr = invoices.reduce((sum, inv) => sum + inv.amountUsd, 0)
  const totalSeats = invoices.reduce((sum, inv) => sum + inv.seats, 0)
  const overdueCount = invoices.filter((inv) => inv.status === "overdue").length

  return (
    <Box as="main" maxW="7xl" mx="auto" px={{ base: "4", md: "6" }} py="6">
      <Stack gap="6">
        <Heading as="h1" size="xl">Billing overview</Heading>

        {/* Flat Card grid — never nest Card.Root inside Card.Root */}
        <SimpleGrid columns={{ base: 1, sm: 2, lg: 3 }} gap="4">
          <Card.Root variant="outline" borderColor="border.control">
            <Card.Body><Stat.Root>
              <Stat.Label>Monthly recurring</Stat.Label>
              <Stat.ValueText fontVariantNumeric="tabular-nums">
                <FormatNumber value={mrr} style="currency" currency="USD" maximumFractionDigits={0} />
              </Stat.ValueText>
            </Stat.Root></Card.Body>
          </Card.Root>
          <Card.Root variant="outline" borderColor="border.control">
            <Card.Body><Stat.Root>
              <Stat.Label>Active seats</Stat.Label>
              <Stat.ValueText fontVariantNumeric="tabular-nums"><FormatNumber value={totalSeats} /></Stat.ValueText>
            </Stat.Root></Card.Body>
          </Card.Root>
          <Card.Root variant="outline" borderColor="border.control">
            <Card.Body><Stat.Root>
              <Stat.Label>Overdue invoices</Stat.Label>
              <Stat.ValueText fontVariantNumeric="tabular-nums" color={overdueCount > 0 ? "fg.error" : "fg"}>
                <FormatNumber value={overdueCount} />
              </Stat.ValueText>
            </Stat.Root></Card.Body>
          </Card.Root>
        </SimpleGrid>

        <Box>
          <Heading as="h2" size="md" mb="3">Invoices</Heading>
          {invoices.length === 0 ? (
            <EmptyState.Root><EmptyState.Content>
              <EmptyState.Title>No invoices match</EmptyState.Title>
              <EmptyState.Description>Clear filters or adjust the billing period.</EmptyState.Description>
            </EmptyState.Content></EmptyState.Root>
          ) : (
            <Table.ScrollArea borderWidth="1px" borderColor="border.control" borderRadius="l2">
              {/* `native` renders raw HTML thead/tbody/tr/th/td — eliminates Emotion runtime overhead on big tables */}
              <Table.Root size="sm" variant="line" interactive native>
                <Table.Caption><VisuallyHidden>Monthly customer invoices</VisuallyHidden></Table.Caption>
                <Table.Header><Table.Row>
                  <Table.ColumnHeader>Invoice</Table.ColumnHeader>
                  <Table.ColumnHeader>Customer</Table.ColumnHeader>
                  <Table.ColumnHeader>Status</Table.ColumnHeader>
                  <Table.ColumnHeader textAlign="end">Seats</Table.ColumnHeader>
                  <Table.ColumnHeader textAlign="end">Amount</Table.ColumnHeader>
                </Table.Row></Table.Header>
                <Table.Body>
                  {invoices.map((inv) => {
                    const st = STATUS_MAP[inv.status]
                    return (
                      <Table.Row key={inv.id}>
                        <Table.Cell fontFamily="mono" fontVariantNumeric="tabular-nums">{inv.id}</Table.Cell>
                        <Table.Cell><Text lineClamp={1}>{inv.customer}</Text></Table.Cell>
                        <Table.Cell>
                          <Status.Root colorPalette={st.colorPalette}><Status.Indicator />{st.label}</Status.Root>
                        </Table.Cell>
                        {/* v3 replaced `isNumeric` with textAlign="end" + explicit tabular-nums */}
                        <Table.Cell textAlign="end" fontVariantNumeric="tabular-nums"><FormatNumber value={inv.seats} /></Table.Cell>
                        <Table.Cell textAlign="end" fontVariantNumeric="tabular-nums"><FormatNumber value={inv.amountUsd} style="currency" currency="USD" /></Table.Cell>
                      </Table.Row>
                    )
                  })}
                </Table.Body>
              </Table.Root>
            </Table.ScrollArea>
          )}
        </Box>
      </Stack>
    </Box>
  )
}
```

### Tutorial 3 — Ark UI v5: Cross-Framework `Combobox` + `Select` + `Dialog` (`data-part` CSS + Reduced Motion)

Shared stylesheet (`ark-controls.css` — React, Vue, Solid, Svelte):

```css
:root { --bg: #fff; --fg: #18181b; --border-control: #71717a; --hover: #f4f4f5; --accent: #18181b; --error: #dc2626; --z-index-overlay: 1000; }
@media (prefers-color-scheme: dark) {
  :root { --bg: #09090b; --fg: #fafafa; --border-control: #71717a; --hover: #18181b; --accent: #fafafa; --error: #f87171; }
}
[data-scope="combobox"][data-part="root"],
[data-scope="select"][data-part="root"] { display: flex; flex-direction: column; gap: 0.375rem; max-width: 22rem; }
[data-scope="combobox"][data-part="control"],
[data-scope="select"][data-part="trigger"] {
  display: flex; align-items: center; justify-content: space-between;
  min-height: 2.5rem; padding: 0 0.75rem; border: 1px solid var(--border-control); border-radius: 0.375rem; background: var(--bg); color: var(--fg);
}
[data-scope="combobox"][data-part="input"] { flex: 1; min-width: 0; border: 0; background: transparent; color: inherit; outline: none; }
[data-scope="combobox"][data-part="control"]:focus-within,
[data-scope="select"][data-part="trigger"]:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
/* Poppers: add --layer-index to shared base; Zag syncs computed z-index to positioner as --z-index */
[data-scope="combobox"][data-part="content"],
[data-scope="select"][data-part="content"] {
  z-index: calc(var(--z-index-overlay) + var(--layer-index, 0));
  min-width: var(--reference-width); padding: 0.25rem; border: 1px solid var(--border-control); border-radius: 0.375rem; background: var(--bg); color: var(--fg);
}
[data-scope="combobox"][data-part="item"],
[data-scope="select"][data-part="item"] { display: flex; justify-content: space-between; padding: 0.5rem 0.625rem; border-radius: 0.25rem; cursor: pointer; }
[data-part="item"][data-highlighted] { background: var(--hover); }
[data-part="item"][data-disabled] { opacity: 0.5; cursor: not-allowed; }
[data-scope="dialog"][data-part="backdrop"] { position: fixed; inset: 0; background: rgb(9 9 11 / 0.55); z-index: calc(var(--z-index, var(--z-index-overlay)) - 1); }
[data-scope="dialog"][data-part="positioner"] { position: fixed; inset: 0; display: grid; place-items: center; padding: 1rem; z-index: var(--z-index, var(--z-index-overlay)); }
[data-scope="dialog"][data-part="content"] { z-index: calc(var(--z-index-overlay) + var(--layer-index, 0)); width: min(100%, 28rem); padding: 1.5rem; border: 1px solid var(--border-control); border-radius: 0.5rem; background: var(--bg); color: var(--fg); }
@keyframes arkFadeIn { from { opacity: 0; transform: translateY(4px); } to { opacity: 1; transform: translateY(0); } }
@keyframes arkFadeOut { from { opacity: 1; } to { opacity: 0; } }
[data-part="content"][data-state="open"] { animation: arkFadeIn 150ms ease-out; }
[data-part="content"][data-state="closed"] { animation: arkFadeOut 120ms ease-in; }
/* Ark defers unmount until animation ends; 0.01ms lets exit finish cleanly under reduced motion */
@media (prefers-reduced-motion: reduce) {
  [data-part="content"][data-state="open"], [data-part="content"][data-state="closed"], [data-part="backdrop"] {
    animation-duration: 0.01ms !important; transition-duration: 0.01ms !important;
  }
}
```

React (`@ark-ui/react@5.40.3`):

```tsx
import { Combobox, useListCollection } from "@ark-ui/react/combobox"
import { Dialog } from "@ark-ui/react/dialog"
import { useFilter } from "@ark-ui/react/locale"
import { Portal } from "@ark-ui/react/portal"
import { Select, createListCollection } from "@ark-ui/react/select"
import { useState } from "react"
import "./ark-controls.css"

const REGIONS = [
  { label: "Frankfurt (eu-central-1)", value: "eu-central-1" },
  { label: "Dublin (eu-west-1)", value: "eu-west-1" },
  { label: "Virginia (us-east-1)", value: "us-east-1" },
  { label: "Oregon (us-west-2)", value: "us-west-2" },
  { label: "Tokyo (ap-northeast-1)", value: "ap-northeast-1" },
  { label: "Singapore (ap-southeast-1)", value: "ap-southeast-1" },
]
const TIERS = createListCollection({ items: ["Standard", "Dedicated", "Isolated"] })

export function RegionProvisioner() {
  const { contains } = useFilter({ sensitivity: "base" })
  const { collection, filter } = useListCollection({ initialItems: REGIONS, filter: contains })
  const [region, setRegion] = useState<string[]>([])
  const [tier, setTier] = useState<string[]>(["Standard"])
  const [regionError, setRegionError] = useState<string | null>(null)
  const [open, setOpen] = useState(false)

  function handleReview() {
    if (region.length === 0) { setRegionError("Select a region before continuing."); return }
    setRegionError(null)
    setOpen(true)
  }

  return (
    <div style={{ display: "grid", gap: "1rem" }}>
      <Combobox.Root collection={collection} value={region} onValueChange={(e) => { setRegion(e.value); setRegionError(null) }} onInputValueChange={(e) => filter(e.inputValue)} inputBehavior="autohighlight">
        <Combobox.Label>Region</Combobox.Label>
        <Combobox.Control>
          <Combobox.Input placeholder="Search region" />
          <Combobox.ClearTrigger>Clear</Combobox.ClearTrigger>
          <Combobox.Trigger aria-label="Toggle regions">▾</Combobox.Trigger>
        </Combobox.Control>
        {regionError && <p role="alert" style={{ color: "var(--error)", fontSize: "0.875rem", margin: 0 }}>{regionError}</p>}
        <Portal><Combobox.Positioner><Combobox.Content>
          <Combobox.Empty>No matching region</Combobox.Empty>
          {collection.items.map((item) => (
            <Combobox.Item key={item.value} item={item}>
              <Combobox.ItemText>{item.label}</Combobox.ItemText>
              <Combobox.ItemIndicator>✓</Combobox.ItemIndicator>
            </Combobox.Item>
          ))}
        </Combobox.Content></Combobox.Positioner></Portal>
      </Combobox.Root>

      <Select.Root collection={TIERS} value={tier} onValueChange={(e) => setTier(e.value)}>
        <Select.Label>Isolation tier</Select.Label>
        <Select.Control><Select.Trigger><Select.ValueText placeholder="Select tier" /><Select.Indicator>▾</Select.Indicator></Select.Trigger></Select.Control>
        <Portal><Select.Positioner><Select.Content>
          {TIERS.items.map((item) => (
            <Select.Item key={item} item={item}>
              <Select.ItemText>{item}</Select.ItemText>
              <Select.ItemIndicator>✓</Select.ItemIndicator>
            </Select.Item>
          ))}
        </Select.Content></Select.Positioner></Portal>
        <Select.HiddenSelect />
      </Select.Root>

      {/* Enabled button surfaces inline error instead of silently disabling */}
      <button type="button" onClick={handleReview}>Review cluster</button>

      <Dialog.Root role="alertdialog" open={open} onOpenChange={(e) => setOpen(e.open)} lazyMount unmountOnExit>
        <Portal><Dialog.Backdrop /><Dialog.Positioner><Dialog.Content>
          <Dialog.Title>Provision {region[0]}</Dialog.Title>
          <Dialog.Description>Tier: {tier[0]}. Region cannot be changed after creation.</Dialog.Description>
          <div style={{ display: "flex", gap: "0.5rem", justifyContent: "flex-end", marginTop: "1rem" }}>
            <Dialog.CloseTrigger asChild><button type="button">Cancel</button></Dialog.CloseTrigger>
            <button type="button">Create cluster</button>
          </div>
        </Dialog.Content></Dialog.Positioner></Portal>
      </Dialog.Root>
    </div>
  )
}
```

Vue 3 / Solid / Svelte deltas:
```vue
<!-- Vue 3 (@ark-ui/vue@5.40.3): reactive getter in useCombobox (5.40.0+), Teleport, kebab-case @event -->
<script setup lang="ts">
import { Combobox, useCombobox, useListCollection } from '@ark-ui/vue/combobox'
import { useFilter } from '@ark-ui/vue/locale'
const filters = useFilter({ sensitivity: 'base' })
const { collection, filter } = useListCollection({ initialItems: REGIONS, filter: filters.value.contains })
const combobox = useCombobox(() => ({ collection: collection.value, onInputValueChange: (d) => filter(d.inputValue) }))
</script>
<template>
  <Combobox.RootProvider :value="combobox">
    <Combobox.Label>Region</Combobox.Label>
    <Combobox.Control><Combobox.Input placeholder="Search region" /><Combobox.Trigger>▾</Combobox.Trigger></Combobox.Control>
    <Teleport to="body"><Combobox.Positioner><Combobox.Content>
      <Combobox.Empty>No matching region</Combobox.Empty>
      <Combobox.Item v-for="item in collection.items" :key="item.value" :item="item">
        <Combobox.ItemText>{{ item.label }}</Combobox.ItemText><Combobox.ItemIndicator>✓</Combobox.ItemIndicator>
      </Combobox.Item>
    </Combobox.Content></Combobox.Positioner></Teleport>
  </Combobox.RootProvider>
</template>
```
- **Solid (`@ark-ui/solid@5.40.3`):** `import { Portal } from 'solid-js/web'` and use `class` instead of `className`.
- **Svelte (`@ark-ui/svelte@5.25.4`):** `asChild` is `Snippet<[PropsFn<'button'>]>`, not a boolean prop. Lagging version number vs React/Vue/Solid (`5.40.3`).

---

## 5. `WRONG → RIGHT` Agent Mistakes Table

| WRONG (Breaks or Silently No-Ops) | RIGHT (Dec 2026 Verified) | Why / Trap |
|---|---|---|
| `<ChakraProvider>` or `theme={theme}` | `<ChakraProvider value={system}>` | Hard `TS2741` error; `theme` renamed to `value`. |
| `extendTheme({ colors })` with bare hex strings | `createSystem(defaultConfig, defineConfig({ theme: { tokens: { colors: { brand: { 500: { value: "..." } } } } } }))` | v3 requires W3C `{ value }` objects. |
| `npm i @emotion/styled framer-motion` | `npm i @chakra-ui/react @emotion/react` | Both dropped in v3; CSS animations replace `framer-motion`. |
| `<Button colorScheme="blue">` | `<Button colorPalette="brand">` | **Silent no-op** — compiles, ignores color. *(CSS `colorScheme="light"\|"dark"` on `<Span>` in `color-mode.tsx` is native scrollbar scheme, not this prop.)* |
| `<Stack spacing={4}>` / `<HStack spacing={2}>` | `<Stack gap="4">` / `<HStack gap="2">` | `spacing` → `gap` on `Stack`, `Breadcrumb`, `List`, `ButtonGroup`, `Button` (`iconSpacing`). |
| `<Modal>` / `ModalOverlay` / `ModalContent` / `ModalCloseButton` | `<Dialog.Root>` / `Backdrop` / `Positioner` + `Content` / `CloseTrigger` | Missing `Dialog.Positioner` breaks layout. |
| `<FormControl isInvalid isRequired>` / `FormLabel` / `FormErrorMessage` | `<Field.Root invalid required>` / `Field.Label` / `Field.ErrorText` | Removed in v3; use `Fieldset.Root` + `Fieldset.Legend` for groups. |
| `isOpen` / `defaultIsOpen` / `onClose` | `open` / `defaultOpen` / `onOpenChange` | Unified across disclosure/overlay components. |
| `isDisabled` / `isInvalid` / `isRequired` / `isReadOnly` / `isLoading` | `disabled` / `invalid` / `required` / `readOnly` / `loading` | All `is*` boolean prefixes dropped. |
| `isChecked` / `isIndeterminate` (Checkbox) | `checked` / `checked="indeterminate"` | Single prop union. |
| `isLoaded` (Skeleton) | `loading` (inverted) | `isLoaded={true}` → `loading={false}`. |
| `<Button leftIcon={<I />} isRound>` / `<IconButton icon={<I />}>` | `<Button borderRadius="full"><I /> Label</Button>` / `<IconButton aria-label="..."><I /></IconButton>` | Render icons directly as children. |
| `<Select placeholder="...">` (v2 native `<select>`) | `<NativeSelect.Root><NativeSelect.Field>` (or compound `Select.Root` + `createListCollection`) | v3 `Select` is a custom Ark listbox. |
| `<Divider />` / `<OrderedList>` / `<Show below="md">` | `<Separator />` / `<List.Root as="ol">` / `hideBelow="md"` | Legacy components removed. |
| `<TableContainer><Th /><Td isNumeric /></TableContainer>` | `<Table.ScrollArea><Table.ColumnHeader /><Table.Cell textAlign="end" fontVariantNumeric="tabular-nums" /></Table.ScrollArea>` | `isNumeric` dropped; compound `Table.*`. |
| `<Text noOfLines={2} truncated>` | `<Text lineClamp={2} truncate>` | Prop renames. |
| `@chakra-ui/next-js` / `<Link isExternal>` | `<Link asChild><NextLink href="...">...</NextLink></Link>` / explicit `target="_blank" rel="noopener noreferrer"` | `@chakra-ui/next-js` & `@chakra-ui/icons` removed. |
| `<ColorModeScript />` / Chakra `useColorModeValue()` | `next-themes` (`ThemeProvider attribute="class"` + semantic tokens / `_dark`) + `<html suppressHydrationWarning>` | Color mode moved out of core. |
| `createSystem(..., { resetCss: false })` | `createSystem(defaultConfig, { preflight: false })` | `resetCss` → `preflight`. |
| `<Dialog.Root size={{ base: "full", md: "lg" }}>` | `<Dialog.Root size={{ mdDown: "full", md: "lg" }}>` | Docs warn `base` can leak across breakpoints. |
| `<Popover.Trigger><Button /></Popover.Trigger>` | `<Popover.Trigger asChild><Button /></Popover.Trigger>` | Required in v3 to avoid nested `<button>`. |
| Assuming Chakra v3 streams zero-runtime CSS in Next 16 `<Suspense>` | Add `@emotion/cache` `EmotionRegistry` (+ `--webpack` if Turbopack fails) | Emotion runs at runtime (`#10942`). |
| `toaster.create(...)` on error inside an open `Dialog` | Inline `<Alert.Root status="error">` in `Dialog.Body` | Corner toast escapes focus/attention context. |
| `disabled={!isValid}` on Submit / review triggers | Enabled button + inline error + focus first invalid field | Disabled buttons hide why action is blocked. |
| Stock `border.DEFAULT` (`gray.200`) / `fg.error` (`red.500`) | Override `border.control` (`zinc.500`) & `fg.error` (`red.600` light) | `1.27:1` fails SC 1.4.11; `3.76:1` fails SC 1.4.3. |
| Ark `z-index: var(--layer-index)` bare | `z-index: calc(var(--z-index-overlay) + var(--layer-index, 0))` | Bare values `0, 1, 2` sit under chrome. |
| Ark `FloatingPanel.Positioner` with no `z-index` | Add `z-index: var(--z-index)` | Inline `z-index` removed in `5.40.1`. |
| Ark `Toc.Nav` styled via `[data-part="root"]` | Target `[data-scope="toc"][data-part="nav"]` | Changed in `5.40.0`. |
| Ark `Pagination` `type="link"` on `<5.40.0` | Upgrade to `5.40.0+` | Previously rendered `<button href>` (broken navigation). |
| Park UI using `@park-ui/panda-preset` | `@park-ui/cli` 1.0.x copy-in recipes | Preset frozen at `0.43.1` (Nov 2024). |

---

## 6. Source URL Index

**Directly fetched (`fetch_page_content`):**
- Chakra UI LLM & docs: `https://chakra-ui.com/llms.txt`, `https://chakra-ui.com/llms-components.txt`, `https://chakra-ui.com/llms-charts.txt`, `https://chakra-ui.com/llms-theming.txt`, `https://chakra-ui.com/llms-v3-migration.txt`, `https://chakra-ui.com/docs/get-started/installation`, `https://chakra-ui.com/docs/get-started/frameworks/next-app`, `https://chakra-ui.com/docs/get-started/cli`
- Chakra UI GitHub API & source: `https://api.github.com/repos/chakra-ui/chakra-ui`, `/releases?per_page=15`, `/releases/latest`, `/contents/apps/www/content/docs/components`, `/contents/packages/react/src/components`; `raw.githubusercontent.com/chakra-ui/chakra-ui/main/`: `packages/react/package.json`, `packages/react/src/anatomy.ts`, `packages/react/src/components/input-group/index.ts`, `packages/react/src/theme/{tokens/colors,tokens/fonts,semantic-tokens/colors,global-css,recipes/button,recipes/input,recipes/dialog,recipes/field}.ts`, `apps/compositions/src/ui/{provider,color-mode,toaster,tooltip}.tsx`, `apps/www/content/docs/{theming/customization/overview,get-started/frameworks/next-app,styling/dark-mode,styling/chakra-factory,components/concepts/composition}.mdx`
- Chakra UI component MDX (63 raw files): `accordion`, `alert`, `button`, `calendar`, `color-swatch`, `combobox`, `data-list`, `date-input`, `date-picker`, `dialog`, `drawer`, `editable`, `empty-state`, `field`, `fieldset`, `file-upload`, `floating-panel`, `format-byte`, `format-number`, `hover-card`, `input`, `kbd`, `link-overlay`, `list`, `listbox`, `marquee`, `menu`, `native-select`, `navigation-menu`, `number-input`, `overlay-manager`, `pagination`, `password-input`, `pin-input`, `popover`, `progress-circle`, `progress`, `prose`, `qr-code`, `radio-card`, `radio`, `rating`, `rich-text-editor`, `scroll-area`, `segmented-control`, `select`, `skip-nav`, `slider`, `splitter`, `stat`, `status`, `steps`, `switch`, `table`, `tabs`, `tag`, `tags-input`, `timeline`, `toast`, `toggle-tip`, `tooltip`, `tour`, `tree-view`
- Ark UI LLM & guides: `https://ark-ui.com/llms.txt`, `https://ark-ui.com/llms.txt/overview/getting-started`, `https://ark-ui.com/llms.txt/guides/{styling,composition,animation}`, `https://ark-ui.com/llms.txt/components/combobox` (`?framework=vue`), `https://ark-ui.com/llms.txt/components/select`, `https://ark-ui.com/llms.txt/components/dialog` (`?framework=solid`, `?framework=svelte`)
- Ark UI component/utility markdown (58 files): `accordion`, `angle-slider`, `avatar`, `carousel`, `checkbox`, `clipboard`, `collapsible`, `color-picker`, `date-input`, `date-picker`, `drawer`, `editable`, `field`, `fieldset`, `file-upload`, `floating-panel`, `hover-card`, `image-cropper`, `listbox`, `marquee`, `menu`, `navigation-menu`, `number-input`, `pagination`, `password-input`, `pin-input`, `popover`, `progress-circular`, `progress-linear`, `qr-code`, `radio-group`, `rating-group`, `scroll-area`, `segment-group`, `signature-pad`, `slider`, `splitter`, `steps`, `switch`, `tabs`, `tags-input`, `timer`, `toast`, `toc`, `toggle-group`, `toggle`, `tooltip`, `tour`, `tree-view`, `utilities/{download-trigger,format-number,format-relative-time,format-time,frame,hotkeys,json-tree-view,presence,swap}`
- Ark UI GitHub API & source: `https://api.github.com/repos/chakra-ui/ark`, `/releases/latest`, `raw.githubusercontent.com/chakra-ui/ark/main/packages/{react,vue,solid,svelte}/package.json`, `packages/react/src/components/index.ts`, `packages/react/src/components/select/index.ts`
- Park UI: `https://api.github.com/repos/chakra-ui/park-ui`, `/commits?per_page=15`, `https://park-ui.com/docs/overview/getting-started`, `https://park-ui.com/changelog`

**Search-snippet references (`search_web_pages`, not full-fetched):** `chakra-ui/chakra-ui#10942` (Next.js `<Suspense>` hydration), PR `#10957` (zero-Emotion v4 RFC via `uithings.com/what-is-chakra-ui`), discussion `#9853`, `chakra-ui/ark` `CHANGELOG.md` & `@ark-ui/react@5.40.0` release notes, `chakra-ui/park-ui#577` (Panda v2 question) & `bun.lock` (`@ark-ui/react: 5.30.0`, `@pandacss/dev: 1.8.1`), `hivebook.wiki/wiki/park-ui-design-system-on-ark-ui-panda-css` (`@park-ui/panda-preset@0.43.1`).
