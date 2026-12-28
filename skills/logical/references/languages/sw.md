# Swahili (Kiswahili) — Natural Writing Reference

## Scope

Standard written East African Swahili (*Kiswahili sanifu*, Latin script; Tanzanian, Kenyan, and wider EAC usage) for UI copy, product/help documentation, official messages, and editorial prose. Covers register, idiom, grammar-sensitive phrasing, orthography, and typography. Excludes Sheng and heavily code-mixed urban chat, dialect dialogue, classical poetry, and Ajami (Arabic-script) conventions. BAKITA (Tanzania), BAKIKE/CHAKITA (Kenya), and the East African Kiswahili Commission (EAKC) provide regional and national reference points, but no single current online manual settles every detail; treat these rules as defaults and follow project glossaries and house style.

## Rules

1. **Match register to the job: plain standard Swahili for UI, measured formality for official prose.** Use direct imperative verbs in UI and help text (`Jisajili`, `Hifadhi`, `Angalia`, `Tafadhali jaribu tena`) and contemporary standard words. Avoid ceremonial connectors (`kwa minajili hii`, `halikadhalika`, `kwa mujibu wa`) unless legal or official prose calls for them, and keep `tafadhali` for genuine polite requests rather than every sentence. Do not use Sheng or casual slang (`poa`) in standard copy, and avoid unnecessary English code-switching when a settled Swahili term exists (`thibitisha`, not `confirm`; `pakua`, not `download`). A well-established loanword inflected as Swahili is acceptable when it is the clearest term. [3]

2. **Write Swahili collocations, not English prepositions or noun stacks.** Use `kwenye` for digital or abstract locations (`kwenye tovuti`, `kwenye akaunti`, `kwenye mfumo`), not literal `juu ya`. Link nouns with the `-a` connector (`mipangilio ya akaunti`, `ukurasa wa malipo`) instead of stacking English-style noun compounds. Prefer verbs to coined light-verb phrases (`fanya usajili` → `jisajili`; `fanya malipo` → `lipa`), though established phrases such as `toa msaada` are natural. Use `na` only for genuine coordination; if it blurs the relationship, split the sentence or say `pamoja na`, `kwa`, or `au`. Prefer an existing word to a prestige borrowing: `kashfa`, not `skendo`. [2][3][4]

3. **Honour noun-class agreement and let verb prefixes carry pronouns.** Make demonstratives, possessives, adjectives, relatives, and subject/object prefixes agree with the noun (`Kifaa hiki hakiwezi...`; `Mfumo huu umeandaliwa...`; `mipangilio yake`). Do not default to `hii` or `yake`. Omit independent pronouns (`mimi`, `sisi`, `wewe`, `wao`) unless contrastive or emphatic: `Tunapendekeza...`, not `Sisi tunapendekeza...`; `Waambie...`, not `Waambie wao...`. Keep tense and aspect natural with `-na-`, `-li-`, `-ta-`, `-me-`, and `-ki-`; do not stack `kuwa` plus a habitual/continuous form to mirror English progressives or perfects. [3]

4. **Cut translationese filler and stock emphasis.** Delete empty openers such as `Ni muhimu kutambua kwamba...` when the following clause already states the point; for a real reminder write `Kumbuka kwamba...`. Reserve `Si tu X, bali pia Y` for genuine contrast rather than using it as the default connector. Replace vague scene-setting such as `katika ulimwengu wa kisasa` or `katika enzi hizi za kidijitali` with a specific context or a plain `sasa`. Use `kwa ujumla` or `kwa kumalizia` only when summarizing or concluding, not as paragraph decoration. Prefer one clear claim per sentence over long, source-shaped periods. [3]

5. **Keep standard orthography intact, including `ng'` and digraphs.** Preserve the apostrophe in `ng'` (`ng'ombe`) and distinguish it from `ng` (`ngoma`); do not strip it during smart-quote conversion or text normalization. Keep the standard consonants and digraphs (`dhuluma`, not `dhuruma`; `ghali`; `thamani`). Write fixed expressions as separate words (`kwa sababu`, `kwa hiyo`, `hata hivyo`, `kwa mfano`), not `kwasababu`, `kwahiyo`, `hatahivyo`, or `kwamfano`. Do not add stress marks (`Kiswahíli` is nonstandard), and do not invent an extra `u-` noun where the standard noun lacks it (`woga`, not `uwoga`). [2]

6. **Use sentence case and restrained, consistent punctuation.** Write headings, buttons, labels, and menu items in sentence case (`Badilisha nenosiri`, not `Badilisha Nenosiri`). Capitalize sentence beginnings, proper names, languages and nationalities (`Kiswahili`, `Mkenya`), days and months (`Jumatatu`, `Januari`), and acronyms (`BAKITA`). Use `“…”` for direct speech and quoted terms, with `‘…’` only for nested quotations. Attach standard Latin punctuation (`. , ; : ! ?`) to the preceding word with no space before it, and do not wrap every UI label or button in quotes merely because the English source does. Capitalized honorifics and titles (`Rais`, `Waziri`, `Profesa`) are common in Kenyan editorial usage but vary by house style; pick one convention per surface. [1]

