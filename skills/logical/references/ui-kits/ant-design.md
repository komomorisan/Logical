# Ant Design v6 (`antd`)

Verified as of Dec 2026 — check local `package.json` / `node_modules` docs / official `llms.txt` before assuming newer APIs.

> **Companion guides (read alongside this manual):** [ui-unslop-workflow.md](../ui-unslop-workflow.md) (de-slop/redesign passes) · [design-md-contract.md](../design-md-contract.md) + [DESIGN.template.md](../../resources/DESIGN.template.md) (lock tokens) · [component-catalog.md](../component-catalog.md) + [confused-pairs.md](../confused-pairs.md) (widget choice) · [microcopy-and-noise.md](../microcopy-and-noise.md) (Delete Test) · [accessibility-semantics.md](../accessibility-semantics.md) · [responsive-layout.md](../responsive-layout.md) · [modern-web-platform-and-perf.md](../modern-web-platform-and-perf.md) · [runtime-verification.md](../runtime-verification.md) · [systematic-debugging.md](../systematic-debugging.md) · [convergence-protocol.md](../convergence-protocol.md) (zero-finding stop) · [open-source-ui-kits.md](../open-source-ui-kits.md) (other kits).

| Field | Value |
|---|---|
| Latest verified version | `antd@6.7.5` (`2026-12-24`); `v5.x` regular maintenance ends end of 2026 |
| License | MIT (`antd`, `@ant-design/cssinjs`, `@ant-design/cli`) |
| Peer deps | `react >=18.0.0`, `react-dom >=18.0.0` (React 17 dropped; React 19 native — remove `@ant-design/v5-patch-for-react-19`) |
| Companion packages | `@ant-design/icons >=6.0.0` (`^6.3.4` in `6.7.5`; **incompatible with `antd@5`**), `@ant-design/cssinjs ~2.1.2`, `@ant-design/nextjs-registry` (App Router SSR), `@ant-design/static-style-extract` (optional `zeroRuntime`) |
| Styling engine | CSS-in-JS emitting CSS variables by default (`:where` low specificity + CSS logical properties); optional `theme.zeroRuntime: true` + `antd/dist/antd.css` |
| Browsers | Modern browsers supporting CSS variables (`browserslist: defaults`); IE dropped |
| Official agent tooling | `https://ant.design/llms.txt`, `https://ant.design/llms-semantic.md`, `https://ant.design/design.md`, `@ant-design/cli` (Node `>=20`: `antd doctor`, `antd lint ./src`, `antd semantic <Comp>`, `antd migrate 5 6`) |

**Next.js App Router caveat:** Wrap `children` in `<AntdRegistry>` from `@ant-design/nextjs-registry` in `app/layout.tsx` to extract first-screen styles and avoid FOUC/hydration drift. Do **not** use dotted sub-components (`<Select.Option />`, `<Typography.Text />`) directly in React Server Components — import from sub-paths or place them in `'use client'` files.

**Check version alignment before debugging CSS:** Run `npm ls @ant-design/cssinjs` and confirm `@ant-design/icons` is `6.x`. Multiple `@ant-design/cssinjs` instances break style context silently.

---

## Quick Setup & De-Defaulting

### 1. Install

```bash
npm install antd@6 @ant-design/icons@6
# Next.js App Router only:
npm install @ant-design/nextjs-registry
# Next.js Pages Router / custom StyleProvider only (match version inside node_modules/antd):
npm install @ant-design/cssinjs@2
```

Tree-shaking works natively via ES modules (`import { Button } from 'antd'`); never add `babel-plugin-import`.

### 2. Token Architecture (Seed → Map → Alias)

`ConfigProvider` derives tokens across three layers:

1. **Seed tokens** (`colorPrimary`, `colorSuccess`, `colorWarning`, `colorError`, `colorInfo`, `borderRadius`, `fontFamily`, `fontSize`, `motion`): origin values expanded by `algorithm`.
2. **Map tokens** (`colorPrimaryBg`, gradient steps): calculated from Seed tokens via `theme.defaultAlgorithm`, `theme.darkAlgorithm`, `theme.compactAlgorithm`, or arrays like `[theme.darkAlgorithm, theme.compactAlgorithm]`.
3. **Alias tokens** (`colorLink`, `colorBorder`, `colorText`, `colorBgContainer`): batch component aliases derived from Map tokens.
4. **Component tokens** (`theme.components.Button`): override one component only. Set `algorithm: true` on a component entry to derive its sub-tokens from that component's Seed override (default `false`).

**Stock defaults that violate WCAG / look generic (from `ant.design/design.md`):**
- Default `colorPrimary` `#1677FF` with `#FFFFFF` text = **4.10:1** (fails WCAG AA 4.5:1 small text).
- Default `colorBorder` (`#D9D9D9`) on `#FFFFFF` = **1.41:1** (fails WCAG SC 1.4.11 3:1 control borders).
- Default `fontFamily` uses the OS system stack (`-apple-system, BlinkMacSystemFont, 'Segoe UI', ...`) at `14px` base; only weights `400` and `600` (`fontWeightStrong`).
- `Tag` no longer has trailing `margin-inline-end` in v6 (use `Flex`/`Space` `gap` or `ConfigProvider` `tag.styles.root`).
- Overlay `mask.blur` was enabled in `6.0.0–6.2.x` and switched **off by default in `6.3.0`**; opt in via `ConfigProvider` `modal={{ mask: { blur: true } }}` if needed.

### 3. De-Defaulted Provider Shell (Light / Dark / Reduced Motion)

```tsx
'use client';

import { useEffect, useState } from 'react';
import { App, ConfigProvider, theme } from 'antd';
import type { ThemeConfig } from 'antd';

const FONT_STACK = "'IBM Plex Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif";

function useReducedMotion(): boolean {
  const [reduced, setReduced] = useState(false);
  useEffect(() => {
    const mq = window.matchMedia('(prefers-reduced-motion: reduce)');
    setReduced(mq.matches);
    const onChange = (e: MediaQueryListEvent) => setReduced(e.matches);
    mq.addEventListener('change', onChange);
    return () => mq.removeEventListener('change', onChange);
  }, []);
  return reduced;
}

export function UiProviders({
  dark = false,
  children,
}: {
  dark?: boolean;
  children: React.ReactNode;
}) {
  const reducedMotion = useReducedMotion();

  const themeConfig: ThemeConfig = {
    // Always pass an object, never toggle undefined <-> object (causes subtree remount).
    algorithm: dark ? theme.darkAlgorithm : theme.defaultAlgorithm,
    token: {
      // #FFFFFF on #0F766E = 5.47:1 (replaces stock #1677FF at 4.10:1).
      colorPrimary: '#0F766E',
      // #76818A on #FFFFFF = 3.98:1; #6E7A84 on #141414 = 4.19:1 (SC 1.4.11 >=3:1).
      colorBorder: dark ? '#6E7A84' : '#76818A',
      // #4FD1C5 on #141414 = 9.88:1 so inline links stay legible in dark mode.
      colorLink: dark ? '#4FD1C5' : '#0F766E',
      fontFamily: FONT_STACK,
      borderRadius: 4,
      motion: !reducedMotion,
    },
    components: {
      Button: {
        // Derive hover/active palette from Button's own Seed override when customizing per-component.
        algorithm: true,
      },
    },
  };

  return (
    <ConfigProvider theme={themeConfig}>
      {/* Keep default div; component={false} breaks v6 CSS variables & default .ant-app styles. */}
      <App message={{ maxCount: 3 }} notification={{ placement: 'bottomRight' }}>
        {children}
      </App>
    </ConfigProvider>
  );
}
```

### 4. `ConfigProvider` `theme` API Keys

| Property | Type | Default | Notes |
|---|---|---|---|
| `token` | `AliasToken` | — | Seed, Map, and Alias overrides |
| `algorithm` | `Algorithm \| Algorithm[]` | `defaultAlgorithm` | `theme.defaultAlgorithm`, `theme.darkAlgorithm`, `theme.compactAlgorithm` |
| `components` | `ComponentsConfig` | — | Per-component overrides; set `algorithm: true` to re-derive |
| `inherit` | `boolean` | `true` | Inherit parent `ConfigProvider` theme |
| `cssVar` | `{ prefix?: string; key?: string }` | enabled in v6 | `prefix` defaults to `prefixCls` (`ant`); `key` defaults to `useId` |
| `hashed` | `boolean` | `true` | Hash class patch; disable only if a single `antd` version runs |
| `zeroRuntime` | `boolean` | `false` | `6.0.0`: disables runtime style generation; import `antd/dist/antd.css` or `@ant-design/static-style-extract` |

