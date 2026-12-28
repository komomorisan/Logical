# Parallel Web Systems — Provider Manual

*Verified as of Dec 2026.*

> **Companion guides:** [provider-routing.md](../provider-routing.md) · [query-craft-and-safety.md](../query-craft-and-safety.md) · [web-search SKILL.md](../../SKILL.md)

Parallel exposes a custom-index web stack across low-latency grounding (`Search`, `Extract`, `Decisions`, verticals), async research (`Task`, `Responses`, `FindAll`, `Entity Search`, `Monitor`), EU-resident Search/Extract, and a unified MCP server.

---

## 1. Endpoints, Auth, Keyless & EU Residency

| Surface | Base / Endpoint | Auth | Keyless / Limits |
|---|---|---|---|
| **REST GA** | `https://api.parallel.ai/v1/{search,extract,decisions,tasks/runs,responses,monitors}` | `x-api-key: $PARALLEL_API_KEY` (or OAuth 2.0) | Key required; billing per SKU |
| **REST Beta (keep `/v1beta`!)** | `/v1beta/findall/runs`, `/v1beta/findall/entity-search` (legacy `/v1beta/search`, `/v1beta/extract`) | `x-api-key` | **Never** rewrite FindAll or Ingest paths to `/v1` |
| **EU Residency** | `https://eu.parallel.ai/v1/search`, `/v1/extract` (env: `PARALLEL_BASE_URL`) | Same API key (~1h activation on fresh keys) | **Zero data retention** by default; Search/Extract `fast`/`turbo`/`basic` only |
| **Unified MCP** | `https://mcp.parallel.ai/mcp` (OAuth: `?login`) | Keyless, OAuth, or `Authorization: Bearer` / `x-api-key` | Keyless free subset (lower limits, no `x-parallel-mcp-config`) |
| **MPP / x402 Gateway** | `https://parallelmpp.dev/api/{search,extract,responses,task}` | USDC.e on Tempo (`mppx`) or USDC on Base (`purl` x402) | 60 req/min/IP; `GET /api/task/{run_id}` & `/api` free; $0.01 search, $0.01/URL extract, $0.10 `pro`, $0.30 `ultra` |

**Unified MCP (`https://mcp.parallel.ai/mcp`) keyless vs authed:**
- **Free (no key):** `web_search` (`fast`), `web_fetch`, `web_decisions`, `image_search` (`fast` only), Places (`fast` only via `find_verticals` / `search_vertical`).
- **Auth required (OAuth or API key):** `web_research` (Responses API), `image_search`/`Places` `advanced`, Shopping, Flights, Hotels, and `x-parallel-mcp-config` override header (`override` JSON Merge Patch + `model_choice` dotted paths; unauthed + header = HTTP `401`).
- **Legacy MCP servers (still running, superseded):** `search.parallel.ai/mcp` (used `x-parallel-search-config` and `?mode=`) and `task-mcp.parallel.ai/mcp`. Unified MCP **ignores** URL query params other than `login`/`tools` and rejects `authorization`/`headers` inside `web_research` `tools` overrides.

**EU endpoint hard bans (`eu.parallel.ai`):**
- `POST /v1/search`: **must** set `mode` to `turbo`, `fast`, or `basic`. Omitting `mode` (defaults to `advanced`) or passing `advanced` returns **HTTP `422`**. Max 20 results; EU index only (no live fetches).
- `POST /v1/extract`: `fast` only (`advanced` unavailable). Cache-only = `advanced_settings.fetch_policy.timeout_seconds: 0`. Note: cache URL lookup hits Parallel's non-EU cache of public pages (URL only; objective/inference stay in EU, ZDR).
- **Not served on EU:** Task, FindAll, Monitor, Responses, MCP, Search `advanced`, Extract `advanced` (all return error; never forwarded to US).

---

## 2. Query Craft & `/v1` vs `/v1beta` Schema Traps

**Mandatory two-field rule:** send a **goal-style `objective`** (≤5,000 chars) + **1–3 short keyword `search_queries`** (3–6 words each, ≤200 chars, max 5 — extras dropped with warning). **Never** send identical text or the raw user question in both fields.

