# Mobile & Specialty Stacks

Load-on-demand decision guide for native mobile, cross-platform mobile, creative/desktop implications, embedded/device software, and games. Use only for gaps or explicit “what should we choose?” questions. Confirm current releases, store rules, fees, platform support, and license terms at adoption time.

**Precedence:** The user’s existing code, named stack, approved artifact, manifests, lockfiles, platform targets, and signing/distribution config win. Inspect those first; optimize within an existing choice rather than replacing a working stack with a default below.

**Companions:** [stack-selection.md](../stack-selection.md) (routing and evidence) · [framework-mappings.md](../framework-mappings.md) (Apple HIG vs. Material 3 components, navigation, type units, touch targets) · [component-catalog.md](../component-catalog.md) (offline/pending/stale/conflict UI states) · [accessibility-semantics.md](../accessibility-semantics.md) (OS semantics, not ARIA) · [design-md-contract.md](../design-md-contract.md) (token discipline) · [web-and-desktop.md](./web-and-desktop.md) (desktop shells, creative/design apps, packaging).

---

## 1. Fit Quick Reference

| Situation | Practical fit | Credible alternative | Avoid by default |
|---|---|---|---|
| iOS/iPadOS-only, or Apple-specific capabilities are the product | Swift + SwiftUI, with UIKit interop as needed | UIKit-first for legacy or highly custom existing UI; mix rather than rewrite | Cross-platform framework for a deeply Apple-native feature set |
| Android-only, tablets/foldables/ChromeOS, Android hardware | Kotlin + Jetpack Compose + Material 3/adaptive | Views/XML for legacy screens; Compose Multiplatform only if sharing UI beyond Android | Web wrapper when offline and device integration are core |
| One cross-platform app, React/TypeScript team, product UI + offline sync | Expo (React Native + TypeScript) | Flutter when a highly custom consistent UI/canvas dominates; Kotlin Multiplatform when a Kotlin team wants native SwiftUI + Compose | Native-only if platform-specific features are not needed and budget is tight |
| Share domain/data logic, keep native UI per platform | Kotlin Multiplatform shared module + SwiftUI + Compose | Compose Multiplatform later, after validating native UX needs | Sharing UI before native UX requirements are validated |
| Custom branded/canvas-heavy mobile UI across platforms | Flutter | Expo with native/canvas modules; Kotlin Multiplatform + Compose Multiplatform | WebView wrapper for canvas-heavy work |
| Apple-only professional creative/design desktop | SwiftUI + AppKit interop + Metal | Electron when reusing a web editor matters more than native depth | Treating a mobile UI stack as a desktop creative stack |
| Cross-platform creative/design desktop | Electron + React/TypeScript with a dedicated canvas/GPU surface | Tauri after testing canvas/media/input behavior across target webviews | DOM nodes per canvas object (see [web-and-desktop.md](./web-and-desktop.md)) |
| MCU/device firmware | Zephyr RTOS when an RTOS/networking is needed; bare-metal or vendor SDK for minimal devices | Rust embedded only with team expertise and supported HALs | Cross-platform app UI on hard real-time control loops |
| Embedded Linux touch HMI | Qt 6/QML | Android AOSP + Compose when an appliance UI justifies owning the Android stack | Treating an HMI as a normal consumer mobile app |
| Games | Godot for 2D/stylized 3D and small/mid teams | Unity for console/mobile SDK breadth; Unreal for high-fidelity 3D | Assuming the engine removes store or accessibility obligations |

No single stack is best for every product. Choose the platform boundary first; a framework choice is justified by hard constraints, not by cross-platform reach alone.

---

## 2. iOS / iPadOS

**Default fit:** Swift + SwiftUI app lifecycle, reaching into UIKit when SwiftUI lacks a needed API; mix frameworks rather than rewriting an existing app. Treat iPad as a first-class adaptive multitasking target, not a stretched phone.

For design or implementation, open the [Apple-native guide](../apple-native-development.md) and read the linked local Apple HIG and Swift/SwiftUI references.

