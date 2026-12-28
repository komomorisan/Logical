# Optimal Subagents & Swarms

Empirically grounded rules for deciding **whether** to split work, picking the **optimal topology**, isolating state, routing models, capping budgets, and verifying results.

---

## 1. Empirical Default: Single-Agent First (Compute Parity Rule)

Across 9 studies / **516 unique MAS configs** (`arXiv:2611.17610v1`), against sample- or budget-matched single-agent baselines, **multi-agent systems average `−0.042` accuracy and equal or trail single-agent in 74% of contrasts**. On BrowseComp, **token usage alone explains 80% of variance** (3 factors = 95%, Anthropic).

**Only 3 mathematically valid reasons to beat equal-compute single-agent:**
1. **Partitioned evidence** (`I(Y; X_j | X_shared) > 0`): truly disjoint search/probing branches.
2. **Asymmetric external verification:** executable tool/test oracle filters false edits.
3. **Cross-model error decorrelation:** diverse reviewer/panel reduces correlated blind spots.

---

## 2. Topology-to-Task Empirical Matrix

*(Kim et al., Google/DeepMind/MIT, `arXiv:2512.08296v3` / Nature MI Jul 2026, 260 configs; `A_e^trace` = trace-level error amplification — extra coordination work, not final-answer error rate!)*

| Topology | Msg Cost | Overhead | `A_e^trace` | Best Fit | Avoid When |
|---|---|---|---|---|---|
| **Single-Agent (SAS)** | `O(1)` | `0%` (`67.7` succ/1k tok) | **`1.0×`** | Sequential reasoning, coupled edits, same-file refactors, single-agent baseline `>~45%` | Context saturates on bulky dead-end exploration; truly disjoint breadth |
| **Sequential Pipeline** | `O(N)` | Low | Compounds/hop | Fixed ordered stages w/ typed contracts + deterministic gates | Dynamic subtasks; unverified step 1 feeding step 4 |
| **Parallel Fan-Out / Map-Reduce** | `O(N)` | `~58%` (`42.4` succ/1k) | **`17.2×`** unverified | Disjoint read-only probes, auto-discovered files, test shards | Shared mutable files, sequential deps (**−70.0%** PlanCraft, **−14.9%** SWE) |
| **Orchestrator-Worker** *(default MAS)* | `O(2M)` | `~285%` (`~15×` chat / `3.75×` agent) | **`4.4×`** | Breadth-first research (**+90.2%**, **−90%** latency), parallel planning/probing, disjoint code merges | Sequential planning (**−50.3%** PlanCraft), simple lookups, tight tool budgets |
| **Hierarchical Tree** | `O(N log N)` | `~1.4×` seq | Grows w/ depth | Very large fleets, recursive domain trees | `<6` subtasks (summary loss per layer) |
| **Peer Mesh / Agent Teams** | **`O(N²)`** | `~263%` | **`7.8×`** | High-entropy web nav, 3–5 competing-hypothesis debuggers | Same-file coding (**CooperBench**: −41% to −50% vs solo!), `N > 5` peers |
| **Hybrid** | `O(M)+` | **`~515%`** (`13.6` succ/1k — worst) | **`5.1×`** | Rare; only w/ central merge gate | Fixed budgets (**−39.1%** PlanCraft, **−2.1%** SWE) |
| **Blackboard / Artifact Store** | `O(N·K)` | Bounded | Stale contagion if unvalidated | Long synthesis, >16 agents, crash-tolerant fleets | Unversioned/unvalidated concurrent writes |
| **Multi-Agent Debate (MAD)** | `O(N²·T²)` | `2.1–3.4×` | Conformity (+3.1–7.4 pp wrong unanimity) | **Only** heterogeneous, non-zero-sum, + external verifier | Homogeneous peers, no oracle, >1–2 rounds (loses to MV!) |
| **Generator + 1-Round Fresh Critic (L3)** | `O(2)` | **`1.00–1.25×`** | Suppresses errors | **#1 ROI pattern:** `+6.9–9.5 pp` TB, `+3.9–6.6 pp` SWE, `+21.2–23.8` VisualBench (`arXiv:2610.34577`) | **2+ critic rounds** (round 2+ adds **+62% FPs**, drops F1 `0.376 → 0.303`, `arXiv:2603.16244`!) |

