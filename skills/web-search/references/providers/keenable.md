# Keenable — Search, Fetch, SELECT, Monitors & Time Machine

**Verified as of Dec 2026**
> **Companion guides:** [provider-routing.md](../provider-routing.md) · [query-craft-and-safety.md](../query-craft-and-safety.md) · [web-search SKILL.md](../../SKILL.md)

Base URL: `https://api.keenable.ai` · Keyed auth: `X-API-Key: $KEENABLE_API_KEY` (or `Authorization: Bearer`) · Keyless: `/public` paths with **required** `X-Keenable-Title` header · SDKs: Python, TypeScript, Go, Rust (`pip install keenable`, `npm install keenable`) · CLI: `keenable`. Hosted MCP: `https://api.keenable.ai/mcp` (keyless or `X-API-Key`; `/mcp-oauth` for OAuth; `/mcp-public` for keyless listings/Codex without OAuth discovery; `?tools=monitors` for Live Monitors). Separate SELECT MCP: `https://select.keenable.ai/mcp`.

## 1. When to Use / NOT Use

| Use Keenable for | Avoid Keenable / use instead |
|---|---|
| Keyless-friendly semantic web search + clean markdown fetch (zero setup) | **Not for** JS-heavy SPA rendering when server HTML has no text (`422 content_not_extracted` — use headless browser / renderer) |
| High-allowance API tier (`100k` free reqs/mo, then `$4/1k`) with own independent index | **Not for** uploaded local PDF/Office files or documented scanned-PDF OCR (no file uploads; OCR unverified — see §7) |
| Targeted page extraction via `content.prompt` / `content.schema` without extra LLM calls | **Not for** `content.prompt` under ZDR (`400 zdr_prompt_unsupported` — fetch full markdown instead) |
| Structured web-wide tables in one SQL query (`SELECT` MCP, `$0.10/success`) | **Not for** keyed REST `SELECT`: SELECT has **no** keyed REST endpoint (MCP or x402 `/v1/x402/select` only) |
| Continuous topic watches (`Live Monitors v2` `/v2/monitors`, `$2/1k` deliveries) | **Not for** keyless Monitors (`401 missing_api_key` — requires account/key) |
| Strict point-in-time backtests with zero future leakage (`Time Machine`, Early Access) | **Not for** Time Machine via SDK/CLI/MCP yet (REST-only; org enablement required) |

## 2. Endpoints & Products Overview

| Product / Endpoint | Method | Auth | Batch / key cap | Standard price |
|---|---|---|---|---|
| `/v1/search` | `POST` / `GET` | `X-API-Key` | `max_results` 1–50 (default 10) | `$4/1k` (`search.pro` / `search.realtime`) |
| `/v1/search/public` | `POST` / `GET` | Keyless + `X-Keenable-Title` | Same (`GET` URL caps `exclude_domains`) | Free (per-IP limits) |
| `/v1/fetch` | `POST` | `X-API-Key` | 1–20 URLs/call (counts as 1 req vs QPS!) | `$4/1k` pages (`fetch` / `fetch.live`) |
| `/v1/fetch/public` | `POST` | Keyless + `X-Keenable-Title` | 1–10 URLs/call | Free (per-IP limits) |
| `/v1/fetch`, `/v1/fetch/public` | `GET` | **Deprecated — sunset 2027-03-01** | 1 URL | **Not for new code**: use `POST` |
| `/v2/monitors` (+ `/deliveries`) | `POST`/`GET`/`PATCH`/`DELETE` | `X-API-Key` / OAuth (no keyless) | 20 active default; `max_results` 10 default | `$2/1k` non-empty deliveries (≤10 results) + `$1/1k` extra; empty = `$0` |
| `SELECT` (`select.keenable.ai/mcp`) | MCP (+ `POST /v1/x402/select`) | Account/OAuth/`X-API-Key` (or x402) | DuckDB read-only `SELECT`; 30d result sets | `$0.10/successful query` (failed = `$0`) |
| `/v1/time-machine/{search,fetch,versions}` | `POST` only (`405` else) | `X-API-Key` + org enablement | 10 URLs/fetch; 1 `include_domains` | `$4/1k` search or page; `versions` = `$0` |
| `/v1/feedback` (MCP `keenable_feedback`) | `POST` | Same as original call | Skip under ZDR | Free |

> **Keyed-only routing rule (`skill.md`):** If you hold a key/CLI login/signed-in MCP, send every call on that route — falling back to keyless `/public` bypasses org data policies.

## 3. Search: `query` vs `objective`, Modes & Operators

