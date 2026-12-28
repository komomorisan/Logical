# Exa — Search, Contents, Deep Search & Agent API

**Verified as of Dec 2026**
> **Companion guides:** [provider-routing.md](../provider-routing.md) · [query-craft-and-safety.md](../query-craft-and-safety.md) · [web-search SKILL.md](../../SKILL.md)

Base URL: `https://api.exa.ai` · Auth: `x-api-key: $EXA_API_KEY` or `Authorization: Bearer $EXA_API_KEY` · SDKs: `exa-py` (all keys `snake_case`), `exa-js` (`camelCase`). Hosted MCP: `https://mcp.exa.ai/mcp` (keyless search/fetch; `?login` for OAuth; `x-api-key` header for API key). Official skills: `npx skills add exa-labs/agent-skills`.

## 1. When to Use / NOT Use

| Use Exa for | Avoid Exa / use instead |
|---|---|
| Semantic/neural discovery across research papers, filings, news, people, companies | **Not for** exact-URL pagination or full-site crawling: `numResults` caps at 100 with no cursor/offset |
| Combined search + `highlights` / `text` / `summary` in 1 call (JS-rendered pages & PDFs) | **Not for** dedicated scanned-PDF OCR pipelines: see §7 conflict (`ocr` status differs across docs) |
| Iterative synthesis + grounded structured JSON (`deep` + `outputSchema`) | **Not for** bare metadata lookups with `outputSchema` (results already carry `title`, `url`, `publishedDate`) |
| Async deep research, list-building, enrichment (`/agent/runs`, `Exa Connect`) | **Not for** low-latency interactive calls: use `lite`/`auto`, not `/agent/runs` |
| Backtests / evals pinned to historical page state (`snapshotAsOf`) | **Not for** ZDR on Websets (unsupported) or HIPAA on `auto`/`deep`/`summary` (cache-only `lite` only) |
| Free Starter credits ($10/mo + $10 onboarding) or keyless x402/MPP USDC | **Not for** >25 results/request without Enterprise (`NUM_RESULTS_EXCEEDED` on lower plans — verify per plan) |

> Note on `numResults` vs Enterprise: `best-practices.md` and `reference/search.md` state public max is `100` (1,000 Enterprise), while `admin/pricing.md` lists "requests above 25 results" under Enterprise perks. Verify against your plan's error response (`NUM_RESULTS_EXCEEDED`).

## 2. Endpoints & Core Parameters

| Endpoint | Method | Purpose | Max batch / cap | Content field nesting |
|---|---|---|---|---|
| `/search` | `POST` | Neural + keyword search (+ optional contents / synthesis) | `numResults` 1–100 (default 10), no pagination | **Nested**: `contents: { highlights, text, summary, maxAgeHours, snapshotAsOf, extras }` |
| `/contents` | `POST` | Extract content from known URLs or search `ids` | 1–100 `urls` or `ids`; `subpages` ≤ 100 | **Top-level**: `highlights`, `text`, `summary`, `maxAgeHours`, `snapshotAsOf`, `subpages`, `extras` |
| `/answer` | `POST` | Search + cited LLM answer | 1 query | N/A (`$5/1k`) |
| `/agent/runs` | `POST`/`GET`/`DELETE` | Async multi-hop research, list building, enrichment | 50 active runs; `dataSources` ≤ 5 | Async polling or `Accept: text/event-stream` |
| `/monitors` | `POST`/`GET`/`PATCH`/`DELETE` | Scheduled search webhooks (`$2/1k` + `$1/1k` >10 results) | `dry_run: true` default on batch actions | Configured in `search` sub-object |
| `/batches` | `POST`/`GET`/`DELETE` | Async batch execution | — | — |
| `/findSimilar` | `POST` | **Deprecated** — no URL-similarity replacement | — | **Not for new code**: use `/search` describing seed page |
| `/context` | `POST` | **Deprecated** (Exa Code) | — | **Not for new code**: use `/search` + `contents.highlights` |
| `/research/*` | `*` | **Removed** (returns HTTP `410`) | — | **Not for new code**: use `deep` or `/agent/runs` |

