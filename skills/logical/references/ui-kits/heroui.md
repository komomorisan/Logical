# HeroUI v3 (`@heroui/react` + `@heroui/styles`)

> Verified as of Dec 2026 — check local `package.json` / `node_modules/@heroui/react/docs/llms.txt` / official `llms.txt` before assuming newer APIs.

> **Companion guides (read alongside this manual):** [ui-unslop-workflow.md](../ui-unslop-workflow.md) (de-slop/redesign passes) · [design-md-contract.md](../design-md-contract.md) + [DESIGN.template.md](../../resources/DESIGN.template.md) (lock tokens) · [component-catalog.md](../component-catalog.md) + [confused-pairs.md](../confused-pairs.md) (widget choice) · [microcopy-and-noise.md](../microcopy-and-noise.md) (Delete Test) · [accessibility-semantics.md](../accessibility-semantics.md) · [responsive-layout.md](../responsive-layout.md) · [modern-web-platform-and-perf.md](../modern-web-platform-and-perf.md) · [runtime-verification.md](../runtime-verification.md) · [systematic-debugging.md](../systematic-debugging.md) · [convergence-protocol.md](../convergence-protocol.md) (zero-finding stop) · [open-source-ui-kits.md](../open-source-ui-kits.md) (other kits).

| Field | Value (verified Dec 2026) |
|---|---|
| Packages | `@heroui/react@3.2.9`, `@heroui/styles@3.2.9` (Dec 8, 2026) |
| License | **Apache-2.0** (switched from MIT in v3.0.3, Apr 17, 2026) |
| Mandatory Peers | `react >=19.0.0`, `react-dom >=19.0.0`, `tailwindcss >=4.0.0`, `react-aria-components ^1.23.0`, `react-aria ^3.54.0`, `@internationalized/date ^3.12.4` |
| Runtime Deps | `@heroui/styles`, `input-otp@1.5.0`, `tailwind-variants@4.1.0` (CSS-only animations — **no `framer-motion`**) |
| Architecture | Compound components (`X.Sub`), **no `<HeroUIProvider>`**, React Aria Components base, `onPress` not `onClick`, BEM CSS classes + OKLCH tokens |
| Installed Docs | `node_modules/@heroui/react/docs/llms.txt` (`docs/components/<kebab>.md`, `docs/guides/<name>.md`) — shipped inside package since v3.2.8 |
| Remote Agent Docs | `https://heroui.com/react/llms.txt`, `https://heroui.com/react/llms-full.txt`, `https://heroui.com/react/DESIGN.md`, `heroui-react` & `heroui-theming` skills |
| Scope Note | Covers OSS `@heroui/react` only. HeroUI Pro (`PRO` badge on docs index) is excluded. |

Read `node_modules/@heroui/react/docs/llms.txt` first when `@heroui/react` is already installed — it matches the pinned version offline.

### HeroUI v2 & React Native Pointers

- **v2 → v3 is a ground-up breaking rewrite; v2 and v3 cannot coexist cleanly** without pnpm aliases / isolation. Use a feature branch for full migration. Key shifts: remove `<HeroUIProvider>`, remove `framer-motion`, delete `tailwind.config.*` / `heroui()` plugin / `hero.ts`, replace `classNames` with `className`, replace `onClick` with `onPress`, replace flat props with compound subcomponents, replace `useDisclosure` with `useOverlayState`, and add explicit `id` + `textValue` alongside React `key` on collection items.
- **v2 → v3 renames:** `Autocomplete` → `ComboBox`, `DateInput` → `DateField`, `TimeInput` → `TimeField`, `Divider` → `Separator`, `Listbox` → `ListBox`, `NumberInput` → `NumberField`, `Progress` → `ProgressBar`, `CircularProgress` → `ProgressCircle`.
- **Removed in v3 (use native HTML / composition):** `Code` (`<code>` or `Typography.Code`), `Image` (`<img>`), `Navbar` (`<header><nav>`), `Ripple`, `Snippet`, `Spacer` (`gap-*`), `User` (`Avatar` + text).
- **React Native (Expo):** separate package **`heroui-native`** (NOT `@heroui/native`), Apache-2.0, requires **Uniwind `>=1.13.0`** (v1.0.11+ wraps component CSS in `@layer components`), peer deps include `react-native-reanimated`, `react-native-gesture-handler`, `react-native-safe-area-context`, `@gorhom/bottom-sheet`, `react-native-svg`, `react-native-worklets`, `tailwind-merge`, `tailwind-variants`. Unlike web v3, HeroUI Native **does** use `<HeroUINativeProvider>`. Docs: `https://heroui.com/native/llms.txt`.

---

## Quick Setup & De-Defaulting

### 1. Install

```bash
# Core web packages (Next.js / Vite with Tailwind v4 already configured)
npm i @heroui/styles @heroui/react tailwind-variants

# Full Next.js App Router CSS toolchain if starting fresh
npm i @heroui/styles @heroui/react tailwind-variants tailwindcss @tailwindcss/postcss postcss

# Explicit peer deps if using strict pnpm / npm peer resolution
npm i react-aria-components@^1.23.0 react-aria@^3.54.0 @internationalized/date@^3.12.4
```

`postcss.config.mjs` (Next.js App Router):

```js
export default {
  plugins: {
    "@tailwindcss/postcss": {},
  },
};
```

### 2. CSS Import Order (Mandatory)

```css
/* app/globals.css — tailwindcss MUST come before @heroui/styles */
@import "tailwindcss";
@import "@heroui/styles";
```

Selective imports (smaller CSS bundle, or headless mode without `@heroui/styles/components`):

```css
@layer theme, base, components, utilities;
@import "tailwindcss";
@import "@heroui/styles/base" layer(base);
@import "@heroui/styles/themes/shared/theme.css" layer(theme);
@import "@heroui/styles/themes/default" layer(theme);
@import "@heroui/styles/components/button.css" layer(components);
@import "@heroui/styles/components/card.css" layer(components);
/* Optional: @import "@heroui/styles/utilities" layer(utilities); */
/* Optional: @import "@heroui/styles/variants" layer(utilities); */
```

### 3. Root Layout (No Provider)

```tsx
// app/layout.tsx — apply semantic canvas classes; dark mode uses .dark or data-theme="dark"
import "./globals.css";

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className="light" data-theme="light" suppressHydrationWarning>
      <body className="bg-background text-foreground font-sans antialiased">
        {children}
      </body>
    </html>
  );
}
```

Dark-mode switching: use `useTheme("light")` from `@heroui/react` for Vite/SPA (persists `localStorage`, supports `"system"`, sets both `class` and `data-theme` on `<html>`), or `next-themes` `<ThemeProvider attribute="class">` for Next.js SSR.

### 4. De-Defaulting & SC 1.4.11 Hardening

Stock HeroUI v3 defaults produce recognizable tells: `Card` uses `border-radius: min(32px, var(--radius-3xl))` (`24px` at `--radius: 0.5rem`), `--accent` is stock blue `oklch(0.6204 0.195 253.83)`, neutral greys sit at hue `285.9–286.4` (zinc-cast), fonts are unopinionated inherited defaults, and **`--field-border-width: 0px` / `--field-border: transparent`** (relying on a 4% alpha `--field-shadow` ring — fails WCAG SC 1.4.11 3:1 non-text contrast).

Override after `@import "@heroui/styles";`:

