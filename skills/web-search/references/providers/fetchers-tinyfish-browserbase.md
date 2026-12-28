# Fetchers: TinyFish & Browserbase Fetch

Verified as of Dec 2026

> **Companion guides:** [provider-routing.md](../provider-routing.md) · [query-craft-and-safety.md](../query-craft-and-safety.md) · [web-search SKILL.md](../../SKILL.md)

Dedicated page-fetch and browser-automation providers. Use **TinyFetch** for JS-rendered parallel extraction (1–10 URLs) and **Browserbase Fetch** for fast static HTTP fetches with cookie-context auth, redirect control, and domain allowlists.

---

## Side-by-Side Routing

| Need | Provider / Endpoint | Key Constraint |
|---|---|---|
| JS-rendered SPA, clean Markdown/HTML/JSON, 1–10 URLs | **TinyFetch** `POST api.fetch.tinyfish.ai` | Hobby 1,000 URLs/day free, then `429` |
| Static HTML/JSON, inspect raw status codes/headers | **Browserbase Fetch** `POST api.browserbase.com/v1/fetch` | No JS, no PDF→MD, 5 MB max |
| Logged-in read via saved cookies only | **Browserbase Fetch** (`contextId`) | Read-only; context saved ≥ Sep 1, 2026 |
| Multi-step clicks, forms, logins, interactive DOM | **TinyAgent** `POST agent.tinyfish.ai/v1/automation/*` | `$0.016/step`; 2 Hobby / 5 Builder concurrent |
| Raw Playwright / Puppeteer / CDP control | **TinyBrowser** `POST api.browser.tinyfish.ai` | `$0.002/min`; 5 concurrent; isolated |
| Targeted web/news/paper URL discovery | TinySearch (`GET api.search.tinyfish.ai`) | Hobby 500 req/hr free; `page` 0-indexed |
| Recurring page/search diff monitoring | TinyMonitor (`$0.005/check`) | Do not build polling loops on TinyFetch |
| Multi-source cited report | TinyResearch (`$2/brief`, Max `$3/brief`) | Up to 5 concurrent runs |
| Structured multi-entity web table | TinySet (`$0.10/row`) | Up to 3 concurrent runs |

- **Not for CAPTCHA or bot-wall bypass:** use neither provider's stealth/CAPTCHA-solving features to defeat anti-bot challenges (see [Hard Safety Ban](#hard-safety-ban)).
- **Not for JS rendering on Browserbase Fetch:** Browserbase Fetch never runs JavaScript — use TinyFetch (or a non-challenge browser workflow) for client-rendered pages.
- **Not for general PDF conversion on Browserbase Fetch:** Fetch cannot convert PDFs to Markdown/JSON; TinyFetch extracts text from PDFs up to 50 MB.
- **Not for library/SDK docs lookup:** use Context7 ([docs-and-papers.md](docs-and-papers.md)).

---

## TinyFish

**REST auth:** `X-API-Key: $TINYFISH_API_KEY` on all REST hosts (`Authorization: Bearer` is rejected with `401` on REST APIs per `tinyfish-api` `SKILL.md`).
**SDKs & CLI:** Python `tinyfish` (3.11+), TypeScript `@tiny-fish/sdk` (Node 18+; unscoped npm `tinyfish` is NOT the SDK), CLI `@tiny-fish/cli`. Docs index: `https://docs.tinyfish.ai/llms.txt` (append `.md` to docs URLs).

### TinyFetch (`POST https://api.fetch.tinyfish.ai`)

Fetches 1–10 `http`/`https` URLs in parallel, auto-escalating JS-heavy pages to a real browser. Private IPs, localhost, and cloud metadata endpoints are rejected.

