# You.com (`ydc-index.io` · `api.you.com` · `mcp` · `youdotcom`)

Verified as of Dec 2026
> **Companion guides:** [provider-routing.md](../provider-routing.md) · [query-craft-and-safety.md](../query-craft-and-safety.md) · [web-search SKILL.md](../../SKILL.md)

Real-time web/news search with licensed Knowledge data, URL/PDF extraction, single-pass cited answers, multi-step general and finance research, Inference Router, and entity enrichment. Append `.md` to any `you.com/docs/*` URL for clean Markdown.

## Hosts, Endpoints & Auth Split

| API | Endpoint | Auth Header | Price | Notes |
|---|---|---|---|---|
| Web Search | `POST https://ydc-index.io/v1/search` (`GET` legacy) | `X-API-Key: $YDC_API_KEY` | `$5/1k` calls + `$1/1k` live full-page | Up to 100 results (50 w/ `highlights`). New features POST-only |
| Extract | `POST https://ydc-index.io/v1/extract` | `X-API-Key` | `$0.90/1k` URLs (+ `$0.50/1k` PDF pages if `standard`) | 1 URL/call; replaces deprecated Contents API |
| Contents *(deprecated)* | `POST https://ydc-index.io/v1/contents` | `X-API-Key` | `$1/1k` pages | Batch up to 10 URLs; no new features |
| Enrich *(Dec 2, 2026)* | `POST https://ydc-index.io/v1/enrich` | `X-API-Key` | Per delivered record | Enriches `pe_*` / `co_*` IDs (1–25 same type; mixing returns `422`) |
| Answer | `POST https://api.you.com/v1/answer` | `X-API-Key` | `$5/1k` calls | **REST-only** (no MCP tool). p50 `2.67s`; `query` max 400 chars |
| Research | `POST https://api.you.com/v1/research` | `X-API-Key` | `$12–$1,200/1k` | `lite`/`standard`/`deep`/`exhaustive`/`frontier`; `input` max 40,000 chars |
| Finance Research | `POST https://api.you.com/v1/finance_research` | `X-API-Key` | `$110` / `$500` per 1k | `deep`/`exhaustive` only; **no background mode**; rejects `source_control` |
| Inference Router | `POST https://api.you.com/v1/{chat/completions,responses,messages}` | **`Authorization: Bearer`** | Per model | `responses` (Dec 14, 2026) stateless; `messages` `web_search` added Dec 16, 2026 |

- **Host trap:** Answer, Research, Finance Research, and Inference Router run **only** on `api.you.com`. Sending them to `ydc-index.io` returns `403 {"message": "Missing Authentication Token"}` even with a valid key.
- **Scope trap:** API keys are product-scoped; a search-only key calling `/v1/extract`, `/v1/answer`, `/v1/research`, or `/v1/finance_research` returns `403 {"detail": "Missing required scopes"}`.
- **Usage header:** Synchronous `200` responses return `X-YDC-Usage` JSON (`v`, `usage[{sku,count}]`, `estimated_cost_usd`, `pricing`). Absent on errors and async Research submit (returned in `usage` when polling `GET /v1/research/{task_id}`). On MCP: `result._meta["you/usage"].billed`.

## MCP Endpoints

| Endpoint | Tools Exposed | Auth | Notes |
|---|---|---|---|
| `https://api.you.com/mcp` | Default: `you-search`, `you-contents`, `you-extract`, `you-balance`, `you-discover` *(omits `you-research`/`you-finance`!)* | OAuth 2.1 or `Authorization: Bearer` | 7 tools total (no `you-answer`). Override w/ `X-Allowed-Tools` > `?tools=` > default |
| `https://api.you.com/mcp/free` | `you-search`, `you-extract`, `you-discover` | **None** | **100 QPD**. Ignores `?profile=`. Degraded params (see below) |
| `https://api.you.com/mcp/research` | `you-research` only | OAuth 2.1 or Bearer | No free usage; ignores `?tools=` and `X-Allowed-Tools` |
| `https://api.you.com/mcp/finance` | `you-finance` only | OAuth 2.1 or Bearer | No free usage; ignores `?tools=` and `X-Allowed-Tools` |
| `https://you.com/docs/_mcp/server` | `searchDocs` (read-only docs search) | **None** | Separate from product MCP; free doc lookup |
| Local STDIO: `npx @youdotcom-oss/mcp` | Same tool set | `YDC_API_KEY` or `YDC_PROFILE=free` | No OAuth; scope via `YDC_ALLOWED_TOOLS` |

