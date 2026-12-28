# Docs & Papers: Context7, AlphaXiv, OpenAlex & Semantic Scholar

Verified as of Dec 2026

> **Companion guides:** [provider-routing.md](../provider-routing.md) · [query-craft-and-safety.md](../query-craft-and-safety.md) · [web-search SKILL.md](../../SKILL.md)

Primary manuals for versioned SDK/library docs (**Context7**) and scholarly literature/code (**AlphaXiv**, **OpenAlex**, **Semantic Scholar**).

---

## Side-by-Side Routing

| Need | Provider | Key Edge / Trap |
|---|---|---|
| Version-specific library, SDK, CLI, framework docs | **Context7** | `resolve-library-id` → `query-docs` (one concept/call) |
| arXiv / CS / ML / physics PDFs, codebases, researchers | **AlphaXiv** | `get_paper_content` defaults to AI report — pass `fullText: true` |
| Cross-disciplinary graph, bibliometrics, OQL, CC0 bulk, ref checking | **OpenAlex** | Free key `$1/d`; check `meta.timed_out`; non-UTC reset |
| Full-text ~500-word snippets, SPECTER2, TLDRs, CS/bio citations | **Semantic Scholar** | New keys `1 RPS` all endpoints; `fields=` mandatory; bulk >1k |

- **Not for general web/news/live pricing:** use general web search ([provider-routing.md](../provider-routing.md)).
- **Not for refactoring/debugging pure logic with no library API:** skip Context7.
- **Not for verifying exact citations via AI summaries:** never rely on AlphaXiv default intermediate reports or Semantic Scholar TLDRs — read primary paper text/pages.
- **Not for non-English field filtering on Semantic Scholar:** `fieldsOfStudy` covers English papers only; use OpenAlex Topics instead.

---

## Context7 (Upstash)

Versioned library documentation index. MIT-licensed MCP server (`@upstash/context7-mcp`); crawler, parser, and API backend are proprietary.

### Endpoints & Auth

| Surface | URL / Command | Auth |
|---|---|---|
| Hosted MCP (key/anon) | `https://mcp.context7.com/mcp` | `Authorization: Bearer ctx7sk-...` (keyless works under undisclosed low IP limit; treat as testing-only — see note below) |
| Hosted MCP (OAuth) | `https://mcp.context7.com/mcp/oauth` | OAuth 2.0, HTTP only |
| Local stdio MCP | `npx -y @upstash/context7-mcp` | `CONTEXT7_API_KEY` / `--api-key` |
| REST v2 (2-step) | `GET /api/v2/libs/search`, `GET /api/v2/context` | `Authorization: Bearer ctx7sk-...` |
| REST v3 (1-step) | `GET /api/v3/search`, `GET /api/v3/fetch` | `404 no_documentation_found` = empty result; `503 search_failed` = retry |
| Usage (free, unbilled) | `GET /api/v2/usage?days=30` | `days` 1–90 (Free capped at 10 days); matches `RateLimit-*` |

*Keyless drift note (third-party probe, unconfirmed by official docs):* One Sep 2026 probe observed `context7-quota-tier: anonymous` / `ratelimit-limit: 200` on REST headers (MCP omits rate headers); another Dec 2026 index notes `@upstash/context7-mcp` `4.2.0+` HTTP mode requires auth by default. Always configure a free `ctx7sk-` key or OAuth.

### Two-Step MCP Workflow (`plugins/agent-plugins/context7/skills/context7-mcp/SKILL.md`)

1. **`resolve-library-id(libraryName, query)`** — pick exact/official repo over forks, preferring higher benchmark scores.
2. **`query-docs(libraryId, query, version?)`** — pass version (`"15.4.3"`, `"^15.4.3"`, `"14"`) in the separate **`version`** parameter, **not** suffixed onto `libraryId`. (On REST `/api/v2/context`, `/owner/repo/v16.2.9` and `/owner/repo@v16.2.9` also work; missing tags fall back to closest release, while missing branch/channel names like `/canary` return `404 version_not_found`.)
3. **One concept per `query-docs` call:** resolve `libraryId` once, then split multi-topic questions (routing vs auth vs caching) into separate `query-docs` calls unless asking how they interact. Combined queries dilute ranking. Note quota cost: 1 resolve + N queries = **1 + N** API calls.

