# React Aria Components + Intent UI v4 — Reference Manual

Verified as of Dec 2026 — check local package.json / node_modules docs / official llms.txt before assuming newer APIs.

> **Companion guides (read alongside this manual):** [ui-unslop-workflow.md](../ui-unslop-workflow.md) (de-slop/redesign passes) · [design-md-contract.md](../design-md-contract.md) + [DESIGN.template.md](../../resources/DESIGN.template.md) (lock tokens) · [component-catalog.md](../component-catalog.md) + [confused-pairs.md](../confused-pairs.md) (widget choice) · [microcopy-and-noise.md](../microcopy-and-noise.md) (Delete Test) · [accessibility-semantics.md](../accessibility-semantics.md) · [responsive-layout.md](../responsive-layout.md) · [modern-web-platform-and-perf.md](../modern-web-platform-and-perf.md) · [runtime-verification.md](../runtime-verification.md) · [systematic-debugging.md](../systematic-debugging.md) · [convergence-protocol.md](../convergence-protocol.md) (zero-finding stop) · [open-source-ui-kits.md](../open-source-ui-kits.md) (other kits).

## 1. Identity, Licensing & Core Platform Rules

| Layer | Package / Repo | License | Verified Release (Dec 2026) | Official Entry |
|---|---|---|---|---|
| Headless primitives | `react-aria-components` (`adobe/react-spectrum`) | **Apache-2.0** | `v1.23.0` (2026-12-02; `v1.22.0` added `Sheet` 2026-10-09) | `https://react-aria.adobe.com` (`llms.txt`; old `react-spectrum.adobe.com/react-aria/llms.txt` is 404) |
| Copy-in Tailwind v4 layer | `intentui/intentui` → `irsyadadl/intentui` (ex-Justd) | **MIT** | `v4.0.0` (2026-10-12/13) | `https://intentui.com` (`llms.txt`, `@intentui/*` via `shadcn` CLI) |

**Companion versions in `v1.23.0` release:** `react-aria@3.54.0`, `react-stately@3.52.0`, `@internationalized/number@3.6.10`, `@react-types/shared@3.37.1`, `@react-aria/optimize-locales-plugin@2.1.1`. `@internationalized/date` is used for date/time values (exact Dec 2026 patch not in v1.23 notes — check `package.json`).

**RSC `'use client'` requirement:** Interactive `react-aria-components` exports use React hooks/state and carry `client-only` type markers. Every wrapper importing them needs `'use client';` at top; keep Server Components as data loaders passing plain serializable props. Prefer subpath imports (`react-aria-components/Select`, `react-aria-components/Button`, `react-aria-components/Modal`, etc.); verify installed exports in `node_modules/react-aria-components/package.json`.

**Internationalization (`I18nProvider`):** Default client locale auto-detection causes SSR hydration mismatches. Derive locale server-side (`Accept-Language`, cookie, or route param), wrap the app in `I18nProvider`, and set `<html lang={locale} dir={isRTL(locale) ? 'rtl' : 'ltr'}>`. Use CSS logical properties (`ms-*`, `me-*`, `ps-*`, `pe-*`, `text-start`, `border-s`, `border-e`) for RTL mirroring.
- **36 locales:** `ar-AE`, `bg-BG`, `cs-CZ`, `da-DK`, `de-DE`, `el-GR`, `en-GB`, `en-US`, `es-ES`, `et-EE`, `fi-FI`, `fr-CA`, `fr-FR`, `he-IL`, `hr-HR`, `hu-HU`, `it-IT`, `ja-JP`, `ko-KR`, `lt-LT`, `lv-LV`, `nb-NO`, `nl-NL`, `pl-PL`, `pt-BR`, `pt-PT`, `ro-RO`, `ru-RU`, `sk-SK`, `sl-SI`, `sr-SP`, `sv-SE`, `tr-TR`, `uk-UA`, `zh-CN`, `zh-TW`.
- **Named screen-reader matrix (`react-aria.adobe.com/quality`):** VoiceOver on macOS (Safari, Chrome) · JAWS on Windows (Firefox, Chrome) · NVDA on Windows (Firefox, Chrome) · VoiceOver on iOS · TalkBack on Android (Chrome).

**Official CLI & AI setup (`react-aria.adobe.com/ai`, `getting-started`):**
```bash
npm install react-aria-components
npx shadcn@latest add @react-aria/css            # Copy-in CSS examples
npx skills add https://react-aria.adobe.com      # Official React Aria agent skills
claude mcp add react-aria npx @react-aria/mcp@latest
gemini mcp add react-aria npx @react-aria/mcp@latest
code --add-mcp '{"name":"React Aria","command":"npx","args":["@react-aria/mcp@latest"]}'
```

**Deprecated → current API shifts (v1.15–v1.23):**

| Deprecated / Legacy | Current API | Since |
|---|---|---|
| Standalone `Checkbox`, `Radio`, `Switch` | `CheckboxField`+`CheckboxButton`, `RadioField`+`RadioButton`, `SwitchField`+`SwitchButton` *(exception: keep `<Checkbox slot="selection" />` in `Table`/`GridList`/`Tree`)* | v1.18.0 |
| `selectedKey`, `defaultSelectedKey`, `onSelectionChange` (`Select`/`ComboBox`) | `value`, `defaultValue`, `onChange` (`selectionMode="multiple"` on `Select` v1.13 / `ComboBox` v1.16) | v1.16–v1.22 |
| `selectedItem` in `SelectValue` render props | `selectedItems` | v1.13+ |
| `validationState` | `isInvalid` | v1.x |
| `Section` | Named `*Section` (`ListBoxSection`, `MenuSection`, `NavigationTreeSection`) | v1.x / v1.22 |
| `React.cloneElement` wrappers | `render` prop (must keep element type, single root, forward props + ref) | v1.15.0 |
| Redundant `role="separator"` on `<hr>` | `Separator` omits it on `<hr>`; add `role="separator"` only if `render` replaces `<hr>` | v1.23.0 |

---

## 2. Quick Setup & De-Defaulting Tutorial

### 2.1 Tailwind CSS v4 + Interaction State Contract

```bash
npm install react-aria-components tailwindcss-react-aria-components tw-animate-css
npm install -D @react-aria/optimize-locales-plugin
```

`tailwindcss-react-aria-components` v2 loads as `@plugin "tailwindcss-react-aria-components";` (v1.x + `tailwind.config.js` is Tailwind v3 only). Add `{ prefix: rac }` if you want `rac-selected:` / `rac-pressed:` instead of unprefixed overrides.

