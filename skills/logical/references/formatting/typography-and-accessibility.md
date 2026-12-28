# Typography and Accessibility

Start with the publication's style and the reader's locale. Use the [language guides](../multilingual-writing.md) for quotation marks, punctuation, and forms of address. Keep literal strings, source code, and identifiers exact.

## Numbers, dates and units

- Use the audience's date, time and number conventions in prose. An unlabelled `03/04/2027` can mean two dates; write out the month for the intended readers. For the same date, use `3 April 2027` in British prose or `April 3, 2027` in American prose. Keep interchange fields in the format their schema requires, and show a time zone when it affects the reader's action.
- Retain precision, units, and currency. Separate an SI number and its unit symbol with a space (`25 kg`, `20 °C`; plane-angle `30°` is an exception). Keep the number with its unit in rendered text where the format allows it. Expand ambiguous ranges: `−40 °C to 85 °C`.
- Use localized quotes and punctuation in reader-facing prose. Respect the source in literal quotations. Use plain ASCII characters when a command, data format, or exact search string requires them.

## Reading order and assistive technology

- Mark document and passage languages and set base direction on the appropriate element. Use directional isolation for injected words, IDs, or names when they can disrupt nearby RTL punctuation. Try a representative mixed-direction string before publishing.
- Use semantic headings, lists, and table headers. Avoid merged cells and layout tables in ordinary documents. Check that the meaning survives when reading the page linearly or with styles disabled.
- Give links descriptive labels and convey warnings or status in words, even if they also use a color, icon, or emoji. Describe informative images; omit redundant descriptions for decorative ones as the medium allows. Provide a text equivalent for diagrams and use accessible mathematical markup where supported.
- Use normal characters and semantic emphasis. “Fancy” Unicode alphabets, decorative symbols, and ASCII art can read as noise or be skipped. In prose, expand an abbreviation when its meaning is needed and the audience may not know it.

## References

- [BIPM: SI Brochure](https://www.bipm.org/en/publications/si-brochure)
- [W3C: language declarations](https://www.w3.org/International/questions/qa-html-language-declarations)
- [W3C: inline bidirectional markup](https://www.w3.org/International/articles/inline-bidi-markup/)
- [W3C: WCAG 2.2](https://www.w3.org/TR/WCAG22/)
