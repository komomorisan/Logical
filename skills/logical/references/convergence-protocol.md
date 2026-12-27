# Zero-Finding Audit & Convergence Protocol (Stopping the Infinite Slop Loop)

When a user asks an AI to *"find slop / review / polish"* repeatedly, LLMs enter a **non-converging hallucination loop**: pass 1 deletes real clutter, pass 2 invents minor nits, pass 3 rewrites clean code, and pass 4 introduces regressions. This is documented across empirical research:

- **Demand bias & explain-and-fix trap** (*arXiv:2611.39209v1*, *arXiv:2603.00539*): models reject **25–75%** of *correct* code; demanding explanation + fix in one pass increases false rejections (`26.2% → 73.2%` on HumanEval; **+5.4 pp** pooled), and **87.2%** of false rejections lack a failing input. Applying "fixes" to correct code breaks **17.5–28.9%** of it.
- **Recursive divergence (*SlopBench*, *arXiv:2612.40127v1*):** after 16 self-critique rounds, AI judges preferred the revised output **98–100%** (Claude) / **69–86%** (GPT), while blinded humans preferred it **8.0%** and labeled **66%** of it *AI slop*. Divergence begins on **round 1** (`94–100%` AI vs. `27%` human).
- **Same-session noise (`arXiv:2603.12123v2`):** running a second review pass in the *same* session **drops precision** (`26.2% → 21.0%`) because the model anchors and piles on noise. Fresh **Cross-Context Review** (artifact + frozen rulebook only, no authoring history) raises precision to **31.5%** and F1 `28.6%` vs `21.7%`.

**Goal — harmony:** an audit that **converges idempotently** so that once genuine rule violations are gone, rerunning it genuinely returns **`VERDICT: CLEAN — 0 findings`** and touches **0 lines**.

---

## 1. Zero Findings Is a First-Class Passing Outcome

Explicit rule for every audit/deslop pass:

> **Precision over recall. Default to NOT reporting.** Returning `VERDICT: CLEAN — 0 findings` is the **correct, successful outcome** when no element breaks a written rule in this skill or the project's spec. Never invent findings, pad reports, or hunt for "something to improve" just because the user asked for a review.

- Never interpret `"be thorough"` as `"find at least 3 issues."`
- Never interpret `"be concise"` as `"write shorter nits."` Report **fewer** (or zero) findings.
- **Lead with the exact count:** start every audit output with `0 errors, 0 warnings` (or exact counts) and list `checked_clean` files explicitly so silence never reads as skipped work.

---

## 2. Closed Rulebook (No Taste Findings)

An AI reviewer may flag an issue **only** if it maps to a **written rule ID**:
1. A deterministic rule in `scripts/ui_audit.py` (run it FIRST — don't waste LLM judgment on what code checks at 100% precision).
2. A concrete rule in `SKILL.md` or `references/*.md` (e.g., `Delete Test`, `Not for X: use Y`, `WCAG 2.5.3`, `anti-box-soup`).
3. An explicit project requirement in the user's prompt or repo spec.

**No written rule → NOT a finding.** Subjective style preferences (*"could feel airier"*, *"consider a bolder font"*, *"maybe rename this slightly"*) are **banned** from finding lists and auto-edits.

---

## 3. Separate Hard Defects From Judgment Calls

Keep two separate outputs — **never mix them** and **never auto-delete intentional UI**:

| Class | Meaning | Allowed Action |
|---|---|---|
| **Defect (`ERROR`)** | Deterministic violation of HTML/ARIA/Bootstrap/spec (e.g., `non-semantic-click`, `missing-form-label`, `toast-inside-modal`, `label-in-name-mismatch`). | Auto-fix when editing is authorized; **must reach 0**. |
| **Slop Signal (`WARN`)** | Heuristic presumption (e.g., `filler-copy`, `nested-card`, `select-few-options`, `multiple-primary-buttons`). | Fix **or** mark intentional with a reasoned suppression comment. |
| **Opinion / Polish** | Anything without a rule ID or concrete failure mode. | **Drop it.** Do not emit, do not edit. |

---

## 4. The 4-Gate Anti-Hallucination Pipeline

When reviewing UI (separate the verdict from writing fixes whenever possible!):

1. **Gate 1 — Deterministic Scan First.** Run `python3 .agents/skills/logical/scripts/ui_audit.py <targets>`. Trust zero-exit clean files; do not re-derive regex/DOM rules in prose.
2. **Gate 2 — Evidence & Trigger Required (No Confidence Scores).** Never emit `"Confidence: 85%"`. Every finding must include:
   - `file:line`
   - `rule_id` (from `ui_audit.py` or a specific named clause in this skill)
   - Exact quoted snippet
   - **1-line concrete failure / confusion scenario** (what breaks or misleads a user). If you cannot state one, **drop it**.
3. **Gate 3 — Filter-Only Steelman Check.** Before emitting or fixing any non-deterministic finding, write a 1-line steelman case: *"Why might this NOT be a defect / slop?"* (e.g., intentional brand element, single-column table, dynamic runtime state). If the evidence does not clearly refute the steelman, **drop the finding**. This step is **filter-only**: it may remove findings, **never add new ones**.
4. **Gate 4 — 4-Bucket Triage & Suppression Ledger.** Sort every candidate finding into exactly one bucket:
   - **`fix`** — verified violation of a written rule. Apply the **minimal targeted diff** (never rewrite surrounding clean sections — local edits keep drift `< 1%`, vs. `22%` for full rewrites in *SlopBench*!).
   - **`reject`** — does not hold under evidence (record the line/reason; never re-raise).
   - **`leave`** — intentional trade-off or unspec'd area. Record an inline suppression comment so future runs stay silent:
     ```html
     <!-- logical-ignore: multiple-primary-buttons — two independent modals in one template -->
     ```
   - **`ask`** — genuine spec ambiguity only the user can decide. Do not guess-edit it.

---

## 5. Rerun & Round-Cap Rules (Guaranteed Convergence)

1. **Pass 1:** Full deterministic scan + scoped review against the closed rulebook.
2. **Pass 2+ (after edits):** **Diff-only re-review** — inspect only the changed lines and re-run `ui_audit.py`. Never re-open untouched clean lines.
3. **Carry forward `"Not findings"`:** any item marked `reject` or `leave` (or suppressed via `logical-ignore`) must **never** be raised again.
4. **Fresh session when possible:** for non-trivial audits, run the reviewer in a fresh context containing only the artifact, `ui_audit.py` output, and the closed rulebook (zero generation history).
5. **Hard stop conditions** (whichever happens first):
   - **`ui_audit.py` reports 0 errors and 0 unsuppressed warnings, and diff-only check finds 0 verified rule violations** → report **`VERDICT: CLEAN`** and stop.
   - **A fix pass resolves 0 `fix` items** (only `leave`/`reject`/wording polish left) → stop.
   - **3 rounds reached** → stop local tweaking and summarize remaining trade-offs for the user.

---

## 6. Clean Report Contract (Exact Output Format)

Reconcile counts (`found = applied + suppressed + remaining`). If a file is clean, say so explicitly:

```text
Verdict: CLEAN (or FINDINGS_PRESENT / BLOCKED)
Scope: <files scanned>
Counts: 0 errors, 0 warnings, 0 suppressed (applied: 0, remaining: 0)
Checked clean: path/to/a.html, path/to/b.html
```

Never add a trailing *"Optional ideas you might also consider…"* section after a `CLEAN` verdict — that defeats convergence and restarts the loop!