| Attribute | Plugin Modifier | Why React Aria Emits It |
|---|---|---|
| `data-hovered` / `data-pressed` | `hover:` / `pressed:` | No sticky touch hover; clears press on pointer drag-off |
| `data-focus-visible` / `data-focused` / `data-focus-within` | `focus-visible:` / `focus:` / `focus-within:` | Keyboard-only ring; virtual/roving collection focus |
| `data-selected` / `data-indeterminate` / `data-current` | `selected:` / `indeterminate:` / `current:` | Selection, partial check, active route/step |
| `data-disabled` / `data-invalid` / `data-required` / `data-readonly` | `disabled:` / `invalid:` / `required:` / `read-only:` | Consistent ARIA + form validation state |
| `data-pending` / `data-empty` / `data-placeholder` | `pending:` / `empty:` / `placeholder-shown:` | Async `Button`, empty list, empty `SelectValue`/`DateSegment` |
| `data-open` / `data-expanded` / `data-entering` / `data-exiting` | `open:` / `expanded:` / `entering:` / `exiting:` | Disclosure/sheet/tree state; 1-frame enter & awaited exit |
| `data-sort-direction="ascending\|descending"` | `sort-ascending:` / `sort-descending:` | Sortable `Column` |
| `data-orientation="horizontal\|vertical"` | `orientation-horizontal:` / `orientation-vertical:` | `Tabs`, `Slider`, `Separator`, `Toolbar` |
| `data-placement="top\|bottom\|left\|right"` | `placement-*:` | `Popover`, `Tooltip` |
| `data-dragging` / `data-drop-target` / `data-resizing` | `dragging:` / `drop-target:` / `resizing:` | DnD collections, `DropZone`, `ColumnResizer` |
| `data-allows-sorting\|removing\|dragging` | `allows-*:` | Capability flags |
| `data-has-child-items` / `data-has-submenu` | `has-child-items:` / `has-submenu:` | `TreeItem`, `Row`, `MenuItem` |
| `data-unavailable` / `data-outside-month` / `data-outside-visible-range` | `unavailable:` / `outside-month:` / `outside-visible-range:` | `CalendarCell` |
| `data-selection-start` / `data-selection-end` | `selection-start:` / `selection-end:` | `RangeCalendar` |
| `data-selection-mode="single\|multiple"` | `selection-single:` / `selection-multiple:` | Collections |
| `data-resizable-direction="left\|right\|both"` | `resizable-*:` | `ColumnResizer` |
| `data-layout="grid\|stack"` / `data-type="literal\|year\|month\|day"` | `layout-*:` / `type-*:` | `ListBox`, `DateSegment` |

### 2.2 De-Defaulted OKLCH Tokens (`app/globals.css`)

Adobe's `starters/tailwind` ships stock `bg-blue-600`, `bg-blue-100`, and low-contrast `border-black/10` (failing SC 1.4.11 `>=3:1` control contrast). Override them with neutral slate/stone surfaces, a deep mineral-teal accent, `>=3:1` `--control-border`, `Sheet` keyframes, and `prefers-reduced-motion`:

```css
/* app/globals.css */
@import "tailwindcss";
@import "tw-animate-css";
@plugin "tailwindcss-react-aria-components";

:root {
  color-scheme: light dark;
  --background: oklch(0.985 0.004 90);  --surface: oklch(1 0 0);  --surface-muted: oklch(0.955 0.005 90);
  --foreground: oklch(0.205 0.012 240); --muted-foreground: oklch(0.45 0.014 240);
  --border: oklch(0.86 0.008 240);      --control-border: oklch(0.56 0.015 240); /* SC 1.4.11 >=3:1 */
  --accent: oklch(0.44 0.09 195);       --accent-hover: oklch(0.38 0.09 195);    --accent-foreground: oklch(0.985 0.004 90);
  --danger: oklch(0.48 0.17 25);        --danger-subtle: oklch(0.95 0.03 25);    --danger-foreground: oklch(0.36 0.14 25);
  --focus-ring: oklch(0.44 0.09 195);   --overlay: oklch(1 0 0);                 --overlay-foreground: oklch(0.205 0.012 240);
}
.dark {
  --background: oklch(0.16 0.008 240);  --surface: oklch(0.205 0.009 240);       --surface-muted: oklch(0.25 0.01 240);
  --foreground: oklch(0.95 0.005 90);   --muted-foreground: oklch(0.72 0.012 240);
  --border: oklch(0.30 0.01 240);       --control-border: oklch(0.58 0.014 240); /* SC 1.4.11 >=3:1 */
  --accent: oklch(0.68 0.10 195);       --accent-hover: oklch(0.74 0.10 195);    --accent-foreground: oklch(0.15 0.02 200);
  --danger: oklch(0.70 0.15 25);        --danger-subtle: oklch(0.26 0.05 25);    --danger-foreground: oklch(0.90 0.06 25);
  --focus-ring: oklch(0.72 0.10 195);   --overlay: oklch(0.22 0.01 240);         --overlay-foreground: oklch(0.95 0.005 90);
}
@theme inline {
  --color-background: var(--background); --color-surface: var(--surface); --color-surface-muted: var(--surface-muted);
  --color-foreground: var(--foreground); --color-muted-foreground: var(--muted-foreground);
  --color-border: var(--border);         --color-control-border: var(--control-border);
  --color-accent: var(--accent);         --color-accent-hover: var(--accent-hover); --color-accent-foreground: var(--accent-foreground);
  --color-danger: var(--danger);         --color-danger-subtle: var(--danger-subtle); --color-danger-foreground: var(--danger-foreground);
  --color-focus-ring: var(--focus-ring); --color-overlay: var(--overlay); --color-overlay-foreground: var(--overlay-foreground);
  --animate-sheet-backdrop: sheet-backdrop 300ms linear both;
  --animate-sheet-scale-back: sheet-scale-back 300ms ease-out both;
  @keyframes sheet-backdrop { from { opacity: 0; } to { opacity: 1; } }
  @keyframes sheet-scale-back { to { transform: translate(var(--sheet-stack-x, 0px), var(--sheet-stack-y, 0px)) scale(0.95); } }
}
@supports not (animation-timeline: view()) {
  .react-aria-sheet[data-has-descendants] { transform: translate(var(--sheet-stack-x, 0px), var(--sheet-stack-y, 0px)) scale(0.95); }
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: 0.01ms !important; animation-iteration-count: 1 !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; }
}
```

### 2.3 Next.js App Router (`I18nProvider` + Turbopack Locales + CSP)

```tsx
// app/provider.tsx
'use client';
import {I18nProvider} from 'react-aria-components/I18nProvider';
export function ClientProviders({lang, children}: {lang: string; children: React.ReactNode}) {
  return <I18nProvider locale={lang}>{children}</I18nProvider>;
}
```

```tsx
// app/layout.tsx (Server Component)
import {headers} from 'next/headers';
import {isRTL} from 'react-aria-components/I18nProvider';
import {ClientProviders} from './provider';
import './globals.css';

export default async function RootLayout({children}: {children: React.ReactNode}) {
  const lang = (await headers()).get('accept-language')?.split(/[,;]/)[0] || 'en-US';
  return (
    <html lang={lang} dir={isRTL(lang) ? 'rtl' : 'ltr'}>
      {/* CSP nonce: add <meta property="csp-nonce" content={nonce} /> in <head>; RAC reads it automatically */}
      <body className="bg-background text-foreground antialiased"><ClientProviders lang={lang}>{children}</ClientProviders></body>
    </html>
  );
}
```

```ts
// next.config.ts (Next.js 15.4+ Turbopack; v1.23 fixed return types for rule spread)
import type {NextConfig} from 'next';
import optimizeLocales from '@react-aria/optimize-locales-plugin';
const localeOptimization = optimizeLocales.turbopack({locales: ['en-US', 'fr-FR']});
const config: NextConfig = {
  turbopack: { rules: { '*.css': {loaders: ['@tailwindcss/turbopack'], as: '*.css'}, ...localeOptimization.rules } },
};
export default config;
```
*(Vite: `{...optimizeLocales.vite({locales: ['en-US', 'fr-FR']}), enforce: 'pre'}`; Webpack/Rollup/ESBuild: `.webpack()` / `.rollup()` / `.esbuild()`. React Router framework mode: `getLocalizationScript(lang)` in `entry.server.tsx` with `locales: []`.)*

### 2.4 Intent UI v4 Setup (Copy-In Layer)

