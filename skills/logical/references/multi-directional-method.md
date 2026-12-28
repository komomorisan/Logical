# Multi-Directional Research Method

Anti-shallow-search methodology for lightweight and mid-depth research. Replaces synonym-rewrite loops with independent directions, explicit disconfirmation, origin-level triangulation, and bounded stopping.

---

## 1. Before Round 1: Referent Probe & Framing

1. **Check local grounding first.** Repo files, user docs, pinned lockfiles, and prior notes beat web guesses.
2. **Run a referent probe** on acronyms, versioned products, or proper nouns (`1–2` precision queries). Confusing two similarly named tools/orgs wastes the entire run.
3. **Write 3–6 non-overlapping sub-questions** (and 1–2 findings that would *flip* your recommendation). Lock this checklist *before* reading the first hits so early results do not anchor the rest of the run.
4. **Anchor dates from `<current_date>`:** translate `"today"` → exact date, `"recent"` → month/year, `"current"` → year. Never hardcode a past year, and remember `published_after` drops undated living specs/pricing pages.

---

## 2. Independent Research Directions

Pick **3–6 directions** for focused comparisons, **6–10** for broad evaluations. Every direction must ask a *different kind* of question:

| Direction | What It Uncovers | Example Angle |
|---|---|---|
| **Primary Spec / Official Docs** | Current APIs, exact limits, terms, pricing, breaking changes | Official docs, RFC, changelog, pricing page |
| **Empirical Data / Benchmarks** | Measured numbers, sample sizes, methodology, failure rates | Peer-reviewed study, reproducible benchmark, postmortem |
| **Competing Authorities** | Where credible experts agree **and diverge** | Official vendor A vs B vs standards body |
| **Counter-Evidence / Downsides** | Why the leading option fails or gets rejected | `"problems with X"`, `"switched away from X"`, GitHub issues |
| **Alternatives & Simpler Options** | Lower-cost/simpler replacements | `"X vs Y"`, `"simpler alternative to X"`, `"when NOT to use X"` |
| **Hidden Costs & Limits** | Quotas, lock-in, maintenance, license traps, rate limits | License file, billing gotchas, `429`/concurrency limits |
| **Edge Cases & Context Fit** | Platform, language/region, accessibility, scale, privacy | ZDR/EU residency, non-English support, mobile/low-end |
| **Recency / What Changed** | Deprecations, CVEs, acquisitions, pricing shifts (last 6–18 mo) | Release notes, migration guide, security advisory |
| **Terminology / First Principles** | Differences in definitions and why a rule applies | Official definitions, first principles, formal bounds |
| **Writing and Usability** | How wording, error phrasing, or cognitive load affect use | Style guides, tested copy, usability studies |
| **Anti-Patterns / Enforcement** | Repeated mistakes and rules tools can check | Audits, bug trackers, schemas, linters |

---

## 3. Source-Authority Matrix (Match Source to Question Kind)

A source that is authoritative for one question is weak for another. Marketing copy only proves **"what the vendor claims"** (`vendor-claim`).

| Question Kind | Strong Sources (`primary` / `official-tracker`) | Weak / Exclude as Proof |
|---|---|---|
| **Production reliability** | Postmortems, issue trackers + maintainer replies, operator talks with specifics | Vendor marketing, launch PRs, SEO listicles |
| **Capability / API behavior** | Official docs, OpenAPI, source code, changelogs, reproducible tests | Vendor blog claims, undated tutorials |
| **Cost / licensing** | Dated public pricing pages, `LICENSE` files, buyer quotes | `"starting at"` teasers, third-party summaries |
| **Effort / maturity** | Repo commit cadence, open/closed issues, benchmarks w/ code | Star counts alone, demo videos |
| **Market / status** | Filings, verified reviews, product listings for what the company sells | Unverified press rumors |
| **Sentiment / real UX** | Dated Reddit/HN/forum posts **with author context & specifics** | Single anonymous rants, affiliate roundups |
| **Empirical facts** | Peer-reviewed papers, standards bodies, gov/edu raw datasets | Blogs repeating a stat without citing the origin |

