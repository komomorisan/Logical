# Runtime & Rendered UI Verification

Static analysis (`scripts/ui_audit.py`) checks markup and template structure—it **cannot** see computed contrast, clipped text, overlapping elements, sticky header occlusion, real focus traps, or screenshots. Pair static checks with rendered browser checks before calling a UI done.

---

## 1. Automated Runtime Matrix (Playwright + axe-core)

Run against a local server (e.g., `127.0.0.1:<port>`) with mocked WebSockets/external noise when possible:

- **Viewports:**
  - `320 × 256` — **WCAG 2.2 SC 1.4.10 Reflow** (no 2D page scrolling!)
  - `390 × 844` (touch) — Mobile
  - `768 × 1024` (touch) — Tablet
  - `1280 × 800` / `1440 × 900` — Desktop
- **Environment matrix (critical states):** Light **and** Dark themes, `prefers-reduced-motion: reduce`, `dir="rtl"` (if i18n), and `200%` text zoom / increased text spacing (SC 1.4.4 / 1.4.12).
- **Deterministic Browser Assertions:**

| Check | Exact Pass Condition |
|---|---|
| **`http-status` / `failed-request`** | Document status `< 400`; zero same-origin failed assets/API calls; zero `console.error` / uncaught exceptions |
| **`broken-image`** | Every in-scope `<img>` has `complete && naturalWidth > 0` |
| **`overflow` (320px+)** | `document.documentElement.scrollWidth <= document.documentElement.clientWidth` (tables scroll inside their own wrapper, not the page!) |
| **`clipped-text`** | Elements with `overflow: hidden/clip` do not truncate content unexpectedly (allow explicit `text-overflow: ellipsis` / `line-clamp`) |
| **`overlap`** | Unrelated text element line boxes (`Range.getClientRects()`) do not intersect `> 25%` of the smaller box |
| **`tap-target` (SC 2.5.8 AA)** | Interactive controls on desktop **`≥ 24×24 CSS px`** (or sufficient 24px spacing circle exception); touch/mobile recommended **`≥ 44–48px`** (inline sentence links exempt) |
| **`focus-not-obscured` (SC 2.4.11)** | Sticky headers/footers do not completely cover the focused element (`scroll-padding-top` set!) |
| **`focus-visible` (SC 2.4.7)** | First ~12–20 `Tab` stops each display a visible outline/ring/shadow change |
| **`axe-core` scan** | Zero violations on tags: `wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa`, `wcag22aa` |
| **Screenshots** | Save screenshots **on failure** (and key states on visual reviews) — visually inspect header wrap, chart labels, dark-mode surfaces, and modal/drawer layering |

---

## 2. Minimal Playwright Check Recipe