```bash
npx shadcn@latest init @intentui/theme-default          # New components.json
npx shadcn@latest add @intentui/theme-default           # Existing components.json
npx shadcn@latest add @intentui/button @intentui/sheet @intentui/dialog @intentui/toast
npx shadcn@latest add @intentui/text-field -o           # Overwrites local edits
npm i react-aria-components tailwindcss-react-aria-components tailwind-variants cn tw-animate-css @heroicons/react sonner
```

Use `cx` (`@/lib/primitive`) on React Aria components to compose render-prop `className` functions; use `cn`/`twMerge`/`twJoin` on plain HTML. Official skills: `npx skills add irsyadadl/intentui` (`intentui`, `intentui-design`, `intentui-migrate`). Override `theme-default` tokens rather than installing stock `@intentui/theme-purple`.

`Not for vanilla-starter/* imports:` Docs snippets import `vanilla-starter/*` or `tailwind-starter/*` wrappers whose `label`/`errorMessage` props do **not** exist on raw `react-aria-components`.

---

## 3. Complete Component Catalog

### 3.1 React Aria Components (`react-aria-components@1.23.0` — 63 entries)

Default class when `className` is omitted: `.react-aria-<ComponentName>`.

| Category | Component | Sub-Parts / Companion Exports | Status & Dec 2026 Details |
|---|---|---|---|
| **Buttons** | `Button` | — | Use `onPress` (not `onClick`), `isPending`, `type="button\|submit\|reset"`, `slot` |
| | `FileTrigger` | Wraps pressable child | GA (v1.2). Opens native file dialog |
| | `ToggleButton` | — | Binary toggle (`isSelected`/`onChange`) |
| | `ToggleButtonGroup` | `SelectionIndicator` (v1.13) | Single/multi segmented control |
| | `Toolbar` | — | Roving arrow-key group (v1.23 keeps focus on clicked button) |
| **Collections** | `Autocomplete` | `useFilter` | Searchable `Menu`/`Select`/command palette; inline completions (v1.19) |
| | `GridList` | `GridListItem`, sections | `keyboardNavigationBehavior` (v1.19); `pointerDragSource: 'handle'` (v1.23) |
| | `ListBox` | `ListBoxItem`, `ListBoxSection`, `ListBoxLoadMoreItem`, `Header` | Static/dynamic options; async infinite scroll |
| | `Menu` | `MenuTrigger`, `MenuItem`, `MenuSection`, `SubmenuTrigger` | `trigger="contextMenu"` (v1.20); `onAction(key, value)` (v1.19) |
| | `Table` | `TableHeader`, `TableBody`, `TableFooter` (v1.18), `Column`, `Row`, `Cell`, `ColumnResizer`, `ResizableTableContainer`, `TableLoadMoreItem` | Expandable `treeColumn` (v1.17); interactive cell inputs (v1.20); `pointerDragSource: 'handle'` & `Row` focus events (v1.23) |
| | `TagGroup` | `TagList`, `Tag` | Focusable/removable filter tokens or chips; filtering (v1.12) |
| | `Tree` | `TreeItem`, `TreeItemContent` | DnD (v1.10); `Text slot="description"` & `hasChildItems` pre-render expand (v1.23) |
| **Date & Time** | `Calendar` | `CalendarHeading`, `CalendarMonthPicker`, `CalendarYearPicker` (v1.18), `CalendarGrid`, `CalendarGridHeader`, `CalendarHeaderCell`, `CalendarGridBody`, `CalendarCell` | Multi-date (v1.18); custom fiscal calendars (v1.8); 13 calendar systems |
| | `DateField` | `DateInput`, `DateSegment` | Segmented keyboard input; constrains on blur (v1.15) |
| | `DatePicker` | `Group`, `DateInput`, `DateSegment`, `Button`, `Popover`, `Calendar` | `@internationalized/date` values |
| | `DateRangePicker` | Two `DateInput`s + `RangeCalendar` popover | Start/end range selection |
| | `RangeCalendar` | Same grid parts as `Calendar` | Dynamic availability from first picked date (v1.18) |
| | `TimeField` | `DateInput`, `DateSegment` | Locale-aware 12/24h input |
| **Color** | `ColorArea` | `ColorThumb` | 2D channel picker (RGB/HSL/HSB) |
| | `ColorField` | `Input` | Hex/channel edit; inherits Form `validationBehavior` (v1.23) |
| | `ColorPicker` | Syncs composed color controls | Coordinates Area/Slider/Wheel/Field/SwatchPicker |
| | `ColorSlider` | `SliderTrack`, `ColorThumb`, `SliderOutput` | Single color channel slider |
| | `ColorSwatch` | — | Preview swatch with accessible color description |
| | `ColorSwatchPicker` | `ColorSwatchPickerItem` | Preset swatch selector |
| | `ColorWheel` | `ColorWheelTrack`, `ColorThumb` | Circular hue picker |
| **Drag & Drop** | `DropZone` | `useDragAndDrop` | GA (v1.2). Pair with `FileTrigger` for keyboard access |
| **Forms** | `Checkbox` | `CheckboxField`, `CheckboxButton` | **Standalone `Checkbox` deprecated (v1.18)**; keep `<Checkbox slot="selection" />` in collections |
| | `CheckboxGroup` | Group of `CheckboxField`s | Inherits `validationBehavior` (v1.23) |
| | `Form` | `Label`, `FieldError`, `Text slot="description"` | React 19 `action`, `onSubmit`, `validationErrors`; nested Forms isolated (v1.23) |
| | `Group` | — | Composite input wrapper sharing hover/focus/invalid |
| | `NumberField` | `Group`, `Input`, `Button slot="increment\|decrement"` | `@internationalized/number`; v1.23 dropped `signDisplay` polyfill |
| | `RadioGroup` | `RadioField`, `RadioButton` | **Standalone `Radio` deprecated (v1.18)** |
| | `SearchField` | `Input`, clear `Button` | Clearable search input |
| | `Slider` | `SliderTrack`, `SliderFill` (v1.18), `SliderThumb`, `SliderOutput`, `NumberField slot="0"` (v1.23) | Editable numeric slider (v1.23) |
| | `Switch` | `SwitchField`, `SwitchButton` | **Standalone `Switch` deprecated (v1.18)** |
| | `TextField` | `Label`, `Input`/`TextArea`, `Text slot="description"`, `FieldError` | Single/multi-line text |
| | `TokenField` | `TokenInput`, `Token` | **Alpha (v1.20)**. Inline tokens (prompts, mentions, tags) |
| **Navigation** | `Breadcrumbs` | `Breadcrumb`, `Link` | Last item receives `data-current` |
| | `Disclosure` | `Button slot="trigger"`, `DisclosurePanel` | Uses `hidden="until-found"` in Chromium |
| | `DisclosureGroup` | Multiple `Disclosure`s | Accordion container |
| | `Link` | — | Semantic `<a href>`; `aria-current` via `LinkContext` (v1.22) |
| | `NavigationTree` | `NavigationTreeItem`, `NavigationTreeItemContent`, `NavigationTreeSection`, `NavigationTreeHeader` | **New (v1.21)**. Hierarchical sidebar route links (`selectedRoute`) |
| | `Tabs` | `TabList`, `Tab`, `TabPanels`/`TabPanel`, `SelectionIndicator` (v1.13) | Peer pane switcher |
| **Overlays** | `Modal` | `ModalOverlay`, `Modal`, `Dialog`, `DialogTrigger`, `Heading slot="title"` | Blocking dialog; `role="dialog\|alertdialog"`; `restoreFocus` accepts ref/callback (v1.23) |
| | `Popover` | `OverlayArrow`, `Dialog` | `--trigger-width`, `getTargetRect` (v1.19), `restoreFocus` (v1.23) |
| | `PreviewTrigger` | Pressable/link + `Popover` | **New (v1.20)**. Non-modal hover/focus/long-press interactive preview |
| | `Sheet` | `SheetTrigger`, `SheetOverlay`, `SheetBackdrop`, `Sheet`, `SheetContent` | **New (v1.22)**. Native scroll-gesture swipe drawer; `snapPoints`, `stackAnimation`, `swipeAnimation`, `restoreFocus` (v1.23), `--sheet-scroll-padding-y` |
| | `Tooltip` | `TooltipTrigger`, `Tooltip`, `OverlayArrow` | Non-interactive hint only |
| **Pickers** | `ComboBox` | `ComboBoxValue`, `Input`, `Button`, `Popover`, `ListBox` | `value`/`onChange`, `selectionMode="multiple"` (v1.16), `allowsCustomValue`, `formValue="key\|text"` |
| | `Select` | `SelectValue`, `Button`, `Popover`, `ListBox` | Single or `selectionMode="multiple"` (v1.13); `value`/`onChange` |
| **Status & Flows** | `Meter` / `ProgressBar` | — | Known min-max range vs determinate/indeterminate wait |
| | `ProgressList` | `ProgressListItem`, `ProgressListItemContent` | **New (v1.23)**. Non-interactive steps (`selectedKey`) |
| | `Separator` | — | `<hr>` divider; omits redundant `role="separator"` (v1.23) |
| | `Toast` | `UNSTABLE_ToastRegion`, `UNSTABLE_Toast`, `UNSTABLE_ToastQueue`, `UNSTABLE_ToastContent` | **`UNSTABLE_`.** `queue.add(content, {timeout, onClose})` |
| | `Wizard` | `WizardStepList`, `WizardStep`, `WizardPanels`, `WizardPanel` | **New (v1.23)**. Interactive multi-step flow; `Button slot="previous\|next"`, `completedKeys` |
| **Virtualization** | `Virtualizer` | `ListLayout`, `GridLayout`, `WaterfallLayout`, `TableLayout` | Window scroll & horizontal lists (v1.17); `shouldObserveItemSize` |
| **Utilities** | `FocusRing`, `FocusScope`, `I18nProvider`, `PortalProvider`, `SSRProvider`, `VisuallyHidden` | `mergeProps`, `useLocale`, `isRTL`, `composeRenderProps` | `SSRProvider` is React 16/17 only |