```css
/* app/globals.css */
@import "tailwindcss";
@import "@heroui/styles";

@theme inline {
  /* Explicit font stack instead of inherited system fallback */
  --font-sans: "IBM Plex Sans", ui-sans-serif, system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, monospace;
}

@layer base {
  :root,
  [data-theme="light"] {
    /* 1. Tighten radii off rounded-3xl (24px) cards: 0.375rem -> radius-3xl = 18px; override .card below for 8-12px */
    --radius: 0.375rem;
    --field-radius: 0.375rem;

    /* 2. Brand accent (replace stock blue 253.83; check >=4.5:1 with --accent-foreground) */
    --accent: oklch(0.46 0.13 175);
    --accent-foreground: oklch(0.99 0 0);

    /* 3. Neutral canvas/greys off hue-286 zinc toward warm stone (hue 75) */
    --background: oklch(0.975 0.004 75);
    --foreground: oklch(0.20 0.008 65);
    --surface: oklch(1 0 0);
    --surface-secondary: oklch(0.955 0.005 75);
    --surface-tertiary: oklch(0.935 0.006 75);
    --muted: oklch(0.48 0.012 65);          /* >=4.5:1 on white & --background */
    --default: oklch(0.935 0.006 75);
    --separator: oklch(0.89 0.006 75);
    --border: oklch(0.84 0.008 75);

    /* 4. SC 1.4.11 >=3:1 form-control boundaries (stock HeroUI ships 0px transparent!) */
    --field-border-width: 1px;
    --field-border: oklch(0.58 0.010 65);   /* ~4.1:1 against #fff */
    --field-border-hover: oklch(0.44 0.012 65);
    --field-border-focus: var(--accent);

    /* 5. Tooltip delay off stock 1500ms if users expect snappier hints */
    --tooltip-delay: 500ms;
    --tooltip-close-delay: 0ms;
  }

  .dark,
  [data-theme="dark"] {
    --background: oklch(0.145 0.006 65);
    --foreground: oklch(0.96 0.004 75);
    --surface: oklch(0.19 0.007 65);
    --surface-secondary: oklch(0.23 0.007 65);
    --surface-tertiary: oklch(0.26 0.007 65);
    --overlay: oklch(0.20 0.007 65);
    --muted: oklch(0.71 0.010 75);
    --default: oklch(0.26 0.008 65);
    --border: oklch(0.32 0.008 65);
    --separator: oklch(0.26 0.007 65);
    --accent: oklch(0.72 0.12 175);
    --accent-foreground: oklch(0.14 0.01 175);
    --field-background: oklch(0.19 0.007 65);
    --field-border-width: 1px;
    --field-border: oklch(0.56 0.010 75);   /* >=3:1 against dark --surface */
    --field-border-hover: oklch(0.68 0.010 75);
    --field-border-focus: var(--accent);
  }
}

@layer components {
  /* Flatten Card corners explicitly so cards aren't 24px pills */
  .card {
    border-radius: 0.5rem;
  }
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

**v3.2.9 shadow & fill changes:** `--surface-shadow` and `--field-shadow` draw a `1px` ring (`0 0 0 1px rgba(0,0,0,0.04)` light / `rgba(255,255,255,0.14)` dark). `Tabs` tracks and `variant="secondary"` fields use translucent `--fill` (`--foreground` at 4.5% light / 9% dark) so contrast matches on both `--background` and `--surface`. Use `bg-fill`, `bg-accent-soft`, `text-accent-soft-foreground`, `border-border-secondary` instead of rewriting `color-mix()` formulas. Derived tokens (`*-hover`, `*-soft`, `border-secondary`) live unprefixed in `variables.css` since v3.0.5.

---

## Complete Component Catalog (84 Modules from `packages/react/src/components/index.ts`)

All components import from `@heroui/react` (or subpath `@heroui/react/<kebab>` since RC-1). Named exports (`CardHeader`, etc.) exist alongside dot-notation (`Card.Header`); prefer dot-notation. Only props verified directly from v3 docs/source are listed; check `node_modules/@heroui/react/docs/components/<name>.md` for exhaustive React Aria props.

### Buttons & Actions (5)

| Component | Compound Subcomponents | Key Verified Props & Gotchas | `Not for X: use Y` |
|---|---|---|---|
| `Button` | `Button.Root` | `variant`: `'primary'\|'secondary'\|'tertiary'\|'outline'\|'ghost'\|'danger'\|'danger-soft'` (default `'primary'`), `size`: `'sm'\|'md'\|'lg'` (`'md'`), `fullWidth`, `isDisabled`, `isPending`, `isIconOnly`, `onPress`, `slot="close"` in dialogs. v3.2.9 stops press-scale sticking on `aria-expanded` triggers. | Not for navigation: use `Link`. Max 1 `primary` per view. |
| `ButtonGroup` | `ButtonGroup.Root`, `ButtonGroup.Separator` | Root uses React Aria `Group` (`role="group"`). Supports vertical orientation and `ButtonGroup.Separator`. | Not for persistent toggle state: use `ToggleButtonGroup`. |
| `CloseButton` | `CloseButton.Root` | Dedicated dismiss button; clear/close buttons fixed against accidental form submit in v3.2.2. Provide `aria-label` when icon-only. | Not for Cancel text buttons: use `Button variant="tertiary"`. |
| `ToggleButton` | `ToggleButton.Root` | On/off pressed state; gained `fullWidth` in v3.2.8. | Not for binary setting with immediate side effect: use `Switch`. |
| `ToggleButtonGroup` | `ToggleButtonGroup.Root`, `ToggleButtonGroup.Separator` | Groups `ToggleButton`s for single/multi selection. | Not for distinct peer content panels: use `Tabs`. |

### Form Primitives & Validation (18)

| Component | Compound Subcomponents | Key Verified Props & Gotchas | `Not for X: use Y` |
|---|---|---|---|
| `Form` | `Form.Root` | Native `<form>` with **no BEM classes** (style via `className`). `validationBehavior`: `'native'\|'aria'` (`'native'`), `validationErrors`, `onSubmit`, `onInvalid` (focuses first invalid field by default), `onReset`, `action`, `method`, `encType`, `target`. | Not for disabling Submit until valid: keep Submit enabled and show `FieldError`. |
| `Fieldset` | `Fieldset.Root`, `Fieldset.Legend`, `Fieldset.Group`, `Fieldset.Actions` | `disabled` propagates via RAC context to `Button`, `CheckboxGroup`, `Link`, `RadioGroup`, `Slider`, `ToggleButton`, `ToggleButtonGroup` (fixed v3.2.0). | Not for a single input: use `TextField`. |
| `TextField` | `TextField.Root` | `fullWidth`, `isRequired`, `isInvalid`, `isDisabled`, `isReadOnly`, `validationBehavior` (`'native'`), `value`/`defaultValue`/`onChange`, `name`, `validate`, `render`. **Gotcha:** `Description` auto-hides when invalid. | Not for numeric steppers: use `NumberField`. |
| `Input` | `Input.Root` | Primitive single-line `<input>` accepting standard HTML attrs. `variant`: `'primary'\|'secondary'` (`secondary` uses `--fill`). Remember SC 1.4.11 `--field-border-width: 1px`. | Not for unlabeled inputs: pair with `TextField` + `Label`. |
| `TextArea` | `TextArea.Root` | Primitive multiline `<textarea>`. `secondary` variant uses `--fill`. | Not for single-line text: use `Input`. |
| `InputGroup` | `InputGroup.Root`, `InputGroup.Input`, `InputGroup.TextArea`, `InputGroup.Prefix`, `InputGroup.Suffix` | Compose prefix/suffix icons, units, or actions. v3.2.9 fixes shrinking in narrow flex layouts and focus ring around composed inputs. | Not for plain inputs without adornments: use `Input`. |
| `InputOTP` | `InputOTP.Root`, `InputOTP.Group`, `InputOTP.Slot`, `InputOTP.Separator` | Built on `input-otp@1.5.0`. Also exports `REGEXP_ONLY_DIGITS`, `REGEXP_ONLY_CHARS`, `REGEXP_ONLY_DIGITS_AND_CHARS`. | Not for passwords or generic codes with spaces: use `TextField`. |
| `NumberField` | `NumberField.Root`, `NumberField.Group`, `NumberField.Input`, `NumberField.IncrementButton`, `NumberField.DecrementButton` | `variant`: `'primary'\|'secondary'` (`'primary'`), `minValue`, `maxValue`, `value`, `onChange: (value: number \| undefined) => void`. Pair `tabular-nums` on input. Autofill lifts to group shell (v3.2.0). | Not for phone/ZIP/ID strings: use `TextField` with `inputMode="numeric"`. |
| `SearchField` | `SearchField.Root`, `SearchField.Group`, `SearchField.Input`, `SearchField.SearchIcon`, `SearchField.ClearButton` | **Bug `#7126` (Dec 2026):** passing a custom SVG child to `SearchField.SearchIcon` triggers an SSR hydration mismatch in server-rendered apps — test hard loads. | Not for choosing from a predefined list: use `ComboBox`. |
| `Label` | `Label.Root` | Accessible `<label>`. **Never nest `<Label>` inside `Checkbox.Content`, `Radio.Content`, or `Switch.Content`** (those already render `<label>`). | Not for field help text: use `Description`. |
| `Description` | `Description.Root` | Helper text linked via `aria-describedby`. On toggles (v3.2+), place as a **sibling** of `X.Content`, never inside. | Not for critical legal/error text: keep errors in `FieldError`. |
| `FieldError` | `FieldError.Root` | Inline validation message bound to field state / `Form` `validationErrors`. | Not for page-level banners: use `Alert`. |
| `ErrorMessage` | `ErrorMessage.Root` | Low-level error text primitive for custom React Aria integrations. | Not for standard fields: use `FieldError`. |
| `Checkbox` | `Checkbox.Root`, `Checkbox.Content`, `Checkbox.Control`, `Checkbox.Indicator` | `variant`: `'primary'\|'secondary'` (`'primary'`), `isSelected`/`defaultSelected`, `isIndeterminate`, `isDisabled`, `isInvalid`, `isReadOnly`, `isRequired`, `validationBehavior` (`'native'`), `onChange`. **v3.2 BREAKING:** `Checkbox.Control` nests **inside** `Checkbox.Content`; label is plain text; `Description`/`FieldError` are siblings of `Checkbox.Content`. Control-only (e.g. table) still wraps `Checkbox.Control` in `Checkbox.Content` + root `aria-label`. | Not for immediate toggle settings without Save: use `Switch`. |
| `CheckboxGroup` | `CheckboxGroup` (root, no subcomponents) | Multi-value selection wrapper for `Checkbox` items. | Not for mutually exclusive choice: use `RadioGroup`. |
| `RadioGroup` | `RadioGroup.Root` | `variant`: `'primary'\|'secondary'` (use `'secondary'` inside `Surface`), `orientation`: `'horizontal'\|'vertical'` (`'vertical'`), `isDisabled`, `isRequired`, `isReadOnly`, `isInvalid`. | Not for >6–7 options or multi-select: use `Select`/`ComboBox` or `CheckboxGroup`. |
| `Radio` | `Radio.Root`, `Radio.Content`, `Radio.Control`, `Radio.Indicator` | `value` (required), `isDisabled`. Same **v3.2 breaking** `Radio.Content` nesting as `Checkbox`. No `.radio--disabled` class; style `[data-disabled="true"]`. | Not for standalone toggles: wrap in `RadioGroup`. |
| `Switch` | `Switch.Root`, `Switch.Content`, `Switch.Control`, `Switch.Thumb`, `Switch.Icon` | `size`: `'sm'\|'md'\|'lg'` (`'md'`), `isSelected`/`defaultSelected`, `isDisabled`, `validationBehavior`, `onChange`, `onPress`. Same **v3.2 breaking** `Switch.Content` nesting. | Not for deferred form saves requiring Submit: use `Checkbox`. |

