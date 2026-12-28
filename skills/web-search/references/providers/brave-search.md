# Brave Search API

Verified as of Dec 2026

> **Companion guides:** [provider-routing.md](../provider-routing.md) · [query-craft-and-safety.md](../query-craft-and-safety.md) · [web-search SKILL.md](../../SKILL.md)

First-party, non-scraper web search infrastructure backed by Brave's independent index (**40B+ pages**, 100M+ pages added/refreshed daily; note older Brave pages still read `30B+` or `35B+`). Base URL: `https://api.search.brave.com/res`. No official SDK exists—use REST, [`brave-search-cli`](https://github.com/brave/brave-search-cli), [`brave-search-mcp-server`](https://github.com/brave/brave-search-mcp-server), or the [OpenAPI 3.1 spec](https://api-dashboard.search.brave.com/openapi.json).

## 1. Endpoint & Surface Matrix

| Endpoint | Method | Purpose | Key Caps / Defaults | Plan / Pricing |
| --- | --- | --- | --- | --- |
| `/res/v1/llm/context` | `GET`/`POST` | **Default for agents/RAG.** Single search returning pre-extracted text, tables, code, JSON chunks | `count` 1–50 (`20`), `maximum_number_of_urls` 1–50 (`20`), `maximum_number_of_tokens` 1024–32768 (`8192`), `per_url` 512–8192 (`4096`) | Search: `$5.00/1k` reqs, 50 RPS |
| `/res/v1/web/search` | `GET`/`POST` | Human SERP: web, news, videos, discussions, FAQ, infobox, locations, rich hint, `schemas` | `count` 1–20 (`20`), `offset` 0–9 (`0`), `extra_snippets` up to +5 (6 total) | Search: `$5.00/1k` reqs, 50 RPS |
| `/res/v1/chat/completions` | `POST` | OpenAI-compatible synthesized answers (`base_url="https://api.search.brave.com/res/v1"`). Single-search or iterative research | **1 `user` message only.** `stream` defaults `true`. `model`: `brave`/`brave-pro` (currently identical output) | Answers: `$4.00/1k` queries + `$5/1M` in + `$5/1M` out, 2 RPS |
| `/res/v1/news/search` | `GET`/`POST` | Dedicated news index; supports `freshness` and Goggles | Separate endpoint from web news block | Search: `$5.00/1k` reqs, 50 RPS |
| `/res/v1/videos/search` | `GET`/`POST` | Video search | — | Search: `$5.00/1k` reqs, 50 RPS |
| `/res/v1/images/search` | `GET` | Image search | — | Search: `$5.00/1k` reqs, 50 RPS |
| `/res/v1/local/place_search` | `GET` | Geographic POIs (200M+ locations) | — | Search (plan-gated) |
| `/res/v1/local/pois` / `descriptions` | `GET` | Hydrate ephemeral POI `id`s (~8h TTL) from `web/search` | Max `20` `ids` per call | Search (plan-gated) |
| `/res/v1/web/rich` | `GET` | Fetch 3rd-party structured card (weather, stocks, FX, sports, crypto, calc) via `rich.hint.callback_key` | Requires `enable_rich_callback=true` on `web/search` | Search (plan-gated; attribution may apply) |
| `/res/v1/suggest/search` | `GET` | Query autocomplete | — | Autosuggest: `$5.00/10k` reqs, 100 RPS |
| `/res/v1/spellcheck/search` | `GET` | Spellcheck | — | Spellcheck: `$5.00/10k` reqs, 100 RPS |
| `/admin/v1/*` | `GET` | Read-only usage & key export (`usage`, `api_keys`, `admin_keys`, `me`) | Separate admin key (cannot search) | Default `Api-Version: 2026-12-07` |

**No arbitrary URL fetch:** Brave never fetches a caller-supplied URL. To read more from a result, use `extra_snippets` (Web Search) or `/res/v1/llm/context` (query-level extraction).

## 2. Authentication, Keyless Payments & Pricing