**`@ant-design/cssinjs` `StyleProvider` options:**
- **CSS `@layer` (`>=5.17.0`):** `<StyleProvider layer><ConfigProvider>...</ConfigProvider></StyleProvider>` wraps runtime styles in `@layer antd`. Must wrap `ConfigProvider` inside `StyleProvider`. With `zeroRuntime: true`, import static CSS into the same layer: `@import url(antd.css) layer(antd);` after declaring `@layer theme, base, antd, components, utilities;`.
- **Legacy specificity:** `<StyleProvider hashPriority="high">` removes `:where()` wrapper (Chrome <88).
- **Legacy logical props:** `<StyleProvider transformers={[legacyLogicalPropertiesTransformer]}>` (Chrome <89).
- **Prefixes / rem:** `autoPrefixTransformer` (`6.0.0`), `px2remTransformer({ rootValue: 16 })`.
- **Shadow DOM:** `<StyleProvider container={shadowRoot}>`.

### 5. Next.js SSR Setup

**App Router (`app/layout.tsx`):**

```tsx
import { AntdRegistry } from '@ant-design/nextjs-registry';
import { UiProviders } from './providers';

export default function RootLayout({ children }: React.PropsWithChildren) {
  return (
    <html lang="en">
      <body>
        <AntdRegistry>
          <UiProviders>{children}</UiProviders>
        </AntdRegistry>
      </body>
    </html>
  );
}
```

**Pages Router (`pages/_document.tsx`):**

```tsx
import { createCache, extractStyle, StyleProvider } from '@ant-design/cssinjs';
import Document, { Head, Html, Main, NextScript } from 'next/document';
import type { DocumentContext } from 'next/document';

const MyDocument = () => (
  <Html lang="en">
    <Head />
    <body>
      <Main />
      <NextScript />
    </body>
  </Html>
);

MyDocument.getInitialProps = async (ctx: DocumentContext) => {
  const cache = createCache();
  const originalRenderPage = ctx.renderPage;
  ctx.renderPage = () =>
    originalRenderPage({
      enhanceApp: (App) => (props) => (
        <StyleProvider cache={cache}>
          <App {...props} />
        </StyleProvider>
      ),
    });
  const initialProps = await Document.getInitialProps(ctx);
  const style = extractStyle(cache, true);
  return {
    ...initialProps,
    styles: (
      <>
        {initialProps.styles}
        <style dangerouslySetInnerHTML={{ __html: style }} />
      </>
    ),
  };
};

export default MyDocument;
```

---

## Complete Component Catalog (72 Top-Level Components)

All components import directly from `'antd'` (icons from `'@ant-design/icons'`). In v6, `classNames` and `styles` accept either a plain object or `(info: { props }) => Record<SemanticDOM, ...>`. Where a column shows `—` for semantic keys, run `antd semantic <Component>` or check `https://ant.design/components/<slug>/semantic.md` (keys were not listed inline in the fetched doc page). `List` is deprecated in favor of `Listy` (`6.6.0`).

### General (4)

| Component | Import | Key Props | Semantic `classNames`/`styles` | Gotchas / v6 Notes | Not for X: use Y |
|---|---|---|---|---|---|
| `Button` | `{ Button }` | `type`, `color`, `variant`, `size`, `loading`, `disabled`, `htmlType`, `iconPlacement` | `root`, `content`, `icon` | `iconPosition` deprecated → `iconPlacement`; `Button.Group` deprecated → `Space.Compact`. Set `htmlType="submit"` in forms. | Not for navigation: use `<a href>` / `Typography.Link` |
| `FloatButton` | `{ FloatButton }` | `icon`, `content`, `tooltip`, `type`, `shape` | `root`, `content` | `description` deprecated → `content`; `BackTop` deprecated → `FloatButton.BackTop`. | Not for primary form actions: use `Button` |
| `Icon` | `@ant-design/icons` or `{ createFromIconfontCN }` | `className`, `rotate`, `spin`, `style`, `twoToneColor`, `component` | `—` | Requires `@ant-design/icons@6` with `antd@6`. Add `aria-label` or pair with text on interactive icons. | Not for status text: pair icon with visible label |
| `Typography` | `{ Typography }` (sub: `Title`, `Paragraph`, `Text`, `Link`) | `actions`, `code`, `copyable`, `delete`, `disabled` | `classNames`/`styles` supported (keys: check `antd semantic Typography`) | Avoid `<Typography.Text />` dotted syntax directly in Next.js App Router RSC. Editable button needs accessible name if `tooltip` is non-string (fixed `6.7.5`). | Not for form labels: use `Form.Item` / `<label>` |

### Layout (7)

| Component | Import | Key Props | Semantic `classNames`/`styles` | Gotchas / v6 Notes | Not for X: use Y |
|---|---|---|---|---|---|
| `Divider` | `{ Divider }` | `children`, `dashed`, `orientation`, `plain` | `root`, `content`, `rail` | `type` → `orientation`; `orientationMargin` → `styles.content.margin`; `size="middle"` → `"medium"`. | Not for spacing alone: use `Flex`/`Space` `gap` |
| `Flex` | `{ Flex }` | `vertical`, `wrap`, `justify`, `align`, `flex`, `gap` | `—` | Lightweight flexbox container without wrapper DOM per child (unlike `Space`). | Not for 2D tracks or 24-col forms: use CSS Grid / `Row`+`Col` |
| `Grid` | `{ Row, Col }` | `align`, `gutter`, `justify`, `wrap`, `flex`, `offset`, `span` | `—` | `xxxl` (`>=1920px`) breakpoint added in `6.3.0`. Avoid unnecessary fixed-layout re-renders (`6.7.5` optimized). | Not for 1D stacks: use `Flex` |
| `Layout` | `{ Layout }` (sub: `Header`, `Footer`, `Sider`, `Content`) | `hasSider`; Sider: `breakpoint`, `collapsed`, `collapsedWidth`, `collapsible`, `defaultCollapsed` | `root`, `body` | `breakpoint="xxxl"` collapse fixed in `6.7.4`. Renders semantic `<header>`, `<aside>`, `<main>`, `<footer>`. | Not for inner card grids: use `Row`/`Col` or CSS Grid |
| `Masonry` | `{ Masonry }` | `columns` (number or responsive incl. `xxxl`), `fresh`, `gutter`, `items`, `itemRender`, `onLayoutChange` | `root`, `item` | Added in `6.0.0`. Native root attrs/handlers fix landed in `6.7.5`. Set `height` or `fresh` for dynamic media. | Not for equal-height KPI grids: use `Row`/`Col` / CSS Grid |
| `Space` | `{ Space }` (sub: `Space.Compact`) | `align`, `orientation`, `size`, `separator` | `root`, `item`, `separator` | `direction` → `orientation`; `split` → `separator`. Focus/state loss on `classNames.item` change fixed in `6.7.5`. Use `Space.Compact` instead of `Button.Group`/`Input.Group`. | Not for complex alignment/wrap ratios: use `Flex` |
| `Splitter` | `{ Splitter }` | `collapsible`, `destroyOnHidden`, `draggerIcon`, `lazy`, `orientation` | `root`, `dragger` | `layout` → `orientation`; `collapsibleIcon` → `collapsible.icon` (`6.4.0`). | Not for static sidebars: use `Layout.Sider` |

### Navigation (7)

