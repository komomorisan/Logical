# Tavily — Provider Manual

Verified as of Dec 2026
> **Companion guides:** [provider-routing.md](../provider-routing.md) · [query-craft-and-safety.md](../query-craft-and-safety.md) · [web-search SKILL.md](../../SKILL.md)

## Quick Profile

Tavily (part of the Nebius product portfolio) is a web-search, extraction, crawling, mapping, and cited-research API built for LLM agents.

| Surface | Endpoint / Package | Auth | Keyless? |
|---|---|---|---|
| REST API | `https://api.tavily.com` (`POST /search`, `/extract`, `/map`, `/crawl`, `/research`) | `Authorization: Bearer tvly-...` | `/search` & `/extract` only via `X-Tavily-Access-Mode: keyless` |
| Hosted MCP | `https://mcp.tavily.com/mcp/` (Streamable HTTP) | OAuth 2.0, `?tavilyApiKey=...`, or `Bearer` | Yes (`X-Tavily-Access-Mode: keyless` header required; else prompts OAuth) |
| Docs MCP | `https://docs.tavily.com/mcp` (Streamable HTTP) | None | Always open |
| Local MCP | `npx -y tavily-mcp@latest` (Node 20+) | `TAVILY_API_KEY` env | Yes when `TAVILY_API_KEY` is unset |
| CLI 1.0 | `@tavily/cli` (`tvly`, Node 20.1+; replaces deprecated Python `tavily-cli`) | `TAVILY_API_KEY`, `~/.tavily/config.json`, or `tvly login` | `search` & `extract` only |
| SDKs | `tavily-python`, `@tavily/core` | `api_key` / `TAVILY_API_KEY` | — |
| Machine pay | x402 (USDC on Base) | None | Advanced Search only (no Extract/Crawl/Map/Research) |

Optional headers: `X-Project-ID` (project billing/log filter; SDK `project_id` / `TAVILY_PROJECT`), `X-Session-Id` (groups multi-step calls; auto-set by CLI & MCP), `X-Human-Id` (hashed end-user ID; CLI `TAVILY_HUMAN_ID`, MCP `HUMAN_ID`).

## When to Use / NOT Use

| Use Tavily when | Do NOT use Tavily when |
|---|---|
| General live web search returning reranked snippet chunks (`basic`/`fast`/`advanced`) with relevance `score` | You need guaranteed PDF OCR, page caps, or layout blocks: `Not for native PDF parsing — use Firecrawl /scrape or /parse` |
| Batch-reading up to 20 selected URLs via `/extract` with `query`-reranked chunks and per-URL `failed_results[]` | A page needs clicks, form fills, login, or JS pagination: `Not for interactive browser flows — use Firecrawl /interact` |
| Reproducible evals/RL runs against a frozen web index (`Snapshot Beta`) | You need free paper-abstract or US statutory/case-law indexes: `Not for scholarly/legal indexes — use Firecrawl Research/Gov Index` |
| Cited multi-step synthesis via `/research` (with optional `output_schema`, `citation_format`, text file attachments) | Content is already in the local repo or pasted by the user |

## Endpoints & Exact Parameters

### `POST /search`

Keep queries **< 1,500 chars**; split multi-facet questions into separate focused sub-queries (CLI runs up to 5 in parallel: `tvly search "q1" "q2"`).

