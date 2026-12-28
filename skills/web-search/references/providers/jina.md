# Jina AI (`r.jina.ai` · `s.jina.ai` · `api.jina.ai` · `mcp.jina.ai`)

Verified as of Dec 2026
> **Companion guides:** [provider-routing.md](../provider-routing.md) · [query-craft-and-safety.md](../query-craft-and-safety.md) · [web-search SKILL.md](../../SKILL.md)

Single-vendor stack covering URL/PDF-to-Markdown (`r.jina.ai`), SERP+content search (`s.jina.ai`), multimodal embeddings/reranking, OCR (`jina-ocr-v1`), and closed-set decision/guardrail inference (`jina-decision-v1`), plus a remote Streamable HTTP MCP server (`mcp.jina.ai/v1`).

## Surface & Auth Matrix

| Surface | Endpoint | EU Residency | Auth | Keyless Limit | Paid Billing Basis |
|---|---|---|---|---|---|
| Reader | `GET https://r.jina.ai/<url>` · `POST https://r.jina.ai/` | `eu.r.jina.ai` | Optional (`Authorization: Bearer`) | `20 RPM`\* | Output tokens |
| Search | `GET https://s.jina.ai/{q}` (`?q=`) · `POST https://s.jina.ai/search` | `eu.s.jina.ai` | **Key required**\*\* | Blocked\*\* | **Flat ≥ 10,000 tokens/req** |
| Grounding (exp.) | `GET https://g.jina.ai/<statement>` | Not documented | Unknown\*\*\* | Not documented | Up to 20s, up to 100K tokens/req |
| Foundation API | `POST https://api.jina.ai/v1/{embeddings,multi-vector,rerank,classify,decisions,chat/completions}` | Not documented | Required | Blocked | Input tokens (`decisions` free output) |
| Remote MCP | `https://mcp.jina.ai/v1` (aliases `/mcp`, `/sse`; `r.jina.ai/mcp` → `308`) | Not documented | Optional per tool | 5 tools (see below) | Underlying API tokens |

- **Keyless Reader restrictions** (`r.jina.ai/llms-full.txt`): rejects `X-Set-Cookie`/`setCookies`, `storageState`, custom headers, and `X-Proxy-Url`; allocates no proxy; forwards `Forwarded: for=<client IP>`.
- **No OAuth 2.1:** Bearer API key only (`JINA_API_KEY`; free 10M-token key, no signup, at `https://jina.ai/api-key/`). `X-Web-Bot-Auth: 1|0` controls HTTP Message Signatures (paid keys signed by default).
- \* **Doc conflict:** `jina.ai/api-dashboard/pricing/`, `rate-limit/`, and `llms-full.txt` state `20 RPM` keyless Reader; `SKILL.md`, `llms.txt`, and `reader/index.md` FAQ also list an IP limit of `10,000 req / 60s`. Budget for `20 RPM`.
- \*\* **Doc conflict:** `docs.jina.ai/api.md` labels `GET s.jina.ai/{q}` `Authentication: optional`, while `pricing/`, `rate-limit/`, `llms-full.txt`, and `r.jina.ai/llms-full.txt` state key required / blocked without a key. Always send a key to `s.jina.ai`.
- \*\*\* `g.jina.ai` appears in `jina.ai/llms.txt` as experimental fact-checking grounding; absent from `docs.jina.ai/api.md` excerpt and rate-limit tables.

## Remote MCP (`https://mcp.jina.ai/v1`)

| Tag | Keyless Tools | Key-Required Tools |
|---|---|---|
| `read` | `read_url` (full page only), `capture_screenshot_url` | `read_url` with `question` or OCR |
| `utility` | `primer`, `guess_datetime_url` | `extract_pdf` (arXiv, SSRN, OpenReview, ACL Anthology) |
| `search` | `search_jina_blog` | `search_web`, `search_arxiv`, `search_ssrn`, `search_images` |
| `rerank` | — | `sort_by_relevance`, `deduplicate_strings` |
| `decision` | — | `decide`, `security_check` |
| `research` | — | `deep_research` (backed by `deepsearch.jina.ai`; minutes-long) |

