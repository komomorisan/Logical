# Linkup — Provider Manual

*Verified as of Dec 2026.*

> **Companion guides:** [provider-routing.md](../provider-routing.md) · [query-craft-and-safety.md](../query-craft-and-safety.md) · [web-search SKILL.md](../../SKILL.md)

Linkup (`https://api.linkup.so/v1`) combines a proprietary web index (plus org-enabled live AFP wire), depth-tiered agentic search, single-URL Markdown/PDF/JSON Fetch, async Research/Tasks/Extract, and point-in-time `Rewind`.

---

## 1. Endpoints, Auth, Free Credits & MCP Deprecations

| Surface | Endpoint | Auth | Notes |
|---|---|---|---|
| **Search / Fetch / Research** | `POST /v1/{search,fetch,research}` | `Authorization: Bearer $LINKUP_API_KEY` | Sync (`search`, `fetch`) or async (`research`) |
| **Tasks (batch)** | `POST /v1/tasks` · `GET /v1/tasks[/:id]` | Bearer key | Max 100 mixed tasks/submission; same per-call pricing |
| **Extract *(closed beta)*** | `POST /v1/extract` · `GET /v1/extract[/:id]` | Bearer key | NDJSON download (valid 24 h); min **$10** account balance |
| **Rewind** | `POST /v1/rewind/{search,fetch}` | Bearer key | Public API, no separate onboarding; UTC `asOf` (`YYYY-MM-DD`) |
| **Credits** | `GET /v1/credits/balance` | Bearer key | Account balance lookup |
| **Hosted MCP** | `https://mcp.linkup.so/mcp` | `Authorization: Bearer` (preferred) or `?apiKey=` | **No keyless access**; requires API key |
| **x402 (no account)** | `POST /v1/search`, `POST /v1/fetch` only | USDC on Base (`payment-signature` EIP-3009) | **Not free keyless:** pay-per-request, $0.01/req (see §4 conflict) |

**Free credits & residency:**
- **No keyless endpoint.** New accounts registered with a **professional email** receive **$20** automatically, topped back up to **$20/month** while eligible. Top-ups ≥$1,000 receive bonus credits.
- **EU / GDPR / ZDR:** Default processing routes across US, EU, Canada, and APAC by load. Online Article 28 DPA (DocuSign) available; **EU-pinned processing** and **in-memory ZDR** require an **Enterprise** agreement.

**MCP v1→v2 & repo deprecations (verify configs!):**
- **`LinkupPlatform/js-mcp-server`** — **DEPRECATED & archived** (read-only Oct 27, 2025). **`LinkupPlatform/python-mcp-server`** — also **DEPRECATED**. Use hosted `https://mcp.linkup.so/mcp` or TypeScript `LinkupPlatform/linkup-mcp-server` (Node ≥24, MIT).
- **Local npm auth breaking change (v2.x+):** pass `npx -y linkup-mcp-server apiKey=YOUR_API_KEY` — old v1.x `env: { LINKUP_API_KEY }` format is **no longer supported**.
- **MCP forcing overrides (lossy vs REST!):**
  - `linkup-search`: forces `outputType: "searchResults"` (no `sourcedAnswer` or `structured`); default `depth: "fast"`. *(Doc drift: `linkup-mcp-server` README lists only `standard`/`deep`, while `docs.linkup.so` MCP docs list all four `flash`/`fast`/`standard`/`deep`.)*
  - `linkup-research`: renames REST `q` → `query`, fixes `outputType: "sourcedAnswer"` (use REST for `structured`), and defaults `reasoningDepth: "L"` (`linkup-research/SKILL.md` advises `"M"` for bounded reports — set explicitly!).
  - `linkup-fetch`: omits `schema` and `instructions`. *(Doc conflict: `linkup-fetch/SKILL.md` says call REST for `mode: "pro"`, while `docs.linkup.so` MCP docs list `mode` on `linkup-fetch`.)*

---

## 2. Search Depths, Query Craft & Specialized Tools

**Inverted query craft:** match `q` strictly to `depth`. Sending prose instructions to `flash`/`fast` or asking `standard` to discover-then-scrape silently wastes calls.

| `depth` | Architecture | Latency | Cost ($/call) `searchResults` / `sourcedAnswer`·`structured` | What It Can & Cannot Do |
|---|---|---|---|---|
| `"flash"` *(alpha)* | Raw index, no LLM | <200 ms | $0.005 / $0.006 | **Keyword-only.** Time-sensitive queries auto-append current date. Ignores instructions/scraping/chaining |
| `"fast"` | Raw index, 1-shot, no LLM | ~1 s | $0.005 / $0.006 | **Keyword-only** (MCP default). Higher quality than `flash`; still ignores instructions & scraping |
| `"standard"` | 1 planning turn | 1–3 s | $0.005 / $0.006 | Parallel sub-searches + scrape **1 known URL in `q`**. **Cannot discover a URL then scrape it!** Excludes Google Maps & Yahoo Finance |
| `"deep"` | Multi-iteration plan | 5–30 s | **$0.05 / $0.055** (10×) | Sequential discover→scrape chains & multi-page reads. Use explicit step wording (*"First… Then…"*) |