**Library ID formats:** `/vercel/next.js` (GitHub/GitLab/Bitbucket/Git), `/websites/<name>`, `/llmstxt/<source>`, `/openapi/<name>`, `/pdf/<name>`, `/docx/<name>`, `/files/<name>`, `/notion-<workspace>/<id>`.

### Plans, Pricing & Doc Conflict

| Plan | Price | Included Calls | Overages / Behavior | Private Sources |
|---|---|---|---|---|
| **Free** | `$0` | 1,000 / mo (shared MCP/CLI/Search/REST) | Hard stop at 1,000, then **20 bonus calls/day** until UTC monthly reset | No (Docs7 Free allows public sites from private GitHub w/ consent; up to 10 sites) |
| **Pro** | `$10/seat/mo` | 2,000 / seat / mo (non-pooled) | Never blocked · **`$5 / 1,000` calls** | Yes (up to 30 members; GitHub/GitLab/Bitbucket/Git, Confluence, Notion, OpenAPI, PDF/DOCX) |
| **Enterprise** | Custom (self-serve ≤50 seats) | 2,000 / seat / mo | Never blocked · **`$5 / 1,000` calls** | Yes (unlimited members, SSO, self-hosted) |

- **Private repo token-rate conflict:** Current `context7.com/docs/plans-pricing.md` and GitHub `docs/plans-pricing.mdx` list **`$5 per 1M parsed tokens`**. An older indexed page (`context7.com/docs/usage`, acquired Dec 2025; now **HTTP 404 live**) listed **`$15 per 1M tokens`**. Use `$5/1M` as current; refreshes bill changed content only (uploaded files cannot refresh; `context7.json` is read on `github.com`/`gitlab.com` only).
- **429 headers:** `Retry-After`, `RateLimit-Limit`, `RateLimit-Remaining`, `RateLimit-Reset` (Unix timestamp).

---

## AlphaXiv (+ OpenResearch CLI)

Research paper corpus, PDF page extractor, codebase reader, and researcher graph.

### Endpoint, Auth & Transport (`alphaxiv.org/docs/mcp`)

- **MCP endpoint:** `https://api.alphaxiv.org/mcp/v1` (Streamable HTTP, **stateless**: issues **NO `Mcp-Session-Id`**; POST JSON-RPC, receives SSE stream). Protocol revision `2025-11-25` (back-compat: `2025-06-18`, `2025-03-26`, `2024-11-05`, `2024-10-07`).
- **Auth:** OAuth 2.1 by default, OR non-interactive `Authorization: Bearer <key>` (Settings → MCP/API; skips OAuth; deleting key revokes immediately). **No browser CORS** — backend/CLI only. Stdio-only hosts bridge via `npx mcp-remote https://api.alphaxiv.org/mcp/v1`.
- **Companion CLI:** `github.com/alphaXiv/OpenResearch` (`orx` CLI; `openresearch-cli` URL maps here, MIT). Commands: `orx discover keyword|embedding|openalex|biorxiv|pubmed`, `orx paper <id>`, `orx alphaxiv call <tool> '<json>'`.

### Critical Traps & High-Value Tools

> **TRAP — `get_paper_content` defaults to an AI report:** `fullText` defaults to **`false`**, returning a structured AI-generated intermediate report (falls back to raw text only if no report exists). **Always pass `fullText: true`** for primary source text before quoting, checking equations, or verifying claims.

```json
// Primary text (do this for verification)
{"url": "https://arxiv.org/abs/1706.03762", "fullText": true}

// Best for claim-level citation: batch ALL questions on one paper into 1 call
{"paper": "2512.16649", "queries": ["Main hyperparameters", "Evaluation benchmarks", "Stated limitations"]}
```