**Choose Apple-native when** Apple-specific features are central: widgets/Live Activities, App Intents/Shortcuts, Apple Pencil, HealthKit/HomeKit, iCloud, iPad windows/keyboard/pointer, or an existing Swift team.

- **Canonical components & catalogs:** build from SwiftUI controls and UIKit interop. Use [Apple Design Resources](https://developer.apple.com/design/resources/) and [SF Symbols](https://developer.apple.com/sf-symbols/); map UI intent through [framework-mappings.md](../framework-mappings.md). Generate with Xcode templates; use Previews and Accessibility Inspector during development.
- **Adaptive layout:** follow [HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout) and [HIG Multitasking](https://developer.apple.com/design/human-interface-guidelines/multitasking).
- **Offline/local data:** use [SwiftData](https://developer.apple.com/documentation/swiftdata) for model persistence or system SQLite for explicit SQL/conflict control. Keep files in the app container and secrets in Keychain. Apply the shared sync pattern in §4.
- **Extensions & background:** app extensions run as separate processes and do not inherit the host app’s resources or permissions; share data through an App Group ([App extensions](https://developer.apple.com/documentation/technologyoverviews/app-extensions), [App groups](https://developer.apple.com/documentation/Xcode/configuring-app-groups)). Widgets refresh periodically rather than continuously and are rendered by WidgetKit in a separate process; use Live Activities for short-lived real-time progress ([HIG Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets), [WidgetKit updates](https://developer.apple.com/documentation/widgetkit/keeping-a-widget-up-to-date)). Background work is opportunistic and system-scheduled; test long user-started jobs with [BackgroundTasks](https://developer.apple.com/documentation/backgroundtasks/choosing-background-strategies-for-your-app).
- **Distribution & policy:** default to the App Store with TestFlight; check current [program enrollment](https://developer.apple.com/help/account/membership/program-enrollment/) terms and [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/). Guidelines constrain self-contained behavior and downloaded/executed code, require extensions/widgets/notifications to relate to app content, and restrict ads/IAP inside extensions; review over-the-air or plugin architectures before building them. Xcode-required build, archive, signing, and notarization run on macOS (see §8 host constraints).
- **Accessibility:** support Dynamic Type, VoiceOver, Reduce Motion, and Increase Contrast using [SwiftUI accessibility](https://developer.apple.com/documentation/swiftui/accessibility-fundamentals) and representable bridges; meet platform touch targets per [framework-mappings.md](../framework-mappings.md). Verify text scaling and VoiceOver behavior on device, not only in previews.
- **Official resources:** [HIG](https://developer.apple.com/design/human-interface-guidelines/) · [SwiftUI](https://developer.apple.com/documentation/swiftui/) · [UIKit](https://developer.apple.com/documentation/uikit/) · [WidgetKit](https://developer.apple.com/documentation/widgetkit/) · [BackgroundTasks](https://developer.apple.com/documentation/backgroundtasks/).

---

## 3. Android

**Default fit:** Kotlin + Jetpack Compose + Material 3 (including Material 3 Expressive where appropriate) + Compose Material 3 Adaptive. Views/XML remain interoperable for existing screens.

**Choose Android-native when** Android hardware/OS integration, foldables/tablets/ChromeOS, Material You dynamic color, or Compose team skills are central.

- **Canonical components & catalogs:** [Material 3](https://m3.material.io/), [Material Symbols](https://fonts.google.com/icons), Compose Material 3 components, and the [official Compose samples](https://github.com/android/compose-samples). Use `@Preview`; generate projects with [Android Studio](https://developer.android.com/studio). Use `NavigationSuiteScaffold`, `ListDetailPaneScaffold`, and window size classes for [adaptive apps](https://developer.android.com/develop/ui/compose/layouts/adaptive). Map intent through [framework-mappings.md](../framework-mappings.md).
- **Offline/local data:** [Room](https://developer.android.com/training/data-storage/room) over SQLite for local/offline data, DataStore for preferences, and [WorkManager](https://developer.android.com/develop/background-work/background-tasks/persistent) for durable constraint-based sync. Follow §4.
- **Background, widgets & services:** WorkManager is for deferrable work that survives screen exit, process death, or reboot—not immediate execution. App widgets use [Glance](https://developer.android.com/develop/ui/compose/glance), which is constrained by `RemoteViews`, does not directly interoperate with regular Compose UI, and has system-limited refresh cadence; link to current docs rather than assuming frequent updates ([app widgets](https://developer.android.com/develop/ui/views/appwidgets/advanced)). Foreground services are restricted from background starts; prefer WorkManager unless user-visible immediate work justifies a typed foreground service ([restrictions](https://developer.android.com/develop/background-work/services/fgs/restrictions-bg-start)).
- **Distribution & policy:** publish through [Google Play Console](https://play.google.com/console/about/); check current [Play Console setup](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) requirements and [testing requirements](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en) for new personal accounts before scheduling launch. Play’s [Device & Network Abuse policy](https://support.google.com/googleplay/android-developer/answer/16559646?hl=en) restricts self-updating and downloading executable code while distinguishing interpreted/web code; review embedded JS runtimes with policy/legal input. For internal distribution, use [managed Google Play private apps](https://support.google.com/googleplay/work/answer/9495634?hl=en) or direct APK/AAB channels with device-management policies; sideloading is not a substitute for store distribution.
- **Accessibility:** TalkBack labels/semantics, font scaling, switch access, keyboard/focus, and platform touch targets per [framework-mappings.md](../framework-mappings.md). Material components enforce targets when actionable; custom controls must do so explicitly. Test with TalkBack and [Accessibility Scanner](https://developer.android.com/guide/topics/ui/accessibility/apps) ([Compose accessibility](https://developer.android.com/develop/ui/compose/accessibility)).
- **Official resources:** [Android Developers](https://developer.android.com/) · [Compose](https://developer.android.com/develop/ui/compose) · [Adaptive apps](https://developer.android.com/develop/ui/compose/layouts/adaptive) · [Glance](https://developer.android.com/develop/ui/compose/glance).

---

## 4. Cross-Platform Mobile

Pick by team skills and the product’s hardest constraint: native platform features/extensions, custom rendering, or shared logic with native UI.

### 4.1 Expo (React Native + TypeScript)

**Best fit:** one iOS + Android (optionally web) product, React/TypeScript team, standard product UI with forms, feeds, search, and offline sync; native needs can be met through Expo modules, config plugins, or a small native-module budget.

- **Canonical architecture/components:** React Native core components map to native views; [Expo UI](https://docs.expo.dev/versions/latest/sdk/ui/) exposes SwiftUI/Jetpack Compose components. Generate with `npx create-expo-app`; use [development builds](https://docs.expo.dev/develop/development-builds/introduction/) rather than Expo Go for production-grade native libraries.
- **Native customization:** use Continuous Native Generation with [config plugins](https://docs.expo.dev/config-plugins/introduction/); do not hand-edit generated `ios/`/`android/` directories if reproducible prebuilds are required.
- **Extensions & background:** stable `expo-widgets` covers widgets/Live Activities without native code, but requires an App Group and does not work in Expo Go ([Expo Widgets](https://docs.expo.dev/versions/latest/sdk/widgets/)). Arbitrary extensions need config plugins and experimental build metadata; heavy platform-only SDKs or background modes may still require native work ([iOS app extensions](https://docs.expo.dev/build-reference/app-extensions/)).
- **Offline:** `expo-sqlite` persists SQLite across restarts; pair it with an app-owned sync/outbox layer ([expo-sqlite](https://docs.expo.dev/versions/latest/sdk/sqlite/)).
- **Updates/distribution:** store builds plus Expo Build/Submit/Update (`eas build`, `eas submit`, `eas update`); JS/styles/images can update over the air, native changes require a new build and runtime version ([services naming](https://docs.expo.dev/eas-to-expo/), [runtime versions](https://docs.expo.dev/eas-update/runtime-versions/)). Validate update behavior against store policy.
- **Accessibility:** RN accessibility props map to OS APIs ([RN accessibility](https://reactnative.dev/docs/accessibility)); test both platforms on device.

### 4.2 Flutter

**Best fit:** the product differentiator is a highly custom, pixel-consistent UI or canvas across platforms; the team accepts Dart and does not need pixel-for-pixel native controls.

- **Canonical rendering/components:** Flutter paints its own UI via Impeller rather than hosting system widgets ([FAQ](https://docs.flutter.dev/resources/faq), [Impeller](https://docs.flutter.dev/perf/impeller)). Generate with `flutter create`; use the [widget catalog](https://docs.flutter.dev/ui/widgets), [Material 3](https://m3.material.io/) and Apple-like styling, plus `.adaptive()` constructors ([adaptive design](https://docs.flutter.dev/ui/adaptive-responsive)). Material/Cupertino design systems are moving to separate packages in newer releases; follow the [current migration guide](https://docs.flutter.dev/release/breaking-changes/material-ui-and-cupertino-ui) instead of old imports.
- **Native integration:** platform channels (or Pigeon/FFIgen) and platform views reach Swift/Kotlin ([channels](https://docs.flutter.dev/platform-integration/platform-channels), [iOS platform views](https://docs.flutter.dev/platform-integration/ios/platform-views)).
- **Extensions & offline:** SQLite via the official [sqflite cookbook](https://docs.flutter.dev/cookbook/persistence/sqlite) plus an app-owned sync layer. Apple widgets/extensions remain native Xcode targets with App Groups; `home_widget` is the listed community bridge ([Apple frameworks](https://docs.flutter.dev/platform-integration/ios/apple-frameworks)). Extension memory is tight and debug behavior can differ by device/simulator—test on target hardware ([iOS extensions](https://docs.flutter.dev/platform-integration/ios/app-extensions)).
- **Updates:** no built-in code push; store builds only unless a third-party service is validated against store policy ([FAQ](https://docs.flutter.dev/resources/faq)).
- **Accessibility:** Flutter semantics map to OS accessibility; custom-painted controls need explicit semantics, labels, focus, and reduced-motion handling ([Flutter accessibility](https://docs.flutter.dev/ui/accessibility)).

### 4.3 Kotlin Multiplatform (native UI; Compose Multiplatform optional)

**Best fit:** a Kotlin/Android-strong team wants shared domain/data/networking while keeping SwiftUI and Jetpack Compose, or already maintains native apps.

- **Native UI first:** share business/data logic; keep SwiftUI/UIKit on iOS. The official wizard offers a “Do not share UI” path ([native-UI tutorial](https://kotlinlang.org/docs/multiplatform/multiplatform-upgrade-app.html), [KMP for iOS](https://kotlinlang.org/docs/multiplatform/kmp-for-ios.html)). Generate with the [Kotlin Multiplatform Wizard](https://kmp.jetbrains.com/).
- **Shared UI option:** [Compose Multiplatform](https://kotlinlang.org/compose-multiplatform/) is an option beyond Android/iOS, but check the current [platform stability table](https://kotlinlang.org/docs/multiplatform/supported-platforms.html) before targeting desktop/web/watch/tv. Its semantics map to native accessibility objects, including iOS VoiceOver ([CMP accessibility](https://kotlinlang.org/docs/multiplatform/compose-accessibility.html)).
- **Offline:** Room KMP or SQLDelight ([Room KMP](https://developer.android.com/kotlin/multiplatform/room), [SQLDelight guide](https://kotlinlang.org/docs/multiplatform/multiplatform-ktor-sqldelight.html)).
- **iOS packaging/extensions:** export the shared module as a framework; use direct integration (`embedAndSignAppleFrameworkForXcode`) or CocoaPods targets ([iOS integration](https://kotlinlang.org/docs/multiplatform/multiplatform-ios-integration-overview.html)). Widget/Live Activity UI remains native SwiftUI and needs separate target wiring; shared logic does not eliminate extension process/App Group constraints.
- **Trade-offs:** a Kotlin/Swift split-team cost is real, and debugging shared Kotlin from iOS is less direct. Do not adopt Compose Multiplatform just because it exists if native UI is the goal; also verify the mixed Kotlin/Swift/Native SDK license and maintenance burden.

### 4.4 Cross-Platform Comparison

| Dimension | Expo / React Native | Flutter | KMP native UI | Compose Multiplatform |
|---|---|---|---|---|
| UI model | Native views via React Native; optional SwiftUI/Compose components via Expo UI | Own Impeller-rendered widgets | Real SwiftUI + Jetpack Compose | Shared Compose UI rendered per platform |
| Native-feature access | Expo modules, config plugins, small native modules | Platform channels/views; plugins may lag OS features | Native UI plus shared Kotlin framework | Shared Kotlin plus native interop; check target support |
| Offline default | `expo-sqlite` + own sync layer | SQLite plugin (`sqflite`/other) + own sync | Room KMP or SQLDelight | Same as KMP |
| iOS extensions | `expo-widgets`; custom extensions via config plugins | Native Xcode target, App Groups, `home_widget` bridge | Shared framework feeds targets; UI stays native | Extension UI stays native; not solved by shared UI |
| Updates | Store builds + Expo Update for JS/assets (policy-sensitive) | Store builds only by default | Store builds; shared framework | Store builds |
| Accessibility | RN props to OS APIs; test both platforms | Flutter semantics; custom controls need explicit semantics | Native OS accessibility by default | Compose semantics, including iOS accessibility; test devices |

**Offline-first pattern (all stacks):**
1. Make the local SQLite/store the source of truth for editable data; commit locally first.
2. Queue writes in an outbox with idempotency keys and explicit per-entity conflict rules; use last-write-wins only where safe, merging or field-level rules elsewhere.
3. Keep sync resumable and foreground-triggered; background execution is opportunistic on both platforms. Never make critical completion depend on background timing.
4. Surface stale, pending, and conflict states using [component-catalog.md](../component-catalog.md) §G; never show “saved” before durable local commit.

**Framework licensing check:** verify the framework, UI package, and every plugin/native SDK license, maintenance status, and transitive native dependency before adoption; open-source core frameworks can still pull in proprietary SDKs or services. Recheck current docs for fast-moving migration or service-naming changes.

---

## 5. Creative / Desktop Implications

Keep this brief; use [web-and-desktop.md](./web-and-desktop.md) for desktop shell, packaging, and renderer choices.

- **Apple-only professional creative app:** SwiftUI + AppKit interop + Metal; use native documents/windows/menus, drag-and-drop, keyboard shortcuts, and GPU rendering. Electron is an alternative only if reusing a web editor outweighs native depth.
- **Cross-platform creative/design app:** Electron + React/TypeScript with one dedicated canvas/GPU surface (not a DOM node per object), or Tauri if smaller footprint matters and every target webview passes canvas/media/input tests. Keep Electron isolation/sandboxing enabled and never expose Node to untrusted content; Tauri capabilities are deny-by-default unless granted.
- **Canvas accessibility:** treat the canvas as pixels with an accessible parallel structure—keyboard-navigable labeled layers/outlines, visible focus, standard menus/shortcuts, and non-color selection cues. Test keyboard-only and screen-reader workflows.
- **Store constraint:** Mac App Store rules restrict downloading/installing code or resources that add functionality; decide direct download vs. Mac App Store before designing plugins or dynamic content. Verify code signing/notarization and update paths ([App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)).

---

## 6. Embedded / Device Software

- **RTOS-class devices:** [Zephyr](https://docs.zephyrproject.org/latest/introduction/) is the default when an RTOS, networking/BLE, and multi-architecture support are needed; it is a Linux Foundation project under Apache-2.0. Alternatives: bare-metal/vendor SDK for minimal single-purpose devices; Rust embedded only with team expertise and supported HALs.
- **Embedded Linux touch HMI:** [Qt 6/QML](https://doc.qt.io/qt-6/) for appliance UIs. Qt uses tri-licensing (commercial / GPLv3 / LGPLv3); some modules are GPL/commercial-only and LGPL carries relinking/source obligations—get legal review before shipping ([Qt licensing](https://doc.qt.io/qt-6/licensing.html), [LGPL obligations](https://qt.io/development/open-source-lgpl-obligations)). Alternative: [Android AOSP](https://source.android.com/) + Compose when an app-platform appliance is acceptable and you can own Android updates/integration.
- **Architecture boundary:** do not put React Native, Flutter, or Electron UI on hard real-time control loops; isolate safety/control firmware from the UI. Device companion apps are normal mobile apps covered by §2–§4.

---

## 7. Games

- **Godot** is the fit for 2D/stylized 3D and small/mid teams: MIT licensed, Godot Foundation governance, no royalties ([license](https://godotengine.org/license), [governance](https://godotengine.org/governance)). Prefer GDScript for mobile by default; C# support remains experimental on Android/iOS, and iOS export requires macOS ([C# platforms](https://docs.godotengine.org/en/stable/tutorials/scripting/c_sharp/), [iOS export](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_ios.html)). Choose renderer by target: Compatibility for low-end/2D, Mobile for higher-end mobile, Forward+ for desktop ([renderers](https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html)).
- **Unity** when console/mobile SDK breadth, C# team skills, or the asset ecosystem dominate; verify current platform support and commercial seat/revenue terms before adoption ([platforms](https://support.unity.com/hc/en-us/articles/206336795-What-platforms-are-supported-by-Unity), [Unity licensing](https://unity.com/products/unity-pro)).
- **Unreal Engine** for high-fidelity 3D/console teams; check current royalty/EULA terms ([EULA](https://www.unrealengine.com/eula), [docs](https://dev.epicgames.com/documentation/unreal-engine)).
- **Constraints:** store distribution and IAP rules still apply; engines do not bypass App Review or Play policy. Accessibility—remapping, scalable UI, subtitles, contrast, motion options—must be designed and tested per game, not assumed from the engine.

---

## 8. Adoption Checklist

1. **Reuse the approved artifact/stack first.** Verify manifests, targets, signing, and distribution channel before recommending a new stack.
2. **Name the hard constraint** that decides the choice: native-only APIs/extensions, custom rendering, shared logic, offline/sync, device control, performance, or team skills.
3. **Check current primary sources:** official platform docs, store policy pages, registry/package listings, license texts, and transitive native SDK terms. Treat fees, tester rules, update limits, extension memory limits, and OS/Framework versions as date-sensitive; link the current policy or docs rather than embedding numbers.
4. **Prototype the risky part:** accessibility with VoiceOver/TalkBack or device testing, extension process/App Group wiring, background execution, offline conflict handling, canvas/GPU behavior, and store-policy-sensitive update mechanisms.
5. **Record the decision and proof:** chosen default, constraints satisfied, rejected alternative, license/store obligations, and runnable build/test or device checks. Do not claim universal defaults or verified behavior without running the relevant check.
6. **Host, shell, and spend constraints:** when Xcode/xcodebuild is required for build, archive, export, signing, or notarization, use a provisioned Mac or approved macOS CI only when authorized—not Linux substitutes ([Apple Xcode requirements](https://developer.apple.com/xcode/system-requirements), [distribution signing](https://developer.apple.com/documentation/xcode/creating-distribution-signed-code-for-the-mac), [notarization](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution)). On macOS/BSD build hosts, do not assume GNU-only command flags; test portable shell steps on the target ([POSIX utilities](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap03.html), [GNU coreutils manual](https://www.gnu.org/software/coreutils/manual/coreutils.html)). Prefer repo-local approved tooling, headless CLI, and authorized local simulators/devices; avoid admin/GUI-only prerequisites and never start paid cloud provisioning, device farms, or trials implicitly.
