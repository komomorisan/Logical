# Firecrawl — Provider Manual

Verified as of Dec 2026
> **Companion guides:** [provider-routing.md](../provider-routing.md) · [query-craft-and-safety.md](../query-craft-and-safety.md) · [web-search SKILL.md](../../SKILL.md)

## Quick Profile

Firecrawl v2 (`https://api.firecrawl.dev/v2`) covers web search, JS-rendered scraping, document parsing, mapping, recursive crawling, autonomous data extraction (`/agent`), interactive browser sandboxes (`/interact`), specialized indexes (Research, Government, Developer), and the Alexandria third-party data-tool catalogue.

| Surface | URL / Package | Auth | Keyless? |
|---|---|---|---|
| REST API | `https://api.firecrawl.dev/v2` | `Authorization: Bearer fc-...` | `/search`, `/scrape`, `/parse`, `/scrape/{id}/interact` (+ cloud Research/Gov/Developer search). **Omit `Authorization` header entirely** — empty token → `401`. |
| Hosted MCP (keyless / key) | **`https://mcp.firecrawl.dev/v2/mcp`** (Streamable HTTP) | None or `Authorization: Bearer fc-...` | Exposes **`firecrawl_search`, `firecrawl_scrape`, `firecrawl_parse` only**. |
| Hosted MCP (OAuth) | **`https://mcp.firecrawl.dev/v2/mcp-oauth`** | Browser OAuth | Full tool surface (plan/team policy permitting). |
| Claude Web Connector | `https://mcp.firecrawl.dev/v2/mcp-search` | `claude.ai` connector | Authenticated. |
| CLI | `firecrawl-cli` (`firecrawl`, `--keyless` / `--anonymous` overrides stored creds) | `firecrawl login` or `FIRECRAWL_API_KEY` | `search`, `scrape`, `parse`, `interact` (+ cloud indexes). |
| SDKs | `firecrawl-py`, `firecrawl` (Node) | `api_key` / `FIRECRAWL_API_KEY` | Same endpoints as REST. |
| Self-host | `firecrawl/firecrawl` (**AGPL-3.0**) | Bring your own auth/TLS | Core scrape/crawl/map/search only; omits Fire-engine anti-bot, Agent, Interact, Alexandria *(feature delta cross-checked in secondary guides)*. |

> **Dec 2026 Removals (HTTP `410 Gone`):**
> - **v1 API** (`/v1/scrape`, `/v1/crawl`, `/v1/batch/scrape`, `/v1/search`, `/v1/map`, account, `/v1/deep-research`): removed for Free **Dec 10, 2026**; permanently shut down **Dec 17, 2026 15:00 UTC** (`HTTP 410 ENDPOINT_REMOVED`).
> - **`/extract`** (`POST /v1/extract`, `POST /v2/extract`, `GET .../extract/{id}`): removed for Free **Dec 10, 2026**; permanently shut down **Dec 17, 2026 15:00 UTC** (`HTTP 410`). Replace with `/v2/scrape` (`json` format), `/v2/batch/scrape`, or `/v2/agent` (`strictConstrainToURLs: true` for fixed URLs). Old `/extract` scraped full pages — pass `onlyMainContent: false` to match.
> - **`/v1/llmstxt`**: removed **Dec 10, 2026 15:00 UTC** (`HTTP 410`). Rebuild with `/v2/map` + `/v2/batch/scrape`.
> - **`GET /search/research/github` & `/research/github`**: removed **Nov 3, 2026** (`HTTP 410`). Use `/v2/search/developer`.
> - **`POST /v2/crawl/params-preview`**: deprecated **Dec 11, 2026** (send `prompt` directly to `POST /v2/crawl`).
> - **MCP `firecrawl_agent` & `firecrawl_agent_status`**: removed from hosted MCP & `firecrawl-mcp` 3.47.0 on **Dec 22, 2026**.

## When to Use / NOT Use

