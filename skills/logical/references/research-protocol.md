# Multi-Directional Research Protocol (Anti-Shallow-Search Loop)

AI agents fail at research in a predictable way: they run **1–2 similar keyword searches**, accept the first agreeing snippets, and stop early. The result is shallow, echoed, biased toward SEO listicles, and misses contradictions, failure modes, and primary specs.

This protocol enforces **logical, divergent, evidence-aware research** — from quick technical lookups to exhaustive multi-agent investigations.

> **Connected Research Context (enter from any research door):**
> - **3-tier standalone skills** *(optional siblings when installed together)*: [web-search](../../web-search/SKILL.md) (1–3 searches + 14 `providers/*.md` manuals) · [research](../../research/SKILL.md) (multi-source + `citation_ledger.py`) · [deep-research](../../deep-research/SKILL.md) (plan checkpoint + parallel lanes + critic).
> - **Sibling `logical` guides:** [internet-and-search.md](./internet-and-search.md) (tool dialects, SSRF, prompt injection, Dec 2026 traps) · [subagents-and-swarms.md](./subagents-and-swarms.md) (fan-out economics & fresh critics) · [convergence-protocol.md](./convergence-protocol.md) (4-state honesty & pushback) · [plan-fidelity-and-honesty.md](./plan-fidelity-and-honesty.md) (minimal scope & `BLOCKED`).

---

## Core Rule

**Never stop after 1–2 queries or synonym rewrites.** Vary the **direction** of search, read primary sources in full, actively search for evidence that proves your first impression wrong, count independent **origins** rather than echoed copies, and stop only when **coverage saturates** or your **budget caps**.

---

## 1. Pick the Right Effort Tier & Checkpoint

| Tier | Task Fit | Topology & Budget | Checkpoint |
|---|---|---|---|
| **Quick (`web-search`)** | Single fact, doc/API lookup, exact error, live price | 1 agent, 1–3 batched searches, 0–2 fetches | **Auto-run** |
| **Standard (`research`)** | Comparison, technical survey, multi-source fact check (2–5 facets) | 1 agent (or 2–3 bounded facets), 3–5 full fetches, ≤15–20 episodes (`K=20` retains 86.3–92.4% recall) | **Auto-run** |
| **Deep / Exhaustive (`deep-research`)** | Broad landscape, due diligence, wide table, >1 context window, high-stakes decision | 3–5+ parallel lanes (cap 2–3 on slow models), explicit turn + `$` cap (~`15×` chat tokens; tools ~70% of cost), filesystem handoffs, optional 1 fresh critic | **Post plan & wait** *(skip if user says `"just go"`)* |

*Avoid arbitrary `"10+/20+/100+ sources"` padding floors or UNION multi-draft synthesis (`2–3×` token bloat).*

---

## 2. Before Round 1: Referent Probe, Flip Conditions & Directions

1. **Check local grounding first.** Repo files, pinned lockfiles, and user notes beat web guesses.
2. **Run a referent probe** (`1–2` precision queries) on ambiguous acronyms, homonyms, or versioned products — wrong referent is the costliest research mistake.
3. **Frame the decision & flip conditions:** write 1-sentence core question, **2–3 findings that would flip the answer**, out-of-scope boundaries, and `<current_date>` window.
4. **Checklist of 6–10 distinct directions** (finalize *before* reading first results to prevent anchoring):

| # | Direction | What It Uncovers | Example Angle |
|---|---|---|---|
| 1 | **Primary Spec / Official Docs** | Exact current APIs, limits, licenses, breaking changes | Official docs, RFC, changelog, OpenAPI |
| 2 | **Empirical Evidence** | Real usability/benchmark numbers, sample sizes, failure rates | Peer-reviewed study, reproducible bench, postmortem |
| 3 | **Competing Authorities** | Where mature systems agree **and disagree** | System A vs B vs standards body |
| 4 | **Taxonomy & Naming Splits** | Same shape, different semantic names/roles | Badge vs lozenge vs tag vs chip |
| 5 | **Foundational Theory** | Why a rule exists (not cargo-culted advice) | First principles, formal bounds |
| 6 | **Content & Writing Craft** | Minimalism, tone, error phrasing, cognitive load | Official style guides & helper text |
| 7 | **Failure Modes & Counter-Evidence** | **"What's wrong with X?" / who disagrees?** | Critiques, regressions, `"switched away from X"` |
| 8 | **Accessibility / Edge Cases** | Keyboard, i18n/RTL, zoom, scale, privacy, ZDR | APG traps, non-EN, offline, auth |
| 9 | **Domain Anti-Patterns** | Recurring real-world / LLM-generated mistakes | Technical audits, bug trackers, CVE logs |
| 10 | **Enforcement & Machine Checks** | Turning soft prose into hard checks | Schemas, linters, `"Not for X: use Y"` |
| 11 | **Recency / What Changed** | Deprecations, pricing shifts, new specs (6–18 mo) | Release notes, migration guides |

---

## 3. Source-Authority Matrix & 3-Axis Evidence Model