| Tool | Key Behavior / Limit |
|---|---|
| `get_for_you_feed` / `get_hot_feed` | `limit` 1–200 (def 20); returns `universal_paper_id` only. Hot may return `limit+1` during conferences. **Never consumes assistant quota** |
| `lookup_paper` | Exact title, method, or acronym (no extra context); up to 10 ranked `[ID=...]` candidates |
| `get_paper_content` | `url` (arXiv/alphaXiv), `fullText` (`false` = AI report; **`true`** = raw page-ordered text) |
| `answer_pdf_queries` | XML `<paper id="..."><page num="N">...</page></paper>` for PDFs (arXiv/alphaXiv/S2 abs/direct PDF); plain text for ordinary webpages. Ambiguous titles error — resolve ID via `lookup_paper` first. Extra queries on the same paper are nearly free; parallelize across papers |
| `get_paper_code` | Returns `github_url` + `openresearch_replications` |
| `read_files_from_github_repository` | Default branch; `'/'` = tree + top-level contents; dir = parallel read; file cap 250 KB. **Limit: 150 calls/hr per account** |

*Tool inventory note:* Docs claim "45 tools across three groups"; extraction of `alphaxiv.org/docs/mcp` captured **41 named tools** across Research (7 + `discover_papers` mentioned in prose without schema), Researcher (6), Library/Publishing (12), and Community (16). Check live `tools/list` for the remainder.

### Query Craft, Quota & Pricing Gap

- **Acronym-only parallel query rule** (from `alphaXiv/OpenResearch` `agent-skills/orx-lit-review/SKILL.md`): Use only terms stated by the user or observed in prior results — **never invent an acronym expansion**. When an alphaXiv keyword query mixes other words with acronym tokens (2–10 chars, starts with a letter, letters/digits/hyphens only, ≥2 uppercase), **concurrently fire a second keyword query containing ONLY those acronym tokens joined by spaces** (counts within the same initial round). Deduplicate by exact ID → DOI/arXiv ID → normalized title, preferring the alphaXiv copy of arXiv duplicates.
- **Cascading assistant quota:** Feeds, follows, library, notes, and community tools never consume quota; model-backed tools (e.g., `discover_papers`) do. **Once assistant quota runs out, ALL non-feed research/profile tools stop working** (including non-LLM reads).
- **Pricing / 404 gap:** **`https://www.alphaxiv.org/pricing` returned HTTP 404 live (Dec 2026)** — exact free-tier numeric assistant quotas and `alphaXiv Pro` pricing are undocumented on public docs (third-party inspection of `/terms` notes Polar-billed `alphaXiv Pro` exists behind an in-app paywall).

---

## OpenAlex

CC0 scholarly graph (~300M curated `core` works; ~450M with `corpus=all`). Data is free for commercial reuse; paid tiers sell API capacity, daily sync, and support.

### Auth, Feb 2026 `mailto` Trap & Dec 2026 Non-UTC Reset

- **Base URL:** `https://api.openalex.org` (all params `snake_case`).
- **API key (free):** `?api_key=KEY` or `Authorization: Bearer KEY` (`openalex.org/settings/api`). Agents may request a key via `POST https://api.openalex.org/api-keys {"email": "<user's email>"}` (ask user first — never invent email; returns `403 key_not_activated` until clicked; link lasts 7 d).
- **Official MCP:** `https://mcp.openalex.org/mcp` (`github.com/ourresearch/openalex-mcp-server`, Streamable HTTP, OAuth 2.1, stateless). Runs on the **user's own key & budget** (no shared key). 11 read-only tools: `search_works`, `get_work`, `read_reviews`, `resolve_references` (≤25), `list_citations`, `search_entities`, `get_entity`, `group_works`, `calculate_works`, `check_oql` (free), `analyze_works`.
- **Feb 2026 `mailto` double-penalty trap:** The old polite pool is **replaced by API keys**. Sending a real email in `mailto` **without** a key hits **two budgets simultaneously**: your IP's keyless `$0.10/d` **AND** a `$1/d` pool shared by every network sending that email — whichever drains first returns `429`. Drop `mailto`; send a free key.
- **Dec 16, 2026 non-UTC reset:** Budgets no longer reset at midnight UTC (legacy `ourresearch/openalex-docs` GitHub copies are stale). Each account (or keyless IPv4 / IPv6 `/64`) has its own **fixed daily reset time** spread around the clock. Always read **`X-RateLimit-Reset`** (seconds until refill) or free `GET /rate-limit` (`resets_at`).