*4-gate product evidence check:* (1) tech runs, (2) metric measures what you claim, (3) real users keep using it, (4) independent customers pay and renew. A demo satisfies gate 1 only.

---

## 4. Fact Basis × Source Tier × Origin Family

Track **three separate axes** — never blend them into one fuzzy label:

- **Fact basis:** `[VERIFIED]` (≥2 independent proof origins + primary fetched) · `[SOURCED]` (1 credible source, state it) · `[REASONED]` (inference grounded in cited facts) · `[ESTIMATED]` (derived calculation with explicit assumptions).
- **Source tier:** `primary` · `official-tracker` · `secondary` · `tertiary` · `aggregator` (locates primaries only) · `ai-synthesis` (leads only) · `vendor-claim`.
- **Origin family:** collapse press-release reprints, syndicated copies, and 10 blogs quoting 1 study into **1 origin** via `citation_ledger.py group --id N --same-as M`. Remember: scripts check host uniqueness automatically, *you* collapse shared underlying origins.

**Healthy mix heuristic** (guide, not a hard floor): aim for primary-anchored claims with low reliance on tertiary roundups; flag explicitly when a niche topic has few primary sources instead of padding with SEO filler.

Track [read state](./citation-and-grounding.md#3-honest-read_state--source_tier-rules) separately: finding a source does not mean you retrieved and read it.

---

## 5. Shelf-Life, Money-Basis & Data Hygiene

- **Shelf-life defaults:** live prices/quotas/traffic/FX → verify current (≤6–12 mo, FX as of date); roadmaps/valuations → ≤6 mo; comps → ≤24 mo; regulations → exact version in force; localized dates (e.g., `2026年11月`, `令和8年`) kept exact.
- **Money & metric bases:** always record currency + date + scope (gross vs net, EV vs equity, per-1k vs per-1M, monthly vs annual, cached vs live, total task cost vs API price alone).
- **Derived math:** compute sums/ratios/deltas via a quick command or Python script — never mental arithmetic in prose.
- **No clean-narrative smoothing:** when two credible sources disagree, display **both** side by side and explain scope first (date, dataset, methodology, region, tier).

---

## 6. Bounded Iterative Refinement & Stopping

- **Round-outcome moves** (never repeat the same failing query):
  - `no_results` → 1st: broaden terms · 2nd: switch angle/language/source type · 3rd: stop & record gap.
  - `irrelevant` → sharpen page-type anchor or switch engine dialect.
  - `no_findings` (page read, answer absent) → note negative result; try primary tracker/changelog.
  - `identical_rewrite` → **hard stop** on that query line; never loop paraphrases.
- **Coverage balancing (Round 2+):** query any zero-coverage sub-question *before* digging deeper into an already-rich thread.
- **Mandatory refute pass:** run ≥1–2 counter-evidence queries from Round 2+; `0` counter-results usually means the query was too leading, not that the topic is flawless.
- **Marginal-utility stop:** halt when every core sub-question is covered **and** 2 consecutive fresh-angle rounds add no new material claims, exceptions, or contradictions (`ρ = new_canonical / examined < 0.10`, *Optimist* `arXiv:2610.23299`; `< 0.2` utility, *DEEPCONTROL* `EMNLP 2026`), **or** you hit your episode/fetch budget (report remaining gaps honestly).

## Connected Context

- [citation-and-grounding.md](./citation-and-grounding.md) — `citation_ledger.py` workflow, verbatim snippets, quote-vs-substantiation traps, safety.
- [Research protocol](./research-protocol.md) — Workflow selection and when to escalate to deep research.
- [Internet and search](./internet-and-search.md) — Tool choice, query styles, and retrieval safety.