| Component | Import | Key Props | Semantic `classNames`/`styles` | Gotchas / v6 Notes | Not for X: use Y |
|---|---|---|---|---|---|
| `Anchor` | `{ Anchor }` | `affix`, `bounds`, `getContainer`, `getCurrentAnchor`, `offsetTop`, `items` | `root`, `item`, `itemTitle`, `indicator` | Children deprecated → `items`. Functional component since `4.24.0` (no class ref methods). | Not for cross-page navigation: use `Menu` / `<a href>` |
| `Breadcrumb` | `{ Breadcrumb }` | `dropdownIcon`, `items`, `itemRender`, `params`, `separator` | `root`, `item`, `separator` | `routes`, `Breadcrumb.Item`, `Breadcrumb.Separator`, `breadcrumbName`, `items.children` deprecated → `items` + `menu`. | Not for primary sibling nav: use `Menu` or `Tabs` |
| `Dropdown` | `{ Dropdown }` | `arrow`, `autoAdjustOverflow`, `disabled`, `destroyOnHidden`, `popupRender`, `menu` | `root`, `item`, `itemTitle`, `itemIcon`, `itemContent` | `dropdownRender` → `popupRender`; `destroyPopupOnHide` → `destroyOnHidden`; `overlayClassName`/`overlayStyle` → `classNames.root`/`styles.root`; `xxxCenter` placement → `xxx`; `Dropdown.Button` → `Space.Compact + Dropdown + Button`. | Not for site nav links: use disclosure menu / `Menu` (not `role="menu"`) |
| `Menu` | `{ Menu }` | `defaultOpenKeys`, `defaultSelectedKeys`, `items`, `mode`, `theme`, `selectedKeys` | `root`, `item`, `itemContent`, `itemIcon`, `itemTitle`, `list`, `popup`, `subMenu.itemTitle`, `subMenu.list`, `subMenu.item`, `subMenu.itemIcon`, `subMenu.itemContent` | Children deprecated → `items`. Tooltip support added in `6.3.0`. Set `selectedKeys` from router pathname. | Not for filtering a single list: use `Segmented` |
| `Pagination` | `{ Pagination }` | `total`, `current`, `pageSize`, `defaultCurrent`, `defaultPageSize`, `disabled`, `responsive` | `root`, `item` | Responsive small-size switch fix in `6.7.5`. | Not for infinite feeds without jump-to-page: use `Listy` virtual scroll |
| `Steps` | `{ Steps }` | `current`, `items`, `orientation`, `size`, `status`, `type` | `classNames`/`styles` added in `6.0.0` (check `antd semantic Steps`) | `direction` → `orientation`; `labelPlacement` → `titlePlacement`; `progressDot` → `type="dot"`; `items.description` → `items.content`; `size="default"` → `"medium"`. | Not for independent peer views: use `Tabs` |
| `Tabs` | `{ Tabs }` | `activeKey`, `defaultActiveKey`, `items`, `size`, `tabBarExtraContent`, `tabPlacement` | `root`, `header`, `item`, `indicator`, `body`, `content` | `Tabs.TabPane` → `items`; `tabPosition` → `tabPlacement`; `destroyInactiveTabPane` → `destroyOnHidden`; `popupClassName` → `classNames.popup`; `indicatorSize` → `indicator={{ size }}`. | Not for 2–5 mode toggle on same view: use `Segmented` |

### Data Entry (18)

| Component | Import | Key Props | Semantic `classNames`/`styles` | Gotchas / v6 Notes | Not for X: use Y |
|---|---|---|---|---|---|
| `AutoComplete` | `{ AutoComplete }` | `options`, `value`, `defaultValue`, `placeholder`, `disabled`, `status` | `root`, `prefix`, `input`, `content`, `clear`, `placeholder`, `popup.root`, `popup.list`, `popup.listItem` | `dataSource` → `options`; `dropdown*`/`popupClassName` → `popupMatchSelectWidth`, `popupRender`, `classNames.popup.root`, `styles.popup.root`, `onOpenChange`; `suffixIcon` → `suffix`. | Not for closed enum selection: use `Select` |
| `Cascader` | `{ Cascader }` | `options`, `onChange`, `value`, `defaultValue`, `disabled`, `multiple` | `classNames`/`styles` incl. `clear` (`6.7.5` TS fix), `popup.root`, `popup.listItem` | `bordered` → `variant`; `showArrow` deprecated (set `suffixIcon={null}` / `suffix={null}`); `dropdown*` → `popup*`/`onOpenChange`; `dropdownMenuColumnStyle` → `styles.popup.listItem`. | Not for flat lists: use `Select` |
| `Checkbox` | `{ Checkbox }` | `checked`, `defaultChecked`, `disabled`, `indeterminate`, `onChange` | `root`, `icon`, `label` (`Checkbox.Group` semantics added late 2026) | `Checkbox.Group` selection perf & duplicate-value fix in `6.7.5`. | Not for immediate effect with no Save button: use `Switch` |
| `ColorPicker` | `{ ColorPicker }` | `allowClear`, `arrow`, `children`, `defaultValue`, `defaultFormat` | `—` | `destroyTooltipOnHide` → `destroyOnHidden`. | Not for ≤5 brand swatches: use `Radio.Group` |
| `DatePicker` | `{ DatePicker }` (sub: `RangePicker`) | `allowClear`, `disabled`, `disabledDate`, `format`, `variant` | `root`, `popup`, `input`, `suffix`, `clear` | `bordered` → `variant`; `dropdownClassName`/`popupClassName`/`popupStyle` → `classNames.popup.root`/`styles.popup.root`; `onSelect` → `onCalendarChange`. Uses `dayjs`. | Not for known dates like DOB if typing is faster: allow keyboard input + `format` |
| `Form` | `{ Form }` (sub: `Item`, `List`, `ErrorList`, `Provider`) | `form`, `layout`, `initialValues`, `rules`, `validateTrigger`, `scrollToFirstError`, `variant`, `disabled`, `requiredMark`, `onFinish`, `onFinishFailed` | `root`, `label`, `content`, `help`, `helpItem`, `extra` | v6 `Form.List` excludes unregistered child items from `onFinish` (drop `getFieldsValue({ strict: true })`). `aria-describedby` fixes in `6.7.4–6.7.5`. `form.variant` ConfigProvider fix in `6.7.5`. | Not for disabling Submit to hide errors: keep Submit enabled |
| `Input` | `{ Input }` (sub: `TextArea`, `Search`, `Password`, `OTP`) | `allowClear`, `count`, `defaultValue`, `disabled`, `maxLength`, `variant` | Input: `root`, `input`, `prefix`, `suffix`, `clear`, `count`; TextArea: `root`, `textarea`, `clear`, `count`; OTP: `root`, `input`, `separator` | `bordered` → `variant`; `addonBefore`/`addonAfter` deprecated → `Space.Compact`. Callback inheritance fix (`size`, `disabled`) in `6.7.5`. | Not for numeric range entry: use `InputNumber` |
| `InputNumber` | `{ InputNumber }` | `min`, `max`, `defaultValue`, `onChange`, `value`, `disabled`, `variant` | `root`, `input`, `prefix`, `suffix`, `action`, `actions`, `clear` | `bordered` → `variant`; `addonBefore`/`addonAfter` → `Space.Compact`. Set `style={{ fontVariantNumeric: 'tabular-nums' }}`. | Not for formatted currency strings only: pair with `formatter`/`parser` |
| `Mentions` | `{ Mentions }` | `allowClear`, `autoSize`, `defaultValue`, `filterOption`, `getPopupContainer`, `options` | `—` | `Mentions.Option` deprecated → `options`. ConfigProvider `size` callback fix in `6.7.5`. | Not for structured tags: use `Select mode="tags"` |
| `Radio` | `{ Radio }` (sub: `Group`, `Button`) | `checked`, `defaultChecked`, `disabled`, `value`, `options` | `classNames`/`styles` supported (`Radio.Group` added late 2026) | Fix for numeric/string collision (`1` vs `'1'`) in `6.7.4`. Group 2–5 options in `Radio.Group`. | Not for >7 options: use `Select` / combobox |
| `Rate` | `{ Rate }` | `allowClear`, `allowHalf`, `character`, `count`, `defaultValue`, `disabled` | `—` | Keyboard accessible by default; add visible label via `Form.Item`. | Not for numeric KPI score entry: use `InputNumber` |
| `Select` | `{ Select }` | `options`, `value`, `defaultValue`, `mode`, `placeholder`, `showSearch`, `allowClear`, `suffix`, `variant` | `root`, `prefix`, `suffix`, `input`, `content`, `clear`, `item`, `itemContent`, `itemRemove`, `placeholder`, `popup.root`, `popup.list`, `popup.listItem` | `showSearch` accepts object (`6.0.0`); `suffixIcon` → `suffix` (`6.7.0`); `bordered` → `variant`; `dropdown*`/`popupClassName` → `popup*`/`onOpenChange`. **`#56011` (`6.0.0`, closed):** `selectorBg` was ignored on `outlined`/`underlined` variants (`colorBgContainer` fallback) — verify on installed `6.x` minor. | Not for 2–5 options: use `Radio.Group`; not for free text: use `AutoComplete` |
| `Slider` | `{ Slider }` | `value`, `defaultValue`, `min`, `max`, `step`, `disabled`, `tooltip` | `styles.handle`, `styles.track`, `styles.rail` | `handleStyle`/`trackStyle`/`railStyle` → `styles.*`; `onAfterChange` → `onChangeComplete`; `tooltip*` → `tooltip.*` (`tooltip.open`). | Not for exact numeric input alone: pair with `InputNumber` |
| `Switch` | `{ Switch }` | `checked`, `checkedChildren`, `defaultChecked`, `disabled`, `loading`, `size` | `root`, `indicator` | `size="default"` → `"medium"` (`6.3.x`). | Not for deferred Save forms: use `Checkbox` |
| `TimePicker` | `{ TimePicker }` | `allowClear`, `cellRender`, `changeOnScroll`, `components`, `defaultValue`, `renderExtraFooter` | `classNames.popup`, `styles.popup` | `addon` → `renderExtraFooter`; `popupClassName`/`popupStyle` → `classNames.popup`/`styles.popup`; `suffixIcon` → `suffix`. | Not for elapsed durations: use `InputNumber` |
| `Transfer` | `{ Transfer }` | `dataSource`, `targetKeys`, `selectedKeys`, `onChange`, `render`, `oneWay`, `actions` | `styles.section`, `styles.actions` | `listStyle` → `styles.section`; `operationStyle` → `styles.actions`; `operations` → `actions`. RTL direction swap fixed in `6.7.4`. | Not for simple multi-select (<30 items): use `Select mode="multiple"` |
| `TreeSelect` | `{ TreeSelect }` | `allowClear`, `defaultValue`, `disabled`, `popupMatchSelectWidth`, `popupRender`, `treeData` | `popup.root`, `popup.list`, `popup.listItem` | `bordered` → `variant`; `showArrow` deprecated; `dropdown*` → `popup*`/`onOpenChange`. Fixed ConfigProvider root class leaking into popup. | Not for flat lists: use `Select` |
| `Upload` | `{ Upload }` (sub: `Dragger`) | `accept`, `action`, `beforeUpload`, `customRequest`, `data`, `maxCount` | `root`, `item`, `trigger` | `maxCount={1}` multi-select `onChange` and `onRemove` rejection fixes in `6.7.5`. Always handle upload errors inline. | Not for plain URL paste: use `Input` |

