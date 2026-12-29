# Framework & Platform Mappings

Same logical UI intent, translated cleanly into each stack's native idioms and gotchas. **Always obey the target stack's primitive contracts — never fight them with raw `<div>`s or cross-framework habits.** For choosing across React, Vue, Svelte, CSS-only, and Web Component kits — plus exact install traps and how to de-default each kit so it doesn't look AI-generated — see [open-source-ui-kits.md](./open-source-ui-kits.md).

---

## Cross-Framework Component Equivalence

| Logical UI Intent | Bootstrap 5.3 | Go `templ` / `html/template` + HTMX | Tailwind v4 + shadcn/ui *(Base UI / Radix)* | Vue 3 *(Reka UI / Nuxt UI / shadcn-vue)* | Native Mobile *(iOS HIG / Material 3)* |
|---|---|---|---|---|---|
| **Action button** | `<button class="btn">` | `<button type="button">` + `hx-post` | `<Button>` (no built-in `isLoading`: compose `<Spinner>`) | `<Button>` / `<UButton>` | Button / Filled Button (`44pt` / `48dp` target) |
| **Navigation link** | `<a href>` | `<a href>` (+ `hx-boost` opt-in) | `<Link>` / `<a href>` | `<RouterLink>` / `<NuxtLink>` | Navigation link / list row |
| **Immediate toggle (2–5)** | `.btn-group` + `.btn-check` | Radio `.btn-group` + `hx-get` | `<ToggleGroup>` (never manual active `Button` loop) | `<ToggleGroup>` / `<SegmentedControl>` | Segmented Control (iOS) / Segmented Button (M3) |
| **Peer content panes** | `.nav-tabs` (`<button>`) | `<button role="tab">` or route links | `<Tabs>` (`TabsTrigger` inside `TabsList`) | `<Tabs>` (Reka `TabsRoot`) | Tab / Navigation rail (M3) |
| **Blocking confirm** | `.modal` (`aria-labelledby`) | `<dialog>` / `.modal` partial | `<AlertDialog>` (destructive) / `<Dialog>` | `<AlertDialog>` / `<Dialog>` | Alert (iOS) / Basic Dialog (M3) |
| **Context drawer/sheet** | `.offcanvas` | `.offcanvas` loaded via `hx-get` | `<Sheet>` (`SheetTitle` required, `sr-only` if hidden) | `<Sheet>` / `<Drawer>` / `<USlideover>` | Sheet / Action Sheet (iOS) / Bottom Sheet (M3) |
| **Anchored micro-overlay** | `.popover` / `.dropdown` | `<button>` + popover partial | `<Popover>` / `<DropdownMenu>` | `<Popover>` / `<DropdownMenu>` | Popover / Menu |
| **Searchable >15 picker** | `<input list>` / custom | Server-searched `hx-get` listbox | `<Command>` / Combobox (`CommandItem` in `CommandGroup`) | `<Combobox>` (Reka UI) | Searchable sheet / Exposed menu |
| **Form field wrapper** | `.mb-3` + `<label>` + `.form-text` | Reusable `Field()` partial (`label`+`input`+`error`) | `<FieldGroup>` + `<Field>` (`data-invalid`) | `<FormField>` / `<Field>` | Grouped list row / M3 Text Field |
| **Status / Count** | `.badge.text-bg-*` | `Badge()` partial (+ `.visually-hidden`) | `<Badge>` | `<Badge>` | Badge (dot/count) |
| **Command palette** | Custom modal + combobox | Modal + `hx-get` debounced search | `<CommandDialog>` | `<CommandPalette>` (Nuxt UI) | Search tab / Spotlight |
| **Transient feedback** | `.toast` (`role="status"`) | `hx-swap-oob` / `<hx-partial>` live region | `toast.add()` (Base UI) / `sonner` `toast()` (Radix) | `useToast()` / `vue-sonner` | Banner/Toast (iOS) / Snackbar (M3) |
| **Loading skeleton** | `.placeholder` | `hx-indicator` / skeleton swap | `<Skeleton>` | `<Skeleton>` | Shimmer placeholder |

---

## Go `html/template` + `templ` + HTMX Rules (Alex Edwards + htmx Docs)

- **Always `defer`** the HTMX script tag. Name every `html/template` block explicitly (`{{define "name"}}...{{end}}`) so partials compose cleanly without collisions.
- **HTTP 422 validation trap:** HTMX **ignores `4xx`/`5xx` bodies by default!** A `422` validation form silently fails to render unless you configure `responseHandling` (put `422` **before** `[45]..` — first match wins!) or return `200` with the error form fragment:
  ```html
  <meta name="htmx-config" content='{
    "includeIndicatorStyles": false,
    "historyCacheSize": 0,
    "historyRestoreAsHxRequest": false,
    "responseHandling": [
      {"code":"204", "swap": false},
      {"code":"422", "swap": true},
      {"code":"[45]..", "swap": true, "target": "body"},
      {"code":"...", "swap": true}
    ],
    "timeout": 5000
  }'>
  ```