- **Critical trap — server default omits content:** Omitting `contents` on `/search` returns metadata only (`title`, `url`, `publishedDate`). Always pass `contents: { highlights: true }` as the minimal useful baseline.
- **Stacking trap:** `highlights`, `text`, and `summary` can be combined, **but each view is billed separately** (`$1/1k` pages per view on `/contents`). Pick one view unless the task requires both.
- **Streaming trap:** `stream: true` emits SSE **only** when `outputSchema` is set; otherwise `/search` returns standard JSON. `/contents` rejects `stream: true`.
- **`userIdentifier`:** Top-level opaque ID (1–64 chars, `[A-Za-z0-9_-]+`, else `400`). Telemetry only; **retained even under ZDR** — never send email, username, phone, or PII.

## 3. Search `type` Modes & `lite` HTTP 400 Matrix

| `type` | Status | Typical latency | Base price (≤10 results) | Behavior |
|---|---|---|---|---|
| `lite` | Current | ~200 ms | `$4/1k` (`+$1/1k` >10) | Cache-only, single string `query`, drops results lacking cached copy when `text`/`highlights` requested |
| `auto` | Default | ~1 s | `$7/1k` (`+$1/1k` >10) | Balanced neural + keyword; **no `results[].score` returned** |
| `deep-lite` | Current | ~4 s | `$12/1k` (`+$1/1k` >10) | Lightweight query expansion + synthesis |
| `deep` | Current | 3–12 s | `$12/1k` (`+$1/1k` >10) | Multi-step iterative search + reasoning + grounded synthesis |
| `instant` | Legacy | Low | `$4/1k` (`+$1/1k` >10) | Accepts all search params (unlike `lite`); migrate to `lite` |
| `fast` | Legacy | Reduced | `$7/1k` (`+$1/1k` >10) | Accepts all search params (unlike `lite`); migrate to `lite` |
| `deep-reasoning` | Legacy | 12–40 s | `$15/1k` (`+$1/1k` >10) | Stronger reasoning; migrate to `deep` or `/agent/runs` |

**`lite` allowed params:** `query` (string), `objective`, `userIdentifier`, `metadata`, `category`, `numResults`, `contents.highlights`, `contents.text`, `contents.snapshotAsOf`, `userLocation`, `includeDomains`, `excludeDomains`, `startPublishedDate`, `endPublishedDate`, `moderation`, `compliance`, `decisions`.

**`lite` HTTP `400 INVALID_REQUEST_BODY` rejections** (`null` = unset; `false` or `[]` counts as **set** and fails!):
`outputSchema`, `systemPrompt`, `stream`, `additionalQueries`, `contents.summary`, `contents.extras`, `contents.subpages`, `contents.subpageTarget`, `contents.maxAgeHours` (**any value, including `-1`**), `contents.livecrawl`, `contents.livecrawlTimeout`, plus deprecated `includeText`, `excludeText`, `startCrawlDate`, `endCrawlDate`, `contents.context`, or array `query`.

## 4. Query Craft, `objective`, `category` & `outputSchema`

- **Natural language > keywords:** Describe the ideal page (`"Benchmark papers evaluating long-context retrieval methods on legal documents"`). Use `"straight double quotes"` for exact phrases, then verify against returned `text` (quotes do not guarantee presence).
- **Primary-source prefix rule:** On `auto`/`lite`, start **only** primary-source research queries (filings, regulations, clinical guidelines, agency stats) with: `"Prefer a specific primary or official answer page. ..."`. **Do not** prepend it to specific-page lookups, local/product/how-to queries, or quick facts (it replaces the answer page with a generic official page). Phrase preferences positively (avoid `"avoid content farms"`).
- **`objective` (≤4,096 chars):** Pass whenever Search is one step of a larger agent task. Verbatim MCP/official tool schema description:
  `Goal for this search turn; say which documents should rank first, which should be excluded, and what specific facts or figures to pull from them.`
- **Separate `query`, `systemPrompt`, `outputSchema`:** Put retrieval intent in `query`; put keep/drop/dedup rules (`only`, `include`, `exclude`, `drop`, `return`) in `systemPrompt`; put JSON shape in `outputSchema`. Do not add citation/confidence fields to `outputSchema` — Exa returns `output.grounding` (`field`, `citations[]`, `confidence`: `low`/`medium`/`high`) separately.
- **`outputSchema` limits (400 if violated):** Root `type` = `"text"` or `"object"`; **≤10 properties total** (nested + array `items` properties all count); **≤2 levels** of nesting below root; every `array` must define `items`. Adds ~2 s synthesis latency.
- **`additionalQueries`:** Deep types only, 1–10 materially distinct directions.
- **`decisions`:** Typed answers (`choice` / `noul`) about search results at no extra charge; 1–100 named questions (names 1–64 `[A-Za-z0-9_-]+`, each ≤5,000 chars, all combined ≤15,000 chars; `decisionPrompt` ≤5,000 chars).
- **`category` filter traps (legacy hint per Snapshot docs):**