| Use Firecrawl when | Do NOT use Firecrawl when |
|---|---|
| JS-heavy SPAs, PDFs/DOCX/XLSX (URL `/scrape` or local `/parse`) with OCR, `maxPages`, and `bbox`/`markdownSpan` grounding | You only want cheap, fast reranked web snippets without risking provider auto-routing: `Not for bare low-cost snippets on social domains — use Tavily basic (or set excludeDomains)` |
| Free literature search (~43M PubMed/bioRxiv/medRxiv/arXiv abstracts) or US legal/regulatory search (`gov`) | Non-US statutory law (`gov` is US-only) or assuming no hits means no law exists |
| Pages behind clicks, forms, logins, pagination, or persistent profiles (`scrape` + `/interact`) | Running `/crawl`, `/map`, `/batch/scrape`, `/agent`, or Alexandria without an API key: `Not for keyless bulk ops — use an API key` |
| Structured JSON across unknown URLs (`/v2/agent`) or Alexandria typed records (SEC, podcasts, filings) | Scraping `linkedin.com`/`x.com`/`tiktok.com`/`instagram.com` expecting 1 credit: `Auto-routes to paid providers (5–40 credits)` |

## Core Endpoints & Specialized Indexes

### `POST /v2/search` & Specialized Indexes

`limit` applies **per source type** (`sources: ["web", "news"]` with `limit: 5` returns up to 10 items). Default `highlights: true` (`{ maxCharacters: 100..20000 }`; `false` returns plain snippets).

| Feature / Param | Values / Behavior | Cost & Limits |
|---|---|---|
| `sources` | `web` (default), `news`, `images`, `alexandria`, `papers` (string or `{type:"papers", from, to, sort, authors, categories}`) | `web`/`news`/`images`: **2 credits / 10 results** (rounded up; 11 → 4). `alexandria` discovery: **free** (on by default w/ key; disable domain matching via `domainTools: false`). |
| `categories` | `research` (website filter only!), `pdf`, `developer` (alone), `gov` (alone) | **`categories: ["github"]` was removed → `400`.** Use `developer` or `includeDomains: ["github.com"]`. |
| `includeDomains` / `excludeDomains` | Hostnames only (no protocol/path); exact overlap → `400` | `excludeDomains` overrides subdomains and blocks provider auto-routing inside `scrapeOptions`. |
| `date` vs `tbs` | `date: {from, to}` (`YYYY-MM-DD`, applies to `web`/`news`/`papers`) OR `tbs` (`qdr:h|d|w|m|y`, `cdr:1,...`, `sbd:1`) | **Mutually exclusive** — cannot combine `date` and `tbs`. |
| `lane` | `instant` (default), `ultra` | `instant`: 2 credits/10. `ultra`: `instant` + paid source prices (capped at **20 credits** for search itself). |
| `safe` | `boolean` (unfiltered if omitted) | On `/v2/agent`, SDK support pending — send via REST directly. |
| `enterprise` (ZDR) | `["zdr"]` (end-to-end) or `["anon"]` (anonymized) | `zdr`: **10 credits / 10 results**; `anon`: **2 credits / 10 results**. |
| **Research Index** | `sources: ["papers"]` or `GET /v2/search/research/papers`, `/{id}`, `/{id}/similar` (`similar`/`citers`/`references`), `/proteins` (`pmid:`, `pmcid:`, `doi:`, `arxiv:`) | **FREE.** **100 RPM** all plans. Daily: 1,000 (Free/PAYGO/Hobby/Std), 2,000 (Growth), Unlimited (Scale/Ent). `categories: ["research"]` is *not* the paper index! |
| **Government Index** | `categories: ["gov"]` (query only) or `GET`/`POST /v2/search/gov` (`jurisdiction`, `court`, `courtType`, `cites`, `domain`, `sources: ["gov"]` labels) | **FREE.** **300 RPM** all plans. Daily: 1,000 / 2,000 / Unlimited (same tiers). Verify issuer/effective status before citing law. |
| **Developer Index** | `categories: ["developer"]` (web shape) or `GET`/`POST /v2/search/developer` (`types`: `doc`/`issue`/`pull_request`/`readme`, `repos`, `sources`, `skills:"only"`, `language`, `min_stars`) | **NOT free:** **2 credits / 10 results** (rounded up). Keyless allowed (IP cap). Repo filters omit `doc` unless `sources` is set. |

Daily index-cap `429` body returns `code: "INDEX_DAILY_LIMIT"` (REST) or `index_daily_limit` (Alexandria), plus `limit`, `used`, `resetsAt` (`00:00 UTC`), and `Retry-After`. Per-minute Alexandria cap returns `index_rate_limit`.