**Disambiguation (`Not for X: use Y`):** Not for JS actions: use `Button` (never `Link href="#"`). Not for interactive hover cards: use `PreviewTrigger` (never `Tooltip`). Not for deferred form saves: use `CheckboxField` (never `SwitchField`). Not for static ranges/quotas: use `Meter` (never `ProgressBar`). Not for non-interactive step overview: use `ProgressList` (never `Wizard`). Not for 2–5 options: use `RadioGroup` (never `Select`); not for >15 options: use `ComboBox`. Not for errors inside modals/sheets: use inline `role="alert"` (never corner `Toast`).

### 3.2 Intent UI v4 Component Map (93 components, 15 categories, `intentui.com/llms.txt`)

| Category (n) | Components | Extensions vs Raw React Aria |
|---|---|---|
| Buttons (5) | `Button`, `Button Group`, `File Trigger`, `Toggle`, `Toggle Group` | `Button`: `intent` (`primary\|secondary\|warning\|danger\|success\|outline\|plain`), `size` (`xs..lg`, `sq-xs..sq-lg`), `isCircle`, `buttonStyles` |
| Collections (10) | `Autocomplete`, `Choice Box`, `Dropdown`, `Grid List`, `List Box`, `Menu`, `Table`, `Tag Group`, `Tree`, `Virtualizer` | `Choice Box`, `dropdownItemStyles` |
| Colors (8) | `Color Area`, `Color Field`, `Color Picker`, `Color Slider`, `Color Swatch`, `Color Swatch Picker`, `Color Thumb`, `Color Wheel` | Styled RAC Color suite |
| Controls (7) | `Command Menu`, `Context Menu`, `Keyboard`, `Scroll Area`, `Slider`, `Switch`, `Toolbar` | `Command Menu`, `Keyboard`, `Scroll Area` |
| Date & Time (6) | `Calendar`, `Date Field`, `Date Picker`, `Date Range Picker`, `Range Calendar`, `Time Field` | Styled RAC Date suite |
| Drag & Drop (1) | `Drop Zone` | Styled RAC `DropZone` |
| Forms (11) | `Checkbox`, `Checkbox Group`, `Field`, `Input`, `Input Otp`, `Number Field`, `Radio Group`, `Search Field`, `Tag Field`, `Text Field`, `Textarea` | Adds `Input Otp`, `Tag Field` |
| Layouts (3) | `Container`, `Navbar`, `Sidebar` | App shell primitives |
| Media (2) | `Avatar`, `Carousel` | `Carousel` uses `embla-carousel-react` |
| Navigation (7) | `Breadcrumbs`, `Disclosure`, `Disclosure Group`, `Link`, `Pagination`, `Snippet`, `Tabs` | Adds `Pagination`, copyable `Snippet` |
| Overlays (5) | `Dialog`, `Popover`, `Preview`, `Sheet`, `Tooltip` | `Dialog` bundles `ModalOverlay`+`Modal`; `Sheet` adds `position="start\|end\|center\|top\|bottom\|left\|right"` & `isFloat` |
| Pickers (4) | `Combo Box`, `Multiple Select`, `Native Select`, `Select` | Adds `Multiple Select`, `Native Select` |
| Statuses (9) | `Badge`, `Loader`, `Meter`, `Note`, `Progress Bar`, `Progress Circle`, `Progress List`, `Skeleton`, `Toast` | **`Toast` wraps `sonner`**; adds `Badge`, `Loader`, `Note`, `Progress Circle`, `Skeleton` |
| Surfaces (6) | `Card`, `Description List`, `Heading`, `Separator`, `Show More`, `Text` | Adds `Card`, `Description List` (`<dl>`), `Show More` |
| Visualizations (9) | `Area Chart`, `Bar Chart`, `Chart`, `Leaderboard`, `Line Chart`, `Pie Chart`, `Radar Chart`, `Radial Bar Chart`, `Tracker` | `recharts`-backed (`Leaderboard` replaces `BarList`) |

Separate add-on: Intent UI Editor (`npx shadcn@latest add @intentui/editor`).

**Intent UI v3 → v4 breaking renames:** `Drawer` → `Sheet` (`side` → `position`, use `start`/`end` for RTL) · `Modal`+`ModalContent` → `DialogTrigger`+`Dialog` (never nest Intent UI `Dialog` in `Sheet`/`Popover`; use `react-aria-components/Dialog` there) · `BarList` → `Leaderboard` (`LeaderboardItem`/`Start`/`End`) · `*`/`*Content` → `*Trigger`/`*` (`Sheet`, `Menu`, `Popover`, `Tooltip`, `Preview`; `ContextMenu` → `MenuTrigger trigger="contextMenu"`) · `menuContentStyles` → `menuStyles` · `--bg`/`--fg`/`bg-bg`/`text-fg`/`--*-fg` → `--background`/`--foreground`/`bg-background`/`text-foreground`/`--*-foreground` · `Card` `--gutter` → `--card-spacing` (`Table` keeps `--gutter`).

