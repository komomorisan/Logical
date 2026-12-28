# Microcopy & Noise Control (Eliminating AI Note-Text Bloat)

> *"If you find yourself having to explain how the user interface works, that's a sign something has gone wrong. Fix the interface so it does not need explaining."* — GOV.UK

*(Scope: rules below govern **English/Latin UI microcopy**. For long-form prose, engineering docs, formatting, and prose anti-AI-slop, use [writing-formatting-and-anti-slop.md](./writing-formatting-and-anti-slop.md). For non-English UI/prose — do not apply English casing, periods, or spacing blindly — use [multilingual-writing.md](./multilingual-writing.md).)* Service Manual

AI agents flood UIs with explanatory text for three structural reasons: (1) RLHF rewards "busy, thorough-looking" output, (2) training templates are full of marketing filler, and (3) **context leakage**—LLMs blur internal architecture notes into end-user copy. In real software, **every unnecessary word slows scanning and hides real warnings.**

---

## 1. The 3-Question Delete Test

Test every visible string (subtitle, paragraph, `.form-text`, `.alert-info`, card blurb, empty state, tooltip). Keep it **only** if at least one answer is **YES**:

1. **Task safety/completion:** Would a competent user enter wrong data or miss a constraint without it? *(format `YYYY-MM-DD`, irreversible consequence, min length)*
2. **Dynamic state/error:** Does it report actual runtime state, counts, or a concrete failure? *(`Sync paused: invalid token`, `3 unsaved changes`)*
3. **Essential identification:** Does it label an input, heading, column, or icon-only action? *(`Billing email`, `Export CSV`)*

If all three are **NO** → **delete the DOM node entirely.** Do not rewrite it shorter.

---

## 2. Authoritative Content Rules (GOV.UK + Apple HIG + Polaris + Atlassian + Mailchimp)