### Data Display (21)

| Component | Import | Key Props | Semantic `classNames`/`styles` | Gotchas / v6 Notes | Not for X: use Y |
|---|---|---|---|---|---|
| `Avatar` | `{ Avatar }` (sub: `Group`) | `alt`, `gap`, `icon`, `shape`, `size`, `src`, `max` | `—` | `size="default"` → `"medium"` (`6.3.0`); `Avatar.Group` `maxCount`/`maxStyle`/`maxPopover*` → `max={{ count, style, popover }}`. Always set `alt`. | Not for brand icons in buttons: use `@ant-design/icons` |
| `Badge` | `{ Badge }` (sub: `Ribbon`) | `color`, `count`, `dot`, `offset`, `overflowCount`, `showZero`, `size` | `root`, `indicator` | `size="default"` → `"medium"` (`6.3.2`). Add screen-reader context for standalone counts. | Not for clickable filter pills: use `Tag.CheckableTag` / `<button>` |
| `Calendar` | `{ Calendar }` | `cellRender`, `fullCellRender`, `defaultValue`, `disabledDate`, `fullscreen`, `showWeek` | `—` | `dateCellRender`/`monthCellRender` → `cellRender`; `dateFullCellRender`/`monthFullCellRender` → `fullCellRender`. | Not for picking a form date: use `DatePicker` |
| `Card` | `{ Card }` (sub: `Meta`, `Grid`) | `actions`, `activeTabKey`, `variant`, `cover`, `defaultActiveTabKey`, `size` | `root`, `header`, `body`, `title`, `extra` | `bordered` → `variant`; `headStyle`/`bodyStyle` → `styles.header`/`styles.body`; `tab` → `label`; `size="default"` → `"medium"`. Never nest `Card` inside `Card`. | Not for key-value detail rows: use `Descriptions` |
| `Carousel` | `{ Carousel }` | `arrows`, `autoplay`, `autoplaySpeed`, `adaptiveHeight`, `dotPlacement`, `dots` | `—` | `dotPosition` → `dotPlacement`. Pause/disable autoplay when `prefers-reduced-motion` is set. | Not for hiding critical onboarding steps: render statically or use `Steps` |
| `Collapse` | `{ Collapse }` | `accordion`, `activeKey`, `bordered`, `collapsible`, `defaultActiveKey`, `items`, `destroyOnHidden` | `root`, `header` | `destroyInactivePanel` → `destroyOnHidden`; `expandIconPosition` → `expandIconPlacement`; `Panel.disabled` → `collapsible="disabled"`. | Not for peer section switching: use `Tabs` |
| `Descriptions` | `{ Descriptions }` | `bordered`, `colon`, `column`, `extra`, `items`, `size` | `styles.label`, `styles.content` | Children deprecated → `items`; `labelStyle`/`contentStyle` → `styles.label`/`styles.content`; `size="default"` → `"large"`, `size="middle"` → `"medium"` (`6.3.2`). | Not for comparing multiple records: use `Table` |
| `Empty` | `{ Empty }` | `description`, `image`, `styles` | `root`, `image`, `description`, `footer` | `imageStyle` → `styles.image`. Pair with one recovery CTA when actionable. | Not for silent errors: show `Alert` / `Result` with error copy |
| `Image` | `{ Image }` (sub: `PreviewGroup`) | `src`, `width`, `height`, `alt`, `fallback`, `preview` | `root`, `image`, `cover` | `visible`/`onVisibleChange` → `open`/`onOpenChange`; `wrapperStyle` → `styles.root`; `maskClassName` → `classNames.cover`; `rootClassName` → `classNames.root`; `toolbarRender` → `actionsRender`. `6.4.0`: `focusTrap`, `preview.mask.closable`. | Not for decorative UI icons: use SVG / `@ant-design/icons` |
| `List` *(DEPRECATED)* | `{ List }` | `dataSource`, `renderItem`, `pagination`, `loading`, `itemLayout` | `List.Item`: `actions`, `extra` | **Deprecated in v6** (docs note removal next major). Migrate to `Listy` (`6.6.0`). | Not for new code: use `Listy` |
| `Listy` | `{ Listy }` | `items`, `itemRender`, `rowKey`, `group`, `height`, `virtual`, `sticky`, `rowHoverable` (`6.7.0`), `scrollWidth` (`6.7.0`), `onScroll` | `root`, `groupHeader`, `item` | Added in `6.6.0`. High-performance grouped/virtualized list (`virtual` requires `height`). | Not for multi-column tabular comparison: use `Table` |
| `Popover` | `{ Popover }` | `content`, `title`, `arrow`, `open`, `trigger` | `container`, `content` | Avoid trapping interactive forms inside hover-only triggers; use `trigger="click"`. | Not for critical info/errors or short label hints: use inline text / `Tooltip` |
| `QRCode` | `{ QRCode }` | `value`, `type`, `icon`, `size`, `iconSize`, `color` | `root` | Supports canvas/SVG (`type`). Provide fallback link/text value alongside. | Not for auth codes without copyable manual secret |
| `Segmented` | `{ Segmented }` | `block`, `defaultValue`, `disabled`, `onChange`, `options` | `—` | **Gotcha:** Not disabled by parent `<Form disabled>` (official FAQ: treated as data display, not form control). `size` callback fix in `6.7.5`. | Not for top-level route tabs or >5 options: use `Tabs` / `Select` |
| `Statistic` | `{ Statistic }` (sub: `Timer`) | `value`, `title`, `precision`, `formatter`, `prefix`, `suffix` | `root`, `header`, `title`, `content`, `value`, `prefix`, `suffix` | `valueStyle` → `styles.content`; `<Statistic.Countdown />` → `<Statistic.Timer type="countdown" />`. Always apply `tabular-nums`. `groupSeparator` `$$`/`$&` fix in `6.7.5`. | Not for trend charts: use charting library |
| `Table` | `{ Table }` | `dataSource`, `columns`, `rowKey`, `pagination`, `rowSelection`, `expandable`, `scroll`, `virtual`, `size` | `root`, `section`, `header.{wrapper,row,cell}`, `title`, `body.{wrapper,row,cell}`, `footer`, `content`, `pagination.{root,item}` | `size="middle"` → `"medium"`; `pagination.position` → `pagination.placement` (`bottomEnd` default); `onSelectInvert`/`Multiple`/`All`/`None` → `onChange`; `filterDropdownOpen` → `filterDropdownProps.open`; `expandable.expandIcon` → `components.ExpandIcon`; `expandedRowOffset` → `Table.EXPAND_COLUMN`. `6.7.5` fixes `dataIndex: 0`, `checkStrictly={false}` crash, `onHeaderCell` sort bug. | Not for single-record key/values: use `Descriptions`; not for uncolumned cards: use `Listy`/`Masonry` |
| `Tag` | `{ Tag }` (sub: `CheckableTag`, `CheckableTagGroup`) | `closable`, `closeIcon`, `color`, `disabled`, `href`, `variant` | `root`, `icon`, `content` | `bordered={false}` → `variant="filled"`; `color="xxx-inverse"` → `variant="solid"`. **v6 removed trailing margin** — space via `Flex`/`Space` `gap`. `CheckableTagGroup` toggle crash fixed in `6.7.5`. | Not for unsemantic clickable `<span>`: use `CheckableTag` or `<button>` |
| `Timeline` | `{ Timeline }` | `items`, `mode`, `orientation`, `reverse` | `root`, `rail`, `content`, `itemIcon` | `Timeline.Item` → `items`; `position` → `placement` (`left`/`right` → `start`/`end`); `mode=left\|right` → `start\|end`; `label` → `title`; `children` → `content`; `dot` → `icon`; `pending`/`pendingDot` → `items` (`loading`/`icon`). | Not for interactive wizard progression: use `Steps` |
| `Tooltip` | `{ Tooltip }` | `title`, `color`, `open`, `placement`, `destroyOnHidden` | `container` (`classNames.root`/`styles.root` replace `overlay*`) | `overlayStyle` → `styles.root`; `overlayInnerStyle` → `styles.container`; `overlayClassName` → `classNames.root`; `destroyTooltipOnHide` → `destroyOnHidden`. | Not for essential instructions, errors, or touch-only critical text: display inline |
| `Tour` | `{ Tour }` | `open`, `steps`, `mask`, `placement`, `type`, `onClose` | `—` | Requires target refs mounted in DOM. Always allow dismiss/skip. | Not for blocking initial tasks: keep optional |
| `Tree` | `{ Tree }` (sub: `DirectoryTree`) | `treeData`, `checkable`, `expandedKeys`, `selectedKeys`, `onSelect`, `onCheck`, `filterTreeNode` | `root`, `item`, `itemTitle` | `rootStyle` → `styles.root`; `filterAntTreeNode` deprecated in `6.7.5` → `filterTreeNode`. | Not for flat lists: use `Listy` / `Menu` |