- **API key header:** `X-Subscription-Token: bsk_live_...` (up to 50 active keys/org; scoped per API and plan). `/res/v1/chat/completions` also accepts `Authorization: Bearer <key>`.
- **Monthly credits & card gate:** Every plan includes **`$5/mo` free credits**, and **a credit card is required** (Stripe-processed; prepaid draw-down beyond credit).
- **Keyless agent micropayments (x402):** `https://search.agent.s.brave.app` mirrors `GET`/`HEAD` paths (`405` on `POST`/others) without an account or key. Pays USDC on Base (`eip155:8453`), currently `5000` base units (`$0.005/req`; `402 Payment Required` returns authoritative price). Covers web, `llm/context`, news, video, image, place, POIs, descriptions. **Excludes** Answers, Autosuggest, Spellcheck. Note: on-chain payments are public and permanent on Base.
- **Privacy & ZDR:** Standard plans retain **search query logs for up to 90 days** (billing, troubleshooting, abuse prevention); account data retained 12 mo post-deletion (support 6 yrs). **Full-funnel Zero Data Retention (ZDR) is Enterprise-only** (subject to legal obligations). Brave treats API query data as non-personal under its DPA and excludes it; customer remains responsible for end-user notices under ToS.

## 3. Query Parameters, Limits & Sizing

> **Doc conflict — `q` length limit:** Official `brave-search-skills` `SKILL.md` files (`web-search`, `llm-context`) state **1–400 chars / max 50 words**, whereas the API reference and LLM Context docs state **1–600 chars / max 75 words**. Stay ≤400 chars and ≤50 words when portability matters.

### `llm/context` Essentials & Sizing

Keep `count`, `maximum_number_of_urls`, and `maximum_number_of_tokens_per_url` at defaults; scale only `maximum_number_of_tokens`:

| Task Shape | `maximum_number_of_tokens` | Notes |
| --- | --- | --- |
| Simple factual lookup | `2048` | Lowest inference footprint |
| Standard agent/RAG call | `8192` *(default)* | Range `1024–32768` |
| Complex multi-aspect research | `16384` | Higher downstream LLM cost |

Other key `llm/context` parameters:
- `context_threshold_mode`: `strict` | `balanced` | `lenient` *(default when `null`)* | `disabled`.
- `safesearch`: `null` (no filtering, **except** local recall stays `strict`) | `off` | `moderate` | `strict`. (On `web/search` and `answers`, default is `moderate`.)
- `enable_local`: `null` *(auto-detect from `X-Loc-Lat`+`X-Loc-Long` or `X-Loc-City`; coarse `X-Loc-Country`/`State`/`Postal-Code` alone do NOT trigger it)* | `true` | `false`. **Cap trap:** `maximum_number_of_urls` bounds `grounding.generic` only; `grounding.map` can return up to 100 places.
- `enable_source_metadata=true`: adds `site_name`, `favicon`, `thumbnail`, `description`, and `fetched_content_timestamp` to `sources[url]`. (`include_fetch_metadata=true` adds only `fetched_content_timestamp`.)
- `sources[url].age`: 4-element fixed array `[full_date, "YYYY-MM-DD", relative_age, iso_8601_timestamp]`; empty/omitted if unknown. Snippets may mix plain text and JSON-serialized tables/code.

### `freshness` & Search Operators

- **`freshness` values:** `pd` (≤24h), `pw` (≤7d), `pm` (≤31d), `py` (≤365d), or `YYYY-MM-DDtoYYYY-MM-DD`. Since `2026-07-31`, `llm/context` also applies `freshness` to injected news items.
- **Operators** *(documented by Brave as **experimental**)*: `site:domain.com`, `ext:pdf`, `filetype:pdf`, `intitle:term`, `inbody:"phrase"`, `inpage:term`, `lang:`/`language:` (ISO 639-1), `loc:`/`location:` (ISO 3166-1 alpha-2), `+term`, `-term`, `"exact phrase"`, **uppercase** `AND` / `OR` / `NOT`.
- **Fallback default mismatch:** `operators` defaults `true` on both endpoints, **but `operators_fallback` defaults `true` on `llm/context` and `false` on `web/search`**. Inspect `query.search_operators` and `search_operators_fallback` when strict operator enforcement matters.

