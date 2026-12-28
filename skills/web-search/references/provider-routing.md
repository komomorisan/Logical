# Search Provider Routing & Late-2026 Matrix

*Verified as of Dec 2026.* Use this sheet to pick the right search/extract tool, avoid inverted query styles, and dodge silent HTTP 200 and date traps. For exact parameters, SDK traps, and limits, load **only the 1 matching manual** in [./providers/](./providers/).

---

## 1. Intent → First-Choice Provider Routing

Keep routing simple: an 8-intent table beat a 900-line heuristic router in `hermes-web-search-plus` v5.0 (nDCG@5 `0.672 → 0.703`, p95 `3313ms → 1870ms`).

| Intent / Job | First Choice (if configured) | Good Backup | Avoid as Primary |
|---|---|---|---|
| **Exact literal / CVE / error code / SKU / quote** | Brave, Serper/SerpApi, You.com, Parallel (`fast`/`basic`), Tavily (`exact_match: true`) | Keenable (with `"quotes"`) | Exa unquoted (`EN gold@3=0.5`, `ZH=0.0` in Oct 2026 eval) |
| **Library / framework docs (current API)** | **Context7** (`resolve-library-id` → `query-docs`) | Exa `lite`/`auto` or Keenable + `site:` | General SERP / undated blogs |
| **Semantic / concept / "official answer page"** | Exa (`auto` / `lite`), Keenable (`pro`), Parallel (`fast` / `advanced`) | Tavily (`basic`), Brave (`llm-context`) | Bare 2-word BM25 queries |
| **Recent news / fast-moving events** | Perplexity (`/search` `fast`/`web`), Exa (`category: "news"` + `startPublishedDate`), You.com | Brave (`freshness: pd\|pw`), Tavily (`topic: "news"`) | `maxAgeHours: 0` on Exa news (8.4s live re-crawl!) |
| **Academic / papers / citations** | **AlphaXiv** (arXiv full text), **OpenAlex**, **Semantic Scholar**, Firecrawl Research Index (`sources: ["papers"]`) | Exa (`category: "publication"`), Perplexity (`fast`) | Parallel (`64–66%` Scholar on NEEDLE Dec 2026), Google SERP alone |
| **Live prices, flights, local, reviews, rankings** | **SerpApi** (`_light` engines), **Serper** | Brave (`grounding.map` / local) | Semantic-only indexes |
| **Static page / clean Markdown fetch** | Direct HTTP (`Accept: text/markdown`) → Browserbase Fetch / Keenable `/v1/fetch` / Linkup `standard` | Tavily `/extract`, Jina `r.jina.ai` | Headless browser / TinyAgent |
| **JS-heavy SPA / empty HTML shell** | **TinyFish** Fetch, **Firecrawl** `/v2/scrape`, **Jina** (`X-Engine: browser`), **Parallel** Extract (`fast`) | Linkup Fetch (`renderJs: true`), Tavily (`advanced`) | Keenable Fetch (`422`), Browserbase Fetch (static only!) |
| **Interactive clicks, forms, logins, pagination** | **Firecrawl** `interact`, **Parallel** Extract (`advanced`), **TinyFish** Agent | Scoped browser agent | Plain HTTP / Markdown fetch |
| **Site map / recursive crawl / PDF OCR** | **Firecrawl** (`/v2/map`, `/v2/crawl`, PDF `maxPages`), **Tavily** (`/map`, `/crawl`) | Linkup Fetch (≤100 MB PDF), Jina OCR (`40×` tokens!) | Single-page fetchers without crawl |
| **Privacy / self-hosted / zero-API-cost** | **SearXNG** (self-hosted, `format: json`), **Firecrawl** (AGPL-3.0 self-host) | Keyless MCP tiers (never send secrets!) | Sending PII to public keyless tiers |
| **Point-in-time frozen web (evals / backtests)** | Exa `snapshotAsOf`, Keenable `query_time`, Tavily `snapshot`, Parallel `as_of`, Linkup `Rewind` | Perplexity `snapshot_as_of` (50 total cap!) | Live `published_after` (not an upper bound) |