### Feedback (11)

| Component | Import | Key Props | Semantic `classNames`/`styles` | Gotchas / v6 Notes | Not for X: use Y |
|---|---|---|---|---|---|
| `Alert` | `{ Alert }` | `title`, `description`, `type`, `variant`, `banner`, `closable`, `action` | `root`, `icon`, `actions`, `close`, `section` | `message` → `title`; `closeIcon`/`closeText`/`onClose`/`afterClose` → `closable.*`. Close button a11y label fix in `6.7.5`. | Not for ephemeral save confirmations: use `message` outside modals |
| `Drawer` | `{ Drawer }` | `open`, `onClose`, `title`, `placement`, `size`, `mask`, `destroyOnHidden`, `extra`, `footer` | `root`, `mask`, `wrapper`, `section`, `header`, `body`, `footer`, `title`, `extra`, `dragger`, `close` | `width`/`height` deprecated → `size` (`'default'` 378px / `'large'` 736px / number / string); `headerStyle`/`bodyStyle`/`footerStyle`/`contentWrapperStyle`/`maskStyle`/`drawerStyle` → `styles.*` (`styles.section` replaces `drawerStyle` & `styles.content`); `maskClosable` → `mask.closable` (`6.3.0`); `destroyOnClose` → `destroyOnHidden`. | Not for tiny 1-line confirm: use `modal.confirm()` via `App.useApp()` |
| `Message` | `App.useApp().message` (hook: `message.useMessage()`) | `content`, `duration`, `icon`, `key`, `onClose`; App config: `maxCount`, `top` | `root`, `icon`, `title` | Static `message.success()` bypasses `ConfigProvider` theme/locale/CSS vars. Fire **after** closing a modal, never inside a blocking modal. | Not for field errors or persistent alerts: use inline `Form.Item` / `Alert` |
| `Modal` | `{ Modal }` / `App.useApp().modal` | `open`, `title`, `onOk`, `onCancel`, `footer`, `width`, `confirmLoading`, `destroyOnHidden`, `mask`, `focusable` | `root`, `mask`, `wrapper`, `container`, `header`, `title`, `body`, `footer`, `close` | `visible` → `open`; `bodyStyle`/`maskStyle` → `styles.body`/`styles.mask`; `destroyOnClose` → `destroyOnHidden`; `maskClosable` → `mask.closable` (`6.3.0`); `focusTriggerAfterClose` → `focusable.focusTriggerAfterClose` (`6.2.0`). `6.7.5` fixes `Modal.confirm` freeze on sync throw. | Not for multi-section editing panels: use `Drawer` or dedicated route; max 1 modal open |
| `Notification` | `App.useApp().notification` (hook: `notification.useNotification()`) | `title`, `description`, `actions`, `placement`, `duration`, `closable` | `root`, `icon`, `title`, `description` | `message` → `title`; `btn` → `actions`. Static calls lose `ConfigProvider` context. Empty close button fix in `6.7.5` when `closeIcon` is `null`/`false`. | Not inside open modals: show inline `Alert` in modal |
| `Popconfirm` | `{ Popconfirm }` | `title`, `description`, `onConfirm`, `okText`, `cancelText`, `okButtonProps`, `cancelButtonProps`, `icon`, `disabled` | `container`, `title`, `content` | Sync throw unresponsive button & numeric `0` icon fixes in `6.7.5`. | Not for high-blast-radius irreversible deletes: use `modal.confirm()` |
| `Progress` | `{ Progress }` | `percent`, `status`, `type`, `strokeColor`, `railColor`, `gapPlacement`, `size`, `steps` | `root`, `rail`, `track` | `strokeWidth`/`width` → `size`; `trailColor` → `railColor`; `gapPosition` → `gapPlacement`; `size="default"` → `"medium"`. Step rounding fix in `6.7.5`. | Not for indeterminate wait: use `Spin` / `Skeleton` |
| `Result` | `{ Result }` | `status`, `title`, `subTitle`, `icon`, `extra` | `root`, `title`, `subTitle`, `icon`, `extra`, `body` | Numeric `0` content fix in `6.6.5`. Pair `403`/`404`/`500` with actionable recovery button/link. | Not for inline form field feedback: use `Alert` / `Form.Item` |
| `Skeleton` | `{ Skeleton }` | `active`, `avatar`, `loading`, `paragraph`, `round`, `title` | `root`, `header`, `paragraph`, `avatar`, `title` | Respect `prefers-reduced-motion` (`motion: false` or `active={false}`). | Not for unknown layout shapes: use `Spin` |
| `Spin` | `{ Spin }` | `delay`, `description`, `fullscreen`, `indicator`, `percent`, `size`, `spinning` | `classNames.root` (replaces `wrapperClassName`) | `tip` → `description` (`6.3.0`); `wrapperClassName` → `classNames.root`; `size="default"` → `"medium"` (`6.3.2`). Numeric `0` `description` fix in `6.7.5`. | Not for known card/list layouts: use `Skeleton` |
| `Watermark` | `{ Watermark }` | `content`, `image`, `width`, `height`, `inherit`, `rotate`, `zIndex` | `—` | Categorized under `Feedback` in `ant.design`. | Not for security access control: client DOM overlays are trivially removed |

### Other (4)

| Component | Import | Key Props | Semantic `classNames`/`styles` | Gotchas / v6 Notes | Not for X: use Y |
|---|---|---|---|---|---|
| `Affix` | `{ Affix }` | `offsetBottom`, `offsetTop`, `target`, `onChange` | `—` | Prefer native CSS `position: sticky` unless scroll container events (`onChange`) are required. | Not for simple sticky headers: use CSS `sticky` |
| `App` | `{ App }` (`App.useApp()`) | `component`, `message`, `notification` | `—` | Must sit **inside** `ConfigProvider` to inherit theme tokens & locale. Do **not** set `component={false}` when relying on v6 CSS vars or `.ant-app` reset styles. | Not a replacement for `ConfigProvider`: pair them |
| `BorderBeam` | `{ BorderBeam }` | `children`, `color`, `count` (`6.6.0`), `duration` (`6.5.0`), `items` (`6.7.0`), `lineWidth`, `outset`, `size` | `—` (inherits `border-radius`) | Added in `6.4.0`. Purely decorative animated border; guard behind `!prefersReducedMotion` and never use on dense dashboards or AI-slop cards. | Not for focus indicators or status alerts: use `:focus-visible` / `Alert` |
| `ConfigProvider` | `{ ConfigProvider }` | `theme`, `locale`, `direction`, `componentSize`, `componentDisabled`, `getPopupContainer`, `popupMatchSelectWidth`, `modal`, `drawer`, `tag`, `form` | Per-component global `classNames`/`styles` | `dropdownMatchSelectWidth` → `popupMatchSelectWidth`; `autoInsertSpaceInButton` → `button={{ autoInsertSpace }}`. Never flip `theme` to `undefined`. | Not for React state management |

---

## 3 Full Working Tutorials

