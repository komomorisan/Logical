# Kagi & SearXNG

Verified as of Dec 2026

> **Companion guides:** [provider-routing.md](../provider-routing.md) · [query-craft-and-safety.md](../query-craft-and-safety.md) · [web-search SKILL.md](../../SKILL.md)

Paired manual for **privacy-first metasearch**: **Kagi** (managed paid Search API v1 + Extract + legacy v0 add-ons + free Small Web RSS) and **SearXNG** (AGPL-3.0 self-hosted metasearch across 262 engines, zero API fees, search-only).

---

## 1. At-a-Glance Comparison

| Dimension | Kagi API | SearXNG (Self-Hosted) |
|---|---|---|
| **Architecture** | Managed metasearch: **12 upstream sources** in parallel, proxied + SlopStop + single re-rank | Open-source **AGPL-3.0** metasearch: **262 engines** (**80 enabled by default**); self-host or volunteer instances |
| **Extract / JS** | `POST /api/v1/extract` (≤10 URLs → Markdown, $4/1k); inline `extract` on `/search` | **Search-only** — no page extraction, no JS rendering, no Markdown output |
| **Auth** | **v1:** `Authorization: Bearer <key>` (or OAuth on hosted MCP). **v0 legacy:** `Authorization: Bot <token>` | None built-in (network/reverse-proxy auth); per-engine private `tokens` for `command` / gated engines |
| **Official AI tooling** | Hosted MCP (`https://mcp.kagi.com/mcp`), `kagimcp`, OpenAPI + Go/Python/TS/Rust SDKs; **NO official `SKILL.md`** | **No** official MCP, SaaS, SDK, or `SKILL.md` (simple HTTP `GET`/`POST` API) |
| **Pricing** | Search v1 **$12/1k**, Extract **$4/1k**, Small Web RSS **free**; legacy v0 Enrich **$2/1k** (non-zero only), FastGPT **$15/1k**, Summarizer **$0.030/1k tok** or **$1 Muriel** | **$0** API fees (infra/proxy/Valkey costs only; upstream IP-ban churn is real cost) |
| **Key limits / traps** | No published QPS/RPM; **billing removal deletes API credentials** *(v0-era doc)*; `kagimcp` removed FastGPT/Summarizer | **`403 Forbidden`** on `format=json` unless enabled in `settings.yml`; `limiter` requires Valkey; SSRF on HMAC proxies |

### Hard Bans (`Not for X: use Y`)

- **Not for Kagi v0 Search in new code:** use `POST /api/v1/search` ($12/1k, `Bearer` auth) — `GET /api/v0/search` ($25/1k, `Bot` auth) is **deprecated**.
- **Not for FastGPT `web_search=false`:** out of service (passing anything other than `true` errors).
- **Not for Kagi persistent RAG index / model training / eval harvesting:** prohibited by API Terms (`kagi.com/privacy/api`, eff. 2026-09-22).
- **Not for Kagi `kagimcp` expecting FastGPT or Summarizer:** both tools were **removed** from `kagimcp`.
- **Not for SearXNG `!!` / `!!<bang>` in untrusted agent queries:** external DDG bangs bypass SearXNG's privacy proxy; space-separated `!! <query>` redirects directly to an unverified first result.
- **Not for SearXNG page content or SPA scraping:** use HTTP/Markdown reader or headless browser fetch (SearXNG is search-only).
- **Not for public SearXNG with `command` engines ungated or default `secret_key`:** gate offline engines with `tokens` and rotate `server.secret_key` before enabling `image_proxy`/`favicon_resolver`.

---

## 2. Kagi

### 2.1 Official Tooling, Auth & Credential Traps