- **Version/count drift:** `SKILL.md` lists v1.17.2 (14 tools), `github.com/jina-ai/MCP` & `r.jina.ai/llms-full.txt` list 14 tools, `jina.ai/llms.txt` & `jina.ai/mcp/` list v1.18.0 (15 tools, adding `deep_research`), and a live `initialize` snapshot acquired 2026-12-28 reported v1.18.1.
- **URL query controls:** `?safety_filter=on` (screens returned text via `jina-decision-v1`; requires key, 1 decision call per 16 KB, ≤8s added, **nothing removed**), `?verify=on` (checks `read_url` passages answer `question`), `?max_tokens=<n>` (`0` disables truncation).
- **Tool filtering precedence:** `exclude_tools` > `exclude_tags` > `include_tools` > `include_tags`.
- **Unverified third-party report:** `yoloshii/gigaxity-deep-research` claims hosted `mcp.jina.ai/v1` routes search through `svip.jina.ai` and fails free 10M trial keys with HTTP 500 `Not enough credits`; official Jina docs state free keys work for `search_web`. Test with a free key before wiring hosted MCP search into critical paths.

```bash
claude mcp add -s user --transport http jina \
  "https://mcp.jina.ai/v1?safety_filter=on&verify=on&include_tags=search,read" \
  --header "Authorization: Bearer ${JINA_API_KEY}"
```

## Reader (`r.jina.ai`) & Search (`s.jina.ai`) Parameters

Headers on `GET`/`POST` map to camelCase JSON fields on `POST`.

| Header | Body Field | Values / Trap |
|---|---|---|
| `Accept` | — | `text/plain` (Markdown), `application/json` (`data.content`, `data.links`, `data.images`), `text/event-stream` |
| `X-Engine` | `engine` | `direct`, `browser`, `cf-browser-rendering` (`r.jina.ai/llms-full.txt` says `auto`, `browser`, `curl`, `cf-browser-rendering` — drift!) |
| `X-Respond-With`\* | `respondWith` | `content` (default), `markdown`, `html`, `text`, `screenshot`, `pageshot`, `frontmatter`, `readability`, `readerlm-v2`, `jina-ocr-v1` (`jina-ocr`), `vlm`, `pp-doclayoutv3` (per `r.jina.ai/llms-full.txt`). On `s.jina.ai`, `no-content` omits page bodies |
| `X-Respond-Timing` | `respondTiming` | `html`, `visible-content`, `mutation-idle`, `resource-idle`, `media-idle`, `network-idle` |
| `X-Target-Selector` | `targetSelector` | CSS selector(s) to extract only matching DOM nodes |
| `X-Remove-Selector` | `removeSelector` | CSS selector(s) to strip before formatting |
| `X-Wait-For-Selector` | `waitForSelector` | CSS selector(s) to wait for before capture (SPAs) |
| `X-With-Generated-Alt` | `withGeneratedAlt` | VLM alt-text for images — **incompatible with `X-Respond-With`** (silently ignored/unsupported per OpenAPI!) |
| `X-Page` | `page` | **Doc conflict:** `jina.ai/llms-full.txt` & `jina.ai/reader` say single positive integer (`2`); `docs.jina.ai/api.md` & `r.jina.ai/llms-full.txt` say integer, list, or range (`1,3,5-7`, max `35` pages, `0` = `1`) |
| `X-Token-Budget` | `tokenBudget` | Hard cap: **exceeding fails the request** (`409 BudgetExceededError`). Ignored on `s.jina.ai` |
| `X-Max-Tokens` | `maxTokens` | Truncates output to N tokens (`0` disables on MCP) — use when you want partial text instead of failure |
| `X-Assert-Status-Code` | `assertStatusCode` | Fails with `422` if target HTTP status differs |
| `X-Timeout` | `timeout` | `1`–`180` seconds |
| `X-No-Cache` / `DNT` | `noCache` / `zeroDataRetention` | Bypass cache (`X-Cache-Tolerance: 0`) / skip caching & indexing |
| `X-Retain-Images` / `-Links` / `-Media` | `retain*` | Images: `all\|none\|alt\|all_p\|alt_p`; Links: `all\|none\|text\|gpt-oss`; Media: `link\|none\|text\|image\|html` |
| `X-Preset` | `preset` | `reader`, `index`, `research`, `agent`, `spider`, `ocr`/`ocr+`/`ocr++`, `pdf`/`pdf+`/`pdf++` |
| `X-Robots-Txt` | `robotsTxt` | Honor target `robots.txt` (bot token or bool) |
| `X-Site` (`s.jina.ai`) | `site` | Pin single domain; `s.jina.ai` also takes query params `q`, `count`, `num`, `gl`, `hl`, `location`, `filetype`, `intitle`, `loc`, `nfpr`, `engine` (`google\|bing\|reader`) |