### Toggles, Range & Groups (5)

| Component | Compound Subcomponents | Key Verified Props & Gotchas | `Not for X: use Y` |
|---|---|---|---|
| `SwitchGroup` | `SwitchGroup.Root` | `orientation`: `'horizontal'\|'vertical'` (`'vertical'`). Horizontal layout fixed in v3.2.1. | Not for mutually exclusive choices: use `RadioGroup`. |
| `Slider` | `Slider.Root`, `Slider.Output`, `Slider.Track`, `Slider.Fill`, `Slider.Thumb`, `Slider.Steps`, `Slider.Marks`, `Slider.Mark` | `Steps`/`Marks`/`Mark` added in v3.2.7. RTL fill fixed in v3.2.7. Add `tabular-nums` on `Slider.Output`. | Not for exact arbitrary numbers: use `NumberField`. |
| `Meter` | `Meter.Root`, `Meter.Output`, `Meter.Track`, `Meter.Fill` | Static quantity within a known range (e.g. disk quota). Add `tabular-nums` on `Meter.Output`. | Not for active async operations: use `ProgressBar`. |
| `TagGroup` / `Tag` | `TagGroup.Root`, `TagGroup.List` · `Tag.Root`, `Tag.RemoveButton` | `TagGroup`: `selectionMode` (`'none'\|'single'\|'multiple'`, default `'none'`), `onRemove`, `size` (`'sm'\|'md'\|'lg'`), `variant` (`'default'\|'surface'`). `size`/`variant` live on `TagGroup`, NOT `Tag`. `Tag` requires `id` + `textValue` for complex children. `Tag.RemoveButton` renders auto-close icon when `onRemove` is set. | Not for static status pills: use `Chip`. |

### Select, Menus & Collections (10)

| Component | Compound Subcomponents | Key Verified Props & Gotchas | `Not for X: use Y` |
|---|---|---|---|
| `Select` | `Select.Root`, `Select.Trigger`, `Select.Value`, `Select.Indicator`, `Select.ClearButton`, `Select.Popover` | **No `Select.Item`!** Options live inside `<Select.Popover><ListBox><ListBox.Item id="..." textValue="...">`. `variant` (`'primary'\|'secondary'`), `placeholder` (`'Select an item'`), `selectionMode` (`'single'\|'multiple'`), `value`/`defaultValue`/`onChange`, `onClear`, `fullWidth`. `Select.ClearButton` renders a `<span>` (not nested `<button>`, `aria-hidden`, pointer-only; `Backspace`/`Delete` clears). v3.2.9 fixes inner scrollbar clipping & iOS chevron timing. | Not for 2–5 options (use `RadioGroup`) or >15 options (use `ComboBox`/`Autocomplete`). |
| `ComboBox` | `ComboBox.Root`, `ComboBox.InputGroup`, `ComboBox.Value`, `ComboBox.Trigger`, `ComboBox.Popover` | Editable text input + filtered listbox. `selectionMode` (`'single'\|'multiple'`, multi added v3.2.3), `formValue` (`'key'\|'text'`, default `'key'`), `menuTrigger` (`'focus'\|'input'\|'manual'`, `'focus'`), `variant` (`'primary'\|'secondary'`), `fullWidth`, `allowsCustomValue`. | Not for fixed short lists with no typing needed: use `Select` or `RadioGroup`. |
| `Autocomplete` | `Autocomplete.Root`, `Autocomplete.Trigger`, `Autocomplete.Value`, `Autocomplete.Indicator`, `Autocomplete.Popover`, `Autocomplete.Filter`, `Autocomplete.ClearButton` | Select-style trigger with internal search filter (`<Autocomplete.Filter>`). `selectionMode`, `allowsEmptyCollection`, `fullWidth`. **Gotcha:** in `multiple` mode, bare `<Autocomplete.Value />` copies children once per item and render fn gets `isSelected: false`. Note `Autocomplete.ClearButton` docs list `onClick` (exception to `onPress`). Supports `<Virtualizer>` inside popover (v3.2.0). | Not for free-text custom values: use `ComboBox`. |
| `Dropdown` | `Dropdown.Root`, `Dropdown.Trigger`, `Dropdown.Popover`, `Dropdown.Menu`, `Dropdown.Section`, `Dropdown.Item`, `Dropdown.ItemIndicator`, `Dropdown.SubmenuIndicator`, `Dropdown.SubmenuTrigger` | `trigger`: `'press'\|'longPress'\|'contextMenu'` (`'press'`). `Dropdown.Menu`: `selectionMode` (`'none'\|'single'\|'multiple'`, default `'none'`), `onAction`, `selectedKeys`, `disabledKeys`. `Dropdown.Section` does NOT inherit `selectionMode` from parent menu. `Dropdown.Item`: `id`, `textValue`, `variant` (`'default'\|'danger'`). | Not for site navigation: use disclosure `<button>` + links (never `role="menu"`). |
| `Menu` | `Menu.Root`, `Menu.Item`, `Menu.ItemIndicator`, `Menu.Section` | Standalone menu primitive backing `Dropdown.Menu`. | Not for form selection: use `Select`/`ListBox`. |
| `MenuItem` | `MenuItem.Root`, `MenuItem.Indicator`, `MenuItem.SubmenuIndicator` | Standalone menu item module. Always pass `id` + `textValue` for rich JSX. | — |
| `MenuSection` | `MenuSection` (no subcomponents) | Grouped section inside `Menu`. | — |
| `ListBox` | `ListBox.Root`, `ListBox.Item`, `ListBox.ItemIndicator`, `ListBox.Section` | `selectionMode` (`'single'` default; `'none'\|'single'\|'multiple'`), `selectedKeys`/`defaultSelectedKeys`, `disabledKeys`, `variant` (`'default'\|'danger'`). **Always pass `aria-label` or `aria-labelledby`.** Supports `<Virtualizer>` (re-exported from `@heroui/react`). | Not for tabular multi-column records: use `Table`. |
| `ListBoxItem` / `ListBoxSection` | `ListBoxItem.Root`, `ListBoxItem.Indicator` · `ListBoxSection` (no subcomponents) | Always pass `id`, `key` (for React), and `textValue` when children contain icons/descriptions. | — |