- **Free-endpoint degradation** (`you-web/references/free.md`): `you-search` accepts **only** `query`, `count`, `freshness`, `highlights` (bool); `knowledge` forced off, no `extraction`, unknown params **silently stripped**. `you-extract` accepts **`url` only** (drops `formats`, `extraction_source`, `timeout`, `parse_effort` → Markdown default).
- **Empty-tool silent trap:** Combining `?profile=free` (or `discover`) with `/mcp/finance` or `/mcp/research` returns **zero tools and no error** because the intersection is empty.
- **Host overrides on `you-search`:** pass `_meta["com.you.com/search"]` or `X-Search-*` headers (`language`, `country`, `include_domains`, `boost_domains` are host-only — never exposed to the model).

```json
{
  "mcpServers": {
    "you-free":     { "type": "http", "url": "https://api.you.com/mcp/free" },
    "you-docs":     { "type": "http", "url": "https://you.com/docs/_mcp/server" },
    "you-research": { "type": "http", "url": "https://api.you.com/mcp/research", "headers": { "Authorization": "Bearer ${YDC_API_KEY}" } },
    "you-finance":  { "type": "http", "url": "https://api.you.com/mcp/finance",  "headers": { "Authorization": "Bearer ${YDC_API_KEY}" } }
  }
}
```

## Dec 2026 Deprecations & Replacements

| Deprecated | Date / Status | Replacement | Key Migration Trap |
|---|---|---|---|
| `@youdotcom-oss/sdk` (TS SDK) | Deprecated | `fetch` REST, `@youdotcom-oss/mcp`, or Python SDK (`youdotcom`) | Docs explicitly steer TS apps to `fetch` |
| `livecrawl` / `livecrawl_formats` | Deprecated (kept on `GET`/`POST /v1/search`) | `extraction` object on `POST /v1/search` | Old default was HTML; `extraction` defaults to **Markdown**. No new features on `GET` |
| `POST /v1/contents` & `you-contents` | Deprecated Nov 16–17, 2026 (still works; emits warning) | `POST /v1/extract` & `you-extract` | 1 URL/call (not batch 10); `crawl_timeout` → `422` (use `timeout` 2–100s); `max_age` → `extraction_source`; `metadata` always returned |
| `"knowledge": "core"` | Deprecated Nov 19, 2026 (no removal date) | `knowledge: {"mode": "standard"}` or `{"mode": "pro"}` (`count` 1–25) | `"pro"` adds people/company list cards; **raw HTTP only** (Python SDK still accepts `"core"`) |
| `authors` response field | Removed Jul 15, 2026 | — | Removed from Web Search v1 & Answer API (v0 unchanged) |

## Search Extraction & Python SDK Silent Injection Trap

On `POST /v1/search`, raw HTTP omits `extraction` → returns `snippets` (100–200 words). Two mutually exclusive `extraction.extraction_mode` modes:

- **`"highlights"`**: returns `contents.highlights`, omits `snippets`. `highlights.total_max_tokens`: `1024`–`8192` (default `8192`; ~6–7.5k tokens for 10 results). **Max `count=50`** (`51+` → `422`). **Rejects `extraction_source` and `crawl_timeout` with `422`.** `strict_operators: true` applies since Dec 10, 2026.
- **`"full_page"`**: returns `contents.markdown` / `contents.html` (via `full_page.extraction_formats`, default `["markdown"]`). `extraction_source`: `blend` (default; live-crawls misses — **unsafe for no-crawl sandboxes**), `cache` (cached only, `$0` extraction fee, omits `contents` on miss), `fetch` (always live, `$1/1k` pages). Sibling `crawl_timeout`: `1`–`60`s (default `10`).

