# Slovenian (`sl`)

Use for Slovenian-language prose, UI copy, emails, and document editing. Rules below cover register, natural idiom, dual agreement, and Slovenian typography; they are not an exhaustive grammar. Examples are original; sources are listed at the end.

## Rules

1. **Use `vikanje` as the neutral formal default, and keep the address consistent.** Address an unfamiliar or senior adult with 2nd-person plural forms (`vi`, `vam`, `vaš`); switch to `tikanje` only when invited. After `Spoštovani,` (or `Pozdravljeni,`) continue in lowercase on the next line; after `Spoštovani!` start with a capital. Capitalized `Vi`, `Vam`, `Vaš` are permitted when politely addressing one person, but are not obligatory; lowercase is equally respectful. Do not capitalize them for a group or institution, and do not mix lower- and uppercase forms or `ti`/`vi` forms in one message.

2. **Use the dual for exactly two, across the phrase and clause.** Standard Slovenian marks two with dual pronouns, nouns, adjectives, and verbs: `Dva predloga sta prispela.`, `Obe stranki sta pripravljeni.`, `Pred dvema dnevoma ...`. Do not substitute plural forms (`so prispeli`, `pred dvemi dnevi`) for two. Use singular or plural for one, three or more, or a collective: `Trije predlogi so prispeli.`, `Skupina je prispela.` Colloquial pluralization is common in speech but is not standard in edited prose.

3. **Write with Slovenian verbal economy, not English-shaped nominal phrases.** Slovenian has no articles: use `ta` or `tisti` only to point or contrast, not automatically for English “the.” Finite endings identify the subject, so omit `jaz`, `mi`, `vi` unless contrasting (`Pregledali smo ponudbo.`, not `Mi smo ...` as a neutral opening). Prefer a verb to a light-verb plus noun phrase: `opraviti pregled` → `pregledati`, `izvesti plačilo` → `plačati`, `dati predlog` → `predlagati`.

4. **Use Slovenian quotation marks and place punctuation by the quote’s syntactic role.** Default to double angle quotes `»…«`; for a quotation inside a quotation use single `›…‹` (SP) or `‘…’` (ePravopis), choosing one convention and keeping it. Straight `"..."` and English curly `“...”` are not the default Slovenian style. A quoted full sentence keeps its final punctuation inside (`Rekla je: »Pridem jutri.«`), as does a comma before a reporting clause (`»Pridem jutri,« je rekla.`). When the quoted fragment is integrated into your sentence, the sentence’s punctuation goes outside (`Rekla je, da bo »prišla jutri«.`).

5. **Distinguish `pomišljaj`, `vezaj`, and numeric ranges.** Use a spaced en dash `–` for a parenthetical or appositive break (`Ponudba – žal prepozna – ni bila sprejeta.`). Use an unspaced en dash for ranges and endpoints (`1941–1945`, `80–100 EUR`, `Ljubljana–Trst`). Keep the short hyphen `-` for compounds and line breaks (`slovensko-italijanski`, `poljsko-ruski`). Do not use a spaced hyphen `-` or an em dash `—` as the ordinary sentence dash.

6. **Bind numbers, units, dates, and one-letter prepositions with non-breaking spaces.** Write decimals with a comma (`3,14`), thousands with a dot or non-breaking space (`132.457` or `132⍽457`), and a space before `%` (`50⍽%`). Keep number and unit together (`5⍽m`, `10⍽kg`), date parts together (`31.⍽12.⍽2026`), and one-letter prepositions with the next word (`v⍽Ljubljani`, `s⍽stranko`). Here `⍽` marks U+00A0; in Markdown use `&nbsp;` or the literal NBSP where rendered output must not wrap.

## Original before → after examples

**1 — Formal email (salutation, light verbs, quotes)**