| `category` | Constraint / HTTP 400 trap |
|---|---|
| `company`, `people` | Reject `startPublishedDate` and `endPublishedDate` (`400`) |
| `people` | Also rejects `excludeDomains` (`400`) |
| `publication` | Returns `400` for most `includeDomains` values — split by query instead |
| `tweet` | **Removed July 23, 2026** — returns HTTP `400` |
| `news`, `personal site`, `financial report` | Allowed enum values (other strings act as category hints) |

- **Domains:** Use `includeDomains` / `excludeDomains` (hostname, path prefix, or wildcard subdomain) **only** for hard allowlists/blocklists — not repeated `site:` in `query`. Note: `includeDomains` drops every other site.
- **No pagination recipe:** Split into narrower queries or disjoint `includeDomains` shards + one un-sharded query, then deduplicate by `url`.

## 5. Freshness, Dates & Snapshot (`maxAgeHours` vs `startPublishedDate` vs `snapshotAsOf`)

| Control | Controls | Key values & traps |
|---|---|---|
| `startPublishedDate` / `endPublishedDate` | **Publication date** filter (ISO 8601 `date-time`) | Hard cutoff; drops undated pages. For "recent" queries, prefer wording in `query`. Ignored when `snapshotAsOf` is set (`IGNORED_FIELD` warning) |
| `contents.maxAgeHours` (or top-level on `/contents`) | **Crawl/cache age**, NOT publish recency | Omit = cache of any age + live fallback; `>0` = hours before live crawl (falls back to stale cache if crawl fails); `0` = live fetch (reused within 60 s); `-1` = cache-only. Pair low values with `livecrawlTimeout` (ms, default `10000`, max `90000`) |
| `contents.snapshotAsOf` (or top-level on `/contents`) | Stored page version ≤ ISO 8601 cutoff | **Starter (free) blocked** (`403 SNAPSHOT_NOT_ON_PLAN`). Developer: rolling **5-month** window, **100 requests** at **10 QPS**, ≤10 search results or **1** `/contents` URL/req (`403 SNAPSHOT_TRIAL_EXHAUSTED` / `SNAPSHOT_TRIAL_CAP_EXCEEDED`). Supports `lite`/`auto`/`fast`/`instant` (`deep-lite` if enabled; **no** `deep`/`deep-reasoning`). Rejects `livecrawl`, `livecrawlTimeout`, `maxAgeHours`, `subpages` (`INVALID_REQUEST`). Missing versions appear in `statuses[]` as `CONTENT_NOT_CACHED` (`404`) |

> **Live-verification trap:** `/search` does **not** report whether each result came from cache or a live crawl. When freshness is correctness-critical, re-fetch via `/contents` with `maxAgeHours: 0` and keep only entries where `statuses[].source === "crawled"`.

```bash
# Minimal search + highlights (nested under contents)
curl -sS -X POST "https://api.exa.ai/search" \
  -H "x-api-key: $EXA_API_KEY" -H "Content-Type: application/json" \
  -d '{
    "query": "Prefer a specific primary or official answer page. MiCA CASP reporting rules",
    "objective": "Verify EU MiCA reporting deadlines; rank ESMA/EUR-Lex pages first, extract effective dates.",
    "type": "auto",
    "contents": { "highlights": true }
  }'

# Known URLs live-verified via /contents (top-level extraction fields!)
curl -sS -X POST "https://api.exa.ai/contents" \
  -H "x-api-key: $EXA_API_KEY" -H "Content-Type: application/json" \
  -d '{
    "urls": ["https://arxiv.org/pdf/1706.03762"],
    "text": { "maxCharacters": 8000 },
    "maxAgeHours": 0,
    "livecrawlTimeout": 15000
  }'
```

## 6. HTTP 200 Partial Failures, Warnings & Notices