---

## 2. Inverted Query Styles (Never Send One Format Blindly)

| Provider | What Its Retriever Expects | What Breaks It |
|---|---|---|
| **Exa** | Natural-language description of the ideal page + `objective` | Bare 2–3 word bags; negative phrasing (`"avoid blogs"`); `query`-only tool schema |
| **Keenable** | Natural-language page description in `query` + 2–3 sentence `objective` (**retrieval reads `query` only!**) | Dropping core terms out of `query` into `objective`; putting field labels/newlines in `objective` |
| **Parallel** | **Two distinct fields:** goal-style `objective` + 1–3 short 3–6-word `search_queries` | Sending identical text in both fields; quotes or path `site:` inside MCP `search_queries` |
| **Tavily** | Search-engine terms (`<1,500` chars) split per sub-question | Pasting full multi-part prompt; `exact_match: true` for broad discovery |
| **Linkup** | `flash`/`fast`: short keywords · `standard`/`deep`: imperative retrieval plan (*First… Then…*) | Instruction prompts on `flash`/`fast`; asking `standard` to discover-then-scrape |
| **Brave** | Lexical terms + operators (`site:`, `filetype:`, `intitle:`, uppercase `AND`/`OR`/`NOT`) | Literal `\n` in inline Goggles (returns HTTP 200 and silently does nothing!) |
| **Perplexity** | String or array of 1–5 query reformulations (Search API `/search`) | ISO `YYYY-MM-DD` date filters (HTTP 400 — requires `MM/DD/YYYY`!) |
| **SerpApi** | `_light` variants + `mode="compact"`; engine-specific query key (`k`, `term`, `search_query`, `data_id`) | Always passing `q` across non-Google engines |
| **Context7** | `resolve-library-id` → **one concept per `query-docs`** call + separate `version` param | Multi-topic queries or embedding version inside `libraryId` |

---

## 3. Silent Traps Across Providers

1. **HTTP 200 masks partial or total failure:** Inspect `statuses[]` (Exa `/contents`), `results[].error` (Keenable `/v1/fetch`, `pplx content snippets`), `failed_results[]` (Tavily `/extract`), `errors[]` (Parallel `/v1/extract`), and missing `organic_results` (SerpApi).
2. **Cache age ≠ publish recency:** `maxAgeHours` (Exa/Tavily) and `maxAge` (Firecrawl — **milliseconds**, default 2 days!) control crawl cache freshness, **not** publication date. Conversely, `published_after` / `fromDate` / `time_range` **drop undated evergreen docs, pricing, and specs**.
3. **Keyless ≠ full capability:** Only **Keenable** exposes both Search and Fetch keyless on REST/MCP (IP-shared limits, no SLA). Exa, Tavily, Firecrawl, Parallel, You.com (`/mcp/free`: 100 QPD), and Jina (`r.jina.ai` only: 20 RPM) cap or restrict keyless endpoints; **Linkup** has no keyless endpoint. Never send secrets/PII to keyless endpoints.
4. **Cheaper/faster tier ≠ cheaper per task:** In Artificial Analysis (Aug 2026), Exa `fast` vs `auto` drove **11.2 vs 9.37 searches/task** (~392k vs ~299k tokens, **$0.16 vs $0.13** total). In `cloro-dev` (Nov 2026), stronger snippet indexes needed **4.6–5.6** DSQA searches vs **7.9–9.6** for weaker APIs. Always budget total task cost (tools + tokens — tools were **~70%** of serving cost in *Hydra* `arXiv:2612.35149`).
5. **Synthesized prose ≠ source proof:** Brave `answers`, Perplexity Agent API, You Answer/Research, Kagi FastGPT, and AlphaXiv default `get_paper_content` (use `fullText: true`!) return model-generated text — treat as **leads only**, verify counts/quotes against fetched primary pages.
6. **Dec 2026 breaking changes:** Firecrawl v1 & `/extract` **removed Dec 17, 2026 (HTTP 410)**, `categories: ["github"]` removed, & `firecrawl_agent` removed from hosted MCP (**Dec 22, 2026**); Perplexity Sonar Chat Completions ended **Sep 27, 2026**; Exa `/findSimilar` deprecated, `highlightScores` removed (**May 1, 2026**), & `category: "tweet"` HTTP 400 (**Jul 23, 2026**); You.com `POST /v1/contents` → `/v1/extract` (**Nov 16–17, 2026**) & `knowledge: "core"` → `{mode}` (**Nov 19, 2026**); Linkup `maxResults` default **20 → 10 (Dec 1, 2026)** & `js-mcp-server` archived; OpenAlex replaced `mailto` polite pool with API keys (**Feb 2026**) & switched refill off midnight UTC (**Dec 16, 2026**); Semantic Scholar `/paper/search` capped `offset + limit <= 1,000`; Keenable `GET /v1/fetch/public` sunsetting **2027-03-01**.