- **`query` vs `objective` (critical retrieval split!):**
  - `query` (required string, semantic description of ideal page): **Retrieval reads `query` ONLY** — put all must-match words/entities there. If `query` is a URL (or single `site:` with path) and `exclude_domains` is omitted, Keenable fetches it directly (`snippet` defaults to `4,000` chars) with no ranking.
  - `objective` (optional, strongly recommended, ≤**1,000 Unicode code points** after trim; `null` → `400`, `""` = omitted): 2–3 natural sentences (no labels/line breaks) with known facts/context, source rules, established findings, and unknowns. **Ranking scores `query` + `objective` together**; price unchanged; **logged except under ZDR**.
- **`mode` (`pro` vs `realtime`):** Omit → org default (`pro` unless Keenable changed it; keyless always `pro`; SDKs `<0.5.0` hardcoded `pro`). Both cost `$4/1k` (`search.pro` vs `search.realtime`), same params/shape. Dec 6, 2026 Paris keyless benchmark (180 calls): `realtime` 233 ms median / 269 ms p95 vs `pro` 257 ms / 929 ms p95. Check response `mode` (or `usage.sku`); **no** response header names it. **`"fast"` and `"Realtime"` return `400`**. On `/mcp-public`, `mode` is not exposed.
- **Control fields:** `max_results` (`1`–`50`, default `10`), `snippet_max_length` (`180`–`10,000`), `disable_cards` (`true` drops `cards.keenable.ai/w/<id>` instant cards — note `pro` card generation drove tail latency), `moderation` (`"moderate"` | `"strict"`, omit/`null`/`""` for off; `"off"` → `400`; incompatible with URL-mode, Time Machine, or legacy `safety_mode`).
- **Operators inside `query`:**
  - Exact phrase: `"other side closed"` · Exclusion: `-site:reddit.com`, `-"sponsored post"` (no space after `-`!) · Multi-site: `site:a.com OR site:b.com` (`OR`/`NOT` **must be UPPERCASE**) · Grouping: `("hall effect" OR "magnetic switch")` · Path: `site:github.com/tokio-rs`.
  - Unbalanced quotes/parens or dangling `OR` never error (parsed as plain words). Unquoted words are never hard filters.
  - **Traps:** Operator-only query (`"-site:reddit.com"`) → `400 invalid_parameter`. `site:`-only query triggers a `warning` and searches the site name. Keep site rules in **one place** (`site` + `exclude_domains`, not `site` + `-site:`).
- **`exclude_domains` validation traps:** Array of hostnames (strings fail `400`). Auto-cleans case, whitespace, scheme, `www.`, port, trailing `/`/`.`, query/fragment. Rejects with `400 invalid_parameter` (`field`, `value`, `reason`):
  - Paths (`"un.org/press"` → `"un.org"`) and host wildcards (`"*.python.org"` → `"python.org"`). Leading-dot **public suffix** IS allowed (`".gov"`).
  - Caps: **≤1,000 distinct** entries post-cleanup, **≤2,000 raw**, **≤2,048 bytes**/entry.
  - Excluded hits are dropped, not replaced. On `GET /v1/search`, URL length limits lists to a few hundred hosts (risk `431`) — use `POST`.

## 4. Dates & Freshness (`published_*` vs `acquired_*` vs `query_time` vs `max_age_hours`)

| Parameter | Endpoint | Meaning & traps |
|---|---|---|
| `published_after` / `published_before` | Search | Publish-date bounds. **`published_after` drops undated pages!** Bare `YYYY-MM-DD` on `_before` includes whole day (`23:59:59.999Z`); timestamp cuts at exact instant |
| `acquired_after` / `acquired_before` | Search | Index-capture bounds. Use for undated docs/product pages |
| `query_time` | Search | **Upper bound ONLY — NOT a recency filter!** `"7d"` searches the index *as it stood 7 days ago* and excludes everything newer |
| `retrieval.max_age_hours` | Fetch (`POST`) | `-1` = stored copy only (fails if uncached); `0` = live fetch (`fetch.live`); `0`–`720` (fractional allowed) = max cache age before live fetch; omit = any-age indexed copy, else live (`fetch.live`!). Adds `stale: true` if live read failed and older cache was returned |

- **Relative offset syntax (Search only, not Time Machine):** `<n><unit>` — `min`, `h`, `d`, `w`, `mo` (30d), `y` (365d). **`"30m"` fails `400`** (use `"30min"`). Natural phrases like `"last week"` fail `400` (no whitespace).
- **Time Machine format trap:** `/v1/time-machine/*` requires **RFC 3339 with offset** (`2019-09-01T00:00:00Z`). Dates without times, offsets without TZ, relative offsets (`30d`), epochs, or future times all return `400`.
- **Sort trap:** Search results are in **rank order**, not date order — sort by `published_at` client-side for timelines.