## Original Before → After Examples

These rewrites were authored for this reference; they are not quotations from the sources.

### 1. UI onboarding — register, light verb, repetition

- **Before:** `Ili kufanya usajili wa akaunti yako, unaweza kutumia barua pepe yako na baada ya hapo unaweza kuingia kwenye mfumo.`
- **After:** `Jisajili kwa barua pepe yako, kisha ingia kwenye akaunti.`
- **What changed:** replaced the periphrastic `kufanya usajili` and repeated `unaweza` with direct imperatives (`Jisajili`, `ingia`); removed the second `yako`; kept the natural digital collocation `kwenye akaunti` and dropped the unnecessary `mfumo`.

### 2. Connection error — noun-class agreement and calqued preposition

- **Before:** `Kifaa hii haiwezi kuunganishwa juu ya mtandao. Tafadhali angalia mipangilio yako ya Wi-Fi.`
- **After:** `Kifaa hiki hakiwezi kuunganishwa kwenye mtandao. Tafadhali angalia mipangilio yako ya Wi-Fi.`
- **What changed:** `kifaa` is class 7, so the demonstrative and subject prefix become `hiki` and `hakiwezi`; `juu ya mtandao` is a literal “on the network” calque and becomes `kwenye mtandao`. The polite `Tafadhali` remains appropriate for an error message.

### 3. Formal note — filler opener, redundancy, wordiness, spelling

- **Before:** `Ni muhimu kutambua kwamba kwasababu mahitaji ya wateja yameongezeka, sisi tunapendekeza kwamba mfumo ufanyiwe maboresho ili kuhakikisha kwamba huduma inakuwa bora zaidi.`
- **After:** `Kwa kuwa mahitaji ya wateja yameongezeka, tunapendekeza kuboresha mfumo ili huduma iwe bora zaidi.`
- **What changed:** removed the empty opener `Ni muhimu kutambua kwamba`; fixed `kwasababu` to `kwa kuwa` (or `kwa sababu`); dropped the redundant independent pronoun `sisi`, since `tu-` already marks “we”; replaced the nominal `tunapendekeza kwamba mfumo ufanyiwe maboresho` with the direct `tunapendekeza kuboresha mfumo`; tightened the purpose clause to `ili huduma iwe bora zaidi`.

## Verified Sources & Caveats

1. **Mary Wangari, “UKUMBI WA LUGHA NA FASIHI: Jinsi unavyotakiwa kutumia alama mbalimbali za uakifishaji,” *Taifa Leo* (Nation Media)** — <https://taifaleo.nation.co.ke/makala/ukumbi-wa-lugha-na-fasihi-jinsi-unavyotakiwa-kutumia-alama-mbalimbali-za-uakifishaji/>. Editorial guidance on capitalization (proper names, nationalities, titles, acronyms, days, months) and sentence punctuation. **Caveat:** a newspaper feature, not a normative grammar; some examples reflect older classroom conventions, so use it for general editorial practice rather than as a complete code.
2. **“Uchanganyaji R na L na Makosa Mengine ya Kiswahili Yafanywayo na Wanahabari,” *The Chanzo* (15 February 2024)** — <https://thechanzo.com/2024/02/15/uchanganyaji-r-na-l-na-makosa-mengine-ya-kiswahili-yafanywayo-na-wanahabari/>. Native editorial critique of newsroom errors, including `dhuluma` vs `dhuruma`, `woga` vs `uwoga`, and ambiguous `na`. **Caveat:** an opinion/commentary piece focused on journalism, not an official standard or exhaustive grammar.
3. **Mozilla Localization, “Swahili (sw) — Style Guide”** — <https://mozilla-l10n.github.io/styleguides/sw/>. Guidance on clear, friendly, concise register; avoiding long nested sentences and source-structure calques; using `-a` for compounds; avoiding literal prepositions and made-up compounds; using simple tenses. **Caveat:** a product-localization guide, not an East African language standard; its number, date, and currency examples are tied to Mozilla/English source conventions and should not be treated as general Swahili typography rules.
4. **“Protecting Kiswahili is a national duty for Taifa Leo, not a tabloid game,” *Nation* (21 August 2025)** — <https://nation.africa/kenya/blogs-opinion/opinion/protecting-kiswahili-is-a-national-duty-for-taifa-leo-not-a-tabloid-game-9074172>. Quotes Prof. Kithaka wa Mberia on unnecessary anglicisation (`skendo` where `kashfa` exists) and the influence of newspapers on usage. **Caveat:** an opinion piece arguing a purist position; borrowing is normal when a concept genuinely lacks a term, so do not over-purify settled loans.

**General caveats:** Standard Swahili is shared across Tanzania, Kenya, and the wider EAC, but spelling, capitalization, and especially technology vocabulary vary by country, publisher, and domain. Some guidance above reflects Kenyan newspaper usage (notably capitalized titles); others reflect translation/localization practice. Follow the project's glossary and house style, and verify regulated or technical terminology against BAKITA, TUKI, or EAKC publications. Modern loanwords and their noun classes are still settling; choose the clearest established term, apply agreement consistently, and have a native editor confirm high-stakes copy.