---

## 4. Three Full Working Tutorials

### Tutorial 1: Validated `Form` + `DatePicker` + `ComboBox` (`onPress`, Inline `FieldError`, Enabled Submit)

```tsx
// app/booking/BookingForm.tsx
'use client';

import {useState} from 'react';
import {Form} from 'react-aria-components/Form';
import {TextField} from 'react-aria-components/TextField';
import {Input} from 'react-aria-components/Input';
import {Label} from 'react-aria-components/Label';
import {FieldError} from 'react-aria-components/FieldError';
import {Text} from 'react-aria-components/Text';
import {Button} from 'react-aria-components/Button';
import {Group} from 'react-aria-components/Group';
import {DatePicker} from 'react-aria-components/DatePicker';
import {DateInput, DateSegment} from 'react-aria-components/DateField';
import {Calendar, CalendarCell, CalendarGrid, CalendarGridBody, CalendarGridHeader, CalendarHeaderCell, CalendarHeading} from 'react-aria-components/Calendar';
import {ComboBox, type Key} from 'react-aria-components/ComboBox';
import {ListBox, ListBoxItem} from 'react-aria-components/ListBox';
import {Popover} from 'react-aria-components/Popover';
import {type DateValue, getLocalTimeZone, today} from '@internationalized/date';
import {CalendarDays, ChevronDown, ChevronLeft, ChevronRight} from 'lucide-react';

const ROOMS = [
  {id: 'oak-204', name: 'Oak Room 204', capacity: 8},
  {id: 'birch-110', name: 'Birch Room 110', capacity: 16},
  {id: 'cedar-302', name: 'Cedar Room 302', capacity: 6},
];

const inputCls =
  'h-9 w-full rounded-md border border-control-border bg-surface px-3 text-sm text-foreground ' +
  'focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-focus-ring ' +
  'group-invalid:border-danger invalid:border-danger';

export function BookingForm({serverErrors}: {serverErrors?: Record<string, string | string[]>}) {
  const [date, setDate] = useState<DateValue | null>(null);
  const [roomId, setRoomId] = useState<Key | null>(null); // Key from react-aria-components/ComboBox, NOT react
  const [hasErrors, setHasErrors] = useState(false);
  const [saved, setSaved] = useState<string | null>(null);

  return (
    <Form
      validationErrors={serverErrors}
      onInvalid={(e) => { e.preventDefault(); setHasErrors(true); setSaved(null); }}
      onReset={() => { setDate(null); setRoomId(null); setHasErrors(false); setSaved(null); }}
      action={(fd) => {
        setHasErrors(false);
        setSaved(`${String(fd.get('title'))} scheduled for ${String(fd.get('date'))}.`);
      }}
      className="flex max-w-md flex-col gap-5 rounded-lg border border-border bg-surface p-6"
    >
      {hasErrors && (
        <div role="alert" tabIndex={-1} ref={(el) => el?.focus()} className="rounded-md border border-danger bg-danger-subtle p-3 text-sm text-danger-foreground focus-visible:outline-2 focus-visible:outline-focus-ring">
          Fix the highlighted fields and submit again.
        </div>
      )}
      {saved && <p role="status" className="text-sm font-medium text-accent">{saved}</p>}

      <TextField name="title" isRequired minLength={3} className="group flex flex-col gap-1.5">
        <Label className="text-sm font-medium text-foreground">Meeting title</Label>
        <Input className={inputCls} />
        <Text slot="description" className="text-xs text-muted-foreground">Three or more characters.</Text>
        <FieldError className="text-xs text-danger-foreground" />
      </TextField>

      {/* DatePicker onChange preserves calendar of value/defaultValue (Gregorian when null) */}
      <DatePicker name="date" isRequired minValue={today(getLocalTimeZone())} value={date} onChange={setDate} className="group flex flex-col gap-1.5">
        <Label className="text-sm font-medium text-foreground">Date</Label>
        <Group className="flex h-9 items-center rounded-md border border-control-border bg-surface ps-3 pe-1 focus-within:outline-2 focus-within:outline-offset-2 focus-within:outline-focus-ring group-invalid:border-danger">
          <DateInput className="flex flex-1 items-center gap-0.5 text-sm tabular-nums">
            {(seg) => (
              <DateSegment segment={seg} className="rounded px-0.5 text-foreground placeholder-shown:text-muted-foreground focus:bg-accent focus:text-accent-foreground focus:outline-hidden type-literal:px-0 type-literal:text-muted-foreground" />
            )}
          </DateInput>
          <Button aria-label="Open calendar" className="grid size-7 place-items-center rounded text-foreground hover:bg-surface-muted pressed:bg-border focus-visible:outline-2 focus-visible:outline-focus-ring">
            <CalendarDays aria-hidden className="size-4" />
          </Button>
        </Group>
        <FieldError className="text-xs text-danger-foreground" />
        <Popover className="rounded-lg border border-control-border bg-overlay p-3 text-overlay-foreground shadow-md entering:animate-in entering:fade-in exiting:animate-out exiting:fade-out motion-reduce:animate-none">
          <Calendar className="w-fit">
            <header className="mb-2 flex items-center justify-between gap-2">
              <Button slot="previous" aria-label="Previous month" className="grid size-8 place-items-center rounded hover:bg-surface-muted focus-visible:outline-2 focus-visible:outline-focus-ring"><ChevronLeft aria-hidden className="size-4" /></Button>
              <CalendarHeading className="text-sm font-medium tabular-nums" />
              <Button slot="next" aria-label="Next month" className="grid size-8 place-items-center rounded hover:bg-surface-muted focus-visible:outline-2 focus-visible:outline-focus-ring"><ChevronRight aria-hidden className="size-4" /></Button>
            </header>
            <CalendarGrid className="border-collapse">
              <CalendarGridHeader>{(day) => <CalendarHeaderCell className="pb-1 text-xs font-medium text-muted-foreground">{day}</CalendarHeaderCell>}</CalendarGridHeader>
              <CalendarGridBody>
                {(d) => <CalendarCell date={d} className="grid size-8 cursor-default place-items-center rounded text-sm tabular-nums hover:bg-surface-muted selected:bg-accent selected:text-accent-foreground disabled:text-muted-foreground/50 unavailable:line-through outside-month:text-muted-foreground/60 focus-visible:outline-2 focus-visible:outline-focus-ring" />}
              </CalendarGridBody>
            </CalendarGrid>
          </Calendar>
        </Popover>
      </DatePicker>

      {/* ComboBox uses value/onChange (selectedKey/onSelectionChange deprecated v1.16+) */}
      <ComboBox name="room" formValue="key" isRequired defaultItems={ROOMS} value={roomId} onChange={setRoomId} className="group flex flex-col gap-1.5">
        <Label className="text-sm font-medium text-foreground">Room</Label>
        <Group className="flex h-9 items-center rounded-md border border-control-border bg-surface pe-1 focus-within:outline-2 focus-within:outline-offset-2 focus-within:outline-focus-ring group-invalid:border-danger">
          <Input className="w-full bg-transparent px-3 text-sm text-foreground focus:outline-hidden" />
          <Button aria-label="Show rooms" className="grid size-7 place-items-center rounded text-foreground hover:bg-surface-muted focus-visible:outline-2 focus-visible:outline-focus-ring"><ChevronDown aria-hidden className="size-4" /></Button>
        </Group>
        <FieldError className="text-xs text-danger-foreground" />
        <Popover className="w-(--trigger-width) rounded-md border border-control-border bg-overlay p-1 shadow-md">
          <ListBox className="max-h-60 overflow-auto outline-hidden">
            {(room) => (
              <ListBoxItem id={room.id} textValue={room.name} className="flex cursor-default items-center justify-between rounded px-2.5 py-2 text-sm text-overlay-foreground hover:bg-surface-muted focused:bg-surface-muted selected:bg-accent selected:text-accent-foreground focus:outline-hidden">
                <span>{room.name}</span>
                <span className="text-xs tabular-nums opacity-80">{room.capacity} seats</span>
              </ListBoxItem>
            )}
          </ListBox>
        </Popover>
      </ComboBox>

      <div className="flex items-center gap-3 pt-1">
        {/* Keep Submit enabled so users can trigger validation and see inline errors */}
        <Button type="submit" className="h-9 rounded-md bg-accent px-4 text-sm font-medium text-accent-foreground hover:bg-accent-hover pressed:opacity-90 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-focus-ring">Book room</Button>
        <Button type="reset" onPress={() => setHasErrors(false)} className="h-9 rounded-md border border-control-border bg-surface px-4 text-sm font-medium text-foreground hover:bg-surface-muted pressed:bg-border focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-focus-ring">Reset</Button>
      </div>
    </Form>
  );
}
```