**Core Search rules & Dec 2026 changes:**
- **`maxResults` default changed `20 → 10` on Dec 1, 2026 (8am ET / 2pm CET).** Price is per call — set `maxResults: 20` explicitly if pipelines expect 20.
- **`outputType`:** `searchResults` (`{name,url,content,publishedAt?}`), `sourcedAnswer` (prose + `sources[]`), `structured` (requires `structuredOutputSchema` — **note different key name from Fetch `schema`!**).
- **`maxTokensPerSnippet`:** best-effort cap per dynamic snippet (min `1`); price unchanged. `includeImages: true` enables image search tool.
- **Disambiguation:** quote ambiguous names (`"Clause AI" legal-tech startup`); expand acronyms (`Airbus "Engineering Bill of Materials" EBOM`).
- **Date filter trap (`fromDate`/`toDate`, `YYYY-MM-DD`):** guarantees `publishedAt` in window, **silently drops all undated pages** (official docs, pricing, registries, leadership). Leave unset for evergreen facts, or pair filtered + unfiltered calls.
- **Domain filters:** `includeDomains` (max **100** domains) / `excludeDomains` (unlimited). Only filter exact known domains — never invent domains.

**Specialized sources & vertical routing inside `q`:**
- **LinkedIn = Search-only!** Fetch **cannot** read LinkedIn URLs. Request exact action wording (*"Return the last 10 LinkedIn posts of {url}"*, *"Extract comments from {post_url}"* — avoid verbose comments prompts or it falls back to generic scraping). Say *"profile URLs as text evidence only"* to suppress post pulls.
- **Pappers (FR registries):** only triggers when `q` explicitly labels the number as a `SIREN` or `SIRET` (*"Use Pappers to look up French company with SIREN 494367584"*). Bare digits run web search.
- **AFP news wire (Nov 2026):** live dispatches indexed within 60 s across 6 languages (FR, EN, DE, ES, PT, AR). **Org-enabled only** (no request param); contact Linkup for access.
- **Local places:** preserve exact native name & street address; don't over-normalize.
- **Registries/filings:** `includeDomains: ["sec.gov" | "eur-lex.europa.eu"]` (omit dates!) → `POST /v1/fetch` full PDF (≤100 MB).

```json
// Search: deep sequential plan + structured output (use REST; MCP forces searchResults)
{
  "q": "First find Acme's official pricing page. Then scrape it. Extract plan names, monthly USD prices, and limits. Return source URLs.",
  "depth": "deep",
  "outputType": "structured",
  "maxResults": 10,
  "structuredOutputSchema": {
    "type": "object",
    "properties": {
      "plans": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "name": { "type": "string", "description": "Plan tier name" },
            "monthlyUsd": { "type": "number", "description": "Public list price in USD" }
          }
        }
      }
    }
  }
}
```

---

## 3. Fetch (`POST /v1/fetch`) — JS, `pro`, Limits & `schema`

Reads **one URL only** (HTML ≤ **20 MB**, PDF ≤ **100 MB**, **anonymous** — no login, **no link following**, **no LinkedIn**). Non-HTML/PDF binaries (ZIP, images, video) return `400`.

| `mode` | `renderJs` | Markdown only | With `schema` (+$0.001) |
|---|---|---|---|
| `"standard"` (def) | `false` *(API default)* | **$0.001** | $0.002 |
| `"standard"` | **`true`** *(recommended!)* | **$0.005** | $0.006 |
| `"pro"` | `false` | $0.005 | $0.006 |
| `"pro"` | `true` | **$0.010** | $0.011 |

- **`renderJs: true` recommended vs `false` default:** official docs advise defaulting `renderJs: true` in agent pipelines (modern SPAs return empty/`"Loading..."` shells with `false`), dropping to `false` only for confirmed static pages.
- **`mode: "pro"` is independent of `renderJs`:** retry with `"pro"` when markdown is empty/truncated even with JS on. Don't default to `"pro"`.
- **Optional extras:** `includeRawHtml: true` (complex tables/widgets), `extractImages: true` (adds latency).
- **Structured extraction (`schema` + optional `instructions`):**
  - Response **keeps `markdown`** and adds **`data`** (Search uses `structuredOutputSchema`; Fetch uses `schema`).
  - Root schema **must** be `type: "object"` (array/primitive root → **`400`**). Keep shallow (primitives + 1 array level).
  - **Missing fields are omitted even when listed in `required`** — never invented.
  - **`instructions`** (≤4,000 chars) **requires `schema`** (`400` without it — no prose mode; does not edit `markdown`).