## 5. Fetch API (`POST /v1/fetch`), `content.prompt` & `max_chars` Traps

| Surface | Default `max_chars` (when omitted) | Max `urls` / call |
|---|---|---|
| HTTP `POST /v1/fetch` & `/public` | **`50,000` per page** | 20 keyed / 10 keyless |
| SDKs & CLI | **`50,000` per page** (no cap sent unless specified) | 20 keyed / 10 keyless |
| MCP `fetch_page_content` | **`20,000` TOTAL split evenly across URLs** (1,000/page for 20!) | 20 keyed / 10 keyless |

- **`content` nesting:** Over HTTP, `prompt`, `max_chars`, `schema`, `links` (count), `images` (count) live inside **`content: { ... }`** (query params ignored/refused). SDKs/CLI/MCP flatten `prompt` & `max_chars`.
- **`content.prompt` rules:** Max **2,000 chars** (else `400`). LLM reads page and replaces `content` with answer (same price: `fetch` or `fetch.live`); `total_chars` reports answer length, not page length.
  - **Silent non-match:** Still returns HTTP `200` when the page lacks the fact — instruct a fixed sentinel fallback in the prompt.
  - **Truncation warnings:** `prompt_input_truncated` (very long page; only start read) and `prompt_answer_truncated` (model hit output cap).
  - **ZDR block:** Organizations under ZDR receive `400 zdr_prompt_unsupported` (`retryable: false`) — drop `prompt`.
- **`content.schema`:** Root must be `"type": "object"`, ≤20,000 chars compact JSON, no external `$ref`. Keeps `content` and populates `structured`.
- **Duplicate URL & partial-failure rules (HTTP `200`!):**
  - Check HTTP status first, then top-level `status` (`"ok"` | `"partial"` | `"failed"`), then **each `results[i]`** (`results[i]` maps to `urls[i]`): per-entry `status` is `"ok"`, `"invalid_url"`, `"no_content"`, or `"failed"`, with `error` replacing `content` on failure.
  - **Repeated URL in `urls[]`:** Rejected as `status: "invalid_url"` (`param: "urls[i]"`) and **not read/billed** (prevents double-billing).
  - **Whole-call fail:** Invalid body, bad count, missing key, insufficient credits (pre-checked for **all** valid URLs before reading any), or when **every** URL fails with the same `400`/`401`/`402`/`403` (including a 1-URL invalid call).
  - **SDK caveat:** Current SDKs do not expose `status` yet and validate/reject mixed invalid batches client-side — use HTTP for mixed batches.
- **Keyed fetch retry billing trap:** SDKs retry lost connections/timeouts by default (up to 2×), but Keenable does not abort in-flight fetches — retrying a timed-out keyed fetch can **double-bill every page**. Set `max_retries=0` for strict keyed fetch.

```bash
# Keyless search (X-Keenable-Title required!)
curl -sS -X POST "https://api.keenable.ai/v1/search/public" \
  -H "Content-Type: application/json" -H "X-Keenable-Title: My Research Agent" \
  -d '{
    "query": "release notes for a new Node.js LTS version",
    "objective": "Identify current active Node.js LTS major version and EOL date; prefer nodejs.org.",
    "site": "nodejs.org",
    "acquired_after": "30d",
    "max_results": 5
  }'

# Keyed batch fetch with prompt + freshness cap (nesting inside content/retrieval!)
curl -sS -X POST "https://api.keenable.ai/v1/fetch" \
  -H "X-API-Key: $KEENABLE_API_KEY" -H "Content-Type: application/json" \
  -d '{
    "urls": ["https://www.githubstatus.com/"],
    "content": { "prompt": "List non-operational components, or reply: All systems operational.", "max_chars": 1000 },
    "retrieval": { "max_age_hours": 0 }
  }'
```

## 6. Keyless Headers, Errors & MCP Rate-Limit Quirks

- **Keyless `/public` headers:** `X-Keenable-Title` (≤256 chars, or `?keenable_title=`) is **mandatory** → else `400 missing_app_title`. `X-Keenable-Session-Id` (≤128 chars) overrides body `session_id` (same on keyed calls). Keyless responses omit `usage` and return `x-ratelimit-remaining` / `x-ratelimit-reset`.
- **Flat error JSON:** `{ error, type, code, message, fix, retryable, retry_after_seconds, limit?, request_id, docs_url }`. **Branch on `code` and `retryable`**, never HTTP status alone or prose.
- **High-signal error codes:**