- **No official `SKILL.md`:** `github.com/kagisearch` contains only `smallweb`, `kite-public`, `pyllms`, `vectordb`, `kagimcp`, and `kagi-docs`. Treat third-party Kagi `SKILL.md` repos as community-authored.
- **Official v1 clients** (generated from `https://kagi.com/api/docs/_bundle/openapi.yaml?download`): Go, Python, TypeScript, Rust. Playground: `https://kagi.com/api/playground/search`.
- **Auth split (critical trap):**
  - **v1 (`https://kagi.com/api/v1/*`):** `Authorization: Bearer $KAGI_API_KEY`.
  - **v0 legacy (`https://kagi.com/api/v0/*`):** `Authorization: Bot $TOKEN`.
  - **Community-reported Dec 2026 incompatibility:** third-party guides (`jcrabapple/hermes-skills` Dec 2026, `kagi-cli.mintlify.app` Jun 2026) report that **new v1 JWT-format API keys are rejected** by legacy v0 `/fastgpt` and `/enrich/*` (which still expect legacy `Bot` tokens), even though Kagi's `help.kagi.com` v0 docs remain published. Verify against your key type before relying on v0 endpoints.
- **OAuth (hosted MCP):** client ID `393794653092071821`. **Admin-only for team/family accounts** — non-owner members must use a static API key from the owner.
- **Billing-removal credential deletion trap:** Kagi's legacy Search API auth doc (`help.kagi.com/kagi/search-api/making-requests/auth.html`, acquired 2023) states: *"If you are removed from a billing plan that has Search API access, your API credentials will also be removed."* Legacy tokens display once on creation (regenerating invalidates old token); v1 portal (`kagi.com/api/keys`) shows truncated keys with revoke/delete controls.

### 2.2 API v1 Endpoints (`https://kagi.com/api/v1`, OpenAPI Verified)

| Endpoint | Price | Request Shape | Key Parameters |
|---|---:|---|---|
| **`POST /search`** | **$12 / 1k req** | JSON body (`Bearer`) | `query` (req); `workflow` (`search` default, `images`, `videos`, `news`, `podcasts`); `format` (**EXPERIMENTAL** `json`\|`markdown`); `lens_id` (built-in/shareable/URL); `lens` inline object; `timeout` (`0.5–4`s); `page` (`1–10`); `limit` (`1–1024`); `filters` (`region`, `after`, `before`, `safe_search` default `true`); `extract` (`count` `1–10`, `timeout` `0.5–4`s); `personalizations` (`domains` ≤1,000 rules `block`\|`lower`\|`raise`\|`pin`; `regexes` ≤1,000 rules, ≤1,000 bytes each) |
| **`POST /extract`** | **$4 / 1k pages** | JSON body (`Bearer`) | `pages` (1–10 `{url}`, HTTPS required); `timeout` (`0.5–10`s); `format` (**EXPERIMENTAL** `json`\|`markdown`) |
| **`GET /smallweb/feed/`** | **Free** | RSS (`https://kagi.com/api/v1/smallweb/feed/`) | `limit` (optional integer) — recent non-commercial personal sites |

- **Inline `lens` object fields:** `sites_included[]`, `sites_excluded[]`, `keywords_included[]`, `keywords_excluded[]`, `file_type` (e.g., `pdf`), `time_after`, `time_before`, `time_relative` (`day`\|`week`\|`month`), `search_region` (ISO-3166-1 Alpha-2 or `no_region`).
- **Account inheritance:** `/api/v1/search` inherits the key owner's Kagi account preferences (lenses, upranks/downranks/blocklists, snippet length).
- **SlopStop & upstream privacy:** Queries fan out to **12 upstream sources** proxied through Kagi (upstreams never see caller IP/user). SlopStop labels/demotes confirmed AI-generated spam domains.
- **HTTP 200 partial failure & tracing:** `/extract` returns `meta` (`trace`, `node`, `ms`; also `X-Kagi-Trace` header), `data[]` (`url`, `markdown`, per-page `error`), and `errors[]` (`code` e.g. `extract.invalid_url`, `url`, `message`, `location`). **Always check `data[].markdown` and `data[].error` per URL.**
- **HTTP error codes:** `400` invalid params, `401` missing/bad token, `403` IP not authorized, `429` rate limited or quota exhausted (**no numerical QPS/RPM published**), `500` server error.
- **Billing cadence:** pay-as-you-go, invoiced every **30 days or when usage hits $100** (`kagi.com/api/pricing`). Separate from consumer subscription; existing v0 credits work on v1.