**Python SDK (`youdotcom`, Python 3.10+) silent default trap:**
- **`>= 3.6.0` (2026-10-14):** `you.search()` and `you.search_async()` **silently inject `knowledge="core"` AND `extraction={"extraction_mode": "highlights"}`** (so `snippets` is `None`!). Even when legacy `livecrawl` suppresses the highlights default, **`knowledge="core"` is still injected**. Pass `knowledge=None, extraction=None` to restore pre-3.6.0 snippets. SDK also auto-strips `crawl_timeout` with a warning under `highlights`.
- **`>= 3.7.0` (2026-11-17):** adds `you.extract()` / `you.extract_async()` raising `ExtractError` (`code`, `retryable`).

```python
from youdotcom import You
with You() as you:
    # Restore raw HTTP snippet behavior on SDK >=3.6.0:
    res = you.search(query="PostgreSQL vacuum tuning", count=10, knowledge=None, extraction=None)
    # Extract PDF without per-page vision surcharge:
    pdf = you.extract(url="https://example.com/contract.pdf", parse_effort="lite", timeout=60)
```

## Extract, Answer, Research & Finance Research

- **Extract (`POST /v1/extract`):** `$0.90/1k` URLs. For PDFs, `parse_effort: "standard"` (**default!**) adds **`$0.50/1k` PDF pages** (350-page PDF = `$0.1759` vs `lite` = `$0.0009`). Webpages ignore `parse_effort`. Branch errors on `error.code` + `error.retryable` (`invalid_request`, `invalid_url`, `pdf_too_large`, `site_blocked`, `site_unreachable`, `unsupported_content`, `timeout`, `service_unavailable`, `internal_error`, `payment_required`).
- **Answer (`POST /v1/answer`):** REST-only, single search pass, `$5/1k`, p50 `2.67s` (vendor-reported SimpleQA `93.48%`). Params: `query` (≤400 chars), `freshness`, `country`, `language`, `safesearch`, `include_domains`/`exclude_domains`/`boost_domains` (max 500; `include_domains` incompatible w/ `exclude_domains` & `boost_domains`). Unknown fields rejected. Returns `answer`, `citations[].excerpts`, `results.web`.

| API / `research_effort` | Price / 1k | Latency / Timeout Guidance | Background? | `source_control` / `output_schema` |
|---|---|---|---|---|
| Research `lite` | `$12` | `<10s` (`pricing` says `<2s`\*) | No | `source_control` yes · `output_schema` **no** |
| Research `standard` *(default)* | `$50` | `~10–30s` | No | Both supported |
| Research `deep` | `$100` | `<120s` (set HTTP timeout `>120s`) | Yes (`background: true`) | Both supported |
| Research `exhaustive` | `$450` | `<300s` (set HTTP timeout `>300s`) | Yes (`background: true`) | Both supported |
| Research `frontier` | `$1,200` | `30s–12000s`, p50 `300s` (`pricing` says `~5min`\*) | **Required** (sync → `422`) | Both supported |
| Finance `deep` *(default)* | `$110` | `<120s` (set HTTP timeout `>120s`) | **No** | **`source_control` rejected** · `output_schema` yes |
| Finance `exhaustive` | `$500` | `<300s` (set HTTP timeout `>300s`) | **No** | **`source_control` rejected** · `output_schema` yes |

- \* **Doc wording conflict:** `you.com/pricing` claims Finance Research is "at the same price and latency" as Research, contradicting its own `$110/$500` vs `$100/$450` figures; `pricing` also lists `lite` `<2s` vs docs `<10s`.
- **`output_schema` rules:** object root, `additionalProperties: false` on every object, every property in `required`, depth ≤ 5, ≤ 100 properties.
- **Background Research:** `POST /v1/research` w/ `background: true` → poll `GET /v1/research/{task_id}` or SSE `GET /v1/research/{task_id}/stream`. Finance Research has **no background mode** and always holds the HTTP connection.