---

## 3. Decision Flowchart (Check Before Every Spawn)

```text
1. Can 1 agent with tools finish inside context & latency budget (or succeeds >~45%)?
   YES → SINGLE AGENT (+ optional 1-round fresh task-first L3 critic for high stakes).
2. Are subtasks independent AND write-disjoint (zero shared files, tests, registries, lockfiles, migrations, changelogs)?
   NO  → Sequential SINGLE AGENT (or contract-first, then fan out consumers).
   YES → Read-only research/planning/probing → ORCHESTRATOR-WORKER fan-out.
         Independent code writes → ORCHESTRATOR-WORKER + isolated git worktree
           + explicit file & test ownership + DAG merge order (producers → consumers)
           + full test suite after EACH merge.
3. Need live peer negotiation over shared state?
   YES → Refactor to single writer/contract first; peer teams only for 3–5 exploratory/debug hypotheses.
4. High-stakes final check?
   → Deterministic tests/linters FIRST → 1-round fresh-context TASK-FIRST critic (never same-session re-review).
```

---

## 4. Optimal Fan-Out, Economics & Model Routing

- **Fan-out ceilings:**
  - Simple lookup: **1 agent** (3–10 tool calls).
  - Direct comparison: **2–4 subagents** (10–15 calls each).
  - Parallel code **implementation / verification**: **plateaus at `N ≤ 4`** (`arXiv:2610.17471v1`; CooperBench 2→3→4 agents collapsed **`68.6% → 46.5% → 30.0%`**!).
  - Parallel **read-only planning / black-box probing**: scales up to **16 workers** (`arXiv:2610.17471v1`).
  - Claude Code Agent Teams: **3–5 teammates** max.
  - Disjoint research fan-out: **10+ only** with explicitly non-overlapping scopes (batch if external MCP/API rate-limits!).
- **Model routing (`arXiv:2610.17471v1`; Cognition 2026):**
  - **Strong / frontier model owns:** orchestration, decomposition, **ALL code writes**, integration, escalation, final sign-off.
  - **Cheap / fast models own:** bounded read-only **planning**, search/retrieval, extraction, formatting. *(Cheap planners recovered **47.5%** of all-strong reward gain for **13.9%** cost, `η=51.0` — **cheap implementers HURT reward, `η=−12.0`!**)*
  - Never put a weak model as primary orchestrator deciding when to escalate (fails to recognize stuckness).

---

## 5. Delegation Handoff Contract & Context Isolation

- **Downward brief (Focus-on-Descent — all 6 mandatory):** (1) exact **objective**, (2) **output schema**, (3) **tools & sources** allowed/avoided, (4) **explicit boundaries** (owned paths *incl. test files* + excluded paths), (5) **step/budget cap & stop condition**, (6) **executable verification criteria**.
- **Upward return (Compression-on-Ascent):** **1,000–2,000 token** structured summary (*findings, exact paths/IDs, verbatim quotes, **negative/failed results**, conflicts, open questions*) + **filesystem paths** for raw bulky logs/diffs (never inline giant dumps).
- **Keep constraints outside summarizers:** compaction drops rules (**0% → 38%** violations, `ConstraintRot` `arXiv:2606.22528`); persist plan/constraints to file/memory before truncation.
- **Split-evidence conflict rule (`arXiv:2611.22245`):** mandatory split delegation raised recall (`50.2% → 68.7%`) yet **lowered conflict detection (`16.2% → 13.2%`)** because workers omitted contradictions `73.2%` of the time. Keep **both sides of a comparison/conflict in ONE worker**, or emit raw un-summarized claims to the lead!
- **Verbatim-snippet handoff in research pipelines (`EMNLP 2026`, `2026.emnlp-main.1681`):** **84.7%** of Nvidia AI-Q's final-report errors arose at the **Orchestrator** ("telephone game"), not searchers. Pass **verbatim extracted spans** + URL/date/read-state (not paraphrased prose) — lifted Citation Recall `+5.2 pp` and Precision `+6.5 pp`. See [research-protocol.md](./research-protocol.md) and the [deep research lane template](./pipeline-and-lanes.md).
- **Two opposite context rules:**
  - **Execution / architectural escalation ("smart friend"):** share **full context fork** (Cognition 2026).
  - **Verification / review (L3 critic):** **fresh clean context** (spec + artifact + test output only; *task-first* beats claim-guided `+9.5 vs +8.4 pp` TB because author claims anchor the critic!).