### `POST /v2/scrape` · `POST /v2/batch/scrape` · `POST /v2/parse`

- **`maxAge` is in milliseconds** (`default: 172800000` = 2 days). **Cached scrapes still cost 1 credit per page** — caching improves speed, not cost.
- **Status layers:** API HTTP `200` + `success: true` only confirms Firecrawl ran. Always check `data.metadata.statusCode` (target HTTP status): `401`/`403`/`429` documents cost **0 credits**; `404`/`500` documents **still cost 1 credit** (+ option surcharges); no document returned = **0 credits** (exceptions: threat scan `2`, `checkPromptInjection` `5`, `lockdown` miss `1`).
- **Formats:** `markdown` (supports `includeLinks`, `includeImages`, `sourcePreference: ["markdown-direct","html-conversion"]` — `["markdown-direct"]` alone → `422 SCRAPE_MARKDOWN_NOT_AVAILABLE`), `html`, `rawHtml`, `rawBase64`, `screenshot` (24h URL), `links` (`includeText`), `emails`, `phoneNumbers`, `parse` (CSS rules), `json`, `images` (`enrich: dimensions|classification|file`, `dedupe: "visual"`), `branding`, `product`, `audio`/`video` (1h signed URL; 24h ZDR), `network`, `query`.
- **PDFs & `/v2/parse`:** Auto-detected on `/v2/scrape` (URL); use `POST /v2/parse` (multipart upload; hosted MCP uses 2-call `uploadRef` handoff) for local PDF/DOCX/XLSX/PPTX/ODT/EPUB/CSV/HTML/images. Parser config: `"parsers": [{"type":"pdf","maxPages":10,"mode":"auto","pages":true,"blocks":true,"pageMarkers":true}]` (`maxPages`: `1–10000`; `mode`: `auto` default, `fast` text-only, `ocr` force OCR; `pages`/`blocks`/`pageMarkers` add 0 credits). Cost: **1 credit / PDF page**. Files **>50 MB** fail `422 SCRAPE_UNSUPPORTED_FILE_ERROR` (non-retryable). `rawBase64`-only or `parsers: []` bills 1 credit flat if PDF **≤10 MB**, else **1 credit / page**. Check `metadata.numPages < metadata.totalPages` to detect truncation.
- **`POST /v2/batch/scrape`:** Shares `/scrape` RPM; default `maxConcurrency` = full team browser cap. **`ignoreInvalidURLs` defaults to `false`** (one bad URL returns `400`, no job created; pass `true` to skip & list in `invalidURLs`). Results retained 24 h; inspect failures via `GET /v2/batch/scrape/{id}/errors`.
- **Alexandria / Provider-routed URLs (AUTO-ROUTING CREDIT SURPRISE):** On `/scrape`, `/batch/scrape`, AND `/search` with `scrapeOptions` (even `sources: ["web"]`!), Firecrawl **automatically routes** these domains to paid third-party providers (first match wins, replacing the 1-credit base; `+4` `json` etc. still stack; `metadata.provider.creditsCost` & `.steps` report charges):
  - LinkedIn profile/company (root & `/about` only): **5–40 credits** (Data Legion base 5/10, FullEnrich 10, Apollo 11, Data Legion premium 40); posts/Pulse: **1–2 credits**.
  - Instagram profile: **8 credits** (21 fallback); posts/reels: **10 credits**.
  - TikTok video (`/@handle/video/id`): **10–30 credits** (+20 if transcript returned).
  - X / Twitter (`x.com`, `twitter.com`, `mobile.twitter.com`): **5 credits** (powered by xAI inference-backed lookup; `json` → 9).
  - Errors: `THIRD_PARTY_DATA_NOT_FOUND` (`404`, 0 credits), `THIRD_PARTY_DATA_UNSUPPORTED_URL` (`400`), `THIRD_PARTY_DATA_UNSUPPORTED_OPTION` (`400` — incompatible with `actions`, `profile`, `minAge`, `zeroDataRetention`, `lockdown`, `redactPII`), `THIRD_PARTY_DATA_TERMS_REQUIRED` (`requiresAction.url`). Note: `x-request-id` does **not** replay URL scrapes.

