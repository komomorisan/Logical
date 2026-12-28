# Perplexity API & `pplx` CLI

Verified as of Dec 2026

> **Companion guides:** [provider-routing.md](../provider-routing.md) · [query-craft-and-safety.md](../query-craft-and-safety.md) · [web-search SKILL.md](../../SKILL.md)

Base URL: `https://api.perplexity.ai`, Bearer auth (`Authorization: Bearer $PERPLEXITY_API_KEY`). Official docs index: `https://docs.perplexity.ai/llms.txt`. SDKs: `perplexityai` (Python) and `@perplexity-ai/perplexity_ai` (TypeScript). *(Note: privacy/ZDR retention terms were not retrieved in this session—verify Perplexity's DPA/Trust Center separately.)*

## 1. Surface Matrix

| Surface | Endpoint | Role | Pricing | Rate Limit (Org-Shared) |
| --- | --- | --- | --- | --- |
| **Search API** (`web`) | `POST /search` | Pure retrieval (no LLM, no tokens): `title`, `url`, `snippet`, `date`, `last_updated` | `$5.00/1k` reqs | `50` query-units/s (burst `50`), **all tiers 0–5** |
| **Search API** (`fast`) | `POST /search` | Lower-latency web retrieval for agent loops; same JSON schema | `$1.00/1k` reqs | Same `50` query-units/s pool |
| **Search API** (`people`) | `POST /search` | Professional profile index; `max_results` 1–50 (usually omits `date`; read `last_updated`) | `$5.00/1k` reqs | Same `50` query-units/s pool |
| **Image / Video Search** | `POST /v1/search/images` \| `videos` | Media search | `$5.00/1k` reqs each | `5 RPS` each (separate pools) |
| **Context API** | `POST /v1/context` | Fetch Markdown, HTML, links, highlights, metadata from **known URLs**; optional `criteria` scoring | `$1.00/1k` `ok`/`not_modified` URLs (failed free; `criteria` extra Decisions tokens) | Tier 0: `4 RPS / 10 URLs`; Tiers 1–3: `4 RPS / 15 URLs`; Tiers 4–5: `5 RPS / 25 URLs` |
| **Agent API** | `POST /v1/agent` *(alias `/v1/responses`)* | Hosted models + tools (`web_search`, `fetch_url`, `sandbox`, `browser`, `people_search`, `finance_search`, MCP, Code Mode). **Replaces Sonar.** | Model tokens (`flex` 0.5×, `priority` 2×) + tool fees (below) | Tiers 0–5: `1/3/8/17/33/33 QPS` shared (incl. polls) + `5M–16M TPM` |
| **Legacy Sonar** | `POST /chat/completions` *(`/v1/sonar`)* | **EOL Sept 27, 2026.** Sync/stream gradually reformulated to Agent API; **async removed** | Legacy / Agent reformulation | Move to `/v1/agent` (`background: true`) |

*Platform siblings (out of scope for retrieval):* Monitors (`$1/1k` Search runs / counted Page URLs), Decisions (`$0.01–$0.02/1M` input tokens, free output), Embeddings, Orchestrator.

**Agent API tool fees** *(separate from model tokens)*: `web_search` `$0.0025` (`fast`: `$0.001`), `image_search` `$0.0025` (successful only), `fetch_url` `$0.0005` (+ helper extraction tokens), `people_search` `$0.005`, `finance_search` `$0.005`, `sandbox` `$0.03` per started 20-min block (+ `$0.001` per SDK web search).

## 2. Trust Model & Sonar → Agent Migration (Dec 2026)

- **Answers = leads only:** Treat synthesized Agent API prose as unverified leads, never primary evidence. Pull authoritative URLs and metadata from structured `search_results`, never from prose (do not ask the model to print raw URLs).
- **Sonar EOL:** Chat Completions support ended **September 27, 2026**. Async Sonar is **no longer supported**—use `background: true` on `/v1/agent`. Effort mapping: `sonar` → `fast`, `sonar-pro` → `fast`, `sonar-reasoning-pro` → `low`, `sonar-deep-research` → `high`.
- **Opt-in search & prompt override traps:** Direct `model` calls on `/v1/agent` do **not** search unless `tools: [{"type": "web_search"}]` (or an `effort` level) is set. Setting `instructions` alongside an `effort` level **replaces** (does not append) the effort preset's system prompt.
- **`search_results` vs legacy `citations`:**
  - *Doc conflict:* Perplexity's changelog states `citations` *"has been fully deprecated and removed"*, while legacy Sonar reference pages still list `citations` alongside `search_results`.
  - On the Agent API, read sources from `output[]` items with `type: "search_results"` (non-streaming) or `response.reasoning.search_results` SSE events (streaming). **Accumulate every batch**—multi-step runs emit one item/event per search sharing one citation `id` space; taking only `[0]` drops sources. Entry fields: `id`, `url`, `title`, `snippet`, `date`, `last_updated`, `source`. Markers: `fast` emits `[1]`; `low`/`medium`/`high` emit `[web:1]`.

## 3. Search API (`POST /search`) Mechanics & Traps

### Array `query`, Shared `max_results`, Split Billing vs Rate-Limit Units

- `query`: single string or array of **1–5 queries**, each **1–8192 UTF-8 bytes** (bytes, not characters).
- **`max_results` caps the combined list**, not per query (`web`/`fast`: 1–20, `people`: 1–50, default `10`). A 5-query call can return 0 results for some sub-queries—raise `max_results`, dedupe by `url`, and drop blank `snippet`s.
- **Billing ≠ rate limiting:** A 5-query `POST /search` is **1 billing unit** (`$0.005` web / `$0.001` fast; empty-result `200` is still billed; 4xx/429/5xx are free) **but consumes 5 rate-limit query units**.
- `max_tokens_per_page`: `1–1,000,000` (no token fee). No cache-age or live-fetch knob on `POST /search`.
- SDK minimums: `search_type: "fast"` requires `perplexityai>=0.43.6` / JS `>=0.38.6` (MCP `@perplexity-ai/mcp-server>=1.3.0`); `snapshot_as_of` requires `perplexityai>=0.50.0` / JS `>=0.45.0`.

### Filters & Date Format Trap (HTTP `400`)

| Filter | Format / Limit | Gotcha |
| --- | --- | --- |
| `search_after_date_filter`, `search_before_date_filter` | **`MM/DD/YYYY`** (e.g. `"03/01/2025"`, `"3/1/2025"`); `after` inclusive | **Input `MM/DD/YYYY` vs output `YYYY-MM-DD`.** ISO `YYYY-MM-DD` input → HTTP `400` |
| `last_updated_after_filter`, `last_updated_before_filter` | **`MM/DD/YYYY`** | Can combine with publication date filters |
| `search_recency_filter` | `"hour"`, `"day"`, `"week"`, `"month"`, `"year"` | **Incompatible** with `search_after/before_date_filter` → HTTP `400` |
| `search_domain_filter` | Array ≤**200** entries, ≤253 chars each; no scheme or `www` | Matches subdomains (`example.com`), segment-boundary paths (`nature.com/articles`, inherited by subdomains), TLDs (`.gov`), `-` deny prefix; include + exclude mixable |
| `search_language_filter` | Array ≤20 ISO 639-1 codes | — |
| `country` / `latitude`+`longitude` | ISO 3166-1 alpha-2 / `-90..90`, `-180..180` | Send both `latitude` and `longitude`, or neither |

```bash
curl -s --fail-with-body -X POST "https://api.perplexity.ai/search" \
  -H "Authorization: Bearer ${PERPLEXITY_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "query": ["rust async runtime comparison", "tokio vs smol benchmarks"],
    "search_type": "fast",
    "max_results": 10,
    "search_domain_filter": ["docs.rs", "rust-lang.org", "-medium.com"],
    "search_after_date_filter": "01/01/2026"
  }'
```

### Time Machine (`snapshot_as_of`)

- **Value:** RFC 3339 **with timezone** (`"2026-11-01T00:00:00Z"` or `+02:00`); not future, **≤365 days ago**. Compares against Perplexity's **crawl save time** (not page date). Response omits `last_updated`; Context API omits fallback `<meta>` tags.
- **Compatibility:** Only `search_domain_filter` and `search_language_filter` allowed on `POST /search`. Combining with `search_recency_filter`, pub/last-updated filters, or `search_type: "people"` → HTTP `400`.
- **Hard `50` requests TOTAL cap:** Tiers 0–5 get **50 total** Time Machine calls on `POST /search` and **50 total** on `POST /v1/context` (**total cap, not a rate!** 1 unit/request even multi-query/multi-URL). Over limit → `429 request_rate_limit_exceeded` (do NOT retry; check `x-ratelimit-remaining`). Raise only via sales form.
- **Code Mode incompatibility:** Agent API `web_search` rejects `filters.snapshot_as_of` when Code Mode is on—including automatically under `high`, `xhigh`, or `ultra` effort, **even if `allowed_callers: ["direct"]`**. Error: `invalid request: preset: invalid request: web_search snapshot_as_of is unsupported with programmatic_tool_calling`.

## 4. Context API (`POST /v1/context`) & HTTP 200 Partial Failures

- **`formats`:** `["markdown"]` *(default; `markdown: {"inline_links": true}`)*, `"html"` (omitted for PDFs), `"links"`, `"highlights"` (requires BOTH `"highlights"` in `formats` AND `highlights.query`; optional ≤4 `subqueries`; `max_tokens_per_url` default `1024`, max `32768`), or `[]` metadata-only (still billed `$0.001`/URL).
- **Freshness:** `max_age_seconds` default `172800` (2 days), max `63072000` (2 yrs), `0` = live fetch. Check `metadata.origin` (`cached` | `live`) and `metadata.fetched_at`. Conditional `if_modified_since` supported (`If-None-Match` not documented in checked page).
- **Always check `status.type` per URL on HTTP `200`:** only `ok` carries content (`ok` and `not_modified` are billed). Failure statuses (free): `invalid_url`, `blocked`, `bot_challenge`, `crawl_failed`, `crawl_timeout`, `no_text`, `no_content`, `transient_error` (retryable), `persistent_error`, `internal_error`.

## 5. Usage Tiers & Rate Limits

Lifetime cumulative purchases (no downgrade): **Tier 0** `$0` · **Tier 1** `$50+` · **Tier 2** `$250+` · **Tier 3** `$500+` · **Tier 4** `$1,000+` · **Tier 5** `$5,000+`.

- **Search API:** Fixed `50` query-units/s (burst `50`) at all tiers (leaky bucket); images/videos `5 RPS` each.
- **Agent API:** QPS (`1/3/8/17/33/33`) covers `POST /v1/agent`, `GET /v1/agent/{id}` polls, cancel, resume, and file downloads—polling at 1 Hz starves Tier 0! Token limits (per org & model, rolling): `5M / 6M / 8M / 10M / 13M / 16M TPM` (`300M / 360M / 480M / 600M / 780M / 960M TPH`). Token `429` still consumes 1 QPS unit. Mid-run token exhaustion **pauses** (not an error; pass `include_token_pause_events: true` or `background: true`—abandoned foreground requests cancel server-side).
- **Headers:** `200` carries `x-ratelimit-limit`, `-remaining`, `-used`, `-reset` (Unix s). `429` carries **`Retry-After` only** (no `x-ratelimit-*`). Branch on `error.type`: `request_rate_limit_exceeded`, `token_rate_limit_exceeded`, `overloaded`.

## 6. `pplx` CLI Gotchas

Official binary: `github.com/perplexityai/perplexity-cli` (**macOS arm64, Linux x86_64, Linux arm64 only**). `content fetch` is **removed** (use `content snippets`); binaries `≤v0.2.2` lack `content snippets` (`pplx update`).

1. **TTY-only login:** `pplx auth login` rejects piped stdin; `auth logout` and `auth login <key>` do not exist. Export `PERPLEXITY_API_KEY` (overrides stored `credentials.json`).
2. **`--stdout-preview` requires save dir:** Alone, it is a **no-op** (prints full multi-KB JSON). Pair with `--output-dir DIR` or `PPLX_OUTPUT_DIR`.
3. **Opposite extra-positional semantics:**
   - `pplx search web "q1" "q2"`: extra positionals are **reformulations of the SAME search** (recall boosters). N topics = N calls.
   - `pplx content snippets "<query>" <url1> <url2>`: extra positionals are **additional URLs (1–50)**. `-q`/`--query`/`--no-cache` fail with `UNKNOWN_ARGUMENT`.
4. **Errors go to stderr:** Failures exit `1`, empty stdout, single JSON object on stderr (`{"error":{"code","message","command","hint"?}}`).
5. **Date flags use `MM/DD/YYYY`**, not ISO (e.g., `--published-after-date 07/01/2026`).
6. **`--recency-filter` + `--published-after/before-date`** fails server-side as `BAD_REQUEST` (not caught locally).
7. **Exit `0` masks per-URL `error` on `content snippets`:** Always check `results[i].error` before reading `text` (`…` marks elisions). Token budgets: `--max-tokens` 1–16384 (`4096`), `--max-tokens-per-page` 1–4096 (`min(1024, max_tokens)`).

## 7. When to Use / NOT Use

| Use Perplexity for | Hard Bans (`Not for X: use Y`) |
| --- | --- |
| Cheap, fast retrieval (`search_type: "fast"`, `$1/1k`) with clean `snippet` text and `last_updated` filters | **Not for legacy Sonar / async Sonar (EOL Sept 27, 2026):** use `/v1/agent` (`background: true`) |
| Multi-angle fan-out (up to 5 queries for 1 billing unit) + up to 200 path/TLD domain rules | **Not for ISO date inputs** (`YYYY-MM-DD` → HTTP `400`): format filters as `MM/DD/YYYY` |
| Known-URL extraction with cache-age control (`max_age_seconds: 0`) & LLM `criteria` (`POST /v1/context`) | **Not for treating Agent prose as evidence:** verify claims against `search_results[].url` |
| Professional profile lookup (`search_type: "people"`, up to 50 results) | **Not for custom boost/downrank DSL or keyless x402:** use Brave Search (Goggles / x402) |
| Bounded historical replay (`snapshot_as_of`, ≤365d, ≤50 total reqs/API) | **Not for `snapshot_as_of` on Agent `high`/`xhigh`/`ultra` effort (Code Mode) or >50 total calls:** call `POST /search` directly / request quota |

## Doc Path Notes (404s Verified)

- `https://docs.perplexity.ai/docs/search/filters/time-machine` → **404** (use `/docs/search/time-machine`)
- `https://docs.perplexity.ai/docs/guides/rate-limits` → **404** (use `/docs/admin/rate-limits-usage-tiers`)

## Sources

- [Perplexity Docs `llms.txt`](https://docs.perplexity.ai/llms.txt)
- [Search API Overview](https://docs.perplexity.ai/docs/search/overview.md) · [Fast Search](https://docs.perplexity.ai/docs/search/fast-search.md) · [People Search](https://docs.perplexity.ai/docs/search/filters/people-search.md)
- [Date & Time Filters](https://docs.perplexity.ai/docs/search/filters/date-time-filters) · [Domain Filter](https://docs.perplexity.ai/docs/search/filters/domain-filter) · [Time Machine](https://docs.perplexity.ai/docs/search/time-machine.md)
- [Context API Quickstart](https://docs.perplexity.ai/docs/context/quickstart.md) · [Formats & Freshness](https://docs.perplexity.ai/docs/context/formats-and-freshness.md)
- [Pricing](https://docs.perplexity.ai/docs/getting-started/pricing) · [Rate Limits & Usage Tiers](https://docs.perplexity.ai/docs/admin/rate-limits-usage-tiers.md)
- [Migrate from Sonar: Overview](https://docs.perplexity.ai/docs/agent-api/migrate-from-sonar/overview.md) · [How-To](https://docs.perplexity.ai/docs/agent-api/migrate-from-sonar/how-to.md) · [Effort](https://docs.perplexity.ai/docs/agent-api/effort.md) · [Code Mode](https://docs.perplexity.ai/docs/agent-api/tools/code-mode.md) · [Agent Web Search Tool](https://docs.perplexity.ai/docs/agent-api/tools/web-search.md) · [Prompt Guide](https://docs.perplexity.ai/docs/agent-api/prompt-guide) · [Streaming Citations Cookbook](https://docs.perplexity.ai/docs/cookbook/articles/streaming-citations/README) · [Changelog](https://docs.perplexity.ai/docs/resources/changelog?_=09112026)
- [Legacy Sonar API Reference](https://docs.perplexity.ai/api-reference/legacy/sonar-post) · [Legacy Features](https://docs.perplexity.ai/docs/legacy/sonar/features.md) · [Legacy OpenAI Compatibility](https://docs.perplexity.ai/docs/legacy/sonar/openai-compatibility)
- Official Skill: [`pplx-cli/SKILL.md`](https://raw.githubusercontent.com/perplexityai/api-platform-developers/main/skills/pplx-cli/SKILL.md)