### Tutorial 2: Keyboard-Navigable `Table` (Sorting + Multi-Selection + `Modal` Confirm)

```tsx
// app/invoices/InvoicesTable.tsx
'use client';

import {useRef, useState} from 'react';
import {Cell, Column, Row, Table, TableBody, TableHeader, type Selection, type SortDescriptor} from 'react-aria-components/Table';
import {Checkbox} from 'react-aria-components/Checkbox'; // slot="selection" exception inside Table
import {Button} from 'react-aria-components/Button';
import {Dialog, Modal, ModalOverlay} from 'react-aria-components/Modal';
import {Heading} from 'react-aria-components/Heading';
import {ArrowDown, ArrowUp, Check} from 'lucide-react';

interface Invoice { id: string; vendor: string; amount: number; issued: string; }
const INITIAL: Invoice[] = [
  {id: 'inv-101', vendor: 'Northwind Freight', amount: 1420.5, issued: '2026-11-18'},
  {id: 'inv-102', vendor: 'Boreal Hosting', amount: 380.0, issued: '2026-11-24'},
  {id: 'inv-103', vendor: 'Alder Paper Co.', amount: 912.25, issued: '2026-12-01'},
];
const fmt = new Intl.NumberFormat('en-US', {style: 'currency', currency: 'USD'});

function SelectionBox() {
  return (
    <Checkbox slot="selection" className="group inline-flex items-center">
      {({isSelected, isIndeterminate}) => (
        <span className="grid size-4 place-items-center rounded border border-control-border bg-surface text-accent-foreground group-selected:border-accent group-selected:bg-accent group-indeterminate:border-accent group-indeterminate:bg-accent group-focus-visible:outline-2 group-focus-visible:outline-focus-ring">
          {isIndeterminate ? <span aria-hidden className="h-0.5 w-2 bg-accent-foreground" /> : isSelected ? <Check aria-hidden className="size-3" /> : null}
        </span>
      )}
    </Checkbox>
  );
}

function SortLabel({label, dir, end}: {label: string; dir?: 'ascending' | 'descending'; end?: boolean}) {
  return (
    <span className={`inline-flex items-center gap-1 ${end ? 'justify-end' : ''}`}>
      {label}
      {dir === 'ascending' && <ArrowUp aria-hidden className="size-3.5" />}
      {dir === 'descending' && <ArrowDown aria-hidden className="size-3.5" />}
    </span>
  );
}

export function InvoicesTable() {
  const [rows, setRows] = useState(INITIAL);
  const [selectedKeys, setSelectedKeys] = useState<Selection>(new Set());
  const [sort, setSort] = useState<SortDescriptor>({column: 'issued', direction: 'descending'});
  const [confirmOpen, setConfirmOpen] = useState(false);
  const [modalError, setModalError] = useState<string | null>(null);
  const deleteRef = useRef<HTMLButtonElement>(null);

  const selectedIds = selectedKeys === 'all' ? rows.map((r) => r.id) : Array.from(selectedKeys, String);
  const sortedRows = rows.toSorted((a, b) => {
    const col = (sort.column ?? 'issued') as keyof Invoice;
    const cmp = typeof a[col] === 'number' && typeof b[col] === 'number' ? a[col] - b[col] : String(a[col]).localeCompare(String(b[col]));
    return sort.direction === 'descending' ? -cmp : cmp;
  });

  function confirmDelete() {
    if (selectedIds.length === 0) { setModalError('No rows are currently selected.'); return; }
    setRows((prev) => prev.filter((r) => !selectedIds.includes(r.id)));
    setSelectedKeys(new Set());
    setModalError(null);
    setConfirmOpen(false);
  }

  return (
    <div className="flex flex-col gap-3">
      {selectedIds.length > 0 && (
        <div className="flex items-center justify-between rounded-md border border-border bg-surface-muted px-3 py-2 text-sm">
          <span className="tabular-nums">{selectedIds.length} selected</span>
          <Button ref={deleteRef} onPress={() => { setModalError(null); setConfirmOpen(true); }} className="h-8 rounded-md bg-danger px-3 text-xs font-medium text-white hover:opacity-90 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-focus-ring">
            Delete selected
          </Button>
        </div>
      )}

      <div className="overflow-x-auto rounded-lg border border-border bg-surface">
        <Table aria-label="Invoices" selectionMode="multiple" selectedKeys={selectedKeys} onSelectionChange={setSelectedKeys} sortDescriptor={sort} onSortChange={setSort} className="w-full border-collapse text-start text-sm">
          <TableHeader className="border-b border-border bg-surface-muted">
            {/* 1:1 column count with Row cells; focusMode="child" makes select-all arrow-navigable */}
            <Column width={40} minWidth={40} focusMode="child" allowsArrowNavigation className="p-3"><SelectionBox /></Column>
            <Column id="vendor" isRowHeader allowsSorting className="p-3 text-start font-medium focus-visible:outline-2 focus-visible:outline-focus-ring">{({sortDirection}) => <SortLabel label="Vendor" dir={sortDirection} />}</Column>
            <Column id="issued" allowsSorting className="p-3 text-start font-medium focus-visible:outline-2 focus-visible:outline-focus-ring">{({sortDirection}) => <SortLabel label="Issued" dir={sortDirection} />}</Column>
            <Column id="amount" allowsSorting className="p-3 text-end font-medium focus-visible:outline-2 focus-visible:outline-focus-ring">{({sortDirection}) => <SortLabel label="Amount" dir={sortDirection} end />}</Column>
          </TableHeader>
          <TableBody items={sortedRows} renderEmptyState={() => <div className="p-6 text-center text-sm text-muted-foreground">No invoices found.</div>}>
            {(item) => (
              <Row id={item.id} className="border-b border-border last:border-b-0 hover:bg-surface-muted selected:bg-surface-muted focus-visible:outline-2 focus-visible:-outline-offset-2 focus-visible:outline-focus-ring">
                <Cell className="p-3"><SelectionBox /></Cell>
                <Cell className="p-3 font-medium">{item.vendor}</Cell>
                <Cell className="p-3 tabular-nums text-muted-foreground">{item.issued}</Cell>
                <Cell className="p-3 text-end tabular-nums">{fmt.format(item.amount)}</Cell>
              </Row>
            )}
          </TableBody>
        </Table>
      </div>

      {/* role="alertdialog" + isDismissable={false}; errors render inline, never as a corner toast */}
      <ModalOverlay isOpen={confirmOpen} onOpenChange={setConfirmOpen} isDismissable={false} restoreFocus={deleteRef} className="fixed inset-0 z-50 grid place-items-center bg-black/40 p-4 entering:animate-in entering:fade-in exiting:animate-out exiting:fade-out motion-reduce:animate-none">
        <Modal className="w-full max-w-sm rounded-lg border border-control-border bg-overlay p-6 text-overlay-foreground shadow-xl focus:outline-hidden">
          <Dialog role="alertdialog" className="flex flex-col gap-4 focus:outline-hidden">
            {({close}) => (
              <>
                <Heading slot="title" className="text-base font-semibold">
                  Delete <span className="tabular-nums">{selectedIds.length}</span> {selectedIds.length === 1 ? 'invoice' : 'invoices'}?
                </Heading>
                <p className="text-sm text-muted-foreground">Selected records are removed from this view immediately.</p>
                {modalError && <p role="alert" className="rounded border border-danger bg-danger-subtle p-2 text-xs text-danger-foreground">{modalError}</p>}
                <div className="flex justify-end gap-2">
                  <Button onPress={close} className="h-9 rounded-md border border-control-border bg-surface px-4 text-sm font-medium hover:bg-surface-muted focus-visible:outline-2 focus-visible:outline-focus-ring">Cancel</Button>
                  <Button onPress={confirmDelete} className="h-9 rounded-md bg-danger px-4 text-sm font-medium text-white hover:opacity-90 focus-visible:outline-2 focus-visible:outline-focus-ring">Delete</Button>
                </div>
              </>
            )}
          </Dialog>
        </Modal>
      </ModalOverlay>
    </div>
  );
}
```

