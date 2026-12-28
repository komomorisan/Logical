# English (`en`): natural prose, register and regional style

**Scope:** US and UK English, with Canadian and Australian variants where official practice differs. Covers public guidance, product/help copy, reports, technical and academic prose. Excludes substantive legal advice. Examples are original; sources are listed at the end.

## Rules

1. **Match register to genre before line-editing.** Public guidance and product help normally use direct “you,” active voice, imperative where appropriate and short sentences. Reports and analysis should be measured and evidence-forward, with little hype. Technical, academic and legal prose should keep terms of art, define them at first use and preserve qualifications. Plain English is not one casual voice: do not force chatty contractions onto formal copy or legal distance onto help text.

2. **Edit AI/translationese patterns, not isolated words.** Name the actor and turn nominalisations or light verbs into verbs: *conduct an assessment of* → *assess*; *provide support to* → *help*; *in relation to* → *about*. Delete throat-clearing (*It is important to note that…*, *please note*, *in order to*) and inflated framing (*We’re excited to announce…*). GOV.UK recommends *use* over *utilise/deploy*, *plan* over *agenda*, and avoiding *leverage*, *drive*, *hub/portal* and *going forward*; inspect sentences over 25 words [1]. Treat stacked nouns, literal prepositions, uniform rhythm, *not just X but Y*, triads, *seamless/robust* and em-dash pile-ups as diagnostics, not proof of AI authorship. Check local idiom—US copy usually uses *make a decision*, while UK official copy often uses *take a decision*—without rewriting terms of art, titles or direct quotations.

3. **Use quotation marks by locale and house style.** **GOV.UK** uses single marks for terms and titles and double marks for direct quotations [1]. **Australian Government** style uses single marks for most direct speech and puts punctuation inside when it belongs to the quoted text [3]. **Canadian federal** guidance uses double marks by default and puts periods and commas inside, with exceptions for legal precision and citations [2]. The **U.S. Government Publishing Office** also puts periods and commas inside, and other punctuation inside only when it is part of the quotation [5].

4. **Use dashes and typography by function.** Australian Government style uses spaced en dashes to set off non-essential information and unspaced en dashes only in specified numeric or year spans [4]. GOV.UK writes time and date ranges with *to*—for example, “10am to 11am”—rather than a hyphen, en dash or em dash [1]. Avoid `--`, spaced hyphens as parenthetical dashes, and dash stacks used to conceal faulty syntax. Set real en/em dashes and curly quotation marks or apostrophes consistently per house typography.

5. **Keep spelling, naming and quoted text consistent.** Choose one variety—US, UK, Canadian or Australian—and apply it at document level; GOV.UK examples use *organise*, *modelling* and *fill in a form* [1]. Verify names and titles against official forms rather than regionalising them. Preserve original spelling inside quotations: Australian guidance explicitly retains US spellings such as *color* in quoted material [3]. In Canada, punctuation that is not part of the original can remain outside the closing quote when legal precision requires it [2].

6. **Protect meaning, modality and numbers.** Preserve *must/should/may*, negation, dates, figures, scope, names and UI paths unless the task authorizes a content change. If a plain-language rewrite changes obligation or certainty, stop and flag the ambiguity rather than guessing. Avoid over-editing that turns cautious evidence into confident claims or strips necessary caveats.

## Native before → after examples

### 1. US product release note — remove hype and translationese

Before:
```text
We’re excited to announce that our team has leveraged cutting-edge AI capabilities in order to help users find and organize their tasks in one place—empowering them to effortlessly navigate their work.
```
After:
```text
Our new AI feature helps you find and organize your tasks in one place.
```
Why: Removes announcement and hype frames, *leveraged cutting-edge AI capabilities*, *in order to* and the trailing abstraction; uses direct address and US *organize*. Facts preserved: the new AI feature helps users find and organize tasks in one place.

### 2. UK public guidance — plain English, active voice and direct address

Before:
```text
In order to facilitate the successful completion of your application, it is important to note that applicants are required to utilise the online service prior to the submission of their documentation.
```
After:
```text
You must use the online service before you submit your application documents.
```
Why: Removes nominalisations and throat-clearing, replaces *prior to* and *utilise* with everyday words, and preserves both the requirement and its timing.

### 3. Australian public consultation summary — active voice and spaced en dashes

Before:
```text
An evaluation of the pilot will be undertaken by the organisation – feedback will be sought from participants and staff – prior to a decision being made in relation to its continuation.
```
After:
```text
The organisation will evaluate the pilot – it will ask participants and staff for feedback – before deciding whether to continue it.
```
Why: Restores the actor and active verbs, removes *prior to* and *in relation to*, and keeps Australian *organisation* plus spaced en dashes. Facts preserved: the organisation will evaluate the pilot, seek feedback from participants and staff, and then decide whether to continue it.

## References

1. [GOV.UK, *A to Z style guide*](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/) — live-fetch destination from the GOV.UK A to Z style guide URL; plain English, word choice, quotation marks, date/time ranges and UK spelling.
2. [Language Portal of Canada, *Quotations: Punctuation with quotation marks*](https://our-languages.canada.ca/en/writing-tips-plus/quotations-punctuation-with-quotation-marks) — Canadian practice, with legal-precision and citation exceptions.
3. [Australian Government Style Manual, *Quotation marks*](https://www.stylemanual.gov.au/grammar-punctuation-and-conventions/punctuation/quotation-marks) — Australian Government quotation and punctuation conventions.
4. [Australian Government Style Manual, *Dashes*](https://stylemanual.gov.au/grammar-punctuation-and-conventions/punctuation/dashes) — en/em dash use and spacing for Australian Government content.
5. [U.S. Government Publishing Office, *Style Manual*, §8.138](https://www.govinfo.gov/content/pkg/GPO-STYLEMANUAL-2016/pdf/GPO-STYLEMANUAL-2016.pdf) — U.S. federal quotation punctuation.

**Caveats:** These public-sector guides describe their own house styles. Literary, academic, legal, and other publications may use different conventions. AI/translationese cues are editorial diagnostics, not authorship proof.