- **Caching & redirects:** send **`Vary: HX-Request`** on endpoints returning partial *or* full pages. For full-page redirects from HTMX requests, send **`HX-Redirect: /url` with `204 No Content`** (not `3xx`); fall back to standard `http.Redirect` for non-HTMX requests (`r.Header.Get("HX-Request") == "true"`).
- **Multi-region updates:** prefer `<hx-partial hx-target="#id" hx-swap="...">` (htmx 4) or `hx-swap-oob="true"` for updating a badge counter/toast alongside the main fragment.
- **Security:** `html/template` and `templ` auto-escape by context — never bypass with `template.HTML` on untrusted user input. Include CSRF token automatically via `hx-headers` or a shared form helper partial.
- **Disable surprises:** consider `"disableInheritance": true` (explicit `hx-*` attributes avoid accidental propagation to child links/buttons).

---

## Tailwind v4 + shadcn/ui *(Base UI vs. Radix)* & Vue *(Reka UI)*

- **Base UI vs. Radix — NEVER mix APIs!**
  - Radix (`@radix-ui/react-*`): `<DialogTrigger asChild><Button /></DialogTrigger>`, `DialogOverlay` / `DialogContent`, `animate-in/out`.
  - Base UI (`@base-ui/react/*`, default in new shadcn): `<DialogTrigger render={<Button />} />` (add `nativeButton={false}` if rendered element isn't a `<button>`!), `Backdrop` / `Popup`, `data-starting-style` / `data-ending-style`.
- **shadcn/ui conventions:**
  - `className` is for **layout only** — never override component colors/type ad hoc.
  - **No manual `dark:` color overrides** — use semantic tokens (`bg-background`, `text-muted-foreground`).
  - **No `space-x-*` / `space-y-*`** — use `flex gap-*` (`flex flex-col gap-*`). Use `size-*` for square elements and `cn()` for conditionals.
  - **No manual `z-index`** on `Dialog` / `Sheet` / `Popover` — overlays manage their own stacking.
  - Always include a Title inside `Dialog`, `Sheet`, `Drawer` (`sr-only` if visually hidden) and `AvatarFallback` inside `Avatar`.
  - Put items inside their Group (`SelectItem` in `SelectGroup`, `CommandItem` in `CommandGroup`).
  - Use `AlertDialog` (not `Dialog`) for destructive confirmations; use `FieldSet` + `FieldLegend` for radio/checkbox groups.
- **Vue 3 ecosystem:** `Nuxt UI` and `shadcn-vue` both layer cleanly over **Reka UI** headless primitives — apply the exact same semantic/ARIA/composition contracts as Radix/Base UI.

---

## Native Mobile: Apple HIG vs. Material Design 3

Use the [Apple-native guide](./apple-native-development.md) and its HIG references for Apple platform decisions. The table is a cross-platform orientation aid; use the system control's sizing and behavior on your deployment targets.

| Dimension | Apple HIG (iOS) | Material Design 3 (Android) |
|---|---|---|
| **Primary nav (phone)** | Bottom Tab Bar (`49pt` + home indicator; floating glass in modern iOS) | Bottom Navigation Bar (`80dp`, pill active indicator, 3–5 items) |
| **Primary nav (tablet/wide)** | Sidebar | Navigation Rail (medium) → Drawer (expanded) |
| **Secondary / modal views** | Sheet (detents), Action Sheet, Alert | Bottom Sheet, Dialog, Snackbar |
| **Icons** | SF Symbols (line/fill active) | Material Symbols (fill active) |
| **Type / grid units** | `pt` (Dynamic Type), `8pt` grid (`4pt` fine) | `sp` (text) / `dp` (layout), `8dp` grid (`4dp` fine) |
| **Min touch target** | **`44 × 44 pt`** (default control size; 28pt floor only rare cases) | **`48 × 48 dp`** (~9mm physical) |

Check native hit regions in the target platform's own units. For web touch UI, use the [web accessibility checks](./accessibility-semantics.md); Safari form-field zoom is a browser concern.

---

## Connected UI Context
- **Deep per-library APIs, tutorials & de-default tokens:** [open-source-ui-kits.md](./open-source-ui-kits.md) → **1 matching** `ui-kits/*.md` manual.
- **De-slop, tokens, catalog & runtime checks:** [ui-unslop-workflow.md](./ui-unslop-workflow.md) · [design-md-contract.md](./design-md-contract.md) · [component-catalog.md](./component-catalog.md) · [accessibility-semantics.md](./accessibility-semantics.md) · [runtime-verification.md](./runtime-verification.md).
