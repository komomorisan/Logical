# SerpApi & Serper

Verified as of Dec 2026

> **Companion guides:** [provider-routing.md](../provider-routing.md) · [query-craft-and-safety.md](../query-craft-and-safety.md) · [web-search SKILL.md](../../SKILL.md)

Paired manual for **structured SERP APIs**: **SerpApi** (130+ vertical engines, official MCP/SKILL.md/CLI, Legal Shield) and **Serper** (fast, cheap prepaid Google-only SERP proxy — no official docs/MCP/SKILL.md).

---

## 1. At-a-Glance Comparison

| Dimension | SerpApi | Serper |
|---|---|---|
| **Primary surface** | Google, Bing, DDG, Baidu, Yahoo!, Yandex, Brave, Scholar, Maps, Flights, Hotels, Amazon, eBay, Walmart, YouTube, `extract`, `search_index` (alpha) — **130+ engines** (`SKILL.md`; `markdown-output.md` says "100+ APIs") | Google SERP proxy (web, images, videos, news, places, maps, reviews, shopping, scholar, patents, autocomplete, lens) + `scrape.serper.dev` *(third-party-documented)* |
| **Auth** | `api_key` query param (REST), `Authorization: Bearer <key>` (MCP, recommended), or `/{key}/mcp` path | `X-API-KEY` header *(third-party-documented; unverified on public `serper.dev`)* |
| **Keyless endpoint** | MCP connect / `tools/list` / `serpapi://engines*` resources need no key (`search` & App tools do) | `GET https://api.serper.dev/locations` (verified live — ~13 MB unfiltered JSON); `/health` *(third-party-documented)* |
| **Official AI tooling** | Hosted MCP (`mcp.serpapi.com`), `serpapi/skills` `SKILL.md`, `serpapi.com/llms.txt`, `serpapi-cli`, 10+ SDKs | **None** (`serper.dev/llms.txt` → **404**, `serper.dev/docs` → **404**; no official MCP/SKILL.md/SDK) |
| **Pricing model** | Monthly subscription: Free 250/mo; $25–$275+/mo (up to Cloud 54M); 1×/2×/4× speed multipliers | Prepaid packs (excl. tax): $50/50k → $3,750/12.5M (**6-month expiry**) |
| **Rate / throughput** | 50–100,000+ successful searches/hr (guaranteed hourly throughput by plan) | **50–300 QPS** by pack |
| **Caching** | **1-hour free cache** (exact query + params match); `no_cache=true` forces live crawl (1 credit) | Third-party docs claim **no caching** (unverified on official public pages) |
| **Legal / compliance** | U.S. Legal Shield ≤$2M on Production+ (U.S. courts only); ZeroTrace on Cloud 1M+ / Enterprise | B2B only; 1 account max; no Legal Shield; UK law; no published SOC 2/ISO/GDPR DPA *(third-party audit)* |

---

## 2. When SERP Beats Semantic Search (and When It Doesn't)

| Use SERP (`SerpApi` / `Serper`) | Use Semantic / AI-native or Direct Fetch instead |
|---|---|
| Exact Google rank/SERP features (`answer_box`, `knowledge_graph`, `peopleAlsoAsk`, sitelinks) | Conceptual discovery, long-form technical synthesis, or finding non-SEO indie blogs |
| Vertical structured records: flights, hotels, Maps phone/hours/GPS/reviews, Scholar citations, Amazon/eBay/Walmart/Shopping feeds, YouTube views, Jobs | Reading full docs/articles cleanly (use HTTP/Markdown fetch or dedicated extract API) |
| Strict lexical/ID probes: SKUs, CVEs, exact quoted strings, `site:` price checks, geo-targeted (`location`/`gl`/`hl`) local results | Unquoted fuzzy descriptions where embeddings outperform keyword ranking |
| Cross-engine verification (`google_light` + `bing` / `duckduckgo` on SerpApi) | High-volume open-ended RAG needing built-in passage reranking or citation-verified markdown |