### Tutorial 1 — Validated `Form` (Visible Labels, Inline Errors, Enabled Submit)

Uses `Form.useForm<T>()`, `layout="vertical"`, `validateTrigger={['onBlur', 'onSubmit']}`, `scrollToFirstError={{ focus: true }}`, server error inline `Alert` (`title`, not `message`), and **always-enabled Submit** (only `loading` while submitting — never disabled Submit hiding validation rules).

```tsx
'use client';

import { useState } from 'react';
import { Alert, Button, Form, Input, InputNumber, Space } from 'antd';

interface InviteValues {
  fullName: string;
  email: string;
  seatLimit: number;
}

export function InviteMemberForm({
  onSubmitMember,
}: {
  onSubmitMember: (values: InviteValues) => Promise<void>;
}) {
  const [form] = Form.useForm<InviteValues>();
  const [submitting, setSubmitting] = useState(false);
  const [serverError, setServerError] = useState<string | null>(null);

  const handleFinish = async (values: InviteValues) => {
    setServerError(null);
    setSubmitting(true);
    try {
      await onSubmitMember(values);
      form.resetFields();
    } catch (err) {
      setServerError(err instanceof Error ? err.message : 'Request failed. Try again.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <Form<InviteValues>
      form={form}
      layout="vertical"
      initialValues={{ seatLimit: 5 }}
      // Validate on blur and submit so errors do not fire mid-keystroke.
      validateTrigger={['onBlur', 'onSubmit']}
      scrollToFirstError={{ focus: true }}
      requiredMark="optional"
      onFinish={handleFinish}
      style={{ maxWidth: 480 }}
    >
      {serverError && (
        <Form.Item>
          <Alert type="error" showIcon title={serverError} />
        </Form.Item>
      )}

      <Form.Item
        name="fullName"
        label="Full name"
        rules={[
          { required: true, whitespace: true, message: 'Enter a full name.' },
          { max: 80, message: 'Keep the name under 80 characters.' },
        ]}
      >
        <Input autoComplete="name" maxLength={80} />
      </Form.Item>

      <Form.Item
        name="email"
        label="Work email"
        rules={[
          { required: true, message: 'Enter a work email.' },
          { type: 'email', message: 'Enter a valid email address.' },
        ]}
      >
        <Input type="email" autoComplete="email" />
      </Form.Item>

      <Form.Item
        name="seatLimit"
        label="Seat limit"
        extra="1 to 500 seats per invite."
        rules={[
          { required: true, message: 'Enter a seat limit.' },
          {
            type: 'number',
            min: 1,
            max: 500,
            message: 'Enter a number between 1 and 500.',
          },
        ]}
      >
        <InputNumber
          min={1}
          max={500}
          precision={0}
          style={{ width: '100%', fontVariantNumeric: 'tabular-nums' }}
        />
      </Form.Item>

      <Form.Item>
        <Space>
          {/* Keep Submit enabled so users can trigger inline validation on click. */}
          <Button type="primary" htmlType="submit" loading={submitting}>
            Send invite
          </Button>
          <Button
            htmlType="button"
            onClick={() => {
              setServerError(null);
              form.resetFields();
            }}
          >
            Reset
          </Button>
        </Space>
      </Form.Item>
    </Form>
  );
}
```

**`Form.List` v6 change:** `onFinish` no longer includes unregistered child keys inside `Form.List`; remove `getFieldsValue({ strict: true })` workarounds copied from v5.

---

### Tutorial 2 — `Layout` + `Menu` + `Table` (`tabular-nums`, Row Selection, Pagination)

Uses `Layout.Sider` responsive collapse, `Menu` `items` (never children), `Table` `size="medium"` (not `"middle"`), `pagination.placement: ['bottomEnd']` (not `position`), `rowSelection` with live bulk count, and `fontVariantNumeric: 'tabular-nums'` on numeric columns and counts.

```tsx
'use client';

import { useState } from 'react';
import { AuditOutlined, TeamOutlined, FileTextOutlined } from '@ant-design/icons';
import { Button, Flex, Layout, Menu, Table, Tag, Typography } from 'antd';
import type { MenuProps, TableColumnsType, TableProps } from 'antd';

interface InvoiceRow {
  id: string;
  invoiceNo: string;
  account: string;
  status: 'paid' | 'pending' | 'overdue';
  amountCents: number;
  issuedAt: string;
}

const ROWS: InvoiceRow[] = [
  { id: '1', invoiceNo: 'INV-2041', account: 'Northwind Rail', status: 'paid', amountCents: 142500, issuedAt: '2026-12-02' },
  { id: '2', invoiceNo: 'INV-2042', account: 'Kestrel Freight', status: 'pending', amountCents: 88900, issuedAt: '2026-12-10' },
  { id: '3', invoiceNo: 'INV-2043', account: 'Alder Marine', status: 'overdue', amountCents: 230450, issuedAt: '2026-11-18' },
];

const NAV_ITEMS: MenuProps['items'] = [
  { key: 'invoices', icon: <FileTextOutlined />, label: 'Invoices' },
  { key: 'accounts', icon: <TeamOutlined />, label: 'Accounts' },
  { key: 'audit', icon: <AuditOutlined />, label: 'Audit Log' },
];

const STATUS_META: Record<InvoiceRow['status'], { color: string; label: string }> = {
  paid: { color: 'green', label: 'Paid' },
  pending: { color: 'gold', label: 'Pending' },
  overdue: { color: 'red', label: 'Overdue' },
};

const usd = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' });

export function InvoicesShell() {
  const [navKey, setNavKey] = useState('invoices');
  const [selectedRowKeys, setSelectedRowKeys] = useState<React.Key[]>([]);

  const columns: TableColumnsType<InvoiceRow> = [
    {
      title: 'Invoice',
      dataIndex: 'invoiceNo',
      key: 'invoiceNo',
      render: (value: string) => (
        <span style={{ fontVariantNumeric: 'tabular-nums' }}>{value}</span>
      ),
    },
    {
      title: 'Account',
      dataIndex: 'account',
      key: 'account',
    },
    {
      title: 'Status',
      dataIndex: 'status',
      key: 'status',
      render: (status: InvoiceRow['status']) => (
        <Tag variant="filled" color={STATUS_META[status].color}>
          {STATUS_META[status].label}
        </Tag>
      ),
    },
    {
      title: 'Amount',
      dataIndex: 'amountCents',
      key: 'amountCents',
      align: 'end',
      sorter: (a, b) => a.amountCents - b.amountCents,
      render: (cents: number) => (
        <span style={{ fontVariantNumeric: 'tabular-nums' }}>{usd.format(cents / 100)}</span>
      ),
    },
    {
      title: 'Issued',
      dataIndex: 'issuedAt',
      key: 'issuedAt',
      align: 'end',
      render: (date: string) => (
        <span style={{ fontVariantNumeric: 'tabular-nums' }}>{date}</span>
      ),
    },
  ];

  const rowSelection: TableProps<InvoiceRow>['rowSelection'] = {
    selectedRowKeys,
    onChange: (keys) => setSelectedRowKeys(keys),
  };

  return (
    <Layout style={{ minHeight: '100dvh' }}>
      <Layout.Sider breakpoint="lg" collapsedWidth={64} theme="light" width={220}>
        <Menu
          mode="inline"
          selectedKeys={[navKey]}
          items={NAV_ITEMS}
          onClick={({ key }) => setNavKey(key)}
        />
      </Layout.Sider>
      <Layout>
        <Layout.Header style={{ background: 'transparent', paddingInline: 24 }}>
          <Flex align="center" justify="space-between" style={{ height: '100%' }}>
            <Typography.Title level={4} style={{ margin: 0 }}>
              Invoices
            </Typography.Title>
            {selectedRowKeys.length > 0 && (
              <Flex align="center" gap="small">
                <span style={{ fontVariantNumeric: 'tabular-nums' }}>
                  {selectedRowKeys.length} selected
                </span>
                <Button onClick={() => setSelectedRowKeys([])}>Clear</Button>
              </Flex>
            )}
          </Flex>
        </Layout.Header>
        <Layout.Content style={{ padding: 24 }}>
          <Table<InvoiceRow>
            rowKey="id"
            size="medium"
            columns={columns}
            dataSource={ROWS}
            rowSelection={rowSelection}
            scroll={{ x: 'max-content' }}
            pagination={{
              placement: ['bottomEnd'],
              pageSize: 10,
              showTotal: (total) => (
                <span style={{ fontVariantNumeric: 'tabular-nums' }}>{total} rows</span>
              ),
            }}
          />
        </Layout.Content>
      </Layout>
    </Layout>
  );
}
```

---

