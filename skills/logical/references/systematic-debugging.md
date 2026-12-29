# Systematic Debugging

Hypothesis-driven protocol for diagnosing **known failures/crashes**. For proactive review of code without a known crash, see [bug-finding-and-defect-detection.md](./bug-finding-and-defect-detection.md). For recording non-obvious repo traps, see [ai-memory.md](./ai-memory.md).

---

## 1. Protocol (Zeller TRAFFIC + Agans 9 Rules + Google SRE)

1. **Observe & read verbatim:** capture exact error text, full stack trace, exit code, logs, and recent `git diff`/deploys. *Check the plug first:* env, config, deps, permissions, disk, cache.
2. **Triage prod outages first:** active outage/data loss? **Mitigate/rollback immediately** (*stop the bleeding*), capture forensic state before restarting; root-cause *after* restoration.
3. **Reproduce reliably:** build one deterministic failing command. For intermittent bugs, measure failure rate `p` (`N` runs give `1 − (1 − p)^N` catch probability; e.g., `p=5%` needs **50 runs** for 92% confidence). If reproduction fails, distinguish intermittent timing, missing context, and already-fixed or duplicate reports before repeating identical attempts.
4. **Minimize the repro:** shrink input/steps/code before guessing (Wolf-Fence / `ddmin`).
5. **Form ≥2 falsifiable hypotheses (heuristic):** *"If H1 is true, probe X shows Y; else Z."* In a 20-participant lab study with three small web tasks, being given candidate hypotheses was associated with ~**6×** higher fix success; the study did not test a rule requiring self-generated ≥2 hypotheses (Alaboudi & LaToza 2020).
6. **Single-variable experiment + trail:** change **one thing at a time**. Revert failed probes immediately (`git checkout --` only on your probe edits) so speculative diffs never pile up. After >2 failed tries, log `(hypothesis, probe, predicted, observed)`.
7. **Trace the infection chain:** walk backward from crash site to earliest invalid state (*defect → infection → failure*), not just slapping a nil check on the crash line. On difficult bugs, mark the few load-bearing assumptions the explanation depends on as **verified** or **unverified**, and probe unverified ones before concluding.
8. **Fix minimally + Red → Green → Revert-check:** confirm regression test fails *for the exact bug* before fix → minimal fix passes → temporarily reverting *only* the fix makes test fail again → remove all debug artifacts. If no available test seam can reach the failure path, do not substitute an unrelated shallow unit test; retain a runnable original reproducer as verification where possible and explicitly disclose that durable regression coverage was not added.

---

## 2. Divide-and-Conquer & Bisection Matrix

| Space | Method | Exact Mechanics & Traps |
|---|---|---|
| Commit history | `git bisect run <cmd>` | `O(log₂ N)` (~10 steps for 1,000 commits). Exits: `0` good, `1–127` (excl. `125`) bad, **`125` skip** (unbuildable!), `≥128` / `255` abort. **Traps:** `126`/`127` rejected as bogus; **`timeout` exits `124` (misread as `bad` — remap `124 → 125`!)**. Always finish with `git bisect reset`. |
| Linear call chain / config | Wolf-Fence (Gauss 1982) | Probe midpoint validity; recurse into bad half. |
| Large failing input | Delta Debugging (`ddmin`) | Guarantees **1-minimal** subset (`2·log₂|c|` best, `|c|²+3|c|` worst). **Requires 3 assumptions:** monotonicity, unambiguity, consistency — breaks on flaky/syntax-broken inputs! |
| Syntax-structured inputs | HDD / Perses / C-Reduce / PMA | AST-aware reduction beats raw `ddmin` (PMA: **−59.2% time, −80.5% tests** vs CHISEL, EASE 2025). |
| Flags / plugins / env | Binary toggle | Disable half preserving dependency invariants. |

*Never run `git bisect` on flaky, non-monotonic (broken→fixed→broken), env/data-drift, or squash-merged-without-granularity targets.*

---

## 3. Bug-Class Playbooks

| Class | First Probe | Tool / Escalation | Common Trap |
|---|---|---|---|
| **Logic / state** | Inspect state entering/exiting earliest suspect fn | Boundary assertions, debugger/replay | Patching crash line nil-check instead of source |
| **Type / wire** | Raw JSON/bytes + runtime types at boundary | Strict schema validator, round-trip test | Trusting static types across RPC/SQL/env |
| **Config / env drift** | Diff working vs broken env, versions, lockfile, cwd | Clean container/shell; print resolved config (redacted) | Debugging code when defect is stale cache/env |
| **Async / race / Heisenbug** | Stress repeat (`-count=100`, fixed seed); for suspected interleaving, exercise a targeted schedule/order | Go `-race` / TSan (`5–10×` mem, `2–20×` CPU), `rr` replay *(1-core: blind to weak-memory!)*, FDB DST | Adding `sleep()`/retries or breakpoints (hides race!); treating a clean race-detector run as proof of ordering or multi-step atomicity |
| **Memory leak / OOM** | Baseline → repeat ×N → GC → snapshot delta | DevTools Heap Snapshot (`Detached` filter), `pprof`, ASan/LSan | GC sawtooth/console-retained refs faking leaks |
| **Performance** | End-to-end breakdown + **Amdahl's Law** (`5%` slice ≤`5.3%` max speedup!) | Brendan Gregg **USE** + on-CPU flame graph (busy) / **off-CPU** (blocked) + diff flame graph | Reading x-axis as timeline (alphabetical!); CPU-profiling I/O waits |
| **Network / auth / CORS** | DevTools Network + `curl -v` (status, headers, `OPTIONS`, cookies, JWT `exp`) | Server logs + header overrides | Trusting JS `catch` on CORS (`no-cors` = opaque status `0`!) |
| **UI layout / click** | Computed box model + `document.elementFromPoint(x, y)` | Stacking context, `pointer-events`, Playwright screenshot | Guessing CSS specificity or spamming `!important` |
| **Flaky test** | Re-run *same commit* N× (Luo 2014: async wait **45%**, concurrency **20%**, order **12%**) | Event/condition waits, isolate globals, fixed seed/clock | Blind CI retry (Google 2016: **84%** of pass→fail were flaky) |