```bash
# Search v1 with inline lens + date bound + top-3 page extracts
curl -sS https://kagi.com/api/v1/search \
  -H "Authorization: Bearer ${KAGI_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"query":"Rust async cancellation","limit":10,"lens":{"sites_excluded":["medium.com"],"time_relative":"month"},"extract":{"count":3,"timeout":3}}'

# Bulk Extract v1 (1–10 HTTPS URLs)
curl -sS https://kagi.com/api/v1/extract \
  -H "Authorization: Bearer ${KAGI_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"pages":[{"url":"https://docs.rs/tokio/latest/tokio/"}],"timeout":8}'
```

### 2.3 Legacy v0 Endpoints (`https://kagi.com/api/v0`, `Authorization: Bot $TOKEN`)

| Endpoint | Status | Pricing | Notes & Traps |
|---|---|---|---|
| `GET /search` | **Deprecated** | $25 / 1k | Use v1 `POST /api/v1/search` ($12/1k) instead |
| `GET /enrich/web` (**Teclis**) | Live (v0) | **$2 / 1k** | Non-commercial/small-web index; param `q`; **billed ONLY on non-zero results** |
| `GET /enrich/news` (**TinyGem**) | Live (v0) | **$2 / 1k** | Non-mainstream news/discussions; param `q`; **billed ONLY on non-zero results** |
| `POST /fastgpt` | Live (v0) | **$15 / 1k** | Body: `{query, cache (true), web_search (true)}`. **`web_search=false` ($1.50/1k) is Out of service** (errors!). Cached = free. Returns `output`, `tokens`, `references[]` |
| `GET/POST /summarize` | Live (v0) | **$0.030/1k tok** ($0.025 Kagi Ultimate) · **$1 flat `muriel`** | Exclusive `url` OR `text` (**1 MB** max req). `engine`: `cecil` (default), `agnes`, `daphne` *(soon-to-be-deprecated)*, `muriel`. `summary_type`: `summary`\|`takeaway`. `target_language`: 29 codes (incl. `ZH`, `ZH-HANT`). `cache` default `true` (**set `false` for sensitive docs**). **In+out tokens billed, capped at 10,000 tokens**; cached = free. Supports HTML, PDF, PPTX, DOCX, MP3/WAV, YouTube (exp.), scanned PDF/image OCR |

### 2.4 Official MCP (`github.com/kagisearch/kagimcp`)

- **Hosted:** `https://mcp.kagi.com/mcp` (OAuth client ID `393794653092071821` or `Authorization: Bearer <key>`). Local: `uvx kagimcp` (`KAGI_API_KEY`). Self-host: Docker multi-tenant HTTP mode + `KAGI_MCP_PUBLIC_URL`.
- **Exposed tools (ONLY 2):** **`kagi_search_fetch`** (web/news/videos/podcasts/images + optional extracts, filters, lenses) and **`kagi_extract`** (URL → Markdown).
- **Removed:** **`kagi_fastgpt` and `kagi_summarizer` were removed** *(README notes both are planned to return later)*.
- **Env vars:** `KAGI_SEARCH_TIMEOUT` (10), `KAGI_EXTRACT_TIMEOUT` (30), `KAGI_MAX_RETRIES` (2; `0` disables), `KAGI_HIDDEN_PARAMS` (comma list from `workflow,extract_count,limit,include_domains,exclude_domains,time_relative,after,before,file_type,lens_id`), `KAGI_SEARCH_FORMAT` (`json` default \| `markdown`), `KAGI_MCP_PUBLIC_URL`.

