# Hungarian (hu-HU) native writing reference

## Scope

Standard Hungarian for Hungary (`hu-HU`): product and UI copy, documentation, email, and general prose. The rules cover address register, native sentence habits, and the official typography that English-first drafts most often break. They are not a brand voice, domain glossary, or a survey of Hungarian outside Hungary; where product terminology or regional usage conflicts, follow the approved glossary and a local editor.

## Rules

1. **Lock one address register per surface.**
   - Informal: `te` + 2nd-person verb (`Add meg`, `Megkapod`).
   - Formal: `Ön`/`Önök` + 3rd-person verb (`Adja meg`, `Megkapja`). `Maga` is also formally possible but can sound distancing; do not use it as the neutral default.
   - Do not mix the two in one flow. Hungarian is pro-drop: omit `én`/`te`/`Ön` unless contrast or courtesy requires it. Repeating `Ön` in every sentence reads like a glazed translation.

2. **Give the verb the work; strip officialese and calques.**
   - Turn noun + light verb into a concrete verb: `ellenőrzést végzünk` → `ellenőrizzük`; `felhasználásra kerül` → `felhasználjuk`; `döntést hoz` → `dönt`; `biztosítva van` → `elérhető` or `van`.
   - Cut redundant `az én`/`a te` and repeated subjects when the verb already marks the person: `Én úgy gondolom, hogy én...` → `Szerintem...`.
   - Treat `nem csak …, hanem … is` and `kulcsfontosságú szerepet játszik` as cluster warnings, not single-phrase bans; a plain `is` or a direct verb is usually cleaner.

3. **Keep Hungarian information order and verb prefixes.**
   - Put known information first and the focused element immediately before the verb. In negation, imperative, or focus, the verbal prefix follows the verb: `Nem nyitom meg a fájlt.` (not `Nem megnyitom…`); `Nyisd meg a fájlt!` (not `Megnyisd…`).
   - Use present tense plus a time expression when context already marks the future: `Holnap küldünk visszaigazolást.` is more natural than `Holnap fogunk küldeni egy visszaigazolást.` Do not ban `fog`; just do not translate English `will` mechanically.

4. **Use Hungarian quotation marks and the right dash.**
   - Primary quotation marks are `„…”` (low opening, high closing); nested quotes are `»…«`, not doubled quotes or English curly quotes. Keep an opening quote tight to the quoted text and use straight `"` only in code or markup input.
   - When a reporting clause follows a quote, use a spaced en dash and lowercase the reporting verb; omit the quote-final period, but keep `?` and `!`: `„Kész” – írta.`; `„Kész?” – kérdezte.`
   - Use the en dash `–` (U+2013) with spaces for a parenthetical or thought dash (`Ez – legalábbis szerintem – jó.`). Use the same glyph without spaces for ranges and connections (`9–17 óra`, `2026. december 28–29.`, `Budapest–Bécs`); use `-` only inside words (`e-mail`). Do not substitute an em dash `—`.

5. **Follow Hungarian date and number conventions.**
   - Write dates in Hungarian order with periods: `2026. december 28.` or `2026. 12. 28.` Attach suffixes to the day or year with a hyphen and no extra period: `2026. december 28-án`, `2026. december 28-áig`, `2026-ban`.
   - Keep same-month date ranges tight (`2026. december 28–29.`), but separate full dates with a spaced dash (`2026. december 28. – 2027. január 28.`).
   - Use a decimal comma with no following space (`3,14`); attach suffixes to `%` with a hyphen (`10%-os`). Write percentages closed up (`25%`) and put a space before currency units (`2 500 Ft`).

6. **Watch capitals, accents, and list punctuation.**
   - Use lowercase for months, weekdays, nationalities, and languages: `január`, `hétfő`, `magyar`, `német`. Use sentence case for headings and buttons; capitalize sentence starts and proper names, not every word.
   - Preserve `ő`/`ű` (double acute) as distinct from `ö`/`ü`—for example `időzítő`, `hűtő`—and never strip accents or replace them with apostrophes. Protect these characters from font and autocorrect damage.
   - Put no space before `, . ; : ! ?`; use one space after. Do not add an English serial comma before `és` in a simple list; use semicolons only when list items already contain commas.

## Before → after

All three pairs are original examples for this guide.

1. **Register drift**
   - Before: `Add meg az e-mail-címedet, majd válassza ki a csomagot.`
   - After: `Add meg az e-mail-címedet, majd válaszd ki a csomagot.`
   - Fix: `válassza` switches to formal address; keep informal `te` throughout.

2. **Officialese and passive nominalization**
   - Before: `A beállítások ellenőrzése a rendszer által automatikusan elvégzésre kerül.`
   - After: `A rendszer automatikusan ellenőrzi a beállításokat.`
   - Fix: replace the noun + `elvégzésre kerül` and agent phrase with one active verb and a natural object.

3. **English punctuation habits in a quote and date**
   - Before: `„A jelentés elkészült” — Írta a fejlesztő 2026. December 28.-án.`
   - After: `„A jelentés elkészült” – írta a fejlesztő 2026. december 28-án.`
   - Fix: spaced en dash (not em dash), lowercase reporting verb, lowercase month, and `-án` attached without an extra period.

## Verified sources

Checked through Keenable on 2026-12-28.

- [A magyar helyesírás szabályai, 12. kiadás (AkH.12)](https://helyesiras.mta.hu/helyesiras/default/akh12) — official MTA/Nytud online rulebook; see rules 240, 256 b), and 295–299.
- [Macskaköröm, lúdláb és a többiek – avagy az idézőjelekről](https://helyesiras.mta.hu/helyesiras/blog/show/idezojel) — official Helyes blog on `„…”`, nested `»…«`, and quote + reporting clause.
- [Gondolatjel, nagykötőjel, mínuszjel](https://helyesiras.mta.hu/helyesiras/blog/show/minuszjel) — official Helyes blog on dash and minus spacing.
- [Dátumok – Keltezés helyesírása](https://helyesiras.mta.hu/helyesiras/default/dates?q=2026-12-28) — official date tool with accepted forms and AkH.12 references.

## Caveats

- **Official baseline, not a monolith.** AkH.12 (2015) is the edition currently published on the official portal; it is normative guidance with optional variants. Some points, including courtesy-title capitalization and certain compounds, allow house-style choices. Pick one and stay consistent rather than mixing variants.
- **Do not overcorrect grammatical Hungarian.** Future `fog` + infinitive and `nem csak … hanem … is` are grammatical; flag dense clusters or genre mismatch, not a single occurrence. The hard failures are mixed `te`/`Ön` address, wrong quote glyphs, wrong date suffixes, and stripped accents.
- **Regional and domain variation.** Hungarian outside Hungary and specialist domains may prefer different vocabulary or forms; preserve approved product and legal terms and use a local editor. On screen, protect `ő`/`ű` and `„…”` from smart-quote conversions and keep the file in UTF-8.
