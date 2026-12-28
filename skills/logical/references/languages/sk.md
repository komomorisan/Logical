# Slovak (`sk`)

Use for Slovak-language prose, UI copy, emails, and document editing. Rules below cover register, idiom, orthography and typography, not exhaustive grammar. Examples are original; sources are listed at the end.

## Rules

1. **Choose vykanie as the neutral register and use Slovak address forms.** Address strangers, officials and customers with `vykanie` until `tykanie` is openly agreed; do not mix the two in one text. In formal correspondence, use the nominative: `Vážený pán Novák,`, `Vážená pani riaditeľka,`, not the Czech vocative `Vážený pane Nováku,`. Address by function alone or by surname, not both (`Vážený pán riaditeľ,`, not `Vážený pán riaditeľ Novák,`). End the salutation with a comma; in a traditional letter continue in lowercase (`Vážený pán Novák, ďakujem Vám…`). Capitalize `Vy`, `Vám`, `Váš` as a mark of respect in direct correspondence with a specific addressee; keep them lowercase in general prose and speeches. Write `S pozdravom` on its own line with no comma or period.

2. **Use Slovak quotation marks and put punctuation where it belongs.** Primary double quotes are `„takto“` and nested quotes are `‚takto‘`; straight `"` and English `“ ”` are non-standard in Slovak text. If a whole sentence is quoted, put the final punctuation before the closing quote: `Povedal: „Prídem zajtra.“` If only a word or phrase is quoted, put the closing quote before the sentence punctuation: `Bol to skutočne „impozantný výkon“, …`. When a reporting clause interrupts direct speech, close and reopen the quotes: `„Prídem zajtra,“ povedal, „ak bude čas.“`

3. **Separate dash, hyphen and ellipsis; bind units with non-breaking spaces.** Use the en dash `–` with spaces for parenthetical or appositive breaks and for ranges and pairs: `Táto kniha – vydaná ešte pred vojnou – je výborná.`, `1980 – 1990`, `strana 5 – 12`, `8 – 16 h`, `Bratislava – Košice`. Reserve the short hyphen for tight compounds (`slovensko-český`, `technicko-ekonomický`). Write the ellipsis as one character `…`, attached to the preceding word and separated from the next word by a space. Keep single-letter prepositions and conjunctions (`k`, `s`, `v`, `z`, `o`, `u`, `a`, `i`), number + unit or counted item (`50 %`, `250 €`, `5 ks`, `5 položiek`), grouped numbers (`2 500`), date components (`5. 9. 2023`), and title/initial + name (`Mgr. Novák`) together with non-breaking spaces; do not let a line break split them. In plain text or code, use a non-breaking space character or `&nbsp;`.

4. **Remove redundant possessives and turn English/Czech calques back into verbs.** Do not translate English possessive pronouns mechanically: `vďaka našim slovenským čitateľom našich novín` repeats the possessor; write `vďaka našim slovenským čitateľom`. Use `svoj` when the possessor is the subject, and `jeho/jej/ich` for someone else's: `teší sa zo svojich vnukov` (own grandchildren) vs `teší sa z jej vnukov` (another woman's grandchildren). Prefer finite verbs to empty light-verb phrases: `urobiť rozhodnutie` → `rozhodnúť sa`, `vykonať posúdenie` → `posúdiť`, `dať návrh` → `navrhnúť` or `predložiť návrh`. Watch for Czechisms in greetings and function words (`Vážený pane…`, `taky` for `tiež`), and do not copy Czech unspaced range dashes.

5. **Place clitics early and cut translatorese padding.** Short pronouns and particles (`sa`, `si`, `som`, `mi`, `ti`, `ho`, `mu`, `to`) normally stand in the second slot of the clause: `Včera som sa ti to snažil vysvetliť.`, not `Včera sa ti to snažil som vysvetliť.` Use `Rozhodol som sa…`, not `Ja som sa rozhodol…`, unless `ja` is genuinely contrastive. Cut empty framing (`je dôležité poznamenať, že…`, `v neposlednom rade`, `v rámci…`, `zo strany…`) when a direct verb or case does the work; prefer active voice and name the actor.

6. **Protect meaning, modality and proper names when editing.** Preserve `musieť/smieť/môcť`, `mal by`, negation, dates, figures, scope, UI strings, names, titles and direct quotations unless a content change is authorised. Do not turn cautious `mal by` into `musí` or rewrite technical terms of art into vague synonyms. If a plain-language rewrite changes obligation or certainty, stop and flag the ambiguity rather than guessing.