```bash
claude mcp add kagi https://mcp.kagi.com/mcp --transport http --client-id 393794653092071821 --scope user
# Or static API key:
claude mcp add kagi https://mcp.kagi.com/mcp --transport http --header "Authorization: Bearer ${KAGI_API_KEY}" --scope user
```

### 2.5 Terms & Benchmark Caveat

- **API ToS (`kagi.com/privacy/api`, effective 2026-09-22):** Feeding Results to AI models for end users is **permitted**. **Prohibited:** persistent caching/DB/derivative index, training/fine-tuning competing search/translation/summarization models or harvesting eval datasets, reselling raw Results as standalone feed/API, sending sensitive PII (health, payment, gov ID, biometrics, children, precise location). Liability cap: max($500, 12-mo fees); Delaware law; no default SLA.
- **Benchmark caveat:** `kagi.com/products/api` reports Kagi #1 URL recall (41% vs Exa 38%, Bing 38%, Brave 33%, Parallel 32%, Yandex 29%, Serper 28%) across 8 benchmarks (6,789 Qs) and 35% fewer tokens/answer — **vendor self-published**, verify independently for your domain.

---

## 3. SearXNG

### 3.1 Core Specs & `403 Forbidden` JSON Trap

- **License:** **AGPL-3.0** (`github.com/searxng/searxng/blob/master/LICENSE`). Self-hosted Python/Flask metasearch proxy.
- **Engines:** **262 supported engines, 80 enabled by default** (`configured_engines.html`, docs build `2026.12.26`). **Search-only** — no page extraction, no JS rendering.
- **Endpoints:** `GET /`, `GET /search`, `POST /`, `POST /search`. **`POST` expects `application/x-www-form-urlencoded` (NOT JSON body).**
- **`403 Forbidden` trap:** Default `searx/settings.yml` sets `search.formats: [html]` only! Requesting `format=json` (or `csv`/`rss`) returns **`403 Forbidden`** until explicitly enabled (and many public instances keep them disabled). Note: a reverse proxy/WAF can also return 403 even when `json` is enabled.

| Parameter | Default / Values | Notes |
|---|---|---|
| `q` *(required)* | string | Forwarded to upstream engines; engine operators like `site:` only work on engines that support them |
| `categories` | CSV | e.g., `general`, `news`, `it`, `science`, `images`, `videos`, `map`, `music` |
| `language` | from `settings.yml` | Language code filter |
| `pageno` | `1` | Pagination index (engine-dependent) |
| `time_range` | `day`, `month`, `year` | Ignored by engines without time-range support |
| `format` | `html` (`json`, `csv`, `rss`) | **Returns HTTP 403** unless listed under `search.formats` in `settings.yml` |
| `safesearch` | `0`, `1`, `2` | From `settings.yml`; engine-dependent |
| `theme` | `simple` | Instance-configured UI themes |

```yaml
# Minimal /etc/searxng/settings.yml to unlock JSON API safely behind private network/auth
use_default_settings: true
server:
  secret_key: "<64-hex-random-secret>"   # NEVER leave "ultrasecretkey"!
  limiter: true                          # Requires Valkey below
  image_proxy: false                     # Enable only with rotated secret_key + SSRF egress guard
search:
  formats:
    - html
    - json
valkey:
  url: valkey://localhost:6379/0
```

```bash
curl -sS "http://127.0.0.1:8888/search?q=!gh+searxng&format=json&time_range=month"
curl -sS -X POST "http://127.0.0.1:8888/search" -d "q=cve+2026&categories=it,general&format=json"
```

### 3.2 Search Syntax & Privacy/Redirect Traps

