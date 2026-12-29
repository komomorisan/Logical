# Document Revision History

> Offline Markdown snapshot. [Pinned source](https://github.com/swiftlang/swift-book/blob/0e8aa8c0fb7651714aaafa2c63a974d25244133e/TSPL.docc/RevisionHistory/RevisionHistory.md) · [Book contents](../README.md). Adapted by Logical: source notice added, DocC links localized, and any figures linked to their upstream originals.

Review the recent changes to this book.

**2026-09-14**

- Updated for Swift 6.4.
- Add information about protocols that have superclass requirements
  to the [Class-Only Protocols](../LanguageGuide/Protocols.md#class-only-protocols) section.
- Added information about raw identifiers
  to the [Identifiers](../ReferenceManual/LexicalStructure.md#identifiers) section.
- Added information about body macros
  to the [attached](../ReferenceManual/Attributes.md#attached) section.

**2026-03-23**

- Updated for Swift 6.3.
- Minor corrections and additions throughout.

**2025-12-12**

- Updated for Swift 6.2.3.
- Added the [export](../ReferenceManual/Attributes.md#export) section
  with information about exporting definitions to client modules.

**2025-11-03**

- Updated for Swift 6.2.1.
- Added the [Integer Generic Parameters](../ReferenceManual/GenericParametersAndArguments.md#integer-generic-parameters) section
  with information about generic parameters that have a numeric value.
- Added information to the [Integers](../LanguageGuide/TheBasics.md#integers)
  and [Floating-Point Numbers](../LanguageGuide/TheBasics.md#floating-point-numbers) sections
  about choosing between integers and floating-point numbers.

**2025-09-15**

- Updated for Swift 6.2.
- Added the [Memory Safety](../LanguageGuide/TheBasics.md#memory-safety) section
  with information about issues that Swift helps you prevent.
- Added the [Patterns](../LanguageGuide/ControlFlow.md#patterns) section
  with information about the `if case` syntax.
- Added information about the main actor, isolation, and global actors
  to the [Concurrency](../LanguageGuide/Concurrency.md) chapter.
- Added the [Implicit Conformance to a Protocol](../LanguageGuide/Protocols.md#implicit-conformance-to-a-protocol) section
  with information about conforming to common protocols,
  without writing the conformance explicitly,
  and suppressing implicit conformance.
- Added the [Implicit Constraints](../LanguageGuide/Generics.md#implicit-constraints) section
  with information about generic constraints
  that require conformance to common protocols.

**2025-03-31**

- Updated for Swift 6.1.
- Added the [Opaque Parameter Types](../LanguageGuide/OpaqueTypes.md#opaque-parameter-types) section
  with information about using `some` as a lightweight syntax for generics.
- Added information about the `noasync` argument
  to the [available](../ReferenceManual/Attributes.md#available) section.

**2024-09-23**

- Updated for Swift 6.
- Added the [preconcurrency](../ReferenceManual/Attributes.md#preconcurrency) section
  with information about migrating to strict concurrency checking.
- Added the [Specifying the Error Type](../LanguageGuide/ErrorHandling.md#specifying-the-error-type) section
  with information about throwing errors of a specific type.
- Updated the [Macro-Expansion Expression](../ReferenceManual/Expressions.md#macro-expansion-expression) section,
  now that any macro can be used as a default value for a parameter.
- Added information about package-level access
  to the [Access Control](../LanguageGuide/AccessControl.md) chapter.

**2024-03-05**

- Updated for Swift 5.10.
- Added information about nested protocols
  to the [Delegation](../LanguageGuide/Protocols.md#delegation) section.
- Added deprecation information
  in the [UIApplicationMain](../ReferenceManual/Attributes.md#uiapplicationmain)
  and [NSApplicationMain](../ReferenceManual/Attributes.md#nsapplicationmain) sections.

**2023-12-11**

- Updated for Swift 5.9.2.
- Added information about the `borrowing` and `consuming` modifiers
  to the [Parameter Modifiers](../ReferenceManual/Declarations.md#parameter-modifiers) section.
- Added information in [Declaring Constants and Variables](../LanguageGuide/TheBasics.md#declaring-constants-and-variables)
  about setting a constant's value after its declaration.
- Added more information about tasks, task groups, and task cancellation
  to the [Concurrency](../LanguageGuide/Concurrency.md) chapter.
- Added information in the [Macros](../LanguageGuide/Macros.md) chapter
  about implementing macros in an existing Swift package.
- Updated the [attached](../ReferenceManual/Attributes.md#attached) section,
  now that extension macros have replaced conformance macros.
- Added the [backDeployed](../ReferenceManual/Attributes.md#backdeployed) section
  with information about back deployment.

**2023-09-18**

- Updated for Swift 5.9.
- Added information about `if` and `switch` expressions
  to the [Control Flow](../LanguageGuide/ControlFlow.md) chapter
  and the [Conditional Expression](../ReferenceManual/Expressions.md#conditional-expression) section.
- Added the [Macros](../LanguageGuide/Macros.md) chapter,
  with information about generating code at compile time.
- Expanded the discussion of optionals in [The Basics](../LanguageGuide/TheBasics.md).
- Added an example of concurrency to [A Swift Tour](../GuidedTour/GuidedTour.md).
- Added information about boxed protocol types
  to the [Opaque and Boxed Protocol Types](../LanguageGuide/OpaqueTypes.md) chapter.
- Added information about the `buildPartialBlock(first:)`
  and `buildPartialBlock(accumulated:next:)` methods
  to the [Result Transformations](../ReferenceManual/Attributes.md#result-transformations) section.
- Added visionOS to the lists of platforms in
  [available](../ReferenceManual/Attributes.md#available)
  and [Conditional Compilation Block](../ReferenceManual/Statements.md#conditional-compilation-block).
- Formatted the formal grammar to use blank lines for grouping.

**2023-03-30**

- Updated for Swift 5.8.
- Added the [Deferred Actions](../LanguageGuide/ControlFlow.md#deferred-actions) section,
  showing `defer` outside of error handling.
- Adopted Swift-DocC for publication.
- Minor corrections and additions throughout.

**2022-09-12**

- Updated for Swift 5.7.
- Added the [Sendable Types](../LanguageGuide/Concurrency.md#sendable-types) section,
  with information about sending data between actors and tasks,
  and added information about the `@Sendable` and `@unchecked` attributes
  to the [Sendable](../ReferenceManual/Attributes.md#sendable) and [unchecked](../ReferenceManual/Attributes.md#unchecked) sections.
- Added the [Regular Expression Literals](../ReferenceManual/LexicalStructure.md#regular-expression-literals) section
  with information about creating a regular expression.
- Added information about the short form of `if`-`let`
  to the [Optional Binding](../LanguageGuide/TheBasics.md#optional-binding) section.
- Added information about `#unavailable`
  to the [Checking API Availability](../LanguageGuide/ControlFlow.md#checking-api-availability) section.

**2022-03-14**

- Updated for Swift 5.6.
- Updated the [Explicit Member Expression](../ReferenceManual/Expressions.md#explicit-member-expression) section
  with information about using `#if`
  around chained method calls and other postfix expressions.
- Updated the visual styling of figures throughout.

**2021-09-20**

- Updated for Swift 5.5.
- Added information about asynchronous functions, tasks, and actors
  to the [Concurrency](../LanguageGuide/Concurrency.md) chapter,
  and to the [Actor Declaration](../ReferenceManual/Declarations.md#actor-declaration),
  [Asynchronous Functions and Methods](../ReferenceManual/Declarations.md#asynchronous-functions-and-methods),
  and [Await Operator](../ReferenceManual/Expressions.md#await-operator) sections.
- Updated the [Identifiers](../ReferenceManual/LexicalStructure.md#identifiers) section
  with information about identifiers that start with an underscore.

**2021-04-26**

- Updated for Swift 5.4.
- Added the [Result Builders](../LanguageGuide/AdvancedOperators.md#result-builders)
  and [resultBuilder](../ReferenceManual/Attributes.md#resultbuilder) sections
  with information about result builders.
- Added the [Implicit Conversion to a Pointer Type](../ReferenceManual/Expressions.md#implicit-conversion-to-a-pointer-type) section
  with information about how in-out parameters
  can be implicitly converted to unsafe pointers in a function call.
- Updated the [Variadic Parameters](../LanguageGuide/Functions.md#variadic-parameters)
  and [Function Declaration](../ReferenceManual/Declarations.md#function-declaration) sections,
  now that a function can have multiple variadic parameters.
- Updated the [Implicit Member Expression](../ReferenceManual/Expressions.md#implicit-member-expression) section,
  now that implicit member expressions can be chained together.

**2020-09-16**

- Updated for Swift 5.3.
- Added information about multiple trailing closures
  to the [Trailing Closures](../LanguageGuide/Closures.md#trailing-closures) section,
  and added information about how trailing closures are matched to parameters
  to the [Function Call Expression](../ReferenceManual/Expressions.md#function-call-expression) section.
- Added information about synthesized implementations
  of `Comparable` for enumerations
  to the [Adopting a Protocol Using a Synthesized Implementation](../LanguageGuide/Protocols.md#adopting-a-protocol-using-a-synthesized-implementation) section.
- Added the [Contextual Where Clauses](../LanguageGuide/Generics.md#contextual-where-clauses) section
  now that you can write a generic `where` clause in more places.
- Added the [Unowned Optional References](../LanguageGuide/AutomaticReferenceCounting.md#unowned-optional-references) section
  with information about using unowned references with optional values.
- Added information about the `@main` attribute
  to the [main](../ReferenceManual/Attributes.md#main) section.
- Added `#filePath` to the [Literal Expression](../ReferenceManual/Expressions.md#literal-expression) section,
  and updated the discussion of `#file`.
- Updated the [Escaping Closures](../LanguageGuide/Closures.md#escaping-closures) section,
  now that closures can refer to `self` implicitly in more scenarios.
- Updated the [Handling Errors Using Do-Catch](../LanguageGuide/ErrorHandling.md#handling-errors-using-do-catch)
  and [Do Statement](../ReferenceManual/Statements.md#do-statement) sections,
  now that a `catch` clause can match against multiple errors.
- Added more information about `Any`
  and moved it into the new [Any Type](../ReferenceManual/Types.md#any-type) section.
- Updated the [Property Observers](../LanguageGuide/Properties.md#property-observers) section,
  now that lazy properties can have observers.
- Updated the [Protocol Declaration](../ReferenceManual/Declarations.md#protocol-declaration) section,
  now that members of an enumeration can satisfy protocol requirements.
- Updated the [Stored Variable Observers and Property Observers](../ReferenceManual/Declarations.md#stored-variable-observers-and-property-observers) section
  to describe when the getter is called before the observer.
- Updated the [Memory Safety](../LanguageGuide/MemorySafety.md) chapter
  to mention atomic operations.

**2020-03-24**

- Updated for Swift 5.2.
- Added information about passing a key path instead of a closure
  to the [Key-Path Expression](../ReferenceManual/Expressions.md#key-path-expression) section.
- Added the [Methods with Special Names](../ReferenceManual/Declarations.md#methods-with-special-names) section
  with information about syntactic sugar the lets instances of
  classes, structures, and enumerations be used with function call syntax.
- Updated the [Subscript Options](../LanguageGuide/Subscripts.md#subscript-options) section,
  now that subscripts support parameters with default values.
- Updated the [Self Type](../ReferenceManual/Types.md#self-type) section,
  now that the `Self` can be used in more contexts.
- Updated the [Implicitly Unwrapped Optionals](../LanguageGuide/TheBasics.md#implicitly-unwrapped-optionals) section
  to make it clearer that an implicitly unwrapped optional value
  can be used as either an optional or non-optional value.

**2019-09-10**

- Updated for Swift 5.1.
- Added information about functions
  that specify a protocol that their return value conforms to,
  instead of providing a specific named return type,
  to the [Opaque and Boxed Protocol Types](../LanguageGuide/OpaqueTypes.md) chapter.
- Added information about property wrappers
  to the [Property Wrappers](../LanguageGuide/Properties.md#property-wrappers) section.
- Added information about enumerations and structures
  that are frozen for library evolution
  to the [frozen](../ReferenceManual/Attributes.md#frozen) section.
- Added the [Functions With an Implicit Return](../LanguageGuide/Functions.md#functions-with-an-implicit-return)
  and [Shorthand Getter Declaration](../LanguageGuide/Properties.md#shorthand-getter-declaration) sections
  with information about functions that omit `return`.
- Added information about using subscripts on types
  to the [Type Subscripts](../LanguageGuide/Subscripts.md#type-subscripts) section.
- Updated the [Enumeration Case Pattern](../ReferenceManual/Patterns.md#enumeration-case-pattern) section,
  now that an enumeration case pattern can match an optional value.
- Updated the [Memberwise Initializers for Structure Types](../LanguageGuide/Initialization.md#memberwise-initializers-for-structure-types) section,
  now that memberwise initializers support
  omitting parameters for properties that have a default value.
- Added information about dynamic members
  that are looked up by key path at runtime
  to the [dynamicMemberLookup](../ReferenceManual/Attributes.md#dynamicmemberlookup) section.
- Added `macCatalyst` to the list of target environments
  in [Conditional Compilation Block](../ReferenceManual/Statements.md#conditional-compilation-block).
- Updated the [Self Type](../ReferenceManual/Types.md#self-type) section,
  now that `Self` can be used to refer to the type
  introduced by the current class, structure, or enumeration declaration.

**2019-03-25**

- Updated for Swift 5.0.
- Added the [Extended String Delimiters](../LanguageGuide/StringsAndCharacters.md#extended-string-delimiters) section
  and updated the [String Literals](../ReferenceManual/LexicalStructure.md#string-literals) section
  with information about extended string delimiters.
- Added the [dynamicCallable](../ReferenceManual/Attributes.md#dynamiccallable) section
  with information about dynamically calling instances as functions
  using the `dynamicCallable` attribute.
- Added the [unknown](../ReferenceManual/Attributes.md#unknown) and [Switching Over Future Enumeration Cases](../ReferenceManual/Statements.md#switching-over-future-enumeration-cases) sections
  with information about handling future enumeration cases
  in switch statements using
  the `unknown` switch case attribute.
- Added information about the identity key path (`\.self`)
  to the [Key-Path Expression](../ReferenceManual/Expressions.md#key-path-expression) section.
- Added information about using the less than (`<`) operator
  in platform conditions to the [Conditional Compilation Block](../ReferenceManual/Statements.md#conditional-compilation-block) section.

**2018-09-17**

- Updated for Swift 4.2.
- Added information about accessing all of an enumeration's cases
  to the [Iterating over Enumeration Cases](../LanguageGuide/Enumerations.md#iterating-over-enumeration-cases) section.
- Added information about `#error` and `#warning`
  to the [Compile-Time Diagnostic Statement](../ReferenceManual/Statements.md#compile-time-diagnostic-statement) section.
- Added information about inlining
  to the [Declaration Attributes](../ReferenceManual/Attributes.md#declaration-attributes) section
  under the `inlinable` and  `usableFromInline` attributes.
- Added information about members that are looked up by name at runtime
  to the [Declaration Attributes](../ReferenceManual/Attributes.md#declaration-attributes) section
  under the `dynamicMemberLookup` attribute.
- Added information about the `requires_stored_property_inits` and `warn_unqualified_access` attributes
  to the [Declaration Attributes](../ReferenceManual/Attributes.md#declaration-attributes) section.
- Added information about how to conditionally compile code
  depending on the Swift compiler version being used
  to the [Conditional Compilation Block](../ReferenceManual/Statements.md#conditional-compilation-block) section.
- Added information about `#dsohandle`
  to the [Literal Expression](../ReferenceManual/Expressions.md#literal-expression) section.

**2018-03-29**

- Updated for Swift 4.1.
- Added information about synthesized implementations of equivalence operators
  to the [Equivalence Operators](../LanguageGuide/AdvancedOperators.md#equivalence-operators) section.
- Added information about conditional protocol conformance
  to the [Extension Declaration](../ReferenceManual/Declarations.md#extension-declaration) section
  of the [Declarations](../ReferenceManual/Declarations.md) chapter,
  and to the [Conditionally Conforming to a Protocol](../LanguageGuide/Protocols.md#conditionally-conforming-to-a-protocol) section
  of the [Protocols](../LanguageGuide/Protocols.md) chapter.
- Added information about recursive protocol constraints
  to the [Using a Protocol in Its Associated Type's Constraints](../LanguageGuide/Generics.md#using-a-protocol-in-its-associated-types-constraints) section.
- Added information about
  the `canImport()` and `targetEnvironment()` platform conditions
  to [Conditional Compilation Block](../ReferenceManual/Statements.md#conditional-compilation-block).

**2017-12-04**

- Updated for Swift 4.0.3.
- Updated the [Key-Path Expression](../ReferenceManual/Expressions.md#key-path-expression) section,
  now that key paths support subscript components.

**2017-09-19**

- Updated for Swift 4.0.
- Added information about exclusive access to memory
  to the [Memory Safety](../LanguageGuide/MemorySafety.md) chapter.
- Added the [Associated Types with a Generic Where Clause](../LanguageGuide/Generics.md#associated-types-with-a-generic-where-clause) section,
  now that you can use generic `where` clauses
  to constrain associated types.
- Added information about multiline string literals
  to the [String Literals](../LanguageGuide/StringsAndCharacters.md#string-literals) section
  of the [Strings and Characters](../LanguageGuide/StringsAndCharacters.md) chapter,
  and to the [String Literals](../ReferenceManual/LexicalStructure.md#string-literals) section
  of the [Lexical Structure](../ReferenceManual/LexicalStructure.md) chapter.
- Updated the discussion of the `objc` attribute
  in [Declaration Attributes](../ReferenceManual/Attributes.md#declaration-attributes),
  now that this attribute is inferred in fewer places.
- Added the [Generic Subscripts](../LanguageGuide/Generics.md#generic-subscripts) section,
  now that subscripts can be generic.
- Updated the discussion
  in the [Protocol Composition](../LanguageGuide/Protocols.md#protocol-composition) section
  of the [Protocols](../LanguageGuide/Protocols.md) chapter,
  and in the [Protocol Composition Type](../ReferenceManual/Types.md#protocol-composition-type) section
  of the [Types](../ReferenceManual/Types.md) chapter,
  now that protocol composition types can contain a superclass requirement.
- Updated the discussion of protocol extensions
  in [Extension Declaration](../ReferenceManual/Declarations.md#extension-declaration)
  now that `final` isn't allowed in them.
- Added information about preconditions and fatal errors
  to the [Assertions and Preconditions](../LanguageGuide/TheBasics.md#assertions-and-preconditions) section.

**2017-03-27**

- Updated for Swift 3.1.
- Added the [Extensions with a Generic Where Clause](../LanguageGuide/Generics.md#extensions-with-a-generic-where-clause) section
  with information about extensions that include requirements.
- Added examples of iterating over a range
  to the [For-In Loops](../LanguageGuide/ControlFlow.md#for-in-loops) section.
- Added an example of failable numeric conversions
  to the [Failable Initializers](../LanguageGuide/Initialization.md#failable-initializers) section.
- Added information to the [Declaration Attributes](../ReferenceManual/Attributes.md#declaration-attributes) section
  about using the `available` attribute with a Swift language version.
- Updated the discussion in the [Function Type](../ReferenceManual/Types.md#function-type) section
  to note that argument labels aren't allowed when writing a function type.
- Updated the discussion of Swift language version numbers
  in the [Conditional Compilation Block](../ReferenceManual/Statements.md#conditional-compilation-block) section,
  now that an optional patch number is allowed.
- Updated the discussion
  in the [Function Type](../ReferenceManual/Types.md#function-type) section,
  now that Swift distinguishes between functions that take multiple parameters
  and functions that take a single parameter of a tuple type.
- Removed the Dynamic Type Expression section
  from the [Expressions](../ReferenceManual/Expressions.md) chapter,
  now that `type(of:)` is a Swift standard library function.

**2016-10-27**

- Updated for Swift 3.0.1.
- Updated the discussion of weak and unowned references
  in the [Automatic Reference Counting](../LanguageGuide/AutomaticReferenceCounting.md) chapter.
- Added information about the `unowned`, `unowned(safe)`, and `unowned(unsafe)`
  declaration modifiers
  in the [Declaration Modifiers](../ReferenceManual/Declarations.md#declaration-modifiers) section.
- Added a note to the [Type Casting for Any and AnyObject](../LanguageGuide/TypeCasting.md#type-casting-for-any-and-anyobject) section
  about using an optional value when a value of type `Any` is expected.
- Updated the [Expressions](../ReferenceManual/Expressions.md) chapter
  to separate the discussion of parenthesized expressions and tuple expressions.

**2016-09-13**

- Updated for Swift 3.0.
- Updated the discussion of functions in the [Functions](../LanguageGuide/Functions.md) chapter
  and the [Function Declaration](../ReferenceManual/Declarations.md#function-declaration) section to note that
  all parameters get an argument label by default.
- Updated the discussion of operators
  in the [Advanced Operators](../LanguageGuide/AdvancedOperators.md) chapter,
  now that you implement them as type methods instead of as global functions.
- Added information about the `open` and `fileprivate` access-level modifiers
  to the [Access Control](../LanguageGuide/AccessControl.md) chapter.
- Updated the discussion of `inout` in the [Function Declaration](../ReferenceManual/Declarations.md#function-declaration) section
  to note that it appears in front of a parameter's type
  instead of in front of a parameter's name.
- Updated the discussion of the `@noescape` and `@autoclosure` attributes
  in the [Escaping Closures](../LanguageGuide/Closures.md#escaping-closures) and [Autoclosures](../LanguageGuide/Closures.md#autoclosures) sections
  and the [Attributes](../ReferenceManual/Attributes.md) chapter
  now that they're type attributes, rather than declaration attributes.
- Added information about operator precedence groups
  to the [Precedence for Custom Infix Operators](../LanguageGuide/AdvancedOperators.md#precedence-for-custom-infix-operators) section
  of the [Advanced Operators](../LanguageGuide/AdvancedOperators.md) chapter,
  and to the [Precedence Group Declaration](../ReferenceManual/Declarations.md#precedence-group-declaration) section
  of the [Declarations](../ReferenceManual/Declarations.md) chapter.
- Updated discussion throughout
  to use macOS instead of OS X,
  `Error` instead of `ErrorProtocol`,
  and protocol names such as `ExpressibleByStringLiteral`
  instead of `StringLiteralConvertible`.
- Updated the discussion
  in the [Generic Where Clauses](../LanguageGuide/Generics.md#generic-where-clauses) section
  of the [Generics](../LanguageGuide/Generics.md) chapter
  and in the [Generic Parameters and Arguments](../ReferenceManual/GenericParametersAndArguments.md) chapter,
  now that generic `where` clauses are written at the end of a declaration.
- Updated the discussion in the [Escaping Closures](../LanguageGuide/Closures.md#escaping-closures) section,
  now that closures are nonescaping by default.
- Updated the discussion
  in the [Optional Binding](../LanguageGuide/TheBasics.md#optional-binding) section
  of the [The Basics](../LanguageGuide/TheBasics.md) chapter
  and the [While Statement](../ReferenceManual/Statements.md#while-statement) section
  of the [Statements](../ReferenceManual/Statements.md) chapter,
  now that `if`, `while`, and `guard` statements
  use a comma-separated list of conditions without `where` clauses.
- Added information about switch cases that have multiple patterns
  to the [Switch](../LanguageGuide/ControlFlow.md#switch) section
  of the [Control Flow](../LanguageGuide/ControlFlow.md) chapter
  and the [Switch Statement](../ReferenceManual/Statements.md#switch-statement) section
  of the [Statements](../ReferenceManual/Statements.md) chapter.
- Updated the discussion of function types
  in the [Function Type](../ReferenceManual/Types.md#function-type) section
  now that function argument labels are no longer part of a function's type.
- Updated the discussion of protocol composition types
  in the [Protocol Composition](../LanguageGuide/Protocols.md#protocol-composition) section
  of the [Protocols](../LanguageGuide/Protocols.md) chapter
  and in the [Protocol Composition Type](../ReferenceManual/Types.md#protocol-composition-type) section
  of the [Types](../ReferenceManual/Types.md) chapter
  to use the new `Protocol1 & Protocol2` syntax.
- Updated the discussion in the Dynamic Type Expression section
  to use the new `type(of:)` syntax for dynamic type expressions.
- Updated the discussion of line control statements
  to use the `#sourceLocation(file:line:)` syntax
  in the [Line Control Statement](../ReferenceManual/Statements.md#line-control-statement) section.
- Updated the discussion in [Functions that Never Return](../ReferenceManual/Declarations.md#functions-that-never-return)
  to use the new `Never` type.
- Added information about playground literals
  to the [Literal Expression](../ReferenceManual/Expressions.md#literal-expression) section.
- Updated the discussion in the [In-Out Parameters](../ReferenceManual/Declarations.md#in-out-parameters) section
  to note that only nonescaping closures can capture in-out parameters.
- Updated the discussion about default parameters
  in the [Default Parameter Values](../LanguageGuide/Functions.md#default-parameter-values) section,
  now that they can't be reordered in function calls.
- Updated attribute arguments to use a colon
  in the [Attributes](../ReferenceManual/Attributes.md) chapter.
- Added information about throwing an error
  inside the catch block of a rethrowing function
  to the [Rethrowing Functions and Methods](../ReferenceManual/Declarations.md#rethrowing-functions-and-methods) section.
- Added information about accessing the selector
  of an Objective-C property's getter or setter
  to the [Selector Expression](../ReferenceManual/Expressions.md#selector-expression) section.
- Added information to the [Type Alias Declaration](../ReferenceManual/Declarations.md#type-alias-declaration) section
  about generic type aliases and using type aliases inside of protocols.
- Updated the discussion of function types in the [Function Type](../ReferenceManual/Types.md#function-type) section
  to note that parentheses around the parameter types are required.
- Updated the [Attributes](../ReferenceManual/Attributes.md) chapter
  to note that the `@IBAction`, `@IBOutlet`, and `@NSManaged` attributes
  imply the `@objc` attribute.
- Added information about the `@GKInspectable` attribute
  to the [Declaration Attributes](../ReferenceManual/Attributes.md#declaration-attributes) section.
- Updated the discussion of optional protocol requirements
  in the [Optional Protocol Requirements](../LanguageGuide/Protocols.md#optional-protocol-requirements) section
  to clarify that they're used only in code that interoperates with Objective-C.
- Removed the discussion of explicitly using `let` in function parameters
  from the [Function Declaration](../ReferenceManual/Declarations.md#function-declaration) section.
- Removed the discussion of the `Boolean` protocol
  from the [Statements](../ReferenceManual/Statements.md) chapter,
  now that the protocol has been removed from the Swift standard library.
- Corrected the discussion of the `@NSApplicationMain` attribute
  in the [Declaration Attributes](../ReferenceManual/Attributes.md#declaration-attributes) section.

**2016-03-21**

- Updated for Swift 2.2.
- Added information about how to conditionally compile code
  depending on the version of Swift being used
  to the [Conditional Compilation Block](../ReferenceManual/Statements.md#conditional-compilation-block) section.
- Added information about how to distinguish
  between methods or initializers whose names differ
  only by the names of their arguments
  to the [Explicit Member Expression](../ReferenceManual/Expressions.md#explicit-member-expression) section.
- Added information about the `#selector` syntax
  for Objective-C selectors
  to the [Selector Expression](../ReferenceManual/Expressions.md#selector-expression) section.
- Updated the discussion of associated types
  to use the `associatedtype` keyword
  in the [Associated Types](../LanguageGuide/Generics.md#associated-types)
  and [Protocol Associated Type Declaration](../ReferenceManual/Declarations.md#protocol-associated-type-declaration) sections.
- Updated information about initializers that return `nil`
  before the instance is fully initialized
  in the [Failable Initializers](../LanguageGuide/Initialization.md#failable-initializers) section.
- Added information about comparing tuples
  to the [Comparison Operators](../LanguageGuide/BasicOperators.md#comparison-operators) section.
- Added information about using keywords as external parameter names
  to the [Keywords and Punctuation](../ReferenceManual/LexicalStructure.md#keywords-and-punctuation) section.
- Updated the discussion of the `@objc` attribute
  in the [Declaration Attributes](../ReferenceManual/Attributes.md#declaration-attributes) section to note that
  enumerations and enumeration cases can use this attribute.
- Updated the [Operators](../ReferenceManual/LexicalStructure.md#operators) section
  with discussion of custom operators that contain a dot.
- Added a note
  to the [Rethrowing Functions and Methods](../ReferenceManual/Declarations.md#rethrowing-functions-and-methods) section
  that rethrowing functions can't directly throw errors.
- Added a note to the [Property Observers](../LanguageGuide/Properties.md#property-observers) section
  about property observers being called
  when you pass a property as an in-out parameter.
- Added a section about error handling
  to the [A Swift Tour](../GuidedTour/GuidedTour.md) chapter.
- Updated figures in the
  [Weak References](../LanguageGuide/AutomaticReferenceCounting.md#weak-references)
  section to show the deallocation process more clearly.
- Removed discussion of C-style `for` loops,
  the `++` prefix and postfix operators,
  and the `--` prefix and postfix operators.
- Removed discussion of variable function arguments
  and the special syntax for curried functions.

**2015-10-20**

- Updated for Swift 2.1.
- Updated the [String Interpolation](../LanguageGuide/StringsAndCharacters.md#string-interpolation)
  and [String Literals](../ReferenceManual/LexicalStructure.md#string-literals) sections
  now that string interpolations can contain string literals.
- Added the [Escaping Closures](../LanguageGuide/Closures.md#escaping-closures) section
  with information about the `@noescape` attribute.
- Updated the [Declaration Attributes](../ReferenceManual/Attributes.md#declaration-attributes)
  and [Conditional Compilation Block](../ReferenceManual/Statements.md#conditional-compilation-block) sections
  with information about tvOS.
- Added information about the behavior of in-out parameters
  to the [In-Out Parameters](../ReferenceManual/Declarations.md#in-out-parameters) section.
- Added information to the [Capture Lists](../ReferenceManual/Expressions.md#capture-lists) section
  about how values specified in closure capture lists are captured.
- Updated the
  [Accessing Properties Through Optional Chaining](../LanguageGuide/OptionalChaining.md#accessing-properties-through-optional-chaining)
  section to clarify how assignment through optional chaining
  behaves.
- Improved the discussion of autoclosures
  in the [Autoclosures](../LanguageGuide/Closures.md#autoclosures) section.
- Added an example that uses the `??` operator
  to the [A Swift Tour](../GuidedTour/GuidedTour.md) chapter.

**2015-09-16**

- Updated for Swift 2.0.
- Added information about error handling
  to the [Error Handling](../LanguageGuide/ErrorHandling.md) chapter,
  the [Do Statement](../ReferenceManual/Statements.md#do-statement) section,
  the [Throw Statement](../ReferenceManual/Statements.md#throw-statement) section,
  the [Defer Statement](../ReferenceManual/Statements.md#defer-statement) section,
  and the [Try Operator](../ReferenceManual/Expressions.md#try-operator) section.
- Updated the [Representing and Throwing Errors](../LanguageGuide/ErrorHandling.md#representing-and-throwing-errors) section,
  now that all types can conform to the `ErrorType` protocol.
- Added information about the new `try?` keyword
  to the [Converting Errors to Optional Values](../LanguageGuide/ErrorHandling.md#converting-errors-to-optional-values) section.
- Added information about recursive enumerations
  to the [Recursive Enumerations](../LanguageGuide/Enumerations.md#recursive-enumerations) section
  of the [Enumerations](../LanguageGuide/Enumerations.md) chapter
  and the [Enumerations with Cases of Any Type](../ReferenceManual/Declarations.md#enumerations-with-cases-of-any-type) section
  of the [Declarations](../ReferenceManual/Declarations.md) chapter.
- Added information about API availability checking
  to the [Checking API Availability](../LanguageGuide/ControlFlow.md#checking-api-availability) section
  of the [Control Flow](../LanguageGuide/ControlFlow.md) chapter
  and the [Availability Condition](../ReferenceManual/Statements.md#availability-condition) section
  of the [Statements](../ReferenceManual/Statements.md) chapter.
- Added information about the new `guard` statement
  to the [Early Exit](../LanguageGuide/ControlFlow.md#early-exit) section
  of the [Control Flow](../LanguageGuide/ControlFlow.md) chapter
  and the [Guard Statement](../ReferenceManual/Statements.md#guard-statement) section
  of the [Statements](../ReferenceManual/Statements.md) chapter.
- Added information about protocol extensions
  to the [Protocol Extensions](../LanguageGuide/Protocols.md#protocol-extensions) section
  of the [Protocols](../LanguageGuide/Protocols.md) chapter.
- Added information about access control for unit testing
  to the [Access Levels for Unit Test Targets](../LanguageGuide/AccessControl.md#access-levels-for-unit-test-targets) section
  of the [Access Control](../LanguageGuide/AccessControl.md) chapter.
- Added information about the new optional pattern
  to the [Optional Pattern](../ReferenceManual/Patterns.md#optional-pattern) section
  of the [Patterns](../ReferenceManual/Patterns.md) chapter.
- Updated the [Repeat-While](../LanguageGuide/ControlFlow.md#repeat-while) section
  with information about the `repeat`-`while` loop.
- Updated the [Strings and Characters](../LanguageGuide/StringsAndCharacters.md) chapter,
  now that `String` no longer conforms
  to the `CollectionType` protocol from the Swift standard library.
- Added information about the new Swift standard library
  `print(_:separator:terminator)` function
  to the [Printing Constants and Variables](../LanguageGuide/TheBasics.md#printing-constants-and-variables) section.
- Added information about the behavior
  of enumeration cases with `String` raw values
  to the [Implicitly Assigned Raw Values](../LanguageGuide/Enumerations.md#implicitly-assigned-raw-values) section
  of the [Enumerations](../LanguageGuide/Enumerations.md) chapter
  and the [Enumerations with Cases of a Raw-Value Type](../ReferenceManual/Declarations.md#enumerations-with-cases-of-a-raw-value-type) section
  of the [Declarations](../ReferenceManual/Declarations.md) chapter.
- Added information about the `@autoclosure` attribute ---
  including its `@autoclosure(escaping)` form ---
  to the [Autoclosures](../LanguageGuide/Closures.md#autoclosures) section.
- Updated the [Declaration Attributes](../ReferenceManual/Attributes.md#declaration-attributes) section
  with information about the `@available`
  and `@warn_unused_result` attributes.
- Updated the [Type Attributes](../ReferenceManual/Attributes.md#type-attributes) section
  with information about the `@convention` attribute.
- Added an example of using multiple optional bindings
  with a `where` clause
  to the [Optional Binding](../LanguageGuide/TheBasics.md#optional-binding) section.
- Added information to the [String Literals](../ReferenceManual/LexicalStructure.md#string-literals) section
  about how concatenating string literals using the `+` operator
  happens at compile time.
- Added information to the [Metatype Type](../ReferenceManual/Types.md#metatype-type) section
  about comparing metatype values and using them
  to construct instances with initializer expressions.
- Added a note to the [Debugging with Assertions](../LanguageGuide/TheBasics.md#debugging-with-assertions) section
  about when user-defined assertions are disabled.
- Updated the discussion of the `@NSManaged` attribute
  in the [Declaration Attributes](../ReferenceManual/Attributes.md#declaration-attributes) section,
  now that the attribute can be applied to certain instance methods.
- Updated the [Variadic Parameters](../LanguageGuide/Functions.md#variadic-parameters) section,
  now that variadic parameters can be declared in any position
  in a function's parameter list.
- Added information
  to the [Overriding a Failable Initializer](../LanguageGuide/Initialization.md#overriding-a-failable-initializer) section
  about how a nonfailable initializer can delegate
  up to a failable initializer
  by force-unwrapping the result of the superclass's initializer.
- Added information about using enumeration cases as functions
  to the [Enumerations with Cases of Any Type](../ReferenceManual/Declarations.md#enumerations-with-cases-of-any-type) section.
- Added information about explicitly referencing an initializer
  to the [Initializer Expression](../ReferenceManual/Expressions.md#initializer-expression) section.
- Added information about build configuration
  and line control statements
  to the [Compiler Control Statements](../ReferenceManual/Statements.md#compiler-control-statements) section.
- Added a note to the [Metatype Type](../ReferenceManual/Types.md#metatype-type) section
  about constructing class instances from metatype values.
- Added a note to the
  [Weak References](../LanguageGuide/AutomaticReferenceCounting.md#weak-references)
  section about weak references being unsuitable for caching.
- Updated a note in the [Type Properties](../LanguageGuide/Properties.md#type-properties) section
  to mention that stored type properties are lazily initialized.
- Updated the [Capturing Values](../LanguageGuide/Closures.md#capturing-values) section
  to clarify how variables and constants are captured in closures.
- Updated the [Declaration Attributes](../ReferenceManual/Attributes.md#declaration-attributes) section
  to describe when you can apply the `@objc` attribute to classes.
- Added a note to the [Handling Errors](../LanguageGuide/ErrorHandling.md#handling-errors) section
  about the performance of executing a `throw` statement.
  Added similar information about the `do` statement
  in the [Do Statement](../ReferenceManual/Statements.md#do-statement) section.
- Updated the [Type Properties](../LanguageGuide/Properties.md#type-properties) section
  with information about stored and computed type properties
  for classes, structures, and enumerations.
- Updated the [Break Statement](../ReferenceManual/Statements.md#break-statement) section
  with information about labeled break statements.
- Updated a note in the [Property Observers](../LanguageGuide/Properties.md#property-observers) section
  to clarify the behavior of `willSet` and `didSet` observers.
- Added a note to the [Access Levels](../LanguageGuide/AccessControl.md#access-levels) section
  with information about the scope of `private` access.
- Added a note to the
  [Weak References](../LanguageGuide/AutomaticReferenceCounting.md#weak-references)
  section about the differences in weak references
  between garbage collected systems and ARC.
- Updated the
  [Special Characters in String Literals](../LanguageGuide/StringsAndCharacters.md#special-characters-in-string-literals) section
  with a more precise definition of Unicode scalars.

**2015-04-08**

- Updated for Swift 1.2.
- Swift now has a native `Set` collection type.
  For more information, see [Sets](../LanguageGuide/CollectionTypes.md#sets).
- `@autoclosure` is now an attribute of the parameter declaration,
  not its type.
  There's also a new `@noescape` parameter declaration attribute.
  For more information, see [Declaration Attributes](../ReferenceManual/Attributes.md#declaration-attributes).
- Type methods and properties now use the `static` keyword
  as a declaration modifier.
  For more information see [Type Variable Properties](../ReferenceManual/Declarations.md#type-variable-properties).
- Swift now includes the `as?` and `as!` failable downcast operators.
  For more information,
  see [Checking for Protocol Conformance](../LanguageGuide/Protocols.md#checking-for-protocol-conformance).
- Added a new guide section about
  [String Indices](../LanguageGuide/StringsAndCharacters.md#string-indices).
- Removed the overflow division (`&/`) and
  overflow remainder (`&%`) operators
  from [Overflow Operators](../LanguageGuide/AdvancedOperators.md#overflow-operators).
- Updated the rules for constant and
  constant property declaration and initialization.
  For more information, see [Constant Declaration](../ReferenceManual/Declarations.md#constant-declaration).
- Updated the definition of Unicode scalars in string literals.
  See [Special Characters in String Literals](../LanguageGuide/StringsAndCharacters.md#special-characters-in-string-literals).
- Updated [Range Operators](../LanguageGuide/BasicOperators.md#range-operators) to note that
  a half-open range with the same start and end index will be empty.
- Updated [Closures Are Reference Types](../LanguageGuide/Closures.md#closures-are-reference-types) to clarify
  the capturing rules for variables.
- Updated [Value Overflow](../LanguageGuide/AdvancedOperators.md#value-overflow) to clarify
  the overflow behavior of signed and unsigned integers
- Updated [Protocol Declaration](../ReferenceManual/Declarations.md#protocol-declaration) to clarify
  protocol declaration scope and members.
- Updated [Defining a Capture List](../LanguageGuide/AutomaticReferenceCounting.md#defining-a-capture-list)
  to clarify the syntax for
  weak and unowned references in closure capture lists.
- Updated [Operators](../ReferenceManual/LexicalStructure.md#operators) to explicitly mention
  examples of supported characters for custom operators,
  such as those in the Mathematical Operators, Miscellaneous Symbols,
  and Dingbats Unicode blocks.
- Constants can now be declared without being initialized
  in local function scope.
  They must have a set value before first use.
  For more information, see [Constant Declaration](../ReferenceManual/Declarations.md#constant-declaration).
- In an initializer, constant properties can now only assign a value once.
  For more information,
  see [Assigning Constant Properties During Initialization](../LanguageGuide/Initialization.md#assigning-constant-properties-during-initialization).
- Multiple optional bindings can now appear in a single `if` statement
  as a comma-separated list of assignment expressions.
  For more information, see [Optional Binding](../LanguageGuide/TheBasics.md#optional-binding).
- An [Optional-Chaining Expression](../ReferenceManual/Expressions.md#optional-chaining-expression)
  must appear within a postfix expression.
- Protocol casts are no longer limited to `@objc` protocols.
- Type casts that can fail at runtime
  now use the `as?` or `as!` operator,
  and type casts that are guaranteed not to fail use the `as` operator.
  For more information, see [Type-Casting Operators](../ReferenceManual/Expressions.md#type-casting-operators).

**2014-10-16**

- Updated for Swift 1.1.
- Added a full guide to [Failable Initializers](../LanguageGuide/Initialization.md#failable-initializers).
- Added a description of [Failable Initializer Requirements](../LanguageGuide/Protocols.md#failable-initializer-requirements)
  for protocols.
- Constants and variables of type `Any` can now contain
  function instances. Updated the example in [Type Casting for Any and AnyObject](../LanguageGuide/TypeCasting.md#type-casting-for-any-and-anyobject)
  to show how to check for and cast to a function type
  within a `switch` statement.
- Enumerations with raw values
  now have a `rawValue` property rather than a `toRaw()` method
  and a failable initializer with a `rawValue` parameter
  rather than a `fromRaw()` method.
  For more information, see [Raw Values](../LanguageGuide/Enumerations.md#raw-values)
  and [Enumerations with Cases of a Raw-Value Type](../ReferenceManual/Declarations.md#enumerations-with-cases-of-a-raw-value-type).
- Added a new reference section about
  [Failable Initializers](../ReferenceManual/Declarations.md#failable-initializers),
  which can trigger initialization failure.
- Custom operators can now contain the `?` character.
  Updated the [Operators](../ReferenceManual/LexicalStructure.md#operators) reference to describe
  the revised rules.
  Removed a duplicate description of the valid set of operator characters
  from [Custom Operators](../LanguageGuide/AdvancedOperators.md#custom-operators).

**2014-08-18**

- New document that describes Swift 1.0,
  Apple’s new programming language for building iOS and OS X apps.
- Added a new section about
  [Initializer Requirements](../LanguageGuide/Protocols.md#initializer-requirements) in protocols.
- Added a new section about [Class-Only Protocols](../LanguageGuide/Protocols.md#class-only-protocols).
- [Assertions and Preconditions](../LanguageGuide/TheBasics.md#assertions-and-preconditions) can now use string interpolation.
  Removed a note to the contrary.
- Updated the
  [Concatenating Strings and Characters](../LanguageGuide/StringsAndCharacters.md#concatenating-strings-and-characters) section
  to reflect the fact that `String` and `Character` values
  can no longer be combined with the addition operator (`+`)
  or addition assignment operator (`+=`).
  These operators are now used only with `String` values.
  Use the `String` type's `append(_:)` method
  to append a single `Character` value onto the end of a string.
- Added information about the `availability` attribute to
  the [Declaration Attributes](../ReferenceManual/Attributes.md#declaration-attributes) section.
- [Optionals](../LanguageGuide/TheBasics.md#optionals) no longer implicitly evaluate to
  `true` when they have a value and `false` when they do not,
  to avoid confusion when working with optional `Bool` values.
  Instead, make an explicit check against `nil`
  with the `==` or `!=` operators
  to find out if an optional contains a value.
- Swift now has a [Nil-Coalescing Operator](../LanguageGuide/BasicOperators.md#nil-coalescing-operator)
  (`a ?? b`), which unwraps an optional's value if it exists,
  or returns a default value if the optional is `nil`.
- Updated and expanded
  the [Comparing Strings](../LanguageGuide/StringsAndCharacters.md#comparing-strings) section
  to reflect and demonstrate that string and character comparison
  and prefix / suffix comparison are now based on
  Unicode canonical equivalence of extended grapheme clusters.
- You can now try to set a property's value, assign to a subscript,
  or call a mutating method or operator through
  [Optional Chaining](../LanguageGuide/OptionalChaining.md).
  The information about
  [Accessing Properties Through Optional Chaining](../LanguageGuide/OptionalChaining.md#accessing-properties-through-optional-chaining)
  has been updated accordingly,
  and the examples of checking for method call success in
  [Calling Methods Through Optional Chaining](../LanguageGuide/OptionalChaining.md#calling-methods-through-optional-chaining)
  have been expanded to show how to check for property setting success.
- Added a new section about
  [Accessing Subscripts of Optional Type](../LanguageGuide/OptionalChaining.md#accessing-subscripts-of-optional-type)
  through optional chaining.
- Updated the [Accessing and Modifying an Array](../LanguageGuide/CollectionTypes.md#accessing-and-modifying-an-array) section
  to note that you can no longer append a single item to an array
  with the `+=` operator.
  Instead, use the `append(_:)` method,
  or append a single-item array with the `+=` operator.
- Added a note that the start value `a`
  for the [Range Operators](../LanguageGuide/BasicOperators.md#range-operators) `a...b` and `a..<b`
  must not be greater than the end value `b`.
- Rewrote the [Inheritance](../LanguageGuide/Inheritance.md) chapter
  to remove its introductory coverage of initializer overrides.
  This chapter now focuses more on the addition of
  new functionality in a subclass,
  and the modification of existing functionality with overrides.
  The chapter's example of
  [Overriding Property Getters and Setters](../LanguageGuide/Inheritance.md#overriding-property-getters-and-setters)
  has been rewritten to show how to override a `description` property.
  (The examples of modifying an inherited property's default value
  in a subclass initializer have been moved to
  the [Initialization](../LanguageGuide/Initialization.md) chapter.)
- Updated the
  [Initializer Inheritance and Overriding](../LanguageGuide/Initialization.md#initializer-inheritance-and-overriding) section
  to note that overrides of a designated initializer
  must now be marked with the `override` modifier.
- Updated the [Required Initializers](../LanguageGuide/Initialization.md#required-initializers) section
  to note that the `required` modifier is now written before
  every subclass implementation of a required initializer,
  and that the requirements for required initializers
  can now be satisfied by automatically inherited initializers.
- Infix [Operator Methods](../LanguageGuide/AdvancedOperators.md#operator-methods) no longer require
  the `@infix` attribute.
- The `@prefix` and `@postfix` attributes
  for [Prefix and Postfix Operators](../LanguageGuide/AdvancedOperators.md#prefix-and-postfix-operators)
  have been replaced by `prefix` and `postfix` declaration modifiers.
- Added a note about the order in which
  [Prefix and Postfix Operators](../LanguageGuide/AdvancedOperators.md#prefix-and-postfix-operators) are applied
  when both a prefix and a postfix operator are applied to
  the same operand.
- Operator functions for
  [Compound Assignment Operators](../LanguageGuide/AdvancedOperators.md#compound-assignment-operators) no longer use
  the `@assignment` attribute when defining the function.
- The order in which modifiers are specified when defining
  [Custom Operators](../LanguageGuide/AdvancedOperators.md#custom-operators) has changed.
  You now write `prefix operator` rather than `operator prefix`,
  for example.
- Added information about the `dynamic` declaration modifier
  in [Declaration Modifiers](../ReferenceManual/Declarations.md#declaration-modifiers).
- Added information about how type inference works
  with [Literals](../ReferenceManual/LexicalStructure.md#literals).
- Added more information about curried functions.
- Added a new chapter about [Access Control](../LanguageGuide/AccessControl.md).
- Updated the [Strings and Characters](../LanguageGuide/StringsAndCharacters.md) chapter
  to reflect the fact that Swift's `Character` type now represents
  a single Unicode extended grapheme cluster.
  Includes a new section on
  [Extended Grapheme Clusters](../LanguageGuide/StringsAndCharacters.md#extended-grapheme-clusters)
  and more information about
  [Unicode Scalar Values](../LanguageGuide/StringsAndCharacters.md#unicode-scalar-values)
  and [Comparing Strings](../LanguageGuide/StringsAndCharacters.md#comparing-strings).
- Updated the [String Literals](../LanguageGuide/StringsAndCharacters.md#string-literals) section
  to note that Unicode scalars inside string literals
  are now written as `\u{n}`,
  where `n` is a hexadecimal number between 0 and 10FFFF,
  the range of Unicode's codespace.
- The `NSString` `length` property is now mapped onto
  Swift's native `String` type as `utf16Count`, not `utf16count`.
- Swift's native `String` type no longer has
  an `uppercaseString` or `lowercaseString` property.
  The corresponding section in
  [Strings and Characters](../LanguageGuide/StringsAndCharacters.md)
  has been removed, and various code examples have been updated.
- Added a new section about
  [Initializer Parameters Without Argument Labels](../LanguageGuide/Initialization.md#initializer-parameters-without-argument-labels).
- Added a new section about
  [Required Initializers](../LanguageGuide/Initialization.md#required-initializers).
- Added a new section about [Optional Tuple Return Types](../LanguageGuide/Functions.md#optional-tuple-return-types).
- Updated the [Type Annotations](../LanguageGuide/TheBasics.md#type-annotations) section to note that
  multiple related variables can be defined on a single line
  with one type annotation.
- The `@optional`, `@lazy`, `@final`, and `@required` attributes
  are now the `optional`, `lazy`, `final`, and `required`
  [Declaration Modifiers](../ReferenceManual/Declarations.md#declaration-modifiers).
- Updated the entire book to refer to `..<` as
  the [Half-Open Range Operator](../LanguageGuide/BasicOperators.md#half-open-range-operator)
  (rather than the “half-closed range operator”).
- Updated the [Accessing and Modifying a Dictionary](../LanguageGuide/CollectionTypes.md#accessing-and-modifying-a-dictionary)
  section to note that `Dictionary` now has
  a Boolean `isEmpty` property.
- Clarified the full list of characters that can be used
  when defining [Custom Operators](../LanguageGuide/AdvancedOperators.md#custom-operators).
- `nil` and the Booleans `true` and `false` are now [Literals](../ReferenceManual/LexicalStructure.md#literals).
- Swift's `Array` type now has full value semantics.
  Updated the information about [Mutability of Collections](../LanguageGuide/CollectionTypes.md#mutability-of-collections)
  and [Arrays](../LanguageGuide/CollectionTypes.md#arrays) to reflect the new approach.
  Also clarified the assignment and copy behavior for strings arrays and dictionaries.
- [Array Type Shorthand Syntax](../LanguageGuide/CollectionTypes.md#array-type-shorthand-syntax) is now written as
  `[SomeType]` rather than `SomeType[]`.
- Added a new section about [Dictionary Type Shorthand Syntax](../LanguageGuide/CollectionTypes.md#dictionary-type-shorthand-syntax),
  which is written as `[KeyType: ValueType]`.
- Added a new section about [Hash Values for Set Types](../LanguageGuide/CollectionTypes.md#hash-values-for-set-types).
- Examples of [Closure Expressions](../LanguageGuide/Closures.md#closure-expressions) now use
  the global `sorted(_:_:)` function
  rather than the global `sort(_:_:)` function,
  to reflect the new array value semantics.
- Updated the information about [Memberwise Initializers for Structure Types](../LanguageGuide/Initialization.md#memberwise-initializers-for-structure-types)
  to clarify that the memberwise structure initializer is made available
  even if a structure's stored properties don't have default values.
- Updated to `..<` rather than `..`
  for the [Half-Open Range Operator](../LanguageGuide/BasicOperators.md#half-open-range-operator).
- Added an example of [Extending a Generic Type](../LanguageGuide/Generics.md#extending-a-generic-type).

<!--
This source file is part of the Swift.org open source project

Copyright (c) 2014 - 2022 Apple Inc. and the Swift project authors
Licensed under Apache License v2.0 with Runtime Library Exception

See https://swift.org/LICENSE.txt for license information
See https://swift.org/CONTRIBUTORS.txt for the list of Swift project authors
-->
