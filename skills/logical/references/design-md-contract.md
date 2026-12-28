# `DESIGN.md` Contract (Adapted for Logical)

*Adapted from [google-labs-code/design.md](https://github.com/google-labs-code/design.md) (Apache License 2.0). Modified for `logical` with verified `@google/design.md` v0.4.0 parser/exporter caveats, WCAG 1.4.11 control-border separation, DTCG 2025.10 alignment, and strict honesty/exit-code rules.*

A `DESIGN.md` file locks a project's **exact design tokens (YAML)** alongside **why those values exist (Markdown prose)** so coding agents stop drifting back to stock framework palettes or invented styles across screens.

**Evidence (`dailydotdev/slop-bench`, Dec 2026 — 1,600 pages):** Google's `DESIGN.md` spec ranked **#1 on Claude Opus 5.6 (`4.8` vs `9.3` no-skill baseline)** and **#1 on GPT-6.2 Sol (`7.3` vs `19.0` baseline)**, with **0% invented claims** *(caveat: automated Design Slop Cop score on static pages, no human vote)*.

Starter template: [DESIGN.template.md](../resources/DESIGN.template.md). Pairs with [visual-design-systems.md](./visual-design-systems.md) (DTCG 2025.10, OKLCH, dark mode) and [open-source-ui-kits.md](./open-source-ui-kits.md) (overriding kit defaults).

---

## 1. When to Create `DESIGN.md` (`Not for X: use Y`)

- **New app, multi-screen product, or full UI redesign** → create root `DESIGN.md` **before** building page #1.
- **Single isolated bug fix or existing mature design system** → read existing tokens (`globals.css`, Sass vars, Tailwind `@theme`); do **not** invent a competing `DESIGN.md`.
- **Copying a third-party brand spec (e.g., `awesome-design-md`)** → treat it only as syntax inspiration; **never blindly copy brand logos, names, or failing contrast pairs** (an audit of 84 public specs found **0/84** passed `@google/design.md lint` cleanly — **201 WCAG contrast warnings**, e.g. white on `#828fff` = `2.87:1`, white on `#cc785c` = `3.28:1`!).

---

## 2. Schema Rules & Canonical Section Order

1. **YAML frontmatter** (normative values) + **Markdown body** (rationale & hard prohibitions).
2. Top-level token maps: `colors`, `typography`, `rounded`, `spacing`, `motion`, `components` (plus optional `version: "alpha"`, `name`, `description`, `omitted`).
3. **Reference syntax:** `"{colors.primary}"`, `"{rounded.sm}"`, `"{typography.body-md}"`. Never duplicate raw hex strings inside `components:` when a named token exists.
4. **Keep section order canonical** (omit unused sections; never reorder or duplicate headings — duplicates hard-error):
   `1. Overview` → `2. Colors` → `3. Typography` → `4. Layout & Spacing` → `5. Elevation & Depth` → `6. Shapes` → `7. Motion & Micro-interactions` → `8. Voice & Content Strategy` → `9. Components` → `10. Do's and Don'ts`.
5. **External component pointers:** link real files in inline code spans (e.g., `` `@components/button.html` ``). Keep pointers truthful — and **never wrap scoped npm names like `` `@google/design.md` `` in inline backticks inside prose**, because the linter treats any inline-code `@...` token as a missing file reference (`broken-ref`)!

---

## 3. Logical Constraints Over Raw `v0.4.0`

`@google/design.md` is still `alpha` — avoid these **verified `v0.4.0` pitfalls**:

| Pitfall / Issue | What Breaks | Logical Rule |
|---|---|---|
| **Color parser bug (`#192`)** | Unitless `hsl(220 60 25)`/`hwb()` and percentage `a`/`b`/chroma in `oklch(45% 30% 260)`/`oklab()`/`lab()`/`lch()` resolve to **wrong sRGB colors** in `lint` and `export`! | Use **hex (`#1D4E89`)**, `%` units in `hsl(220 60% 25%)`, or **numeric decimal chroma** in `oklch(0.45 0.12 260)`. Re-verify contrast externally if using non-hex. |
| **8 valid component sub-keys (`#176`)** | Keys like `border`, `borderColor`, `description` trigger `broken-ref` warnings on every recipe (709 warnings across 84 public specs). | Put **only** `backgroundColor`, `textColor`, `typography`, `rounded`, `padding`, `size`, `height`, `width` inside `components:`. Put border/focus/hover rules in Markdown prose (or CSS). |
| **Transparent hex `#00000000`** | Linter evaluates `#00000000` as solid `#000000` → false contrast failure. | Omit background or reference the parent surface token explicitly instead of `#00000000`. |
| **Export gaps (`v0.4.0`)** | **None** of the 5 exporters emit `components:`; `css-tailwind` drops `motion:` (v3 emits it); `dtcg` omits `lineHeight` dimensions (deliberate *"never guess px→multiplier"*). | Treat `export` as a **base token seed**, never the full stylesheet. Keep `motion:`, borders, focus rings, and component states in code/CSS. |
| **Orphaned tokens noise** | Declaring 30 unused palette shades floods `lint` with `orphaned-tokens` warnings (716 in 84 specs). | Define **only tokens actually used** by components or surfaces. |
| **Two-layer contrast honesty** | `DESIGN.md` linter checks only `4.5:1` text AA on `components:`. It does **not** check `3:1` input borders (SC 1.4.11), focus rings, or dark-mode raised surfaces! | Declare a separate `border-control` (`≥3:1`) vs decorative `border-hairline`, and **verify dark-mode raised surfaces** explicitly ([visual-design-systems.md](./visual-design-systems.md)). |
| **Windows `.md` collision** | `npx @google/design.md` can silently open the file association on PowerShell! | Use the dot-free alias: `npx -p @google/design.md designmd lint DESIGN.md`. |

---

## 4. Honesty & Verification Workflow (Deterministic Gate)

```bash
# Validate syntax, broken refs, section order, and AA text contrast (exit 0/1/2)
npx @google/design.md lint DESIGN.md

# Detect regressions after editing tokens
npx @google/design.md diff DESIGN.md DESIGN-v2.md

# Seed Tailwind v4 @theme or W3C DTCG 2025.10 JSON
npx @google/design.md export --format css-tailwind DESIGN.md > theme.css
npx @google/design.md export --format dtcg DESIGN.md > tokens.json
```

**Epistemic exit-code contract** (aligns with [convergence-protocol.md](./convergence-protocol.md) & [plan-fidelity-and-honesty.md](./plan-fidelity-and-honesty.md)):
- **`exit 0` with `0 warnings`** → tokens parse cleanly & component text AA passes *(still `UNVERIFIED` for `3:1` non-text contrast, dark-mode rendering, focus traps, and `390px`/`320px` overflow!)*.
- **`exit 0` with warnings** → inspect every warning; fix real contrast/missing-primary/typo hits. Never ignore `contrast-ratio` failures.
- **`exit 1`** → `BUG_FOUND` (`broken-ref`, duplicate keys/headings). Fix before writing UI.
- **`exit 2`** (missing/unreadable file or CLI unavailable) → **`BLOCKED`**, never `NO_BUGS_FOUND`.
- **Anti-shortcut:** `export` always returns `exit 0` even when `lint` fails — **always run `lint` separately**. Never alter `DESIGN.md` with invented brand stats, fake claims, or unapproved third-party fonts without fallback stacks.

## 5. Connected UI Context
- **Override the chosen kit's stock defaults:** [open-source-ui-kits.md](./open-source-ui-kits.md) → **1 matching** `ui-kits/*.md` manual (each manual ships de-defaulted tokens fixing stock SC 1.4.11/1.4.3 failures!).
- **Fix an existing sloppy UI:** [ui-unslop-workflow.md](./ui-unslop-workflow.md) (9 ordered passes, strict honesty gate).
- **Token theory, OKLCH, dark mode & Baseline:** [visual-design-systems.md](./visual-design-systems.md) · [modern-web-platform-and-perf.md](./modern-web-platform-and-perf.md).
- **Verify real contrast, focus & zero-finding convergence:** [accessibility-semantics.md](./accessibility-semantics.md) · [runtime-verification.md](./runtime-verification.md) · [convergence-protocol.md](./convergence-protocol.md).

## 6. Attribution & Notice
- Format specification, linting rules, and CLI workflow adapted from **`google-labs-code/design.md`** (`https://github.com/google-labs-code/design.md`), copyright Google Labs, licensed under **Apache License 2.0**.
- Changes made for `logical`: added `v0.4.0` parser/export defect warnings (`#176`, `#192`, `#00000000`), SC 1.4.11 control-border separation, `slop-bench` evidence & caveats, Windows `designmd` note, and `NO_BUGS_FOUND`/`BUG_FOUND`/`BLOCKED` exit-code gating.