| Syntax | Example | Behavior & Risk |
|---|---|---|
| **`!`** engine / category | `!wp paris`, `!map !ddg !wp paris`, `!images ...` | Chainable & inclusive engine/category selection; abbreviations accepted |
| **`:`** language | `:fr !wp Wau Holland` | Language override for the query |
| **`!!<bang>`** external DDG bang | `!!wfr Wau Holland` | **PRIVACY TRAP:** jumps straight to external search engine — SearXNG **cannot** proxy or protect privacy |
| **`!! <query>`** *(space-separated)* | `!! Wau Holland` | **REDIRECT TRAP:** "Feeling Lucky" HTTP redirect to first result — unverified target, breaks privacy; **dangerous for agents/auto-followers** |
| Special queries | `random uuid`, `avg 1 2 3`, `md5 text`, `sha512 text`, `user-agent` | Local utility modules (some require activation in settings) |

### 3.3 Limiter, Valkey & Upstream IP-Ban / CAPTCHA Churn

- **`server.limiter: true`** (`admin/searx.limiter.html`) **requires `valkey.url`** (`valkey://...`) for dynamic rate limiting (`searx.limiter.is_installed()` is `false` without Valkey).
- **`/etc/searxng/limiter.toml` key knobs:**
  - `ipv4_prefix = 32`, `ipv6_prefix = 48` (subnet bucketing).
  - `trusted_proxies = ['127.0.0.0/8', '::1']` — client IP is extracted from `X-Forwarded-For` / `X-Real-IP` **only** when request originates from a trusted proxy.
  - `[botdetection.ip_limit]`: `filter_link_local = false`, `link_token = false`.
  - `[botdetection.ip_lists]`: `pass_ip` overrides **all** bot checks (even `curl` UA); `block_ip` hard-blocks; `pass_searxng_org = true` allowlists `check.searx.space`.
- **Upstream IP-ban / CAPTCHA churn (`settings_search.html` `suspended_times`, seconds; `0` disables):**
  - `SearxEngineAccessDenied` (HTTP `402`/`403`): **`86400`** (24h — *older commit `2be14588` used `180`s; current Dec 2026 docs show `86400`s!*)
  - `SearxEngineCaptcha`: **`86400`** (24h)
  - `SearxEngineTooManyRequests` (HTTP `429`): **`3600`** (1h)
  - `recaptcha_SearxEngineCaptcha` (Google): **`604800`** (**7 days**)
  - `cf_SearxEngineCaptcha` (Cloudflare): **`1296000`** (**15 days**); `cf_SearxEngineAccessDenied`: `86400` (24h)
  - Expect empty/degraded result sets on datacenter IPs when upstream engines trip `suspended_times` (tunable via `ban_time_on_fail` / `max_ban_time_on_fail`); use approved API engines or residential egress if reliability matters.

### 3.4 Security Surface: Offline `command` Engines & SSRF Proxies

- **Offline `command` engines (`dev/engines/offline/command-line-engines.html`):** Run arbitrary shell commands (`command: ['find', '.', '-name', '{{QUERY}}']`, `query_type`: `path` or `enum`, `working_dir`, `delimiter` or `parse_regex`). **Always gate with `tokens: ['<secret>']`** (`settings_engines.html` Private Engines — hidden from UI, Preferences, and `/config` unless caller presents a valid token via Preferences "Engine tokens"). Never expose ungated `command` engines on a reachable instance.
- **`/image_proxy` & `/favicon_proxy` SSRF/proxy surface** *(code-verified in `searx/webapp.py`, `searx/favicons/proxy.py`; no specific CVE cited/verified here)*:
  - `image_proxy` defaults to `false` in `searx/settings.yml`, **but is set `true` in `utils/templates/etc/searxng/settings.yml`**! Cap is 5 MB, uses server memory.
  - `favicon_resolver` defaults to `""` (off); options: `duckduckgo`, `allesedv`, `google`, `kagi`, `yandex` (7-day default cache in `favicon.toml`). Enabling a resolver auto-enables `/favicon_proxy` outbound fetches (`google` leaks queried domains to Google — prefer `duckduckgo` or leave off).
  - **HMAC secret trap:** Both proxies authorize target URLs/authorities using an **HMAC derived from `server.secret_key`**. Leaving the template placeholder `"ultrasecretkey"` lets anyone forge signed proxy requests to turn SearXNG into an SSRF/open proxy against internal networks. Always generate a unique random `secret_key` and lock `image_proxy` / `favicon_resolver` in `preferences.lock` if exposing externally.