---

## 6. Workspace Isolation, Concurrency & Merge Hygiene

- **Default checkouts are SHARED, not isolated** — always use **`git worktree` / isolated `branch`** for concurrent writers, plus separate **port, test DB, cache, and scratch dir**! *(Note: worktrees branch from `origin/main` — watch unpushed commits/untracked files; never nest inside test-discovery paths.)*
- **Partition by operation class AND file+test ownership:** never run bulk regex/codemod sweeps in parallel with targeted edits. Hub files (`cli.py`, `CHANGELOG.md`, `types.ts`, shared tests) cause `n(n-1)/2` conflicts (8 agents hit **28/28 conflicts**, slower than 1 agent `93.2s vs 89.8s`; fragments/auto-discovery → **0 conflicts, `33.9s`**).
- **DAG merge order (`NP-Bench`, `arXiv:2610.07261v1`):** `producers → consumers` topological merges lifted deterministic integration **1/9 → 9/9** (**13 → 0 conflicts**).
- **Serial merges only:** `git merge-tree --write-tree` dry-run → `--no-ff` one branch at a time → **full test suite after EACH merge** → renumber migrations/IDs at merge → tear down + `git worktree prune`. *(Emerging runtime alternative: write-time OCC like `STORM`, `arXiv:2605.20563v1`.)*

---

## 7. Budgets, Wakeup, Circuit Breakers & Reconciliation

- **Shared global run budget (NOT per-agent-only caps!):** reserve child budget from parent pool upfront; release unused delta on return; block spawns at floor. Enforce 3 orthogonal caps: **turns/handoffs (`≤3` handoffs/task)**, **tokens/USD**, **finite wall-clock deadline** on every wait.
- **Reactive wakeup ONLY — NEVER LLM polling:** polling burned **10.3M tokens (12.7% of cost)** just to hear *"not yet"* (OpenAI community post). Use event wakeup / blocking receive (`$0` idle).
- **Liveness circuit breaker:** stall/quota-dark agents emit zero HTTP errors — track heartbeat staleness + consecutive reassignments (trip at 3 → `blocked` + alert) and skip unchanged idle states (`FLOTILLA`: skipped **96.1%** wakeups).
- **No sideways clarification cycles:** route clarifying questions **up to orchestrator**, never sideways to a blocking peer.
- **Reconcile conflicts by ground truth, never voting:** inspect actual `git diff`, run tests/commands, fetch primary URLs directly. Never trust peer chat claims (CooperBench: 32% broken commitments, 42% false peer assumptions). Role-prompted 4-agent specialist judge teams add only `0.030` bits over 1 judge (`arXiv:2511.16708`).

---

## 8. Deterministic Pre-Spawn & Post-Run Gates

1. **Pre-spawn:** `scope(w_i) ∩ scope(w_j) == ∅` (incl. tests, registries, lockfiles, migrations); DAG acyclic (`consumers` depend on `producers`); 6-field brief complete; `reserved_sum + spent_sum <= parent_cap`.
2. **Runtime:** worktree/port/DB isolation verified; zero polling loops; `max_handoffs ≤ 3`; finite `wait_deadline`.
3. **Post-run:** all children terminal (`COMPLETED`/`FAILED`/`CANCELLED`), zero orphans, worktrees pruned, every child output joined/used or discarded w/ reason, `merge-tree` dry-run clean, tests pass after each serial merge, 1-round fresh task-first L3 critic (never 2+).