### Location Headers Priority

`X-Loc-Lat` + `X-Loc-Long` always override text headers (`X-Loc-City`, `X-Loc-State`, `X-Loc-State-Name`, `X-Loc-Country`, `X-Loc-Postal-Code`). Send text headers only when coordinates are unavailable. (`web/search` also accepts `X-Loc-Timezone`.)

## 4. `answers` (`/res/v1/chat/completions`) Constraints

| Mode / Param | Rule | Error / Trap |
| --- | --- | --- |
| `messages` | Exactly **1** message with `role: "user"` | System prompts, assistant turns, or history → HTTP `422` |
| `stream` | Defaults to **`true`** (unlike OpenAI) | Always pass `stream` explicitly |
| `enable_citations=true` | Single-search **streaming only** (`<citation>` tags) | Blocking (`stream=false`) → HTTP `422` |
| `enable_entities=true` | Requires `stream=true`; currently a **no-op** | Reserved field; validated only |
| `enable_research=true` | Requires `stream=true` AND plan entitlement | Blocking → `422`; incompatible with `enable_citations`/`enable_entities` → `422`; missing plan → `400 OPTION_NOT_IN_PLAN` |

Research caps (`enable_research=true`): `research_maximum_number_of_queries` (`20`, 1–50), `research_maximum_number_of_iterations` (`4`, 1–5), `research_maximum_number_of_seconds` (`180`, 1–300), `research_maximum_number_of_tokens_per_query` (`8192`, 1024–16384), `research_maximum_number_of_results_per_query` (**`30`**, 1–60; lowered from `60` on `2026-08-21`). Client timeout: `≥30s` single-search; `~2× research_maximum_number_of_seconds` research (synthesis runs after timer).

Stream tags in `delta.content`:
- Single-search: plain text, `<citation>{"start_index", "end_index", "number", "url", "favicon", "snippet"}</citation>`, `<usage>{...}</usage>`.
- Research: `<queries>`, `<analyzing>`, `<thinking>` (debug), `<progress>`, `<blindspots>`, `<answer>` (final only), `<usage>` (**emitted repeatedly as running totals—take the LAST `<usage>`, never sum**).
- *Doc discrepancy:* `answers/SKILL.md` `<usage>` example shows `X-Request-Requests-Cost: 0.005`, whereas API docs show `0` (charging `queries × $0.004 + tokens × $5/1M`). Reconcile via billing export.

```bash
# llm-context POST with inline Goggle (real newline inside JSON string)
curl -s --compressed -X POST "https://api.search.brave.com/res/v1/llm/context" \
  -H "Accept: application/json" -H "Accept-Encoding: gzip" \
  -H "X-Subscription-Token: ${BRAVE_SEARCH_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "q": "rust async cancellation safety",
    "freshness": "py",
    "maximum_number_of_tokens": 8192,
    "goggles": "$discard\n$site=docs.rs\n$site=rust-lang.org"
  }'

# web/search GET with real newline (%0A) in bash $'...'
curl -sG "https://api.search.brave.com/res/v1/web/search" \
  -H "X-Subscription-Token: ${BRAVE_SEARCH_API_KEY}" \
  --data-urlencode "q=rust programming" \
  --data-urlencode "text_decorations=false" \
  --data-urlencode $'goggles=$discard,site=pinterest.com\n$boost=3,site=doc.rust-lang.org'
```

## 5. Goggles (Custom Ranking DSL)

Supported on `llm/context`, `web/search`, and `news/search`.