### Date & Time (7)

| Component | Compound Subcomponents | Key Verified Props & Gotchas | `Not for X: use Y` |
|---|---|---|---|
| `Calendar` | `Root`, `Header`, `Heading`, `NavButton`, `Grid`, `GridHeader`, `GridBody`, `HeaderCell`, `Cell`, `CellIndicator`, `YearPickerTrigger`, `YearPickerTriggerHeading`, `YearPickerTriggerIndicator`, `YearPickerGrid`, `YearPickerGridBody`, `YearPickerCell` | Uses `@internationalized/date` peer dep (`^3.12.4`). v3.2.0 added `visibleDuration` (week/day views), multi-date selection, `weeksInMonth`, `isDateUnavailable(date, anchorDate)`. | Not for date spans: use `RangeCalendar`. |
| `RangeCalendar` | Same 16 subcomponents as `Calendar` under `RangeCalendar.*` | Range selection with multi-month/week/day views. | Not for single dates: use `Calendar`. |
| `CalendarYearPicker` | `Trigger`, `TriggerHeading`, `TriggerIndicator`, `Grid`, `GridBody`, `Cell` | **Marked `// in progress` in `src/components/index.ts`.** Prefer `Calendar.YearPicker*` subcomponents unless tracking `v3` main. | — |
| `DateField` | `Root`, `Group`, `Input`, `InputContainer`, `Segment`, `Prefix`, `Suffix` | Keyboard-segmented date entry (renamed from v2 `DateInput`). Secondary variant uses `--fill`. | Not for visual month picking: use `DatePicker`. |
| `DatePicker` | `Root`, `Trigger`, `TriggerIndicator`, `Popover` | Composes `DateField` + `Calendar`. **Bug `#6605` (Jun 2026):** calendar popover can clip horizontally inside `overflow-hidden` ancestors / `Modal` — verify popover width & portal escaping; v3.2.0 changed width to `min-w-(--trigger-width)`. | Not for date ranges: use `DateRangePicker`. |
| `DateRangePicker` | `Root`, `Trigger`, `TriggerIndicator`, `RangeSeparator`, `Popover` | Composes `DateField` + `RangeCalendar`. Same `overflow-hidden` check as `DatePicker`. | — |
| `TimeField` | `Root`, `Group`, `Input`, `InputContainer`, `Segment`, `Prefix`, `Suffix` | Renamed from v2 `TimeInput`. | Not for durations: use `NumberField`. |

### Color Pickers (6)

| Component | Compound Subcomponents | Key Verified Props & Gotchas | `Not for X: use Y` |
|---|---|---|---|
| `ColorPicker` | `ColorPicker.Root`, `ColorPicker.Trigger`, `ColorPicker.Popover` | Synchronizes value across child color components (`parseColor` re-exported from `@heroui/react`). | Not for small fixed palettes: use `ColorSwatchPicker`. |
| `ColorArea` | `ColorArea.Root`, `ColorArea.Thumb` | 2D gradient area picker. | — |
| `ColorSlider` | `ColorSlider.Root`, `ColorSlider.Output`, `ColorSlider.Track`, `ColorSlider.Thumb` | Single color channel slider. Prod warning spam fixed in v3.2.6. | — |
| `ColorField` | `ColorField.Root`, `ColorField.Group`, `ColorField.Input`, `ColorField.Prefix`, `ColorField.Suffix` | Text input for color strings. Secondary variant uses `--fill`. | — |
| `ColorSwatch` | `ColorSwatch.Root` | Accessible visual color preview. | — |
| `ColorSwatchPicker` | `ColorSwatchPicker.Root`, `ColorSwatchPicker.Item`, `ColorSwatchPicker.Swatch`, `ColorSwatchPicker.Indicator` | Predefined palette selection. Selected item uses 1px ring shadow in v3.2.9. | Not for arbitrary hex entry: pair with `ColorField`. |

### Navigation & Disclosure (7)

| Component | Compound Subcomponents | Key Verified Props & Gotchas | `Not for X: use Y` |
|---|---|---|---|
| `Tabs` | `Tabs.Root`, `Tabs.ListContainer`, `Tabs.List`, `Tabs.Tab`, `Tabs.Indicator`, `Tabs.Separator`, `Tabs.Panel` | `variant`: `'primary'\|'secondary'` (`'primary'`), `orientation`: `'horizontal'\|'vertical'` (`'horizontal'`), `align`: `'start'\|'center'\|'end'` (`'center'`, added v3.2.5), `selectedKey`/`defaultSelectedKey`/`onSelectionChange`. Put `<Tabs.Indicator />` in each `Tabs.Tab`; opt-in `<Tabs.Separator />` replaces removed `hideSeparator`. `Tabs.ListContainer` adds scroll chevrons on overflow (v3.2.2). Check `axe-core` (historical beta.3 `#6104`). | Not for filtering the same list: use `ToggleButtonGroup`. |
| `Breadcrumbs` | `Breadcrumbs.Root`, `Breadcrumbs.Item` | Hierarchy trail. Spacing realigned in v3.2.6. | Not for step progress: build an ordered list `<ol>`. |
| `Pagination` | `Pagination.Root`, `Pagination.Content`, `Pagination.Item`, `Pagination.Link`, `Pagination.Previous`, `Pagination.PreviousIcon`, `Pagination.Next`, `Pagination.NextIcon`, `Pagination.Ellipsis`, `Pagination.Summary` | Composable (no `total`/`page` monolith prop). `size`: `'sm'\|'md'\|'lg'` (`'md'`). `Pagination.Link`: `isActive`, `isDisabled`, **`onPress`**. Supply custom arrows via `PreviousIcon`/`NextIcon`. Add `tabular-nums` on numbers. | Not for switching peer views: use `Tabs`. |
| `Link` | `Link.Root`, `Link.Icon` | `href`, `target` (`'_self'`), `isDisabled`, `render`. Underline appears on **hover only** by default — add `underline` explicitly for inline body links (WCAG SC 1.4.1). Inherits parent font size since v3.2.0. | Not for JS actions: use `Button`. |
| `Accordion` | `Accordion.Root`, `Accordion.Item`, `Accordion.Heading`, `Accordion.Trigger`, `Accordion.Panel`, `Accordion.Indicator`, `Accordion.Body` | `allowsMultipleExpanded` (`false`), `expandedKeys`/`defaultExpandedKeys`/`onExpandedChange`, `isDisabled`, `variant`: `'default'\|'surface'`, `hideSeparator` (`false`). **Bug `#7127` (Dec 2026):** custom `render` returning wrong heading tag loses semantics. | Not for mandatory instructions/errors: render inline. |
| `Disclosure` | `Disclosure.Root`, `Disclosure.Heading`, `Disclosure.Trigger`, `Disclosure.Content`, `Disclosure.Body`, `Disclosure.Indicator` | Single collapsible region. | Not for coordinated multi-panel groups: use `Accordion` or `DisclosureGroup`. |
| `DisclosureGroup` | `DisclosureGroup.Root` | Coordinates multiple `Disclosure` items. | — |

### Overlays & Feedback (10)

