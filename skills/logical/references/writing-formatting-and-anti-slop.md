# Writing, Formatting and Editing

Use this guide to draft and edit prose, docs, PRs, specs, emails, and chat responses. For UI labels and messages, see [microcopy](./microcopy-and-noise.md). For language-specific voice and typography, choose a [language guide](./multilingual-writing.md).

| Formatting task | Reference |
|---|---|
| Choose paragraphs, lists, headings, tables, links, or code blocks | [Structure and Markdown](./formatting/structure-and-markdown.md) |
| Format numbers, units, dates and mixed scripts; check reading order | [Typography and accessibility](./formatting/typography-and-accessibility.md) |
| Structure a README, PR, proposal, release note, incident report, or update | [Document patterns](./formatting/document-patterns.md) |

## Put the reader's task first

- **Make information relevant, findable, understandable, and usable** (ISO 24495-1). Readability scores can flag a passage for inspection; they do not prove people understand it.
- **Lead with the answer, decision or request.** For sensitive news, give the reader enough context to make sense of the decision, then say it plainly and name the next step. Use headings that tell a scanning reader what a section contains.
- **Separate different document jobs.** A tutorial teaches by doing; a how-to completes a task; a reference supports lookup; an explanation makes relationships and trade-offs clear ([Diátaxis](https://diataxis.fr/)).
- **Build connected paragraphs.** Start sentences from context the reader knows and place new or emphasized information where it is easy to find (Gopen & Swan, 1990). Use bullets for genuinely parallel items and prose for causal chains, qualifications, or arguments. Research by Frank Jansen found that bullets can help list recall while hurting recall of nearby prose.

## Edit the passages that need it

| What gets in the way | Example | Edit |
|---|---|---|
| Placeholder or tool residue | `[Your Name]`, `turn0search`, an internal citation token, stray Markdown in plain email | Replace with verified content or remove the residue. |
| An opening that delays the point | “We’re excited to announce an exciting new way to…” | Say what changed and who can use it. |
| A verb that hides the action | “We conducted an assessment of the backlog.” | “We assessed the backlog.” |
| Vague impact or attribution | “The change improved efficiency, experts say.” | Give the mechanism and a named source or cut the claim. |
| Repeated scaffolding | Every bullet gets a bold label; every paragraph opens with a contrast | Use structure only when it helps the reader locate and distinguish ideas. |
| Artificial synonym changes | Calling the same role “reviewer,” “approver,” and “evaluator” | Use one term for one concept. |

Use clusters of repeated patterns and genre mismatch as prompts to edit, never as authorship evidence. Studies such as Kobak et al. (2025) found changes in the frequency of particular words in academic abstracts; that does not make those words unfit for every draft. Use the language's punctuation and natural rhetoric. An English em-dash heuristic should never delete required punctuation in another language. Repeated rewriting to appease a detector or an automated judge can make the text worse for people.

## Check the edit

1. **Delete test:** Remove an opener, qualifier, or callout. Restore it if deleting it changes meaning, tone, safety, or the reader's next action.
2. **Specificity test:** Replace vague impact with a verified effect, number, or mechanism, or cut it.
3. **Content check:** Compare names, numbers, dates, units, equations, links, citations, negation, and obligations against the source. Never convert “may” to “must,” or “before” to “by,” without authorization.
4. **Read in the final format:** Check cadence, scanability, and screen-reader semantics where relevant. Retain the hedges or passive constructions that serve the genre. Stop after the draft meets the reader's needs; do not loop through many cosmetic passes.
5. **Use automated checks for mechanics:** Check heading hierarchy, links, code fences, and forbidden placeholder tokens. Treat style warnings as prompts to inspect the passage, not automatic rewrites.