- **Start with less; aim to be boring and clear** — clarity always beats cleverness or personality (Mailchimp / Apple).
- **Buttons start with action verbs** (no `-ing` gerunds): `Create token`, `Delete project` — never `Creating token` or `Click here to submit`.
- **Navigation names places**, not actions (`Invoices`, `Team`, `Billing`).
- **One word per concept** across every screen (don't call it `account` on one screen and `profile` on the next).
- **Sentence case everywhere** (except proper nouns). Headings and input labels take **no trailing period**; full sentences do.
- **No unnecessary `"now"`** (`Apply`, not `Apply now` unless contrasting with `Apply later`).
- **No `"sorry"` in validation errors** — reserve `"sorry"` for genuine outages/technical failures. No humor in errors.
- **No `"please"`, `"please note"`, or `"thank you"`** on routine UI (`Application complete`, not `Thank you for your application!`).
- **Never rely on color, shape, or location alone** (`"click the green button"`, `"menu on the left"`, `"box below"`).
- **Put the important words first** (`Wrong password`, not `You have entered the wrong password`; `Total cost`, not `This is the total cost`).
- **Keep line length readable:** `65ch–75ch` max width for prose; `1.5–1.7` body line height; left-aligned (avoid justified text).
- **No context leakage:** never print implementation trivia (`"Stored via PostgreSQL JSONB"`, `"Rendered server-side via HTMX"`) in end-user UI copy.
- **Plain readability:** aim low (UK Home Office UCD: reading age ~9; W3C COGA: `<50`-word paragraphs, active voice, no double negatives/idioms — see [ux-principles-and-flows.md](./ux-principles-and-flows.md) §7).

---

## 3. Hard Copy Budgets

| UI Slot | Max Budget | Rule |
|---|---|---|
| **Page title (`<h1>`)** | 1–4 words | Single `<h1>` per page describing what it does. |
| **Subtitle under heading** | **0 words (default)** | Only add for dynamic metadata (`acme-prod · Synced 4m ago`). |
| **Card description** | **0–1 short line** | Never repeat title or describe how cards work. |
| **Button label** | 1–3 words | Specific verb + object (`Delete project`, not `OK`). |
| **Form `<label>`** | 1–4 words | Clear enough to omit hint text. |
| **Inline hint (`.form-text`)** | **0 (default)** or ≤ 10–12 words | Format/constraint/where-to-find only. |
| **Alert / Banner (`.alert`)** | 1 short sentence (+ action) | System state or risk only. Max 1 per view context. |
| **Toast / Snackbar** | 2–6 words (+ `Undo`) | `Changes saved` — not `Your changes have been saved successfully!` |
| **Tooltip** | 1–6 words | Icon name or acronym only. Never required info. |
| **Empty state** | Short title + 1 CTA *(+1 orientation line for novice first-run)* | Expert CRUD: `No webhooks yet` + `[Add webhook]`. First-run: 1 short line + fastest start ([ux-principles-and-flows.md](./ux-principles-and-flows.md) §3). |

---

## 4. Banned AI Filler & Visual Slop Phrases

- `Manage your <X> here.`
- `Use this section / page / form to…`
- `Here you can view, edit, and manage…`
- `Configure your <X> preferences below.`
- `Click the button below to…` / `click here`
- `Note: …` / `Tip: …` / `Pro tip: …` / `Remember: …` / `Please note that…`
- `Changes will take effect after clicking Save.`
- `Easily track, organize, and streamline…`
- `Get started by clicking the button below!`
- `You have entered the wrong…` (use `Wrong…`)
- `click the green/red/blue button` / `menu on the left/right`
- `NEW` / `PRO` / `AI` / `BETA` / pulsing `● LIVE` badge spam on every row or title
- Emoji prefixes on every heading (`🚀 Getting Started`, `⚙️ Settings`)
- Monospace eyebrow labels stacked above every heading

*Empirical UI-slop calibration (`design-bench`, Dec 2026: 300 AI vs. 132 Tranco vs. 123 Awwwards SOTD):* high-signal reflexive tells are **tracked ALL-CAPS eyebrows (OR `25.2`)**, **eyebrow pills above H1 (OR `14.2`)**, **colored glows/halos (OR `8.6`)**, **serif-italic word in sans hero (OR `7.9`)**, and **icon card grids (OR `6.7`)**. Folk-lore bans fail: purple accent is not significant (OR `2.4`, CI `1.0–6.2`) and glassmorphism is **higher on SOTD (`15.4%`) than AI (`5.0%`)** — target unchosen defaults and contrast/perf flaws, not intentional brand choices.

---

## 5. Lowest-Noise Placement Ladder

When info **passes** the Delete Test, place it in the quietest effective slot:

1. **Redesign the label or control** — `"Timeout (seconds)"` or `.input-group` suffix `s`.
2. **Inline hint (`.form-text`)** — single terse phrase for formats/constraints.
3. **Progressive disclosure** — `.collapse` / conditional field for subset-only rules.
4. **Tooltip** — non-essential shorthand/icon label only (never touch-critical).
5. **Inline Alert (`.alert`)** — genuine system status, outage, quota, or risk.

---

## 6. Before / After Rewrites

### A — Settings Header
- **AI bloat:** `Notification Settings — Manage how and when you receive notifications. Note: Changes apply after clicking Save.` + `[i] Tip: Turn on email alerts so you never miss updates!`
- **Logical UI:** `Notifications` *(switches apply immediately—no Save button, no subtitle, no info alert).*

### B — Form Field
- **AI bloat:** `API Webhook URL — Enter the HTTPS endpoint where you would like our system to deliver webhook event payloads. Make sure your endpoint returns a 2xx status code within 5 seconds.`
- **Logical UI:** `Webhook URL` / `[https://...]` / `HTTPS; must return 2xx within 5s.`

### C — Empty Table State
- **AI bloat:** `No API Keys Found — You haven't created any API keys yet! API keys allow external apps to securely authenticate... Click the button below to generate your first key!` `[+ Generate Your First API Key]`
- **Logical UI:** `No API keys` + `[Create API key]`

### D — Destructive Modal
- **AI bloat:** `Confirm Deletion — Please be aware that deleting this project is permanent. Are you sure you want to proceed?` `[Cancel]` `[OK]`
- **Logical UI:** `Delete acme-web?` / `Removes 14 deployments and env vars permanently.` `[Cancel]` `[Delete project]`

### E — Validation Error
- **AI bloat:** `Sorry! You have entered an invalid email address. Please check your input and try again.`
- **Logical UI:** `Enter an email address in the format name@example.com.`

---

## 7. Anti-Box-Soup & Calm Whitespace

Never fill whitespace with notes or extra card borders:
- **Gestalt proximity:** space inside a group (e.g., 8px label→input) **must** be smaller than space between groups (16px field→field, 32–48px section→section).
- **Hairlines, not boxes:** separate rows with one light divider instead of a card per row.
- **One surface cue:** border *or* shadow *or* tinted background—not all three.
- **Shadows only on floating layers:** dropdown, popover, dialog, toast.
- Constrain readable form/settings width (`max-width` / `.col-lg-6`).

---

## Connected UI Context
- **Full visual + copy de-slop pass:** [ui-unslop-workflow.md](./ui-unslop-workflow.md) · [design-md-contract.md](./design-md-contract.md) (Voice & Content Strategy).
- **Kit-specific copy/label traps & components:** [open-source-ui-kits.md](./open-source-ui-kits.md) → **1 matching** `ui-kits/*.md` manual · [component-catalog.md](./component-catalog.md).
- **Long-form prose & non-English scripts:** [writing-formatting-and-anti-slop.md](./writing-formatting-and-anti-slop.md) · [multilingual-writing.md](./multilingual-writing.md) · [ux-principles-and-flows.md](./ux-principles-and-flows.md).
- **Zero-finding stop:** [convergence-protocol.md](./convergence-protocol.md).