### Tutorial 3: Intent UI v4 `Sheet` (De-Defaulted Drawer) + Page-Level `Toast`

Uses Intent UI v4 `SheetTrigger` + `Sheet` (`position="end"` for RTL mirroring). Errors stay inline inside `Sheet`; Sonner `toast()` fires **after the sheet closes**, never over an open overlay. Mount `<Toast />` (from `@/components/ui/toast`) once at the root layout outside overlays.

```tsx
// app/settings/ProfileSheet.tsx
'use client';

import {useState} from 'react';
import {toast} from 'sonner';
import {Button} from '@/components/ui/button';
import {Sheet, SheetBody, SheetClose, SheetDescription, SheetFooter, SheetHeader, SheetTitle, SheetTrigger} from '@/components/ui/sheet';
import {TextField} from '@/components/ui/text-field';
import {Label} from '@/components/ui/field';
import {Input} from '@/components/ui/input';

export function ProfileSheet({initialEmail}: {initialEmail: string}) {
  const [open, setOpen] = useState(false);
  const [email, setEmail] = useState(initialEmail);
  const [error, setError] = useState<string | null>(null);

  function save(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    if (!email.includes('@')) { setError('Enter a valid email address.'); return; } // Inline inside Sheet
    setError(null);
    setOpen(false);
    toast('Email updated', {
      description: email,
      action: {label: 'Undo', onClick: () => setEmail(initialEmail)}, /* Sonner API uses onClick */
    });
  }

  return (
    <SheetTrigger isOpen={open} onOpenChange={setOpen}>
      <Button intent="outline">Edit contact</Button>
      <Sheet position="end" isFloat={false} className="border-control-border bg-overlay text-overlay-foreground motion-reduce:transition-none">
        <SheetHeader>
          <SheetTitle>Contact email</SheetTitle>
          <SheetDescription>Used for invoice receipts and alerts.</SheetDescription>
        </SheetHeader>
        <form id="contact-form" onSubmit={save} noValidate className="flex min-h-0 flex-1 flex-col">
          <SheetBody className="space-y-4">
            <TextField isInvalid={Boolean(error)} value={email} onChange={setEmail}>
              <Label>Email</Label>
              <Input type="email" autoComplete="email" className="border-control-border" />
            </TextField>
            {error && <p role="alert" className="text-xs text-danger-foreground">{error}</p>}
          </SheetBody>
          <SheetFooter>
            <SheetClose>Cancel</SheetClose>
            <Button intent="primary" type="submit" form="contact-form">Save</Button>
          </SheetFooter>
        </form>
      </Sheet>
    </SheetTrigger>
  );
}
```

**Raw React Aria Toast alternative (zero Sonner dep — `UNSTABLE_` API):**

```tsx
'use client';
import {UNSTABLE_ToastQueue as ToastQueue, UNSTABLE_ToastRegion as ToastRegion, UNSTABLE_Toast as Toast, UNSTABLE_ToastContent as ToastContent, type ToastProps} from 'react-aria-components/Toast';
import {Text} from 'react-aria-components/Text';
import {Button} from 'react-aria-components/Button';
import {flushSync} from 'react-dom';
import {X} from 'lucide-react';

interface Notice { title: string; description?: string; }
export const toastQueue = new ToastQueue<Notice>({
  wrapUpdate(fn) {
    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (!reduce && 'startViewTransition' in document) { document.startViewTransition(() => flushSync(fn)); } else { fn(); }
  },
});

export function NoticeRegion() {
  return (
    <ToastRegion queue={toastQueue} className="fixed end-4 bottom-4 z-40 flex flex-col gap-2">
      {({toast}) => (
        <Toast toast={toast} style={{viewTransitionName: toast.key} as React.CSSProperties} className="flex items-start gap-3 rounded-lg border border-control-border bg-overlay p-3 text-sm text-overlay-foreground shadow-md focus-visible:outline-2 focus-visible:outline-focus-ring">
          <ToastContent className="flex-1">
            <Text slot="title" className="font-medium">{toast.content.title}</Text>
            {toast.content.description && <Text slot="description" className="text-xs text-muted-foreground">{toast.content.description}</Text>}
          </ToastContent>
          <Button slot="close" aria-label="Close" className="rounded p-1 hover:bg-surface-muted focus-visible:outline-2 focus-visible:outline-focus-ring"><X aria-hidden className="size-4" /></Button>
        </Toast>
      )}
    </ToastRegion>
  );
}
// Call outside modals: toastQueue.add({title: 'Saved'}, {timeout: 5000, onClose: () => {}})
export type {ToastProps};
```

---

## 5. `WRONG -> RIGHT` Agent Mistakes & Late-2026 Issues