| Parameter | Values / Default | Credits / Constraints |
|---|---|---|
| `search_depth` | `ultra-fast`, `fast`, `basic` (default), `advanced`, `snapshot` | `ultra-fast`/`fast`/`basic`: **1 credit**; `advanced`: **2 credits**. Since July 2026, `basic` returns **reranked chunks** (no longer single NLP summary); only `ultra-fast` returns 1 summary. |
| `chunks_per_source` | `1–3` (default `3`, OpenAPI) | Applies to `basic`/`fast` (~500 chars/chunk) & `advanced` (~800 chars/chunk), joined by `[...]`. Ignored on `ultra-fast`. *See doc conflicts below.* |
| `max_results` | `0–20` (default `10`) | Narrow with filters before raising above `10`. |
| `topic` | `general` (default), `news`, `finance` | `news` auto-enables `published_date`. `country` only works with `topic: "general"`. |
| `time_range` / `start_date` / `end_date` | `day`/`week`/`month`/`year` (`d`/`w`/`m`/`y`), `YYYY-MM-DD` | Filters by **publish date**, not last update. Undated pages are **kept** unless `filter_by_published_date: true`. |
| `include_published_date` | `boolean` (default `false`, **beta**) | Best estimate of publish/update date (`null` if undetectable). Auto-enabled when `topic: "news"`. |
| `filter_by_published_date` | `boolean` (default `false`) | Hard-drops out-of-window **and undated** results; also enables `include_published_date`. |
| `max_age_hours` | `-1`, `0`, `1–720` (default unset) | Cache freshness ceiling in hours (`0` = always live, `-1` = never live). **No extra credits**, adds latency. Free tier may return `434` under load. |
| `include_domains` / `exclude_domains` | string arrays (max `300` / `150`) | Default hard filter. Aug 2026 changelog: plain domains/subdomains only (no wildcards/regex/paths). *See conflict below.* |
| `include_domains_mode` | `restrict` (default), `prefer` | `prefer` boosts listed domains while still searching the open web. **`400` if set without `include_domains`.** |
| `language` | ISO 639-1 (`en`, `fr`, `zh-cn`) or name (`french`) | Soft boost by default. Write `query` in the same language. |
| `filter_by_language` | `boolean` (default `false`) | Hard-drops non-matching languages. **`400` if set without `language`.** |
| `exact_match` | `boolean` (default `false`) | Requires quoted phrases verbatim (bypasses synonyms); punctuation usually ignored inside quotes. May return empty. |
| `auto_parameters` | `boolean` (default `false`) | **Silent upgrade trap:** can auto-set `search_depth: "advanced"` (2 credits). Set `search_depth` manually to cap spend; `include_answer`, `include_raw_content`, `max_results` stay manual. |
| `safe_search` | `boolean` (default `false`) | All plans (Aug 2026). **Not supported on `fast` or `ultra-fast`.** |
| `include_raw_content` | `false`, `true`/`"markdown"`, `"text"` | Full page content per hit; inflates latency/tokens. Prefer Search → Extract. |
| `include_answer` | `false`, `true`/`"basic"`, `"advanced"` | LLM summary seed; never cite as a primary source. |
| `include_usage` | `boolean` (default `false`) | Adds `usage.credits` (may read `0` on `/extract`/`/map` before billing thresholds). |

### `POST /extract`

| Parameter | Values / Default | Notes |
|---|---|---|
| `urls` | string or array (`1–20` URLs) | `400` if empty, `>20`, or **all** URLs fail validation. |
| `extract_depth` | `basic` (default), `advanced`, `snapshot` | `basic`: **1 credit / 5 successful URLs**. `advanced` (tables, JS, embedded): **2 credits / 5 successful URLs**. Failed URLs are **free**. |
| `query` | string | Reranks chunks against query intent. |
| `chunks_per_source` | `1–5` (default `3`, ~800 chars/chunk) | **Requires `query`** (else ignored or errors). Pages smaller than budget return full content. |
| `format` | `markdown` (default), `text` | `text` may increase latency. |
| `timeout` | `1.0–60.0` s | Defaults: `10` s (`basic`), `30` s (`advanced`). |
| `include_images` / `include_favicon` / `include_published_date` / `include_usage` | `boolean` (default `false`) | `include_published_date` is beta. |

**HTTP 200 partial-failure contract:** Always inspect **both** `results[]` and `failed_results[]` (`{url, error}`), even on HTTP 200. All valid URLs can fail and still return `200` with `results: []`; output order is not guaranteed. Failed URLs are not billed, but successful URLs in the same batch are.

### `POST /map` · `POST /crawl` · `POST /research` · Snapshot (Beta)

- **`POST /map`** (key required): URL discovery only. Params: `url` (single), `instructions` (raises cost), `max_depth` (`1–5`, default `1`), `max_breadth` (`1–500`, default `20`), `limit` (default `50`), `select_paths`/`exclude_paths`/`select_domains`/`exclude_domains` (regex lists), `allow_external` (default `true`), `timeout` (`10–150` s, default `150` s), `include_usage`. Cost: **1 credit / 10 pages** (no `instructions`), **2 credits / 10 pages** (with `instructions`).
- **`POST /crawl`** (key required): Graph traversal + extraction. Same scope/depth/timeout params as `/map`, plus `extract_depth` (`basic`/`advanced`), `format` (`markdown`/`text`), `chunks_per_source` (`1–5`, **requires `instructions`**), `include_images`, `include_favicon`. **Cost = map cost + extract cost** (e.g., 10 pages, no instructions, `basic` = `1 + 2 = 3` credits; `advanced` = `1 + 4 = 5`). Always set `limit` explicitly.
- **`POST /research` & `GET /research/{request_id}`** (key required): Multi-step cited report. `POST` returns `201` (`request_id`, `status: "pending"`); poll `GET` (`202` pending/`in_progress`, `200` `completed`/`failed`), or pass `stream: true` for SSE. Params: `input` (required), `model` (`mini`: **4–110 credits**, `pro`: **15–250 credits**, `auto` default), `output_schema` (JSON schema with `properties`), `citation_format` (`numbered` default, `mla`, `apa`, `chicago`), `output_length` (`short`/`standard`/`long`, target not hard cap), `include_domains` (max 20, **soft preference** — differs from `/search`!), `exclude_domains` (max 20, hard blocklist), `files` (`.txt`/`.md`/`.json` base64 only; max 5 files, 80,000 words/file and combined).
- **Snapshot API (Beta, paid & PAYGO only):** Reproducible frozen index on `/search` (`search_depth: "snapshot"`) and `/extract` (`extract_depth: "snapshot"`) with `snapshot_id: "YYYYMMDD"` (string from `"20261024"` onward; numeric → `422`). Recommend header `X-Client-Name: <org>-<use-case>`. **10 RPM default** on each endpoint. `/search` allows `topic: "general"` only (`max_results` 1–20); `/extract` allows `format`, `include_images`, `query`, `chunks_per_source` (`1–5`). Unsupported params (e.g. `include_favicon`) → `400`. Missing URLs return `200` with `failed_results[].error = "URL not found in snapshot."` — never fetched live.

