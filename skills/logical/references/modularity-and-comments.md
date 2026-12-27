# Modular Code, Modular UI & Signal-Only Comments

Write code so a new page or feature **composes existing modules** instead of copying whole files or editing a giant monolith—and leave comments **only** where the code itself cannot carry the reason. For error contracts, types, concurrency, security-by-default, and dependencies, see [code-quality-and-security.md](./code-quality-and-security.md).

---

## 1. Deep Modules Over Monoliths *and* Over-Fragmentation

Synthesized from **Ousterhout** (*A Philosophy of Software Design*), **Parnas** (information hiding), **Sandi Metz** (*The Wrong Abstraction*), and **Kent C. Dodds** (*AHA*):

- **Deep module = small interface, substantial hidden work.** Pull complexity downwards so callers need minimal context (e.g., `RenderTable(rows, opts)` hides escaping, empty state, and responsive wrapper).
- **Avoid shallow helpers.** Extracting a 2-line function whose signature is as complex as its body adds indirection without reducing complexity.
- **One coherent responsibility.** A function that parses input, queries DB, builds HTML, and logs telemetry mixes four reasons to change—split along those boundaries.
- **Rule of Three (avoid hasty abstractions):**
  - **1st occurrence:** write it directly.
  - **2nd occurrence:** tolerate the duplication—you don't yet know which parts vary.
  - **3rd occurrence:** extract the genuinely shared module with a clean, narrow interface.
- **Wrong abstraction fix (Sandi Metz):** if a shared function grows boolean flags and `if caller == ...` branches, **it is the wrong abstraction.** Re-inline it into callers, delete dead branches per caller, then re-extract only what is truly identical. *"Duplication is far cheaper than the wrong abstraction."*

---

## 2. Complexity Thresholds (Refactoring Triggers, Not Blind Laws)

| Metric | Target | Warning | Refactor Now |
|---|---|---|---|
| **Cognitive Complexity** (SonarSource — penalizes nesting) | `≤ 7–15` | `16–25` | `> 25` |
| **Cyclomatic Complexity** (McCabe — independent paths) | `≤ 10` | `11–20` | `> 20` |
| **Control-flow nesting depth** | `≤ 3` | `4` | `≥ 5` |
| **Function length** | `≤ 30–50 lines` | `51–80` | `> 80–100` |
| **Function parameters** | `≤ 4` | `5` | `> 5` (pass an options struct) |
| **File length** | `≤ ~400 lines` | `400–600` | split by responsibility |

*Fastest flattening moves:* early returns / guard clauses, flat `switch` over nested `if/else`, extract pure validation or mapping helpers, pass a typed struct instead of 6 positional args.

---

## 3. Modular UI Architecture (Reuse Without Prop Explosion)

- **Compose layout shells & partials, never copy-paste pages.** Extract shared page chrome (header/nav/sidebar/footer), form fields (label + input + hint + error), empty states, table shells, and modals into reusable templates/components. A new page should supply data + unique body, not duplicate scaffolding.
- **Composition over configuration:** when a component hits `> 8–10` props or mutually exclusive booleans (`isCard`, `hasFooter`, `isCompact`, `isLoading`, `isError`), stop adding flags. Use **slots / children / template blocks** and explicit state enums (no impossible states like `isLoading && isSuccess`).
- **Keep UI primitives separate from domain logic.** Atomic Design organizes visual pieces (primitive → field/group → section → page shell), not business rules or database queries.
- **Local cohesion:** keep styles, markup, and small view helpers predictable and scoped so changing one component does not silently break unrelated pages.

---

## 4. Code Comments: Signal Only ("Why, Not What")

> Every comment enters an AI agent's context as ground truth. **Wrong/stale comments cut LLM `pass@1` by −20.8%**, while accurate invariant comments raise it by **+17.2%** (*arXiv:2609.09242v1*). A stale comment is not harmless debt—it is an active bug generator.

### Governing Rule (Google Engineering Practices + Ousterhout + Antirez)
**Write a comment only when the information cannot be read directly from the code** (different level of detail: higher-level contract, or non-obvious rationale).

| Keep (High-Value) | Delete (Noise) |
|---|---|
| **Why:** non-obvious rationale, workaround, external API quirk, order requirement, bug/issue link | **Narration:** `// prints hello world`, `// loop through users`, `// return result` |
| **Invariant / caller contract:** preconditions or guarantees types cannot express | **Signature echo:** `// GetUser gets a user by ID` |
| **Checklist:** `// If changing X, also update Y` | **Section banners** inside short functions (`// --- Helpers ---`) |
| **Complex math / regex / algorithm** that cannot be simplified further | **Commented-out code** (git holds history) |
| **Interface doc** adding contract facts absent from the signature | **Bare `TODO` / `FIXME`** without context or owner |

### Rules for Agents Editing Comments
1. **Simple code = 0 comments.** If a function is straightforward, leave it uncommented.
2. **Never delete an unfamiliar "why" or invariant comment blindly** (Chesterton's Fence)—verify whether it protects a hidden constraint first.
3. **Update or delete stale comments in the same edit** that changes the behavior they describe.
4. **Comment style:** 1–2 direct lines stating the constraint or cause. No essays.
