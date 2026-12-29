# Apple-Native Development — Swift, SwiftUI, iOS, iPadOS & macOS

## 1. Read the platform docs first

1. **Identify the project.** Read the user's supplied sources, the Xcode targets or relevant `Package.swift`, and existing SwiftUI, UIKit, or AppKit views. Preserve the app's architecture and native framework choices.
2. **For native UI, open the [Human Interface Guidelines](./apple/human-interface-guidelines.md) now.** Use its topic map to find the platform chapter for each affected target and the articles for your decisions (for example Toolbars, Sheets, or Layout). Read the relevant sections in the local full snapshot when available, or use the bundled companion and its Apple source links. Do this before choosing the layout, controls, or interactions.
3. **For Swift or SwiftUI changes, also open [Swift and SwiftUI](./apple/swift-and-swiftui.md).** Read the sections for the APIs or behaviors you will change. Verify exact signatures and availability against the project's SDK documentation or Apple's official symbol reference before implementing. For Swift-only work without a UI, skip the HIG and UI Unslop.
4. **For UI design or polish, also open [UI Unslop](./ui-unslop-workflow.md).** Apply its native scope note for hierarchy, copy, consistency, real content, and purposeful motion. For changes to a flow, read the matching section of [UX principles and flows](./ux-principles-and-flows.md). Use the HIG for platform conventions and cite the applicable article when it explains a consequential design decision.

## 2. Make the everyday path obvious and keep the depth

- **Start where the work happens.** Pick the screen's main user job, make the real content the focus, and make the next common action easy to recognize. Remove repeated headings, decorative badges, redundant panels, and help text that a better label or control can replace. Keep real states and recovery instructions.
- **Reveal depth in context.** Keep frequent actions in view. Put occasional or selection-specific actions in the appropriate [toolbar](https://developer.apple.com/design/human-interface-guidelines/toolbars), [menu](https://developer.apple.com/design/human-interface-guidelines/menus), inspector, or disclosure. Keep essential controls discoverable without a gesture, hover, or shortcut. Preserve power features and shorten repeated workflows before adding new chrome.
- **Let the system carry the basics.** Start with native navigation, controls, semantic text styles and colors, and standard presentation and selection behavior. Customize the content or interaction that makes the product distinctive. Use the app's existing design language and real content when evaluating density and hierarchy.
- **Adapt to the platform's input and space.** On [iPhone](https://developer.apple.com/design/human-interface-guidelines/designing-for-ios), prioritize the current task and reachable actions in compact layouts. On [iPad](https://developer.apple.com/design/human-interface-guidelines/designing-for-ipados), make useful space for content and selection, and adapt as the window shrinks; account for keyboard, pointer, and touch. On [Mac](https://developer.apple.com/design/human-interface-guidelines/designing-for-macos), use resizable windows, menus and shortcuts, and sidebars or inspectors when they help the workflow. Preserve consistent intent across platforms and let the presentation adapt.

**Study the interaction rather than the look.** Compare the same task on comparable devices and record what the app makes easy, how advanced features are reached, and what you actually saw. For example:

| App | Documented technique | Takeaway |
|---|---|---|
| [Things 3](https://culturedcode.com/things/support/articles/2803584/) | Quick Find jumps to views or matches titles; Continue Search expands into notes, checklists, and completed items. | Give the common search a short path, with explicit depth when needed. |
| [iA Writer](https://ia.net/writer/support/editor/focus-mode) | Focus Mode changes the emphasis of existing text and lives in the Mac menu or iPhone’s formatting controls. | Keep the document central and place the same capability where each platform expects it. |
| [Ko Notes](https://apps.apple.com/us/app/ko-notes/id6825780460) | Typing finds notes; the same text can become a new note. One in-app purchase unlocks iPhone and Mac. | Combine capture and retrieval when the shared input makes both predictable. |

## 3. Verify on the native target

- Exercise the common task and one advanced path with representative real data. Check empty, loading, and error states that the change touches. Verify that fewer controls on the screen still leave important functionality discoverable.
- Check the affected targets at materially different widths or window sizes and with the inputs they support. For UI changes, check light and dark appearance, VoiceOver labels and order, keyboard focus where relevant, Dynamic Type on iOS/iPadOS, and reduced motion where applicable. Use the local HIG articles for the behavior you are checking.
- Use native previews to inspect states and the relevant simulator or Mac/device to drive interactions. Run the project's build and tests on its supported host. State which targets, settings, and interactions you observed and which need a macOS host or device.