### Budgets, Rate Limits & Operation Costs

| Tier | Daily Budget | All req/s | >5 Bool ops/s | >10 Topic/Concept OR/s | Semantic/s | Notes |
|---|---|---|---|---|---|---|
| **No key** | `$0.10/d` (per IP / `/64`) | 10/s | 1/s | 1/s | 1/s | Shared campus/office pool |
| **Free key** | `$1/d` (10×) | 30/s | 2/s | 1/s | 1/s | New accounts (≥Nov 3, 2026): first `$1` paced at `$0.10/5 min` |
| **Prepaid** | `$1` increments | 30/s | 2/s | 1/s | 1/s | Drawn after free `$1/d`; expires 3 mo post-purchase |
| **Member** (`$5k/yr`) | `$20/d` | 50/s | 2/s | 1/s | 1/s | Org key, admin dashboard |
| **Member+** (`$10k/yr`) | `$100/d` | 50/s | 5/s | 1/s | 1/s | Daily sync + sync filters + >1,500-char search |
| **Partner** (`$20k+/yr`) | `$200+/d` | 50/s | 5/s | 1/s | 1/s | Ticket support, 3 power-user keys |

*Note:* Older docs claiming `100/s` predate the June 27, 2026 limit change. The three search sub-limits (broad boolean, wide OR, semantic) have **zero burst room**; parallel bursts can `429` even under the average rate.

| Operation | Cost (1 credit = `$0.0001`) | Notes |
|---|---|---|
| Singleton (`/works/W...`, DOI), `GET /rate-limit`, `/query` (OQL check) | **Free** | `429` per-second errors & budget refusals are free |
| List / filter, `group_by` on list | `$0.0001` (`$0.10/1k`) | Use `per_page=100` (200 still accepted) |
| Keyword search, `group_by` on search, semantic search | `$0.001` (`$1/1k`) | Broad-bool count sums `search=` + all `.search` filters |
| `rerank=true` add-on (top 100 results) | `+$0.001` (`$2/1k` total) | **Default on `openalex.org` & MCP connector** |
| `POST /references/check` (1–100 refs, key req) | `$0.001 / ref` | 1 list at a time, ≤20 refs/s; `not_found` ≠ fabricated |
| PDF (`content.openalex.org/works/{id}.pdf`), `/text/keywords` | `$0.01` | Deprecated Text/Aboutness also `$0.01` |

**Headers:** `X-RateLimit-Limit-USD`, `X-RateLimit-Remaining-USD`, `X-RateLimit-Cost-USD`, `X-RateLimit-Prepaid-Remaining-USD`, `X-RateLimit-Reset` (plus legacy credit headers). `429` `reason`: `requests_per_second`, `broad_boolean_query`, `wide_or_filter`, `semantic_search`, `daily_budget`.

### Query Traps & Dec 2026 Deprecations