```json
{
  "url": "https://example.com/pricing",
  "mode": "standard",
  "renderJs": true,
  "schema": {
    "type": "object",
    "properties": {
      "plans": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "name": { "type": "string", "description": "Plan name" },
            "priceUsd": { "type": "number", "description": "Monthly list price in USD" }
          }
        }
      }
    }
  },
  "instructions": "Public list prices only; express monetary values in USD."
}
```

---

## 4. Async Endpoints (`Research`, `Tasks`, `Extract`), `Rewind` & Pricing

| Endpoint | Pricing | Key Limits / Shape |
|---|---|---|
| **`POST /v1/research`** | `S` **$0.25** (~2–5 min) · `M` **$0.50** (~3–7 min) · `L` **$1.50** (~5–10 min) · `XL` **$2.50** (~10–20 min) | `mode`: `"answer"` (1 fact) / `"investigate"` (1 entity) / `"research"` (broad); `outputType`: `sourcedAnswer` or `structured`; poll `GET /v1/research/:id` (`pending`→`processing`→`completed`\|`failed`, result in `output`). Failed = unbilled |
| **`POST /v1/tasks`** | Identical to direct `/search`, `/fetch`, `/research` (no surcharge/discount) | Array of `[{type, input}]`, **max 100** mixed items/request; parallel execution; independent per-item failure; **bounded result lifetime** (save `taskId` & persist output promptly!) |
| **`POST /v1/extract`** *(closed beta)* | Variable **$2–$10** typical (`creditsUsed`); failed = unbilled | Paginated/detail listing extraction → downloadable **NDJSON** (valid **24 h**); **$10 min balance** required |
| **`POST /v1/rewind/{search,fetch}`** | **$0.001/call** ($1/1k); `404` on `/rewind/fetch` unbilled | `asOf` UTC `YYYY-MM-DD`; search `maxResults` 1–100 (def 10); returns `{name,url,content,validFrom,validTo}`; **5 QPS/org/endpoint** |
| **Training Platform** *(beta)* | **$0.25 CPM** ($0.25/1k), billed hourly | Separate capacity up to **1M QPS** for RL rollouts/evals (`Rewind`, `Pause`; `Play` on hold) |

**x402 doc conflict:** `pricing.md` states *"minimum charge of $0.01 per request"*, whereas `x402.md` states *"All x402-enabled endpoints are billed at a flat rate of $0.01 per request"* (`/v1/search` & `/v1/fetch` only). Check `payment-required` header amount dynamically before signing `deep` or `pro`+`renderJs`+`schema` calls.

---

## 5. Rate Limits, Error Traps & Billing Semantics

- **Rate limits:** Search & Fetch **10 QPS/org** (x402: per IP) · Rewind **5 QPS/org/endpoint** · Async polling (`research`, `tasks`, `extract`): **max 1 RPS** (poll `tasks` in bulk via `GET /v1/tasks` instead of per-ID loops; research 5–10 s backoff, extract 30 s).
- **Non-billing guarantee:** Errors (bad params, `500`, zero results, `/rewind/fetch` `404`, failed async tasks) deduct **zero** credits.

| HTTP Code | Linkup Meaning (Watch Traps!) | SDK Error Class |
|---|---|---|
| **`400`** | Validation error, **zero search results**, HTML >20 MB / PDF >100 MB, unsupported binary, target unreachable/404, `instructions` w/o `schema`, non-object `schema`, extraction failed | `LinkupInvalidRequestError`, `LinkupNoResultError`, `LinkupFetch*Error` |
| **`401` / `403`** | Missing/invalid API key / lacking resource permission | `LinkupAuthenticationError` |
| **`402`** | **x402 payment signature/settlement ONLY** — *not* prepaid credit exhaustion! | — |
| **`429`** | **Credit exhaustion OR too many concurrent requests** (inspect error body/code!) | `LinkupInsufficientCreditError` / `LinkupTooManyRequestsError` |
| **`409` / `500` / `504`** | Conflict / server error / timeout | `LinkupUnknownError` |

Error JSON envelope: `{ "statusCode": 400, "error": { "code": "...", "message": "...", "details": [{ "field": "...", "message": "..." }] } }`.

---

## 6. When to Use / NOT Use