| Parameter | Type / Default | Notes |
|---|---|---|
| `urls` | `string[]` (req) | 1–10 URLs. Malformed string → HTTP `400`; unresolvable/private URL → per-URL `invalid_url` |
| `format` | `"markdown"` \| `"html"` \| `"json"` | Default `"markdown"`; `"json"` returns a document tree; CSV always returns raw CSV text |
| `links` / `image_links` / `iframe_links` | `boolean` (`false`) | Absolute URLs. JS-injected iframes appear only when rendered in a browser |
| `page_metadata` | `boolean` (`false`) | `<head>` canonical, favicon, robots, `og`, `twitter`, `article`, `other` |
| `ttl` | `integer` (omitted) | Cache tolerance (s). `0` prefers live fetch (origin `Cache-Control: max-age` or never-refetch list can still serve cache) |
| `per_url_timeout_ms` | `1`–`110000` | Backend cap **110 s/URL**; **120 s CDN ceiling** for whole batch → set client timeout ≥ **150 s** |
| `if_none_match` / `if_modified_since` | `string` | Single URL only (batch → `400`). Stateless pass-through; origin `304` returns `not_modified: true`, `text: null` |
| `include_etag_and_last_modified` | `boolean` (`false`) | Returns `etag`/`last_modified` for replay. Pair with `ttl: 0` (cached entries omit validators) |
| `include_selectors` | `string[]` (1–20) | Standard CSS only (1–1,000 chars each; no XPath/Playwright `text=`/globs; use `[id="48599"]` for digit-leading/dotted IDs). Bypasses boilerplate stripping. Partial miss → `200` + `unmatched_selectors`; total miss → per-URL `selector_not_matched` + `candidate_selectors` (max 10) |
| `exclude_selectors` | `string[]` (1–20) | Runs **before** `include_selectors`. Misses are no-ops. Ignored alone on PDF/CSV |
| `highlights` | `object` (beta) | Requires `format: "markdown"` (else `400`) and beta-enabled account (else `403`). Sub-fields: `query` (req, entity-rich), `max_snippets` (`1`–`20`, def `5`), `max_characters` (`100`–`20000`, soft cap), `include_full_page_text` (`false`). Absent on CSV |
| `purpose` | `string` (≤2,000 chars) | Recorded intent only; does not alter fetch/caching/extraction |

> **SDK lag note:** Per `tinyfish-api/SKILL.md`, SDK `0.11.1` omits `include_selectors`, `exclude_selectors`, `page_metadata`, and `iframe_links` — send those via REST.

**Content limits:** HTML/JSON/text (20 MB generic cap), PDF & CSV (50 MB each), PNG/JPG images unsupported.

```bash
curl -sS -m 150 -X POST "https://api.fetch.tinyfish.ai" \
  -H "X-API-Key: $TINYFISH_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "urls": ["https://example.com/docs", "https://example.org/spec"],
    "format": "markdown",
    "exclude_selectors": ["nav", "footer", ".cookie-banner"],
    "include_selectors": ["main", "article"],
    "ttl": 3600,
    "per_url_timeout_ms": 45000
  }'
```

#### HTTP 200 Partial-Failure Trap (`errors[]`)