- **1,500-char cap:** `search=` and `search.semantic=` reject >1,500 chars with `400 "Search query too long"` below Member+ (Member+/Partner still match only first **2,000 chars** on semantic). Bypass: `search.title_and_abstract=`, `.search` filters, or **`POST /` with OQL** (no char cap; GET URL max 8,190 bytes).
- **HTTP 200 partial-failure — `meta.timed_out: true`:** List, `group_by`, and `POST /` OQL stop after **5 seconds** and return HTTP **`200`** with **incomplete, non-deterministic** `count`, results, and groups. Always inspect `meta.timed_out` before trusting counts or unions.
- **Two-step ID lookup:** never filter by author/institution/source/topic name — resolve IDs first (`/authors?search=`, then `authorships.author.id:A...`).
- **Filter syntax traps:** repeat filter key for AND (never `+`, which encodes to `%2B` → `400`). Max 100 OR values/filter. `sample` + `sort` → `400`. Basic paging caps at 10,000 (cursor paging requires a free key past page 1). Sync filters (`from_created_date`, `from_updated_date`, `to_*`) return `403 "Plan upgrade required"` without Member+/Partner — don't retry.
- **Broad-boolean workaround:** split >5-op `OR` queries into ≤5-op chunks, run close together (nightly updates), union IDs, and check `meta.timed_out` on every chunk.
- **Key 2026 deprecations/removals:** `host_venue`/`alternate_host_venues` → `primary_location`/`locations` · `grants` → `funders`/`awards` · `has_ngrams` → `has_fulltext` · `sustainable_development_goals_aurora` (removed Nov 2, 2026) → `sustainable_development_goals` · `last_known_institution` → `last_known_institutions` · `volume` on Works (removed Nov 14, 2026) → `parent_works` (`biblio.volume` unchanged) · `/relationships` & `relationship` renamed **`/link-types` / `link_type`** (Dec 7, 2026; `/links` dropped `relationship` Nov 24, 2026; old works filters end Mar 1, 2027) · part-of `volume`/`part` → `subwork`/`component`/`data-series` (83.6M works updated Dec 7, 2026) · `concepts` → `topics` · `include_xpac=true` → `corpus=all`.

---

## Semantic Scholar (+ Ai2 Asta MCP)

Free AI-indexed scholarly corpus by Ai2. **Count discrepancy across primary pages:** `semanticscholar.org/product/api` & `/product` report **214M papers / 2.49B citations / 79M authors**; FAQ points to the live search bar (third-party Dec 2026 check saw >243M); `allenai.org/blog/asta` says 200M+. Coverage limits: minimal books, **no patents**, **no Springer abstracts** via API (publisher agreement), partial publisher reference lists.

### Base URL, Auth, Official MCP & Discontinued Notes

- **REST base:** `https://api.semanticscholar.org/graph/v1` (header `x-api-key`). `partner.semanticscholar.org` was removed Mar 2024.
- **Official MCP / plugin clarification:** `s2-folks` itself ships no `SKILL.md` and `API_RELEASE_NOTES.md` is topped with **`RELEASE NOTES DISCONTINUED`** (last entry Nov 2024). However, Ai2 **does** ship the official **Asta Scientific Corpus Tool MCP** wrapping the Semantic Scholar corpus:
  - **MCP endpoint:** `https://asta-tools.allen.ai/mcp/v1` (streamable HTTP, stateless, `x-api-key` header; free key via Ai2 form). Documented tools: `get_papers` (signature `get_paper`), `get_citations`, `search_authors_by_name`, `get_author_papers`, `search_papers_by_relevance`, `search_paper_by_title` (plus `snippet_search` referenced in ecosystem integrations).
  - **Official skills repo:** `github.com/allenai/asta-plugins` (Apache 2.0, `asta` CLI + `semantic-scholar-lookup` / `asta-tools`).
- **Rate limits (stale-doc trap!):**
  - **New API key: `1 RPS` across ALL endpoints combined** (Apr/May 2024 redesign + live `/product/api`). Ignore older docs claiming `10 RPS` on non-search endpoints (legacy keys only).
  - **Unauthenticated:** **`1,000 RPS` shared pool** per live `/product/api` (older `API_RELEASE_NOTES.md` cited `5,000 req / 5 min` — doc drift; heavily throttled at peak). Exponential backoff required.
  - Inactive keys pruned after ~60 days; Aug–Nov 2024 notes paused free-email & 3rd-party app key requests (current enforcement unverified post-discontinuation).

### Core Endpoints & Traps