- \* `SKILL.md` passes `X-Return-Format: markdown` while OpenAPI/`docs.jina.ai` define `X-Respond-With` (`r.jina.ai/llms-full.txt` treats them as aliases). Prefer `X-Respond-With` for exact compatibility.
- **OCR cost multiplier:** `X-Respond-With: jina-ocr-v1` renders each page as an image and parses to Markdown at **40× the tokens of a plain read per page**. Always combine with `X-Page` on long PDFs; test 1 page first.
- **No partial-read trap:** Do not pass `X-With-Generated-Alt: true` together with `X-Respond-With` — drop `X-Respond-With` or use `X-Retain-Images: all_p` instead (unverified whether `all_p` bypasses the conflict).

```bash
# Clean JS-rendered read with strict status assertion + truncation (not hard fail)
curl -X POST "https://r.jina.ai/" \
  -H "Authorization: Bearer ${JINA_API_KEY}" \
  -H "Accept: application/json" -H "Content-Type: application/json" \
  -H "X-Engine: browser" -H "X-Respond-Timing: network-idle" \
  -H "X-Target-Selector: main, article" -H "X-Assert-Status-Code: 200" \
  -H "X-Max-Tokens: 12000" \
  -d '{"url": "https://example.com/docs"}'

# Scanned PDF OCR — restrict pages first (40x token cost per page!)
curl "https://r.jina.ai/https://arxiv.org/pdf/2409.10173" \
  -H "Authorization: Bearer ${JINA_API_KEY}" \
  -H "X-Respond-With: jina-ocr-v1" -H "X-Page: 1-3"

# SERP-only (avoid paying extra tokens for unneeded page bodies; still >=10k tokens/req!)
curl "https://s.jina.ai/?q=jina+decision+v1&gl=US&hl=en" \
  -H "Authorization: Bearer ${JINA_API_KEY}" \
  -H "Accept: application/json" -H "X-Respond-With: no-content"
```

## `jina-decision-v1` Guardrails & Security Checks

`POST https://api.jina.ai/v1/decisions` runs `jina-decision-v1` (25.2B MoE / 3.8B active, 32K context, single forward pass, **no generated text**). Price: **$0.02 / 1M input tokens** on Jina API ($0.03 / 1M on Elastic Inference Service); output and per-request fees are `$0`. Vendor-reported scores: Decision Index 0.3 `69.81` (37 benchmarks), Security Index v1 `82.3` (14 tasks).

