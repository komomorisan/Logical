# Stack Selection Router

Skim-first entry point for choosing or confirming a project stack. Load **one** domain page below—only the page matching the work—and only after checking the user's named choice and the existing repo.

**Domain pages (load on demand):**
- [stacks/web-and-desktop.md](./stacks/web-and-desktop.md) — web apps, SSR/static sites, PWAs, desktop shells. Load for client/web/desktop product shape, rendering, or distribution choices.
- [stacks/mobile-and-specialty.md](./stacks/mobile-and-specialty.md) — native/cross-platform mobile and specialist targets. Load for app-store, device, or non-web client constraints.
- [stacks/backend-and-data.md](./stacks/backend-and-data.md) — APIs, workers/jobs, storage, analytics/ML, deploy, observability, automation. Load for server-side or data-platform decisions.

**UI companions (do not duplicate, do not use to pick a stack):**
- [apple-native-development.md](./apple-native-development.md) — for Swift, SwiftUI, UIKit, or AppKit, read the matching Apple docs before implementation.
- [framework-mappings.md](./framework-mappings.md) — load after a stack/framework is chosen, to translate UI intent into its native components and contracts.
- [open-source-ui-kits.md](./open-source-ui-kits.md) — load after stack/framework and accessibility needs are known; then load only the **one** matching `ui-kits/*.md` manual.

**Related disciplines:** [development-workflow.md](./development-workflow.md) (ADR/migration/CI), [accessibility-semantics.md](./accessibility-semantics.md), [code-quality-and-security.md](./code-quality-and-security.md).

---

## Operating Flow

1. **Honor the user first.** A named stack, framework, database, cloud, runtime, or exact official artifact wins. Optimize within it; do not swap a working choice for a default. Ask only if a genuinely consequential constraint conflicts with the named choice.
2. **Inspect before recommending.** Read existing manifests and lockfiles (`package.json`, lockfile, `requirements.txt`/`pyproject.toml`, `go.mod`, `Cargo.toml`, `Gemfile`, `pubspec.yaml`, `Podfile`, Gradle files, `.csproj`, container/CI files), platform targets, folder conventions, and deploy config. Reuse what the repo already uses.
3. **Identify hard fit constraints.** Distribution/store/channel rules, cross-platform and native-feature needs, accessibility/legal obligations, offline/sync behavior, storage/data residency and tenancy, licensing (copyleft, paid tiers, component licenses), ops/team capacity, and ownership boundaries (what stays in-repo, what leaves the trust boundary). Separate true blockers from preferences.
4. **Pick one established default.** Choose one mainstream, maintained option that satisfies the hard constraints. Add **one** viable alternative only when a hard constraint rules out the default or a real product fork requires it. Do not introduce a new dependency or framework solely to fit a chart, trend, radar, or comparison table.
5. **Verify current primary sources.** Check official docs, the official registry/package listing, and provenance (publisher, upstream repo, license, release/advisory status, maintenance cadence, transitive deps). Read the installed/local docs when available. Never guess exact versions; pin from actual manifests/lockfile output or verified registry metadata. If a fact cannot be verified, state the gap instead of filling it.
6. **Leave implementation proof.** Record the decision and evidence in-repo: chosen default plus constraints it satisfies, rejected alternative and why, an ADR or implementation note when the choice is a one-way door, actual dependency/lockfile diff, and runnable build/test/lint or rendered checks for the affected target. A stack choice is not complete until compiled/tested or otherwise verified in the repo.

---

## Operational Guardrails

- **Feasible paths first, no implicit spend.** Prefer repo-local approved tooling, a host process, headless CLI, and authorized local resources before admin/root installs, containers, GUI-only steps, or cloud services. Never start paid provisioning, trials, or external resources implicitly; obtain explicit authorization and define cleanup/cost boundaries.
- **Keep supplied executable/args intact; verify the host.** Do not rewrite or requote a provided command between PowerShell, cmd, and POSIX shells. PATH/env syntax, shell quoting, tools, versions, and cross-host build/sign capability differ; check the target host rather than assuming parity ([PowerShell parsing](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_parsing), [environment variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables), [POSIX shell](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html), [GNU coreutils](https://www.gnu.org/software/coreutils/manual/coreutils.html)). macOS/BSD userlands are not GNU/Linux; test portability on the target.
- **Xcode-required work needs macOS.** No local Linux substitute for Xcode/xcodebuild build, archive, signing, export, or notarization. Use a provisioned Mac or approved macOS CI only when authorized; otherwise report the missing host/credentials as blocked ([Apple requirements](https://developer.apple.com/xcode/system-requirements), [distribution signing](https://developer.apple.com/documentation/xcode/creating-distribution-signed-code-for-the-mac), [notarization](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution)).
- **Database rollback is not automatically lossless or portable.** Dropped data/backfills may be unrecoverable and DDL/dialect behavior varies by engine; test migrations and restore recovery on the actual engine, following [development-workflow.md](./development-workflow.md) §6 and the domain page’s recovery checks.

---

## Routing Rules

- **Stay in one domain** unless the product genuinely spans a boundary (for example a mobile client plus sync API, or desktop shell plus local/remote storage). Load the primary domain first; add the second page only for the crossing concern. Never load all three by default.
- **Routing into UI kit details** means the stack is already known. If the question is still "which stack?", finish selection first; then use [framework-mappings.md](./framework-mappings.md) or [open-source-ui-kits.md](./open-source-ui-kits.md) for implementation.
- **No version guesses anywhere.** Prefer "check current release and verify in the registry/project manifest" over naming a number. Follow the repo's existing pins; confirm compatibility locally.
