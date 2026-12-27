# Multi-Directional Research Protocol (Anti-Shallow-Search Loop)

AI agents fail at research in a predictable way: they run **1–2 similar keyword searches**, accept the first agreeing snippets, and stop early. The result is shallow, echoed, biased toward SEO listicles, and misses contradictions, failure modes, and primary specs.

This protocol enforces **logical, divergent, evidence-aware research**—useful both when investigating UI patterns and for any technical or design research task. For web search tool selection, query syntax, prompt-injection defense, and when **not** to search, see [internet-and-search.md](./internet-and-search.md).

---

## Core Rule

**Never stop after 1–2 queries or synonym rewrites.** Vary the **direction** of search, read primary sources in full, actively search for evidence that proves your first impression wrong, and stop only when **coverage saturates**.

---

## 1. Decompose Into Independent Directions (Before Searching)

Before running a single query, write a checklist of **6–10 distinct directions** (facets/angles) you must cover. Each direction must ask a *different kind of question*, not rephrase the same one:

| # | Direction | What It Uncovers | Example Query Angle (UI Example) |
|---|---|---|---|
| 1 | **Primary Spec / Official Docs** | Exact current APIs, dropped classes, built-in constraints | Official Bootstrap 5.3 docs caveats & accessibility notes |
| 2 | **Empirical Evidence** | Real usability test numbers, thresholds, failure rates | NN/g & Baymard studies on dropdown option thresholds |
| 3 | **Competing Authorities** | Where mature systems agree **and disagree** | GOV.UK vs USWDS vs Carbon vs Atlassian vs M3 vs Polaris |
| 4 | **Taxonomy & Naming Splits** | Same visual shape, different semantic names/roles | Badge vs lozenge vs tag vs chip vs label vs pill |
| 5 | **Foundational Theory / First Principles** | Why a rule exists (not just cargo-culted advice) | Gestalt proximity, Tufte data-ink ratio, Hick's Law |
| 6 | **Content & Writing Craft** | Minimalism, tone, error phrasing, cognitive load | GOV.UK / Apple HIG / Polaris UI writing & helper text |
| 7 | **Failure Modes & Counter-Evidence** | **"What's wrong with X?" / who disagrees?** | Critiques of toasts, disabled buttons, floating labels, modals |
| 8 | **Accessibility & Edge Cases** | Keyboard, screen-reader, touch, zoom, reflow traps | WAI-ARIA APG traps (`role="menu"`, `aria-live`, Label in Name) |
| 9 | **Domain Anti-Patterns ("In the Wild")** | Recurring real-world / LLM-generated mistakes | Technical audits of AI UI slop patterns & review artifacts |
| 10 | **Enforcement & Machine Readability** | How to turn soft advice into hard checks | Component manifests, `"Not for X: use Y"`, static linters |
| 11 | **Recency / What Changed** | Recently deprecated patterns or new platform guidance | Chrome Modern Web Guidance, WCAG 2.2, Bootstrap 5.3 changes |
| 12 | **Meta / Process** | How to verify & know when enough evidence exists | Deep-research evidence-aware termination & saturation |

---

## 2. Execution Rules

1. **Minimum breadth for real research:** Run **≥ 10 distinct searches** across genuinely different directions (for narrow point lookups, still check at least **3**: primary spec, counter-evidence/caveat, and edge case/recency).
2. **Pass search intent, not bare keywords:** When using semantic/AI search engines (such as Keenable), describe the *ideal primary page* and state an explicit `objective` naming what counts as authoritative, what to exclude (SEO blogs, listicles), and what is still unknown.
3. **Always run ≥ 2 contrarian / disconfirming queries:**
   - *"Problems with `<pattern>`"*
   - *"When NOT to use `<pattern>`"*
   - *"Why `<popular rule>` fails in practice"*
   Ask **"What would change my mind?"** before accepting any consensus.
4. **Track seen URLs & source independence:** Five blogs quoting the same 2014 study count as **1 source**, not 5. Prefer primary specs, peer-reviewed/empirical studies, standards bodies (W3C/WAI, WCAG), and official design systems.
5. **Read primary pages deep — never trust snippets alone:** Batch-fetch the strongest primary URLs and extract exact numbers, constraints, caveats, attributes, and contradictions. Snippets omit the `"however..."` paragraph that flips a recommendation!
6. **Separate framing from retrieval (avoid early anchoring):** Finalize your direction list *before* reading the first results so easy early hits don't hijack the rest of the investigation.

---

## 3. Evidence-Aware Stopping (Saturation Check)

Do **not** stop because you "feel done" or found 2 agreeing articles. Stop only when ALL of these hold:

1. **Coverage complete:** Every direction in your initial checklist has been queried and scored at least **4/5** (specific, actionable, sourced—not generic hand-waving). If a direction is weak (`1–3/5`), spawn a targeted follow-up search to fill the gap.
2. **Triangulation:** Every load-bearing rule or threshold rests on **≥ 2–3 independent primary sources** (or is explicitly tagged single-source / context-dependent, e.g., e-commerce vs. B2B admin).
3. **Contradictions recorded:** Where authorities disagree (e.g., Carbon's dropdown floor of 3 vs. Baymard's 5 vs. M3's 6 vs. USWDS's 7), **report the range and the condition**, don't silently average or hide the disagreement!
4. **Marginal novelty drops across 2 consecutive rounds:** Two consecutive gap-fill/fresh-angle checks surface **no** new material claims, exceptions, or contradictions. *(Requiring two consecutive rounds prevents stopping early after one weak query.)*

---

## 4. Quick Anti-Patterns Checklist

- [ ] Did I run fewer than 10 searches on a broad/foundational research task? → Keep going from new directions.
- [ ] Did I only rephrase the same query with synonyms? → Switch angle (add counter-evidence, primary spec, a11y, theory, recency).
- [ ] Did I cite snippets without reading the primary source? → Fetch the actual page.
- [ ] Did I accept the first authoritative-sounding claim without searching for exceptions/critiques? → Run a `"problems with X"` query.
- [ ] Did I count 3 blogs repeating the same study as 3 sources? → Trace back to the original source.
- [ ] Did I hide disagreements between sources? → Document the nuance/range explicitly.

---

## 5. Synthesizing Research Into Actionable Rules

When converting research into a skill, doc, or design decision:
- Turn prose findings into **`Not for X: use Y`** rules (naming the replacement after a colon).
- Keep exact **thresholds + context** (e.g., *"`<5` options → radios (Baymard e-commerce); `<7` → radios (USWDS); `<3` → radios (Carbon)"*).
- Promote mechanically checkable rules into a **linter / audit script**—don't rely on prose reminders alone.
