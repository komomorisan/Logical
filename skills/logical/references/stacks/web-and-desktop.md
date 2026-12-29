# Web, Desktop & Terminal Stacks

Load-on-demand guide for public/content sites, web apps and admin, SSR/local-first data, desktop apps, and CLI/TUI. Official docs and upstream repositories checked 2026-12-28; no version numbers or volatile rankings are asserted. Confirm current releases, licenses, advisories, platform rules, and runtime minimums at adoption.

**Companions:** [framework-mappings.md](../framework-mappings.md) (translate UI intent into a chosen framework's components) · [open-source-ui-kits.md](../open-source-ui-kits.md) (catalog and one matching `ui-kits/*.md` manual) · [component-catalog.md](../component-catalog.md) (pending/offline/conflict states) · [accessibility-semantics.md](../accessibility-semantics.md) · [runtime-verification.md](../runtime-verification.md).

**Precedence:** Existing user artifacts win. Inspect `package.json`/lockfiles, manifests, router/framework config, `components.json`, `Cargo.toml`, `go.mod`, `pyproject.toml`, `*.csproj`, `pubspec.yaml`, `src-tauri/`/`tauri.conf.*`, Forge config, signing targets, and deploy config before choosing. Keep the repo's named stack, router, UI kit, parser/TUI framework, and package manager; extend existing projects and use official generators only for greenfield work. If the user names a stack, optimize within it and name the constraint that would justify an alternative. Use one primitive base and one UI kit per app.

---

## 1. Public Content Sites and Docs

**Default:** content-led marketing/docs/blog/portfolio → **Astro**, with **Starlight** for docs. Keep an existing framework/server backend and use its static/prerender path instead of adding Astro. No Node toolchain and mostly content → **Hugo**.

| Pick | Use when | Official start / kit | Constraints |
|---|---|---|---|
| **Astro + Starlight** | Content-first site, selective interactivity, docs, mixed React/Vue/Svelte islands | `npm create astro@latest`; `npm create astro@latest -- --template starlight`; existing Astro: `npx astro add starlight`. Use the existing web kit inside islands | Server-first MPA with zero client JS by default; no server-side reactivity; interactivity is opt-in islands; on-demand rendering needs an adapter/runtime. Review islands, search, theme nav, and copy controls for keyboard/focus/semantics |
| **Hugo** | Large content/blog, minimal JS, single binary, Go templates acceptable | [Install/docs](https://gohugo.io/) and [theme directory](https://themes.gohugo.io/); no bundled component kit | No Node runtime; app-like widgets need added JS; theme maintenance and accessibility vary—audit the theme, not its demo |
| **Existing React/Vue/Svelte framework** | Site is already Next.js, SvelteKit, or Nuxt; SSR/auth/dynamic content needed | Use the official generator/current config and existing UI kit. Next static export; SvelteKit `adapter-static`/prerender; Nuxt SSG/SSR via Nitro | Next static export drops cookies, headers, redirects, rewrites, Server Actions, ISR, and default image optimization ([limits](https://nextjs.org/docs/app/guides/static-exports)). SvelteKit/Nuxt keep SSR but need a server runtime and adapter choice |

Keep existing Eleventy projects; the project is now [Build Awesome](https://www.11ty.dev/blog/build-awesome/), but prefer Astro/Hugo/existing frameworks for greenfield work rather than an unreleased line ([docs](https://www.11ty.dev/docs/)).

**Official discovery:** [Astro install](https://docs.astro.build/en/install-and-setup/) · [Astro themes](https://astro.build/themes/) · [Astro examples](https://github.com/withastro/astro/tree/main/examples) · [Starlight docs](https://starlight.astro.build/) · [Hugo themes](https://themes.gohugo.io/) · [Hugo themes repo](https://github.com/gohugoio/hugoThemes).

**Accessibility:** static/prerendered HTML is the safest baseline, but islands, navigation, search dialogs, and copy buttons still need keyboard/focus testing per [accessibility-semantics.md](../accessibility-semantics.md) and [runtime-verification.md](../runtime-verification.md).

---

## 2. Web Apps, Admin, and Local-First Data

- **Public SSR/product app:** keep the existing full-stack framework. Greenfield React without another constraint → **React Router framework mode**; choose **Next.js App Router** when its App Router/Server Components model is wanted. Vue → **Nuxt**; Svelte → **SvelteKit**.
- **Login-gated internal admin:** an SPA is usually enough; add SSR for public pages, SEO, or server-first data needs.
- **React CRUD console:** **React-admin** when Material UI is acceptable; **Refine** when headless CRUD wiring over an existing UI kit matters more than a turnkey shell.
- **Existing HTML/server-rendered backend:** stay on the server-template/HTMX path in [framework-mappings.md](../framework-mappings.md); do not add a React admin framework just for CRUD.

| Pick | Official start | Constraints |
|---|---|---|
| **React Router framework mode** | `npx create-react-router@latest <app>` ([install](https://reactrouter.com/start/framework/installation)); use the kit manual | Framework mode wraps Data Mode loaders/actions/pending states with routes, code splitting, and SPA/SSR/static strategies, at the cost of less architectural control ([modes](https://reactrouter.com/start/modes)) |
| **Next.js App Router** | `npx create-next-app@latest` ([CLI docs](https://nextjs.org/docs/app/api-reference/cli/create-next-app)); use the kit manual | Keep server-only code behind server boundaries; static export removes server features; self-hosting is an operational commitment |
| **SvelteKit / Nuxt** | `npx sv create <app>` ([SvelteKit](https://svelte.dev/docs/kit/creating-a-project)) / `npm create nuxt@latest <app>` ([Nuxt](https://nuxt.com/docs/4.x/getting-started/installation)); use the kit manual | SvelteKit chooses an adapter ([project types](https://svelte.dev/docs/kit/project-types)); Nuxt uses Nitro presets ([deployment](https://nuxt.com/docs/4.x/getting-started/deployment)). Don't use an SPA shell for public content without measuring SEO/performance cost |
| **React-admin** | `npm create react-admin@latest <app> -- --interactive` ([generator](https://marmelab.com/react-admin/CreateReactAdmin.html)); load the [MUI manual](../ui-kits/mui.md) for overrides | Opinionated Material admin shell; data/auth providers and custom screens still need work; verify custom tables/forms |
| **Refine** | Official templates via `create refine-app` ([docs](https://refine.dev/docs/)); use the matching kit manual | More wiring than a turnkey admin; verify release cadence and starter freshness before adopting |

**Discovery:** [React-admin examples](https://github.com/marmelab/react-admin/tree/master/examples) · [Refine examples](https://github.com/refinedev/refine/tree/main/examples) · [Next.js examples](https://github.com/vercel/next.js/tree/canary/examples) · [UI-kit catalog](../open-source-ui-kits.md).

### SSR vs. local-first

| Need | Default | Boundary / alternative | Official source |
|---|---|---|---|
| No offline writes | Server-authoritative app with optimistic UI, autosave, retries | Do not add a sync engine | — |
| Collaborative document offline | **Yjs** document CRDT + `y-indexeddb` + a provider such as `y-websocket` | App still owns auth, server persistence, permissions, deletion, schema, and attachments; Yjs is document merging, not a SQL backend | [Yjs](https://github.com/yjs/yjs) · [y-indexeddb](https://docs.yjs.dev/ecosystem/database-provider/y-indexeddb) · [y-websocket](https://docs.yjs.dev/ecosystem/connection-provider/y-websocket) |
| Offline relational writes to Postgres | **PowerSync**: local SQLite, Sync Streams, blocking FIFO upload queue, `uploadData()` backend integration, JWT auth | Needs client schema and a backend endpoint validating/applying mutations. Open Edition service is Apache-2.0; Cloud and Enterprise Self-Hosted are commercial/closed editions—verify terms | [Architecture](https://docs.powersync.com/architecture/client-architecture) · [Licensing](https://powersync.com/legal/licensing-terms) · [service](https://github.com/powersync-ja/powersync-service) · [JS SDK](https://github.com/powersync-ja/powersync-js) |
| Live Postgres reads; writes already go through an API | **ElectricSQL** read-path sync via logical replication and shapes; own write API/optimistic layer | Electric provides no write-path sync; embedded-db write patterns add client schema/rollback complexity | [Writes guide](https://electric.ax/docs/guides/writes) · [repo](https://github.com/neondatabase/electric) |
| Evaluating Zero as “local-first” | — | Rocicorp's docs say Zero is not local-first; it is a client-server sync layer with authoritative Postgres | [When to use Zero](https://zero.rocicorp.dev/docs/when-to-use) |

**Browser/cache caveats:** local-first is a data architecture, not a cache flag. Browser storage is origin-scoped and subject to quotas, eviction, private-browsing limits, and multi-tab/worker contention; IndexedDB/OPFS/service-worker caches are not automatically a durable backup. Treat HTTP/service-worker caches as delivery caches, not editable application state. A PWA/offline shell is an enhancement, not a durable store or a universal background-sync guarantee; test install/update/cache behavior on target browsers. Define schema migrations, conflict rules, partial replication, attachment handling, authorization, server-side validation, export/backup/restore, and observability before shipping. SSR/SPA selection does not remove these obligations.

**Admin/local-first accessibility and operations:** semantic forms/tables, announced pending/offline/sync/conflict states, and keyboard-reachable controls remain required; see [component-catalog.md](../component-catalog.md), [accessibility-semantics.md](../accessibility-semantics.md), and [runtime-verification.md](../runtime-verification.md).

---

## 3. Desktop: Windows, macOS, Linux

**Default:**
- **Existing web UI, all three OS:** **Tauri** for smaller footprint and OS WebViews; **Electron** when consistent Chromium rendering, Node/native addons, or Chromium debugging matter more than installer/RAM size.
- **Single OS or deep platform fidelity:** native toolkit—WinUI 3/Windows App SDK, SwiftUI/AppKit, GTK 4/libadwaita. Do not put a web shell where OS integration/native controls are the product.
- **Native macOS development:** open the [Apple-native guide](../apple-native-development.md) and read the linked local Apple HIG and Swift/SwiftUI references.
- **One custom UI across desktop and mobile:** **Flutter**; for an existing .NET/XAML, C++/QML, or Kotlin/JVM team, use **Avalonia**, **Qt**, or **Compose Multiplatform** rather than switching languages.

| Pick | Official start / component kit | Constraints, packaging, accessibility |
|---|---|---|
| **Tauri** | `npm create tauri-app@latest` (also Cargo/Bash paths); bring a web kit from [open-source-ui-kits.md](../open-source-ui-kits.md) | Uses WebView2 (Windows), WKWebView (macOS), WebKitGTK (Linux), not bundled Chromium: engine differences and Linux WebKitGTK deps need testing; installers are small because WebViews are not shipped, but code signing and a signed updater remain. Web UI accessibility depends on each OS WebView bridge—test semantics/focus per OS. [repo](https://github.com/tauri-apps/tauri) MIT OR Apache-2.0 · [process model](https://v2.tauri.app/concept/process-model/) · [distribute](https://tauri.app/distribute/) · [updater](https://v2.tauri.app/plugin/updater/) |
| **Electron** | `npx create-electron-app@latest <app>` (Electron Forge); bring an existing web kit | Bundles Chromium + Node: larger installers/memory than system-WebView shells; track Chromium security updates. Forge covers packaging/signing; verify OSS auto-update service/code-signing constraints. Chromium exposes an accessibility tree, but correct DOM/ARIA and screen-reader testing are still required. [Electron](https://github.com/electron/electron) MIT · [Forge](https://github.com/electron/forge) MIT · [security](https://www.electronjs.org/docs/latest/tutorial/security) · [accessibility](https://www.electronjs.org/docs/latest/tutorial/accessibility) · [Forge start](https://forge.electronjs.org/getting-started) |
| **Flutter** | `flutter create`; `flutter build windows` / `macos` / `linux`; built-in Material and Cupertino widgets | Draws its own UI: pixel-consistent, but not OS-native controls; desktop plugin coverage and platform channels vary. Build/package/sign/update per OS. Widgets expose a semantics tree; add `Semantics` labels and test desktop screen readers. [repo](https://github.com/flutter/flutter) BSD-3-Clause · [desktop guide](https://docs.flutter.dev/platform-integration/desktop) · [assistive tech](https://docs.flutter.dev/ui/accessibility/assistive-technologies) |
| **Native per OS** | Windows: WinUI 3 via [Windows App SDK](https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/) / Visual Studio templates. macOS: [SwiftUI](https://developer.apple.com/swiftui/get-started). Linux: [GTK 4](https://docs.gtk.org/gtk4/getting_started.html) + libadwaita. Built-in OS controls | Highest native fidelity and direct platform APIs, but N codebases for N OSes and separate packaging/signing/update paths. Native accessibility APIs exist; custom controls, labels, focus order, and screen-reader behavior still need testing. Platform SDK terms apply separately |

**Stack-matched non-web UI:**
- **Avalonia (.NET/XAML):** `dotnet new install Avalonia.Templates`, then `dotnet new avalonia.mvvm -o MyApp`. Built-in controls/themes; self-contained publishing; accessibility via automation peers mapped to Windows UIA, macOS NSAccessibility, and Linux AT-SPI2. MIT. [Start](https://docs.avaloniaui.net/docs/get-started/install-avalonia) · [accessibility](https://docs.avaloniaui.net/docs/app-development/accessibility) · [repo](https://github.com/AvaloniaUI/Avalonia).
- **Qt (C++/QML, Python bindings):** Qt Online Installer + Qt Creator/CMake templates. Qt Widgets for conventional desktop; Qt Quick for new dynamic UIs (Qt's recommendation); kit is built-in Widgets or Qt Quick Controls. Accessibility uses the `Accessible` type for Qt Quick. Licensing is module-specific: open-source Qt is primarily LGPLv3, some modules are GPLv3-only or carry other terms, commercial licensing is available—verify modules and linking before shipping. [Install](https://doc.qt.io/qt-6/get-and-install-qt.html) · [licensing](https://doc.qt.io/qt-6/licensing.html) · [accessibility](https://doc.qt.io/qt-6/accessible-qtquick.html).
- **Compose Multiplatform (Kotlin/JVM):** Gradle `nativeDistributions` emits `.dmg`, `.msi`, `.deb`, etc.; reuse Android/KMP code. Apache-2.0. Verify target platform support and native accessibility semantics/testing. [repo](https://github.com/JetBrains/compose-multiplatform) · [native distributions](https://www.jetbrains.com/help/kotlin-multiplatform-dev/compose-native-distribution.html).

### Creative desktop

- **Apple-only professional creative app:** SwiftUI + AppKit interop + Metal; use native documents/windows/menus, drag-and-drop, shortcuts, and GPU rendering. Electron is an alternative only when reusing a web editor outweighs native depth.
- **Cross-platform creative/design app:** Electron + React/TypeScript with one dedicated canvas/GPU surface (not a DOM node per object), or Tauri if every target WebView passes canvas/media/input tests. Keep Electron isolation/sandboxing enabled and never expose Node to untrusted content; Tauri capabilities are deny-by-default unless granted.
- **Canvas accessibility:** provide an accessible parallel structure—keyboard-navigable labeled layers/outlines, visible focus, standard menus/shortcuts, and non-color selection cues—and test keyboard-only and screen-reader workflows.
- **Store/packaging constraint:** Mac App Store rules restrict downloading/installing code or resources that add functionality; decide direct download vs. store before designing plugins/dynamic content, and verify code signing/notarization/update paths ([App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)).

**Discovery:** [awesome-tauri](https://github.com/tauri-apps/awesome-tauri) · [awesome-electron](https://github.com/sindresorhus/awesome-electron) · [flutter/samples](https://github.com/flutter/samples) · [awesome-avalonia](https://github.com/AvaloniaCommunity/awesome-avalonia). Treat lists as leads, not endorsements; verify each project's license and maintenance.

**Release checklist:** sign/notarize per platform, sign update metadata, test clean-machine installs on each supported OS/architecture, and test the minimum system WebView/runtime (especially Linux WebKitGTK). Web shells inherit DOM semantics but rely on the WebView-to-OS bridge; Avalonia/Qt/Flutter require explicit semantics/automation metadata; native toolkits still need labels and focus tests. Use [runtime-verification.md](../runtime-verification.md) for web checks and manual OS screen-reader tests for the shell.

### Host, shell, and service constraints

- **Keep supplied executable/args intact.** Run provided commands in the intended shell or argv form; don't re-split or translate quoting between PowerShell, cmd, and POSIX shells. PowerShell native-argument parsing, cmd quoting, and POSIX quoting differ; `--%` is Windows-only and stops PowerShell interpretation of remaining arguments. PATH/env syntax differs: PowerShell `$Env:PATH`, cmd `%PATH%`/`set`, POSIX `$PATH`; Windows uses `;` between PATH entries and POSIX uses `:`. Do not assume tool versions or cross-host parity; test on the target host. [PowerShell parsing](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_parsing) · [environment variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables) · [cmd `set`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/set_1) · [POSIX shell](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html).
- **Windows service only when needed.** Prefer a normal host process or headless CLI; create a Windows service only for SCM-managed startup/lifecycle, using the official `sc.exe create` or PowerShell `New-Service` path with appropriate privileges. Verify service binary path, account, start/stop behavior, and logs. [Service Control Manager](https://learn.microsoft.com/en-us/windows/win32/services/service-control-manager) · [sc.exe create](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sc-create) · [New-Service](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/new-service).
- **macOS/BSD is not GNU/Linux.** Don't rely on GNU-only flags/extensions in build or install scripts; use POSIX-portable forms or test on the actual macOS/BSD host/target. [POSIX utilities](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap03.html) · [GNU coreutils manual](https://www.gnu.org/software/coreutils/manual/coreutils.html).
- **Apple build/sign host.** Xcode/xcodebuild archive, export, signing, and notarization require macOS; use a provisioned Mac or approved macOS CI only when authorized—not a Linux substitute. [Apple Xcode requirements](https://developer.apple.com/xcode/system-requirements) · [distribution signing](https://developer.apple.com/documentation/xcode/creating-distribution-signed-code-for-the-mac) · [notarization](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution).
- **No implicit privilege, container, GUI, or spend.** Prefer repo-local approved tooling, a host process, headless CLI, and authorized local resources; don't require admin/root, containers, or GUI-only steps, and never start paid provisioning implicitly.

---

## 4. CLI and TUI

**Rule:** stay in the repository's language and use one established parser/TUI framework. Compiled Go/Rust is a distribution convenience, not a requirement. One-shot commands stay plain CLI; add a TUI only for a persistent, keyboard-first workflow that benefits from panes, tables, or forms over SSH/terminal.

### CLI

| Stack | Default | Lighter alternative | Official start / docs |
|---|---|---|---|
| **Node/TypeScript** | **Commander** for subcommands, options, usage errors, generated help | `node:util` `parseArgs` for tiny dependency-free tools | `npm init` + [Commander](https://commander.js.org/) / [parseArgs](https://nodejs.org/api/util.html#utilparseargsconfig) |
| **Go** | **Cobra** for subcommands, POSIX flags, completions, man pages, docs generation | stdlib `flag` for tiny tools | `go install github.com/spf13/cobra-cli@latest`, then `cobra-cli init`; [docs](https://cobra.dev/) · [cobra-cli](https://github.com/spf13/cobra-cli) |
| **Rust** | **clap** derive API for typed args, help, and usage errors | No extra framework for a single-command tool | `cargo new` + [clap docs](https://docs.rs/clap/latest/clap/) |
| **Python** | **Typer** for typed commands, help, completion | `argparse` for tiny commands; **Click** for command-group API | [Typer](https://typer.tiangolo.com/) · [Click](https://click.palletsprojects.com/) |

Cobra's `cobra-cli` is the CLI-specific scaffold; others start from the normal language project plus docs. Do not invent generator commands.

### TUI

| Stack | Default | Official start / component kit | Key constraints |
|---|---|---|---|
| **Go** | **Bubble Tea** (Model-Update-View) + **Bubbles** components + **Lip Gloss** styling; **Huh** for forms | Start from the [Bubble Tea README](https://github.com/charmbracelet/bubbletea) and linked component docs/examples; no official project generator verified | Keep rendering pure; test resize, focus, terminal restoration. Sibling packages are separate release trains—verify compatible modules. [Bubbles](https://github.com/charmbracelet/bubbles) · [Lip Gloss](https://github.com/charmbracelet/lipgloss) · [Huh](https://github.com/charmbracelet/huh) |
| **Rust** | **Ratatui** + built-in widgets | `cargo generate ratatui/templates` after installing `cargo-generate`; [widget docs](https://ratatui.rs/) | Immediate mode gives control, but you own event/state structure, text wrapping, and focus. Verify generated dependencies. [repo](https://github.com/ratatui/ratatui) · [templates](https://github.com/ratatui/templates) |
| **Python** | **Textual** app + built-in widgets and Textual CSS | Minimal `App`; [widget gallery](https://textual.textualize.io/widget_gallery/); `textual run`/`textual serve` | No official scaffold verified. Browser serving does not make it a semantic web app—test terminal and browser separately. Python runtime/packaging needed. [repo](https://github.com/Textualize/textual) |
| **TypeScript/Node** | **Ink** React renderer + built-in `Box`/`Text` and input hooks | [Ink repo](https://github.com/vadimdemedes/ink); `npx create-ink-app` exists, but inspect/upgrade generated deps; `@inkjs/ui` maintenance is quiet—don't default to it for greenfield | Flexbox-in-terminal has terminal limits; Node runtime needed; test non-interactive fallback separately. [create-ink-app](https://github.com/vadimdemedes/create-ink-app) |

**CLI/TUI constraints and accessibility:** generate `--help`, return stable exit codes, write data to stdout and diagnostics to stderr, support non-TTY/plain output, and honor `NO_COLOR`. Include a non-interactive CLI/JSON path for automation and assistive setups; do not make a TUI the only way to automate. Terminal emulators expose a text grid/cursor rather than semantic roles, labels, and live regions, and screen-reader behavior varies by terminal. Use plain-text labels (not icons alone), never color-only state, full keyboard operation, an explicit quit key, and resize/minimum-size handling. Test Windows console and POSIX behavior if claiming cross-platform support.

**Distribution:** Go/Rust binaries are simplest; Node/Python need a runtime or packaging step, and Python packaging depends on the target environment.

**Discovery:** [CLI Guidelines](https://github.com/cli-guidelines/cli-guidelines) · [awesome-cli-apps](https://github.com/agarrharr/awesome-cli-apps) · [awesome-tuis](https://github.com/rothgar/awesome-tuis) · [awesome-ratatui](https://github.com/ratatui/awesome-ratatui) · [charm-in-the-wild](https://github.com/charm-and-friends/charm-in-the-wild). Directories are leads; verify each project's license and activity.

---

## 5. Adoption Check

1. Reuse the existing artifact/stack and packaging path; record any new choice with constraints, rejected alternative, license terms, and runnable build/test or rendered checks.
2. Verify upstream source, license, maintenance, security policy, transitive dependencies, and current docs/registry before installing; pin from manifests/lockfiles rather than guessing numbers.
3. Prove the risky surface: SSR/static export limits, browser storage/offline/conflict behavior, WebView/runtime minimums, clean-machine installs/updates, and keyboard/screen-reader workflows on the actual targets.
