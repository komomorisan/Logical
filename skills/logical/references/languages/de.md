# German (DE / AT / CH) — Natural Writing, Register & Typography

## Scope

Applies to Standard German for `de-DE`, `de-AT`, and `de-CH` in product/UI copy, documentation, support, and formal or official text. Pick one locale per artifact; do not mix conventions. This is not a guide to Swiss German dialect or Luxembourgish.

## Rules

1. **Lock one locale’s quote and `ß` system.**
   - `de-DE`/`de-AT`: outer `„…“`, inner `‚…‘`. `»…«`/`›…‹` is an accepted alternative in general German, but do not mix quote systems in one text.
   - `de-CH`: outer `«…»`, inner `‹…›`. Official Swiss federal texts require guillemets and reject `»…«`. Write `ss` for `ß`: `Straße → Strasse`, `Fußball → Fussball`, `größer → grösser`.
   - With a reporting clause, the comma follows the closing quote: `„Wir melden uns“, schrieb das Team.` Do not insert a space before punctuation that directly follows a closing quote.

2. **Lock the address register to the reader.** Use formal `Sie` with capitalized `Ihr`/`Ihnen`, or informal `du` with lowercase `dein`/`dir` (except sentence start). Match imperatives and possessives throughout. Formal `Sie` is the safe default for AT/CH official, legal, and business copy; use `du` only with a consistent brand voice for consumer or community copy. Never drift between `Sie` and `du` in one text.

3. **Prefer verb-led German and a short *Satzklammer*.** Replace heavy *Nominalstil* with active verbs: `Wir prüfen Ihre Unterlagen`, not `Die Prüfung Ihrer Unterlagen erfolgt durch uns`. Do not separate a finite verb and its prefix or participle with long insertions. Cut translationese filler such as `es ist wichtig zu beachten`, `lass mich wissen`, and repeated `nicht nur … sondern auch`.

4. **Use regional standard vocabulary, not dialect.** For Austrian German, prefer `Jänner` and `heuer` where natural; for Swiss German, use Swiss standard terms such as `Velo`, `parkieren`, and `Billett`. Do not mix `Januar`/`Jänner` or `Fahrrad`/`Velo` in one artifact. Check the client glossary or regional dictionary before adding marked vocabulary; avoid folkloric greetings or dialect spellings unless intentional.

5. **Close or hyphenate German compounds.** Write `Kundendienst`, `Kundenbetreuung`, and `Online-Shop`; fix splits such as `Kunden Dienst` or `Buch Halter`. Do not force closed forms on established English loan phrases, proper names, or uncertain cases such as `Facility Management` without checking Duden or house style.

6. **Localize numbers, currency, dates, and dashes.**
   - Use a decimal comma for general numbers (`1,5`, `88,5 m`), and a decimal point for Swiss currency amounts (`Fr. 15.40`).
   - DE/AT commonly group thousands with a dot (`10.000`); Swiss official federal texts use fixed spaces (`2 000 000`), while general Swiss usage often uses an apostrophe (`2'000`). Pick one house style.
   - Use spaced en dashes for parenthetical breaks (`Das ist – kurz gesagt – möglich.`) and closed en dashes for ranges or compounds (`2020–2024`, `Schweiz–Österreich`).

## Original native before → after examples

### 1. DE — register, verb style, quote punctuation

- **Before:** „Die Prüfung Ihrer Unterlagen erfolgt innerhalb von zwei Werktagen,“ schrieb unser Team. Bitte lass uns wissen, falls du Fragen hast.
- **After:** „Wir prüfen Ihre Unterlagen innerhalb von zwei Werktagen“, schrieb unser Team. Bei Fragen melden Sie sich bitte bei uns.
- **Why:** Replaces nominal style with an active verb, places the comma after the closing quote, and keeps formal `Sie`/`Ihre` consistent. Facts preserved: the team wrote the message, review takes two working days, and readers can contact the team with questions.

### 2. AT — regional standard vocabulary

- **Before:** Die neue Regelung tritt im Januar in Kraft. Die Unterlagen für das laufende Jahr müssen Sie spätestens bis zum 15. Januar einreichen.
- **After:** Die neue Regelung tritt im Jänner in Kraft. Die Unterlagen für heuer müssen Sie spätestens bis zum 15. Jänner einreichen.
- **Why:** Uses standard Austrian `Jänner` and `heuer` while keeping formal `Sie`. Facts preserved: the rule takes effect in January, and documents for the current year are due by 15 January.

### 3. CH — Swiss typography and vocabulary

- **Before:** Größere Änderungen beim Parken von Fahrrädern treten im Januar in Kraft. Bitte beachten Sie die neuen Regeln für die Straße. Auf dem Schild steht „Ausfahrt freihalten“.
- **After:** Grössere Änderungen beim Parkieren von Velos treten im Januar in Kraft. Bitte beachten Sie die neuen Regeln für die Strasse. Auf dem Schild steht «Ausfahrt freihalten».
- **Why:** Applies Swiss `ss` (`Grössere`, `Strasse`), Swiss standard `parkieren` and `Velos`, and `«…»` quotes; `Januar` remains correct in Switzerland. Facts preserved: larger changes to bicycle parking take effect in January, new street rules apply, and the sign reads `Ausfahrt freihalten`.

## Sources

- Duden — *s-Schreibung: s, ss und ß* (Swiss/Liechtenstein `ß → ss`, § 25 E2): https://www.duden.de/sprachwissen/rechtschreibregeln/doppel-s-und-scharfes-s
- Swiss Federal Chancellery — *Schreibweisungen* (2nd updated ed. 2013, corrected 2015): guillemets, numbers, currency, dashes: https://bk.admin.ch/dam/de/sd-web/YVHazXZRkqKn/schreibweisungen.pdf
- Rat für deutsche Rechtschreibung — *Amtliches Regelwerk 2024* (§ 25 E2 `ss`/`ß`; § 79 E1(2) comma after closing quote): https://rechtschreibrat.com/DOX/RfdR_Amtliches-Regelwerk_2024.pdf
- Rat für deutsche Rechtschreibung — *Beschluss vom 10.11.2017: Darstellung länderspezifischer Variation* (regional terminology): https://rechtschreibrat.com/DOX/rfdr_2017-11-10_Beschluss_laenderspezifischer_Variation.pdf

## Caveats

- The Swiss Federal Chancellery *Schreibweisungen* govern German-language federal official texts and are stricter than general Swiss usage; the fetched PDF is the 2013/2015 edition, so verify whether a newer edition exists before citing paragraph numbers as current.
- For Swiss `ß`, the 2024 Regelwerk says `ss` can always be written in Switzerland and Liechtenstein, while Duden describes `ß` as generally replaced by `ss`. Enforce `ss` for `de-CH`.
- `in 2026` is not categorically wrong in German; prefer `2026`/`ab 2026` in UI labels and `im Jahr 2026` where prose clarity needs it rather than banning it outright.
- `Facility Management` is a contested “Deppenleerzeichen” example because established English loan phrases may retain spacing; use unambiguous examples such as `Kunden Dienst → Kundendienst`.
- Austrian terms such as `Rufzeichen`, `Beistrich`, and `Strichpunkt` are legitimate synonyms, not mandatory replacements; the Rechtschreibrat removed strict country labels in its 2017 variation decision.
- Swiss number formatting is context-dependent: official federal texts use a decimal comma for general numbers but a decimal point for currency, and fixed spaces for large numbers; general Swiss usage often uses apostrophe grouping.