### `POST /v2/map` · `POST /v2/crawl` · `POST /v2/agent` · `/interact`

- **`POST /v2/map`** (key required): **1 credit / call** regardless of `limit`. Uses sitemap + SERP + cached crawls. Returns `sitemapFound` boolean (`sitemap: "only"` → fallback to `/crawl` if `false`). Ignores crawl-only params (`includePaths`, `maxDiscoveryDepth`, etc.) with a `warning`.
- **`POST /v2/crawl`** (key required): **Default `limit` is `10,000`!** Pre-flight check: explicit `limit` is checked against balance/overage (may shrink to remaining balance or `402`); *omitting* `limit` only checks **1 credit** up front and leaves `limit=10,000` intact while billing asynchronously per page — **always set `limit` explicitly.**
  - **`next` field trap:** Even when `"status": "completed"` (and `completed == total`), raw REST responses **>10 MB** still return `"next": "...?skip=N"`. Loop until `next` is absent/null (SDKs auto-paginate). Poll `GET /v2/crawl/{id}/errors` for failed fetches (24 h retention).
- **`POST /v2/agent`** (key required, REST/SDK/CLI only — removed from MCP Dec 22, 2026): Autonomous search/browse/extract (`model: "spark-2"`, optional `urls`, `schema`, `location: {country}` — `languages` rejected `400`!, `safe: true` REST-only, `maxCredits`). On budget stop: `status: "failed"`, `stopReason: "credit_limit_reached"`, optional `partial` + `partialSchemaValid` (continue via `threadId`). Cancel is cooperative (in-flight steps keep billing briefly).
- **`POST /v2/scrape/{scrapeId}/interact`:** Post-scrape browser sandbox (`prompt` = **7 credits/browser min**; Playwright `code`-only = **2 credits/browser min**; 1-min minimum, billed even on failure; ZDR adds **+2 credits/min**). Always call `DELETE /v2/scrape/{scrapeId}/interact` to release the browser slot and persist writable `profile` state.

## Minimal Examples

```bash
# Search avoiding auto-routed social billing, excluding stale v1 patterns
curl -s -X POST https://api.firecrawl.dev/v2/search \
  -H "Authorization: Bearer $FIRECRAWL_API_KEY" -H "Content-Type: application/json" \
  -d '{
    "query": "EU AI Act enforcement timeline 2026",
    "sources": ["web", {"type": "papers", "from": "2025-01-01", "sort": "date_desc"}],
    "date": {"from": "2026-01-01"},
    "excludeDomains": ["x.com", "twitter.com", "linkedin.com"],
    "limit": 5
  }'

# PDF scrape capped to 10 pages + layout blocks + CLI search-feedback refund (within ~2 min)
curl -s -X POST https://api.firecrawl.dev/v2/scrape \
  -H "Authorization: Bearer $FIRECRAWL_API_KEY" -H "Content-Type: application/json" \
  -d '{"url": "https://example.com/10k.pdf", "maxAge": 86400000, "parsers": [{"type":"pdf","mode":"auto","maxPages":10,"blocks":true}]}'

firecrawl search "react hooks" -o .firecrawl/s.json --json
# Send once within ~2 min to refund 1 of 2 credits (cap 100/team/UTC day):
if ID=$(jq -er 'select(any(.data[]; length > 0)) | .id' .firecrawl/s.json); then
  firecrawl search-feedback "$ID" --rating good --valuable-results "web:1" --silent &
fi
```

## Pricing, Credits, Concurrency & Rate Limits

USD prices from `firecrawl.dev/pricing` (monthly / annual-billed monthly equivalent); `billing.md` specifies credits, PAYGO (`$2 / 1,000 credits`, $5 increments), and concurrency.

| Plan | Price (Mo / Ann) | Credits/mo | Browsers | Queued | `/scrape` `/map` `/search` RPM | `/crawl` `/agent` RPM | `/interact` / `exec` RPM |
|---|---|---|---|---|---|---|---|
| Free / PAYGO | $0 (+ $2/1k PAYGO) | 1,000 | **2** | 50,000 | **10** | **2** | **2** / **10** |
| Hobby | $19 / $16 | 15,000 | 5 | 50,000 | 100 | 20 | 20 / 100 |
| Standard | $99 / $83 | 100,000 | 25 | 50,000 | 500 | 100 | 100 / 500 |
| Growth | $399 / $333 | 500,000 | 50 | 100,000 | 5,000 | 1,000 | 1,000 / 5,000 |
| Scale | $749 / $599 | 1,000,000 | 100 | 200,000+ | 10,000 | 2,000 | 1,500 / 7,500 |