### Hard Bans (`Not for X: use Y`)

- **Not for single-site retailer price verification via Shopping:** use `google_light` with `site:<domain>` (`google_shopping_light` aggregates third-party feeds that lag retailer sale prices).
- **Not for SerpApi key security in URLs:** use `Authorization: Bearer <key>` on `https://mcp.serpapi.com/mcp` (avoid `/{key}/mcp` unless client cannot send headers — leaks keys in URLs/logs).
- **Not for Serper canonical docs/schemas:** do not trust `api-evangelist/serper` as first-party (it is an independent community profile derived from the login-gated Playground JS).
- **Not for SerpApi `async=true` with live crawl or Ludicrous Speed:** never combine `async=true` + `no_cache=true`, and do not use `async=true` on Ludicrous Speed accounts.
- **Not for consumer apps / multi-account farming on Serper:** ToS restricts Serper to B2B and bans >1 account per user.
- **Not for raw HTML/JS-heavy extraction on Serper by default:** check dynamic credit cost (2, 6, or 10 credits on hard pages per third-party docs) vs dedicated extractors.

---

## 3. SerpApi

### 3.1 Endpoints, CLI, and Markdown Output

| Interface | Invocation / Endpoint | Notes |
|---|---|---|
| REST JSON | `GET https://serpapi.com/search.json?engine=google_light&q=...&api_key=...` | Default JSON; also `/search` (`output=json\|html\|md`) |
| REST Markdown | `GET /search.md?...`, `output=md`, or header `Accept: text/markdown` | YAML frontmatter + GFM tables; strips opaque tokens & tracking |
| Extract engine | `GET https://serpapi.com/search?engine=extract&url=...` | `mode`: `scrape` (default), `map`, `crawl`; obeys `robots.txt` |
| Hosted MCP | `https://mcp.serpapi.com/mcp` (Streamable HTTP, MIT, Python 3.13+) | Self-host: `uv run src/server.py`; local stdio: `.mcpb` or `uv run src/stdio.py` |
| CLI | `brew install serpapi/tap/serpapi-cli` | `serpapi account`, `serpapi login`, `serpapi search ... --jq ...` |

**Token savings with `output=md` (official `markdown-output.md`):** ~50% average, >90% on nested payloads — Google Search 150K→39K (74%), Google Shopping 361K→38K (90%), Google Hotels 202K→22K (89%), Apple Maps 494K→43K (91%), Amazon 191K→97K (49%), DuckDuckGo 32K→12K (64%), Bing Shopping 214K→103K (52%), Walmart 106K→68K (36%). Pair with `json_restrictor` for minimal payloads.

### 3.2 MCP Tools & Resources (`serpapi/serpapi-mcp`)

- **Primary tool `search`**: wraps all engines (defaults to `google_light` if `engine` omitted). `mode="compact"` strips metadata (~200 fewer tokens on JSON; leaves Markdown unchanged). Returns serialized JSON/Markdown in both text content and `structuredContent.result` (`isError: true` on failure).
  - Supports MCP 2026-07-28 **form elicitation** for missing required params; legacy clients receive an error listing missing params.
- **Secondary tool `extract`**: `params.url` (req), `mode` (`scrape`/`map`/`crawl`), `max_pages` (default 10, max 100), `include_markdown` (default `true` for scrape/crawl), `output`, `json_restrictor`. `mode="compact"` defaults to native Markdown. **1 credit per successfully extracted uncached page** on `crawl`.
- **Opt-in MCP Apps UI tools** (SEP-1865): `search_table`, `search_dashboard` (keep bulk SERP JSON out of model context on supporting hosts).
- **MCP Resources**: `serpapi://engines` (index) and `serpapi://engines/<engine>` (param schemas; supports engine-name prefix completion). No API key needed to list tools/resources.