| Trap | What Breaks | Exact Fix |
|---|---|---|
| **`/v1/search` missing `search_queries`** | HTTP `422` (only `objective` was allowed on `/v1beta`) | Pass ≥1 non-empty keyword query in `search_queries[]` |
| **Top-level beta fields on `/v1`** | HTTP `422` on `/v1/search` (`max_results`, `source_policy`, `fetch_policy`) and `/v1/extract` (`excerpts`, `full_content`, `fetch_policy`) | Nest under `advanced_settings` (`max_chars_total` is **top-level** on `/v1`) |
| **Excerpts toggle on `/v1/extract`** | `excerpts: false` removed on GA | Excerpts always returned; size via `advanced_settings.excerpt_settings.max_chars_per_result` |
| **MCP `web_search` syntax** | Quoted phrases & path `site:` rejected/broken | No quotes in `search_queries`; `site:` accepts **bare domains only** (no path) |
| **`turbo` mode limits** | Non-EN/JA degradation; path prefixes fail | `turbo` supports **English & Japanese only**; plain domains/`*.`/TLDs work, path prefixes require `fast`/`basic`/`advanced` |
| **Mode default mismatch** | Unset `mode` behaves differently across surfaces | API default: `advanced` ($5/1k) · CLI default: `basic` ($5/1k) · MCP default: `fast` ($1/1k) · LangChain tool omits `fast` |
| **`source_policy` hard allowlist** | `include_domains` silently drops relevant open web | Hard cap 200 combined entries (`include` + `exclude`); prefer steering in `objective` unless compliance-bound |
| **Country code & `exclude` overlaps** | `"uk"` ignored with warning | Use ISO 3166-1 alpha-2 `"gb"`; duplicate in include+exclude = excluded w/ warning; leading `*.` matches subdomains only (not apex/`www.`) |
| **No `exact` mode documented** | Some routing notes mention `Parallel (exact)` | **Unverified / not in `docs.parallel.ai`:** `modes.md` lists only `turbo`, `fast`, `basic`, `advanced` |

**Doc conflict (Dec 2026):** `search-migration-guide.md` maps deprecated beta alias `one-shot` → `fast`, whereas `cli.md` documents `one-shot` → `basic`. Always pass an explicit v1 mode.

---

## 3. Search, Extract & Lookback Reference

**Search modes (`POST /v1/search`):**

| Mode | Latency | Cost ($/1k req, 10 res incl.) | EU | Notes |
|---|---|---|---|---|
| `turbo` | ~200 ms | $1 | Yes | EN/JA only; no domain/path prefixes |
| `fast` | ~700 ms | $1 | Yes | Recommended default for most agents (MCP default) |
| `basic` | ~1 s | $5 | Yes | Extended snippets; best w/ 2–3 queries (CLI default) |
| `advanced` | ~3 s | $5 | **No** | Multi-hop compression (API default; omitted = `422` on EU) |

Extra results beyond 10: **+$1 / 1,000 results** (`max_results` capped at **20**; higher values clamped w/ warning). `include_image_url` / `include_favicon_url` default `false` (free crawl metadata). Search reads the index only unless `advanced_settings.fetch_policy` is set.

**Extract modes (`POST /v1/extract`, up to 20 URLs/call, `objective` ≤5,000 chars):**
- `fast` (default, **$1/1k URLs**, EU-eligible): JS-rendered pages + PDFs as loaded.
- `advanced` (**$5/1k URLs**, US only, **20 s–2 min/URL**, set HTTP timeout ≥600 s): clicks, forms, tabs, pagination; stays on-site unless redirected (`final_url` changes — verify before citing!). Limit live interaction via `advanced_settings.fetch_policy.timeout_seconds`.
- `fetch_policy.max_age_seconds`: minimum **600 s** (10 min); `disable_cache_fallback: true` returns error instead of stale cache.
- **No cache-only security guarantee** on Extract (unlike EU `timeout_seconds: 0` cache-only mode).

