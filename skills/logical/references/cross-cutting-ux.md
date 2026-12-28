# Cross-Cutting UX (i18n/RTL, Auth/MFA/RBAC, Error Pages, Print)

Often ignored until production breakage—bake these structural contracts in from the start.

---

## 1. Internationalization (i18n) & RTL

- **Set `lang` AND `dir` in HTML markup** (`<html lang="ar" dir="rtl">`), **never only in CSS** — so text reads correctly even without stylesheets. `lang` drives fonts, hyphenation, and screen readers; only `dir` sets direction.
- **Use CSS Logical Properties everywhere** (zero separate RTL stylesheets):

| Avoid (Physical) | Use (Logical) |
|---|---|
| `margin-left` / `margin-right` | `margin-inline-start` / `margin-inline-end` |
| `padding-left` / `padding-right` | `padding-inline-start` / `padding-inline-end` |
| `left` / `right` | `inset-inline-start` / `inset-inline-end` |
| `border-left` / `border-top-left-radius` | `border-inline-start` / `border-start-start-radius` |
| `text-align: left` / `right` | `text-align: start` / `end` |
| `width` / `height` (text boxes) | `inline-size` / `block-size` |

- **Bidirectional text isolation:** wrap embedded names, URLs, numbers, usernames, or user-generated strings inside **`<bdi>`** (or `dir="auto"` on inputs) to prevent Unicode bidi spillover.
- **Icon mirroring:** mirror *directional* icons representing reading/navigation flow (`back`, `forward`, `next`, `indent`, `reply`). **Do NOT mirror** symmetric icons, logos, checkmarks, clocks, media play/rewind controls, or hand-holding/writing icons.
- **Text expansion budget:** allow **+30–40%** width growth (German/French/Finnish expand sharply over English; Chinese/Japanese are shorter). Never lock button/nav/tab text inside fixed narrow pixel widths.
- **Never concatenate translated strings** (`"Delete " + count + " " + noun`). Use full ICU MessageFormat strings with plural/gender rules, and format numbers/dates/currencies exclusively with **`Intl.NumberFormat` / `Intl.DateTimeFormat`**.
- **Script typography & casing traps:** declare CSS **`text-autospace: normal`** for CJK–Latin gaps (browsers still default to `no-autospace`), remember WCAG 1.4.12 spacing overrides exempt scripts with connected/stacked glyphs, and use **locale-aware casing** (e.g., Turkish `İ`/`i`). Full 19-language guide: [multilingual-writing.md](./multilingual-writing.md).

---

## 2. Auth, Passkeys, MFA & RBAC Permissions

- **Sign-in ergonomics:**
  - Support password managers & passkeys natively: proper `<input autocomplete="username webauthn">` (conditional UI autofill!) and `autocomplete="current-password"` / `"new-password"` / `"one-time-code"`.
  - **Never block paste** in password or OTP fields! Provide a Show/Hide password toggle (`<button type="button">`).
  - **Prevent account enumeration:** return generic credential failure (`"Email or password is incorrect"`), never `"Email not found"`.
- **Passkeys & MFA (OWASP / FIDO):**
  - Offer **passkeys** or phishing-resistant MFA as default alongside a **second authenticator / recovery codes** (never leave email/SMS recovery silently bypassing a high-assurance MFA policy!).
  - Do not treat User Presence (`UP`) and User Verification (`UV`) as equivalent; require `UV` for sensitive policies.
  - Hold half-authenticated logins in a **pending-MFA state** with no full session/access token until the second factor passes.
  - Use a maintained server WebAuthn library — never hand-roll CBOR/COSE/attestation validation.
- **Step-up re-authentication (not global logout!):** require fresh factor proof immediately before the account-takeover chain: (1) password change, (2) email change, (3) 2FA/recovery removal, (4) payout/payment change. Re-auth **in place** (dialog/interstitial), return `401 {error: "reauth_required"}`, retry transparently, and **preserve unsaved form values**! Never use passkey `uiMode: 'immediate'` for re-auth (must restrict `allowCredentials` to the signed-in user).
- **RBAC permissions UI:**
  - **Hide** actions the user lacks permission to ever use (admin/security controls) — reduces clutter and avoids leaking existence.
  - **Disable with explanation** only when discoverability/upgrade intent matters (see `confused-pairs.md`).
  - On direct URL hit to a restricted resource, return `403` (or `404` deliberately if resource existence itself is sensitive!).

