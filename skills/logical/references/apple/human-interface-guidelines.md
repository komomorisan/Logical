# Apple Human Interface Guidelines — offline companion

Use this reference for design decisions on Apple platforms. It gives implementation-oriented guidance in Logical’s own words; the links point to Apple for diagrams, exact specifications, and recent revisions. Apple’s [Website Terms of Use](https://www.apple.com/legal/internet-services/terms/site.html#content) restrict redistribution of site content, so Apple’s original articles are not bundled with the skill.

The [English HIG](https://developer.apple.com/design/human-interface-guidelines/) topic tree checked December 29, 2026 contained **173 pages**: the landing page, **14 category pages**, and **158 articles**. All articles are indexed below by topic. The scope is the HIG itself; related framework documentation, videos, and [What’s New](https://developer.apple.com/design/whats-new/) are separate.

If `~/.local/share/logical/apple/human-interface-guidelines.md` is available, use it for the full article text. Find the article by title in its index and read from its `HIG:` marker to the next marker. Otherwise read the relevant entries below and open the directly linked Apple article when you need exact wording, diagrams, or current behavior.

## Load the relevant section

| What you’re deciding | Read |
|---|---|
| How an app should feel on a particular device | [Getting started](#getting-started) |
| Accessibility, adaptive layout, color, type, motion, materials, language | [Foundations](#foundations) |
| How to support a task or respond to a state change | [Patterns](#patterns) |
| Which system UI primitive to use | [Components](#components) |
| How someone enters data, targets controls, or navigates with hardware | [Inputs](#inputs) |
| How to integrate an Apple framework, service, or system capability | [Technologies](#technologies) |

Find an article by its Apple title or URL slug, then read the enclosing section. Start with the target platform and primary input, select the system pattern and component, and verify behavior with the platform’s accessibility and appearance settings. In particular, keep the same task model across devices while letting each platform choose its own presentation, controls, and shortcuts.

When turning guidance into a design or review:

1. Name the platform, input methods, and task; choose guidance for the primary case before adding adaptations.
2. Check the foundation, pattern, and component entries together. Resolve conflicts in favor of the task and the platform’s actual interaction model.
3. Define idle, loading, empty, focused, disabled, success, and error states where relevant. Check interruption, recovery, privacy, and content at large text sizes.
4. Verify against the real device or simulator in light and dark appearances, increased contrast, reduced motion, VoiceOver or the platform’s keyboard navigation, and a narrow or constrained viewport.
5. When quoting Apple as an authority, use the linked source rather than treating this summary as the specification.

## Getting started

[Apple topic index](https://developer.apple.com/design/human-interface-guidelines/getting-started) · 9 articles

- [Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles) — Make purpose and hierarchy immediately apparent. Use familiar patterns for predictability, respond visibly to actions, and let people direct the experience. Spend visual novelty on what distinguishes the product.
- [Designing for iOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ios) — Make common actions easy in brief, mobile sessions. Adapt to orientation and available space, keep content clear of system obstructions, and plan for interruption and resumption.
- [Designing for iPadOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ipados) — Use the canvas for useful parallel context, such as a sidebar and detail pane. Let the same workflow compress in narrow windows; support touch, keyboard, pointer, and Pencil where they help.
- [Designing for macOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-macos) — Design resizable windows and rich keyboard/pointer workflows. Recognizable menu-bar commands, keyboard shortcuts, file handling, and work across multiple windows make a Mac app feel native.
- [Designing for tvOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-tvos) — Optimize for the couch: obvious focus, generous separation, legible type at a distance, and a short path to content. Verify remote traversal in every direction.
- [Designing for visionOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-visionos) — Start with windows for familiar tasks, then use space or immersion when it improves the experience. Use comfortable placement, system input behaviors, and clear paths back to the surroundings.
- [Designing for watchOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-watchos) — Prioritize a glance, one decision, or a quick interaction. Make timely information available through system surfaces and avoid workflows that require protracted input.
- [Designing for games](https://developer.apple.com/design/human-interface-guidelines/designing-for-games) — Put play first. Preserve progress during interruptions, adapt presentation and input to the device, and account for accessibility in both gameplay and menus.
- [Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo) — Carry the current task, selection, and relevant position across the open and closed displays. Use the extra room for meaningful side-by-side context and handle a display change during interaction.

## Foundations

[Apple topic index](https://developer.apple.com/design/human-interface-guidelines/foundations) · 18 articles

- [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) — Use semantic controls and meaningful labels, preserve reading and focus order, and provide alternatives to color, sound, or gesture alone. Test large text, contrast, reduced motion, VoiceOver, keyboard and alternative input. Reflow content before shrinking or clipping it.
- [App icons](https://developer.apple.com/design/human-interface-guidelines/app-icons) — Use a recognizable, simplified idea that survives small sizes. Follow each platform’s layer, mask, appearance, and rendering conventions; preview at the sizes and in the surroundings where the system displays it.
- [Branding](https://developer.apple.com/design/human-interface-guidelines/branding) — Express identity through content, voice, imagery, or a restrained visual accent. Familiar system controls should keep their meaning and behavior; recurring logos consume attention without helping the task.
- [Color](https://developer.apple.com/design/human-interface-guidelines/color) — Prefer semantic system colors when the purpose matches. Check combinations in light, dark, and heightened-contrast settings; give status an independent cue such as a label or symbol.
- [Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode) — Choose adaptive surface and foreground colors, and review custom assets against both appearances. A literal inversion can break depth cues, contrast, and brand imagery.
- [Icons](https://developer.apple.com/design/human-interface-guidelines/icons) — Use familiar, simple metaphors and consistent optical weight. Pair unfamiliar glyphs with language and give every icon-only action an accessible name.
- [Images](https://developer.apple.com/design/human-interface-guidelines/images) — Match resolution to the displayed size and density, keep important content clear of crops, and choose a suitable appearance variant. Supply descriptions for meaningful images and test layered artwork on surfaces that animate it.
- [Immersive experiences](https://developer.apple.com/design/human-interface-guidelines/immersive-experiences) — Give people control over entering and leaving immersion. Prefer gradual transitions, a stable frame of reference, and restrained motion; respect the need to remain aware of the real environment.
- [Inclusion](https://developer.apple.com/design/human-interface-guidelines/inclusion) — Check examples, language, and imagery for cultural and demographic assumptions. Offer meaningful choices and confirm the design with people who have different needs and backgrounds.
- [Layout](https://developer.apple.com/design/human-interface-guidelines/layout) — Use alignment, spacing, and safe regions to guide attention. Adapt to actual content and available size rather than device names; test orientation, large text, multitasking, and live resizing.
- [Materials](https://developer.apple.com/design/human-interface-guidelines/materials) — Establish hierarchy through system materials and reserve translucent control treatments for the appropriate functional layers. Test foreground contrast on real backgrounds, in both appearances, and with transparency reduction enabled.
- [Motion](https://developer.apple.com/design/human-interface-guidelines/motion) — Animate cause and effect, continuity, or a meaningful change. Avoid lengthy, gratuitous transitions and provide an equivalent when reduced motion is enabled.
- [Privacy](https://developer.apple.com/design/human-interface-guidelines/privacy) — Collect only what a task needs, explain the benefit in context, and request access when needed. Design useful recovery after denial and protect sensitive content in system-visible surfaces.
- [Right to left](https://developer.apple.com/design/human-interface-guidelines/right-to-left) — Use leading and trailing alignment and mirror relationships that express reading direction. Preserve meanings such as media playback or real-world orientation; check mixed-direction text and localized layouts.
- [SF Symbols](https://developer.apple.com/design/human-interface-guidelines/sf-symbols) — Look up the intended symbol meaning, supported deployment targets, and rendering mode. Match weight and scale to nearby text, and respect restrictions on reserved symbols.
- [Spatial layout](https://developer.apple.com/design/human-interface-guidelines/spatial-layout) — Keep important objects within comfortable reach or view, and use depth to explain relationships. Account for physical scale, occlusion, gaze targeting, and repositioning.
- [Typography](https://developer.apple.com/design/human-interface-guidelines/typography) — Use semantic system text styles and Dynamic Type where applicable. Scale custom type deliberately, reflow content at large sizes, and test weight, line length, and truncation in context.
- [Writing](https://developer.apple.com/design/human-interface-guidelines/writing) — Use clear labels, consistent words, and short action-oriented instructions. Describe outcomes and recovery in error messages, and leave room for translation.

## Patterns

[Apple topic index](https://developer.apple.com/design/human-interface-guidelines/patterns) · 25 articles

- [Charting data](https://developer.apple.com/design/human-interface-guidelines/charting-data) — Start with the comparison people need to make. Pick a mark and scale that communicate it honestly; describe the main finding and make the underlying data available in an accessible form.
- [Collaboration and sharing](https://developer.apple.com/design/human-interface-guidelines/collaboration-and-sharing) — Make the difference between sending a separate copy and inviting people into a shared item clear. Surface who has access and use familiar system sharing and permission flows.
- [Drag and drop](https://developer.apple.com/design/human-interface-guidelines/drag-and-drop) — Show what is being dragged, visibly accept valid destinations, and make copy versus move behavior predictable. Provide another way to do the same work.
- [Entering data](https://developer.apple.com/design/human-interface-guidelines/entering-data) — Reduce typing with sensible defaults, the matching input type, and useful suggestions. Explain constraints beforehand, identify problems near the relevant field, and preserve the rest of the entry.
- [Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback) — Match feedback strength to consequence. Prefer direct, local state changes for routine success; reserve interruptive messages for issues that require attention or a choice.
- [File management](https://developer.apple.com/design/human-interface-guidelines/file-management) — Work with the platform’s file pickers, document conventions, and user-chosen locations. Keep open, save, export, and sharing behaviors distinct and preserve work through interruptions.
- [Going full screen](https://developer.apple.com/design/human-interface-guidelines/going-full-screen) — Use full screen when attention or canvas size improves the task. Honor standard entry and exit behavior and keep needed controls discoverable.
- [Launching](https://developer.apple.com/design/human-interface-guidelines/launching) — Show usable content quickly and restore relevant context. A launch screen serves as a visual bridge to the initial interface, so avoid treating it as an advertisement or onboarding screen.
- [Live-viewing apps](https://developer.apple.com/design/human-interface-guidelines/live-viewing-apps) — Make it clear what’s playing, what’s next, and whether playback is real-time or delayed. Keep recovery and the return to live content easy to find.
- [Loading](https://developer.apple.com/design/human-interface-guidelines/loading) — Show cached or partial content as soon as it helps. Use determinate progress when it can be measured, describe long waits, and give people cancellation or retry when practical.
- [Managing accounts](https://developer.apple.com/design/human-interface-guidelines/managing-accounts) — Defer authentication until there’s a clear reason. Support familiar credentials and recovery, and make account deletion easy to find when account creation is offered.
- [Managing notifications](https://developer.apple.com/design/human-interface-guidelines/managing-notifications) — Earn permission in context. Send actionable, timely messages, offer useful controls for categories of updates, and keep sensitive details out of exposed surfaces.
- [Modality](https://developer.apple.com/design/human-interface-guidelines/modality) — Interrupt the current context only for a focused task or decision that deserves it. Use a presentation proportional to the interruption, offer an obvious exit, and return to the original task coherently.
- [Multitasking](https://developer.apple.com/design/human-interface-guidelines/multitasking) — Keep editing and navigation state independent for each window or scene. Adapt to changing window sizes and handle suspension, interruption, or a switch to another app.
- [Offering help](https://developer.apple.com/design/human-interface-guidelines/offering-help) — Explain difficult steps in place; keep longer help easy to find and organized by what people want to accomplish. Prefer improved labels or controls when help is compensating for ambiguity.
- [Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding) — Let people reach useful work early. Teach a feature at the moment it matters, keep general introductions brief, and allow people to skip them where possible.
- [Playing audio](https://developer.apple.com/design/human-interface-guidelines/playing-audio) — Match playback behavior to the type of audio. Respect other playback, interruptions, system routes, external controls, and expectations about automatic playback.
- [Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics) — Tie haptics to a clear interaction or event, favor familiar system patterns, and avoid fatigue. Retain visual or audible alternatives where feedback affects the task.
- [Playing video](https://developer.apple.com/design/human-interface-guidelines/playing-video) — Prefer recognizable playback controls and platform playback capabilities. Honor captions and audio preferences; preserve position when switching presentation or returning after an interruption.
- [Printing](https://developer.apple.com/design/human-interface-guidelines/printing) — Use the system flow and produce a paper-appropriate rendition. Check pagination, cropping, and legibility without on-screen controls or backgrounds.
- [Ratings and reviews](https://developer.apple.com/design/human-interface-guidelines/ratings-and-reviews) — Use the system request mechanism at a natural stopping point after meaningful use. Avoid prompts during startup, active work, or an error.
- [Searching](https://developer.apple.com/design/human-interface-guidelines/searching) — Make scope clear, return useful results promptly, and retain the query when inspecting a result. Handle the idle, loading, no-results, and failure states separately.
- [Settings](https://developer.apple.com/design/human-interface-guidelines/settings) — Choose useful defaults and put frequent task controls next to the task. Use recognizable platform locations for app preferences and distinguish them from document-specific choices.
- [Undo and redo](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo) — Make reversible changes feel safe. Group edits into meaningful steps, label what will be reversed where possible, and use familiar commands and gestures.
- [Workouts](https://developer.apple.com/design/human-interface-guidelines/workouts) — Make running metrics easy to read while moving. Distinguish pause from end, keep the most frequent controls immediately available, and handle an interrupted workout without losing the session.

## Components

[Apple topic index](https://developer.apple.com/design/human-interface-guidelines/components) · 64 articles in eight groups

### Content

[Apple group](https://developer.apple.com/design/human-interface-guidelines/content)

- [Charts](https://developer.apple.com/design/human-interface-guidelines/charts) — Keep labels and scales legible, highlight meaningful comparisons, and expose important values through accessible descriptions or interactions.
- [Image views](https://developer.apple.com/design/human-interface-guidelines/image-views) — Choose fit when edge content matters and crop only when the important subject survives. Preserve aspect ratio and separate decorative from informative imagery for accessibility.
- [Text views](https://developer.apple.com/design/human-interface-guidelines/text-views) — Use for multiline text, including longer editing or selection tasks. Handle keyboard, selection, scrolling, and accessibility without forcing a fixed text size.
- [Web views](https://developer.apple.com/design/human-interface-guidelines/web-views) — Embed web content if it belongs in the workflow; hand off general browsing where appropriate. Make loading, failures, navigation, and external transitions intelligible.

### Layout and organization

[Apple group](https://developer.apple.com/design/human-interface-guidelines/layout-and-organization)

- [Boxes](https://developer.apple.com/design/human-interface-guidelines/boxes) — Group controls or information with a shared purpose; add a short label when the grouping isn’t obvious. Excessive borders weaken hierarchy.
- [Collections](https://developer.apple.com/design/human-interface-guidelines/collections) — Choose a flexible grid or arrangement for visual peers. Preserve item identity, selection, traversal, and readable sizing as the layout changes.
- [Column views](https://developer.apple.com/design/human-interface-guidelines/column-views) — Display successive levels of a hierarchy in adjacent columns when parent context matters. Make the current location and selection easy to identify.
- [Disclosure controls](https://developer.apple.com/design/human-interface-guidelines/disclosure-controls) — Reveal optional detail in place, keep the expanded state apparent, and avoid hiding information needed to complete the primary task.
- [Labels](https://developer.apple.com/design/human-interface-guidelines/labels) — Identify associated content or controls in concise language. Keep static text visually distinct from actions and make the association available to assistive technologies.
- [Lists and tables](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables) — Use predictable row structure, concise primary labels, and alignment for scanning. Preserve selection and provide standard editing, sorting, or row actions where useful.
- [Lockups](https://developer.apple.com/design/human-interface-guidelines/lockups) — Group a media item’s art, title, and optional metadata as one selectable unit. On TV, check the focused appearance and spacing around the enlarged item.
- [Outline views](https://developer.apple.com/design/human-interface-guidelines/outline-views) — Use expandable rows to reveal parent-child relationships. Make depth, disclosure, and selection distinguishable, including during keyboard navigation.
- [Split views](https://developer.apple.com/design/human-interface-guidelines/split-views) — Keep navigation and detail visible together when space permits. Define how columns collapse and preserve the active detail when changing window size.
- [Tab views](https://developer.apple.com/design/human-interface-guidelines/tab-views) — Present related panes as peers within a view. Keep labels short and distinguish tabs for swapping panes from tabs that represent app-level destinations.

### Menus and actions

[Apple group](https://developer.apple.com/design/human-interface-guidelines/menus-and-actions)

- [Activity views](https://developer.apple.com/design/human-interface-guidelines/activity-views) — Hand off sharing and related actions to the system. Supply appropriate item data and previews so destinations receive what the user expects.
- [Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons) — Choose native styles to show emphasis and role. Use clear action wording and reserve strong prominence for the main action in a group.
- [Context menus](https://developer.apple.com/design/human-interface-guidelines/context-menus) — Offer a small set of commands for the targeted item. Keep critical actions reachable through a visible or otherwise discoverable alternative.
- [Dock menus](https://developer.apple.com/design/human-interface-guidelines/dock-menus) — Provide a small set of app-level commands or quick destinations worth reaching from the Dock. Avoid duplicating an entire menu bar.
- [Edit menus](https://developer.apple.com/design/human-interface-guidelines/edit-menus) — Use standard editing behavior for selection. Include extra commands only when they apply directly to the selected content.
- [Home Screen quick actions](https://developer.apple.com/design/human-interface-guidelines/home-screen-quick-actions) — Provide quick entry to genuinely common tasks. Use short labels and route directly to the correct task context.
- [Menus](https://developer.apple.com/design/human-interface-guidelines/menus) — Group related commands, use recognizable action names and roles, and make states clear. Keep deeply nested hierarchies rare.
- [Ornaments](https://developer.apple.com/design/human-interface-guidelines/ornaments) — Place related controls beside a visionOS window where they can remain accessible without obscuring its content. Avoid adding them for decoration.
- [Pop-up buttons](https://developer.apple.com/design/human-interface-guidelines/pop-up-buttons) — Reveal a list of mutually exclusive choices and show the current value in the resting control.
- [Pull-down buttons](https://developer.apple.com/design/human-interface-guidelines/pull-down-buttons) — Reveal related actions from a compact control. The label should explain what the menu contains rather than implying it stores a selected value.
- [The menu bar](https://developer.apple.com/design/human-interface-guidelines/the-menu-bar) — Follow platform conventions for menu names, placement, and standard shortcuts. Keep commands available in expected menus even when a toolbar makes them faster to reach.
- [Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars) — Include the actions most useful for the current view, group related actions, and manage overflow in small windows. Keep navigation, actions, and content distinct.

### Navigation and search

[Apple group](https://developer.apple.com/design/human-interface-guidelines/navigation-and-search)

- [Path controls](https://developer.apple.com/design/human-interface-guidelines/path-controls) — Expose location in a hierarchy and allow movement to ancestors when it helps. Keep enough context visible to distinguish similar names.
- [Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields) — Use native search styling and behavior. Identify scope, support clearing and refinement, and preserve the query through result navigation.
- [Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars) — Organize important modes or sections by recognizable names. Show selection and predictable expansion, and provide a coherent compact navigation state.
- [Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars) — Represent stable top-level destinations; keep actions elsewhere. Use short labels, preserve navigation state by destination when appropriate, and let the platform adapt presentation.
- [Token fields](https://developer.apple.com/design/human-interface-guidelines/token-fields) — Turn discrete entries such as recipients into identifiable, removable units. Support discovery, keyboard editing, disambiguation, and entry errors.

### Presentation

[Apple group](https://developer.apple.com/design/human-interface-guidelines/presentation)

- [Action sheets](https://developer.apple.com/design/human-interface-guidelines/action-sheets) — Present choices about an action the user just initiated. Label results accurately and identify destructive choices with the system role.
- [Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts) — Reserve alerts for information or decisions requiring immediate attention. Keep text specific, use actionable button labels, and place the safer default appropriately.
- [Page controls](https://developer.apple.com/design/human-interface-guidelines/page-controls) — Show position among a finite set of sibling pages. Distinguish the active indicator and maintain predictable paging behavior.
- [Panels](https://developer.apple.com/design/human-interface-guidelines/panels) — Keep inspectors or utility controls associated with the work they support. Use standard system panels for established tasks instead of building new versions.
- [Popovers](https://developer.apple.com/design/human-interface-guidelines/popovers) — Anchor transient content to the triggering control. Keep the scope small, avoid stacking, and establish what dismissal means for unsaved changes.
- [Scroll views](https://developer.apple.com/design/human-interface-guidelines/scroll-views) — Make overflow apparent and keep scrolling responsive. Avoid conflicting nested gestures and preserve the user’s place when nearby content changes.
- [Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets) — Use for a focused subtask that benefits from connection to its parent. Make completion and cancellation distinct and choose a size that accommodates the work.
- [Windows](https://developer.apple.com/design/human-interface-guidelines/windows) — Respect user sizing, placement, and standard window controls. Give each window a clear identity and restore relevant state when appropriate.

### Selection and input

[Apple group](https://developer.apple.com/design/human-interface-guidelines/selection-and-input)

- [Color wells](https://developer.apple.com/design/human-interface-guidelines/color-wells) — Display the current color and use a familiar color chooser. Provide other cues when the color itself carries important information.
- [Combo boxes](https://developer.apple.com/design/human-interface-guidelines/combo-boxes) — Let people choose a suggestion or enter their own value when both are valid. Keep suggestions, current input, and accepted result distinguishable.
- [Digit entry views](https://developer.apple.com/design/human-interface-guidelines/digit-entry-views) — Present the expected numeric input clearly, show progress through entry, and support editing or correction. Use system autofill for codes when available.
- [Image wells](https://developer.apple.com/design/human-interface-guidelines/image-wells) — Show the current image and make replacing or removing it evident when allowed. Offer another path when drag and drop is supported.
- [Pickers](https://developer.apple.com/design/human-interface-guidelines/pickers) — Choose a native picker suited to option count and data type. Display the current selection and let people make a choice without excessive navigation.
- [Segmented controls](https://developer.apple.com/design/human-interface-guidelines/segmented-controls) — Use for a few closely related options of comparable weight. Keep labels short and avoid using the segments as a collection of unrelated commands.
- [Sliders](https://developer.apple.com/design/human-interface-guidelines/sliders) — Use for an approximate position within a known range. Label the range or current value where it matters, and offer precise input when the task requires it.
- [Steppers](https://developer.apple.com/design/human-interface-guidelines/steppers) — Use for predictable increments of a discrete value. Keep the affected value visible and consider direct entry for long ranges.
- [Text fields](https://developer.apple.com/design/human-interface-guidelines/text-fields) — Put persistent labels beside or above fields where meaning might otherwise vanish. Use the right content type, keyboard, completion behavior, and error state.
- [Toggles](https://developer.apple.com/design/human-interface-guidelines/toggles) — Use for a persistent two-state setting rather than a one-time command. State clearly what the setting affects and reflect the new state immediately.
- [Virtual keyboards](https://developer.apple.com/design/human-interface-guidelines/virtual-keyboards) — Choose the system keyboard configuration for the data, keep the active input visible, and account for transitions between software keyboard, hardware keyboard, and other inputs.

### Status

[Apple group](https://developer.apple.com/design/human-interface-guidelines/status)

- [Activity rings](https://developer.apple.com/design/human-interface-guidelines/activity-rings) — Preserve the system meaning and appearance when representing Apple activity rings; choose a different graphic for unrelated goals.
- [Gauges](https://developer.apple.com/design/human-interface-guidelines/gauges) — Use for a current measurement within a meaningful range. Label units or thresholds and keep the distinction from a control or task-progress indicator clear.
- [Progress indicators](https://developer.apple.com/design/human-interface-guidelines/progress-indicators) — Use determinate progress when the work can be measured and an indeterminate indicator when only activity is known. Put the signal near the affected task.
- [Rating indicators](https://developer.apple.com/design/human-interface-guidelines/rating-indicators) — Communicate a rating and its scale clearly. Make it evident whether the value is merely displayed or can be set.

### System experiences

[Apple group](https://developer.apple.com/design/human-interface-guidelines/system-experiences)

- [App Shortcuts](https://developer.apple.com/design/human-interface-guidelines/app-shortcuts) — Expose repeatable, meaningful actions that work without navigating the app. Use recognizable names and make the result or required follow-up clear.
- [Complications](https://developer.apple.com/design/human-interface-guidelines/complications) — Put the single most valuable glanceable data point on the watch face. Adapt to available families and take people to the related detail when tapped.
- [Controls](https://developer.apple.com/design/human-interface-guidelines/controls) — Expose a useful action or toggle in system control surfaces. Show the current state when applicable and keep naming meaningful outside the app.
- [Live Activities](https://developer.apple.com/design/human-interface-guidelines/live-activities) — Track a time-bounded event, report changes worth seeing, and terminate cleanly. Prioritize a small set of data for compact and glanceable presentations.
- [Notifications](https://developer.apple.com/design/human-interface-guidelines/notifications) — Name the event and why it matters, keep the content brief, and provide actions people can use immediately. Set urgency and preview detail to fit the situation.
- [Snippets](https://developer.apple.com/design/human-interface-guidelines/snippets) — Show the part of an action’s result people need at a glance. Use focused interactions for follow-up and keep the flow useful without opening the whole app.
- [Status bars](https://developer.apple.com/design/human-interface-guidelines/status-bars) — Preserve legibility over varying backgrounds and let the system communicate device state. Hide the status bar only when the experience warrants it.
- [Top Shelf](https://developer.apple.com/design/human-interface-guidelines/top-shelf) — Surface engaging, current content when the app is highlighted on the TV Home Screen. Deep-link to the item presented and preview the artwork from a distance.
- [Watch faces](https://developer.apple.com/design/human-interface-guidelines/watch-faces) — Distribute configurations that help a specific activity or need. Check the complications and provide context for what the person is adding.
- [Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets) — Prioritize key data for each size and context, support meaningful quick actions where applicable, and deep-link to relevant content. Test appearances and check what’s exposed while locked.

## Inputs

[Apple topic index](https://developer.apple.com/design/human-interface-guidelines/inputs) · 13 articles

- [Action button](https://developer.apple.com/design/human-interface-guidelines/action-button) — Make an assigned hardware action fast and predictable. Confirm state changes appropriately and offer configuration where it helps the person choose what the button does.
- [Apple Pencil and Scribble](https://developer.apple.com/design/human-interface-guidelines/apple-pencil-and-scribble) — Distinguish precise drawing or handwriting from touch navigation. Support normal text entry and constrain Pencil-specific shortcuts to actions people can discover and control.
- [Camera Control](https://developer.apple.com/design/human-interface-guidelines/camera-control) — Align with people’s expectations of a camera control. Prioritize capture, make related adjustments fast, and preserve an equivalent on-screen route.
- [Digital Crown](https://developer.apple.com/design/human-interface-guidelines/digital-crown) — Use for continuous scrolling, selection, or adjustment when the direction and pacing feel natural. Give immediate feedback and keep other available input methods coherent.
- [Eyes](https://developer.apple.com/design/human-interface-guidelines/eyes) — Size and separate targets so gaze-assisted selection is comfortable, and use system hover feedback where applicable. Treat looking and activation as distinct events.
- [Focus and selection](https://developer.apple.com/design/human-interface-guidelines/focus-and-selection) — Make the current interaction target clear, and distinguish it from selection and activation. Verify directional traversal and return focus at stable locations.
- [Game controls](https://developer.apple.com/design/human-interface-guidelines/game-controls) — Support the input that fits the game and use recognizable controller mappings. Adapt prompts when devices change and support accessible operation through menus as well as play.
- [Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures) — Use established gestures for familiar work, preserve system-level gestures, and provide a discoverable alternative to any gesture required for progress.
- [Gyroscope and accelerometer](https://developer.apple.com/design/human-interface-guidelines/gyro-and-accelerometer) — Use motion only when it offers a clear advantage. Account for different postures and physical capabilities, and supply non-motion input where feasible.
- [Keyboards](https://developer.apple.com/design/human-interface-guidelines/keyboards) — Offer standard shortcuts and predictable focus/navigation. Keep text-entry behavior consistent and distinguish ordinary keyboard navigation from system accessibility navigation.
- [Nearby interactions](https://developer.apple.com/design/human-interface-guidelines/nearby-interactions) — Identify the nearby object or device and show useful direction or distance cues. Explain loss of tracking and offer a way to continue if it’s unavailable.
- [Pointing devices](https://developer.apple.com/design/human-interface-guidelines/pointing-devices) — Match platform pointer shapes and hover conventions, provide sensible hit regions, and ensure the key workflow still works where hover is absent.
- [Remotes](https://developer.apple.com/design/human-interface-guidelines/remotes) — Respect the remote’s standard actions. Keep directional movement, back navigation, and playback predictable throughout the interface.

## Technologies

[Apple topic index](https://developer.apple.com/design/human-interface-guidelines/technologies) · 29 articles

- [AirPlay](https://developer.apple.com/design/human-interface-guidelines/airplay) — Provide the familiar output route control, clarify the selected destination, and handle disconnects and returns to local playback.
- [Always On](https://developer.apple.com/design/human-interface-guidelines/always-on) — Keep the reduced-update presentation useful at a glance. Hide sensitive detail when appropriate and avoid stale data that appears current.
- [App Clips](https://developer.apple.com/design/human-interface-guidelines/app-clips) — Deliver the specific task invoked with little setup; preserve context if the full app is installed or opened. Ask for information only when necessary.
- [Apple In-App Purchase](https://developer.apple.com/design/human-interface-guidelines/apple-in-app-purchase) — Clearly explain digital goods or access, including subscription cost and terms. Support restoration and handle pending, cancelled, or failed purchases distinctly.
- [Apple Pay](https://developer.apple.com/design/human-interface-guidelines/apple-pay) — Use the approved payment controls and clarify totals before authorization. Distinguish the payment action from the mark showing payment availability.
- [Augmented reality](https://developer.apple.com/design/human-interface-guidelines/augmented-reality) — Help people scan and position content without adding unnecessary physical effort. Provide placement cues and recovery when tracking or surfaces are unsuitable.
- [CareKit](https://developer.apple.com/design/human-interface-guidelines/carekit) — Organize care plans around actionable tasks, comprehensible progress, and reachable contacts. Make sensitive health content and sharing boundaries clear.
- [CarPlay](https://developer.apple.com/design/human-interface-guidelines/carplay) — Prioritize actions appropriate while driving and rely on approved CarPlay templates. Minimize visual or manual load; avoid dependencies on phone interaction during a drive.
- [Game Center](https://developer.apple.com/design/human-interface-guidelines/game-center) — Use the system’s social, achievement, and competition experiences consistently. Make the meaning of achievements and leaderboard scores understandable from gameplay.
- [Generative AI](https://developer.apple.com/design/human-interface-guidelines/generative-ai) — Make generation understandable and optional where possible. Give people control over inputs and outputs, surface uncertainty, and support review or regeneration before consequential use.
- [HealthKit](https://developer.apple.com/design/human-interface-guidelines/healthkit) — Request only the health data types needed, in a context that explains the benefit. Handle partial access and protect sensitive results throughout the app.
- [HomeKit](https://developer.apple.com/design/human-interface-guidelines/homekit) — Use familiar names and groupings for homes, rooms, and accessories. Reflect current and pending state accurately, and account for unavailable devices and shared access.
- [iCloud](https://developer.apple.com/design/human-interface-guidelines/icloud) — Keep synced content available with minimal management. Explain useful states such as downloading, offline edits, and conflicts without exposing sync machinery unnecessarily.
- [ID Verifier](https://developer.apple.com/design/human-interface-guidelines/id-verifier) — Explain what identity attributes are needed and why, use the standard verification flow, and minimize retaining or displaying sensitive information.
- [iMessage apps and stickers](https://developer.apple.com/design/human-interface-guidelines/imessage-apps-and-stickers) — Design for quick, conversational use in both compact and expanded presentations. Make sharing explicit and ensure sticker art reads in context.
- [Live Photos](https://developer.apple.com/design/human-interface-guidelines/live-photos) — Show the still representation by default where suitable, use familiar playback cues, and communicate when the live experience survives editing or sharing.
- [Mac Catalyst](https://developer.apple.com/design/human-interface-guidelines/mac-catalyst) — Adapt iPad experiences to desktop sizing and input. Integrate menus, keyboard shortcuts, multiple windows, and Mac navigation conventions rather than merely enlarging the iPad UI.
- [Machine learning](https://developer.apple.com/design/human-interface-guidelines/machine-learning) — Use predictions to reduce work while letting people correct or dismiss them. Explain outcomes when they matter and design for errors and incomplete confidence.
- [Maps](https://developer.apple.com/design/human-interface-guidelines/maps) — Center the map on the task, preserve legible labels and controls, and use distinct, accessible annotations. Provide useful behavior without precise location access when possible.
- [NFC](https://developer.apple.com/design/human-interface-guidelines/nfc) — Set expectations before scanning, indicate a successful read or write, and give clear recovery instructions for failures or unsupported tags.
- [Photo editing](https://developer.apple.com/design/human-interface-guidelines/photo-editing) — Preserve originals with reversible edits and clear previews. Use the system workflow to return the edited result and handle cancellation cleanly.
- [ResearchKit](https://developer.apple.com/design/human-interface-guidelines/researchkit) — Explain consent, participation, and requested data in plain language. Make tasks accessible, account for interruptions, and let participants understand control over their involvement.
- [SharePlay](https://developer.apple.com/design/human-interface-guidelines/shareplay) — Tell participants what state is shared and which controls affect the group. Handle joining, leaving, and independent actions without confusing playback or shared state.
- [ShazamKit](https://developer.apple.com/design/human-interface-guidelines/shazamkit) — Clearly show listening, match, no-match, and retry states. Explain microphone use and present relevant results that help people act on the match.
- [Sign in with Apple](https://developer.apple.com/design/human-interface-guidelines/sign-in-with-apple) — Use Apple’s approved sign-in control, give it appropriate prominence among sign-in methods, and handle private relay email and returning users coherently.
- [Siri](https://developer.apple.com/design/human-interface-guidelines/siri) — Expose natural and clearly named tasks. Keep spoken responses concise and make confirmations or visual results useful without opening the app unnecessarily.
- [Tap to Pay on iPhone](https://developer.apple.com/design/human-interface-guidelines/tap-to-pay-on-iphone) — Differentiate payment from other contactless uses. Prepare the merchant and customer for the handoff and signal success, retry, or cancellation clearly.
- [VoiceOver](https://developer.apple.com/design/human-interface-guidelines/voiceover) — Provide labels, values, roles, and sensible grouping. Verify reading and interaction order, announce relevant changes, and use accessible actions rather than requiring guesswork or a particular gesture.
- [Wallet](https://developer.apple.com/design/human-interface-guidelines/wallet) — Design passes around the information needed at the point of use. Use approved add controls and keep updates and time/location relevance meaningful.