Per-URL failures return **HTTP `200`**, not 4xx/5xx. Always check `errors[]` AND treat unexpected `text: null` (when `not_modified` is absent and `highlights` isn't stripping full text) as failed. `request_id` is emitted only when `errors` is non-empty.

| `errors[].error` | Trigger / Trap |
|---|---|
| `target_http_error` / `page_not_found` | Upstream non-2xx (`status` included; `404`/`410` map to `page_not_found`) |
| `target_unreachable` / `timeout` | Refused/TLS/network error or hit `per_url_timeout_ms` / 110 s deadline |
| `bot_blocked` / `login_required` | Challenge wall or redirect to login wall — anonymous retries fail |
| `empty_content` / `content_too_large` | No extractable text, or exceeded 20 MB (50 MB PDF/CSV) without browser retry |
| `invalid_url` / `invalid_redirect_url` | Bad scheme, unresolvable host, private IP, or disallowed redirect target |
| `proxy_error` | Tunnel failure; origin may work directly |
| **`conditional_unsupported`** | **JS/browser path trap:** `if_none_match`/`if_modified_since` run on the fast HTTP path only — browser-only pages and direct PDF/CSV fail with this code |
| `selector_not_matched` | Total `include_selectors` miss (no full-page fallback); retry using `candidate_selectors` |
| `selector_unsupported` | `include_selectors` sent against direct PDF/CSV download |

**HTTP-level errors:** `400` (bad body, >10 URLs, conditional + batch, `highlights` + non-markdown), `401` (bad/missing key or Bearer header), `402` (`INSUFFICIENT_CREDITS` on Builder; `SKILL.md` also notes `FREE_ALLOWANCE_EXHAUSTED`), `403` (non-beta `highlights`), `422` (invalid CSS selector), `429` (`RATE_LIMIT_EXCEEDED`), `500`, `503`.

### TinyAgent (`https://agent.tinyfish.ai`) & TinyBrowser (`https://api.browser.tinyfish.ai`)

| Endpoint | Behavior | Operational Trap |
|---|---|---|
| `POST /v1/automation/run` | Sync; blocks until done (client timeout ≥120 s) | **Cannot be cancelled** |
| `POST /v1/automation/run-async` | Returns `run_id`; poll `GET /v1/runs/{id}` | Cancel via `POST /v1/runs/{id}/cancel` |
| `POST /v1/automation/run-sse` | Streams `STARTED`, `STREAMING_URL` (24 h), `PROGRESS`, `HEARTBEAT`, `COMPLETE` | `COMPLETE.error` is a plain string |
| `POST /v1/automation/run-batch` | 1–100 runs, shared `output_schema`; returns `run_ids` | Run objects omit input `url` & order undocumented — use `/run-async` per input to preserve mapping. Poll `POST /v1/runs/batch`, cancel `POST /v1/runs/batch/cancel` |
| `POST https://api.browser.tinyfish.ai` | Returns `session_id`, `cdp_url` (WS), `base_url` | SDK defaults to `agent.tinyfish.ai/v1/browser` (identical). Creation takes 10–30 s (timeout ≥60 s). Pass **`cdp_url`** (not `base_url`) to `connect_over_cdp`. End via `DELETE /{session_id}` |

**TinyAgent reliability rules:**
- **Disable retries on start calls:** `TinyFish(max_retries=0)` (`maxRetries: 0` in TS). Start endpoints have no idempotency key; default SDK retries (2×) can launch **3 billed runs** (`$0.016/step` each). Keep default retries on `runs.get`.
- **Never equate `COMPLETED` with success:** login walls, bot checks, or step limits often end `COMPLETED` with `error: null`. Always supply an `output_schema` requiring `status` (`success|auth_required|blocked|incomplete`) + `reason` and branch on `result.status`.
- **`output_schema` subset:** top-level `object` only; nullable fields use `nullable: true`; `enum` requires `type: "string"` + string values. `description`, `additionalProperties`, `const`, `oneOf`, and `examples` return `400`.
- **Profiles vs Vault:** `use_profile: true` fails `400` without a default TinyProfile; pair with `use_vault: true` for expired-session repair. `browser_profile` (`lite`|`stealth`) is runtime mode, distinct from TinyProfiles. `agent_config.max_duration_seconds` ≥ 300 (`max_steps` / `mode: "strict"` beta-only `403`).
- **TinyBrowser state & proxy:** sessions are isolated (use TinyProfiles for cookie persistence). Default exit is US residential proxy (sticky per session); override with `proxy_config` (`country_code`, `type: "custom"`, or `enabled: false`).

### TinyFish Pricing, Limits & the Hobby `429` Wallet Trap

| Plan / Pass | Monthly Fee | TinySearch | TinyFetch | TinyAgent | TinyBrowser |
|---|---|---|---|---|---|
| **Hobby** (default) | `$0` | 500 req/hr free · 30/min | 1,000 URLs/day free · 150/min | `$0.016/step` · 2 concurrent | `$0.002/min` · 5 concurrent |
| **Builder** (Wallet, ≥`$10` top-up) | `$0` | `$0.005/search` · 150/min | `$0.001/URL` · 250/min | `$0.016/step` · 5 concurrent | `$0.002/min` · 5 concurrent |
| **FastPass** (60 min, from Wallet) | `$3`/hr | 2,000 incl. (150/min), then `$0.005` | 2,000 incl. (250/min), then `$0.001` | 5 concurrent | 5 concurrent |
| **Enterprise** | Contract | Custom | Custom | Custom | Custom |

> **CRITICAL TRAP — Hobby `429 free_allowance_exhausted` even with Wallet funds:** Having money in your Wallet does **NOT** spill over Hobby limits. Once the Hobby daily allowance is exhausted (resets `00:00 UTC`), TinySearch and TinyFetch return `429` with `details.reason: "free_allowance_exhausted"` and **no `Retry-After`** header. Do not retry in a loop — wait until `00:00 UTC`, buy a 60-min FastPass (`$3`), or switch to Builder (note: Builder **pauses** the free allowance and bills from **request #1**; switching back restores any unused remainder).
>
> **Per-minute `429`:** carries `details.limit` + `Retry-After` — honor it and pace bursts across the minute.
>
> **Pricing-page math check:** `tinyfish.ai/pricing` lists 5,000 searches/day as free ("Prototype") and bills 38,000 of 50,000 searches/day ("Production"), matching `500 req/hr × 24 = 12,000 searches/day` max theoretical cap.

### TinyFish MCP, Official Skills & Doc Conflicts

- **Hosted MCP:** `https://agent.tinyfish.ai/mcp` (OAuth 2.1 default; non-OAuth clients send `X-API-Key` or `Authorization: Bearer`; ChatGPT connector URL: `https://agent.tinyfish.ai/mcp/chatgpt`). Note: MCP runs are listed separately from API/CLI runs.
- **MCP URL conflict:** `tinyfish-cookbook` README lists `https://mcp.tinyfish.ai`, whereas `docs.tinyfish.ai/mcp-integration`, `for-coding-agents`, `tinyfish-mcp-server`, and `tinyfish-web-agent-integrations` all specify `https://agent.tinyfish.ai/mcp`. Use `agent.tinyfish.ai/mcp`.
- **Local MCP proxy:** `github.com/tinyfish-io/tinyfish-mcp-server` (`@tiny-fish/mcp`) binds `http://127.0.0.1:3711/mcp` and forwards `TINYFISH_API_KEY` as `X-API-Key` (for CI/headless/stdio-bridged hosts).
- **Official skill/plugin repos:** `github.com/tinyfish-io/tinyfish-cookbook` (`skills/use-tinyfish`, `skills/tinyfish-api`) and `github.com/tinyfish-io/tinyfish-web-agent-integrations` (`hermes`, `grok` plugins).
- **Doc URL redirects:** `docs.tinyfish.ai/fetch-api/reference.md` maps to `/tinyfetch/reference.md`; `docs.tinyfish.ai/limits` maps to `/account-billing/limits`.
- **TinySearch gotcha:** `page` is 0-indexed (`0`–`10`); `include_domains`/`exclude_domains` take comma-separated strings (not arrays); `research_paper` forbids `recency_minutes`/`after_date`/`before_date` (use `pub_year_min`/`pub_year_max`).

---

## Browserbase Fetch

**Static HTTP ONLY — zero JavaScript execution, zero PDF-to-Markdown/JSON conversion.** Routes requests with a real browser `User-Agent` by default.

**Endpoint & auth:** `POST https://api.browserbase.com/v1/fetch` with `X-BB-API-Key: $BROWSERBASE_API_KEY`
**SDKs:** `@browserbasehq/sdk` ≥ `v2.12.0` (Node) / `browserbase` ≥ `v1.11.0` (Python) for `format: "markdown" | "json"`.

### Request Parameters

| Parameter | Type / Default | Notes |
|---|---|---|
| `url` | `string` (req) | Target URI |
| **`allowRedirects`** | `boolean` (**`false`**) | **Trap:** HTTP `301`/`302` are NOT followed unless explicitly set `true` |
| `allowInsecureSsl` | `boolean` (`false`) | Bypass TLS verification — trusted test/staging hosts only; never localhost/private/metadata |
| `proxies` | `boolean \| object` (`false`) | `true` or `{"geolocation": {"country": "US", "state"?: "NY", "city"?: "New York"}}` (ISO 3166-1 alpha-2; `state` US-only). Single Browserbase-managed proxy only — no BYO or per-domain rules |
| `format` | `"raw"` \| `"markdown"` \| `"json"` | Default `"raw"`. `markdown`/`json` billed as **Extract** (higher rate than raw Fetch) |
| `schema` | `object` (omitted) | JSON Schema; valid **only** when `format: "json"` (rejected with `raw`/`markdown`) |
| `contextId` | `string` (omitted) | Saved Browserbase [context](https://docs.browserbase.com/platform/browser/core-features/contexts) ID for authenticated cookies |
| **`allowedDomains`** | `string[]` (`[]`, max **1,000**) | Item ≤253 chars; covers subdomains (`example.com` allows `www.example.com`). Empty = allow all. Non-matching initial URL **or** redirect target (with `allowRedirects: true`) returns HTTP `400` **before** fetching |

```bash
curl -sS -X POST "https://api.browserbase.com/v1/fetch" \
  -H "X-BB-API-Key: $BROWSERBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com/docs",
    "allowRedirects": true,
    "allowedDomains": ["example.com"],
    "format": "markdown"
  }'
```

### Response Envelope & Authenticated Fetch (`contextId`)

Response JSON fields: `statusCode` (target HTTP status — **always check before reading `content`!**), `headers`, `content` (string for `raw`/`markdown`, object for `json`, Base64 when `encoding: "base64"`), `contentType`, `encoding` (`"utf-8" | "base64"`). Note slight schema drift: `skills/fetch/SKILL.md` and `REFERENCE.md` include `id`, while `platform/fetch/overview` omits `id` in its sample envelope.

**`contextId` rules:**
- Sends **cookies only** (respects domain/path scoping across redirects; drops expired cookies). Cannot authenticate apps requiring JS-generated per-session `Authorization` tokens.
- **Read-only:** `Set-Cookie` headers are NOT written back to the context.
- **Date cutoff:** context must have been saved **on or after September 1, 2026** (older contexts require one browser session with `persist: true` first).
- **BYOS:** reads S3 contexts via existing `s3:GetObject` role; IAM/KMS errors return HTTP `400`.

### Limits, Errors & Timeout Doc Conflict

| HTTP Status | Meaning |
|---|---|
| `400` | Invalid URL/params, `schema` without `format: "json"`, disallowed host/redirect under `allowedDomains`, or missing/unreadable `contextId` |
| `429` | Concurrent / rate limit exceeded (5 Fetch/s) — back off and retry |
| **`502`** | Response body **> 5 MB** (`Bad Gateway`) **OR** TLS certificate verification failed (`SSL Error`) |
| `504` | Upstream timeout — see conflicting values below |

> **Timeout doc conflict (verified Dec 2026):**
> - Live `docs.browserbase.com/platform/fetch/overview` (Pub. 2026-12-17): **30 s** for the page itself (`fetch timed out`) and **45 s** for Fetch to start answering (`more than 45 seconds to fetch`).
> - Older `docs.browserbase.com/platform/fetch/overview.md` (indexed 2026-11-26), `skills/fetch/SKILL.md`, `skills/fetch/REFERENCE.md`, and blog (2026-07-29): **60 s** default timeout (non-configurable).
> Design client logic assuming a **30–45 s** practical ceiling.

### Browserbase Pricing & Rate Limits

| Plan | Monthly | Fetch Incl. | Fetch Rate | Raw Fetch Overage | Extract Overage (MD/JSON) | With Proxies (Fetch / Extract) | Proxy Incl. / Overage | Search Incl. (2/s) |
|---|---|---|---|---|---|---|---|---|
| **Free** | `$0` | 1,000 | 5/s | N/A | N/A | N/A | 0 GB / N/A | 1,000 |
| **Developer** | `$20` | 1,000 | 5/s | `$1 / 1k` | `$4 / 1k` | `$4 / 1k` · `$7 / 1k` | 1 GB / `$12/GB` | 1,000 (`$5/1k` def.) |
| **Startup** | `$99` | 10,000 | 5/s | `$0.50 / 1k` | `$4 / 1k` | `$4 / 1k` · `$7 / 1k` | 5 GB / `$10/GB` | 1,000 (`$5/1k` def.) |
| **Scale** | Custom | Custom | Custom | Custom | Custom | Custom | Usage-based | Custom |

*Notes:* Browser allocations are separate (Free 1 hr/3 conc; Dev 100 hrs/25 conc, `$0.12/hr` overage; Startup 500 hrs/100 conc, `$0.10/hr`). Alternate Search overage tiers: Parallel Fast `$1/1k`, Parallel Advanced `$5/1k`, Exa Fast `$7/1k`, Exa Deep `$12/1k`.

### Hard Safety Ban

Official repo: `github.com/browserbase/skills` (`skills/fetch/SKILL.md`, `skills/fetch/REFERENCE.md`, `skills/browser/SKILL.md`). Note: `skills/deep-research/SKILL.md` returned **404 on `main`** as of Dec 2026, though historical commits (`fb7387b`, `7895021`) remain indexed.

> **HARD BAN:** Do **NOT** follow Browserbase `skills/browser/SKILL.md` or historical `skills/deep-research/SKILL.md` instructions to auto-solve CAPTCHAs, run Verified/stealth browsers to defeat bot checks, or bypass bot walls / anti-bot challenges. If Fetch returns a CAPTCHA, challenge page, or bot-detection block, **stop and report the block** (or let the user complete it directly in a visible UI).

---

## Sources

- TinyFetch API Reference: https://docs.tinyfish.ai/tinyfetch/reference.md (redirected from https://docs.tinyfish.ai/fetch-api/reference.md)
- TinyFetch Fetch Endpoint: https://docs.tinyfish.ai/tinyfetch/api/fetch.md
- TinyFetch Overview: https://docs.tinyfish.ai/tinyfetch.md
- TinyFish Limits: https://docs.tinyfish.ai/account-billing/limits (redirected from https://docs.tinyfish.ai/limits)
- TinyFish Pricing: https://tinyfish.ai/pricing
- TinyFish Agent Endpoints: https://docs.tinyfish.ai/tinyagent/api/agent/endpoints.md
- TinyFish Browser: https://docs.tinyfish.ai/tinybrowser.md
- TinyFish MCP Integration: https://docs.tinyfish.ai/mcp-integration
- TinyFish MCP Tools Reference: https://docs.tinyfish.ai/mcp-integration/tools.md
- TinyFish Cookbook & Skills: https://github.com/tinyfish-io/tinyfish-cookbook · https://raw.githubusercontent.com/tinyfish-io/tinyfish-cookbook/main/skills/tinyfish-api/SKILL.md · https://raw.githubusercontent.com/tinyfish-io/tinyfish-cookbook/main/skills/use-tinyfish/SKILL.md
- TinyFish MCP Server & Plugins: https://github.com/tinyfish-io/tinyfish-mcp-server · https://github.com/tinyfish-io/tinyfish-web-agent-integrations
- Browserbase Fetch Overview: https://docs.browserbase.com/platform/fetch/overview (plus older indexed https://docs.browserbase.com/platform/fetch/overview.md)
- Browserbase Fetch API Reference: https://docs.browserbase.com/reference/api/fetch-a-page.md
- Browserbase Fetch Proxies: https://docs.browserbase.com/platform/fetch/proxies
- Browserbase Authenticated Fetch: https://docs.browserbase.com/platform/fetch/authenticated-fetch
- Browserbase Plans & Pricing: https://docs.browserbase.com/account/billing/plans
- Browserbase Skills Repo: https://github.com/browserbase/skills · https://raw.githubusercontent.com/browserbase/skills/main/skills/fetch/SKILL.md · https://raw.githubusercontent.com/browserbase/skills/main/skills/fetch/REFERENCE.md · https://raw.githubusercontent.com/browserbase/skills/main/skills/browser/SKILL.md
