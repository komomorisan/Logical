# Finnish (`fi-FI`) Natural Writing Reference

## Scope

- Standard Finnish **yleiskieli** for product/UI copy, documentation, web prose, and official or customer messages in Finland.
- Covers typography, register choice, and common English-influenced phrasing (käännössuomi).
- Does **not** cover Sweden Finnish (`fi-SE`), Kven, regional dialects, or conversational *puhekieli*. Use colloquial forms only when deliberately writing dialogue or informal chat; do not mix them into neutral copy.
- Kotus/Kielitoimisto guidance is authoritative for spelling and punctuation; idiom and tone advice below is editorial judgment.

## Actionable rules

1. **Use Finnish quotation marks and attach them cleanly.**
   Standard Finnish uses the same curved double mark at both ends: `”…”.` Do not substitute English opening `“`, straight `"`, or spaced quotes. Put no space inside the marks, and wrap the whole inflected word rather than just the stem: `”leasingin”`, not `”leasing”in`. Angle quotes `»…»` (also the same mark at both ends) are accepted in books and magazines; choose one convention and stay consistent. Keep a following comma outside unless it belongs to the quotation: `”Palkinto oli todellakin yllätys”, kirjailija totesi.` Keep a question mark inside when the quoted text itself asks: `”Tarvitaanko täällä apua?” hän kysyi.`

2. **Use a spaced en dash, sparingly, for sentence breaks.**
   For a parenthetical aside, clarification, or rhetorical continuation, write the shorter dash `–` (U+2013) with a space on both sides: `Päivitys asentuu taustalla – ilman uudelleenkäynnistystä.` Do not imitate the unspaced English em dash `—`. Finnish punctuation guidance recommends using this sentence dash very sparingly because it quickly loses its force. If a subordinate clause follows a parenthetical dash, either attach the comma to the dash or omit it, but rewrite when the result is hard to parse.

3. **Choose sinuttelu or teitittely once, and keep it consistent.**
   *Sinuttelu* uses `sinä`/2nd-person singular forms; *teitittely* uses `Te`/2nd-person plural forms. Pick one for the whole message and never drift between them. In Finland teitittely is relatively rare and is not automatically required to sound polite; even most older readers do not necessarily expect it. Modern UI and instructions usually work best with a direct imperative and no pronoun: `Tallenna tiedosto`, not `Sinun tulee tallentaa tiedosto`. Use `Te` when house style, a formal letter, or the relationship clearly calls for it. For neutral general statements, passive is often natural: `Tiedosto tallennetaan automaattisesti`.

4. **Cut English-shaped framing and inflated phrasing.**
   Start with the actual claim instead of an announcement: `On tärkeää huomata, että X` → state `X` directly. Prefer `X ja Y` or `sekä X että Y` over `ei ainoastaan X, vaan myös Y`. Replace calqued importance phrases with plain verbs: `on keskeisessä roolissa` → `on tärkeä` or `vaikuttaa paljon`; `tehdä eroa` → `vaikuttaa`; `viedä seuraavalle tasolle` → `parantaa`; `nykymaailmassa` → `nykyään` or nothing. Also prefer finite verbs to heavy noun chains: `asian käsittelyn suorittaminen` → `käsittele asia`.

5. **Let Finnish omit unnecessary pronouns and use direct instructions.**
   Finnish is pro-drop: omit `minä`, `sinä`, `me` unless they mark contrast or emphasis. In UI copy, a verb-first imperative is usually more natural than an English-style “you can / you need to” construction. In instructions, address the reader consistently through the imperative, not by alternating between `sinä`, `sinun täytyy`, and passive constructions. In neutral documentation, the passive works well when the actor is irrelevant.

6. **Close compounds and avoid English title case.**
   Write Finnish compounds as one word: `käyttöliittymä`, `tiedostonsiirto`, `verkkokauppa`. Do not split them with English-style spaces. Use sentence case in headings, buttons, and labels: capitalize the first word and proper nouns only, not every major word. Days, months, languages, and nationalities are lowercase: `maanantai`, `tammikuu`, `suomi`, `suomalainen`. Product names and trademarks keep their established capitalization.