---

## 4. Provider Capability & Pricing Snapshot (Dec 2026)

*Prices are public list rates per 1k calls/URLs at verification time; verify before high-volume spend.*

| Provider | Search | Extract | JS / Crawl / Research | Base Search $/1k | Free / Keyless | Manual |
|---|---|---|---|---|---|---|
| **Keenable** | Semantic + ops | MD (no JS) | Time Machine, `SELECT`, Monitors | $4 (100k free/mo) | Keyless REST + MCP | [keenable.md](./providers/keenable.md) |
| **Exa** | Neural + `auto`/`lite` | Yes (JS/PDF) | `/agent`, `outputSchema`, Snapshot | $4 `lite` / $7 `auto` / $12 `deep` | Keyless MCP subset | [exa.md](./providers/exa.md) |
| **Parallel** | `objective` + kw | JS + `advanced` | Task API, `Decisions`, Lookback | $1 `turbo`/`fast` / $5 `basic`/`adv` | Keyless MCP subset | [parallel.md](./providers/parallel.md) |
| **Tavily** | Reranked chunks | Yes (`advanced` JS) | `/map`, `/crawl`, `/research`, Snapshot | 1 cr `basic` / 2 cr `adv` ($0.005–0.008/cr) | 1k cr/mo; keyless subset | [tavily.md](./providers/tavily.md) |
| **Firecrawl** | Web + free papers/gov (+ dev 2 cr/10) | JS + actions + PDF | `/map`, `/crawl`, `/agent`, `interact` | 2 cr/10 res | Keyless MCP subset; 5 free agent/d | [firecrawl.md](./providers/firecrawl.md) |
| **Linkup** | kw (`flash`/`fast`) + plan | JS + ≤100 MB PDF | `/research`, `/tasks`, Rewind | $5 `std` / $50 `deep` | $20/mo work email; no keyless | [linkup.md](./providers/linkup.md) |
| **Brave Search** | Independent 40B+ | `llm-context` chunks | Goggles, Answers (stream) | $5 (50 RPS) | $5/mo credit (card) | [brave-search.md](./providers/brave-search.md) |
| **Perplexity** | `/search` (`web`/`fast`) | `/v1/context` ($1/1k) | Agent API, Time Machine, Monitors | $1 `fast` / $5 `web` | No | [perplexity.md](./providers/perplexity.md) |
| **Jina AI** | `s.jina.ai` (keyed) | `r.jina.ai` JS + OCR | `jina-decision-v1`, Embeddings/Rerank | Token bundles ($0.05/1M) | `r.jina.ai` 20 RPM keyless | [jina.md](./providers/jina.md) |
| **You.com** | Unified web + news | `you-extract` ($0.90/1k) | Answer, Research, Finance Research | $5 (+$1 live full-page) | `/mcp/free` 100 QPD | [you-com.md](./providers/you-com.md) |
| **SerpApi / Serper** | Google/130+ SERP | `serpapi-mcp` `extract` / `scrape.serper.dev` | `output=md`, Flights, Hotels, Scholar, Maps | Serper $0.30–1 / SerpApi ~$9–25 | SerpApi 250/mo | [serpapi-and-serper.md](./providers/serpapi-and-serper.md) |
| **Kagi / SearXNG** | Aggregated / 262 engines | Kagi Extract $4/1k | Kagi Lenses, Small Web / Self-host | Kagi $12 / SearXNG $0 | Small Web RSS / Self-host | [kagi-and-searxng.md](./providers/kagi-and-searxng.md) |
| **TinyFish / Browserbase** | TinySearch | TinyFetch (JS) / BB Fetch (static auth) | TinyAgent / BB browsers | Tiny $5 (Hobby free) / BB $5 | Hobby / 1k mo free | [fetchers-tinyfish-browserbase.md](./providers/fetchers-tinyfish-browserbase.md) |
| **Docs & Papers** | Context7, AlphaXiv, OpenAlex, S2 (Ai2 Asta MCP) | Full text / snippets | Citations, SPECTER2, OQL | Free–$1/1k (varies) | Free tiers w/ caps | [docs-and-papers.md](./providers/docs-and-papers.md) |