- **`/contents` `statuses[]` (HTTP `200` even when URLs fail!):** Never assume HTTP `200` means all URLs succeeded; `/search` does **not** return `statuses[]`. Each item has `id`, `status` (`"success"` | `"error"`), `source` (`"cached"` | `"crawled"`), and on failure `error: { tag, httpStatusCode }` (`httpStatusCode` is the **target site's** code):

| `statuses[].error.tag` | Meaning & action |
|---|---|
| `CRAWL_NOT_FOUND` | Target 404; find another URL (do not retry) |
| `CRAWL_HTTP_{status}` | Target returned HTTP error (e.g., `CRAWL_HTTP_403`) |
| `CRAWL_TIMEOUT` / `CRAWL_LIVECRAWL_TIMEOUT` | Exceeded crawl or `livecrawlTimeout`; retry once or raise `livecrawlTimeout` |
| `SOURCE_NOT_AVAILABLE` | Blocked/restricted/auth-required; retrying will not help |
| `UNSUPPORTED_URL` | Non-HTTP/HTTPS scheme |
| `CONTENT_NOT_CACHED` | No stored version for `snapshotAsOf` (`httpStatusCode: 404`) |
| `CRAWL_UNKNOWN_ERROR` | Other fetch failure; retry or escalate with `requestId` |

- **`/search` `warnings[]` & `notices[]` (HTTP `200`, omitted when empty):** Each has `{ code, path, message }` (open set — never fail on unknown codes).
  - **`warnings[]`** (for developer logs ONLY — **never pass to a model**): e.g., `IGNORED_FIELD`, `DECISIONS_UNAVAILABLE` (every question answered `refusal`, results unaffected).
  - **`notices[]`** (**pass to the model** with results; optional `details`): e.g., `RESTRICTIONS_RELAXED`.
- **Key HTTP errors:** `400` (`INVALID_REQUEST_BODY`, `INVALID_REQUEST`, `INVALID_NUM_RESULTS`, `NUM_RESULTS_EXCEEDED`, `INVALID_JSON_SCHEMA`, `SUBPAGES_LIMIT_EXCEEDED`), `401` (`INVALID_API_KEY`), `402` (`NO_MORE_CREDITS`, `API_KEY_BUDGET_EXCEEDED`, `TEAM_BUDGET_EXCEEDED`, `X402_PAYMENT_REQUIRED`), `403` (`FEATURE_DISABLED`, `PROHIBITED_CONTENT`, `TEAM_BLOCKED`, `CONTENT_FILTER_ERROR`), `429` (`RATE_LIMIT_EXCEEDED`, `CONCURRENCY_LIMIT_REACHED`), `503` (`SERVICE_OVERLOADED` — unbilled capacity shed; retry with backoff, lowering rate does not help).

## 7. Extraction Capabilities (JS, PDF, OCR, Highlights)

- **JavaScript-rendered pages:** Supported automatically in `/contents` and `/search` (exact rendering timeout/SPA failure modes unpublished; capped by `livecrawlTimeout`).
- **PDFs & OCR (official-doc conflict!):**
  - `docs.exa.ai/docs/contents/quickstart.md` states PDFs return markdown, **scanned PDFs run OCR up to 50 pages/document**, and long PDFs may truncate before the final page; `highlights` and `summary.schema` work on PDFs.
  - `exa.ai/docs/contents/quickstart.md` says "handles PDFs" without stating an OCR page cap.
  - `exa.ai/blog/data-extraction-apis-compared` (acquired Dec 2026) lists Exa **`OCR: No`** in its comparison table.
  - Treat scanned-PDF OCR as **conflicting/verify on target PDF before relying on it**.
- **`text` options:** `maxCharacters` (default `5,000,000`), `includeHtmlTags`, `linkStyle` (`"full"` | `"citation"`), `verbosity` (`"compact"` | `"standard"` | `"full"`), best-effort `includeSections`/`excludeSections` (`header`, `navigation`, `banner`, `body`, `sidebar`, `footer`, `metadata`).
- **Beta Dynamic Highlights:** `highlights.dynamic` / `highlights.verbosity` (`low`/`medium`/`high`) require header `Exa-Beta: dynamic-highlights-2026-08-28` (incompatible with `maxCharacters`).

## 8. Exa Agent (`/agent/runs`)

- **Async lifecycle:** `POST /agent/runs` returns `agent_run` (`queued`→`running`→`completed`/`failed`/`cancelled`) or streams events with `Accept: text/event-stream`. `GET` status/events/lists **do not consume QPS**. `stop` keeps partial findings; `cancel` aborts.
- **Pricing & `effort`:** Fixed tiers — `minimal` `$0.012`, `low` `$0.025`, `medium` `$0.10`, `high` `$0.50`, `xhigh` `$1.00` (no default budget cap; explicit `budget.maxCostDollars` $1–$100 covers enrichment beyond fixed price). Metered tiers — `auto` (default `$5` cap) and `ultra` (default `$20` cap; `budget.maxDurationSeconds` 300–10,800 s): `$0.10/ACU` + `$0.005/search` + `$0.02/email` + `$0.07/phone` + `Exa Connect` partner fees (e.g., Fiber.ai `$0.02/credit`, Baselayer varies).
- **Inputs:** `query`, `systemPrompt`, `outputSchema` (draft-07/2019-09/2020-12), `input.data` (rows to enrich), `input.exclusion`, `dataSources` (≤5 Connect partners), `previousRunId` (follow-ups; **disabled under ZDR**).
- **Rate trap:** Each `POST /agent/runs` consumes **2 QPS tokens** (10 QPS account → max 5 starts/s; 25 QPS → 12/s; 50 QPS → 25/s). Separate **50 concurrent active runs** cap (`429 CONCURRENCY_LIMIT_REACHED`).
- **Websets:** `build-with-exa/SKILL.md` flags Websets as **legacy for new collection-building work** — use `/agent/runs` instead.

## 9. Hosted MCP (`https://mcp.exa.ai/mcp`) & Keyless Limits

- **Tools:** Default = `web_search_exa`, `web_fetch_exa` (+ `agent_run`, `agent_run_status` when OAuth or `x-api-key` present). Opt-in: `web_search_advanced_exa` (filters, freshness, Exa Decisions). **Explicit `?tools=...` replaces defaults** — always include search/fetch explicitly:
  `https://mcp.exa.ai/mcp?tools=web_search_exa,web_fetch_exa,web_search_advanced_exa,agent_tools&login`
- **Keyless limits:** Official docs (`exa-mcp.md`, `exa.ai/mcp`) publish **no numeric cap** ("free rate limit" / "daily free limits"). Open-source `github.com/exa-labs/exa-mcp-server/blob/main/api/mcp.ts` defaults to `RATE_LIMIT_QPS=2` and `RATE_LIMIT_DAILY=50` via Redis env vars (**repo defaults, not confirmed hosted production limits**).
- **Keyless network/tool caveats:** Requires direct **IPv4** (IPv6 or proxied paths return `403`). `agent_run` is unavailable keyless. One community issue (`NousResearch/hermes-agent#146853`, Oct 2026) reported free-tier throttles briefly arriving as HTTP 200 text without `isError: true`; Exa later noted `isError: true` was restored — still avoid trusting blind HTTP 200 without checking `isError` / empty results.
- **No-key REST payments:** `/search` and `/contents` support pay-per-request via **x402** (USDC on Arc, Base, World Chain, Solana) and **MPP** (USDC.e on Tempo); missing API key returns `402 X402_PAYMENT_REQUIRED`.

## 10. Plans, Pricing, QPS & Compliance

| Plan | Billing / Credits | `/search`, `/answer` | Deep (`/search`) | `/contents` | `/agent/runs` | `/websets/*` | ZDR |
|---|---|---|---|---|---|---|---|
| **Starter (free)** | `$10/mo` reset (1st team, no rollover) + `$10` one-time bonus | 10 QPS | 5 QPS | 100 QPS | 5 QPS, 50 active | 20 QPS | No |
| **Developer** | Prepaid pay-as-you-go (`$1k` added in 30d → **50 QPS for 90d**) | 25 QPS (up to 50) | 12 QPS | 100 QPS | 12 QPS, 50 active | 20 QPS | No |
| **Growth** | Prepaid credits (*doc conflict*: `pricing.md` says monthly or annual; `billing.md` says annual) | 50 QPS | 25 QPS | 100 QPS | 25 QPS, 50 active | 20 QPS | **Yes** |
| **Enterprise** | Custom / postpaid invoice | Custom | Custom | Custom | Custom | Custom | **Yes + HIPAA** |

- **Add-on prices:** AI `summary` = `$1/1k` pages (even inside first 10 `/search` results); `/contents` = `$1/1k` pages per content view (`text`, `highlights`, `summary`). `costDollars` in response reports request cost; `searchTime` (ms) may exclude synthesis time.
- **ZDR:** Per-team on Growth/Enterprise for Search, Contents, Agent, Answer; **not Websets**. Disables `previousRunId` on Agent; `dataSources` restricted to ZDR-eligible Connect partners. `userIdentifier` is still retained.
- **HIPAA (`compliance: "hipaa"`):** Enterprise-only (`403 FEATURE_DISABLED` otherwise). Supported **only** on `/search` and `/contents`. Requires cache-only retrieval: `type` must be `lite`, `fast`, or `instant` (omitting `type` returns `400`!); `text` or `highlights` only (**no `summary`**); omit freshness or set `maxAgeHours: -1` (on `/contents` — never on `lite`!).

## 11. Dec 2026 Deprecations & Removals

| Surface | Status | Replacement |
|---|---|---|
| `/research/*` | **Removed** (HTTP `410`, Apr 1, 2026) | `deep` or `/agent/runs` |
| `results[].highlightScores` | **Removed** (May 1, 2026) | `results[].highlights` |
| `category: "tweet"` | **Removed** (HTTP `400`, Jul 23, 2026) | Search without `category: "tweet"` |
| `POST /findSimilar` | Deprecated | `/search` describing seed page |
| `POST /context` | Deprecated | `/search` + `contents.highlights` |
| `contents.livecrawl` | Deprecated (do not send with `maxAgeHours`) | `always`→`0`, `never`→`-1`, `fallback`→omit, `preferred`→`1` |
| `contents.subpages` / `subpageTarget` on `/search` | Deprecated | Call `/contents` with result URLs |
| `crawledBeforeDate` | Deprecated | `snapshotAsOf` (do not send both) |
| `contents.context`, `includeText`, `excludeText`, `numSentences` | Deprecated | `highlights`/`text` + client-side filtering / `maxCharacters` |
| `useAutoprompt`, `highlightsPerUrl`, `startCrawlDate`, `endCrawlDate` | Ignored | Remove |
| `resolvedSearchType`, `results[].score` on `auto` | Deprecated / absent | Do not branch on `resolvedSearchType`; use result order |
| Websets API | Legacy for new builds (`build-with-exa/SKILL.md`) | `/agent/runs` |

## Sources

- `https://exa.ai/docs/llms.txt`
- `https://exa.ai/docs/search/quickstart.md`
- `https://exa.ai/docs/search/best-practices.md`
- `https://exa.ai/docs/search/deep-search.md`
- `https://exa.ai/docs/search/snapshot.md`
- `https://exa.ai/docs/reference/search.md`
- `https://exa.ai/docs/reference/get-contents.md`
- `https://exa.ai/docs/reference/agent-api/create-a-run.md`
- `https://exa.ai/docs/contents/quickstart.md` and `https://docs.exa.ai/docs/contents/quickstart.md`
- `https://docs.exa.ai/docs/reference/deprecations.md` (`https://exa.ai/docs/reference/deprecations.md` returned boilerplate only)
- `https://exa.ai/docs/get-started/exa-mcp.md` and `https://exa.ai/mcp`
- `https://exa.ai/auth.md`
- `https://exa.ai/docs/admin/pricing.md`
- `https://exa.ai/docs/admin/billing.md`
- `https://exa.ai/docs/admin/error-codes.md`
- `https://exa.ai/docs/admin/security/zero-data-retention.md`
- `https://exa.ai/docs/admin/security/hipaa.md`
- `https://exa.ai/docs/get-started/agent-skills/build-with-exa.md`
- `https://exa.ai/docs/get-started/agent-skills/exa-search.md`
- `https://exa.ai/docs/get-started/agent-skills/exa-contents.md`
- `https://raw.githubusercontent.com/exa-labs/agent-skills/main/skills/build-with-exa/SKILL.md`
- `https://raw.githubusercontent.com/exa-labs/agent-skills/main/skills/exa-search/SKILL.md`
- `https://raw.githubusercontent.com/exa-labs/agent-skills/main/skills/exa-contents/SKILL.md`
- `https://github.com/exa-labs/exa-mcp-server/blob/main/api/mcp.ts` (repo defaults only)
- `https://exa.ai/blog/data-extraction-apis-compared` (OCR conflict)
- `https://github.com/NousResearch/hermes-agent/issues/146853` (single-source community bug report)