| Status | `code` | `retryable` | Action |
|---|---|---|---|
| `400` | `missing_app_title` | No | Add `X-Keenable-Title` or call keyed path |
| `400` | `zdr_prompt_unsupported` | No | Remove `content.prompt` under ZDR |
| `400` | `invalid_parameter` | No | Fix `param` (`field`/`value`/`reason` on `exclude_domains`) |
| `402` | `insufficient_credits` | No | Stop; top up balance (`billing_url`) — never retry |
| `403` | `target_blocked` / `Feature not enabled` | No | Site blocked fetch / Time Machine not enabled |
| `422` | `content_not_extracted` / `target_paywalled` | No | No readable text (often JS-only SPA or login/paywall) — fetch another URL |
| `429` | `public_domain_requires_api_key` | **No** | **Do not retry keyless** — send `X-API-Key` |
| `429` | `rate_limit_per_second` | Yes | Wait `Retry-After` / `retry_after_seconds` |
| `429` | `public_rate_limit_per_second` / `public_rate_limit_hourly` | Yes | Shared per-IP pool; hourly waits up to 1 h or use API key |
| `429` | `keyless_monthly_budget_exhausted` | Yes | Per-IP (IPv6 `/64`) rolling 30d spend cap checked daily; use API key |
| `502` | `target_unreachable` | No | Do not resend; try alternate source |

- **MCP `429` format trap:** Over MCP, a rate-limited **tool call** returns **`isError: true`** with **`Retry after: Ns`** in text — **no HTTP `429` status and no `Retry-After` header**. Non-tool MCP requests (`initialize`, `tools/list`) **do** return HTTP `429` JSON-RPC + `Retry-After`.

## 7. PDF & JS Rendering Status

- **PDFs:** `api-reference/fetch-post.md` explicitly states **"PDFs and other text documents come back as markdown too"** (`title` often omitted; search builds `host/path` title for bare PDFs). **No file uploads** (`migrate/jina.md`). **Scanned-PDF OCR / page caps:** Not documented in verified `docs.keenable.ai` pages — **unverified**.
- **JavaScript-only SPAs:** No headless-browser JS rendering guarantee is documented in verified core Fetch docs. `integrations/dify` explicitly notes `422` means Keenable could not extract text, **"often a JavaScript-only app"** (`422 content_not_extracted`).

## 8. SELECT, Live Monitors v2 & Time Machine

- **SELECT (`https://select.keenable.ai/mcp`, legacy alias `webql.keenable.ai/mcp`):** Agent writes 1 read-only DuckDB `SELECT` using `WEB_SEARCH('q1', ..., published_after := '1d')`, `WEB_FETCH(url, ...)`, `SEM_EXTRACT`, `SEM_EXTRACT_ALL`, `SEM_MATCH`, `SEM_SCORE`, `SEM_NORM` (`evidence := true` returns verbatim quotes). Stores **result sets for 30 days** (`FROM ra84968f0532` for free-of-fetch follow-ups). Also exposes `generate_html_report` / `revoke_html_report` (the post-table share-link suggestion line is suppressed under ZDR). No keyed REST endpoint — x402 at `POST /v1/x402/select` (`$0.10` USDC on Base).
- **Live Monitors v2 (`/v2/monitors`):** Event-driven topic watches checking every crawled page (default 10-min batches or ~2-min push). Key fields: `search.query`, `search.objective`, `search.exclude_domains`, `search.moderation`, `min_importance` (`regular` | `notable` ~1/4 | `major` ~1/100), `max_results` (default `10`; `null` = uncapped billing!). Webhook signs with Standard Webhooks (`webhook-id`, `webhook-timestamp`, `webhook-signature`; store `whsec_` returned once). Use `Idempotency-Key` on create (24 h window; mismatch → `409 idempotency_conflict`). Limits: 20 active/org, 120 req/min/key, 600 creates/min & 10/s org.
- **Time Machine (Early Access, REST-only):** `POST /v1/time-machine/{search,fetch,versions}` (`as_of` RFC 3339 w/ offset, `1970-01-01T00:00:00Z`..now). Fetch returns `status`: `ok` | `not_captured` | `no_content` | `failed` (note: **`not_captured` lookups are billed!**). New standard `usage: { items[], total: { amount, amount_decimal, currency } }` object. Limits: 20/s per kind (search / fetch+versions), still capped by org limit; top-ups do **not** raise Time Machine limits.

## 9. Pricing, Credits & Rate Limits