```bash
# Auth check & MCP setup (header auth recommended over path auth)
serpapi account 2>&1 | head -1
claude mcp add --transport http serpapi https://mcp.serpapi.com/mcp \
  --header "Authorization: Bearer ${SERPAPI_KEY}"

# REST + Markdown output (prefer _light engines)
curl -G "https://serpapi.com/search.md" \
  --data-urlencode "engine=google_light" \
  --data-urlencode "q=MacBook Air M4 site:apple.com" \
  --data-urlencode "num=5" \
  --data-urlencode "api_key=${SERPAPI_KEY}"
```

```json
{"name": "search", "arguments": {"params": {"engine": "google_light", "q": "CVE-2026-1234", "num": 10}, "mode": "compact"}}
{"name": "search", "arguments": {"params": {"engine": "google_flights", "departure_id": "JFK", "arrival_id": "LAX", "outbound_date": "2026-12-30", "type": 2}, "mode": "compact"}}
{"name": "extract", "arguments": {"params": {"url": "https://example.com", "mode": "crawl", "max_pages": 2}, "mode": "compact"}}
```

### 3.3 Engine Selection & Response Key Traps

Always prefer `_light` engines when full widgets aren't needed (faster, cleaner JSON).

| Intent | Engine | Top-Level Result Key | Critical Nested Fields / Trap |
|---|---|---|---|
| General web (default) | `google_light` | `organic_results` | `.title`, `.link`, `.snippet` |
| Full SERP / KG / snippets | `google` | `organic_results` + widgets | `.knowledge_graph`, `.answer_box` |
| News / Images / Jobs | `google_news_light` / `google_images_light` / `google_jobs` | `news_results` / `images_results` / `jobs_results` | Prefer `_light` variants |
| Shopping / prices | `google_shopping_light` | `shopping_results` | Third-party feeds lag official sites; `.title`, `.price`, `.source` |
| Academic papers | `google_scholar` | `organic_results` | Citation count at **`.organic_results[0].inline_links.cited_by.total`** (NOT top-level) |
| Local business (single vs list) | `google_maps` | **`place_results`** OR **`local_results`** | Named place → `place_results`; category query → `local_results`. Check **both** keys! `.rating`, `.reviews` |
| Place reviews | `google_maps_reviews` | `reviews` | Two-step: grab `data_id` from `google_maps` first |
| Video | `youtube` | `video_results` | `.title`, `.link`, `.views`, `.length` |
| Stock / ticker | `google_finance` | **`summary`** (NOT `organic_results`) | `.price`, `.exchange`, `.currency` |
| Flights | `google_flights` | **`best_flights`** (NOT `organic_results`) | `.flights[].airline`, `.price`, `.total_duration` |
| Hotels | `google_hotels` | **`properties`** (NOT `organic_results`) | `.rate_per_night.extracted_lowest`, `.total_rate.extracted_lowest`; `sort_by=8` sorts by price |
| iOS App Store | `apple_app_store` | `organic_results` | Rating nested at `.organic_results[0].rating[0].rating` (float) + `.count` |
| Alt web / own index | `bing`, `duckduckgo`, `search_index` (alpha) | `organic_results` | Cross-check `google_light` + `bing` for high-confidence agreement |

### 3.4 Non-`q` Parameter Traps

| Engine | Required / Primary Param (NOT `q`) | Notes & Exceptions |
|---|---|---|
| `youtube` | `search_query` | Queryless filter feed works with `sp=...` passed unchanged |
| `youtube_music` (paginate) | `next_page_token` + `filter` | `compact` JSON strips `serpapi_pagination.next_page_token`; use `complete` when paginating |
| `amazon` | `k` (+ `amazon_domain`) | Category nodes can substitute for `k` |
| `ebay` | `_nkw` | Category IDs can substitute for `_nkw` |
| `walmart` | `query` | — |
| `apple_app_store` | `term` | — |
| `google_maps_reviews` | `data_id` | Obtained from prior `google_maps` call |
| `google_maps` (place lookup) | `place_id`, `data_cid`, or legacy `data` (`data_id`) | Coordinates alone do NOT identify a place; explicit `type=search` needs `q` |
| `google_flights` | `departure_id`, `arrival_id`, `outbound_date` | Add `return_date` for round-trip; `type=2` = one-way |
| `google_hotels` | `q` (or `property_token`) + `check_in_date` + `check_out_date` | Check-out must be after check-in; add `adults=2` etc. |
| `yelp` | `find_loc` | From `serpapi-mcp` README |
| `google_scholar_author` (cite) | `view_op=view_citation` + `citation_id` | No `author_id` needed |
| `google_shopping_light` (filter) | `shoprs` | Preserves `||` separators without `q` |
| `google_trends` (category) | `cat` | `cat=0` works for related queries/topics only; geo modes still require `q` |