## Query Craft & Date / Param Traps

- **Historical / multi-year trap:** Do **NOT** pass `freshness` on historical queries — `you-web/SKILL.md` warns it biases toward recent pages and buries original reports. Fetch each year separately and pin identifiable publishers with inline `site:`.
- **Temporal-keyword interaction:** If `query` contains a time keyword AND `freshness` is set, search applies the **broader** window (`news this week` + `freshness=month` → `month`).
- **Silent unrecognized params:** `GET /v1/search` and `/mcp/free` silently ignore unknown keys (`num_results=2` silently returns default 10 instead of `count=2`!).
- **Strict exact matching:** `strict_operators: true` on `POST /v1/search` enforces exact quoted phrases and `site:` (returns empty instead of closest fallback); works with `highlights` as of Dec 10, 2026.

## Machine Payments (`x402` V2 & `MPP`) + REST-vs-MCP Conflict

| Endpoint | `x402` V2 (Base / Solana USDC) | `MPP` (Tempo `4217` USDC, Stripe) | Credit Rate |
|---|---|---|---|
| `GET /v1/search` (`POST` → `401`!) | `$0.005` (`5000`) | **`$0.01`** (`10000` — Stripe 1¢ floor!) | `$0.005` |
| `GET\|POST /v1/agents/search` | `$0.005` | `$0.01` | `$0.005` |
| Search + `livecrawl` (`count=10` / `50`) | `$0.015` / `$0.055` (`+$0.001 × count`!) | **`$0.02`** / **`$0.06`** (rounds up to whole ¢!) | `$0.005` + `$0.001`/live fetch |
| `POST /v1/finance_research` (`deep` / `exhaustive`) | `$0.11` / `$0.50` | `$0.11` / `$0.50` | `$0.11` / `$0.50` |
| `POST /v1/contents` · `POST /v1/research` | `401` (not supported) | `401` (not supported) | API key req |

- **Settlement hazards:** mainnet **only** (no testnet; final settlement). x402 V2 uses `PAYMENT-REQUIRED` / `PAYMENT-SIGNATURE` / `PAYMENT-RESPONSE` (**V1 `X-PAYMENT` rejected**). Unpaid challenges capped at `10/min` (`429`). Terms expire in `600s`. **Finance Research emits `402` before validating `research_effort`** — paying for anything other than `deep`/`exhaustive` burns USDC on a `422`. **No ZDR** on keyless requests.
- **4-way REST-vs-MCP doc conflict (verify live before building):**
  - `you.com/SKILL.md`: instructs MCP + Coinbase Payments MCP with `x-payment`, claiming x402 for `you-search`/`you-contents` and MPP/x402 for `you-research`/`you-finance`.
  - `docs/agents/mcp-server.md`: claims `PAYMENT-SIGNATURE`/`X-PAYMENT`/`Authorization: Payment` bypass auth on `you-search`, `you-contents`, `you-research`, `you-finance`, `you-discover` (explicitly **not** `you-extract`).
  - `you-web/SKILL.md`: states machine payments are **REST-only** ("no MCP endpoint accepts payment").
  - `docs/administration/machine-payments{,/x402,/mpp}.md`: state **only** `GET /v1/search`, `GET|POST /v1/agents/search`, and `POST /v1/finance_research` accept payments, reject V1 `X-PAYMENT`, and return `401` on `/v1/contents` and `/v1/research`.

## Credits, Rate Limits & Error Codes