| Component | Compound Subcomponents | Key Verified Props & Gotchas | `Not for X: use Y` |
|---|---|---|---|
| `Modal` | `Modal.Root`, `Modal.Trigger`, `Modal.Backdrop`, `Modal.Container`, `Modal.Dialog`, `Modal.Header`, `Modal.Icon`, `Modal.Heading`, `Modal.Body`, `Modal.Footer`, `Modal.CloseTrigger` | Root: `isOpen`, `defaultOpen`, `onOpenChange`, `state` (`useOverlayState`). Backdrop: `variant` (`'opaque'\|'blur'\|'transparent'`, `'opaque'`), `isDismissable` (`true`), `isKeyboardDismissDisabled` (`false`), `UNSTABLE_portalContainer` (needs `transform: translateZ(0)`). Container: `placement` (`'auto'\|'center'\|'top'\|'bottom'`), `scroll` (`'inside'\|'outside'`, `'inside'`), `size` (`'xs'\|'sm'\|'md'\|'lg'\|'cover'\|'full'`, `'md'`). Footer wraps actions in v3.2.8. | Not for destructive confirms requiring explicit choice: use `AlertDialog`. Max 1 modal open. |
| `AlertDialog` | `Root`, `Trigger`, `Backdrop`, `Container`, `Dialog`, `Header`, `Heading`, `Body`, `Footer`, `Icon`, `CloseTrigger` | Same container/backdrop API (`size` omits `'full'`; `Dialog` `role` defaults to `'alertdialog'`). **`isDismissable` defaults to `false`**, **`isKeyboardDismissDisabled` defaults to `true`**. `Icon` `status`: `'default'\|'accent'\|'success'\|'warning'\|'danger'` (`'danger'`). | Not for ordinary forms or rich content: use `Modal` or `Drawer`. |
| `Drawer` | `Root`, `Trigger`, `Backdrop`, `Content`, `Dialog`, `Header`, `Heading`, `Body`, `Footer`, `Handle`, `CloseTrigger` | `Content` `placement`: `'top'\|'bottom'\|'left'\|'right'` (`'bottom'`). `Drawer.Body` scrolls natively and excludes drag-to-dismiss. **Bug `#6356` (still in v3.2.9 source `drawer.tsx`):** `DrawerRoot` renders RAC `DialogTrigger`, so `<Drawer state={state}>` **without a trigger child treats `Drawer.Backdrop` as trigger and stays hidden**. Keep a trigger child inside `<Drawer>` or render standalone `<Drawer.Backdrop isOpen={...} onOpenChange={...}>`. | Not for swipeable snap-point sheets: use `Sheet`. |
| `Sheet` | `Root`, `NestedRoot`, `Trigger`, `Close`, `Backdrop`, `Content`, `Dialog`, `Header`, `Heading`, `Body`, `Footer`, `Handle`, `CloseTrigger` | Added v3.2.7; stacks on `--z-index-overlay` (above `Modal`) in v3.2.8; bottom keyboard clearance spacer added v3.2.9. `placement` (`'bottom'`), `isDismissable` (`true`), `isDetached` (`false`), `snapPoints`. `Sheet.Trigger` wraps 1 pressable child; `Sheet.Handle` is decorative (`aria-hidden`); `Sheet.NestedRoot` requires parent `Sheet`. | Not for desktop blocking confirmations: use `AlertDialog`. |
| `Popover` | `Popover.Root`, `Popover.Trigger`, `Popover.Dialog`, `Popover.Arrow`, `Popover.Content`, `Popover.Heading` | `Content`: `placement` (`'bottom'`), `offset` (`8`), `shouldFlip` (`true`), `render`. | Not for hover-only hints: use `Tooltip`. |
| `Tooltip` | `Tooltip.Root`, `Tooltip.Trigger`, `Tooltip.Content`, `Tooltip.Arrow` | `delay` (`1500` / `--tooltip-delay`), `closeDelay` (`500` / `--tooltip-close-delay`), `trigger` (`'hover'\|'focus'`, `'hover'`), `isDisabled`, `shouldSkipAnimation`. `Content`: `showArrow` (`false`), `offset` (`3`, or `7` w/ arrow), `placement` (`'top'`). Word-wrap fixed in v3.2.9. | Not for critical info, errors, or form instructions: place inline. |
| `Toast` | `Toast.Provider`, `Toast.Content`, `Toast.Indicator`, `Toast.Title`, `Toast.Description`, `Toast.ActionButton`, `Toast.CloseButton`, `Toast.Queue`, `Toast.toast` | Mount `<Toast.Provider />` once at root. `placement` (`'bottom'` default; `'top start'\|'top'\|'top end'\|'bottom start'\|'bottom'\|'bottom end'`), `maxVisibleToasts` (`3`), `gap` (`12`), `hotkey` (`['altKey','KeyT']`; `[]` disables), `scaleFactor` (`0.05`), `width` (`460`). Imperative: `toast()`, `.success()`, `.info()`, `.warning()`, `.danger()`, `.promise()`, `.update()`, `.close()`, `.clear()`, `.pauseAll()`, `.resumeAll()`. `timeout`: `4000` (`0` = persistent). Timers pause on hover/focus/hidden tab. Stacks + expand-on-hover (v3.2.5). | **Not inside a modal:** use inline `Alert` inside `Modal.Body`. |
| `Alert` | `Alert.Root`, `Alert.Indicator`, `Alert.Content`, `Alert.Title`, `Alert.Description` | `status`: `'default'\|'accent'\|'success'\|'warning'\|'danger'` (default `'default'`). Persistent inline status banner (add `role="alert"` when injected dynamically). | Not for transient undo messages: use `Toast`. |
| `ProgressBar` | `ProgressBar.Root`, `ProgressBar.Output`, `ProgressBar.Track`, `ProgressBar.Fill` | Renamed from v2 `Progress`. Determinate % or indeterminate (RTL sweep fixed v3.2.8). Add `tabular-nums` on `Output`. | Not for static gauges: use `Meter`. |
| `ProgressCircle` | `ProgressCircle.Root`, `ProgressCircle.Track`, `ProgressCircle.TrackCircle`, `ProgressCircle.FillCircle` | Renamed from v2 `CircularProgress`. | Not for unknown short waits: use `Spinner`. |

### Data, Display & Layout (16)

| Component | Compound Subcomponents | Key Verified Props & Gotchas | `Not for X: use Y` |
|---|---|---|---|
| `Table` | `Root`, `ScrollContainer`, `Content`, `Header`, `Column`, `ColumnResizer`, `Body`, `Row`, `Cell`, `Footer`, `Collection`, `LoadMore`, `LoadMoreContent`, `ResizableContainer`, `SortableColumnHeader` | Root CSS class is **`.table-root`** (NOT `.table`, avoids Tailwind collision). `variant`: `'primary'\|'secondary'`. `Content`: `aria-label`, `selectionMode` (`'none'\|'single'\|'multiple'`), `selectedKeys`, `sortDescriptor`, `onSortChange`. `Column`: `allowsSorting`, `isRowHeader`, `defaultWidth`, `minWidth`. Use `Table.SortableColumnHeader` inside `Column` render prop. Supports expandable rows (`treeColumn`, v3.0.3) and `<Virtualizer>` + `TableLayout` (RC-1). 24px column resizer hit area (v3.2.8). Add `tabular-nums` on numeric cells. | Not for single-entity key/value pairs: use `<dl>`. |
| `Card` | `Card.Root`, `Card.Header`, `Card.Title`, `Card.Description`, `Card.Content`, `Card.Footer` | `variant`: `'default'\|'secondary'\|'tertiary'\|'transparent'`. `secondary`/`tertiary` drop `--surface-shadow` (v3.2.9). Default `border-radius: min(32px, var(--radius-3xl))` (`24px`). Supports `render` polymorphic prop (v3.0.3). | Not for `Card > Card` nesting: flatten with spacing, `Separator`, or `<dl>`. |
| `Surface` | `Surface.Root` | Elevation/surface context provider for nested controls (`variant`: `'default'\|'secondary'\|'tertiary'\|'transparent'`). | Not for full semantic cards with header/footer: use `Card`. |
| `Header` | `Header.Root` | Section header primitive (e.g. inside collection/listbox sections). | Not for page `<header>` / navbar landmarks: use native HTML. |
| `EmptyState` | `EmptyState.Root` | Styled empty-state container for `renderEmptyState` in `Table.Body`, `TagGroup.List`, etc. | — |
| `Separator` | `Separator.Root` | Renamed from v2 `Divider`. In RAC 1.23 (v3.2.9), adds `role="separator"` only when custom `render` replaces `<hr>`. | Not for spacing alone: use `gap-*` / margins. |
| `Toolbar` | `Toolbar.Root` | Interactive control strip with arrow-key navigation (built on RAC `Toolbar`). | Not for site nav links: use `<nav>`. |
| `ScrollShadow` | `ScrollShadow.Root` | Scroll-driven edge fades (`useScrollShadow` hook exported). Stale fade fixed in v3.2.8. | — |
| `Avatar` | `Avatar.Root`, `Avatar.Image`, `Avatar.Fallback` | v3.2.9 rewrote in-house (dropped `@radix-ui/react-avatar`), keeping `asChild`, `delayMs`, `onLoadingStatusChange`. | Not for decorative icons: use inline SVG. |
| `AvatarGroup` | `AvatarGroup.Root`, `AvatarGroup.Count` | Returned in v3.2.6 for stacked/grid avatars with overflow count. | — |
| `Badge` | `Badge.Root`, `Badge.Anchor`, `Badge.Label` | Positioned counter/dot overlay. `color` (`'default'\|'accent'\|'success'\|'warning'\|'danger'`), `variant` (`'primary'\|'secondary'\|'soft'`), `size` (`'sm'\|'md'\|'lg'`), `placement` (`'top-right'\|'top-left'\|'bottom-right'\|'bottom-left'`). Add `sr-only` context for counts and `tabular-nums`. | Not for standalone pills: use `Chip`. |
| `Chip` | `Chip.Root`, `Chip.Label` | `color` (same 5), `variant`: `'primary'\|'secondary'\|'tertiary'\|'soft'` (`'secondary'`), `size` (`'sm'\|'md'\|'lg'`). Plain text auto-wraps in `Chip.Label`; with icons, wrap text in `<Chip.Label>` manually. | Not for removable/clickable filters: use `TagGroup` or `<button>`. |
| `Kbd` | `Kbd.Root`, `Kbd.Abbr`, `Kbd.Content` | Keyboard shortcut caps. | Not for inline code: use `Typography.Code` or `<code>`. |
| `Skeleton` | `Skeleton.Root` | Loading placeholder (`--skeleton-animation`: `shimmer\|pulse\|none`). RTL sweep fixed v3.2.8. | Not for unknown-layout spinners: use `Spinner`. |
| `Spinner` | `Spinner.Root` | `inline-flex shrink-0`, honors `motion-reduce` (v3.2.0). | Not for known percentage progress: use `ProgressBar`. |
| `Typography` | `Typography.Root`, `Typography.Heading`, `Typography.Paragraph`, `Typography.Code`, `Typography.Prose` | Renamed from `Text` in v3.0.5 (fixes `tailwind-merge` collision with `text-*`). `type`: `'h1'..'h6'\|'body'\|'body-sm'\|'body-xs'\|'code'` (`'body'`), `align`, `color` (`'default'\|'muted'`), `weight`, `truncate`, `render`. **Bug `#7127`:** `render` must return matching tag (`<h1>` for `type="h1"`). | — |