### Tutorial 3 — `Modal` Confirm via `App.useApp()` + `Drawer` + Contextual `notification` / `message`

Shows errors inline inside the open `Drawer` (never corner toast inside a blocking overlay). Fires `message.success` / `notification.success` (`title`, not `message`) via `App.useApp()` **only after** closing the `Drawer` / resolving `modal.confirm`.

```tsx
'use client';

import { useState } from 'react';
import { Alert, App, Button, Drawer, Form, Input, Space } from 'antd';

interface KeyValues {
  label: string;
}

export function ApiKeyActions({
  keyId,
  initialLabel,
  onRename,
  onRevoke,
}: {
  keyId: string;
  initialLabel: string;
  onRename: (id: string, label: string) => Promise<void>;
  onRevoke: (id: string) => Promise<void>;
}) {
  // Must render inside <ConfigProvider><App>...</App></ConfigProvider>.
  const { message, modal, notification } = App.useApp();
  const [drawerOpen, setDrawerOpen] = useState(false);
  const [saving, setSaving] = useState(false);
  const [drawerError, setDrawerError] = useState<string | null>(null);
  const [form] = Form.useForm<KeyValues>();

  const handleSave = async (values: KeyValues) => {
    setDrawerError(null);
    setSaving(true);
    try {
      await onRename(keyId, values.label);
      setDrawerOpen(false);
      // Emit transient feedback only after the Drawer closes.
      message.success('Key label saved.');
    } catch (err) {
      // Keep errors inline inside the open Drawer instead of firing a corner toast.
      setDrawerError(err instanceof Error ? err.message : 'Save failed. Try again.');
    } finally {
      setSaving(false);
    }
  };

  const openRevokeConfirm = () => {
    modal.confirm({
      title: 'Revoke API key?',
      content: 'Clients using this key will receive 401 responses immediately.',
      okText: 'Revoke key',
      okButtonProps: { danger: true },
      cancelText: 'Cancel',
      mask: { closable: false, blur: false },
      onOk: async () => {
        try {
          await onRevoke(keyId);
          notification.success({
            title: 'API key revoked',
            description: `Key ${keyId} is no longer valid.`,
          });
        } catch (err) {
          // Let confirm close before emitting notification (never fire a corner toast
          // while a blocking modal stays open). Use declarative <Modal> + inline <Alert>
          // if the dialog must stay open on error.
          notification.error({
            title: 'Revocation failed',
            description: err instanceof Error ? err.message : 'Try again.',
          });
        }
      },
    });
  };

  return (
    <>
      <Space>
        <Button onClick={() => setDrawerOpen(true)}>Rename</Button>
        <Button danger onClick={openRevokeConfirm}>
          Revoke
        </Button>
      </Space>

      <Drawer
        title="Rename API key"
        placement="right"
        size="default"
        open={drawerOpen}
        destroyOnHidden
        mask={{ closable: true, blur: false }}
        onClose={() => {
          setDrawerError(null);
          setDrawerOpen(false);
        }}
        styles={{ body: { paddingBlock: 16 } }}
        footer={
          <Space style={{ display: 'flex', justifyContent: 'flex-end' }}>
            <Button onClick={() => setDrawerOpen(false)}>Cancel</Button>
            <Button type="primary" loading={saving} onClick={() => form.submit()}>
              Save label
            </Button>
          </Space>
        }
      >
        <Form<KeyValues>
          form={form}
          layout="vertical"
          initialValues={{ label: initialLabel }}
          onFinish={handleSave}
        >
          {drawerError && (
            <Form.Item>
              <Alert type="error" showIcon title={drawerError} />
            </Form.Item>
          )}
          <Form.Item
            name="label"
            label="Key label"
            rules={[{ required: true, whitespace: true, message: 'Enter a label.' }]}
          >
            <Input maxLength={64} />
          </Form.Item>
        </Form>
      </Drawer>
    </>
  );
}
```

---

## Verified v5 → v6 Deprecation Map

Old props warn in v6 and are slated for removal in v7.0:

| Component(s) | Deprecated | v6 Replacement |
|---|---|---|
| `Alert` | `message`, `closeIcon`, `closeText`, `onClose`, `afterClose` | `title`, `closable.closeIcon`, `closable.onClose`, `closable.afterClose` |
| `Notification` | `message`, `btn` | `title`, `actions` |
| `Modal` | `bodyStyle`, `maskStyle`, `destroyOnClose`, `maskClosable`, `focusTriggerAfterClose` | `styles.body`, `styles.mask`, `destroyOnHidden`, `mask.closable` (`6.3.0`), `focusable.focusTriggerAfterClose` (`6.2.0`) |
| `Drawer` | `headerStyle`, `bodyStyle`, `footerStyle`, `contentWrapperStyle`, `maskStyle`, `drawerStyle`, `styles.content`/`classNames.content`, `width`/`height`, `maskClosable`, `destroyOnClose` | `styles.header`/`body`/`footer`/`wrapper`/`mask`/`section`, `classNames.section`, `size`, `mask.closable` (`6.3.0`), `destroyOnHidden` |
| `Card` | `headStyle`, `bodyStyle`, `bordered`, `tab`, `size="default"` | `styles.header`, `styles.body`, `variant`, `label`, `size="medium"` |
| `Descriptions` | `children`, `labelStyle`, `contentStyle`, `size="default"\|"middle"` | `items`, `styles.label`, `styles.content`, `size="large"\|"medium"` |
| `Image` | `visible`, `onVisibleChange`, `wrapperStyle`, `maskClassName`, `rootClassName`, `toolbarRender` | `open`, `onOpenChange`, `styles.root`, `classNames.cover`, `classNames.root`, `actionsRender` |
| `Collapse` | `destroyInactivePanel`, `expandIconPosition`, `Panel.disabled` | `destroyOnHidden`, `expandIconPlacement`, `collapsible="disabled"` |
| `Dropdown` | `dropdownRender`, `destroyPopupOnHide`, `overlayClassName`, `overlayStyle`, `placement: xxxCenter`, `Dropdown.Button` | `popupRender`, `destroyOnHidden`, `classNames.root`, `styles.root`, `placement: xxx`, `Space.Compact + Dropdown + Button` |
| `Select`, `Cascader`, `AutoComplete`, `TreeSelect` | `dropdownMatchSelectWidth`, `dropdownStyle`, `dropdownClassName`, `popupClassName`, `dropdownRender`, `onDropdownVisibleChange`, `bordered`, `showArrow`, `suffixIcon` | `popupMatchSelectWidth`, `styles.popup.root`, `classNames.popup.root`, `popupRender`, `onOpenChange`, `variant`, `suffix={null}` (`6.7.0` `Select` `suffix`) |
| `Input`, `InputNumber` | `bordered`, `addonBefore`, `addonAfter` | `variant`, `Space.Compact` |
| `Tabs` | `Tabs.TabPane`, `tabPosition`, `destroyInactiveTabPane`, `popupClassName`, `indicatorSize` | `items`, `tabPlacement`, `destroyOnHidden`, `classNames.popup`, `indicator={{ size }}` |
| `Table` | `size="middle"`, `pagination.position`, `onSelectInvert`/`All`/`Multiple`/`None`, `filterDropdownOpen`, `onFilterDropdownOpenChange`, `filterCheckall` | `size="medium"`, `pagination.placement`, `onChange`, `filterDropdownProps.open`/`onOpenChange`, `locale.filterCheckAll` |
| `Tag` | `bordered={false}`, `color="xxx-inverse"` | `variant="filled"`, `variant="solid"` |
| `Space`, `Divider`, `Steps`, `Splitter` | `direction` (`Space`/`Steps`), `layout` (`Splitter`), `type` (`Divider`), `split` (`Space`) | `orientation`, `separator` (`Space`) |
| `Spin` | `tip`, `wrapperClassName`, `size="default"` | `description` (`6.3.0`), `classNames.root`, `size="medium"` (`6.3.2`) |
| `Statistic` | `valueStyle`, `<Statistic.Countdown />` | `styles.content`, `<Statistic.Timer type="countdown" />` |
| `Timeline` | `Timeline.Item`, `position`/`mode=left\|right`, `label`, `children`, `dot`, `pending`, `pendingDot` | `items`, `placement`/`mode=start\|end`, `title`, `content`, `icon`, `items` (`loading`/`icon`) |
| `Tooltip` | `overlayStyle`, `overlayInnerStyle`, `overlayClassName`, `destroyTooltipOnHide` | `styles.root`, `styles.container`, `classNames.root`, `destroyOnHidden` |
| `Progress` | `strokeWidth`, `width`, `trailColor`, `gapPosition`, `size="default"` | `size`, `railColor`, `gapPlacement`, `size="medium"` |
| `Slider` | `handleStyle`, `trackStyle`, `railStyle`, `onAfterChange`, `tipFormatter`, `tooltipVisible`, `tooltipPlacement` | `styles.handle`/`track`/`rail`, `onChangeComplete`, `tooltip.formatter`/`open`/`placement` |
| `Avatar`, `Badge` | `size="default"` | `size="medium"` (`6.3.0` / `6.3.2`) |
| `Button`, `BackTop`, `List` | `iconPosition`, `Button.Group`, `BackTop`, `List` | `iconPlacement`, `Space.Compact`, `FloatButton.BackTop`, `Listy` (`6.6.0`) |