| # | WRONG (Agent Mistake) | RIGHT (Verified Pattern) |
|---|---|---|
| 1 | `<Button onClick={save}>` | `<Button onPress={save}>` (normalized mouse/touch/keyboard/SR press) |
| 2 | Importing `react-aria-components/*` in an RSC file | Add `'use client';` to wrapper; pass serializable props from Server Component |
| 3 | Styling RAC with `:hover` / `:active` / `:focus` | Use `data-[hovered]`, `data-[pressed]`, `data-[focus-visible]` (or plugin `hover:`, `pressed:`, `focus-visible:`) |
| 4 | Overwriting `className` and breaking state modifiers | Use `composeRenderProps` (RAC) or `cx` (`@/lib/primitive` in Intent UI) |
| 5 | External `<label>` or omitted `<FieldError>` | Nest `<Label>`, `<Text slot="description">`, `<FieldError>` directly inside the field |
| 6 | Copying `<Select label="…" errorMessage="…">` from docs | Raw `Select` expects `<Label>` and `<FieldError>` children, not `vanilla-starter/*` props |
| 7 | Standalone `<Checkbox>`, `<Radio>`, `<Switch>` in new code | Use `CheckboxField`+`CheckboxButton`, `RadioField`+`RadioButton`, `SwitchField`+`SwitchButton` (`<Checkbox slot="selection" />` stays for collections) |
| 8 | `selectedKey` / `onSelectionChange` on `Select`/`ComboBox` | Use `value` / `onChange` (deprecated v1.16–v1.22) |
| 9 | `import type {Key} from 'react'` for RAC pickers | `import type {Key} from 'react-aria-components/ComboBox'` (incompatible type) |
| 10 | `<Button type="submit" isDisabled={!valid}>` | Keep Submit enabled; expose inline `<FieldError>` + `role="alert"` summary |
| 11 | Firing corner `toast()` inside an open `Modal`/`Sheet` | Render errors inline inside the dialog; reserve `Toast` for page-level transient/undo |
| 12 | `Table` selection cell without matching `<Column>` | Match 1:1 with `<Column width={40} minWidth={40} focusMode="child" allowsArrowNavigation>` |
| 13 | Wrapping `Row` in `<a>` or putting `href` links around `<tr>` | Use `onAction` for client-side routing (HTML forbids `<a>` around `<tr>`) |
| 14 | Missing `aria-label` on `WizardStepList`, `ProgressList`, icon `Button` | Add `aria-label`/`aria-labelledby` and mark visual step numbers/checks `aria-hidden` |
| 15 | Using CSS `flex`/`grid` inside `Virtualizer` to lay out items | Let `ListLayout`/`GridLayout`/`WaterfallLayout`/`TableLayout` position items; match `layout`/`orientation` |
| 16 | Importing `Drawer`, `Modal`, or `BarList` in Intent UI v4 | Use `Sheet`, `DialogTrigger`+`Dialog`, and `Leaderboard` (removed in v4.0.0) |
| 17 | Nesting Intent UI `Dialog` inside `Sheet` or `Popover` | Intent UI `Dialog` bundles backdrop+modal; use `react-aria-components/Dialog` inside other overlays |
| 18 | `side="right"` or `bg-bg`/`text-fg` in Intent UI v4 | Use `position="end"` (RTL-safe) and `bg-background`/`text-foreground`/`--card-spacing` |
| 19 | `@plugin "tailwindcss-animate"` in Tailwind v4 | Use `@import "tw-animate-css";` |
| 20 | Keeping `border-black/10` or `bg-blue-600` from starters | Override with `>=3:1` `--control-border` and de-defaulted semantic OKLCH tokens |

**Late-2026 GitHub issues to watch:**

| Issue | Area | Symptom & Workaround |
|---|---|---|
| `adobe/react-spectrum#10937` | `SheetOverlay` (v1.22.1) | Edge-adjacent enter frame leaves `hasEntered` false; opening a `Select` mid-slide lets deferred `ariaHideOutside` mark its popover `inert`. Keep sheet `< 100%` tall; avoid auto-opening nested pickers on enter. |
| `adobe/react-spectrum#10485` | `Modal` + `usePreventScroll` | React >= 19.3 / Next.js 16.3: iOS Safari keyboard reveal races `--visual-viewport-height`. Verify scrolling modal forms on real iOS Safari. |
| `adobe/react-spectrum#10891` | `Popover` (iOS 26 Safari) | Upward popover above bottom composer can get `max-height: 0` with software keyboard open (`visualViewport.offsetTop` mismatch). |
| `adobe/react-spectrum#10518` | `TableLayout.isStickyColumn()` | Omits `allowOverflow`, clipping sticky column on horizontal virtualized scroll. |
| `adobe/react-spectrum#10477` | `Table` (`focusedKey`) | Cell focus updates root state and re-renders every `Row`/`Cell`; virtualize large tables. |
| `adobe/react-spectrum#10229` | `Button` `onPress` | Vimium synthetic link-hint clicks fail to invoke `onPress`. |
| `adobe/react-spectrum#9874` | `ComboBox` (v1.16+) | Blur can emit `onSelectionChange(null)` without explicit clear. Guard intentional clears behind an explicit flag if blur must preserve selection. |
| `adobe/react-spectrum#10579` | `Button` `isPending` | Unmounting a focused pending submit leaves dangling `aria-labelledby` in `[data-live-announcer]` for 7 s (axe `role-img-alt` false positive). |
| `adobe/react-spectrum#10129`, `#9851` | `ListBox` + `Virtualizer` | `End` key fails during async load; rapid arrow reversal across remounts can drop focus to `document.body`. |
| `adobe/react-spectrum#9762` | `ariaHideOutside` | Dynamic top-layer nodes must set `data-react-aria-top-layer="true"` (exact string `"true"`) to escape `MutationObserver` hiding. |

Intent UI v4 registry PR `#783` restored `tailwindcss-react-aria-components` in component registries. Intent UI's docs `sheet.tsx` snippet contains a minor typo `data-slot="sheet-cintent"` — rename to `sheet-content` locally if targeted in CSS.

---

## 6. Source URL Index & Verification Gaps

**Fetched official pages (39 URLs):**
- React Aria (`https://react-aria.adobe.com/`): `llms.txt` · `getting-started` · `styling` · `frameworks` · `quality` · `forms` · `ai` · `releases/v1-23-0` · `releases/v1-22-0` · `Autocomplete` · `Button` · `Calendar` · `Checkbox` · `ComboBox` · `DatePicker` · `Form` · `Modal` · `NavigationTree` · `PreviewTrigger` · `ProgressList` · `RadioGroup` · `Sheet` · `Switch` · `Table` · `Toast` · `TokenField` · `Virtualizer` · `Wizard`.
- Adobe GitHub API: `https://api.github.com/repos/adobe/react-spectrum` · `https://api.github.com/repos/adobe/react-spectrum/license` (`Apache-2.0`).
- Intent UI (`https://intentui.com/`): `llms.txt` · `blog/release-v4` · `docs/getting-started/installation.md` · `docs/getting-started/introduction.md` · `docs/getting-started/nextjs.md` · `docs/components/buttons/button.md` · `docs/components/overlays/dialog.md` · `docs/components/overlays/sheet.md` · `docs/components/statuses/toast.md`.

**Search-result-only citations (not full-page fetched):** `https://api.github.com/repos/irsyadadl/intentui` (MIT, `pushed_at: 2026-12-01`, `1978` stars) · `https://react-aria.adobe.com/releases/v1-18-0` · `https://github.com/adobe/react-spectrum/releases` (`TokenField` alpha, `Virtualizer` window scroll) · `https://github.com/irsyadadl/intentui/releases` (PR `#783`) · `adobe/react-spectrum` issues `#10937`, `#10485`, `#10891`, `#10518`, `#10477`, `#10229`, `#9874`, `#10579`, `#10129`, `#9851`, `#9762`.

**Verification gaps / failed fetches:** `https://react-spectrum.adobe.com/react-aria/llms.txt` returned 404. `https://api.github.com/repos/intentui/intentui` failed (`target_wrong_page`; canonical repo is `irsyadadl/intentui`). `UNVERIFIED` / omitted: `UNSTABLE_ToastQueue` `priority`/max-visible options (absent from fetched Toast summary), Intent UI `lib/primitive.ts` exact `cx` body, bundled `@internationalized/date` patch version for v1.23, and per-prop tables for catalog entries not individually fetched.
