---
name: Replace-With-Product-Name
description: Starter DESIGN.md template for logical — swap every color, font, and rationale for the real product before building screens. All component contrast pairs below are verified >= 4.5:1 AA; decorative hairlines are separated from >= 3:1 control borders (SC 1.4.11).
version: "alpha"
colors:
  canvas: "#FFFFFF"
  surface: "#F6F7F8"
  text-primary: "#14171A"
  text-secondary: "#4A525A"
  text-muted: "#5E6770"
  primary: "#1D4E89"
  primary-hover: "#163B68"
  on-primary: "#FFFFFF"
  danger: "#B42318"
  border-control: "#6B7680"
  border-hairline: "#D6DBE0"
typography:
  heading-lg:
    fontFamily: "Public Sans, system-ui, sans-serif"
    fontSize: "2rem"
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  body-md:
    fontFamily: "Public Sans, system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.5
  ui-sm:
    fontFamily: "Public Sans, system-ui, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 500
    lineHeight: 1.4
  mono-meta:
    fontFamily: "IBM Plex Mono, ui-monospace, monospace"
    fontSize: "0.8125rem"
    fontWeight: 400
    lineHeight: 1.4
rounded:
  sm: "4px"
  md: "8px"
  lg: "12px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "32px"
motion:
  press:
    duration: "100ms"
    timingFunction: "cubic-bezier(0.2, 0, 0.38, 0.9)"
  overlay:
    duration: "200ms"
    timingFunction: "cubic-bezier(0.2, 0, 0, 1)"
components:
  page-shell:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.text-primary}"
    typography: "{typography.body-md}"
  surface-panel:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-secondary}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  heading-display:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.text-primary}"
    typography: "{typography.heading-lg}"
  meta-label:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-muted}"
    typography: "{typography.mono-meta}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.ui-sm}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm}"
    height: "40px"
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
    textColor: "{colors.on-primary}"
  input-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.text-primary}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm}"
    height: "40px"
  alert-danger:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.danger}"
    typography: "{typography.ui-sm}"
  divider-control:
    backgroundColor: "{colors.border-control}"
    textColor: "{colors.canvas}"
    height: "1px"
  divider-hairline:
    backgroundColor: "{colors.border-hairline}"
    textColor: "{colors.text-primary}"
    height: "1px"
---

## Overview

Replace with 2 concrete sentences: what this product does, who uses it, and its physical/material reference world. Do not use empty words (`clean`, `modern`, `sleek`, `minimal`, `premium`).

## Colors

Replace the starter hex values with your real palette (avoid unitless `hsl()` or percentage `oklch()` chroma due to the Google `design.md` v0.4.0 parser bug `#192`). Keep **one** accent for primary action/selection; keep app surfaces neutral.

- **Control borders (SC 1.4.11):** interactive inputs, toggles, and focus outlines use `{colors.border-control}` (`>= 3:1` against `{colors.canvas}`), never decorative `{colors.border-hairline}`.
- **Dark mode (separate mapping, never `invert()`):** define raised surfaces (`#121417` -> `#1B1F24`), primary text `#E9EDF0` (`15.67:1`), muted `#9AA5B1` (`6.62:1` on raised), primary `#8AB4F8` w/ `#121417` text (`8.76:1`). Verify muted text against the **lightest** raised surface.

## Typography

Swap `Public Sans` / `IBM Plex Mono` for the product's chosen pair (max 2 families; always include fallbacks). Sentence case everywhere; `font-variant-numeric: tabular-nums` on every metric, table column, price, and timer.

## Layout & Spacing

4px base grid (`xs` 4px, `sm` 8px, `md` 16px, `lg` 24px, `xl` 32px). Gestalt rule: internal group gap < external section gap. Reading prose capped at `65ch–75ch`; test `1440px`, `390px`, and `320px` reflow.

## Elevation & Depth

Flat by default. Depth comes from surface step (`canvas` vs `surface`) and hairline borders (`border-hairline`). Reserve neutral shadows solely for floating overlays (dropdown, popover, dialog, toast).

## Shapes

Nested radius math: `R_inner = max(4px, R_outer - padding)` (`sm` 4px inputs, `md` 8px controls, `lg` 12px panels). Do not pill-round everything.

## Motion & Micro-interactions

Wrap non-essential motion in `@media (prefers-reduced-motion: no-preference)`. Animate `transform` and `opacity` only (`press` `100ms`, `overlay` `200ms`; note `css-tailwind` export drops `motion:`).

## Voice & Content Strategy

Sentence case, action verbs on buttons, zero exclamation marks, zero `"Note:"`/`"Tip:"` filler, zero invented testimonials/logos/stats.

## Components

Only the 8 schema-valid sub-tokens appear in YAML above; borders (`1px solid {colors.border-control}` on inputs, `1px solid {colors.border-hairline}` on panels), `:focus-visible` outlines (`2px solid {colors.primary}`, `2px` offset), and hover/disabled states live in component CSS.

## Do's and Don'ts

- **Do:** use native HTML/kit primitives, visible `<label>`s, enabled Submit buttons with inline errors, and real product content.
- **Don't:** ship untouched framework defaults, mix hue gradients/glows onto chrome, nest `.card > .card`, use emojis as nav icons, or leave `ALL CAPS` eyebrow labels.