### Exported Hooks & React Aria Re-Exports

- **Hooks (`@heroui/react`):** `useOverlayState` (replaces v2 `useDisclosure`), `useTheme`, `useListData`, `useMediaQuery`, `useIsHydrated`, `useMounted`, `useCssVariable`, `useMeasuredHeight`, `useSafeLayoutEffect`, `useIsomorphicLayoutEffect`.
- **RAC Utilities re-exported:** `Virtualizer`, `TableLayout`, `ListLayout`, `Collection`, `ListBoxLoadMoreItem`, `I18nProvider`, `RouterProvider`, `useFilter`, `useLocale`, `isRTL`, `getLocalizationScript`, `parseColor`, `Pressable`, `Focusable`, `OverlayTriggerStateContext`, `DisclosureStateContext`, plus types (`Key`, `Selection`, `SortDescriptor`, `ValidationResult`, `DateValue`, `DateRange`, `TimeValue`, `Color`, etc.).
- **Tailwind Variants:** `tv`, `cn`, `VariantProps` re-exported. **v3.2.8 breaking:** `tv` uses `createTV({ twMerge: false })`; if passing `twMergeConfig`, import `tv` from `tailwind-variants/config` or root throws `TypeError`.

---

## Tutorials

### Tutorial 1: Validated Form (Enabled Submit, Visible Labels, v3.2 Checkbox, `Select` + `ListBox`)

```tsx
"use client";

import type { Key } from "@heroui/react";
import { useState } from "react";
import {
  Alert, Button, Checkbox, Description, FieldError, Fieldset,
  Form, Input, Label, ListBox, NumberField, Select, TextField,
} from "@heroui/react";

const REGIONS = [
  { id: "eu-west", label: "EU West (Dublin)" },
  { id: "us-east", label: "US East (Virginia)" },
  { id: "ap-south", label: "AP South (Mumbai)" },
];

export function WorkspaceForm() {
  const [name, setName] = useState("");
  const [region, setRegion] = useState<Key | null>("eu-west");
  const [seats, setSeats] = useState<number | undefined>(5);
  const [accepted, setAccepted] = useState(false);
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [saved, setSaved] = useState(false);

  function handleSubmit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setSaved(false);
    // Keep Submit enabled so users discover every validation error in one pass
    const next: Record<string, string> = {};
    if (name.trim().length < 2) next.name = "Enter at least 2 characters.";
    if (!region) next.region = "Select a deployment region.";
    if (seats === undefined || seats < 1 || seats > 500) next.seats = "Enter 1 to 500 seats.";
    if (!accepted) next.terms = "Accept the data retention policy to continue.";
    setErrors(next);
    if (Object.keys(next).length > 0) return;
    setSaved(true);
  }

  function handleReset() {
    setName(""); setRegion("eu-west"); setSeats(5);
    setAccepted(false); setErrors({}); setSaved(false);
  }

  return (
    <Form
      className="flex w-full max-w-md flex-col gap-5 rounded-lg border border-border bg-surface p-6"
      validationBehavior="aria"
      validationErrors={errors}
      onSubmit={handleSubmit}
    >
      <Fieldset className="flex flex-col gap-4">
        <Fieldset.Legend className="text-base font-medium text-foreground">
          Workspace settings
        </Fieldset.Legend>

        <TextField fullWidth isRequired name="name" isInvalid={Boolean(errors.name)} value={name}
          onChange={(v) => { setName(v); if (errors.name) setErrors((p) => ({ ...p, name: "" })); }}>
          <Label>Workspace name</Label>
          <Input placeholder="acme-prod" />
          <Description>Lowercase letters, numbers, and hyphens.</Description>
          <FieldError>{errors.name}</FieldError>
        </TextField>

        {/* Select has NO Select.Item — compose ListBox + ListBox.Item inside Select.Popover */}
        <Select fullWidth isRequired name="region" placeholder="Choose region" isInvalid={Boolean(errors.region)}
          value={region} onChange={(v) => { setRegion(Array.isArray(v) ? v[0] ?? null : v); if (errors.region) setErrors((p) => ({ ...p, region: "" })); }}>
          <Label>Primary region</Label>
          <Select.Trigger><Select.Value /><Select.Indicator /></Select.Trigger>
          <Select.Popover>
            <ListBox>
              {REGIONS.map((r) => (
                <ListBox.Item key={r.id} id={r.id} textValue={r.label}>
                  {r.label}<ListBox.ItemIndicator />
                </ListBox.Item>
              ))}
            </ListBox>
          </Select.Popover>
          <FieldError>{errors.region}</FieldError>
        </Select>

        <NumberField fullWidth name="seats" minValue={1} maxValue={500} isInvalid={Boolean(errors.seats)} value={seats} onChange={setSeats}>
          <Label>Seat limit</Label>
          <NumberField.Group>
            <NumberField.DecrementButton />
            <NumberField.Input className="tabular-nums" />
            <NumberField.IncrementButton />
          </NumberField.Group>
          <FieldError>{errors.seats}</FieldError>
        </NumberField>

        {/* v3.2: Control inside Content, plain-text label (NO <Label>), Description/FieldError as siblings */}
        <Checkbox name="terms" isInvalid={Boolean(errors.terms)} isSelected={accepted}
          onChange={(c) => { setAccepted(c); if (errors.terms) setErrors((p) => ({ ...p, terms: "" })); }}>
          <Checkbox.Content>
            <Checkbox.Control><Checkbox.Indicator /></Checkbox.Control>
            Accept 90-day audit log retention
          </Checkbox.Content>
          <Description>Applies to all members in this workspace.</Description>
          <FieldError>{errors.terms}</FieldError>
        </Checkbox>

        <Fieldset.Actions className="flex items-center justify-end gap-2 pt-2">
          <Button type="button" variant="tertiary" onPress={handleReset}>Reset</Button>
          <Button type="submit" variant="primary">Save workspace</Button>
        </Fieldset.Actions>
      </Fieldset>

      {saved && (
        <Alert status="success">
          <Alert.Indicator />
          <Alert.Content>
            <Alert.Title>Workspace saved</Alert.Title>
            <Alert.Description className="tabular-nums">{seats} seats in {String(region)}.</Alert.Description>
          </Alert.Content>
        </Alert>
      )}
    </Form>
  );
}
```

### Tutorial 2: Modal (Inline Error, No Toast Inside) + AlertDialog + Drawer Overlay Flow

