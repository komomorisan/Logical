# Swift and SwiftUI development reference

An offline working reference for iOS, iPadOS, and macOS. Start here for language and framework mechanics, or open the [complete English Swift 6.4 book](swift-book/README.md) for all 43 chapters in Markdown. Use the [source map](#source-map-by-task) for specific chapters, Apple walkthroughs, and SDK declarations.

## Swift language essentials

- **Values and references:** Use a `struct` for independently copied values, an `enum` with associated values for mutually exclusive states, and a `class` when shared reference identity or inheritance is needed. A struct containing a class reference still shares the referenced object when copied. Prefer `let` until something needs to change.
- **Absence and failure:** `T?` represents an absent value; use `if let` for branching and `guard let` for an early exit. Use `throws` when callers need to distinguish failure from absence. `try?` discards the error, so use it only when every failure really should become `nil`. Force unwrap only when an invariant makes `nil` impossible and that invariant is clear at the call site.
- **State that carries data:** An enum with cases such as `.loading`, `.loaded([Item])`, and `.failed(String)` keeps incompatible states from coexisting. Use an exhaustive `switch` to render each case. Add a distinct empty or stale case when it changes the actions the screen can offer.
- **Abstraction:** A generic parameter (`T: Protocol`) preserves the concrete type relationship for the caller. An opaque return (`some Protocol`, including SwiftUI’s `some View`) hides a concrete type chosen by the implementation. An existential (`any Protocol`) can hold different conforming types at runtime; use one when you need that flexibility.

### Availability: toolchain, SDK, and operating system

Check the Swift compiler and language mode, the SDK used to compile, the target’s minimum deployment OS, and the OS used to test. These are separate settings. An SDK can expose a declaration while the oldest supported runtime still lacks it.

- Use `#if os(macOS)` for platform-specific source and `#if canImport(Module)` when the question is whether the compiler can import a module. Neither checks the running OS version.
- Use `if #available(iOS 17, macOS 14, *)` around a call that needs a runtime fallback; use `@available(iOS 17, macOS 14, *)` on a declaration whose callers must meet the requirement. The versions here illustrate the syntax and match SwiftUI’s Observation baseline on those platforms. Check each newer overload separately. `*` leaves unlisted platforms subject to their deployment targets; check those explicitly if they also need a minimum version.
- Verify behavior on the minimum supported OS and a current OS. Exercise the fallback; compiling against a newer SDK alone cannot show whether it works.

## SwiftUI: state, identity, and layout

A `View` value describes UI for its current inputs; SwiftUI can recreate it and reevaluate `body`. Keep rendering free of writes and side effects. Put user-triggered work in actions and view-lifetime work in the appropriate lifecycle modifier.

| What the view needs | Use |
|---|---|
| Its own transient state, like a selection or draft | `@State private var …` at the owning view. State lasts for that view’s identity; use persistent storage for data that must survive relaunch. |
| A parent’s value | Pass the value as an ordinary input. Pass `@Binding` when the child must edit the owner’s value in place. |
| A view-owned observable reference model | On iOS/iPadOS 17+ or macOS 14+, use `@Observable` on the model and `@State` at the owner. Pass the object as an ordinary input to readers; use `@Bindable` where a control needs a binding to a property. SwiftUI tracks observable properties read during `body`. |
| A dependency shared by descendants | Pass it explicitly when practical. With Observation, `.environment(model)` injects the instance and `@Environment(Model.self)` reads it; inject the same dependency in isolated previews and tests that render those descendants. |
| An older deployment target or an existing Combine-based model | Use `ObservableObject` and `@Published` for changing properties, `@StateObject` at the owner, and `@ObservedObject` for an externally owned object (or `@EnvironmentObject` with `.environmentObject(…)` for environment injection). |

Example: the parent owns the model; the editor binds directly to the same draft. The preview, if added, can render the parent with fresh local state.

```swift
import Observation
import SwiftUI

@available(iOS 17, macOS 14, *)
@Observable
final class NoteDraft {
    var title = ""
}

@available(iOS 17, macOS 14, *)
struct NoteScreen: View {
    @State private var draft = NoteDraft()

    var body: some View {
        NoteTitleEditor(draft: draft)
    }
}

@available(iOS 17, macOS 14, *)
struct NoteTitleEditor: View {
    @Bindable var draft: NoteDraft

    var body: some View {
        TextField("Note title", text: $draft.title)
    }
}
```

- **Identity:** Use a stable, unique model ID within a `List` or `ForEach`, such as a persisted record ID. Array indices shift on insertion or sorting; a freshly generated UUID changes each time. Either can attach local row state to the wrong record or discard it. Use `.id(value)` to reset a subtree only when a new lifetime is intentional: changing the ID can reset state, focus, and tasks.
- **Layout:** Parent views propose sizes, children choose sizes, and parents position them. Start with stacks, grids, and system controls, allowing space for translated text and scaling. Modifier order matters: a background applied after padding covers the padded area; one applied before padding does not.
- **Navigation and scenes:** A `NavigationStack` represents a push/pop flow; model the route with typed data if you need deep links or restoration. `NavigationSplitView` represents selection-driven columns and can collapse on compact layouts. Verify both presentations. On macOS, decide which selection and draft state belongs to a window and which data all windows share; attach window-local state inside the scene’s content.

## Concurrency and view lifetime

- `async` permits suspension; it does not automatically move synchronous work off the main actor. Isolate UI-facing state with `@MainActor`; keep expensive synchronous work out of that isolation. Actors protect their mutable state, but code can interleave at suspension points: recheck assumptions after `await` before committing a result. Prefer immutable `Sendable` values across isolation boundaries.
- Use `async let` for a fixed set of concurrent child operations and a task group for a dynamic set. Use `.task` for view-lifetime work, or `.task(id: requestKey)` to cancel and restart it when the input changes. For example, key a search request by its query. Design cancellation cooperatively: propagate cancellation, and check `Task.checkCancellation()` before applying a result if the underlying call may finish after cancellation. If requests can overlap through multiple entry points, also verify that the result still belongs to the current request.
- Treat cancellation as a normal end to obsolete work. Keep it separate from a real error that should appear with a retry action. Preview loading, empty, loaded, and failed states with local fixtures.

## Localization and verification

- Store app-owned copy in a string catalog (`.xcstrings`). SwiftUI controls such as `Text` and `TextField` can treat a string literal as a localizable resource; display dynamic user data as data, and use `String(localized:)` when you need a localized `String`. Keep a whole message together with interpolation, add translator context, use catalog plural variants for counts, and use locale-aware formatting for dates and numbers.
- Preview and run the real app with longer translations, right-to-left layout, and larger text. Check that VoiceOver can identify controls and that keyboard navigation works on macOS and iPadOS where relevant. Use semantic native controls before adding accessibility attributes to a custom control.
- Unit-test model transitions, formatting, and cancellation with controlled dependencies using Swift Testing (`@Test`, `#expect`) or the project’s XCTest suite. Exercise navigation, editing, and error recovery in a UI test with XCUIAutomation. Give controls stable accessibility identifiers when tests need locale-independent selectors, and give them separate user-facing labels. Verify the supported OS and window configurations where behavior differs; previews are useful for inspecting states, not proof that the flows work.

## UIKit and AppKit interop

Wrap a `UIView` or `NSView` with `UIViewRepresentable` or `NSViewRepresentable`; use the controller counterpart when embedding a controller. Create it in `makeUIView` / `makeNSView`, apply current SwiftUI inputs in `updateUIView` / `updateNSView`, and remove observers or delegates in dismantle when needed. Use a coordinator to forward delegate or target-action events back to SwiftUI, and make updates idempotent so programmatic changes do not feed back as new user edits. Let SwiftUI size and position the wrapped view. In the reverse direction, use `UIHostingController` in UIKit or `NSHostingController` / `NSHostingView` in AppKit.

## Source map by task

| Task | Read next |
|---|---|
| Learn Swift syntax, optionals, collections, types, protocols, or generics | Offline Swift book: [A Swift Tour](swift-book/GuidedTour/GuidedTour.md), [The Basics](swift-book/LanguageGuide/TheBasics.md), [Collection Types](swift-book/LanguageGuide/CollectionTypes.md), [Protocols](swift-book/LanguageGuide/Protocols.md), and [Generics](swift-book/LanguageGuide/Generics.md). |
| Read the rules for deployment guards and conditional compilation | Offline Swift language reference: [Attributes](swift-book/ReferenceManual/Attributes.md#available) and [Statements](swift-book/ReferenceManual/Statements.md#conditional-compilation-block). |
| Understand tasks, actors, cancellation, and `Sendable` | Offline Swift language guide: [Concurrency](swift-book/LanguageGuide/Concurrency.md). For the view-lifetime modifier, see SwiftUI’s [`task(id:)`](<https://developer.apple.com/documentation/swiftui/view/task(id:name:priority:file:line:_:)>). |
| Compose views, position content, or structure navigation | Apple’s SwiftUI [View fundamentals](https://developer.apple.com/documentation/swiftui/view-fundamentals), [Layout fundamentals](https://developer.apple.com/documentation/swiftui/layout-fundamentals), and [Navigation](https://developer.apple.com/documentation/swiftui/navigation). |
| Choose state ownership or diagnose a view that resets or fails to refresh | Apple’s [Managing model data](https://developer.apple.com/documentation/swiftui/managing-model-data-in-your-app), [Observation migration](https://developer.apple.com/documentation/swiftui/migrating-from-the-observable-object-protocol-to-the-observable-macro), and [Demystify SwiftUI](https://developer.apple.com/videos/play/wwdc2021/10022/) (identity, lifetime, dependencies; transcript on the page). |
| Integrate a platform-specific view or controller | Apple’s SwiftUI [UIKit integration](https://developer.apple.com/documentation/swiftui/uikit-integration) and [AppKit integration](https://developer.apple.com/documentation/swiftui/appkit-integration). |
| Prepare copy and verify behavior | Xcode’s [String Catalog guide](https://developer.apple.com/documentation/xcode/localizing-and-varying-text-with-a-string-catalog), SwiftUI [Accessibility fundamentals](https://developer.apple.com/documentation/swiftui/accessibility-fundamentals), [Adding tests](https://developer.apple.com/documentation/xcode/adding-tests-to-your-xcode-project), [Swift Testing](https://developer.apple.com/documentation/testing), and [XCUIAutomation](https://developer.apple.com/documentation/xcuiautomation). |

## Offline Swift book and exact SDK lookup

- **Complete Swift language book:** The [bundled Swift 6.4 title and contents](swift-book/README.md) link to every chapter; figures link out to the pinned originals. The snapshot retains the [upstream license](swift-book/LICENSE.txt) and chapter notices. The [official online edition](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/) has rendered figures. For another Swift release, download its source archive from the official [`swiftlang/swift-book` tags](https://github.com/swiftlang/swift-book/tags). Read the Markdown files in `TSPL.docc` or run `docc preview TSPL.docc` from the extracted repository root with DocC installed (`xcrun docc preview TSPL.docc` with Xcode), then open the printed local URL.
- **Installed Apple SDK:** In Xcode with the relevant target and SDK selected, Control-click the symbol at the call site and choose **Show Quick Help**. Use **Jump to Definition** to inspect the installed declaration in a generated interface or header. Compare the precise parameter labels, generic constraints, isolation annotations, and `@available` attributes with your project. The installed declaration is usable offline; extended help may still need a network connection. See [Editing source files in Xcode](https://developer.apple.com/documentation/xcode/editing-source-files-in-xcode).
- **Official full symbol reference:** When connected, follow Quick Help’s documentation link or look up the symbol in [SwiftUI](https://developer.apple.com/documentation/swiftui/), [Swift standard library](https://developer.apple.com/documentation/swift/), [UIKit](https://developer.apple.com/documentation/uikit/), or [AppKit](https://developer.apple.com/documentation/appkit/). Match the type and overload, then read the platform availability and discussion. If the site shows an API your installed SDK doesn’t declare, verify the required SDK before adopting the API.
