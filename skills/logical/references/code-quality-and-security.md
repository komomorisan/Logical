# Logical Code Quality & Security-by-Default

Contracts, type safety, API design, concurrency, coding-time security, and dependency hygiene. Complements [modularity-and-comments.md](./modularity-and-comments.md) (deep modules, Rule of Three, complexity, comments) and [plan-fidelity-and-honesty.md](./plan-fidelity-and-honesty.md) (no swallowed errors/shortcuts).

---

## 1. Error Handling & Failure Contracts

- **Fail-fast ladder:** `Compile time (types)` → `Construction (validated constructor)` → `Call boundary (explicit error)` — never plausible-but-wrong silent defaults.
- **Handle errors exactly once (Cheney 2016):** either wrap with context and return (`%w` / `cause`) **OR** handle/log at the top boundary. Never `log.Error(err); return err` (double-logging), never ignore return errors, never branch on error message strings.
- **OWASP Top 10:2025 A10 / ASVS 5.0.0 V16.5:**
  - `16.5.1 (L2)`: generic consumer message + correlation ID (never leak stack traces, SQL, tokens; `CWE-209`).
  - `16.5.2 (L2)`: degrade/circuit-break safely on external resource faults.
  - `16.5.3 (L2)`: initialize security checks to **`deny`**; roll back multi-step txns completely; treat timeouts as denial (`CWE-636`).
  - `16.5.4 (L3)`: last-resort handler logs unhandled errors safely.

| Control / Failure Domain | Default Mode | Why |
|---|---|---|
| AuthN, AuthZ, token verification, payments, login/OTP/paid-API rate limiters | **Fail closed** | Wrong allow is silent & unrecoverable. |
| Public/CDN-backed API fairness rate limiter | **Fail bounded** (local limit + alert) | Stops Redis blip from causing total outage *and* stops bot floods. |
| Optional enrichment, recommendations, non-critical flags | **Fail open** (explicit safe default) | Never share a swallow-error client with auth/limits. |
| Stateless/transactional worker with idempotent recovery | **Crash-only** | Crash on corrupt state rather than limping onward. |

