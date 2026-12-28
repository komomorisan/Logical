# Document Patterns

Use the repository or publisher's template when one exists. Start with the piece of information the reader needs to act. Include an overview for long or unfamiliar material where it helps the reader navigate.

| Artifact | Useful order |
|---|---|
| README | What this is → install or prerequisites → first working example → detailed usage → contribution and license information. |
| Pull request | What changed and why → consequential trade-offs → how it was verified → related issue or design. |
| Commit message | Summary line → optional body that explains why. Use the repository's commit convention when one exists. |
| Architecture decision record | Context and decision drivers → viable options → decision → consequences and how to confirm it. |
| Design proposal or RFC | Problem → goals and relevant non-goals → proposal → alternatives and trade-offs → rollout and risks. |
| Release note | User-facing change → who is affected → any action needed. Follow the project's changelog grouping and version convention. |
| Postmortem | Impact and restoration → causes and contributing conditions → timeline → follow-up actions with owners. |
| How-to | Goal and prerequisites → ordered steps → expected result → likely recovery paths. |
| Reference | Scope and version → names, types, inputs, outputs, limits and examples → linked explanations. |
| Email or chat update | Decision or request → details needed to respond → owner and deadline when known. In a sensitive message, enough context can come first to make the decision intelligible. |
| CLI output | Keep machine-readable data on `stdout` and diagnostics on `stderr`. If the CLI offers a JSON option, verify that it emits parseable output when redirected or piped. |

For code and data examples, verify placeholders are visibly placeholders, commands are copyable, and expected output is separated from input. For a normative specification, distinguish enforceable requirements from explanation and define any requirement keywords whose meaning depends on a convention.

## References

- [Diátaxis documentation framework](https://diataxis.fr/)
- [Markdown Architectural Decision Records](https://adr.github.io/madr/)
- [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
- [RFC 8174: requirement keywords](https://www.rfc-editor.org/rfc/rfc8174.html)
- [Google SRE: postmortem culture](https://sre.google/sre-book/postmortem-culture/)