## Minimal Examples

```bash
# Search: prefer trusted docs, fresh cache for volatile pricing, cap cost at 1 credit
curl -s -X POST https://api.tavily.com/search \
  -H "Authorization: Bearer $TAVILY_API_KEY" -H "Content-Type: application/json" \
  -d '{
    "query": "Vercel Pro plan price per seat",
    "search_depth": "basic",
    "chunks_per_source": 3,
    "max_results": 8,
    "max_age_hours": 24,
    "include_domains": ["vercel.com"],
    "include_domains_mode": "prefer",
    "include_usage": true
  }'

# CLI: parallel batch search saved under .tavily/ + targeted extract
tvly search 'Rust 2024 edition release notes' 'tokio runtime changelog' --depth advanced --max-results 10 -o
tvly extract 'https://example.com/report' --query 'FY2026 guidance' --chunks-per-source 3 --extract-depth advanced --json
```

```json
// Extract HTTP 200 partial failure — check BOTH arrays
{
  "results": [{ "url": "https://ok.example/doc", "raw_content": "chunk 1 [...] chunk 2" }],
  "failed_results": [{ "url": "https://blocked.example/doc", "error": "Failed to retrieve content" }],
  "usage": { "credits": 1 },
  "request_id": "123e4567-e89b-12d3-a456-426614174111"
}
```

## Pricing, Credits & Rate Limits

Limits are **per organization** (or personal user) and shared across all API keys.

| Plan | Monthly Credits | Monthly Price | $/Credit | Plan RPM |
|---|---|---|---|---|
| Researcher (Free) | 1,000 | $0 | — | 100 |
| Project | 4,000 | $30 | $0.0075 | 1,000 |
| Bootstrap | 15,000 | $100 | $0.0067 | 1,000 |
| Startup | 38,000 | $220 | $0.0058 | 1,000 |
| Growth | 100,000 | $500 | $0.005 | 1,500 |
| Scale | *Not listed in `api-credits.md`* | *Not listed* | *Not listed* | 1,500 |
| PAYGO | Usage-based | — | $0.008 | 1,000 |
| Enterprise | Custom | Custom | Custom | Custom |

**Fixed endpoint RPM caps (same on every plan):** `/crawl` **100 RPM** · `/map` **100 RPM** · `/research` **20 RPM** · `/usage` **10 req / 10 min** · Snapshot `/search` & `/extract` **10 RPM** each.

## Errors & Traps

| Status | Meaning / Handling |
|---|---|
| `400` | Invalid request (`include_domains_mode` without `include_domains`, `filter_by_language` without `language`, >20 or all-invalid URLs on `/extract`, invalid snapshot params). |
| `401` | Missing/invalid key (expect `tvly-` prefix). |
| `403` | Unsupported URL on `/map` (or `X-Tavily-Orgid` mismatch). |
| `422` | Schema validation failed; inspect `detail[].loc` (e.g., numeric `snapshot_id`). |
| `429` | Rate limit hit; honor `Retry-After` header seconds (do not parse error prose). |
| `432` | Key limit or plan usage limit exceeded. |
| `433` | Pay-as-you-go limit exceeded (raise limit in dashboard). |
| `434` | **Flex tier capacity exceeded** — non-paying plans setting `max_age_hours` under load. Retry shortly or omit `max_age_hours` to read cache. |