---

## `WRONG -> RIGHT` Agent Mistakes

| WRONG | RIGHT | Why |
|---|---|---|
| `import { message } from 'antd'; message.success('Saved');` | `const { message } = App.useApp(); message.success('Saved');` | Static methods render outside `ConfigProvider`, dropping dark theme, custom tokens, locale, and CSS vars. |
| `import '@ant-design/v5-patch-for-react-19';` on `antd@6` | Remove the package and import | `antd@6` supports React 18 and 19 natively; patch package is v5-only. |
| `antd@6` + `@ant-design/icons@5` (or mismatched `@ant-design/cssinjs@1`) | `antd@6` + `@ant-design/icons@6` + matching `@ant-design/cssinjs@2` | Icons v6 is incompatible with v5 and mismatched `cssinjs` splits style context. |
| `<Modal visible={open} destroyOnClose bodyStyle={{ padding: 16 }} />` | `<Modal open={open} destroyOnHidden styles={{ body: { padding: 16 } }} />` | `visible`, `destroyOnClose`, and `*Style` props are deprecated/removed across v5/v6. |
| `<Drawer width={480} drawerStyle={{ padding: 0 }} />` | `<Drawer size={480} styles={{ section: { padding: 0 } }} />` | `width`/`height` → `size`; `drawerStyle` & `styles.content` → `styles.section`. |
| `<Alert message="Failed" />` / `notification.error({ message: 'Err', btn })` | `<Alert title="Failed" />` / `notification.error({ title: 'Err', actions })` | v6 renamed `message` → `title` on both `Alert` and `Notification`, and `btn` → `actions`. |
| `<App component={false}>{children}</App>` | `<App>{children}</App>` | v6 CSS variables require a host DOM element on `App`; `component={false}` drops `.ant-app` styles and warns. |
| `<ConfigProvider theme={isCustom ? customTheme : undefined}>` | `<ConfigProvider theme={isCustom ? customTheme : {}}>` | Flipping `theme` between `undefined` and an object alters Provider tree depth and remounts children. |
| `<Select.Option>` or `<Typography.Text>` inside Next.js App Router RSC | `'use client'` file or direct sub-path import | Next.js App Router RSC rejects dotted sub-component property access. |
| `<StyleProvider layer>` + `import 'antd/dist/antd.css'` (`zeroRuntime: true`) | `@import url(antd.css) layer(antd);` after `@layer` order declaration | Unlayered `antd.css` overrides layered rules and breaks specificity control. |
| `<ConfigProvider theme={{ components: { Select: { selectorBg: '#f5f5f5' } } }}>` | Verify on installed `6.x` minor (or use `colorBgContainer` / `styles.root`) | `6.0.0` regression (`#56011`, closed) fell back to `colorBgContainer` on `outlined`/`underlined` variants. |
| `<Table size="middle" pagination={{ position: ['bottomRight'] }} />` | `<Table size="medium" pagination={{ placement: ['bottomEnd'] }} />` | Size unification (`6.3.x`) and logical `placement` replace `middle` and `position`. |
| `<Button type="primary" htmlType="submit" disabled={!isValid}>Save</Button>` | `<Button type="primary" htmlType="submit" loading={submitting}>Save</Button>` | Disabled Submit hides why the form cannot be submitted; validate inline on submit. |
| Calling `message.error()` while a `<Modal>` or `<Drawer>` is open | Render `<Alert type="error" title={err} />` inside the overlay; toast only after close | Corner toasts outside blocking overlays break focus/spatial proximity and get clipped or missed. |
| `<Modal maskClosable={false} />` / `focusTriggerAfterClose` | `<Modal mask={{ closable: false }} focusable={{ focusTriggerAfterClose: true }} />` | Replaced in `6.2.0–6.3.0`; old props emit deprecation warnings. |
| Keeping `Form.disabled` expecting `<Segmented disabled>` | Pass `disabled` directly to `<Segmented>` | `Segmented` is classified as Data Display and ignores parent `<Form disabled>`. |

---

## Source URL Index

- Core docs: https://ant.design/llms.txt · https://ant.design/llms-semantic.md · https://ant.design/design.md · https://ant.design/changelog.md · https://raw.githubusercontent.com/ant-design/ant-design/master/package.json
- Guides & issues: https://ant.design/docs/react/getting-started.md · https://ant.design/docs/react/migration-v6.md · https://ant.design/docs/react/customize-theme.md · https://ant.design/docs/react/compatible-style.md · https://ant.design/docs/react/use-with-next.md · https://ant.design/docs/react/cli.md · https://ant.design/docs/blog/why-not-static.md · https://ant.design/docs/blog/v5-ood.md · https://github.com/ant-design/ant-design/issues/56011
- General / Layout / Navigation / Other: https://ant.design/components/overview.md · https://ant.design/components/button.md · https://ant.design/components/float-button.md · https://ant.design/components/icon.md · https://ant.design/components/typography.md · https://ant.design/components/divider.md · https://ant.design/components/flex.md · https://ant.design/components/grid.md · https://ant.design/components/layout.md · https://ant.design/components/masonry.md · https://ant.design/components/space.md · https://ant.design/components/splitter.md · https://ant.design/components/anchor.md · https://ant.design/components/breadcrumb.md · https://ant.design/components/dropdown.md · https://ant.design/components/menu.md · https://ant.design/components/pagination.md · https://ant.design/components/steps.md · https://ant.design/components/tabs.md · https://ant.design/components/affix.md · https://ant.design/components/app.md · https://ant.design/components/border-beam.md · https://ant.design/components/config-provider.md
- Data Entry: https://ant.design/components/auto-complete.md · https://ant.design/components/cascader.md · https://ant.design/components/checkbox.md · https://ant.design/components/color-picker.md · https://ant.design/components/date-picker.md · https://ant.design/components/form.md · https://ant.design/components/input.md · https://ant.design/components/input-number.md · https://ant.design/components/mentions.md · https://ant.design/components/radio.md · https://ant.design/components/rate.md · https://ant.design/components/select.md · https://ant.design/components/slider.md · https://ant.design/components/switch.md · https://ant.design/components/time-picker.md · https://ant.design/components/transfer.md · https://ant.design/components/tree-select.md · https://ant.design/components/upload.md
- Data Display: https://ant.design/components/avatar.md · https://ant.design/components/badge.md · https://ant.design/components/calendar.md · https://ant.design/components/card.md · https://ant.design/components/carousel.md · https://ant.design/components/collapse.md · https://ant.design/components/descriptions.md · https://ant.design/components/empty.md · https://ant.design/components/image.md · https://ant.design/components/list.md · https://ant.design/components/listy.md · https://ant.design/components/popover.md · https://ant.design/components/qr-code.md · https://ant.design/components/segmented.md · https://ant.design/components/statistic.md · https://ant.design/components/table.md · https://ant.design/components/tag.md · https://ant.design/components/timeline.md · https://ant.design/components/tooltip.md · https://ant.design/components/tour.md · https://ant.design/components/tree.md
- Feedback: https://ant.design/components/alert.md · https://ant.design/components/drawer.md · https://ant.design/components/message.md · https://ant.design/components/modal.md · https://ant.design/components/notification.md · https://ant.design/components/popconfirm.md · https://ant.design/components/progress.md · https://ant.design/components/result.md · https://ant.design/components/skeleton.md · https://ant.design/components/spin.md · https://ant.design/components/watermark.md
- Semantic DOM: https://ant.design/components/modal/semantic.md · https://ant.design/components/drawer/semantic.md · https://ant.design/components/button/semantic.md · https://ant.design/components/input-number/semantic.md · https://ant.design/components/select/semantic.md · https://ant.design/components/table/semantic.md · https://ant.design/components/menu/semantic.md · https://ant.design/components/form/semantic.md · https://ant.design/components/layout/semantic.md · https://ant.design/components/listy/semantic.md · https://ant.design/components/input/semantic_input.md · https://ant.design/components/input/semantic_textarea.md · https://ant.design/components/input/semantic_otp.md