**Temporal & Lookback (`source_policy.after_date` vs `fetch_policy.as_of`):**
- `source_policy.after_date` (`YYYY-MM-DD`): earliest publish date **only** — **no `end_date` or `before_date` field exists**.
- **Lookback** *(sales-gated: `sales@parallel.ai`)*: `advanced_settings.fetch_policy.as_of` (ISO 8601 date or timestamp, rounded down to UTC hour; bare date = `00:00 UTC`). Returns newest stored copy ≤ `as_of`; uncaptured pages are omitted (Search) or placed in `errors[]` (Extract).

```json
// POST https://api.parallel.ai/v1/search (V1 GA body)
{
  "mode": "fast",
  "objective": "Find EU AI Act GPAI obligations from official EU sources.",
  "search_queries": ["EU AI Act GPAI", "general-purpose AI obligations"],
  "max_chars_total": 30000,
  "session_id": "task-eu-ai-01",
  "client_model": "claude-opus-5",
  "advanced_settings": {
    "max_results": 10,
    "location": "de",
    "source_policy": {
      "include_domains": ["eur-lex.europa.eu", "digital-strategy.ec.europa.eu"],
      "exclude_domains": ["example.com/archive/*"],
      "after_date": "2026-01-01"
    },
    "fetch_policy": { "max_age_seconds": 3600 }
  }
}
```

```json
// POST https://api.parallel.ai/v1/extract (V1 GA body — never put full_content/fetch_policy top-level!)
{
  "urls": ["https://example.com/pricing"],
  "mode": "advanced",
  "objective": "Annual Pro tier price behind the Monthly/Annual toggle.",
  "max_chars_total": 20000,
  "advanced_settings": {
    "excerpt_settings": { "max_chars_per_result": 10000 },
    "full_content": { "max_chars_per_result": 50000 },
    "fetch_policy": { "timeout_seconds": 45, "disable_cache_fallback": false }
  }
}
```

---

## 4. Decisions, Entity Search, FindAll, Task, Responses & Monitor

| Product | Endpoint | Pricing ($/1k) | Default Quota (POST) | Key Mechanics / Limits |
|---|---|---|---|---|
| **Decisions** | `POST /v1/decisions` | $1 (`fast`) | 600/min | 1–100 Qs sharing 1 evidence pull; `noul` (0–1 prob), `choice` (2–255 opts), `score` (2–10 levels); 32k est. tokens/Q incl. `state`, 5k rendered chars; `advanced_settings.{location,after_date,include_excerpts}` (empty = `422`); may return refusal |
| **Entity Search** *(beta)* | `POST /v1beta/findall/entity-search` | $5 (+$0.05/1k extra) | 600/min | Sync people/company recall (`entity_type: "people"\|"companies"`, `match_limit` 5–1000 default 100, **no pagination**); returns `name,url,description`. **Ban:** consumer profiling, employment, credit, housing |
| **FindAll** *(beta)* | `POST /v1beta/findall/runs` | `preview` $0.10+$0 · `base` $0.25+$0.03 · `core` $2+$0.15 · `pro` $10+$1 | 300/hr | Async verified entity lists; enrichments add Task processor cost/match; filter `match_status: "matched"` |
| **Responses** | `POST /v1/responses` | `low` $10 · `medium` (def) $50 · `high` $250 | *not listed on rate-limits page* | OpenAI Responses-compatible (`model="parallel"`); 5–60 s; stateful `previous_response_id` (disabled under ZDR) |
| **Monitor** | `POST /v1/monitors` | `lite` $3 · `base` $10 · `core` $25 /1k checks | 300/min | Scheduled web change tracking + webhooks; `/v1alpha` → GA `/v1` |
| **Images / Places** | `POST /v1/{images,places}/search` | $1 `fast` / $5 `advanced` (≤20 res) | Img 600/min · Places 300/min | Places string `location` & top-level `lat`/`lng` **deprecated** (warning; `422` if mixed w/ `location` object) |
| **Shopping / Flights / Hotels** | `POST /v1/{shopping,flights,hotels}/search` | $5 (40 / 20 / 40 res) | 120/min each | Vertical structured search; authed MCP only |

**Task API processors (`POST /v1/tasks/runs`, quota 2,000/min; `GET` polling is free; billed per run only on success):**

