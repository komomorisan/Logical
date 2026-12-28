# Latvian (`lv`)

Use for standard Latvian (`latviešu literārā valoda`) prose, UI copy, emails, public notices, and document editing. Rules below cover register, idiom, and typography, not exhaustive grammar. Examples are original; sources are listed at the end. Latgalian (`ltg`) and dialectal writing are out of scope.

## Rules

1. **Choose one address register and keep it consistent.** Use neutral polite plural forms or direct imperatives for public-facing copy and formal correspondence; use informal `tu` only when the channel and relationship clearly support it. Do not drift between `tu` and `jūs` in one text. In UI and instructions, a verb-first imperative is usually cleaner than an English-shaped “you can” frame: `Saglabājiet izmaiņas`, not `Jūs varat saglabāt izmaiņas`. `Labdien!` is a safe neutral opening; avoid a literal “Dear customer” calque such as `Dārgais klient!`—use `Godātais klient!` / `Godātie klienti!` or simply `Labdien!`.

2. **Decline Latvian proper names like ordinary nouns.** Company, brand, and place names take case endings when they are ordinary sentence constituents: `„Saules aptiekas” atlaide`, not `„Saules aptieka” atlaide`. Keep a name in the nominative only when it is tied to a preceding nomenclature word, as in `apvienības „Latvijas koncerti” direktors`; without that word, decline it: `„Latvijas koncertu” direktors`. Do not use an English apostrophe to mark possession or case.

3. **Use Latvian quotation marks consistently.** The traditional round pair opens low and closes high: `„…”.` Angle quotes `«…»` are also accepted in printed Latvian; straight `"…"` should not be the default in polished copy. Quotation-mark shape is partly a publisher/technical convention rather than a single binding norm, so pick one style and keep it consistent, including in nested quotations. Do not insert spaces inside the marks, and keep sentence punctuation outside unless it belongs to the quoted text.

4. **Use Latvian terms first, and prefer plain verbs to bureaucratic wrappers.** Where an official or established Latvian term exists, use it in neutral prose and put a foreign term in parentheses only when needed for identification: `breksits`, `vēlētāju aptauja`, `blokķēde`, `pašfoto` / `fotopašportrets`. Recut nominal constructions into verbs: `veikt pārbaudi` → `pārbaudīt`, `veikt atjaunošanu` → `atjaunot`, `tiek piemērota atlaide` → `saņem atlaidi`. Cut empty framing such as `jāatzīmē, ka`, `šajā sakarā`, and `kā zināms`; this is editorial style advice, not an absolute ban on individual expressions.

5. **Punctuate numbers, units, and dates the Latvian way.** Use a decimal comma (`10,5`, not `10.5`), a dot in clock times (`9.00–18.00`), and spaces—not dots or commas—to group thousands (`12 000`). Use a non-breaking space (`⍽`) before `%`, between a number and its unit, between an initial and surname, in abbreviations such as `u. c.` and `u. tml.`, and in dates and amounts where a line break would split the unit: `15⍽%`, `2⍽GB`, `12⍽000`, `J.⍽Bērziņš`. In plain text or code, use U+00A0 or `&nbsp;`.

6. **Let commas follow clause structure; use dashes sparingly.** Put a comma before a subordinate clause (`kas`, `kurš`, `jo`, `ja`, `lai`) and around insertions and address forms, except when two coordinated subordinate clauses share the same conjunction and need no comma before the second. Do not copy English comma habits mechanically. Use a spaced dash (`—` or `–`, consistently one convention) for a genuine parenthetical break, contrast, or afterthought, not as a universal connector. Write the ellipsis as one character `…` attached to the preceding word, not three periods.

## Native before → after examples

**1 — Customer email (quotes, name declension, nominal style, numbers)** (`⍽` marks a non-breaking space)