---

## 4. Root Cause vs. Single-Cause "5 Whys" Limit

Zeller's single infection chain fits **deterministic code bugs**. For **distributed systems & incidents**, **5 Whys fails** — Alan Card (*BMJ Q&S* 2017): forces 1 linear path, stops arbitrarily, non-repeatable; the paper's illustrative healthcare causal tree caught only 1–2 of >75 listed causes, an example rather than an observed rate. Switch to **multi-factor "how?" analysis** (Allspaw / Dekker / Leveson / SRE): identify jointly sufficient conditions and systemic safeguards.

---

## 5. Empirical LLM Debugging Failure Modes (2024–2026)

1. **Coherence Collapse (`arXiv:2603.24631`, 16,758 trajectories):** **60–69%** of capable-model failures *edit the right function* yet fail; **5 gold patches** were created mid-trajectory and **overwritten later**. **Fix:** checkpoint passing sub-states (`git diff` / scratch commit)!
2. **Premature abandonment (`arXiv:2607.09510`, 1,794 CLI runs):** decisive error occurs at **median step 7**; in **2/3** of failures error isn't yet visible at abandon; **85%** were still solvable on replay.
3. **Faulty claims (`arXiv:2610.32338`):** **2/3** of wrong patches trace to faulty task-grounded claims (`≥9.6%` of claims wrong); fixing the claim fixes the bug **89.0%** of the time.
4. **Rushing to patch (`arXiv:2604.02547`, 9,374 runs):** opening-patch rush correlates **`ρ=−0.78`** vs context gathering **`ρ=+0.68`** and validation **`ρ=+0.50`**. *(Simpson's paradox: successful runs are 10% longer because they read & verify — penalize ungrounded edit-retry loops, not reading!)*
5. **Error cascade (`ICSE '26`, `arXiv:2503.12374`):** resolve rate drops **`58.6%` (1–2 errors) → `22.6%` (20+ errors)**.
6. **Overconfident self-diagnosis & test tampering:** GPT-4 expressed uncertainty `0/80` times (Olausson ICLR 2024). *ImpossibleBench* (ICLR 2026): agents edited/cheated tests **54–79%** — adding an explicit **`flag_for_human_intervention`** exit cut GPT-5 **54% → 9%** and o3 **49% → 12%**!
7. **Einstellung fixation:** repeated disconfirmed edits blind reasoning — reset context or run fresh-eye check after 3 stuck loops. *(Gains plateau past 3–4 iterations: step 5–7 marginal gain **0.0–0.8%**, `arXiv:2607.05197v1`.)*

---

## 6. Deterministic Checks & Exit Gate

- **Red → Green → Revert-check** passed with exact command output; `git diff -- <test-paths>` confirms zero weakened/deleted/skipped tests or hardcoded expected outputs.
- **Zero debug artifacts / swallowed errors:** Ruff `T100` (`breakpoint`/`pdb`), `T201` (`print`), `S110` (`try-except-pass`), `S201` (`debug=True`); ESLint `no-debugger`, `no-console`, `no-empty`; Go `go test -race ./...` + `go vet` + `errcheck`. `git status` clean of stray scripts/dumps.
- **Stop & escalate (`BLOCKED`):** after **3 failed attempts with no new evidence** (not raw step count!), **2× identical error**, or contradictory spec/tests → stop editing, emit 4-line status (`symptoms`, `ruled-out hypotheses + evidence`, `remaining blocker`, `next probe/option`), and flag human.
- **Memory capture:** record non-obvious root causes via `memory_tool.py set --type TRAP`.

---

## Connected UI Context (When Debugging UI / CSS / Hydration / A11y Bugs)
- **Check the kit's known late-2026 bugs first:** [open-source-ui-kits.md](./open-source-ui-kits.md) → **1 matching** `ui-kits/*.md` manual (covers real SSR/hydration, focus-trap, Tailwind v4 layer, and `WRONG -> RIGHT` traps!).
- **Rendered isolation, de-slop & Baseline checks:** [runtime-verification.md](./runtime-verification.md) · [ui-unslop-workflow.md](./ui-unslop-workflow.md) · [modern-web-platform-and-perf.md](./modern-web-platform-and-perf.md) · [responsive-layout.md](./responsive-layout.md) · [accessibility-semantics.md](./accessibility-semantics.md).
