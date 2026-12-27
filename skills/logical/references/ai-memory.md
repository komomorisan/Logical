# AI Failure Memory System (`MEMORY.md`)

A compact, machine-first record of **non-obvious project traps, failed approaches, and validated facts** so AI agents stop repeating the same mistake across sessions—without prose bloat or stale memory poisoning.

---

## Why This Design (Research Constraints)

1. **Stale memory overrides code (`arXiv:2610.30571`):** when prose memory contradicted code, agents obeyed the stale file **95.8%** of the time and broke passing tests. Including one explicit rule (*"If this file contradicts code/tests, trust code and fix/delete the stale entry"*) raised code-first accuracy from **4.2% → 91.4%** (tests **89.4% → 100%**).
2. **Catastrophic Remembering (`arXiv:2608.11095`):** memory files grow **+226%** because adding is cheap and deleting feels unsafe once the original failure reason is forgotten (**half-life = 3.1 commits**). Storing a short `WHY` lets future agents prune obsolete entries safely.
3. **Bloat hurts (`arXiv:2602.11988`):** verbose LLM-generated context files lowered task success ~3% and added **>20%** token cost. Keep `MEMORY.md` terse and capped.
4. **Never dedupe by vector similarity alone:** `"Use X"` and `"Do NOT use X"` look nearly identical in embedding space. Dedupe by **exact `scope/key`** instead.

---

## File Location & Hard Limits

- Default path: **`MEMORY.md`** at the project root (created via `scripts/memory_tool.py init`).
- **Hard budget:** `≤ 80 lines` target, **`≤ 120 lines` max** (`~1,200` words). If full, prune obsolete entries or merge duplicates before adding.
- **Audience:** AI agents first. Plain, blunt English. Zero pleasantries, zero narrative stories, zero formatting fluff, zero multi-line examples unless an exact literal string/flag is required.

---

## Entry Format (One Line = One Atomic Fact)

```text
- TYPE [scope/key] DO: <exact truth>. NOT: <wrong assumption/mistake>. WHY: <1-clause cause>. VERIFY: <path-or-command>
```

### Valid `TYPE` Tags (Only 3)
- `TRAP` — something that failed or broke before (highest priority).
- `FACT` — non-obvious behavior of a tool, API, framework, or repo.
- `DECISION` — settled project rule agents must not reverse.

### Good vs. Bad Entries

**Bad (human essay, bloated, uncheckable):**
> Remember that last week when we tried to add Bootstrap badges to the navbar filter links, we noticed they didn't work well and had some visual hover glitches. It turns out Bootstrap 5 changed how badges work, so in general it's a much better idea to use button elements instead of anchor tags with badge classes!

**Good (terse, blunt, AI-ready, verifiable):**
```text
- TRAP [ui/badge-clicks] DO: render clickable filters as <button>, not .badge. NOT: <a> or <span> with .badge onclick. WHY: BS5 dropped .badge hover/focus styles. VERIFY: .agents/skills/logical/scripts/ui_audit.py
```

```text
- FACT [tmpl/csrf] DO: call csrfField helper inside every POST <form>. NOT: manual hidden input named _csrf. WHY: middleware checks field name csrf_token. VERIFY: internal/http/middleware.go
```

```text
- DECISION [ui/forms] DO: use top-aligned <label for> and single column. NOT: .form-floating or placeholder-only labels. WHY: avoids zoom/hint/a11y bugs. VERIFY: .agents/skills/logical/references/confused-pairs.md
```

---

## Read / Write / Prune Lifecycle

1. **Before editing:** read `MEMORY.md` (if present). Check entries matching the scope you are touching.
2. **Ground-truth rule:** if an entry conflicts with current code, tests, or tool output, **trust the code/tests** — never force code to match a stale memory. Update or remove the entry in the same task.
3. **When to write (write immediately, not at session end):**
   - A task failed and revealed a non-obvious cause an agent would hit again.
   - The user corrected an assumption or fixed a project convention.
   - Skip obvious facts visible in a single line of code, transient typos, or general programming basics.
4. **Update, never append duplicates:** reuse the exact `[scope/key]` to **replace** an outdated fact instead of leaving two contradicting lines.
5. **Prune safely:** delete an entry when its `VERIFY` path no longer exists, its `WHY` no longer applies (e.g., library upgraded / code removed), or a lint/test now enforces it deterministically.

---

## CLI Helper (`scripts/memory_tool.py`)

```bash
# Create blank MEMORY.md with the ground-truth contract header
python3 .agents/skills/logical/scripts/memory_tool.py init MEMORY.md

# Add or atomically replace by [scope/key]
python3 .agents/skills/logical/scripts/memory_tool.py set MEMORY.md \
  --type TRAP --key ui/badge-clicks \
  --do "use <button> for clickable filter chips" \
  --not "clickable <span> or <a> styled as .badge" \
  --why "BS5 dropped .badge hover/focus" \
  --verify ".agents/skills/logical/scripts/ui_audit.py"

# Remove an obsolete entry by [scope/key]
python3 .agents/skills/logical/scripts/memory_tool.py remove MEMORY.md --key ui/badge-clicks

# Lookup entries matching a scope/key substring (or list all)
python3 .agents/skills/logical/scripts/memory_tool.py get MEMORY.md ui/

# Audit MEMORY.md for line bloat, duplicate keys, malformed entries, or missing VERIFY paths
python3 .agents/skills/logical/scripts/memory_tool.py check MEMORY.md
```