```tsx
"use client";

import { useState } from "react";
import {
  Alert, AlertDialog, Button, Drawer, Form, Input, Label,
  Modal, TextField, useOverlayState,
} from "@heroui/react";

export function ProjectOverlays({ projectName, onDelete }: { projectName: string; onDelete: () => void }) {
  const renameState = useOverlayState();
  const [title, setTitle] = useState(projectName);
  const [modalError, setModalError] = useState<string | null>(null);
  const [drawerOpen, setDrawerOpen] = useState(false);

  function saveRename(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    if (title.trim().length < 3) {
      // Inline Alert inside Modal.Body — never fire a corner toast inside a modal
      setModalError("Project name must be at least 3 characters.");
      return;
    }
    setModalError(null);
    renameState.close();
  }

  return (
    <div className="flex flex-wrap items-center gap-2">
      {/* 1. Modal with trigger child + controlled useOverlayState */}
      <Modal state={renameState}>
        <Button variant="secondary">Rename</Button>
        <Modal.Backdrop>
          <Modal.Container scroll="inside" size="sm">
            <Modal.Dialog>
              <Modal.CloseTrigger />
              <Modal.Header><Modal.Heading>Rename project</Modal.Heading></Modal.Header>
              <Form onSubmit={saveRename}>
                <Modal.Body className="flex flex-col gap-3">
                  {modalError && (
                    <Alert role="alert" status="danger">
                      <Alert.Indicator />
                      <Alert.Content><Alert.Description>{modalError}</Alert.Description></Alert.Content>
                    </Alert>
                  )}
                  <TextField fullWidth isRequired value={title} onChange={setTitle}>
                    <Label>Project name</Label>
                    <Input autoFocus />
                  </TextField>
                </Modal.Body>
                <Modal.Footer>
                  <Button slot="close" type="button" variant="tertiary">Cancel</Button>
                  <Button type="submit" variant="primary">Save name</Button>
                </Modal.Footer>
              </Form>
            </Modal.Dialog>
          </Modal.Container>
        </Modal.Backdrop>
      </Modal>

      {/* 2. External trigger: avoid <Drawer state={...}> without trigger child (bug #6356) */}
      <Button variant="outline" onPress={() => setDrawerOpen(true)}>Audit log</Button>
      <Drawer.Backdrop isOpen={drawerOpen} onOpenChange={setDrawerOpen}>
        <Drawer.Content placement="right">
          <Drawer.Dialog aria-label="Project audit log">
            <Drawer.CloseTrigger />
            <Drawer.Header><Drawer.Heading>Audit log</Drawer.Heading></Drawer.Header>
            <Drawer.Body>
              {/* Drawer.Body scrolls natively and excludes drag-to-dismiss */}
              <p className="text-sm text-muted">No recent permission changes.</p>
            </Drawer.Body>
            <Drawer.Footer>
              <Button slot="close" variant="secondary">Close</Button>
            </Drawer.Footer>
          </Drawer.Dialog>
        </Drawer.Content>
      </Drawer.Backdrop>

      {/* 3. AlertDialog: isDismissable=false & isKeyboardDismissDisabled=true by default */}
      <AlertDialog>
        <Button variant="danger-soft">Delete</Button>
        <AlertDialog.Backdrop>
          <AlertDialog.Container>
            <AlertDialog.Dialog className="sm:max-w-[400px]">
              <AlertDialog.CloseTrigger />
              <AlertDialog.Header>
                <AlertDialog.Icon status="danger" />
                <AlertDialog.Heading>Delete {projectName}?</AlertDialog.Heading>
              </AlertDialog.Header>
              <AlertDialog.Body>
                <p>All environments and logs for {projectName} will be deleted permanently.</p>
              </AlertDialog.Body>
              <AlertDialog.Footer>
                <Button slot="close" variant="tertiary">Cancel</Button>
                <Button slot="close" variant="danger" onPress={onDelete}>Delete project</Button>
              </AlertDialog.Footer>
            </AlertDialog.Dialog>
          </AlertDialog.Container>
        </AlertDialog.Backdrop>
      </AlertDialog>
    </div>
  );
}
```

### Tutorial 3: Sortable Data Table + Tabs + Root Toast Provider (Outside Modals)

```tsx
"use client";

import type { Key, SortDescriptor } from "@heroui/react";
import { useMemo, useState } from "react";
import { Button, Chip, Dropdown, EmptyState, Table, Tabs, Toast, toast } from "@heroui/react";

type ServiceRow = { id: string; name: string; status: "healthy" | "degraded"; latencyMs: number };

const INITIAL_ROWS: ServiceRow[] = [
  { id: "api", name: "API Gateway", status: "healthy", latencyMs: 42 },
  { id: "worker", name: "Queue Worker", status: "degraded", latencyMs: 318 },
];

export function ServicesView() {
  const [rows, setRows] = useState<ServiceRow[]>(INITIAL_ROWS);
  const [sort, setSort] = useState<SortDescriptor>({ column: "name", direction: "ascending" });

  const sorted = useMemo(() => [...rows].sort((a, b) => {
    const dir = sort.direction === "descending" ? -1 : 1;
    return sort.column === "latencyMs" ? (a.latencyMs - b.latencyMs) * dir : a.name.localeCompare(b.name) * dir;
  }), [rows, sort]);

  function archiveRow(id: Key) {
    const removed = rows.find((r) => r.id === String(id));
    if (!removed) return;
    setRows((prev) => prev.filter((r) => r.id !== removed.id));
    // Fired on page surface (outside any modal), with Undo actionProps
    toast.success(`${removed.name} archived`, {
      timeout: 5000,
      actionProps: { children: "Undo", onPress: () => setRows((prev) => [...prev, removed]) },
    });
  }

  return (
    <div className="flex flex-col gap-4">
      <Toast.Provider placement="bottom end" /> {/* Mount once at app root in production */}

      <Tabs defaultSelectedKey="services">
        <Tabs.ListContainer>
          <Tabs.List aria-label="Service views">
            <Tabs.Tab id="services">Services<Tabs.Indicator /></Tabs.Tab>
            <Tabs.Tab id="history">History<Tabs.Indicator /></Tabs.Tab>
          </Tabs.List>
        </Tabs.ListContainer>

        <Tabs.Panel className="pt-4" id="services">
          {/* Root class is .table-root (NOT .table) */}
          <Table>
            <Table.ScrollContainer>
              <Table.Content aria-label="Services" className="min-w-[520px]" sortDescriptor={sort} onSortChange={setSort}>
                <Table.Header>
                  <Table.Column id="name" allowsSorting isRowHeader>
                    {({ sortDirection }) => <Table.SortableColumnHeader sortDirection={sortDirection}>Service</Table.SortableColumnHeader>}
                  </Table.Column>
                  <Table.Column id="status">Status</Table.Column>
                  <Table.Column id="latencyMs" allowsSorting>
                    {({ sortDirection }) => <Table.SortableColumnHeader sortDirection={sortDirection}>P95 Latency</Table.SortableColumnHeader>}
                  </Table.Column>
                  <Table.Column id="actions">Actions</Table.Column>
                </Table.Header>

                <Table.Body items={sorted} renderEmptyState={() => (
                  <EmptyState className="py-8 text-center text-sm text-muted">No active services.</EmptyState>
                )}>
                  {(row) => (
                    <Table.Row id={row.id}>
                      <Table.Cell className="font-medium">{row.name}</Table.Cell>
                      <Table.Cell>
                        <Chip color={row.status === "healthy" ? "success" : "warning"} size="sm" variant="soft">
                          {row.status === "healthy" ? "Healthy" : "Degraded"}
                        </Chip>
                      </Table.Cell>
                      <Table.Cell className="tabular-nums">{row.latencyMs} ms</Table.Cell>
                      <Table.Cell>
                        <Dropdown>
                          <Button aria-label={`Actions for ${row.name}`} size="sm" variant="ghost">More</Button>
                          <Dropdown.Popover placement="bottom end">
                            <Dropdown.Menu onAction={(key) => key === "archive" && archiveRow(row.id)}>
                              <Dropdown.Item id="archive" textValue="Archive" variant="danger">Archive</Dropdown.Item>
                            </Dropdown.Menu>
                          </Dropdown.Popover>
                        </Dropdown>
                      </Table.Cell>
                    </Table.Row>
                  )}
                </Table.Body>
              </Table.Content>
            </Table.ScrollContainer>
          </Table>
        </Tabs.Panel>

        <Tabs.Panel className="pt-4" id="history">
          <p className="text-sm text-muted">No archived events recorded.</p>
        </Tabs.Panel>
      </Tabs>
    </div>
  );
}
```

---

## `WRONG -> RIGHT` Agent Mistakes

