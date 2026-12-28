# UX Principles, Flows & Empirical Laws

Logic beyond component selection: debunked pop-UX myths, IA validation thresholds, onboarding, error prevention/recovery, search, notifications, perceived speed, and inclusive cognitive/crisis UX. Complements [confused-pairs.md](./confused-pairs.md), [complex-app-patterns.md](./complex-app-patterns.md), and [cross-cutting-ux.md](./cross-cutting-ux.md).

---

## 1. Empirical UX Laws — What Survives vs. Myth

| Popular Claim | Empirical Reality | `Not for X: use Y` |
|---|---|---|
| **Miller 7±2 nav cap** | Cowan (2001/2015): pure working memory ≈ **3–5 chunks (avg 4)**. Visible menus use **recognition, not recall** (NN/g 2009). | Not for capping visible menus at 7: group logically + clear labels + search. Cap **unshown working-memory holds** at ≤3–4 chunks. |
| **Hick's Law ("fewer & nested")** | `T = a + b log₂(n+1)` applies to *known, equiprobable* choices (`4–32 ms/bit` UI; practice shrinks `73→23 ms/bit`). Nesting adds an intercept per level (Liu et al. CHI 2020). | Not for nesting known targets into deep menus: use **broader, shallower, ordered** menus. Categorize/highlight 1 default only for unfamiliar sets. |
| **Fitts's Law edge pinning** | Infinite edge depth works **only for mouse/trackball**, zero gain on touchscreens (NN/g 2022). | Not for pinning touch controls to edges: inset touch targets; reserve edge pinning for pointer shells. Invert Fitts on destructive actions (smaller + separated). |
| **3-Click Rule** | Debunked myth (NN/g 2019 / Porter 2003): drop-off doesn't spike past 3 clicks. | Not for cramming 40 links onto one page: optimize **information scent** per click. |
| **Fold Myth ("scroll killed it")** | Above fold still gets **57%** of viewing time (NN/g 2018, `n=120`, down from 80% in 2010); **74%** in first 2 screenfuls, **81%** in first 3. | Not for hiding value/CTA below fold: put purpose + primary CTA + scroll scent above fold; secondary detail below. |
| **Jakob's Law ("never innovate")** | Strong for control placement/conventions (centered logo spiked home-nav fail `4%→24%`). | Not for freezing broken task models: deviate only when gain exceeds re-learning tax and user-test it. |
| **Paradox of Choice** | Meta-analysis (Scheibehenne 2010, 50 exps, `N=5,036`): mean overload effect **≈ 0**. | Not for blindly deleting options experts need: add sort, filter, defaults, and 1 recommended option for novices. |

*(ISO 9241-11:2018 / 9241-210:2019: usability = effectiveness, efficiency, satisfaction for **specified users, goals, and context** — not a static screen property.)*

---

## 2. Information Architecture & Progressive Disclosure

- **Open card sort** (discover mental models): 30–50 cards max; `n ≥ 15` qual (`r=0.90` vs N=168), `n = 20–30` (`r=0.93–0.95`) or `30–50` quant (Tullis & Wood 2004). Not for testing finished menus: use **tree test**.
- **Tree test** (validate labels/hierarchy): `n ≥ 50/tree`. Median across 98 tests = **62%** (IQR 37–83%). Target **`>90%`** for mission-critical flows; track success + directness + first click. Cross-list only on substantial split (e.g., 30%/30%).
- **Topology:** strict hierarchy (mutually exclusive docs/settings) · hub-and-spoke (mobile linear tools) · faceted (multi-attribute catalogs/logs).
- **Primary nav visibility (NN/g 2016, `n=179`):** hiding desktop nav in a hamburger cut usage `48%/50% → 27%`, slowed tasks **≥39%**, raised difficulty **+21%**. Always show desktop primary nav at `≥1024px`.
- **Progressive disclosure:** **max 2 levels** (NN/g 2006, 46 apps: level 3+ consistently loses users). Never hide interdependent inputs that require back-and-forth comparison.