- **Free credits:** `$10` at signup + `$90` on verification = `$100`, no card required, **expires in 60 days**. Paid credits do not expire while account is active.
- **Auto Top-Up & Caps:** Auto Top-Up is org-level only (no monthly cap on Auto Top-Up itself). Per-API-key spending caps (Oct 5, 2026) return `429 spend_cap_exceeded` — retrying will never clear it.
- **Self-serve default RPS (`rate-limits.md`):** `10 RPS` on `/v1/search`, `/v1/contents`, `/v1/answer`, `/v1/research`; `5 RPS` on `/v1/finance_research`. (`/v1/extract` RPS is omitted from `rate-limits.md` — unverified.) Answer API `429` includes `X-RateLimit-{Limit,Remaining,Reset}` (only on `429`, **no `Retry-After`**); other endpoints may omit them.
- **Key HTTP errors:** `401` (`Authorization: Bearer` used instead of `X-API-Key` on non-Router APIs) · `402` (out of credits **or** expected machine-payment challenge) · `403` (missing scope or wrong host `ydc-index.io` vs `api.you.com`) · `422` (bad combo like `include_domains` + `exclude_domains`, `highlights` + `extraction_source`/`crawl_timeout`/`count>50`, sync `frontier`) · `429` (`spend_cap_exceeded` vs rate limit).

## When to Use vs. NOT Use

| Use You.com when | Do NOT use You.com when |
|---|---|
| Zero-signup agent prototyping (`/mcp/free` 100 QPD, `/docs/_mcp/server`) | You need `you-answer` via MCP (REST-only) |
| Combined search + highlights/Knowledge (`$5/1k`, no extra fee) or structured people/company cards (`mode: "pro"`) | Historical/multi-year retrieval with `freshness` set (buries original reports) |
| Citation-backed PDF extraction with intact tables (`you.extract`, `lite` `$0.90/1k`) | Default `parse_effort: "standard"` on huge text-only PDFs (adds `$0.50/1k` pages) |
| Deep open-web research w/ `output_schema` + async `background: true`, or financial SEC/fundamentals synthesis | Finance research needing `source_control` or async polling (both unsupported) |

- **Not for TypeScript SDK integration:** `@youdotcom-oss/sdk` is deprecated — use `fetch` or `@youdotcom-oss/mcp`.
- **Not for raw snippet parity on Python SDK ≥3.6.0:** pass `knowledge=None, extraction=None` explicitly.
- **Not for cheap micro-payments via MPP on Search:** use x402 (`$0.005`) or an API key (`$0.005`) — MPP rounds `$0.005` up to `$0.01`.
- **Not for keyless ZDR or compliance workloads:** use an enterprise API key with ZDR enabled.

## Gaps & Verification Notes

- `rate-limits.md` omits default RPS for `/v1/extract` and `/v1/enrich`.
- MCP vs REST machine-payment forwarding (especially `you-contents`/`you-research`/`X-PAYMENT`) could not be empirically tested without spending mainnet USDC.

## Sources

- https://you.com/SKILL.md
- https://you.com/docs/llms.txt
- https://raw.githubusercontent.com/youdotcom-oss/agent-skills/main/skills/you-web/SKILL.md
- https://raw.githubusercontent.com/youdotcom-oss/agent-skills/main/skills/you-web/references/free.md
- https://you.com/docs/administration/billing
- https://you.com/pricing
- https://you.com/docs/agents/mcp-server.md
- https://you.com/docs/agents/docs-mcp-server.md
- https://you.com/docs/guides/answer.md
- https://you.com/docs/guides/research.md
- https://you.com/docs/guides/research/source-control.md
- https://you.com/docs/guides/finance-research.md
- https://you.com/docs/guides/search/retrieve-page-content.md
- https://you.com/docs/guides/search/request-controls.md
- https://you.com/docs/guides/search/knowledge.md
- https://you.com/docs/guides/extract.md
- https://you.com/docs/integrations/python-sdk.md
- https://you.com/docs/administration/machine-payments.md
- https://you.com/docs/administration/machine-payments/x402.md
- https://you.com/docs/administration/machine-payments/mpp.md
- https://you.com/docs/changelog.md
- https://you.com/docs/rate-limits.md
- https://you.com/docs/support/troubleshooting.md
- https://you.com/docs/using-the-api/error-code-reference.md
- https://you.com/docs/choose-the-right-api.md
- https://github.com/youdotcom-oss/youdotcom-python-sdk/releases
- https://github.com/youdotcom-oss/youdotcom-python-sdk/blob/main/CHANGELOG.md