Before:
```
Spoštovani,
V zvezi z vašim povpraševanjem vam sporočamo, da smo mi opravili pregled ponudbe in da bomo plačilo izvedli v petek. Rekli ste: "Ponudbo bomo poslali do srede."
Lep pozdrav
```
After:
```
Spoštovani,
v zvezi z vašim povpraševanjem vam sporočamo, da smo ponudbo pregledali in da bomo plačali v petek. Rekli ste: »Ponudbo bomo poslali do srede.«
Lep pozdrav
```
Why: lowercase continuation after the salutation comma; redundant `mi` removed; `opraviti pregled` → `pregledati` and `izvesti plačilo` → `plačati`; ASCII quotes replaced with Slovenian quotes, with the full-sentence punctuation inside.

**2 — Dual and non-breaking spaces**

Before:
```
Pred dvemi dnevi so obe stranki poslali skupno ponudbo, ki velja do 31. 12. 2026. Za pripravo dokumentacije bomo izvedli pregled vseh 5 pogodb in vam rezultate poslali do petka.
```
After:
```
Pred dvema dnevoma sta obe stranki poslali skupno ponudbo, ki velja do 31.⍽12.⍽2026. Za pripravo dokumentacije bomo pregledali vseh 5⍽pogodb in vam rezultate poslali do petka.
```
Why: `pred dvema dnevoma` and `obe stranki ... sta poslali` restore dual agreement for two; `izvedli pregled` → `pregledali`; non-breaking spaces keep the date and `5 pogodb` together.

**3 — Dash, hyphen, range, and direct speech**

Before:
```
Letošnji dogodek - ki bo potekal v Ljubljani - bo združil slovensko-italijanske partnerje. Direktorica je dejala: "Program bo trajal od 8 do 12 ure in bo zajemal 80 do 100 nastopov."
```
After:
```
Letošnji dogodek – ki bo potekal v Ljubljani – bo združil slovensko-italijanske partnerje. Direktorica je dejala: »Program bo trajal od 8. do 12. ure in bo zajemal 80–100 nastopov.«
```
Why: spaced en dashes mark the inserted clause, while the hyphen remains only in the compound `slovensko-italijanske`; direct speech takes Slovenian quotes with final punctuation inside; clock times take `od 8. do 12. ure`; the range is written `80–100` without spaces or `do`.

## Sources and caveats

- [Slovenski pravopis: Pravila](https://fran.si/134/slovenski-pravopis/datoteke/Pravopis_Pravila.pdf) (Fran; see the sections on letter capitalization, quotation marks, dash and hyphen, numbers/units, and dates)
- [Jezikovna svetovalnica ZRC SAZU, “Pisemsko sporočanje: raba začetnice za ogovorom”](https://svetovalnica.zrc-sazu.si/topic/1055/pisemsko-sporo%C4%8Danje-raba-za%C4%8Detnice-za-ogovorom) (2016)
- [Fran, ePravopis: “narekovaj”](https://fran.si/135/epravopis-slovenski-pravopis/4415315/narekovaj?All=za&FilteredDictionaryIds=135&Query=za&View=2)
- [RTV Slovenija, Jezikovni spletovalec, “Slovenska dvojina ‒ praktična posebnost ali prezapleteni nebodigatreba?”](https://rtvslo.si/kultura/jezikovni-spletovalec/slovenska-dvojina-prakticna-posebnost-ali-prezapleteni-nebodigatreba/399468) (2016)

**Caveats:** The newer Pravopis 8.0 revision is updating Slovenian orthography; confirm which edition your publisher uses, since some recommended variants (for example the thousands separator) may differ. SP and ePravopis recognize several quotation-mark pairs, and their preferred nested single glyph differs (`›…‹` vs `‘…’`); choose one house convention. Capitalized `Vi`/`Vam` is optional social capitalization for one addressee, not a universal politeness rule; lowercase is standard and respectful. The dual is obligatory in edited standard Slovenian, but pluralized dual forms occur in speech and dialect and should not be copied into formal text. Avoiding light-verb phrases is an editorial preference rather than an absolute grammatical ban; retain one when it adds precision or rhythm.