- **Date-filter trap:** `time_range`/`start_date`/`end_date` match **publish date**, dropping evergreen/live pages (weather, prices, scores, status pages). Use `max_age_hours` instead.
- **Stale `TAVILY_API_KEY` overrides keyless mode:** Sending both `X-Tavily-Access-Mode: keyless` and `Authorization: Bearer ...` bills/limits the Bearer key (`keyless.md`). In local `tavily-mcp`, `IS_KEYLESS = !process.env.TAVILY_API_KEY` disables keyless whenever the env var is set. In `tvly` CLI, `TAVILY_API_KEY` overrides `~/.tavily/config.json` and `tvly logout` cannot unset it.
- **CLI browser-login limit:** `tvly login` (browser OAuth) routes through the MCP endpoint, which rejects some search, crawl, and research options; use an API key for full parity. Also never pass keys inline (`tvly login --api-key KEY` leaks to shell history) — use `TAVILY_API_KEY` or `--api-key -`.
- **`include_usage: true` reads `0`:** Extract bills per 5 URLs and Map per 10 pages, so sub-threshold calls can show `usage.credits: 0`.
- **PDF support (unverified on REST):** Official `docs.tavily.com` REST API references (`search.md`, `extract.md`, `best-practices-extract.md`, `faq.md`) document **no** PDF parser options, page caps, OCR fallback, or file-size limits. However, `tavily-mcp`'s `src/index.ts` description for `tavily_extract` mentions *"a long article or PDF"* (and third-party integrations like Haystack claim PDF URLs work). Do not rely on Tavily for bounded/OCR PDF guarantees; use Firecrawl `/scrape` or `/parse` instead.

## Official Doc Conflicts (Verified Dec 2026)

| Topic | Conflicting Sources | Ground Truth to Follow |
|---|---|---|
| Default `search_depth` & Extract mode | `docs.tavily.com/skill.md` recommends `basic` (1 credit) + Extract with `query`+`chunks_per_source`; `tavily-search/SKILL.md` (and `agents.md`) recommend `advanced` (2 credits) and full-page Extract by default. | Pick deliberately: `basic` for simple lookups/cost caps; `advanced` for niche, multi-facet, or fresh queries; Extract full pages unless isolating 1 fact from a long doc. |
| `chunks_per_source` ceiling | `docs/skill.md` states `1–5` across search/extract/crawl; `tavily-cli.md` says `--chunks-per-source` requires `fast`/`advanced` (stale pre-July 2026). | OpenAPI is authoritative: **`1–3`** on `/search` (`basic`/`fast`/`advanced`), **`1–5`** on `/extract` (w/ `query`) & `/crawl` (w/ `instructions`). Dec 2025 changelog's "500 chars" is superseded by OpenAPI's ~800 chars on `/extract`/`/crawl`/`advanced`. |
| `include_domains` wildcards/paths | `best-practices-search.md` shows `["*.com"]` and `["linkedin.com/in"]`. | Aug 2026 `changelog.md` explicitly states wildcards, regex, paths, queries, and fragments are **not supported** — pass plain hosts/subdomains. |
| `fast`/`ultra-fast` credit cost | `api-credits.md` lists only `basic` (1) and `advanced` (2). | `search.md` OpenAPI + Dec 2025 changelog confirm `fast` and `ultra-fast` cost **1 credit** each. |

## Sources

- https://docs.tavily.com/llms.txt · https://docs.tavily.com/skill.md · https://docs.tavily.com/agents.md · https://docs.tavily.com/changelog.md
- https://docs.tavily.com/documentation/api-reference/endpoint/search.md · https://docs.tavily.com/documentation/api-reference/endpoint/extract.md
- https://docs.tavily.com/documentation/api-reference/endpoint/map.md · https://docs.tavily.com/documentation/api-reference/endpoint/crawl.md
- https://docs.tavily.com/documentation/api-reference/endpoint/research.md · https://docs.tavily.com/documentation/api-reference/endpoint/research-get.md
- https://docs.tavily.com/documentation/best-practices/best-practices-search.md · https://docs.tavily.com/documentation/best-practices/best-practices-extract.md
- https://docs.tavily.com/documentation/api-credits.md · https://docs.tavily.com/documentation/rate-limits.md · https://docs.tavily.com/documentation/keyless.md
- https://docs.tavily.com/documentation/api-headers.md · https://docs.tavily.com/documentation/mcp.md · https://docs.tavily.com/documentation/tavily-cli.md
- https://docs.tavily.com/documentation/snapshot-api.md
- https://raw.githubusercontent.com/tavily-ai/skills/main/skills/core/tavily-search/SKILL.md · https://raw.githubusercontent.com/tavily-ai/skills/main/skills/core/tavily-search/references/setup.md
- https://raw.githubusercontent.com/tavily-ai/skills/main/skills/tasks/tavily-research/SKILL.md · https://raw.githubusercontent.com/tavily-ai/tavily-mcp/main/src/index.ts