---

## 3. Onboarding, Empty States & Defaults

- **Forced upfront tours fail on simple UIs:** NN/g 2020 (`n=70`): tour vs skip had **91% vs 94% success (`p=0.44`)**, no speed gain, and users rated tasks **harder** (`4.92 vs 5.49, p=0.047`). Andersen et al. (CHI 2012, `N=45,318`): context tutorials helped *only* complex apps (Foldit `+75%` levels), hurt simplest (`−3.5%` return).
- **Benchmarks (vendor data, directional slopes):** auto-start tour median **16.7%** vs **manual/user-triggered 49.3%**; `>5` steps lose `>50%` (UserGuiding 2026 / Chameleon 2025).
- **Rules:**
  - Simple/self-evident UI → skip tour; fix labels + contextual pull help.
  - Complex workflow → **opt-in checklist (3–5 value steps, persistent)** or user-triggered `≤3–4` step tour with progress indicator + `Skip`.
  - **Empty state nuance:** expert CRUD tools stay terse (`No API keys` + `[Create API key]`); **first-run/novice workflows** add 1 short orientation sentence + fastest start (template, import, or clearly labeled removable demo data).
- **Defaults** powerfully shift outcomes (Johnson & Goldstein 2003: opt-out ~2× opt-in). Use safe, reversible, privacy-preserving defaults. **Never** pre-check consent, billing, or irreversible commitments.

---

## 4. Error Prevention, Recovery & Autosave

*(Builds on [complex-app-patterns.md](./complex-app-patterns.md) §8 — no duplication.)*

