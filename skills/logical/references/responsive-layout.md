# Responsive Layout Mechanics

Start **intrinsic**, add **viewport media queries** only where page structure breaks, and use **container queries** for reusable components that live in multiple slots.

---

## 1. Breakpoint Strategy & Intrinsic-First CSS

- **Content-driven, mobile-first (`min-width`),** never device-named (`iphone`, `ipad`). Common canonical tiers:
  - `~640px` (`40rem`) — Bootstrap `sm: 576px` / Tailwind `sm: 640px`
  - `~768px` (`48rem`) — Bootstrap & Tailwind `md: 768px`
  - `~1024px` (`64rem`) — Bootstrap `lg: 992px` / Tailwind `lg: 1024px`
  - `~1280px` (`80rem`) — Bootstrap `xl: 1200px` / Tailwind `xl: 1280px`
  - `~1536px` (`96rem`) — Bootstrap `xxl: 1400px` / Tailwind `2xl: 1536px`
- **Intrinsic Grid before media queries:**
  ```css
  .card-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(min(100%, 16rem), 1fr));
    gap: 1.5rem;
  }
  ```
  - `min(100%, 16rem)` prevents horizontal overflow on narrow `< 256px` containers.
  - **`auto-fit` vs `auto-fill`:** `auto-fit` collapses empty tracks so 1–2 lone items expand to fill the row; `auto-fill` keeps phantom tracks so items hold their natural column width.
- **Decision table:**
  - Single-axis flow/wrap → **Flexbox**
  - Two-dimensional rows & columns → **CSS Grid**
  - Fluid bounded size (font/padding) → **`clamp(min, pref, max)`**
  - Reusable component changes layout by slot width → **Container Query (`@container`)**
  - Whole page changes shell structure → **Media Query (`@media`)**

---

## 2. Container Queries (`@container`) & Gotchas

Use `@container` when a component renders in both a wide main area and a narrow sidebar/drawer/modal without knowing page width:

```css
.card-slot {
  container-type: inline-size;
  container-name: card;
}
@container card (min-width: 28rem) {
  .card { display: grid; grid-template-columns: 10rem 1fr; }
}
```

- **Units:** prefer logical `cqi`/`cqb` (RTL-safe) over physical `cqw`/`cqh`.
- **Gotcha 1:** a container query styles **descendants**, never the container element itself.
- **Gotcha 2:** prefer `container-type: inline-size`. Only use `container-type: size` when you give an explicit `block-size` — otherwise the container collapses to height `0`.
- **Gotcha 3:** name containers (`container-name`) whenever nesting query contexts to avoid colliding matches.
- **Rule:** if the component only scales slightly (not restructuring), use `clamp()` / intrinsic grid instead of a container query.

---

## 3. Mobile-First Navigation Transforms

| Pattern | Capacity | Pros | Cons / Not For |
|---|---|---|---|
| **Bottom Tab Bar** *(mobile apps / PWAs)* | **3–5** primary items | Persistent, thumb-friendly, high discoverability | Not for >5 items (targets shrink); pair `4 tabs + More` drawer if needed |
| **Priority+ (Visible + "More")** | 3–5 visible + overflow | Never hides top destinations (NN/g combo pattern!) | Slightly more JS to measure overflow |
| **Hamburger / Offcanvas Drawer** | Unlimited / deep tree | Keeps header compact on phones | Cuts discovery/engagement heavily when used as **sole** nav on desktop (**avoid on desktop!** NN/g) |
| **Sidebar / Navigation Rail** *(tablet/desktop)* | Many sections | Persistent hierarchy on wide screens | Collapse to drawer/offcanvas on compact widths |

*Rule:* On desktop, show top-level nav directly. On mobile with ≤ 4 links, show them; with > 4 links, keep the top 3–4 visible (`tab bar` or `priority+`) and put secondary/settings/account links in a drawer.

---

## 4. Responsive Data Tables (Decision Matrix)

| Table Profile | Best Mobile Pattern | Implementation / Trade-Off |
|---|---|---|
| **3–6+ comparable columns, SaaS/analytics/financial** | **Horizontal scroll + sticky first column** | `.table-responsive` wrapper + `position: sticky; inset-inline-start: 0` on identity col + **opaque background** (else scrolling cells bleed through!) + visible scroll-edge cue/shadow. Corner cell (`thead th:first-child`) gets higher `z-index`. |
| **2–3 core columns + secondary metadata** | **Column priority hiding + expandable row** | Keep ID/title + primary metric + status visible; reveal secondary fields in expandable row or detail offcanvas. |
| **Short, non-comparative operational records** | **Stacked card reflow (`td::before`)** | Loses column alignment, sorting headers, and bulk-select checkbox column—keep filters/actions accessible separately. |

*Important:* never let a wide `<table>` force horizontal scrolling on the **entire page**—contain scroll inside its own wrapper! Test sticky columns with zoom, keyboard focus, and RTL (`inset-inline-start`, not `left`).

---

## 5. WCAG 2.2 SC 1.4.10 Reflow (320px), Viewport Units & Safe Areas

- **Reflow mandate (Level AA):** vertical scrolling content must work at **`320 CSS px` wide** (equivalent to `1280px` at `400%` zoom) with **no 2D page scrolling** and no lost information/functionality. Horizontal-scroll content must work at **`256 CSS px` tall**.
  - *Exceptions (scoped only to that widget, never whole page):* data tables (inside scroll wrapper!), maps/diagrams, video, code diffs, games, persistent editor toolbars.
  - *Top 320px bugs:* fixed-px headlines, unwrapped flex rows (`flex-wrap` missing), images/video missing `max-width: 100%`, sticky headers obscuring focused elements (`scroll-padding-top` fixes SC 2.4.11!).
  - Test directly at **320×256**, not just visually eyeballing 1280px zoomed.
- **Viewport height units:**
  - `100vh` = largest viewport (clips under mobile browser toolbars!).
  - **`100svh`** = smallest viewport — **never clips, never jumps** on scroll (best default for full-screen landing/load-visible layouts).
  - **`100dvh`** = dynamic height — tracks animating toolbars (good for fixed modals/overlays/app shells with fallback `100vh`; avoid on scroll-linked layouts where live resizing causes jitter).
- **Safe areas (notched phones):** with `viewport-fit=cover`, pad fixed headers, bottom bars, and edge-to-edge sheets using `max(<design-pad>, env(safe-area-inset-*))` (e.g., `bottom` inset is `34px` on portrait Face ID iPhones).

---

## Connected UI Context
- **Library responsive/mobile table & drawer traps:** [open-source-ui-kits.md](./open-source-ui-kits.md) → **1 matching** `ui-kits/*.md` manual (e.g., Tabler `data-label`, Basecoat mobile `Sidebar`).
- **De-slop, Baseline CSS & runtime viewport checks:** [ui-unslop-workflow.md](./ui-unslop-workflow.md) · [modern-web-platform-and-perf.md](./modern-web-platform-and-perf.md) · [cross-cutting-ux.md](./cross-cutting-ux.md) · [runtime-verification.md](./runtime-verification.md).