| Endpoint | Limit / Behavior | Trap |
|---|---|---|
| `GET /paper/search` | `limit` ≤100; **`offset + limit <= 1,000`** (cut from 10k Oct 31, 2023) | Plain-text only (no Boolean). Use `/paper/search/bulk` for >1,000 results |
| `GET /paper/search/bulk` | Boolean title+abstract (`+`, `\|`, `-`, quotes), token pagination, **1,000/call**, up to **10M** papers | Sort by `paperId`/`publicationDate`/`citationCount`. **No nested `citations`/`references`** (use Datasets API >10M) |
| Title Search (`get_graph_paper_title_search`) | Closest single title match (added Jun 2024) | Verify exact path in OpenAPI (`swagger.json`) before hardcoding |
| `GET /snippet/search` | ~500-word full-text body excerpts (excl. captions & biblio); `limit` def 10 max **1,000**; `paperIds` (~100), `authors` (≤10, AND fuzzy) | Plain-text `query` req. **`paper` & `score` always returned** — listing them in `fields` returns `400`. `snippet.snippetOffset` is all-or-nothing. 10 MB response cap |
| `POST /paper/batch` | Max **500 IDs**, **10 MB** cap, max 9,999 citations | **`fields=` MUST be a URL query param, NOT JSON body!** Ordered output preserves input positions (`null` for unresolved IDs) |

```bash
# Always pass fields= explicitly (omission returns ONLY paperId + title!)
curl -sS -X POST "https://api.semanticscholar.org/graph/v1/paper/batch?fields=title,year,citationCount,influentialCitationCount,tldr,openAccessPdf,embedding.specter_v2" \
  -H "x-api-key: $S2_API_KEY" -H "Content-Type: application/json" \
  -d '{"ids":["DOI:10.18653/v1/N18-3011","ARXIV:2106.15928"]}'
```

- **`fields=` omission trap:** omitting `fields` returns **only `paperId` + `title`** (or `authorId` + `name` on author endpoints). Separate names with commas, no spaces.
- **SPECTER2:** bare `embedding` returns **v1**. Explicitly request **`embedding.specter_v2`** for SPECTER2 proximity embeddings (`allenai/specter2`).
- **TLDRs:** model-generated ~20-word summaries; **CS + biomedical only** per FAQ (`/product` lists CS, biology, medicine, ~60M papers). Use for triage only, never as primary evidence.
- **English-only `fieldsOfStudy` trap:** ML classifier (≤3 fields/paper) covers **English papers only** (`semanticscholar.org/faq`). Non-English papers lose labels and silently vanish when filtering by `fieldsOfStudy` — check unfiltered totals first.
- **Removed field:** `aliases` deprecated/removed May 2024.

---

## Sources

- Context7 Repo & Skill: https://github.com/upstash/context7 · https://raw.githubusercontent.com/upstash/context7/master/plugins/agent-plugins/context7/skills/context7-mcp/SKILL.md
- Context7 Pricing, API & Private Sources: https://context7.com/docs/plans-pricing.md · https://github.com/upstash/context7/blob/master/docs/plans-pricing.mdx · https://context7.com/docs/api-guide · https://context7.com/docs/howto/private-sources (stale 404 noted: https://context7.com/docs/usage)
- AlphaXiv MCP Docs & OpenResearch: https://www.alphaxiv.org/docs/mcp · https://github.com/alphaXiv/OpenResearch · https://raw.githubusercontent.com/alphaXiv/OpenResearch/main/agent-skills/orx-lit-review/SKILL.md (404 noted: https://www.alphaxiv.org/pricing)
- OpenAlex Docs & MCP: https://help.openalex.org/api/llm-quick-reference/ · https://docs.openalex.org/api-guide-for-llms · https://github.com/ourresearch/openalex-mcp-server · https://help.openalex.org/api/authentication.md · https://help.openalex.org/api/deprecations/ · https://help.openalex.org/access/pricing/ · https://help.openalex.org/access/example-costs/ · https://help.openalex.org/api/searching.md · https://help.openalex.org/api/semantic-search · https://help.openalex.org/api/oql · https://help.openalex.org/api/errors
- Semantic Scholar Docs & Release Notes: https://www.semanticscholar.org/product/api · https://api.semanticscholar.org/api-docs · https://www.semanticscholar.org/product · https://www.semanticscholar.org/faq · https://raw.githubusercontent.com/allenai/s2-folks/refs/heads/main/API_RELEASE_NOTES.md
- Ai2 Asta MCP & Plugins: https://allenai.org/asta/resources/mcp · https://allenai.org/blog/asta · https://github.com/allenai/asta-plugins