| `WRONG` | `RIGHT` | Why |
|---|---|---|
| `<Button onClick={fn}>Save</Button>` | `<Button onPress={fn}>Save</Button>` | RAC press events unify mouse/touch/keyboard (`Autocomplete.ClearButton` docs show `onClick` as an exception). |
| `tailwind.config.js` with `heroui()` plugin / Tailwind v3 | Tailwind CSS v4 + `@import "@heroui/styles";` | v3 is pure CSS-first; Tailwind v3 fails. |
| `@import "@heroui/styles";` before `@import "tailwindcss";` | `@import "tailwindcss";` **then** `@import "@heroui/styles";` | Cascade layers break if HeroUI loads first. |
| `<HeroUIProvider><App /></HeroUIProvider>` | Render `<App />` directly | Web v3 has **no** provider (`heroui-native` still uses `<HeroUINativeProvider>`). |
| `<Card title="X" description="Y" />` | `<Card><Card.Header><Card.Title>X</Card.Title><Card.Description>Y</Card.Description></Card.Header></Card>` | Flat v2 props replaced by compound parts. |
| `classNames={{ base: "...", trigger: "..." }}` | `className="..."` on each subcomponent | `classNames` object prop was removed in v3. |
| `<Select.Item id="a">A</Select.Item>` | `<Select.Popover><ListBox><ListBox.Item id="a" textValue="A">A</ListBox.Item></ListBox></Select.Popover>` | `Select` has no `.Item`; it composes `ListBox`. |
| `<Checkbox><Checkbox.Control /><Checkbox.Content><Label>Hi</Label></Checkbox.Content></Checkbox>` | `<Checkbox><Checkbox.Content><Checkbox.Control /><Checkbox.Indicator />Hi</Checkbox.Content><Description /></Checkbox>` | v3.2 breaking toggle change: `X.Content` renders `<label>`, so nesting `<Label>` creates invalid HTML. |
| `<ListBox.Item key={x.id}><Icon />{x.name}</ListBox.Item>` | `<ListBox.Item key={x.id} id={x.id} textValue={x.name}><Icon />{x.name}</ListBox.Item>` | React `key` != RAC `id`; non-text children need `textValue` for typeahead/a11y. |
| `import { Text } from "@heroui/react"` | `import { Typography } from "@heroui/react"` | `Text` renamed in v3.0.5 due to `tailwind-merge` colliding with `text-*`. |
| `import { motion } from "framer-motion"` | Built-in CSS transitions + `motion-reduce` | `framer-motion` removed in v3. |
| `<Drawer state={state}><Drawer.Backdrop>...</Drawer.Backdrop></Drawer>` | Keep `<Button>` trigger inside `<Drawer>` OR render standalone `<Drawer.Backdrop isOpen={open} onOpenChange={setOpen}>` | Bug `#6356`: `DrawerRoot` wraps RAC `DialogTrigger`, which treats child #1 as trigger. |
| `<Typography type="h1" render={(p) => <div {...p} />} />` | Return matching `<h1>` (or `<Link>` returning `<a>`) | Bug `#7127`: mismatched tags trigger RAC warnings and drop semantics. |
| `tv({ ... }, { twMergeConfig })` from `@heroui/react` | `import { tv } from "tailwind-variants/config"` | v3.2.8 upgraded to `tailwind-variants@4` (`createTV({ twMerge: false })`); root throws `TypeError`. |
| `toast.danger("Invalid")` inside an open `Modal` | Inline `<Alert status="danger">` inside `Modal.Body` | Corner toasts fight modal focus/backdrop and violate `logical` modal rules. |
| `<Button type="submit" isDisabled={!isValid}>` | Enabled `<Button type="submit">` + inline `FieldError` | Disabled Submit hides why the form cannot proceed. |
| Keep `--field-border-width: 0px` | Set `--field-border-width: 1px` + >=3:1 `--field-border` | Stock fields rely on 4% alpha shadow, failing WCAG SC 1.4.11. |
| `npm i @heroui/native` | `npm i heroui-native` (+ Uniwind `>=1.13.0`) | Official npm package name is unscoped `heroui-native`. |
| `bg-primary`, `bg-content1`, `bg-gray-100` | `bg-accent`, `bg-surface`, `bg-overlay`, `bg-fill` | v2 `primary`/`content1-4` and raw `gray-*` break theming. |
| `useDisclosure()` / `<Divider />` / `<Listbox />` / `<Progress />` / `<CircularProgress />` / `<NumberInput />` | `useOverlayState()` / `<Separator />` / `<ListBox />` / `<ProgressBar />` / `<ProgressCircle />` / `<NumberField />` | v2 hooks and component names removed/renamed in v3. |
| `asChild` prop on random components | Compound composition or `render` prop | `asChild` removed in beta.3 (`Avatar` kept `asChild` in v3.2.9 rewrite). |
| `<DatePicker>` inside `overflow-hidden` `Modal` without checking popover | Test popover width & portal escaping (`#6605`) | Calendar popover can clip horizontally inside constrained ancestors. |

---

## Known Issues & Verification Checklist (Late 2026)

- **`#7126` (Dec 22, 2026, open at fetch):** `SearchField.SearchIcon` with a custom SVG child caused an SSR hydration mismatch and rendered the default magnifier in server-rendered demos.
- **`#7127` (Dec 22, 2026, v3.2.9):** Several docs `render` prop examples return mismatched DOM tags, triggering RAC warnings and losing link/heading semantics — always return the matching native element.
- **`#6356` (v3.2.9 source confirmed):** `DrawerRoot` still wraps RAC `DialogTrigger`; externally controlled drawers need either a trigger child or standalone `Drawer.Backdrop`.
- **`#6605` (Jun 2026):** `DatePicker.Popover` reported horizontally clipped inside `overflow-hidden` containers / modals (check after v3.2.0 `min-w-(--trigger-width)` fix).
- **`#6104` (Jan 2026, beta.3):** Historical `Tabs` `aria-controls` / nested-interactive axe-core violations — run `axe-core` against installed `v3.2.x` builds.

---

## Source URL Index

**Fetched directly (`fetch_page_content`):**
- Indexes & themes: `https://heroui.com/llms.txt` · `https://heroui.com/react/llms.txt` · `https://heroui.com/react/DESIGN.md` · `https://heroui.com/native/llms.txt` · `https://heroui.com/en/docs/native/getting-started` · `https://heroui.com/en/docs/react/components` · `https://heroui.com/en/docs/react/migration` · `https://heroui.com/docs/react/getting-started/theming.mdx`
- Releases: `https://heroui.com/en/docs/react/releases` · `.../v3-0-3` · `.../v3-0-5` · `.../v3-2-0` · `.../v3-2-8` · `.../v3-2-9`
- Component `.mdx` (30 fetched): `accordion`, `alert`, `alert-dialog`, `autocomplete`, `badge`, `button`, `checkbox`, `chip`, `combo-box`, `drawer`, `dropdown`, `fieldset`, `form`, `link`, `list-box`, `modal`, `number-field`, `pagination`, `popover`, `radio-group`, `select`, `sheet`, `switch`, `table`, `tabs`, `tag-group`, `text-field`, `toast`, `tooltip`, `typography` under `https://heroui.com/docs/react/components/<slug>.mdx` *(note: `empty-state.mdx` and `textfield.mdx` returned 404)*
- Repo source (`https://raw.githubusercontent.com/heroui-inc/heroui/v3/...`): `packages/react/package.json` · `packages/styles/package.json` · `packages/styles/themes/default/variables.css` · `packages/styles/themes/shared/theme.css` · `packages/styles/components/card.css` · `packages/styles/components/input.css` · `packages/react/src/index.ts` · `packages/react/src/hooks/index.ts` · `packages/react/src/components/index.ts` · `packages/react/src/components/rac/index.ts` · `packages/react/src/components/drawer/drawer.tsx` · all 84 `packages/react/src/components/<name>/index.ts` files

**Verified via search snippets (`search_web_pages`):**
- `https://raw.githubusercontent.com/heroui-inc/heroui/v3/skills/heroui-react/SKILL.md` (also fetched directly) · `https://raw.githubusercontent.com/heroui-inc/heroui/v3/skills/heroui-native/SKILL.md`
- `https://heroui.com/en/docs/react/migration/styling` · `https://heroui.com/en/docs/react/migration/drawer` · `https://heroui.com/en/docs/react/releases/v3-0-0` · `https://heroui.com/en/docs/native/releases/v1-0-11`
- GitHub issues: `https://github.com/heroui-inc/heroui/issues/6104` · `.../6356/linked_closing_reference` · `.../6605` · `.../7126` · `.../7127`