### 3.5 Common Params, Caching, Errors & Doc Conflicts

- **Params:** `gl` (country, default `us`), `hl` (language), `location` (city string, overrides `gl`; lookup via `serpapi.com/locations-api`), `tbs` (`qdr:d` day, `qdr:w` week, `qdr:m` month, `qdr:y` year), `num` (`SKILL.md` default 20; 10 simple, 3 single-fact), `start` (prefer `serpapi_pagination.next` in `complete` mode), `json_restrictor`, `no_cache` (`false` default / `true` = live crawl, 1 credit), `zero_trace` (`false`/`true`), `async` (`false`/`true`, retrieve via Archive API).
- **Extract params:** `url`, `mode` (`scrape`/`map`/`crawl`), `max_pages` (default 10, max 100), `max_depth`, `include_subdomains`, `include_sitemap`, `prefetch_delay`, `timeout`, `include_markdown`, `device`, `no_cache`, `async`, `zero_trace`, `output`, `json_restrictor`.
- **Cache trap:** Identical query + all params return a **free cached result for 1 hour** (not counted toward monthly quota). Pass `no_cache=true` only when fresh live crawl is required (costs 1 credit).
- **HTTP 200 partial/empty trap:** `organic_results` can be **absent on HTTP 200** — empty results are NOT errors, and **still bill 1 credit** (same as 100-result responses). Widen query, drop quotes, add `tbs=qdr:y`, or switch engine.
- **Error codes:** `400` missing `q`/required param/`engine`; `401` invalid key (fix env var; **never retry-loop**); `403` account inactive/unauthorized; `429` hourly throughput hit or monthly quota exhausted (switch to `_light`, lower `num`, check dashboard).
- **Doc conflicts flagged (Dec 2026):**
  - `serpapi/skills` `rules/parameters.md` lags `serpapi.com/search-api.md`: lists `output` as `json`/`html` only (omits `md`), and labels `zero_trace` "Enterprise" whereas `search-api.md` and `/pricing` enable it on **Cloud 1M+** and Enterprise.

### 3.6 Pricing & Legal (`serpapi.com/pricing`, `serpapi.com/legal`)

Month-to-month, USD, billed only on successful uncached searches (cached/errored/failed = 0 credits). 7-day refund if ≤20% used. Downgrades roll remaining credits to Extra Credits.

| Plan | Price/mo | Searches/mo | $/1k eff. | Throughput/hr | Legal Shield | ZeroTrace | Priority Support |
|---|---:|---:|---:|---:|:---:|:---:|:---:|
| Free | $0 | 250 | — | 50 | No | No | No |
| Starter | $25 | 1,000 | $25.00 | 200 | No | No | No |
| Developer | $75 | 5,000 | $15.00 | 1,000 | No | No | No |
| Production | $150 | 15,000 | $10.00 | 3,000 | Yes | No | No |
| Big Data | $275 | 30,000 | $9.17 | 6,000 | Yes | No | No |
| Searcher | $725 | 100,000 | $7.25 | 20,000 | Yes | No | No |
| Volume | $1,475 | 250,000 | $5.90 | 50,000 | Yes | No | No |
| Infrastructure | $2,750 | 500,000 | $5.50 | 100,000 | Yes | No | No |
| Cloud 1M *(scales to Cloud 54M: $106,050/mo, 640k/hr)* | $3,750 | 1,000,000 | $3.75 | 110,000 | Yes | Yes | Yes |