- **Question types:** `choice` (2–255 options → choice, confidence, probs), `noul` (yes probability), `score` (2–10 ordered levels → expected score).
- **MCP `security_check` named packs:** `direct-injection`, `indirect-injection`, `tool-guardrails`, `command-safety`, `secret-exfiltration`, `malicious-skills`, `policy-refusal`, `security-triage`.
- **Pattern:** screen fetched web text with a `noul` prompt-injection question; gate proposed bash/tool calls with JSON `state` (`noul` block? + `choice` risk type). Combine probabilities with deterministic code invariants and hold on low confidence. Note: `?safety_filter=on` on MCP flags/screens text and **removes nothing** — your caller must inspect and act on the verdict.

## Pricing, Bundles & Rate-Limit Doc Conflict

- **Token bundles** (`jina.ai/api-dashboard/pricing/`, `llms.txt`, `SKILL.md`): Free trial `10M` tokens (`$0`) · `1B` = `$50` (`$0.050/1M`) · `11B` = `$500` (`$0.045/1M`) · `110B` = `$5,000` (`$0.045/1M`). Reader max concurrency ~4,000 (auto-scaled).

| Endpoint | `pricing/` · `rate-limit/` · `llms-full.txt` | `docs.jina.ai/api.md` |
|---|---|---|
| `r.jina.ai` | No key `20 RPM` · Free `500` · Paid `500` · Prem `5,000 RPM` (avg `7.9s`) | Free/Paid `500 RPM` · Prem `5k RPM` |
| `s.jina.ai` | Key req · Free `100` · Paid `100` · Prem `1,000 RPM` (avg `2.5s`, **min 10K tok/req**) | "optional" auth\* · `100 RPM` · Prem `1k RPM` |
| `/v1/embeddings` | Free `100 RPM / 100K TPM` · Paid `500 / 2M` · Prem `5,000 / 50M` | Free `500 RPM / 1M TPM` · Paid `500 / 10M` · Prem `5,000 / 100M` |
| `/v1/rerank` | Free `100 RPM / 100K TPM` · Paid `500 / 2M` · Prem `5,000 / 50M` | Free `500 RPM / 1M TPM` · Paid `500 / 10M` · Prem `5,000 / 100M` |
| `/v1/chat/completions` | Not listed | Free `100 RPM / 500K TPM` · Paid `100 / 5M` · Prem `1,000 / 50M` |

Plan client throttles against the **stricter** `pricing/`/`rate-limit/` column until verified against live `429` responses.

## Model License Trap (`CC-BY-NC-4.0`)

Hosted API usage is separate from weight redistribution. If self-hosting or shipping weights commercially, check licenses carefully:

| License | Models |
|---|---|
| **`CC-BY-NC-4.0` (non-commercial)** | `jina-embeddings-v5.1-omni-{small,nano}` (released 2026-12-18), `v5-omni-*`, `v5-text-*`, **`v3`**, `jina-code-embeddings-{0.5b,1.5b}`, `jina-clip-v2`, `jina-reranker-{v3.5,v3,m0,v2-base-multilingual}`, `jina-colbert-v2`, **`jina-ocr-v1`**, **`jina-decision-v1`**, `jina-vlm`, `ReaderLM-v2`, `reader-lm-{0.5b,1.5b}` |
| **Qwen Research License** | `jina-embeddings-v4` |
| **Apache-2.0** | `jina-embeddings-v2-base-{en,zh,de,es,code}`, `jina-embedding-b-en-v1`, `jina-clip-v1`, `jina-reranker-v1-{base,turbo,tiny}-en`, `jina-colbert-v1-en` |

## Errors & Recovery

