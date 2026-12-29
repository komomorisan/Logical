# Visual Observation & Recreation

Load on demand to find image references or work from a supplied image, frame sequence, or video. Describe first; infer second; verify by observation.

---

## 1. Look Before Naming

- **Full frame, then regions.** Read the whole image at a legible scale before zooming into detail. For each region, anchor it to neighbors: position, relative size, containment, alignment, spacing.
- **Concrete visual properties.** Record layers and overlap order, relative geometry, color relationships, texture, shadow, and highlight direction. Attach each claim to the region where it is visible.
- **Approximate vs measured.** Label estimates as approximate. Call something measured only when read from pixels, computed styles, or supplied dimensions.
- **Visible text vs inference.** Transcribe legible on-screen text verbatim without claiming an OCR tool ran. Do not infer source, brand, identity, or off-frame content from context alone; mark each inference as inference with its supporting pixels.
- **Uncertainty.** Cropped, occluded, blurry, or illegible areas stay unconfirmed. Say "cannot tell" rather than filling gaps. Pixels show only the current visible state, not unshown implemented states or behavior (hover, focus, loading, errors); mark those unverified.

## 2. Identity, Places, Illustrations

- **Separate description from identification.** Describe visible forms, materials, signage, light, pose, and marks before proposing who, what, or where it is.
- **Places:** before naming a place, ask what visible clue distinguishes it from plausible alternatives at that level of precision. Terrain, vegetation, and architecture often fit several regions. If the pixels do not distinguish them, say the location cannot be determined from the image and describe the useful clues. Do not add a town or landmark to a regional inference. In a source-assisted task, label what the source verified separately from what the image shows. Avoid private pinpointing and speculative sensitive identity claims about private individuals.
- **Characters and illustrations:** describe invariant traits (silhouette, proportions, material, markings) separately from expression or state. Do not identify real people, living artists' styles, or studio characters speculatively; reuse requires user permission or a verified source license.

## 3. Capturing and Recreating Existing References

- **Use real, authorized references only.** Capture an existing component, motion, or reference artifact when the user permits it or a verified source license covers it. Record source, permission/license, capture date, viewport, and state.
- **Motion sampling.** Start with 5–6 ordered, timestamped frames. When the motion has a trigger and settles, include trigger and settled states; for loops, sample distributed phases and key states without assuming a settled end. Add frames only if timing or transition details remain unclear. State the trigger and state each frame shows; call unseen intervals unconfirmed and note sampling gaps (fps, dropped frames, cursors, compression).
- **Preserve the artifact and stack.** Keep the supplied artifact, framework, and stack. Choose CSS, SVG, canvas, or shader implementation only after inspecting the repo and docs; prefer an existing licensed component or token over new code. Never pass off reference pixels as the recreation by embedding the screenshot; authorized assets may be reused only as their license/permission allows, and a frozen lookalike cannot omit required motion.
- **Matched replay.** Re-render at the reference viewport and device pixel ratio. Compare the whole composition and the affected regions at matching moments. Shared colors or an unchanged background can hide different silhouettes, folds, or highlights. Check appearance and function separately and report only differences you observed.
- **Test the transition, not just the end.** Drive the actual trigger and verify visible and semantic state before, during, and after it. Compare the direction and order of movement, not just whether anything moved. Replay with reduced motion separately when it applies: the action should still work, and the optional motion should change as intended. A still cannot verify any of these.

## 4. Image Search

Start with the subject and one distinctive detail. Open the publisher's page to verify the image, credit, and reuse terms.

- **[Google Images](https://images.google.com/):** Search the subject; add `site:example.org` when you know the publisher.
- **[Bing Images](https://www.bing.com/images):** Search the subject, then open a match to find its source page.
- **[Yahoo Search](https://search.yahoo.com/):** Enter the query and select **Images**.
- **[DuckDuckGo](https://duckduckgo.com/):** Enter the query and select **Images**.
- **[Brave Search](https://search.brave.com/):** Enter the query and select **Images**.
- **[Yandex Images](https://yandex.com/images/):** Search by subject; try the local spelling for regional names.
- **[Baidu Images](https://image.baidu.com/):** Search in the image search box; try Simplified Chinese keywords.
- **[Naver](https://www.naver.com/):** Search using Korean keywords when relevant, then select **이미지** (Images).
- **[Tencent Yuanbao](https://so.qq.com/):** Search a subject, then select **图片** (Images) in the results.

**Search APIs**

- **[Firecrawl](https://docs.firecrawl.dev/features/search):** Send `query` and `sources: ["images"]` to `POST /v2/search`; read `data.images`.
- **[Octen](https://docs.octen.ai/api-reference/image-search):** Send a text input (`type: "text"`, `data: "<query>"`) in `inputs` to `POST /image-search`; read `data.results`.
- **[Parallel](https://docs.parallel.ai/image-search/image-search-quickstart):** Send keyword `search_queries` to `POST /v1/images/search`; read `image_url` and `source_page_url`.
- **[Perplexity](https://docs.perplexity.ai/docs/agent-api/tools/image-search):** Enable the Agent API's `image_search` tool and read the structured `image_search_results`.
- **[Exa](https://exa.ai/docs/reference/search.md):** Search for relevant pages with `contents.extras.imageLinks` set to the number of image URLs to extract per page.
- **[Keenable](https://docs.keenable.ai/api-reference/fetch-post.md):** Find relevant pages with web search, then extract their images via `POST /v1/fetch` with `content.images` set to a count.
- **[You.com](https://you.com/docs/api-reference/images/images.md):** With partner access, call `GET /v1/images` with `q`; use `image_url` and `page_url`.

## References

- Local: [runtime-verification.md](runtime-verification.md), [ui-unslop-workflow.md](ui-unslop-workflow.md).
- Prior art: Design2Code, <https://arxiv.org/abs/2403.03163>; VBench, <https://arxiv.org/abs/2311.17982>; reanimate, <https://github.com/NiazMorshed2007/reanimate/blob/3f7a55a2986a84ca2173e86ee9127eefe31d046d/skills/reanimate/SKILL.md>.