Match authority to question kind — vendor marketing only proves `"what the vendor claims"` (`vendor-claim`):
- **Production reality:** postmortems, issue trackers/maintainer replies, operator specifics *(reject PR/SEO)*.
- **Capability / API:** official docs, OpenAPI, source, changelogs, reproducible tests *(not blogs/AI answers)*.
- **Cost / licensing:** dated pricing pages, `LICENSE` files, real quotes *(not `"starting at"` teasers)*.
- **Empirical facts:** peer-reviewed papers, standards bodies, raw datasets *(trace stats back to origin)*.

*4-gate product ladder:* (1) tech works → (2) metric means what we claim → (3) users keep using → (4) independent customers pay/renew. Demo satisfies gate 1 only.

Track **three orthogonal axes** on every load-bearing claim:
- **Fact basis:** `[VERIFIED]` (≥2 independent proof origins + primary fetched) · `[SOURCED]` (1 credible source) · `[REASONED]` (deduction) · `[ESTIMATED]` (derived calc w/ assumptions).
- **Source tier:** `primary` · `official-tracker` · `secondary` · `tertiary` · `aggregator` (locates primaries only) · `ai-synthesis` (leads only) · `vendor-claim`.
- **Read state:** `discovered` (card/URL only) · `partial` (excerpt) · `retrieved` (fetched & read) · `unavailable` (`403`/`429`/paywall/JS-empty — coverage gap, never `"nothing found"`).
- **Origin family:** 5 blogs echoing 1 press release or 2014 study = **1 origin**. *(Use `citation_ledger.py group` in `research`/`deep-research`.)*

---

## 4. Execution Rules & Anti-Corruption Guards

1. **Batch 2–4 distinct queries** per round (query batching `ρ = +0.75`, repeat rate `ρ = −0.83`); cover zero-coverage directions before digging deeper into loud threads.
2. **Always run ≥ 2 contrarian / disconfirming queries** (*"problems with X"*, *"when NOT to use X"*); `refute count = 0` usually means your query was leading.
3. **Read primary pages deep — watch quote-without-substantiation:** snippets hide `"however..."` caveats, yet even verbatim quotes often fail to prove the claim (`arXiv:2609.15964v1`: **98.0%** verbatim quotes substantiated only **37.1%** of Opus 5's claims!). Check entity, scope, condition, polarity/negation, unit, and date.
4. **Verbatim-snippet handoff in multi-agent runs:** EMNLP 2026 (`2026.emnlp-main.1681`) found **84.7%** of pipeline errors arose at the **Orchestrator**; passing **verbatim extracted spans** instead of paraphrased summaries raised Citation Recall `+5.2 pp` and Precision `+6.5 pp`. Persist lane notes to disk (`write-after-search`) and isolate section drafts.
5. **Derived math in script only:** never compute sums/ratios/deltas in prose; keep shelf-life & money bases explicit (currency, date, gross/net, cached/live, API vs total task cost).
6. **Lane poisoning guard:** 1 failed spot-check drops a claim; **2 fails in 1 lane OR any invented URL/ID/metric rejects the entire lane file**.
7. **Fresh-context critic (high-stakes/data-heavy only):** 1 fresh critic checking attribution, scope drift, units, stale status claims (`>48h`), rival explanations, and source-set bias — **max 1–2 fix rounds**, verifying the critic's own objections too.

---

## 5. Evidence-Aware Stopping & Contradiction Handling

Stop only when ALL hold (or budget hits — report gaps honestly):
1. **Coverage complete:** every core direction answered specifically (weak gaps filled or explicitly listed under `Not Checked`).
2. **Triangulation:** load-bearing rules rest on **≥2–3 independent proof origins** (or tagged single-source / context-dependent).
3. **Contradictions side by side:** never average or smooth away disagreements — record both claims, dates, and **scope differences** (e.g., Carbon's dropdown floor 3 vs Baymard 5 vs M3 6 vs USWDS 7).
4. **Marginal novelty drops across 2 consecutive rounds:** `ρ = new_canonical / examined < 0.10` (*Optimist*, `arXiv:2610.23299`) or utility `< 0.2` (*DEEPCONTROL*, `EMNLP 2026`). *Hard stop on `identical_rewrite` queries.*

---

## 6. Quick Anti-Patterns Checklist

- [ ] Did I skip the referent probe or flip-the-decision framing? → Add before Round 1.
- [ ] Did I only rephrase one query with synonyms? → Switch angle (counter-evidence, spec, edge case, recency).
- [ ] Did I count AI-synthesized answers or 3 syndicated copies as independent proof? → Trace origin & fetch primary.
- [ ] Did I assume a live link or matching quote proves the whole claim? → Verify scope, negation, units, and date.
- [ ] Did I hide disagreements or mark paywalled/WAF-blocked pages as `"nothing found"`? → Show side-by-side / `unavailable`.
- [ ] Did I convert findings into **`Not for X: use Y`** rules and exact thresholds + context? → Promote mechanically checkable rules into a script/linter.