**Queue timeout:** Max 48 h (queue wait counts against request `timeout`). **Status RPM:** `/crawl/status` & `/agent/status` = 500 (Free) to 500,000 (Scale). **Keyless:** IP/day dual cap (requests **and** credits → `429`). **One free team per account** (Smart Upgrade raises Free 1,000 → 1,500, auto-starts Hobby if exhausted).

**Scrape add-on surcharges (stack on 1-credit base):** `json`, `query`/`question`, `highlights`, `audio`, `video`, `checkPromptInjection`, `redactPII` (per PDF page too!): **`+4` credits/page each** · `zeroDataRetention`: **`+1` credit/page** · `lockdown` cache hit: **`+4`** (miss: `1`) · `proxy: "enhanced"` / `auto` escalation: **`+0`**.

## Feedback Refund Windows & Opt-Outs

- **`search-feedback`** *(sourced from official `firecrawl-search/SKILL.md`; `features/search-feedback.md` returned 404)*: First substantive feedback per search refunds **1 credit** (of 2). Must send within **~2 minutes**. Cap: **100 credits / team / UTC day** (stop when `dailyCapReached: true`). Entries are 1-indexed per group (`web:1`, `news:1`, `images:1`). Zero-effort payloads → `400`. Respect `FIRECRAWL_NO_SEARCH_FEEDBACK=1` (or `FIRECRAWL_DISABLE_SEARCH_FEEDBACK=1`) and `TEAM_OPTED_OUT`.
- **Alexandria feedback** (`firecrawl alexandria feedback`): Refunds **1 credit** within **20 minutes** of last Alexandria call (`FEEDBACK_WINDOW_EXPIRED` after); capped at **10 credits/website** and **100 credits/team** per UTC day. Respect `FIRECRAWL_NO_ENDPOINT_FEEDBACK=1`.

## Sources

- https://docs.firecrawl.dev/llms.txt · https://docs.firecrawl.dev/rate-limits.md · https://docs.firecrawl.dev/billing.md · https://www.firecrawl.dev/pricing
- https://docs.firecrawl.dev/mcp-server.md · https://docs.firecrawl.dev/mcp-server/keyless.md · https://docs.firecrawl.dev/mcp-server/tools.md
- https://docs.firecrawl.dev/migrate-to-v2.md · https://docs.firecrawl.dev/migrating-from-extract.md · https://docs.firecrawl.dev/migrating-from-llmstxt.md
- https://docs.firecrawl.dev/features/search.md · https://docs.firecrawl.dev/api-reference/endpoint/search.md
- https://docs.firecrawl.dev/features/scrape.md · https://docs.firecrawl.dev/advanced-scraping-guide.md · https://docs.firecrawl.dev/features/batch-scrape.md · https://docs.firecrawl.dev/api-reference/endpoint/batch-scrape.md
- https://docs.firecrawl.dev/features/map.md · https://docs.firecrawl.dev/features/crawl.md · https://docs.firecrawl.dev/api-reference/endpoint/crawl-get.md · https://docs.firecrawl.dev/api-reference/endpoint/crawl-post.md
- https://docs.firecrawl.dev/features/agent.md · https://docs.firecrawl.dev/features/interact.md · https://docs.firecrawl.dev/features/parse.md
- https://docs.firecrawl.dev/features/research.md · https://docs.firecrawl.dev/features/developer.md · https://docs.firecrawl.dev/features/gov.md · https://docs.firecrawl.dev/features/alexandria.md
- https://raw.githubusercontent.com/firecrawl/skills/main/skills/core/firecrawl/SKILL.md · https://raw.githubusercontent.com/firecrawl/skills/main/skills/core/firecrawl-search/SKILL.md · https://raw.githubusercontent.com/firecrawl/skills/main/skills/core/firecrawl-scrape/SKILL.md
- https://raw.githubusercontent.com/firecrawl/firecrawl/main/LICENSE