- **Max `3` `goggles` values per request** (hosted URLs, inline specs, or mixed); sending 4+ → HTTP `422`.
- **Hosted detection rule:** A value is treated as a hosted URL **only if** it uses `https` with both host and path; anything else is parsed inline (`422` if invalid). Hosted files live on GitHub, GitLab, or Gist with `! name:`, `! description:`, `! author:` (docs also list `! public:`), registered at `search.brave.com/goggles/create`.
- **File/rule caps:** 2 MB max, 100,000 instructions, 500 chars/instruction, max 2 `*` and 2 `^` per instruction.
- **DSL precedence:** `$discard` (unless generic) > `$boost[=N]` > `$downrank[=N]`; higher strength `N` (`1–10`) wins.
- **Silent no-op trap:** Inline rules in query strings MUST be separated by a **real newline** (`%0A`, or bash `$'...\n...'`). A literal backslash-`n` (`\n`) returns **HTTP 200 and silently does nothing**.
- **Observability gap:** `mutated_by_goggles` appears on `discussions`, `news`, and `videos`, **NOT on `web`**.

## 6. HTTP 200 Partial Failures, Silent Traps & Rate Limits

- **Plan-gated params silently ignored:** On `web/search` and `news/search`, `goggles`, `extra_snippets`, `locations`, and `rich` are **silently dropped** (no error; data omitted) if not in your plan. Only missing endpoints or `enable_research` return `400 OPTION_NOT_IN_PLAN` / `403 API_KEY_NOT_GRANTED`.
- **`llm/context` HTTP `500` empty-array trap:** A `500` also returns an empty `grounding.generic`. Always check HTTP status first—only `[]` on `200` means no matches.
- **`meta_url.path` breadcrumb trap:** `web.results[].meta_url.path` is a **display breadcrumb** joined by `›` (e.g., `"› moin  › WebFrameworks.html"`), NOT a URL path. Parse `url`.
- **`text_decorations` default:** `web/search` wraps matches in `<strong>` unless `text_decorations=false`.
- **Rate-limit headers (no `Retry-After`!):** Comma-separated `per-second, monthly[, org-per-second]` across `X-RateLimit-Limit`, `X-RateLimit-Policy`, `X-RateLimit-Remaining`, `X-RateLimit-Reset` (seconds; monthly `0` = no quota). `1s` sliding window counted on arrival, shared across keys on the plan. Monthly quota counts successful requests only (UTC calendar month).

| HTTP | `error.code` | Retry? | Cause |
| --- | --- | --- | --- |
| `429` | `RATE_LIMITED` | **Yes** (sleep `X-RateLimit-Reset`[0], exp backoff) | Per-second sub or org limit hit |
| `429` | `QUOTA_LIMITED` | **No** (wait next UTC month) | Monthly request quota exhausted |
| `402` | `CREDIT_EXHAUSTED` / `USAGE_LIMIT_EXCEEDED` | **No** | Prepaid balance low / spend cap hit |
| `400` | `OPTION_NOT_IN_PLAN` | **No** | Endpoint or `enable_research` not in plan |
| `403` | `API_KEY_NOT_GRANTED` / `API_KEY_EXPIRED` / `API_KEY_PLAN_INACTIVE` | **No** | Key scope, expiry, or lapsed plan |
| `404` | `API_VERSION_NOT_FOUND` | **No** | Invalid `Api-Version` header for endpoint |
| `422` | `VALIDATION` / `SUBSCRIPTION_TOKEN_INVALID` | **No** | Missing/bad key or invalid param/Goggle |

## 7. Dec 2026 Deprecations & Version Pinning

- `Api-Version` defaults to latest per endpoint (`llm/context`: `2026-07-31`; `web/search`: `2023-10-11`; `local/place_search`: `2026-03-04`; `admin/v1/*`: `2026-12-07`).
- **`llm/context` (`2026-07-31`):** `maximum_number_of_snippets` and `maximum_number_of_snippets_per_url` **removed** (still accepted, **silently ignored**—use token budgets). Old extraction pipeline retired; pinning `Api-Version: 2026-02-06` no longer restores it.
- **`web/search`:** `goggles_id` deprecated (use `goggles`); `web.results[].restaurant` and `discussions.results[].restaurant` deprecated (use `location`).
- **`answers` (`2026-08-21`):** `research_maximum_number_of_results_per_query` default lowered from `60` to `30`.