---

## 4. When to Choose Each Provider

| Scenario | Best Choice | Why |
|---|---|---|
| High-recall agent research, low AI slop, 12-source fusion | **Kagi API v1** | Proxied multi-engine rerank + SlopStop + inline Markdown extracts |
| Indie / non-commercial web discovery ($0) | **Kagi Small Web RSS** | Free `GET /api/v1/smallweb/feed/` (pair with v0 Teclis/TinyGem if legacy token available) |
| Air-gapped / self-hosted / zero per-query bill | **SearXNG** | AGPL-3.0, private internal search (`command` + `tokens`), 262 engines |
| Production agent search without babysitting CAPTCHAs | **Kagi API v1** (not SearXNG) | SearXNG datacenter IPs hit 7-day Google / 15-day Cloudflare suspensions |

---

## 5. Sources

- **Kagi (official):** [api/docs](https://kagi.com/api/docs) · [OpenAPI YAML](https://kagi.com/api/docs/_bundle/openapi.yaml?download) · [api/pricing](https://kagi.com/api/pricing) · [products/api](https://kagi.com/products/api) · [privacy/api](https://kagi.com/privacy/api) · [kagimcp](https://github.com/kagisearch/kagimcp) · [github.com/kagisearch](https://github.com/kagisearch) · [help: search.html](https://help.kagi.com/kagi/api/search.html) · [search-legacy.html](https://help.kagi.com/kagi/api/search-legacy.html) · [quick-start.html](https://help.kagi.com/kagi/api/quick-start.html) · [enrich.html](https://help.kagi.com/kagi/api/enrich.html) · [fastgpt.html](https://help.kagi.com/kagi/api/fastgpt.html) · [summarizer.html](https://help.kagi.com/kagi/api/summarizer.html) · [smallweb.html](https://help.kagi.com/kagi/api/smallweb.html) · [legacy auth.html](https://help.kagi.com/kagi/search-api/making-requests/auth.html)
- **Kagi (community notes flagged):** [kagi-cli coverage](https://kagi-cli.mintlify.app/reference/coverage) · [hermes-skills kagi-tools-guide](https://raw.githubusercontent.com/jcrabapple/hermes-skills/main/kagi-tools-guide/SKILL.md)
- **SearXNG (official):** [dev/search_api.html](https://docs.searxng.org/dev/search_api.html) · [user/search-syntax.html](https://docs.searxng.org/user/search-syntax.html) · [user/configured_engines.html](https://docs.searxng.org/user/configured_engines.html) · [admin/searx.limiter.html](https://docs.searxng.org/admin/searx.limiter.html) · [admin/searx.favicons.html](https://docs.searxng.org/admin/searx.favicons.html) · [admin/installation-searxng](https://docs.searxng.org/admin/installation-searxng) · [settings_server.html](https://docs.searxng.org/admin/settings/settings_server.html) · [settings_search.html](https://docs.searxng.org/admin/settings/settings_search.html) · [settings_engines.html](https://docs.searxng.org/admin/settings/settings_engines.html) · [command-line-engines.html](https://docs.searxng.org/dev/engines/offline/command-line-engines.html) · [LICENSE (AGPL-3.0)](https://github.com/searxng/searxng/blob/master/LICENSE) · [searx/settings.yml](https://github.com/searxng/searxng/blob/master/searx/settings.yml) · [searx/webapp.py](https://github.com/searxng/searxng/blob/fe52290e653e969c959b3160c1a09f02e751efd2/searx/webapp.py) · [searx/favicons/proxy.py](https://github.com/searxng/searxng/blob/0037d43d872f44033d7ae3677651362ca19462b3/searx/favicons/proxy.py)
