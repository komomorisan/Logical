# Logical Development Workflow

End-to-end engineering flow from repo reconnaissance through safe production rollout. Complements [plan-fidelity-and-honesty.md](./plan-fidelity-and-honesty.md) (verbatim plan, minimal scope, `BLOCKED`, anti-shortcut) and [modularity-and-comments.md](./modularity-and-comments.md).

---

## 1. Repo Recon Before Editing (Anti-Reinvention)

Read before writing: (1) build/test/lint manifests (`package.json`, `Makefile`, `go.mod`, `pyproject.toml`, CI YAML); (2) `git log -n 10 --oneline` for commit/branch conventions; (3) existing shared helpers via search (cross-file reuse dropped **−35%** in GitClear 2023–2026); (4) `AGENTS.md`/`CLAUDE.md` *as a map, not gospel* (keep context files short and human-written — LLM-generated context files gave −0.5 to −2% n.s. resolution and **+20–23% cost**, ETH Zurich `arXiv:2602.11988v2`!).

---

## 2. Planning vs. Spiking vs. Direct Execution

| Reversibility × Blast Radius | Action |
|---|---|
| **Two-way door · 1 team** (local helper, refactor, TTL) | Execute directly; 1 paragraph in PR. No RFC. |
| **Two-way door · many teams** | ≤2-page time-boxed RFC + **1 named decider + date**. |
| **Unknowns dominate** (unproven API/perf/constraint) | Time-boxed throwaway spike (hours–2d). Document after; never ship spike code directly. |
| **One-way door · 1 team** (DB engine, auth, key schema) | 1–2p design doc/ADR + exit/rollback cost + operator review. |
| **One-way door · many teams** (public API, shared schema) | Full design doc (alternatives, NFRs, rollout/rollback, security) + named decider + immutable ADR. |

- **Slice vertically** (thin end-to-end DB→logic→API/UI→test) so integration risk surfaces immediately. Exception: wide breaking renames use **Expand → Migrate in batches → Contract**.

---

## 3. Git Discipline & Safe Workspace Hygiene

- **Branching:** Trunk-based (`≤3` active branches, merge ≥daily, no freezes — DORA) for continuous deploy / single live version; GitHub Flow when PR review required; **GitFlow only** for multiple supported live versions (SDKs/firmware/majors).
- **CL size (Google `eng-practices`):** ~100 LOC reasonable, ~1,000 usually too large; 200 LOC across 50 files = too large. One self-contained change + its tests + caller.
- **Separate structural from behavioral (*Tidy First?*):** formatting/refactor commits separate from feature/fix commits (keeps `git bisect` and surgical `git revert` clean). Cap unrequested tidying.
- **Parallel agents:** isolate via `git worktree add`, never switch branches in a dirty shared checkout.
- **Safety bans (`Not for X: use Y`):**
  - Not for pushed/shared history: use `git revert` (never `rebase`/`--force` on `main`).
  - Not for personal rebased branch push: use `git push --force-with-lease --force-if-includes` (never bare `--force`).
  - Never run `git reset --hard`, `git clean -fd`, or `git checkout -- .` without explicit user consent. Inspect `git status` & `git diff` before claiming clean.
  - Broken trunk = stop-the-line: fix in minutes or `git revert`.

---

## 4. Testing Strategy (By Risk Location, Not Dogma)

| Architecture | Shape | Widest Layer |
|---|---|---|
| Logic-heavy domain, libraries, monolith | **Pyramid** (Google ~**80/15/5** rough guide) | Small in-process unit tests |
| Frontend / component UI | **Trophy** (Dodds) | Integration + static types/lint |
| Thin microservices / API glue | **Honeycomb** (Spotify) | Service-level integration (real DB on localhost) + **Pact** contract tests |

- **Google test size bounds (enforce in runner):** **Small** = 1 process, zero network/disk/sleep (ms); **Medium** = localhost DB/browser (s); **Large** = multi-machine (min).
- **Double fidelity ladder:** `Real` → `Verified Fake` (shared contract suite!) → `Stub` → `Mock` (last resort: external/unowned seam or hard fault injection). **Never mock internal business logic** (agents mock **36% vs 26%** across 1.25M commits, `arXiv:2602.00409v1`, 95% mock type!). Verify **state/output**, not call order.
- **Snapshots:** avoid large snapshots (>~30–50 lines — blindly regenerated). Use targeted assertions or `snapshot-diff`.
- **TDD nuance:** benefit comes from **small, steady, tested increments** (Fucci 2016/2017; Nagappan 2008). Use red→green on clear contracts & bug repros; skip dogmatic TDD on spikes, uncertain UI layouts, or zero-delta getters.
- **Beware hollow tests:** up to **30.1%** weak assertions / **8.0%** zero assertions in agent repos; **100% line coverage can kill 0/4 mutants** (`arXiv:2612.22284`).