- **Speed multipliers** (on base plan price): Best Effort **1×** · Ludicrous Speed **2×** (2.2× faster avg, 4.2× p99) · Ludicrous Speed Max **4×** (9.6% faster avg, 35.4% p99 vs Ludicrous).
- **Legal / ToS** (`serpapi.com/legal`, updated 2026-08-27, SerpApi, LLC, Austin, TX):
  - **U.S. Legal Shield:** up to **$2M** coverage on Production+ plans for scraping/parsing liability — strictly limited to claims under **U.S. state/federal law in a U.S. court**. Does **not** cover illegal downstream use (copyright/DMCA, IP, privacy, fraud, harassment, DoS, etc.).
  - Section 2 prohibits reproducing, reselling, or exploiting the Service without express written permission.

---

## 4. Serper

> **Provenance warning:** Serper publishes **no** official docs site (`serper.dev/docs` → **404**), **no** `llms.txt` (`serper.dev/llms.txt` → **404**), **no** public OpenAPI (`serper.dev/openapi.json` reported 404 by third-party probes), **no** official MCP server, and **no** official `SKILL.md` / SDK. **`github.com/api-evangelist/serper` is an independent third-party community profile** reconstructed from Serper's login-gated Playground JS bundle — **not** Serper's own documentation.

### 4.1 Officially Verified (`serper.dev`, `serper.dev/terms`, `serper.dev/signup`, `api.serper.dev/locations`)

- **Core claim:** 1–2s live Google SERP JSON API; no credit card required to sign up (`serper.dev/signup`). *(Note: the widely cited "2,500 free credits" figure is reported by `api-evangelist/serper`, NOT printed on `serper.dev/signup` or the extracted `serper.dev` snippet.)*
- **Keyless endpoint verified live:** `GET https://api.serper.dev/locations` returns canonical location JSON objects (`name`, `canonicalName`, `googleId`, `countryCode`, `targetType`). Unfiltered response is **~13 MB** — always filter (third-party docs show `?q=<term>&limit=25`).
- **Response keys shown on `serper.dev` homepage:** `knowledgeGraph`, `organic[]` (`title`, `link`, `snippet`, `sitelinks`, `date`, `position`), `peopleAlsoAsk[]`, `relatedSearches[]`, `news[]` (`date`, `source`, `imageUrl`), `places[]` (`latitude`, `longitude`, `rating`, `ratingCount`, `category`, `phoneNumber`, `website`, `cid`).
- **Prepaid pricing packs** (`serper.dev`, USD, excl. sales tax/VAT/GST; **valid for 6 months**, not recurring):

| Pack | Price | Credits | $/1k eff. | QPS Limit | Expiry |
|---|---:|---:|---:|---:|---|
| Starter | $50 | 50,000 | $1.00 | 50 QPS | 6 months |
| Standard | $375 | 500,000 | $0.75 | 100 QPS | 6 months |
| Scale | $1,250 | 2,500,000 | $0.50 | 200 QPS | 6 months |
| Ultimate | $3,750 | 12,500,000 | $0.30 | 300 QPS | 6 months |

- **Terms (`serper.dev/terms`, updated 2024-05-29):** Not affiliated with Google. **B2B only** (no consumer end-user services). **Max 1 account** per user. No mirroring as-is without value added; preserve copyright/attribution notices. **Refund:** 7 calendar days from first payment, <20% credits used. Mutual indemnification; liability capped at fees due/payable; **UK governing law**. No Legal Shield.

### 4.2 Third-Party-Documented Endpoints *(Unverified on Public Official Serper Docs)*

Source: `api-evangelist/serper` (Aug–Oct 2026) and `everyinfra.com` (Nov 2026), derived from Serper's login-gated `serper.dev/playground` SPA bundle:

- **Request style:** `POST`, `Content-Type: application/json`, header `X-API-KEY: <key>`, flat JSON body; result type is the **URL path**, not a body field.
- **Caching (unverified):** third-party docs claim nothing is cached (every request hits Google live).
- **`https://google.serper.dev/<type>` credit costs (third-party-documented):**
  - **1 credit:** `/search`, `/images` (2 when `num > 10`), `/videos`, `/news`, `/places`, `/reviews` (`cid`/`fid`/`placeId` + cursor `nextPageToken`), `/scholar`, `/patents`, `/autocomplete`.
  - **2 credits:** `/shopping`.
  - **3 credits:** `/maps` (`q`, `ll`, `placeId`, or `cid`), `/lens` (reverse image via `url`).
  - `everyinfra.com` also notes `product-reviews` in the Playground menu (account-dependent).
- **Webpage scrape:** `POST https://scrape.serper.dev` with `{url, includeMarkdown, includeImages, includeLinks, includeVideos}` — **2 credits typical; 6 or 10 for hard pages** (response reports credits consumed).
- **Health check:** `GET https://api.serper.dev/health` (keyless).

```bash
# Third-party-documented POST syntax (verify current contract in serper.dev/playground)
curl -sS -X POST "https://google.serper.dev/search" \
  -H "X-API-KEY: ${SERPER_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"q": "site:kubernetes.io PodDisruptionBudget", "gl": "us", "hl": "en", "num": 10}'

# Official keyless location lookup (always query-filter or stream; raw payload ~13 MB)
curl -sS "https://api.serper.dev/locations?q=Austin&limit=5"
```

---

## 5. Sources

- **SerpApi (official):** [SKILL.md](https://raw.githubusercontent.com/serpapi/skills/master/skills/serpapi-web-search/SKILL.md) · [rules/ENGINES.md](https://raw.githubusercontent.com/serpapi/skills/master/skills/serpapi-web-search/rules/ENGINES.md) · [rules/parameters.md](https://raw.githubusercontent.com/serpapi/skills/master/skills/serpapi-web-search/rules/parameters.md) · [serpapi-mcp](https://github.com/serpapi/serpapi-mcp) · [llms.txt](https://serpapi.com/llms.txt) · [search-api.md](https://serpapi.com/search-api.md) · [markdown-output.md](https://serpapi.com/markdown-output.md) · [extract-api](https://serpapi.com/extract-api) · [search-engine-apis](https://serpapi.com/search-engine-apis) · [pricing](https://serpapi.com/pricing) · [legal](https://serpapi.com/legal)
- **Serper (official):** [serper.dev](https://serper.dev/) · [signup](https://serper.dev/signup) · [terms](https://serper.dev/terms) · [api.serper.dev/locations](https://api.serper.dev/locations) *(verified 404: `serper.dev/llms.txt`, `serper.dev/docs`)*
- **Serper (third-party / community — NOT official):** [api-evangelist/serper](https://github.com/api-evangelist/serper) · [serper-llms.txt](https://raw.githubusercontent.com/api-evangelist/serper/refs/heads/main/llms/serper-llms.txt) · [serper-mcp.yml](https://raw.githubusercontent.com/api-evangelist/serper/refs/heads/main/mcp/serper-mcp.yml) · [serper-conformance.yml](https://raw.githubusercontent.com/api-evangelist/serper/refs/heads/main/conformance/serper-conformance.yml) · [serper-webpage-scrape-api-openapi.yml](https://raw.githubusercontent.com/api-evangelist/serper/refs/heads/main/openapi/serper-webpage-scrape-api-openapi.yml) · [serper-conventions.yml](https://raw.githubusercontent.com/api-evangelist/serper/refs/heads/main/conventions/serper-conventions.yml) · [everyinfra.com Nov 2026 audit](https://everyinfra.com/en/blog/serper-api-docs-key-alternative)