- **Match fix to Norman's error type:**
  - **Slips** (autopilot execution) → spatial separation, Poka-Yoke constraints, Undo.
  - **Lapses** (memory/interruption) → continuous visible autosave + draft resume.
  - **Mistakes** (wrong mental model) → clear labels, impact preview, dry-run/sandbox. *(10 confirm dialogs won't fix a mistake.)*
- **Confirmation fatigue is real:** Chrome SSL warning click-through hit **70.2%** (Akhawe & Felt 2013, `>25M` impressions); fMRI confirms neural habituation to repeated identical warnings (Anderson et al. 2016).
  - Reversible/frequent → Undo snackbar (**≥5–10s**, pause on hover/focus, survive unrelated clicks).
  - Regrettable deletes → Soft delete + visible Trash/Archive (**7–30 day TTL**). **Exception:** PII/GDPR erasure requires **verifiable hard delete**, never disguised soft delete!
  - Rare irreversible → Confirm modal naming exact item, count, loss, and verb buttons (`Delete project` / `Keep project` — never `Are you sure?` + `Yes`/`No`).
- **Autosave & session expiry:** separate **Draft autosave** (continuous, visible `Saving…` → `Saved HH:MM`, **never** false `Saved` on failure!) from **Publish/Commit** (explicit). Never autosave live shared/prod/billing/legal configs silently. Reset idle-logout timers on **local keystrokes/input** (not only HTTP hits), warn `≥2 min` ahead, and preserve unsaved drafts through 401/offline.

---

## 5. Search & Discovery UX (Baymard 2026: 170+ sites/apps)

- **56%** of sites have mediocre/worse search (**46%** desktop, **58%** mobile, **64%** apps). Top fails: non-product/policy queries **66%**, abbrev/symbol **54%**, use-case **43%**, feature **39%**, symptom **37%**, misspelled autocomplete **69%**.
- **Autocomplete:** cap `≤10` desktop / `4–8` mobile (no inner scrollbar); **0 suggestions may return 0 results**; handle typos, plurals, diacritics, synonyms, and **locale-aware casing** (e.g., Turkish `I`/`İ`). Auto-correct transparently (`Showing X — Search instead for Y`), never silently rewrite SKUs/brands.
- **Scope:** always show active scope visibly inside/beside input with 1-click `Search all`.
- **Zero results:** never show bare `"0 results"`. Echo query + offer relaxed/spell-corrected matches + broader categories/popular items + support link. Skip prose `"search tips"`.
- **Sort:** default **relevance** for keyword search, **recency** for logs/inboxes/feeds; support saved searches for recurring monitoring.

---

## 6. Notifications & Perceived Speed

- **Interruption cost:** Mark, Gudith & Klocke (CHI 2008, `n=48`) found interrupted workers finished *faster* (`20.3 vs 22.8 min`) with **sharply higher stress (`p<.001`), frustration, effort, and time pressure**. *(The viral "23 min 15 sec refocus" stat is NOT in Mark 2008 — it was a 2006 Gallup interview measuring same-day return lag after other tasks.)* Merely receiving an unanswered notification impairs attention (Stothart 2015).
- **Permission telemetry (Chrome, Bilogrevic 2020, 300M+ users):** notifications = **74%** of permission prompts, yet only **10% desktop / 21% Android** grant! Never call `Notification.requestPermission()` on page load — trigger only after explicit user action with value pre-prompt. Use **3×/day batch digests** for non-urgent updates (Fitz 2019), granular per-category toggles, and quiet hours in recipient's local TZ.
- **Latency thresholds (heuristic rules of thumb, Miller 1968 / Nielsen 1993):** `≤0.1s` instant (no loader) · `0.1–1s` intact flow (delay indicator 300–500ms) · `1–10s` honest indicator/skeleton · `>10s` determinate progress + cancel/background.
- **Labor Illusion nuance (Buell & Norton 2011; `arXiv:2611.33050v1`):** operational transparency raised value on positive waits, **yet reversed below instant on unfavorable outcomes (`Exp 5, p<.05`)**! Streaming boosted blind LLM win rates (`57% vs 29%` replay), yet real latency hurt WildChat continuation (`4.38M` replies). **Never add fake `setTimeout` delays** to instant/cached or error results.

---

## 7. Inclusive UX Beyond WCAG Checklists

- **W3C COGA (2021, 9 objectives incl. #9 test with real users):** paragraphs `<50` words, common vocab (~1,500 words), active voice, zero double negatives/nested clauses/Roman numerals/idioms, `≤5` primary choices on simple flows, accept format variations, no unexpected movement/timeouts.
- **Dyslexia font myth:** OpenDyslexic / Dyslexie show **no reliable speed/accuracy gain** once spacing is matched. Ship clean left-aligned sans-serif + generous spacing + user override option.
- **Low literacy (UK Home Office UCD):** aim for **reading age 9** even for specialists; define acronyms first use; `and` over `&`; explicit `lang` on page + foreign spans.
- **Older adults (JMIR 2023, 40 studies, age >60):** concrete labeled icons (never bare `?`/`→`), single-tap gestures, minimize virtual keyboard, inset controls away from screen edges, clear safe exit on every screen, multisensory feedback, longer timeouts.
- **Stress, trauma & crisis UX (USWDS, GOV.UK, 10x/GSA):** calm neutral tone (no red walls/countdown timers), **Save and exit** on long sensitive forms, **Exit this page** redirecting to neutral site + **`3× Shift within 5s`** (GOV.UK), skippable sensitive sections + local warnings.

---

## Connected UI Context
- **Apply in real widgets & kits:** [component-catalog.md](./component-catalog.md) · [confused-pairs.md](./confused-pairs.md) · [complex-app-patterns.md](./complex-app-patterns.md) · [open-source-ui-kits.md](./open-source-ui-kits.md) → **1 matching** `ui-kits/*.md` manual.
- **De-slop, copy & a11y:** [ui-unslop-workflow.md](./ui-unslop-workflow.md) · [microcopy-and-noise.md](./microcopy-and-noise.md) · [accessibility-semantics.md](./accessibility-semantics.md) · [cross-cutting-ux.md](./cross-cutting-ux.md).