| Processor | $/1k Runs | Latency Range | p50 / p90 (exec only) | Approx Max Fields |
|---|---|---|---|---|
| `lite` | $5 | 10 s–2 min (pricing table: 60 s) | 45 s / 1.5 min | ~2 |
| `base` | $10 | 15 s–3 min (pricing table: 100 s) | 50 s / 2 min | ~5 |
| `core` | $25 | 60 s–5 min | 1.5 min / 3 min | ~10 |
| `core2x` | $50 | 60 s–10 min | 3.5 min / 6.5 min | ~10 |
| `pro` | $100 | 2–10 min | 3.5 min / 7.5 min | ~20 |
| `ultra` | $300 | 3–25 min (pricing table: 5 min+) | 4 min / 10 min | ~20 |
| `ultra2x` | $600 | 5–50 min | 6 min / 9.5 min | ~25 |
| `ultra4x` | $1,200 | 5–90 min | 8 min / 10.5 min | ~25 |
| `ultra8x` | $2,400 | 5 min–2 hr | 6.5 min / 11 min | ~25 |

*Doc variance:* `pricing.md` and `choose-a-processor.md` differ slightly on lower/upper latency bounds for `lite`, `base`, and `ultra`; queue wait is excluded from p50/p90. Task CLI also exposes `-fast` variants (e.g., `pro-fast`, `lite-fast`) that trade fresher live data for speed. **Never** request `citations`, `confidence`, `evidence`, `reasoning`, `source`, `sources`, or `source_urls` in Task `output_schema` — triggers warning because `output.basis` (`FieldBasis`) provides them automatically. Keep schema nesting ≤3 levels and spec+input ≤25,000 chars.

---

## 5. ID Mixing, CLI Polling, Rate Limits & HTTP 200 Traps

- **Never mix IDs:** Search/Extract `session_id` (group related calls) and `search_id` are **not** Task `interaction_id` (`--previous-interaction-id`, disabled under ZDR), `run_id`, or `taskgroup_id` (async enrichment does not emit a new `interaction_id`).
- **CLI Deep Research workflow:** always kick off with `--no-wait`, save `run_id` / `interaction_id`, and poll in bounded slices (`--timeout 60`). **Exit `5` = local timeout only** (task still runs server-side — check `research status "$RUN_ID" --json`, never recreate blindly!). **`action_required` trap:** CLI poll loop may not recognize `action_required` — detect via `status --json` and stop polling instead of looping forever. CLI refuses overwriting existing output unless `--force`.
- **HTTP `200` partial-failure traps:**
  - `/v1/extract`: inspect **`errors[]`** (`url`, `error_type`: `fetch_error` \| `timeout`, `http_status_code`, `content`) alongside `results[]`, plus **`warnings[]`** (`"Requested content not found"`, `"Live fetch time limit reached"`, `"deprecation_warning"`). One dead URL never fails the batch.
  - `/v1/search`: inspect `warnings[]` (e.g., >5 queries dropped, `max_results` >20 clamped, invalid `location`, literal `*` in path segment).
- **Non-200 errors:** `401` bad key · **`402` insufficient balance — includes *in-flight reservations* from running Tasks!** (wait for active runs or drop processor tier) · `403` invalid processor / policy / permissions (not proof of low balance) · `408`/`429`/`500`/`502`/`503`/`504`/`529` retryable. **Rolling 60 s window** on `429` (not calendar minute!). Rate limits count **`POST` creation only** (`GET` polls are free); Extract `advanced` = 120/min (also counts toward 600/min Extract quota).

```bash
parallel-cli search "EU AI Act enforcement milestones" -q "EU AI Act GPAI" -q "AI Office timeline" --mode fast --max-results 10 --json -o /tmp/eu-ai-act.json
parallel-cli extract "https://example.com/a" "https://example.com/b" --objective "Pricing tiers" --full-content --json -o /tmp/pages.json
parallel-cli research run "Compare enterprise browser isolation vendors" --processor pro-fast --text --no-wait --json
parallel-cli research poll "$RUN_ID" -o reports/ebi --timeout 60   # exit 5 = timeout only; inspect status --json
```

---

## 6. When to Use / NOT Use