- **Timeouts, retries & jitter (AWS Builders' Library):** explicit connect+read/deadline timeout on **every** remote/DB/IPC call. Retry **only** transient codes (`408, 429, 500, 502, 503, 504`, socket drop) **and** idempotent ops — at **exactly ONE layer** (nested `3×3 = 9×` storms!). Formula: **Full Jitter** `random(0, min(cap, base × 2^attempt))` + max attempts + remaining deadline + retry budget.

---

## 2. Type Safety & "Parse, Don't Validate"

- Convert untrusted inputs (JSON, SQL rows, env vars, RPC, CLI) **once at the boundary** into invariant-preserving types (`Email`, `NonEmpty<T>`, opaque `UserId` vs `OrgId`, tagged unions). Reject LangSec *shotgun parsing* scattered across business logic.
- Push stronger types only as high as a branch needs them (don't over-constrain doors for one sub-branch).
- **TS soundness trap:** enable `strict: true` + `noUncheckedIndexedAccess: true`; ban `as any` and confine all `as Brand<T>` casts inside `parsers/` only. Never `JSON.parse(body) as MyType` — parse with Zod/Valibot/Pydantic/strict decoder.
- **Illegal states unrepresentable:** replace mutually exclusive booleans (`isLoading`, `isError`, `data?`) with a discriminated union + exhaustive `switch` (`never`). *(Note: Gao 2017 found TS/Flow catch **15%** of real JS bugs surviving tests; Berger et al. TOPLAS 2019 cautions static types aren't a silver bullet replacing tests/security.)*

---

## 3. API & Interface Design

- **Hyrum's Law:** all observable behaviors (ordering, timing, undocumented fields, error shapes) become dependencies at scale.
- **Strict receiver, NOT Postel's Law (RFC 9413):** tolerating malformed inputs causes protocol decay and compat lock-in. Reject invalid input explicitly per spec.
- **Idempotency:** accept `Idempotency-Key` on non-idempotent writes (`400` malformed, `409` in flight, `422` payload mismatch — IETF draft WIP).
- **Pagination matrix:**
  - Feeds, syncs, exports, live APIs → **Keyset / cursor** using composite **unique** tie-breaker `(created_at, id)` + row-value comparison `(created_at, id) < ($1, $2)` + matching index (`<` alone drops ties; `<=` loops). Verify `EXPLAIN` on MySQL 8.4.
  - Bounded human admin grids (`"page 3 of 12"`) → depth-capped **`OFFSET/LIMIT`** with unique `ORDER BY` tie-breaker (never uncapped `OFFSET` on large/live tables).
- **Timestamps, units & params:** UTC **RFC 3339** for instants; **RFC 9557** (`2026-07-08T00:14:07+01:00[Europe/Paris]`) when preserving IANA zone matters. Put units in names (`timeout_ms`, `size_bytes`, `price_cents` integer — never float money). **No positional boolean traps** (`fn(true, false)` → options struct/enum).

---

## 4. Concurrency, Resources & Atomic DB Writes

- **Structured concurrency:** never spawn detached fire-and-forget tasks; bind lifetimes to lexical scopes (`errgroup`+`context`, Python `TaskGroup`, Trio nursery, Java `StructuredTaskScope`, Kotlin `coroutineScope`). Release locks/FDs/txns on all exit paths (`defer`/`with`/`using`/RAII).
- **Remember:** single-threaded async (`await` in JS/Python) **still races!** Fix check-then-act (`CWE-362`/`CWE-367`):

| Scenario | Broken | Atomic Fix |
|---|---|---|
| Balance / quota / coupon / inventory | `SELECT` → app check → `UPDATE` | `UPDATE … SET qty = qty - $1 WHERE id = $2 AND qty >= $1 RETURNING qty` (`0` rows = denied) |
| HTTP `GET` → `PATCH` lost update | App version compare → blind `UPDATE` | Optimistic CAS: `UPDATE … SET version = version + 1 WHERE id = $1 AND version = $2 RETURNING version` |
| PG `REPEATABLE READ`/`SERIALIZABLE` | Run once | Retry **whole tx** on `SQLSTATE 40001` (cap + jitter) |
| Counter / uniqueness | Read-add-write / `SELECT`-then-`INSERT` | `SET views = views + 1` / DB `UNIQUE` constraint + catch conflict |
| Filesystem | `if exists(p): open/remove` | `O_CREAT \| O_EXCL` or `remove()` catching `FileNotFoundError` |
| Redis lock / rate limit | `GET` then `SET` | `SET key val NX EX ttl`, `INCR`, or Lua script |

---

## 5. Security-by-Default (2025 CWE Top 25 + OWASP)

- **SQL / shell / HTML:** parameterized queries (`$1`/`?`), argv-array exec (no shell string concat), context-aware output encoding (`CWE-89`, `CWE-78`, `CWE-79`).
- **Server-side AuthZ:** deny-by-default check on **every handler and object ID** (`CWE-862`, `CWE-863`, `CWE-639`); UI hiding is never security.
- **Path / SSRF:** canonicalize + enforce base-dir prefix (`CWE-22`); DNS-resolved pinned IP allow/deny (`CWE-918`, see [internet-and-search.md](./internet-and-search.md)).
- **Secrets & crypto:** never hardcode (`CWE-798`) or log (`CWE-532`); **CSPRNG** for tokens/nonces (never `Math.random()`); **constant-time compare** (`timingSafeEqual` / `compare_digest` / `ConstantTimeCompare`).
- **Password hashing (OWASP Cheat Sheet):**
  - **Argon2id** (default): min `m=19456 (19 MiB), t=2, p=1` (or `46 MiB/t=1`, `12 MiB/t=3`).
  - Fallback **scrypt**: `N=2^17 (128 MiB), r=8, p=1`.
  - Legacy **bcrypt**: cost `≥10` + enforce **72-byte max** (if needed: `bcrypt(base64(hmac-sha384(pwd, pepper)))`).
  - FIPS **PBKDF2**: `≥600,000` (`HMAC-SHA256`), `≥220,000` (`HMAC-SHA512`). Store pepper outside DB.
- **Resource bounds (`CWE-770`):** max body/upload size, pagination cap, timeouts, bounded queues.

---

## 6. Dependency Minimalism & Anti-Slopsquatting

- **5-step gate before adding ANY package:** (1) stdlib does it? → use stdlib; (2) repo already has a dep? → reuse it; (3) clear multi-sentence benefit > transitive trust cost? (`66%` of severe long-lived flaws are third-party, Veracode SOSS 2026); (4) **verify package exists on official registry + owner/age/downloads/maintenance/license**; (5) inspect transitive graph, install scripts, provenance.
- **Slopsquatting is NOT solved:** 2026 frontier models still hallucinate **3.63–5.02%** of package mentions (`arXiv:2605.17062`; open-weight gap closed, Python > JS; 2024 cohort repeated 43% of fakes 10/10 times, Spracklen USENIX '25).
- **Copy vs dep:** copy a 10-line helper (`escape-string-regexp`) instead of adding a package; **never** hand-roll crypto, auth, WebAuthn, HTML sanitizers, or complex parsers.
- **Supply chain:** frozen lockfile installs + release-age cooldowns (e.g., 5–7d w/ security carve-outs) + disabled untrusted install scripts.

---

## 7. Empirical AI Failure Modes & Counter-Evidence

- **AI code defects:** Veracode Fall 2026: **~38%** vulnerable overall (Java **31.0%** pass, `CWE-117` **12.6%**, `CWE-80` **18%**). CodeRabbit Dec 2025 (470 PRs): **1.7×** total issues, **1.56–1.57×** security overall (**2.74×** XSS, **1.91×** IDOR, **1.88×** password), **1.97×** error-handling, **2.29×** concurrency, **2.27×** null deref, **~7.9×** I/O/N+1. GitClear 2026: error-masking **+47%**, block dup **+81%**, reuse **−35%**.
- **Iterative LLM "security refinement" backfires:** **+37.6%** critical vulns after 5 unverified rounds (Shukla et al., IEEE-ISTAS 2025, `n=400`). Always ground refinement in deterministic scanners/tests!
- **When DRY/SOLID/strictness hurt:** single-use `Repository`/`Factory`/DI interfaces add YAGNI cost (Fowler), premature splitting hides linear state order (Carmack / Abramov), and `ConditionalMappedInfer` type gymnastics pushes devs into `as any`.

---

## 8. Deterministic Checks

- **Types/lint:** TS `strict` + `noUncheckedIndexedAccess` + ban `as any` / `as Brand` outside `parsers/`; Go `go vet` + `errcheck` + `golangci-lint`; Python `mypy --strict`/`pyright` + `ruff` (`S`/`B`/`BLE`); Rust `clippy` (`unwrap_used` in prod).
- **SAST & secrets:** `semgrep` / `CodeQL` for `CWE-89/79/22/918/367/636/798/532`; `gitleaks`/`trufflehog` on diffs.
- **Supply chain:** registry existence check on every new dep + frozen install + `osv-scanner` / `govulncheck` / `npm audit signatures`.
- **Concurrency/timeouts:** parallel double-spend/redeem test against real DB for critical writes; verify every remote client sets timeout >0 and retries sit at 1 layer only.