---

## 5. CI/CD Feedback Budgets & Supply Chain

- **Speed budgets:** local lint/small tests `<2–30s`; fast static T0 gate `<60s` (fail fast before shards); PR CI `<5–10 min` (alert if `>5%` exceed **15 min**; devs context-switch ~6–7 min, Honeycomb 2025).
- **Flaky tests:** >~1% destroys suite trust; quarantine `<98%` pass rate over 50 runs with owner + 2-week expiry (never blind-retry forever).
- **Merge queue:** add `merge_group` once concurrent PRs cause semantic conflicts (~10+ PRs/day); skip if flaky/tiny volume.
- **Deterministic builds & Actions:** frozen lockfiles (`npm ci`, `--frozen-lockfile`, `--locked`, `uv --frozen`), base images by `@sha256:`, default `permissions: contents: read`, OIDC over static secrets. Pin GitHub Actions to **40-char commit SHA** or `.github/workflows/actions.lock` (`gh actions-lock`; closes transitive composite gaps, note: excludes `jobs.<id>.uses` reusable workflows).

---

## 6. Zero-Downtime Migrations, Feature Flags & Canaries

- **Expand-and-contract (invariant: `N-1` and `N` run simultaneously):**
  1. **Expand:** additive nullable column/table; `SET lock_timeout = '2–3s'`; **`CREATE INDEX CONCURRENTLY`** (**cannot run inside a txn block**; waits on active txns/snapshots; failures leave **invalid** index — check `pg_index WHERE NOT indisvalid`, drop & retry!). For `NOT NULL`/FK on big tables: `CHECK (... IS NOT NULL) NOT VALID` → backfill → `VALIDATE CONSTRAINT`.
  2. **Dual-write & backfill:** throttled idempotent batches (`SKIP LOCKED`), monitor WAL/lag.
  3. **Switch reads:** flag/canary with fallback → soak ≥1 business cycle → drop fallback.
  4. **Contract (separate later deploy):** verify zero readers + backup → `DROP INDEX CONCURRENTLY` / `DROP COLUMN`.
- **Feature flags (4 types — never reuse retired flag names!):**
  - *Release* (days–40d; default off; **file removal ticket same day**) · *Experiment* (hash user ID; default control) · *Ops/Kill switch* (long-lived; drill flip) · *Permission* (permanent; default most restrictive). Separate toggle point from router; test both on & fallback-off. *(Knight Capital: dormant code + bad deploy → **>$460M loss in 45 min**, SEC 2013-222.)*
- **Canarying (Google SRE):** compare **concurrently vs control** (never before/after), 1 canary at a time, **≤12 SLO metrics**, monitoring interval ≤ duration, auto-rollback on breach.

---

## 7. AI-Assisted Dev Reality Check (2025–2026)

- Speedup depends on codebase familiarity/maturity (greenfield/junior gains vs METR Jul 2025: **+19% slower** on mature OSS repos despite believing **−20%** faster; Feb 2026 update unreliable due to selection bias; DORA 2025: higher throughput **+** persistent instability = "verification tax"). **Countermeasure:** smaller batches, real-DB tests, mutation checks on changed logic, strict static T0 gates.

---

## 8. Deterministic Checks

- `git status --porcelain` + `git diff --stat` (no stray files, separate refactor vs behavior, ≤~100–300 LOC/CL).
- T0 `<60s`: typecheck, linter `--max-warnings 0`, `actionlint`, `zizmor --offline`, frozen install, SHA/`actions.lock` check.
- Small tests block network/disk/sleep; changed business logic passes mutation check; no snapshots >~30–50 lines.
- Migrations linted (`squawk` / `strong_migrations` / Atlas): `lock_timeout` set, `CONCURRENTLY` outside txn, zero invalid PG indexes post-deploy.
- Flags schema: `{type, owner, expires_at}`, zero expired release/experiment flags, dual-config test green.