## 8. When to Use / NOT Use

| Use Brave Search for | Hard Bans (`Not for X: use Y`) |
| --- | --- |
| Independent 40B+ index (no Big Tech scraper risk) & custom source ranking via Goggles | **Not for fetching arbitrary known URLs:** use Perplexity Context API, Keenable `fetch_page_content`, or direct HTTP fetch |
| Single-call token-budgeted RAG context (`llm/context`) with tables/code/local POI buckets | **Not for multi-turn chat or system prompts on `answers`:** use your own model + `llm/context` or Perplexity Agent API |
| Accountless x402 agent micropayments (`GET` only, `$0.005/req`) | **Not for cited deep research on `answers`** (`enable_research` forbids `enable_citations`): use `llm/context` + agent loop |
| Rich verticals (`weather`, `stocks`, `FX`, `sports`) + `schemas` + `extra_snippets` | **Not for self-serve zero-retention compliance** (90d query logs): requires Enterprise ZDR |
| Strict allow/block lists without client-side post-filtering | **Not for `last_updated` date-range filtering** (`freshness` checks single page age): use Perplexity Search API `last_updated_*` |

## Sources

- [Brave Search API `llms.txt`](https://api-dashboard.search.brave.com/llms.txt)
- [LLM Context Docs](https://api-dashboard.search.brave.com/documentation/services/llm-context) · [API Reference (GET)](https://api-dashboard.search.brave.com/api-reference/ai/llm_context/get/index.html.md)
- [Web Search Docs](https://api-dashboard.search.brave.com/documentation/services/web-search/index.html.md) · [API Reference (GET)](https://api-dashboard.search.brave.com/api-reference/web/search/get/index.html.md)
- [Answers Docs](https://api-dashboard.search.brave.com/documentation/services/answers/index.html.md) · [API Reference](https://api-dashboard.search.brave.com/api-reference/ai/answers/index.html.md)
- [News Search Docs](https://api-dashboard.search.brave.com/documentation/services/news-search/index.html.md) · [Goggles](https://api-dashboard.search.brave.com/documentation/resources/goggles) · [Search Operators](https://api-dashboard.search.brave.com/documentation/resources/search-operators/index.html.md)
- [Pricing](https://api-dashboard.search.brave.com/documentation/pricing) · [Authentication](https://api-dashboard.search.brave.com/documentation/guides/authentication/index.html.md) · [Rate Limiting](https://api-dashboard.search.brave.com/documentation/guides/rate-limiting/index.html.md) · [Versioning](https://api-dashboard.search.brave.com/documentation/guides/versioning/index.html.md) · [Agent Payments (x402)](https://api-dashboard.search.brave.com/documentation/guides/agent-payments/index.html.md) · [Privacy Notice](https://api-dashboard.search.brave.com/documentation/resources/privacy-notice/index.html.md)
- Official Skills: [`llm-context/SKILL.md`](https://raw.githubusercontent.com/brave/brave-search-skills/main/skills/llm-context/SKILL.md) · [`web-search/SKILL.md`](https://raw.githubusercontent.com/brave/brave-search-skills/main/skills/web-search/SKILL.md) · [`answers/SKILL.md`](https://raw.githubusercontent.com/brave/brave-search-skills/main/skills/answers/SKILL.md)
- Index size announcements: [Search API Growth (Feb 2026)](https://brave.com/blog/search-api-growth) · [Zero Data Retention (Jan 2026)](https://brave.com/blog/search-api-zero-data-retention) · [AI Web Grounding (Oct 2026)](https://brave.com/learn/ai-web-grounding) · [OpenClaw (Apr 2026)](https://brave.com/blog/openclaw) · [Web Search API Glossary](https://brave.com/search/api/glossary/web-search-api)
