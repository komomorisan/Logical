# Bug Finding & Defect Detection

Proactive, risk-ordered defect hunting and static/dynamic analysis — distinct from [systematic-debugging.md](./systematic-debugging.md) (reactive diagnosis of a known crash). Zero-finding verdicts, pushback resistance, FP budgets, and closed-rulebook convergence live in [convergence-protocol.md](./convergence-protocol.md).

---

## 1. 11 Risk-Ordered Bug-Hunting Passes (Never Freeform "Find Issues")

| # | Pass | High-Yield Defect Shapes (`2026 CWE Top 25` / `OWASP 2025`) | Primary Layer |
|---|---|---|---|
| 1 | **Auth & Access Control** | Missing auth (`CWE-306` #4, +17 ranks), access control/IDOR (`CWE-284` #5, `862` #10, `863` #22, `639`), alt-path bypass (`288` #17), SSRF (`918` #13 → `A01:2025`), CSRF (`352`), secrets (`798`). | Threat model + sibling-endpoint diff + targeted authz tests |
| 2 | **Injection & Deserialization** | XSS (`CWE-79` #1), OS cmd (`78` #2, 16 KEVs), SQLi (`89` #3), eval/code gen (`94` #6), path traversal (`22` #7), deser (`502` #8), upload (`434` #15). | Cross-file SAST taint (CodeQL/Semgrep Pro) + parameterized APIs |
| 3 | **Error Handling & Partial Failure** | **92% of catastrophic distributed failures** = mishandled non-fatal errors (Yuan et al. OSDI '14!). Swallowed errors, fail-open on error, partial multi-step write without rollback/idempotency, retry storms (`A10:2025`). | Linters (`errcheck`) + fault injection + error-path review |
| 4 | **Correctness & Invariants** | Broken postconditions/loop invariants, swapped args, boolean flips, cross-file contract mismatch. | Property-based tests (QuickCheck/Hypothesis) + spec review |
| 5 | **Boundary, Numeric & Empty** | Off-by-one (`<` vs `≤`), empty/1/max input, int overflow (`CWE-190`), sentinel `-1`, div-by-zero, `NaN != NaN` sort poison, float money rounding, bounds (`787` #12, `125` #20). | Fuzzing + PBT + ASan/UBSan + strict compiler warnings |
| 6 | **Null / Nil / Zero Values** | Null deref (`CWE-476`), unchecked map miss, typed-nil interface (Go), JS falsy `""`/`0`/`null`/`undefined` traps. | Strict types (`strictNullChecks`, `Option`) + staticcheck |
| 7 | **State Machines** | Illegal transitions, skipped states (refund before capture), stale UI/server divergence, missing terminal handling. | Sum/enum types + stateful PBT + transition matrix |
| 8 | **Concurrency & Atomicity** | Races, order violations (~1/3), multi-var atomicity (~34%), TOCTOU, lock-order inversion, lost updates. **92%** trigger in ≤4 accesses; **73%** non-deadlock fixes aren't just "add a lock" (Lu 2008). | `-race` / TSan + deterministic concurrency tests + atomic SQL/CAS |
| 9 | **Resources, Timeouts & Loops** | Unclosed FDs/conns/rows on error paths, unbounded alloc/queues (`CWE-770`), missing ctx timeouts, goroutine leaks (`401`/`772`/`416` #9). | `defer`/RAII, `bodyclose`/`sqlclosecheck`, bounded loops, load tests |
| 10 | **Encoding, i18n, TZ & DST** | UTF-8 byte vs rune vs grapheme slicing, Unicode norm/case-fold (`İ/i`), naive vs aware timestamps, DST gaps/folds, leap day, wall clock for elapsed time. | Table tests w/ non-ASCII, RTL, `UTC±14`, DST boundaries |
| 11 | **Migrations, Compat & Perf** | Non-additive DDL breaking old pods, irreversible drop, table-locking index, wire-contract break, supply chain (`A03:2025`), N+1, `O(n²)`, ReDoS, full-table load. | Expand-and-contract review + SCA + query-count / profiling |

---

## 2. Automated Defense Stack & Blind Spots (`Not for X: use Y`)

| Defect Class / Goal | Rule | Exact Limits / Overhead |
|---|---|---|
| Trivial syntax, unused vars, unchecked errs | Not for LLM/human review: use **compiler + fast linters** (`-Wall -Wextra -Werror`, Ruff, ESLint, `golangci-lint`, Clippy) | Milliseconds; noise depends on config. |
| Single-function taint / local patterns | Not for cross-file assurance: use **Semgrep CE** | Single-function taint & single-file const prop only! |
| Cross-file / interprocedural taint | Not for Semgrep CE: use **CodeQL / Semgrep Pro / Pysa / Opengrep 2.0+** | Slow DB builds on huge repos; still weak on reflection, DI, async, custom sanitizers. |
| Business logic / IDOR / BOLA | Not for pattern SAST: use **sibling-endpoint diff + authz integration tests** | SAST cannot infer intended tenant/owner invariants. |
| Data races | Not for code reading alone: use **`go test -race` / Clang TSan** | Go: `2–20×` CPU, `5–10×` mem, exit 66; **executed paths only**, misses assembly/cgo/weak-memory. |
| Parsers / decoders / memory safety | Not for example unit tests: use **fuzzing** (OSS-Fuzz / AFL++ / Go fuzz) + ASan/UBSan | 1.12M sessions (`arXiv:2510.16433`): 36% hit s1, **4.9%** by s26; **77%** recent bugs; **61.7%** driver blockers; ~30 min optimal. |
| Invariants / round-trips / state machines | Not for brittle examples: use **Property-Based Testing** | Bounded by oracle strength & generator coverage. |
| Test fault-finding strength | Not for line/branch coverage %: use **diff-scoped mutation testing** | Partial proxy (Just 2014, 357 real faults): **27%** of real faults uncoupled from common operators and **17%** from any sampled mutant; line coverage barely tracks faults once suite size controlled (Inozemtseva & Holmes 2014). |
| Multi-tool CI reporting | Not for ad-hoc prose/JSON: emit **OASIS SARIF 2.1.0** | Standardized fingerprints/baselines. |

---

## 3. Review Size, Pace, Sweep & Legacy Ratchet Thresholds

- **Change size (review policy/heuristic):** prefer **~100–200 LOC** and cap defect-finding review near **400 LOC**; split larger changes (`>1,000 LOC` or `200 LOC / 50 files`) rather than claiming thorough review. Observational context: Google median CL is ~24 lines. These are practical policies, not an empirically proven universal optimum.
- **Inspection pace (heuristic; observational association):** SmartBear/Cisco case-study data (2,500 reviews, 3.2M LOC at one company; sampled defect counts) associated slower review with more defects found — use `<300 LOC/hr` and `300–500 LOC/hr` as heuristic bands, not tested optima; `>450–500 LOC/hr` was associated with below-average defect density in that dataset (87% of reviews). Keep sittings to ~60–90 min. No universal minimum time per line or maximum LOC/hr is established. *(Cisco: 61% of reviews found 0 defects; >250 LOC capped ≤37 defects/KLOC.)*
- **Diff-only vs whole-repo sweep:** default to **diff + caller/callee slice** (separate refactors from bugfixes). **Exception:** trigger whole-repo call-graph/SAST sweep when a small PR exposes an *existing* unvalidated helper to a new entrypoint!
- **Legacy backlog ratchet (Coverity 2010):** `<1,000` existing alerts → triage/fix; **`>1,000`** → baseline old debt and gate **only new findings**.
- **Severity scoring:** never let an LLM mentally calculate `CVSS v4.0` (270-row MacroVector table) — run a deterministic calculator + pair with **EPSS + CISA KEV + SSVC** (`Act` / `Attend` / `Track*` / `Track`).

---

## 4. 5-Field Evidence Contract (Drop Any Bug Report Missing One)

Every confirmed `BUG_FOUND` report requires:
1. **`file:line`** (+ affected caller/callee lines) and exact quoted snippet.
2. **Defect class / rule ID** (`CWE-862`, `OWASP A01:2025`, linter rule, or Pass #1–11).
3. **Reachable trigger & failing input:** path from realistic/untrusted entrypoint + concrete input/state/schedule that breaks it.
4. **Impact & severity:** violated invariant + concrete consequence (tool-computed `CVSS v4.0` for vulns).
5. **Verification proof:** failing test/PoC execution, or an independently checked code path establishing reachability, the violated invariant, and the consequence. A raw analyzer/sanitizer alert is a lead to investigate, not proof; confirm it by execution or independent code-path check before `BUG_FOUND`. Record exact command, revision/commit, and locally relevant dirty diff for consequential evidence; replay in isolation when practical. Where no available test seam can reach the failure path, keep a runnable original reproducer if possible and disclose that durable regression coverage was not added. If unverified, use explicit `unverified — blocked on <reason>`; *(unrefuted high-stakes hypothesis without proof → label `OPEN/REVIEW`, NOT `BUG_FOUND` and NOT `NO_BUGS_FOUND`!)*

Do not emit a clean/`NO_BUGS_FOUND` verdict while a consequential check or load-bearing assumption remains unverified; label `OPEN/REVIEW` or `BLOCKED` instead.

---

## 5. Empirical AI Bug-Finding Failure Modes (2024–2026)

- **Right file, wrong mechanism:** **68%** of misses in SecPRBench (`arXiv:2610.33509`) flagged the right file with a hallucinated mechanism.
- **Patched-code hallucinations:** **23–61%** FP rate on *already-patched* functions (SBVUL, `arXiv:2611.06135`; best stmt precision `0.315`).
- **Real vs synthetic collapse:** `F1 0.847` synthetic → **`0.066` real PRs** (**−92%**, `arXiv:2606.15689v1`); diff-size collapse **`F1 0.657` (<10 LOC) → `0.043` (>150 LOC)**.
- **Discovery gap:** finding unknown bugs lags fixing known bugs by **~50 pp** (Codit-Bench, `arXiv:2612.01110`); SWE-PRBench diff-only degraded **monotonically** as whole-file/full-repo noise was dumped into one prompt (`arXiv:2603.26130`).
- **Class blind spots:** near-zero recall on perf bugs, races, timing side-channels, and subtle cross-file authz.
- **Asymmetric tool deference (`arXiv:2610.32876`):** fabricated *"check exists/safe"* notes drop detection up to **−19 pp** — independently verify every "safe" claim (`+12 pp`, `p=0.002`).
- **Best hybrid ROI:** LLM + SAST works best for **FP triage** (Tencent `arXiv:2601.18844`: 94–98% FP removal at `$0.0011–$0.12`/alarm; `arXiv:2601.22952`: OWASP FP `>92% → 6.3%`) and fuzz-harness authoring — not lights-off autonomous merging.

---

## 6. Deterministic Pre-LLM Gate & Exit Criteria

1. Compiler strict warnings, fast linter, typechecker, diff-scoped SAST (`--baseline-commit --sarif`), SCA, and secret scan exit `0` **before** spending LLM tokens.
2. Tests pass under `-race`/TSan + PR fuzz smoke where applicable; changed logic passes diff-scoped mutation test on high-risk paths.
3. PR `>400 LOC` non-generated (policy cap) → flag `SPLIT REQUIRED` rather than asserting thorough review.
4. Every emitted bug passes the 5-field contract; every `NO_BUGS_FOUND` verdict follows [convergence-protocol.md](./convergence-protocol.md).

---

## Connected UI Context (When Reviewing Frontend / UI Code)
- **Kit-specific defects, deprecations & contrast bugs:** [open-source-ui-kits.md](./open-source-ui-kits.md) → **1 matching** `ui-kits/*.md` manual · [design-md-contract.md](./design-md-contract.md).
- **UI slop & semantic/runtime review:** [ui-unslop-workflow.md](./ui-unslop-workflow.md) · [component-catalog.md](./component-catalog.md) · [accessibility-semantics.md](./accessibility-semantics.md) · [responsive-layout.md](./responsive-layout.md) · [runtime-verification.md](./runtime-verification.md).