Before:
```
Cienījamie klienti!
No 1. aprīļa "Saules aptieka" lojalitātes kartes īpašniekiem tiek piemērota 15% atlaide vitamīniem. Aptieka ir atvērta no 9:00 līdz 20:00. Papildu informācijas iegūšanai lūdzam apmeklēt mūsu mājaslapu www.saulesaptieka.lv.
```
After:
```
Godātie klienti!
No 1. aprīļa „Saules aptiekas” lojalitātes kartes īpašnieki saņem 15⍽% atlaidi vitamīniem. Aptieka atvērta no 9.00 līdz 20.00. Vairāk informācijas — mūsu mājaslapā www.saulesaptieka.lv.
```
Why: the pharmacy name is declined in the genitive (`Saules aptiekas`); the passive/light-verb frame becomes a direct verb (`saņem`); the time and percent formatting are Latvian; straight quotes become the low-high pair; and `lūdzam apmeklēt` is replaced by a shorter, natural phrase.

**2 — UI release note (redundant pronouns, light verbs, general English-influenced phrasing)**

Before:
```
Jaunajā versijā jūs varat veikt failu koplietošanu ar savu komandu līdz 2GB apjomā. Jums ir iespēja arī veikt dzēsto failu atjaunošanu 30 dienu laikā pēc to izdzēšanas.
```
After:
```
Jaunajā versijā varat kopīgot ar komandu failus ar apjomu līdz 2⍽GB. Dzēstos failus var atjaunot 30 dienu laikā pēc izdzēšanas.
```
Why: redundant `jūs` disappears; `veikt koplietošanu` and `veikt atjaunošanu` become verbs (`kopīgot`, `atjaunot`); `Jums ir iespēja` is cut; and `2⍽GB` gets a non-breaking space. All facts—2 GB, team sharing, 30-day restoration—remain.

**3 — Survey summary (comma before `kas`, plain style, quotes, numbers, ellipsis)**

Before:
```
Saskaņā ar klientu aptauju kas tika veikta no 2. maija līdz 10. maijam, 68% respondentu (850 cilvēki) izvēlas elektroniskos rēķinus. Uzņēmuma "Zaļais birojs" iniciatīva ļāva ietaupīt 12 000 lapas, un turpmāk tā tiks paplašināta...
```
After:
```
Klientu aptaujā, kas norisinājās no 2. līdz 10. maijam, 68⍽% respondentu (850 cilvēku) izvēlas elektroniskos rēķinus. Uzņēmuma „Zaļais birojs” iniciatīva ļāva ietaupīt 12⍽000 lapu, un turpmāk tā tiks paplašināta…
```
Why: `kas` opens a subordinate clause and is set off with commas on both sides; `tika veikta` becomes `norisinājās`; the quoted organization name uses Latvian marks; `68 %` and `12 000` get non-breaking spaces; numeral government changes the nouns to genitive plural (`850 cilvēku`, `12 000 lapu`); and the three dots become a single `…`. The survey period, percentages, counts, and expansion plan are unchanged.

## Sources and caveats

- Latviešu valodas aģentūra, “Nedēļas jautājums” (interpunkcija), [valoda.lv](https://valoda.lv/category/biek-uzdotie-jautjumi/interpunkcija/) — quotation-mark tradition, decimal comma, non-breaking spaces, and the statement that quote shape is not fixed by a single normative rule.
- Valsts valodas centrs, “Latviešu literārās valodas konsultāciju apkopojums”, [vvc.gov.lv](https://vvc.gov.lv/lv/latviesu-literaras-valodas-konsultaciju-apkopojums) — proper-name declension, official terminology, and native replacements for foreign terms.
- Valsts valodas centrs, “Tiesību aktu tulkošanas rokasgrāmata” (2025 PDF), [vvc.gov.lv](https://vvc.gov.lv/lv/media/20565/download?attachment=) — Latvian comma use before subordinate clauses, dash functions, and conventions in official texts.
- Latviešu valodas aģentūra, “Konsultācijas”, [valoda.lv](https://valoda.lv/konsultacijas/) — scope of official language consultations (spelling, grammar, lexicon, style).

**Caveats:** Latvian institutions differ on house typography: round quotes, angle quotes, dash length, and spacing conventions can vary by publisher or document type, so follow the stated house style and keep it consistent. Some advice above—especially cutting empty connectors, preferring verb-first UI copy, and always using `„…”` in web prose—is editorial guidance rather than a binding language-law requirement; official legal texts and direct quotations may preserve straight quotes or other source conventions. VVC consultation summaries record decisions at particular times; check the current official term or name form when publishing regulated or specialist content. This file covers standard Latvian, not Latgalian or dialectal texts.