## Native before → after examples

### 1. Empty framing and translationese → direct claim

**Before**

> On tärkeää huomata, että uusi työtila on keskeisessä roolissa päivittäisessä työssä. Se ei ainoastaan nopeuta tehtävien jakoa, vaan myös parantaa tiimin viestintää.

**After**

> Uusi työtila nopeuttaa tehtävien jakoa ja parantaa tiimin viestintää.

The revised version drops the announcement, the calqued “key role” phrase, and the `ei ainoastaan … vaan myös` frame. The concrete benefits carry the sentence on their own.

### 2. Stiff modal + overt pronoun → consistent direct address

**Before**

> Hei! Sinun tulee toimittaa hakemus 30. päivään mennessä. Sen jälkeen sinä voit seurata tilannetta verkkopalvelussa. Käsittely kestää noin viisi arkipäivää.

**After**

> Hei! Toimita hakemus 30. päivään mennessä. Voit seurata hakemuksen käsittelyä verkkopalvelussa. Käsittely kestää noin viisi arkipäivää.

Both versions address the reader informally, but the revision uses the natural Finnish imperative instead of `sinun tulee`, drops the redundant `sinä`, and makes `hakemuksen käsittely` the object of `seurata`.

### 3. English punctuation habits → Finnish punctuation

**Before**

> Poista tiedosto — toimintoa ei voi perua. Sovellus kysyy: "Poistetaanko tiedosto?"

**After**

> Poista tiedosto – toimintoa ei voi perua. Sovellus kysyy: ”Poistetaanko tiedosto?”

The after text uses the spaced shorter dash `–` instead of an unspaced em dash and Finnish `”…”.` quotation marks with the question mark inside the quoted question.

## Verified sources

- Kielitoimiston ohjepankki, **“Lainausmerkit”** (updated 2023-09-25) — Finnish quotation-mark shapes, spacing, inflected words, and punctuation examples. https://kielitoimistonohjepankki.fi/ohje/lainausmerkit/
- Kielitoimiston ohjepankki, **“Ajatusviiva virkkeen välimerkkinä”** (2021-05-31) — spaced sentence dash, restraint, comma handling, and heading examples. https://kielitoimistonohjepankki.fi/ohje/ajatusviiva-virkkeen-valimerkkina/
- Kielitoimiston ohjepankki, **“Ajatusviiva”** (2022-03-29) — dash types and the recommendation of the shorter dash in SFS 4175. https://kielitoimistonohjepankki.fi/ohje/ajatusviiva/
- Kotus, **”Onko teitittely oikeasti niin vaikeaa!”** (2026-05-18) — sinuttelu vs. teitittely in Finland and the observation that teitittely is relatively uncommon and not generally expected even by older speakers. https://kotus.fi/onko-teitittely-oikeasti-niin-vaikeaa/

## Caveats

- The Kotus pages support the typography and register rules. The anti-calque list is editorial guidance based on recurring English-influenced Finnish patterns; those expressions are grammatical, not formal errors, so judge them by frequency and context rather than treating one occurrence as proof of poor writing.
- `»…»` is a legitimate Finnish alternative to `”…”`, especially in print. A house style may choose it; the important point is consistency, not forcing one mark everywhere.
- The teitittely article is explanatory/opinion journalism on Kotus’s site reporting a researcher’s view, not a binding language recommendation. Formal institutions may still have their own conventions; follow the audience and house style.
- Finnish punctuation allows a spaced sentence dash; the guidance is to avoid overusing it, not to ban every dash. Hyphens in compounds and ranges follow separate rules.
- This reference is for Finland Finnish and standard prose. Sweden Finnish vocabulary, dialectal features, and specialist legal drafting need separate review.