---

## 5. Independent Benchmarks Snapshot (Dec 2026 — Treat Vendor Benchmarks Separately)

- **Artificial Analysis Search Index** (independent; 1,700 tasks = 900 DSQA + 200 BC + 600 AA-Omni, snippets-only, fetched 2026-12-28): Octen **86** ($0.037/task) · Epochal **85** ($0.041) · Perplexity `pplx` **84** ($0.045, 10.1s) / `fast` **83** ($0.018) · Parallel `adv` **83** ($0.030) / `fast` **82** (**$0.014**) · Keenable `pro` **83** ($0.040) / `realtime` **82** · Exa `lite` **82** ($0.032) · Brave LLM Context **75** ($0.079) · OpenAI Web Search **74** ($0.050) · You.com **74** ($0.067) · Model-only **33**.
- **`cloro-dev` Agent Track** (open benchmark, Nov 2026; 2,024 multi-step Qs, snippets-only, *vendor-run by cloro*): Parallel **70.0%** (2.6s) ≈ Keenable **69.5%** (0.3s) > Exa **65.9%** (0.5s) > Perplexity **63.4%** (0.3s) > cloro 52.4% > Brave 47.5% > Tavily 46.9% > Firecrawl 44.7% > You.com 41.3%. Notice Firecrawl's 14 pp gap between *Correct* (58.7%) and *Correct & Supported* (44.7%).
- **Keenable NEEDLE** (vendor-run, 2026-12-28, 2,000-char snippet cap): unique-URL share is **1–10% per engine** — corroborating across **2 distinct indexes** (Parallel REST/MCP/Vercel = 1 index!) beats querying the same engine twice.
- **Fallback & circuit-breaker pattern** (distilled from `web-search-plus` v5.0 & `search-toolkit`): hedge at p75 latency (min `2.5s`, max 2 concurrent); bench `401`/`403` auth 5m–24h, `402`/credit exhaustion 30m–24h, `429` by `Retry-After` (cap 30–60s); **never** blame an API key for a target site's `403`/`404`/`451`/challenge shell.

---

## Connected Context

- [query-craft-and-safety.md](./query-craft-and-safety.md) — Query craft, temporal traps, SSRF, DLP, prompt-injection defense, pre-emit checks.
- Sibling skills *(optional when installed together)*: [research](../../research/SKILL.md) (multi-source synthesis + citation ledger) · [deep-research](../../deep-research/SKILL.md) (parallel multi-agent lanes) · [logical](../../logical/SKILL.md) (`internet-and-search.md`, `research-protocol.md`, `mcp-usage.md`).