| Use Linkup When | Do NOT Use Linkup For (`Not for X: use Y`) |
|---|---|
| Agentic discover-then-scrape (`deep`), mixed async batches (`POST /v1/tasks`), or single-call PDFs ≤100 MB + typed JSON (`Fetch` `schema`) | **Not for keyless zero-signup prototyping:** use Keenable (Search+Fetch), Parallel MCP subset, or Jina `r.jina.ai`; Linkup x402 charges ≥$0.01/call |
| LinkedIn profiles/posts/comments via Search, French SIREN/SIRET (`Pappers`), or licensed AFP news (org-enabled) | **Not for LinkedIn URLs on `/v1/fetch`:** use `/v1/search` with explicit LinkedIn action phrasing |
| Low-cost point-in-time web evals/backtests (`Rewind` $1/1k public, $0.25 CPM Training Platform) | **Not for instruction prompts on `flash`/`fast`, or discover-then-scrape on `standard`:** use `deep` or `/v1/search` → `/v1/fetch` |
| Self-hosted-free EU enterprise agreements with Article 28 DPA, region pinning, and ZDR | **Not for interactive browser clicks/forms/logins:** use Firecrawl `interact`, Parallel Extract `advanced`, or TinyFish Agent |
| Paginated/detail listing extraction to NDJSON (`/v1/extract` closed beta, $2–$10, $10 min balance) | **Not for >10 QPS default throughput or undated docs with `fromDate`/`toDate`:** omit date filters for evergreen pages; contact Linkup or route to a higher-QPS provider |

---

## Sources

- [docs.linkup.so/llms.txt](https://docs.linkup.so/llms.txt)
- [Search overview](https://docs.linkup.so/pages/documentation/endpoints/search/overview.md) · [/search ref](https://docs.linkup.so/pages/documentation/endpoints/search/reference.md) · [10 results default changelog](https://docs.linkup.so/pages/changelog/default-max-results.md) · [AFP changelog](https://docs.linkup.so/pages/changelog/afp.md)
- [Fetch overview](https://docs.linkup.so/pages/documentation/endpoints/fetch/overview.md) · [Fetch best practices](https://docs.linkup.so/pages/documentation/endpoints/fetch/best-practices.md)
- [Research overview](https://docs.linkup.so/pages/documentation/endpoints/research/overview.md) · [/research POST](https://docs.linkup.so/pages/documentation/endpoints/research/post.md) · [Tasks overview](https://docs.linkup.so/pages/documentation/endpoints/tasks/overview.md) · [Tasks best practices](https://docs.linkup.so/pages/documentation/endpoints/tasks/best-practices.md) · [Extract overview](https://docs.linkup.so/pages/documentation/endpoints/extract/overview.md)
- [Rewind](https://docs.linkup.so/pages/documentation/training-platform/rewind.md) · [Premium Sources](https://docs.linkup.so/pages/documentation/platform/premium-sources.md) · [Pricing](https://docs.linkup.so/pages/documentation/platform/pricing.md) · [Rate Limits](https://docs.linkup.so/pages/documentation/platform/rate-limits.md) · [Errors](https://docs.linkup.so/pages/documentation/platform/errors.md) · [Authentication](https://docs.linkup.so/pages/documentation/platform/authentication.md) · [x402](https://docs.linkup.so/pages/documentation/platform/x402.md)
- [EU data residency, GDPR & ZDR](https://docs.linkup.so/pages/security-and-privacy/eu-data-residency.md) · [Find LinkedIn Profiles](https://docs.linkup.so/pages/documentation/tutorials/linkedin-profile.md)
- [Linkup MCP Server docs](https://docs.linkup.so/pages/integrations/mcp/mcp.md) · [linkup-mcp-server repo](https://github.com/LinkupPlatform/linkup-mcp-server) · [js-mcp-server (archived)](https://github.com/LinkupPlatform/js-mcp-server) · [python-mcp-server (deprecated)](https://github.com/LinkupPlatform/python-mcp-server)
- Official skills & optimizer: [linkup-search/SKILL.md](https://raw.githubusercontent.com/LinkupPlatform/skills/main/skills/linkup-search/SKILL.md) · [linkup-fetch/SKILL.md](https://raw.githubusercontent.com/LinkupPlatform/skills/main/skills/linkup-fetch/SKILL.md) · [linkup-research/SKILL.md](https://raw.githubusercontent.com/LinkupPlatform/skills/main/skills/linkup-research/SKILL.md) · [LINKUP_PROMPT_OPTIMIZER_KNOWLEDGE.md](https://raw.githubusercontent.com/LinkupPlatform/linkup-for-agents/main/knowledge/LINKUP_PROMPT_OPTIMIZER_KNOWLEDGE.md)