| Tier / Method | Price | Per-second limit | Hourly / monthly cap |
|---|---|---|---|
| Keyless (`/public`, MCP) | Free | Unpublished per-IP limit (shared HTTP + MCP; incl. `initialize`) | Unpublished hourly + daily-checked monthly IP budget (`/64` IPv6) |
| Keyed free allowance | **`100,000` reqs/mo free** (`$400` value; **1,000/mo** on disposable/privacy mail until card saved) | **10 req/s** per org (shared across all keys & MCP) | None |
| Keyed prepaid | **`$4/1k`** (`1 credit = $0.004`; `$1 = 250 credits`); `SELECT` `$0.10` | 10 req/s; **25 req/s for 90d** after `$1,000` top-ups in 90d | None |
| x402 (USDC on Base) | `$0.01`/search or fetch; `$0.10`/`SELECT` (`/v1/x402/*`) | 50 paid/s per wallet, 100/s per IP | None |
| ZeroClick prepaid | `$4/1k` search/fetch; `$0.10`/`SELECT` (starts `$0.50`) | 50 req/s per agent | None |
| Dedicated capacity | `$1/1k` at 100+ req/s (cloud or on-prem) | Custom | Custom |

- **Parallel guidance:** MCP server tells agents max **5 calls in flight**. A 20-URL `POST /v1/fetch` = 1 req vs rate limit, billed per page (check `usage.sku`: `fetch` vs `fetch.live` — unindexed URLs silently bill `fetch.live` even without `max_age_hours: 0`). Non-search/fetch APIs (e.g., Monitors) share 20 req/s.

## 10. Dec 2026 Deprecations & Removals

| Surface | Status / Sunset | Replacement |
|---|---|---|
| `GET /v1/fetch` & `GET /v1/fetch/public` | Deprecated Nov 23, 2026 → **sunset 2027-03-01** (`Deprecation: @1795392000`, `Sunset`, `Link` headers only — no body `warnings`) | `POST /v1/fetch` & `/public` |
| `safety_mode` (Search) | Deprecated Nov 23, 2026 → **sunset 2027-03-01** (`400 invalid_parameter` after) | `moderation` (`moderate` \| `strict`) |
| `POST /v1/time_machine/{search,fetch}` | Deprecated Nov 24, 2026 → **sunset 2027-03-01** (`410 endpoint_moved` after) | `/v1/time-machine/{search,fetch}` |
| Live Monitors v1 (`/v1/monitors*`) | Deprecated Dec 9, 2026 → **sunset 2027-03-09** (`410 endpoint_moved` after; IDs don't migrate) | Recreate on `/v2/monitors` |
| MCP `fetch_page_content` `url` / `live` | **Removed** (`invalid_parameter`) | `urls: [url]`; `max_age_hours: 0` (or omit) |
| `enable_wizards` (Search) / `description` (Fetch) | Ignored / always `""` (no removal date) | Remove / read `content` |

## Sources

- `https://docs.keenable.ai/skill.md`
- `https://docs.keenable.ai/choose.md`
- `https://docs.keenable.ai/best-practices.md`
- `https://docs.keenable.ai/pricing.md`
- `https://docs.keenable.ai/rate-limits.md`
- `https://docs.keenable.ai/errors.md`
- `https://docs.keenable.ai/versioning.md`
- `https://docs.keenable.ai/changelog` *(snippet-verified)*
- `https://docs.keenable.ai/api-reference/search.md`
- `https://docs.keenable.ai/api-reference/search-public` *(snippet-verified)*
- `https://docs.keenable.ai/api-reference/fetch-post.md`
- `https://docs.keenable.ai/api-reference/fetch-public` *(snippet-verified)*
- `https://docs.keenable.ai/api-reference/deprecated/fetch-get.md`
- `https://docs.keenable.ai/api-reference/time-machine.md`
- `https://docs.keenable.ai/guides/fetch-with-prompt.md`
- `https://docs.keenable.ai/guides/filter-by-date.md`
- `https://docs.keenable.ai/guides/filter-by-domain.md`
- `https://docs.keenable.ai/guides/choose-a-search-mode.md`
- `https://docs.keenable.ai/guides/search-operators.md`
- `https://docs.keenable.ai/guides/keyless-access.md`
- `https://docs.keenable.ai/guides/live-fetch.md`
- `https://docs.keenable.ai/products/fetch.md`
- `https://docs.keenable.ai/products/monitors.md`
- `https://docs.keenable.ai/select.md`
- `https://docs.keenable.ai/mcp-server` *(snippet-verified)*
- `https://docs.keenable.ai/integrations/dify` *(snippet-verified)*
- `https://docs.keenable.ai/integrations/langchain` *(snippet-verified)*
- `https://docs.keenable.ai/migrate/jina.md` *(snippet-verified)*