| HTTP | Reader (`r.jina.ai`) / API Code | Recovery |
|---|---|---|
| `400` | `ParamValidationError` / `INPUT_*` | Bad URL, selector, conflicting `X-Respond-With`, or input > model `max_tokens` |
| `401` | `Authentication{Failed,Required}Error` / `AUTH_*` | Add `Authorization: Bearer $JINA_API_KEY` |
| `402` | `TierFeatureConstraintError` / `InsufficientBalanceError` / `AUTHZ_*` | Top up credits or drop paid-only feature |
| `403` | `OperationNotAllowedError` / `AbuseAlleviationError` | Private IP, circular host, domain block, or backoff; do not loop |
| `409` | `ResourcePolicyDenyError` / `BudgetExceededError` / `CONFLICT_RESOURCE_BUSY` | Blocked by `robots.txt` or hit `X-Token-Budget` (switch to `X-Max-Tokens`) |
| `413` | `TargetFileTooLargeError` | Remote document exceeds fetch limit; slice or use another extractor |
| `422` | `SubmittedDataMalformedError` / `AssertionFailureError` | Empty/JS-only DOM → retry with `X-Engine: browser` + `X-Respond-Timing: network-idle`; or `X-Assert-Status-Code` mismatch |
| `429` | `RateLimitTriggeredError` / `RATE_*` | Honor `Retry-After` or attach/upgrade API key |
| `451` | `HarmfulContentError` | Refused by safety policy; do not retry unchanged |
| `501` / `503` / `504` | `ServiceFeatureNotConfiguredError` / `ServiceNodeResourceDrainError` / `SERVICE_TIMEOUT` | Drop unsupported flag (`501`) or retry with backoff (`503`/`504`) |

## When to Use vs. NOT Use

| Use Jina AI when | Do NOT use Jina AI when |
|---|---|
| Converting arbitrary JS-heavy URLs or PDFs to Markdown (`r.jina.ai`, 20 RPM keyless) | High-volume cheap web search where `<10k` tokens/req matters (`s.jina.ai` flat-bills ≥10k tokens) |
| EU-only scraping/search (`eu.r.jina.ai`, `eu.s.jina.ai`) | Self-hosting v3/v5/OCR/decision weights in a commercial product without a license |
| Academic PDF figure/table/equation extraction (`extract_pdf`) or OCR (`jina-ocr-v1` w/ `X-Page`) | Passing `X-With-Generated-Alt` with `X-Respond-With` (documented incompatibility) |
| Closed-set prompt-injection / tool-call gating (`jina-decision-v1`, `$0.02/1M`) | Hard-limiting Reader size when partial text beats failure (`X-Token-Budget` errors with `409`) |

- **Not for low-cost high-QPS search:** use You.com (`$5/1k`) or another SERP provider — `s.jina.ai` burns ≥10,000 tokens/req (`~$0.50/1k` at `$0.05/1M`, higher for large payloads).
- **Not for guaranteed prompt-injection removal on MCP:** `?safety_filter=on` screens and returns text without stripping payloads; enforce blocking in caller code.
- **Not for commercial self-hosted weights on v3/v5/v5.1/OCR/decision:** use Apache-2.0 v1/v2 or negotiate a commercial license (CC-BY-NC-4.0).
- **Not for blind full-PDF OCR:** `jina-ocr-v1` costs 40× plain-read tokens per page; always gate pages with `X-Page` or use `extract_pdf` / native text first.

## Gaps & Verification Notes

- `docs.jina.ai/api.md` is ~185 KB; only the opening Reader/API sections plus targeted extracts were read (exact `s.jina.ai` body enum defaults for `X-Engine` and `g.jina.ai` limits remain partially unverified).
- `github.com/jina-ai/MCP` README truncated after the Tools table; individual tool JSON schemas (beyond `deep_research` snippet) were not fetched in full.

## Sources

- https://jina.ai/SKILL.md
- https://jina.ai/llms.txt
- https://jina.ai/llms-full.txt
- https://jina.ai/reader
- https://jina.ai/reader/index.md
- https://jina.ai/mcp/
- https://jina.ai/api-dashboard/pricing/
- https://jina.ai/api-dashboard/rate-limit/
- https://docs.jina.ai/api.md
- https://r.jina.ai/llms-full.txt
- https://github.com/jina-ai/MCP
- https://github.com/yoloshii/gigaxity-deep-research/blob/main/companions/jina-mcp/README.md (third-party claim flagged above)
