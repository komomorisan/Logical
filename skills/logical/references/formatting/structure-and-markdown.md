# Structure and Markdown

Choose a form that exposes the relationship between the items. Check the rendered result in the destination: GitHub, a docs site, a chat app, and a plain-text email may render the same input differently.

| What the reader needs | Format | Example |
|---|---|---|
| An explanation, qualification, or trade-off | Short paragraphs | Explain why a migration is needed, then describe its cost. |
| An unordered set of parallel items | Bullets | List the three file types accepted by a form. |
| A sequence or ranking | Numbered list | Export the file, validate it, then upload it. |
| Terms paired with definitions | Description list in HTML; label and definition in plain Markdown | Define how each status is assigned. |
| To compare several records across shared attributes | Simple table with headers | Compare each plan by price, storage, and retention. Use a list if it reads better on a narrow screen. |
| A direct quotation | Blockquote with attribution | Quote the exact sentence and link its source. |
| A setting, command, filename, or identifier | Inline code | Set `retry_limit` in `config.toml`. Use **bold** for a visible control label, such as **Export**. |
| Copyable multiline code, commands, or a patch | Fenced block with a language tag where applicable | Separate the command from example output so the prompt and output cannot be pasted by mistake. |
| A branching flow or topology | Diagram with a nearby prose equivalent | Show decision branches visually and give the same paths in text. |

Use descriptive headings in a logical hierarchy. Choose sentence case unless the locale or publication's house style calls for another convention. Keep headings and link labels useful when read out of context. Use bold for genuinely useful emphasis and use callouts sparingly; a required step belongs where the reader performs it.

Keep list items grammatically parallel. For complete sentences, punctuate them as sentences; for short labels, omit unnecessary punctuation. A document may use both forms in different lists. Number explicitly in a procedure when people will follow the raw source or refer to individual step numbers.

When using GitHub Flavored Markdown, escape literal `|` in table cells, including inside inline code. Keep nested lists aligned to their parent item's content. Prefer ordinary paragraphs over whitespace-dependent line breaks. Use `diff` for a unified patch. Render tables, nesting, headings and anchor links in the actual target before shipping.

For example, “Export the report, check the totals, and upload the CSV” becomes a numbered list when each action needs its own step:

1. Export the report.
2. Check the totals.
3. Upload the CSV.

Keep the sentence when it merely summarizes a process the reader already knows.

## References

- [CommonMark specification](https://spec.commonmark.org/)
- [GitHub Flavored Markdown: tables](https://github.github.com/gfm/#tables-extension-)
- [Google developer documentation: lists](https://developers.google.com/style/lists)
- [W3C: page structure](https://www.w3.org/WAI/tutorials/page-structure/)
