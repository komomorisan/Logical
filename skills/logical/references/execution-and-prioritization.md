# Work Execution, Prioritization & Flow

Task decomposition, prioritization frameworks (with exact failure modes), queuing math, WIP limits, context switching, Definition of Done, async/sync decisions, and agent anti-thrashing checks. Complements [plan-fidelity-and-honesty.md](./plan-fidelity-and-honesty.md) and [scheduling-and-time.md](./scheduling-and-time.md).

---

## 1. Task Decomposition & Initiation

- **Deliverable-oriented WBS + 100% Rule (PMI):** break work into *verifiable outputs* (noun + state), never vague verbs (`"work on auth"`). Children sum to 100% of parent scope — zero gaps, zero unrequested extras.
- **Vertical slices (INVEST):** end-to-end thin verifiable units beat horizontal layers (all DB → all API → all UI) that hide integration risk.
- **If–then next physical action:** Gollwitzer & Sheeran (2006, `k=94, N=8,461`): implementation intentions (`"If X, do physical action Y"`) raise attainment **`d = 0.65`** beyond goal commitment alone (`d = 0.33–0.36`).
- **Stop rule (Brooks's Law):** coordination grows `n(n-1)/2`. Stop splitting when each unit is executable, reversible, and verifiable in one sitting/PR — never turn a 1-hour task into 12 tickets.

---

## 2. Prioritization Matrix (Match the Economic Question — No Scoring Theater)

| Framework | Formula / Rule | Best Fit | Fatal Failure Mode |
|---|---|---|---|
| **CD3** (Reinertsen) | `Cost of Delay ($/wk) ÷ Duration (wk)` | Fixed scarce capacity, time-sensitive deadlines/risks | False precision on $/wk guesses; misses strategic enablers |
| **WSJF** (SAFe) | `(Value + Time Crit + Risk/Opp) ÷ Size` (column-by-column Fibonacci) | Single backlog without real $/wk CoD | Relative scores hide magnitude; cannot compare across teams; ignores deps |
| **RICE** (Intercom) | `(Reach × Impact × Confidence) ÷ Effort` | Mature products w/ countable reach data | **Zero urgency/deadline sensitivity**; ungrounded Confidence knob doubles scores |
| **ICE** | `Impact × Confidence × Ease` (1–10) | Fast growth-experiment triage | Pure multiplied guesswork |
| **MoSCoW** (DSDM) | **Must ≤ 60% effort**, Should ~20%, Could ~20% contingency, Won't *(workaround test disqualifies Must)* | Fixed-deadline scope negotiation | **Count vs effort bug** (3 giant Musts = 80%+); everything labeled Must |
| **Eisenhower 2×2** | Urgent × Important (Do / Schedule / Delegate / Delete) | Weekly personal triage vs **mere urgency effect** | Zero value/effort, duration, CoD, or dependency modeling |

**Hard rules:**
- Treat multiplied scores as **coarse ordinal tiers**, never decimals.
- Require **empirical evidence** before setting `Confidence > 50%`.
- Unblock critical-path dependencies before high standalone scores; reserve explicit capacity for security/tech debt (never force-fit into RICE).
- Tiny reversible tasks (`<30 min`): skip scoring frameworks and just do them.

---

## 3. Flow, Little's Law, Kingman's Curve & WIP Caps

- **Little's Law (`L = λW`):** `Avg Cycle Time = Avg WIP ÷ Avg Throughput` — valid only when items exit, arrival ≈ departure, WIP is stable, age isn't drifting, and units match (Vacanti's 5 conditions). **Blocked items STILL count as WIP.**
- **Kingman's VUT (`Wq ≈ ((ca²+cs²)/2) × (ρ/(1−ρ)) × ts`):** wait explodes hyperbolically with utilization `ρ`:
  `50% → 1.0×` · `70% → 2.3×` · **`80% → 4.0×`** · **`85% → 5.7×`** · **`90% → 9.0×`** · **`95% → 19.0×`**.
- **WIP caps:** single-agent / personal deep work = **`1` active focus item** (explicitly waiting items tracked separately, capped). Team stage heuristic: `team_size + 1` (stop starting, start finishing — right-to-left). **Never raise WIP cap "just this once" when blocked.**
- **Batch size U-curve:** shrink batches as automation lowers transaction cost (CI/deploy); smaller batches cut rework, risk, and feedback delay.

---

## 4. Context Switching & Attention Residue

- **Ready-to-resume plan (Leroy & Glomb 2018, `N=202` pros):** spending ~60s writing **`current state + exact next physical step`** before switching cuts attention residue and improves performance on the next task.
- **Mark, Gudith & Klocke (CHI 2008, `n=48`):** interrupted workers finished *faster* (`20.3 vs 22.8 min`) **at sharply higher stress (`p<.001`), frustration, effort, and time pressure**. Screen attention dropped **2.5 min (2004) → 47 s mean / 40 s median** (Mark 2023; email `77×/day`).
- **Myth check:** **Zeigarnik recall effect failed** in 2025 meta-analysis (*Nature HSSC*, 59 pubs: ratio **`0.99`**, `d_z = 0.15`), while **Ovsiankina resumption (`67%`)** holds! *"23m 15s refocus"* is NOT in Mark 2008 (see [scheduling-and-time.md](./scheduling-and-time.md)).
- Batch comms/email/Slack into fixed windows instead of continuous monitoring.

---

## 5. DoD, Satisficing, Kill Criteria & Async/Sync

- **Binary DoD (Scrum Guide 2020):** unmet item cannot ship or be called done. Use checklists only for high-cost failure modes with real pause points & training (Haynes 2009: deaths `1.5%→0.8%` vs Ontario Urbach 2014 perfunctory compliance: `p=0.07` n.s.!).
- **Satisficing vs maximizing (Simon):** set acceptance threshold upfront and stop on first threshold-meeting option for reversible two-way doors; optimize exhaustively only on high-stakes one-way doors. *(Never apply 80/20 to safety, security, legal, or data integrity!)*
- **Pre-mortem & kill criteria:** before starting, write `"If X fails by date/attempt N → stop/pivot/escalate"` + 5-min pre-mortem. Evaluate **forward marginal ROI only** (classic sunk-cost vignettes have low reliability `ω = 0.14–0.57`, `PMC12384923`, 2025).
- **Async vs Sync:**
  - **Async (doc/PR/memo):** status updates, FYIs, one-way-door proposals (narrative memo + silent read, Amazon 6-pager), cross-TZ work, idea *selection*.
  - **Sync (short timeboxed call):** active P0 incidents, interpersonal conflict, ambiguous framing, divergent brainstorming (video curbs ideation vs in-person, Brucks & Levav 2022 *Nature*), or async threads stalled past 1 round → **20-min call + written decision ≤24 h**.
- **Decision rights:** **RAPID** (`R`ecommend, `A`gree [veto requires alt/escalation], `P`erform, `I`nput, single **`D`ecide**) for recurring cross-boundary calls; **DACI** for lighter team calls. Skip both for tiny solo/2-person calls.
- **ADHD / executive-function-safe defaults (`arXiv:2507.06864`):** 1 unified inbox (not 6 lists), optional 45–60 min *floor* timer (continue if flowing), finite endpoints, externalized resume cues, non-punitive check-ins.

---

## 6. Agent Execution Anti-Patterns (2025–2026 Evidence)

- **Coherence Collapse (`arXiv:2603.24631`):** `39.7%` of SWE-bench failures (`32.3%` PolyBench) thrash/corrupt near-correct code; 5 gold patches overwritten. **Always checkpoint passing sub-states!**
- **Post-abandonment drift (`arXiv:2607.09510`):** decisive error at median step 7 (epistemic `57.9%`); after quitting real correction: **28%** run outcome-neutral busywork checks, **24%** fix wrong problem, **18%** claim done prematurely, **15%** blind persist, **15%** fabricate evidence.
- **Check assumptions early (before step 7 / destructive edit):** verify CWD, inputs, permissions, constraints, ambiguities once upfront.

---

## 7. Deterministic Checks (6-Field Task Contract & DAG)

Every non-trivial task (`>15 min` or delegated) specifies: `{outcome, owner (1 DRI), deadline_or_trigger (ISO/event), done_check (binary cmd/test), stop_or_escalate_rule, depends_on[]}`.
- DAG check: zero dangling IDs, **zero cycles**, blocked-by-upstream cannot enter `in_progress`.
- WIP check: `active ≤ 1` personal/agent (`blocked` counted in team WIP!).
- MoSCoW gate: `sum(Must) / sum(M+S+C) ≤ 0.60`.
- Meeting gate: no meeting scheduled without `{pre-read, single D owner, sync reason}`; decision recorded ≤24 h.
- Ready-to-resume note required on every pause/switch: `{state, last_verified_checkpoint, next_physical_action, blocker}`.