## Native before → after examples

**1 — Formal email (address, case, punctuation, greeting)**

Before:
```
Vážený pane Novák,
Chcel by som Vám poďakovať za rýchlu odpoveď.
S pozdravom,
```
After:
```
Vážený pán Novák,
chcel by som Vám poďakovať za rýchlu odpoveď.
S pozdravom
```
Why: nominative `pán Novák` replaces the Czech vocative `pane`; the text continues in lowercase after the salutation comma; `S pozdravom` takes no punctuation; `Vám` is capitalized in direct correspondence. Facts preserved: the writer thanks Mr Novák for a quick reply.

**2 — Natural prose (redundant subject, clitic placement, light verb)**

Before:
```
Ja som sa rozhodol, že návrh predložíme do piatku. Navrhujeme, aby ste vykonali posúdenie rozpočtu a oznámili nám svoje stanovisko.
```
After:
```
Rozhodol som sa, že návrh predložíme do piatku. Navrhujeme, aby ste posúdili rozpočet a oznámili nám svoje stanovisko.
```
Why: redundant `ja` is removed and the clitics follow the verb in `Rozhodol som sa`; the light-verb phrase `vykonali posúdenie` becomes the verb `posúdili`; the formal register stays intact. Facts preserved: the decision was made, the proposal will be submitted by Friday, and the addressee is asked to assess the budget and report their position.

**3 — Quotes, dash, ellipsis, and non-breaking spaces** (`⍽` marks a non-breaking space)

Before:
```
Riaditeľ povedal: "Musíme urobiť rozhodnutie do piatku - inak prídeme o zákazku..." V ponuke je 5 položiek za 250 €.
```
After:
```
Riaditeľ povedal: „Musíme sa rozhodnúť do piatku – inak prídeme o zákazku…“ V ponuke je 5⍽položiek za 250⍽€.
```
Why: Slovak quotation marks and sentence-ending punctuation go inside the quotes; the parenthetical dash is a spaced en dash; the single-character ellipsis is attached to `zákazku`; the calque `urobiť rozhodnutie` becomes `rozhodnúť sa`; non-breaking spaces keep `5 položiek` and `250 €` together. Facts preserved: the director said a decision is needed by Friday or the contract will be lost, and the offer contains 5 items for 250 €.

## Sources and caveats

- Jazykovedný ústav Ľudovíta Štúra SAV, *Pravidlá slovenského pravopisu* (3rd ed., Veda 2000; the 2013 edition is unchanged), [PDF on juls.savba.sk](https://www.juls.savba.sk/ediela/psp2000/psp.pdf) — punctuation, quotation marks, capital letters and letter conventions.
- Jazykovedný ústav Ľudovíta Štúra SAV, *Kultúra slova* 1995/3, [article on English interference in Slovak](http://juls.savba.sk/ediela/ks/1995/3/ks1995-3.html) — redundant possessive pronouns and `svoj` vs `jeho/jej`.
- Úrad pre normalizáciu, metrológiu a skúšobníctvo SR, *STN 01 6910:2023 Pravidlá písania a úpravy písomností*, [official preview](https://normy.normoff.gov.sk/norma/137679/nahlad) — scope and section coverage for official/business correspondence, e-mail layout and punctuation; the full text is paid.
- SME *Jazyková poradňa*, [answer on writing `Vy` with a capital letter](https://jazykovaporadna.sme.sk/q/1416) — explains the PSP rule for direct correspondence vs speeches and newspaper texts.

**Caveats:** PSP and STN are the key authorities, but Slovak typography and correspondence also follow house style. In particular, beginning an e-mail on a new line with a capital after the salutation comma is common even though the traditional letter/STN continuation is lowercase; pick one convention and keep it consistent. Capitalized `Vy/Vám/Váš` belongs to respectful direct correspondence, not general prose, speeches or quotations. Ellipsis glyph and dash width may vary by typeface and stylesheet; the spaced en dash and `…` used here are the standard editorial choice—do not copy Czech unspaced ranges. The 1995 *Kultúra slova* examples are evidence of style, not a current frequency study, and not every possessive or passive is an error. AI/translationese cues are editorial diagnostics, not proof of authorship. Sources were checked on 2026-12-28; recheck links and the current standard before publishing.