| Use Parallel When | Do NOT Use Parallel For (`Not for X: use Y`) |
|---|---|
| Multi-hop web research or tool-calling loops needing dense, compressed excerpts (`fast` $1/1k, `advanced` $5/1k) | **Not for Scholar/arXiv citation trees:** use AlphaXiv, OpenAlex, or Semantic Scholar |
| Interactive SPA/tab/form extraction (`Extract advanced`) or EU-resident ZDR Search/Extract (`eu.parallel.ai`) | **Not for non-EN/JA queries on `turbo` or path `site:` on `turbo`:** use `fast`/`basic`/`advanced` |
| Typed probability/choice/score judgments over shared web evidence (`Decisions`, $1/1k) | **Not for upper-bound publish dates (`end_date`):** use Lookback `as_of` (sales-gated), Exa `snapshotAsOf`, or Linkup `Rewind` |
| Async verified entity lists (`FindAll`), schema-bound deep reports (`Task` `basis`), or change watchlists (`Monitor`) | **Not for OpenRouter regional US/EU endpoints:** Parallel engine on OpenRouter works on the global endpoint only |
| Autonomous wallet-paid access (`parallelmpp.dev`) or quick keyless MCP prototyping | **Not for secrets/PII on keyless MCP or `Entity Search` consumer/employment/credit/housing screening:** use authed API/EU ZDR or compliant registries |

---

## Sources

- [docs.parallel.ai/llms.txt](https://docs.parallel.ai/llms.txt)
- [Search API Best Practices](https://docs.parallel.ai/search/best-practices.md) · [Modes](https://docs.parallel.ai/search/modes.md) · [Advanced Search Settings](https://docs.parallel.ai/search/advanced-search-settings.md) · [Evaluating Search](https://docs.parallel.ai/search/evaluating-search.md) · [Search Migration Guide](https://docs.parallel.ai/search/search-migration-guide.md) · [Lookback](https://docs.parallel.ai/search/lookback.md) · [Web API Ref](https://docs.parallel.ai/api-reference/search/web.md)
- [Extract Modes](https://docs.parallel.ai/extract/modes.md) · [Advanced Extract Settings](https://docs.parallel.ai/extract/advanced-extract-settings.md) · [Extract Migration Guide](https://docs.parallel.ai/extract/extract-migration-guide.md) · [Extract API Ref](https://docs.parallel.ai/api-reference/extract/extract.md)
- [Source Policy](https://docs.parallel.ai/resources/source-policy.md) · [EU Data Residency](https://docs.parallel.ai/resources/eu-data-residency.md) · [Warnings & Errors](https://docs.parallel.ai/resources/warnings-and-errors.md) · [Changelog](https://docs.parallel.ai/resources/changelog.md)
- [Pricing](https://docs.parallel.ai/getting-started/pricing.md) · [Rate Limits](https://docs.parallel.ai/getting-started/rate-limits.md) · [Overview](https://docs.parallel.ai/getting-started/overview.md)
- [Decisions Best Practices](https://docs.parallel.ai/decisions/best-practices.md) · [Task Processors](https://docs.parallel.ai/task-api/guides/choose-a-processor.md) · [Entity Search](https://docs.parallel.ai/findall-api/entity-search.md)
- [Parallel MCP Quickstart](https://docs.parallel.ai/integrations/mcp/quickstart.md) · [Search MCP (legacy)](https://docs.parallel.ai/integrations/mcp/search-mcp.md) · [Parallel CLI](https://docs.parallel.ai/integrations/cli.md) · [Agentic Payments](https://docs.parallel.ai/integrations/agentic-payments.md) · [LangChain](https://docs.parallel.ai/integrations/langchain.md) · [OpenRouter](https://docs.parallel.ai/integrations/openrouter.md) · [Places Best Practices](https://docs.parallel.ai/place-search/best-practices.md)
- Official skills: [parallel-web-search/SKILL.md](https://raw.githubusercontent.com/parallel-web/parallel-agent-skills/main/skills/parallel-web-search/SKILL.md) · [parallel-web-extract/SKILL.md](https://raw.githubusercontent.com/parallel-web/parallel-agent-skills/main/skills/parallel-web-extract/SKILL.md) · [parallel-deep-research/SKILL.md](https://raw.githubusercontent.com/parallel-web/parallel-agent-skills/main/skills/parallel-deep-research/SKILL.md)