```js
// Run after starting your local app: node runtime-check.mjs http://127.0.0.1:8080
import { chromium } from 'playwright';
import AxeBuilder from '@axe-core/playwright';

const url = process.argv[2] ?? 'http://127.0.0.1:8080';
const viewports = [
  { name: 'reflow-320', width: 320, height: 256, hasTouch: false },
  { name: 'mobile-390', width: 390, height: 844, hasTouch: true },
  { name: 'tablet-768', width: 768, height: 1024, hasTouch: true },
  { name: 'desktop-1280', width: 1280, height: 800, hasTouch: false },
];

const browser = await chromium.launch();
const issues = [];

for (const colorScheme of ['light', 'dark']) {
  for (const vp of viewports) {
    const ctx = await browser.newContext({ viewport: { width: vp.width, height: vp.height }, hasTouch: vp.hasTouch, colorScheme, reducedMotion: 'reduce' });
    const page = await ctx.newPage();
    page.on('console', (m) => { if (m.type() === 'error') issues.push(`${vp.name}/${colorScheme}: console.error: ${m.text()}`); });
    page.on('pageerror', (e) => issues.push(`${vp.name}/${colorScheme}: pageerror: ${e.message}`));
    await page.goto(url, { waitUntil: 'networkidle' });

    const metrics = await page.evaluate((isTouch) => {
      const overflowX = document.documentElement.scrollWidth > document.documentElement.clientWidth;
      const smallTargets = [];
      for (const el of document.querySelectorAll('a[href], button, input:not([type=hidden]), select, textarea')) {
        const style = getComputedStyle(el);
        if (style.display === 'none' || style.visibility === 'hidden') continue;
        const r = el.getBoundingClientRect();
        if (r.width === 0 || r.height === 0) continue;
        const min = isTouch ? 44 : 24;
        if ((r.width < min || r.height < min) && el.tagName !== 'A') smallTargets.push(`${el.tagName}:${Math.round(r.width)}x${Math.round(r.height)}`);
      }
      const brokenImgs = [...document.images].filter((i) => !i.complete || i.naturalWidth === 0).map((i) => i.src);
      return { overflowX, smallTargets, brokenImgs };
    }, vp.hasTouch);

    if (metrics.overflowX) issues.push(`${vp.name}/${colorScheme}: horizontal overflow`);
    if (metrics.brokenImgs.length) issues.push(`${vp.name}/${colorScheme}: broken images: ${metrics.brokenImgs.join(', ')}`);
    if (metrics.smallTargets.length) issues.push(`${vp.name}/${colorScheme}: small targets: ${metrics.smallTargets.slice(0, 5).join(', ')}`);

    const axe = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']).analyze();
    for (const v of axe.violations) issues.push(`${vp.name}/${colorScheme}: axe ${v.id} (${v.impact}) x${v.nodes.length}`);
    await ctx.close();
  }
}

await browser.close();
console.log(issues.length ? issues.join('\n') : 'VERDICT: CLEAN — 0 runtime issues');
process.exit(issues.length ? 1 : 0);
```

*Note:* automated `target-size` above skips `<a>` heuristically to avoid inline sentence links; verify standalone icon/nav `<a>` links manually or via `axe` `target-size`.

---

## 3. What Automated Scanners CANNOT Verify (Honest Limits)

Deque's audit data places `axe-core` coverage around **~57% of issues by count** (and far fewer full WCAG success criteria). **Never claim full accessibility from a green `axe` run alone!** Still manually check:

1. **Keyboard-only flow & traps (SC 2.1.1 / 2.1.2 / 2.4.3):** unplug the mouse; `Tab`/`Shift+Tab` through the page, open/close modals/drawers (`Esc` returns focus to trigger!), operate tabs/dropdowns/comboboxes/kanban move alternatives.
2. **Focus order & meaning (SC 2.4.3 / 2.4.7):** does focus order match visual reading order, and is the focus ring clearly visible on both light and dark surfaces?
3. **Contrast over images, gradients, hover/focus states (SC 1.4.3):** `axe` only reliably measures solid backgrounds.
4. **Screen-reader announcements (NVDA / VoiceOver / TalkBack):** verify live regions (`role="status"` toasts, inline errors), meaningful `alt` text (not just *present* `alt`), and dynamic dialogs.
5. **Real mobile devices & browsers:** viewport emulation does not test iOS Safari toolbar/safe-area/auto-zoom or TalkBack/VoiceOver touch gestures — record untested environments explicitly as **unverified**, never silently assumed passing.

---

## Connected UI Context
- **Fix what runtime checks find:** [ui-unslop-workflow.md](./ui-unslop-workflow.md) (visual/slop passes) · [systematic-debugging.md](./systematic-debugging.md) (layout/hydration/JS bugs) · [open-source-ui-kits.md](./open-source-ui-kits.md) → **1 matching** `ui-kits/*.md` manual.
- **Rules & convergence:** [design-md-contract.md](./design-md-contract.md) · [accessibility-semantics.md](./accessibility-semantics.md) · [responsive-layout.md](./responsive-layout.md) · [modern-web-platform-and-perf.md](./modern-web-platform-and-perf.md) · [convergence-protocol.md](./convergence-protocol.md).