---

## 3. Error & Recovery Pages (401 / 403 / 404 / 500 / Offline / Timeout)

**ONS / GOV.UK rules:** no breadcrumbs, no exclamation marks or `"Oops!"`, no humor, no blame, no red warning walls of text, no raw jargon (`"bad request"` / bare `"500"`). **Summarize the problem plainly in the single `<h1>`.**

| State | Copy Direction | Recovery Action | Special Rule |
|---|---|---|---|
| **400 / 422 Validation** | Name failing field & how to fix | Focus first invalid field | Keep **every** other entered value |
| **401 / Session expired** | `"Sign in to continue"` | In-place re-auth or login with `returnTo` | Preserve unsaved drafts; reset idle timers on **local input** + warn `≥2 min` ahead ([ux-principles-and-flows.md](./ux-principles-and-flows.md) §4) |
| **403 Forbidden** | `"You do not have access to this page"` | Request access / contact owner / go home | **Never show Retry** (retrying won't fix permissions!); remap to 404 if existence is secret |
| **404 Not found** | `"Page not found"` (or `"deleted or moved"`) | Search / main links / Home | Clear escape paths |
| **500 Server error** | `"Problem on our end"` (+ `"your data is safe"` only if true) | Retry + Support link + **reference/request ID** | Log error; link status page if available |
| **Offline / Network** | `"You are offline"` | Auto-retry / Retry button / cached read-only with `"stale"` tag | Keep scroll & form input intact |
| **Timeout (ambiguous!)** | `"Couldn't confirm whether this completed"` | **Check status first** (never blind auto-retry non-idempotent writes!) | Distinguish **failed** from **unknown** |

---

## 4. Print Stylesheets (`@media print` / `@page`)

```css
@page { margin: 18mm 16mm 20mm 16mm; }

@media print {
  /* Hide interactive chrome */
  nav, aside, .sidebar, .navbar, .btn, .btn-group, .toast-container, .no-print, form.search {
    display: none !important;
  }
  /* Paper contrast & sizing */
  body { background: #fff !important; color: #000 !important; font-size: 11pt; line-height: 1.45; }
  /* Pagination safety */
  h1, h2, h3, h4 { break-after: avoid; page-break-after: avoid; }
  thead { display: table-header-group; }            /* Repeat headers on every page */
  tr, figure, pre, blockquote, .card { break-inside: avoid; page-break-inside: avoid; }
  /* Do NOT put break-inside: avoid on multi-page <table> itself! */
  p { orphans: 3; widows: 3; }
  /* Expose external link URLs on paper */
  a[href^="http"]::after { content: " (" attr(href) ")"; font-size: 9pt; color: #444; }
}
```

- Reset dark-mode backgrounds/colors to crisp **black on white** (`pt` font units).
- Apply `break-inside: avoid` to **`tr`**, never to a multi-page `<table>` (fighting pagination breaks output).
- Use `media="print"` on standalone print CSS files so they don't block initial screen paint.

---

## Connected UI Context
- **Kit RTL/i18n/auth-form implementations:** [open-source-ui-kits.md](./open-source-ui-kits.md) → **1 matching** `ui-kits/*.md` manual (`React Aria` 36 locales, `DaisyUI`, `Web Awesome`, `Basecoat`).
- **De-slop, multilingual prose & UX recovery:** [ui-unslop-workflow.md](./ui-unslop-workflow.md) · [multilingual-writing.md](./multilingual-writing.md) · [ux-principles-and-flows.md](./ux-principles-and-flows.md) · [accessibility-semantics.md](./accessibility-semantics.md) · [runtime-verification.md](./runtime-verification.md).
