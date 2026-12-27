# Natural Multilingual Writing & Anti-Translationese

Script-accurate typography, registers, orthography updates, and anti-AI-translationese across **19 major languages** (10 European + 9 Asian/ME/Indic). **Never enforce English rules (`microcopy-and-noise.md`) on non-English text!** Complements [cross-cutting-ux.md](./cross-cutting-ux.md) §1 (HTML/CSS i18n/RTL).

---

## 1. Cross-Script Rules & Empirical Baseline

- **Region ≠ script:** key rules by full BCP-47 locale (`zh-CN` vs `zh-TW`, `fr-FR` vs `fr-CA`, `de-DE` vs `de-CH`, `pt-BR` vs `pt-PT`, `es-ES` vs `es-419`, `ar-EG` vs `ar-MA`, `en-US` vs `en-GB`).
- **Title Case ban:** ALL non-English languages below use **sentence case** in headings/buttons (DE capitalizes nouns). English Title Case is an immediate AI giveaway.
- **Connected/complex scripts (`ar`, `hi`, `th`):** **ZERO** positive `letter-spacing`, **NO** faux `italic`, **NO** `text-transform: uppercase`. **WCAG 2.2 SC 1.4.12 explicitly exempts** non-applicable text-spacing properties for these scripts!
- **CJK–Latin spacing:** do **NOT** insert manual `U+0020` / `U+3000` spaces for visual gaps — declare CSS **`text-autospace: normal`** (Baseline 2025: Chrome/Edge 140, FF 145, Sf 18.4; **trap:** browsers still default to `no-autospace`, so declare explicitly!).
- **Empirical AI translationese (2025–2026):**
  - *34 languages* (`arXiv:2605.25358`, 298M lines): *emphasize* verbs surged in **24/34**, *importance* nouns **20/34**, *innovative* **18/34**; top-20 AI lemmas **+15.1%** (`DE +70.8%`).
  - *7-lang pairs* (**Hastewire 2026**, `N=2,100`): `key/crucial/essential` hits **53–71%** AI vs **6–17%** human across EN/ES/PT/IT/FR/DE; `not only…but also` **55–68%** in ES/DE vs **9–21%** human; 21–40% of pre-2020 human pages still hit ≥1 classic tell — **flag clusters only!**
  - *WMT 2026 MELT* (`2026.wmt-main.25`): **same-family GPT-5 rated MT output more natural than human refs in KO/ZH/JA** — never trust same-family LLM-as-a-Judge as sole pass gate!
  - *Detector caution:* edit drafts for clarity only, **never** as authorship evidence (`arXiv:2608.26710v1`, 135k pairs: FPR spanned **0–100%**).

---

## 2. Master Typographic Matrix (CLDR v49 + National Authorities)

| Locale | Outer / Inner Quotes | Special Spacing / Punctuation | Dash / Decimal |
|---|---|---|---|
| `en-US` | `“…”` / `‘…’` | `,` `.` inside quotes (excl. literal code/UI) | `—` closed · `.` |
| `en-GB` | `‘…’` / `“…”` *(OUP)* or `“…”` / `‘…’` *(Guardian)* | Logical punct (inside only if in original) | `–` spaced · `.` |
| `es` | `«…»` → `“…”` → `‘…’` (print) | **Mandatory `¿…?` `¡…!`**; `. , ; :` outside | `—texto—` glued · `,` (ES) / `.` (MX) |
| `fr-FR` | `«…»` → `“…”` | **`U+00A0`** inside `« »`; **`U+202F`** before `; ! ?` (`:` too in JO) | Spaced `–`/`—` · `,` · `14 h 30` |
| `fr-CA` | `«…»` → `“…”` | **`U+00A0`** inside `« »` & `:`; **NO space** (or `U+202F`) before `; ! ?` | `,` · `24,99 $` |
| `de-DE`/`AT` | `„…“` / `‚…‘` (alt `»…«`) | `,` outside closing quote | Spaced `–` · `,` |
| `de-CH` | `«…»` / `‹…›` | **NO `ß` — always `ss`** | Spaced `–` · `,` |
| `pt-PT`/`BR` | PT `«…»` / `“…”`; BR `“…”` / `‘…’` | None | `,` |
| `it` | `«…»` / `“…”` | Avoid `—` in prose (use `,` `()` `:`) | `,` |
| `ru` | `«…»` / `„…“` | Keep `ё` consistent (all or none) | **Spaced `—` mandatory!** · `,` |
| `pl` | `„…”` / `»…«` *(PWN)* | Commas before `że, który, bo, gdy, jeśli` | Spaced `–` · `,` |
| `nl` | `‘…’` / `“…”` (pick 1!) | Closed compounds (no *spatiefouten*) | `,` |
| `uk` | `«…»` / `„…“` | Curly apostrophe `’` (never `'`) | Spaced `—` · `,` |
| `zh-CN` | `“…”` (Ambiguous width) | `。，、；：！？` `《》`; lower-left; max 3 `？`/`！`, 2 `……` | Fullwidth · `.` |
| `zh-TW`/`HK` | `「…」` / `『…』` (Wide) | Same stops centered in cell; OpenCC `s2twp` ≠ lossless! | Fullwidth · `.` |
| `ja` | `「…」` / `『…』` | `。、` (or consistent `，`); halfwidth digits; space after line-internal `？`/`！` (*文化庁* 2022) | `.` |
| `ko` | `“…”` / `‘…’` | Space before bound noun (`것, 수`); `:` no space before, 1 after | `.` |
| `ar` | `«…»` / `“…”` | RTL + `<bdi>`; `،` `؛` `؟`; **Mashriq `٠–٩` vs Maghreb `0–9`** | `٫`/`٬` or `.`/`,` |
| `hi` | `“…”` / `‘…’` | Danda **`।`** (`U+0964`) / `॥` (`U+0965`), no wrap to line-start, none on buttons | `.` |
| `tr` | `“…”` / `‘…’` | Proper-noun apostrophe w/ **mandatory exceptions** (see #17) | `,` |
| `vi` | `“…”` / `‘…’` | **Unicode NFC**; consistent tone style (*cũ* vs *mới*) | `,` |
| `th` | `“…”` | **Clause spaces only** (no word spaces!); **no trailing `.`**; keep `ๆ` attached | `.` |

---

## 3. European Language Cards (`Not for X: use Y`)

1. **EN (US vs UK):** pick 1 locale (never mix `-ize`/`-our`/quotes/dates). Allow positive contractions (`we're`); spell out **`cannot` / `do not`** in safety/errors/legal (GOV.UK). Swap `utilize`/`leverage` → `use`.
2. **ES (ES vs LatAm):** pan-Hispanic = `tú` (or formal `usted`) + **`ustedes`** (never `vosotros` or regional `voseo` verbs w/ `tienes`!). Cut overt subjects (`yo/nosotros/él` — pro-drop!), replace agentless `ser + participio` with reflexive `se` (`Se aprobó el informe`), cut distant *gerundio de posterioridad* (`y entró en vigor` — RAE DPD 2.ª ed. July 2025 allows immediate/causal only), kill `realizar` / `en el ámbito de` / `crucial` / `no solo…sino también` / `en conclusión`.
3. **FR (FR vs QC vs CH):** lock `vous` (or brand `tu`). Always **accent capitals** (`État`, `À`). Cut `il convient de` / `force est de constater` / `en constante évolution` / `plonger dans` / `tirer parti de` / `permettre de` spam / `procéder à la vérification` → `vérifier`.
4. **DE (DE/AT/CH, 2024 RfdR & Duden 29):** lock `Sie` vs `du`. Closed/hyphenated compounds (no *Deppenleerzeichen* `Facility Management`!). Keep `Satzklammer` short; replace *Nominalstil* (`Durchführung der Prüfung`) with active verbs (`Wir prüfen`). Kill `"in 2026"` (→ `2026`/`im Jahr 2026`), `"lass mich wissen"`, `"es ist wichtig zu beachten"`, `"nicht nur…sondern auch"`. *(Nuance: `"Sinn machen"` is attested historically — avoid only in ultra-conservative legal/corporate DE, don't call it ungrammatical.)*
5. **PT (BR vs PT, AO90 + Brazil `Lei 15.263/2025`):** AO90 unifies *spelling*, **not** syntax/vocab (`ficheiro`/`autocarro`/`estou a fazer` + ênclise `Parece-me` in PT vs `arquivo`/`ônibus`/`estou fazendo` + próclise in BR; `você` sounds abrupt in PT!). Kill `gerundismo` (`vai estar fazendo`), `vale ressaltar`, `no cenário atual`, `mergulhar fundo`, `alavancar`, `não apenas…mas`.
6. **IT:** lock `Lei` vs `tu`. Kill *burocratese* (`porre in essere`→`fare`, `effettuare un controllo`→`controllare`, `il presente documento`→`questo documento`, `di cui sopra`). **Anti-school-habit rule:** in UI/tech/legal, **repeat the exact term** — do NOT cycle synonyms (`utente→cittadino→destinatario`)! Kill `è importante notare`, `in conclusione`, `fondamentale`, `rappresenta`, overt pronouns.
7. **RU:** **`Вы`/`Ваш`** *only* for polite singular to 1 person (lowercase `вы` acceptable in modern apps & **mandatory** for plural/web UI!). **CRITICAL:** RU prose legitimately uses **11.6–39.7 dashes/1k** (`тире` §164) — **NEVER run English no-dash bans!** (`slop-atlas 2026`: human mixes `—`/`–`/`-`, LLMs emit **99.8% `—`**). Kill *канцелярит* (`осуществление проверки`→`проверить`), rigid SVO (use theme→rheme!), `не просто X, а Y` (`8.9–35×`!), `важно понимать`, `в современном мире`, `бесшовный`, `критически`.
8. **PL (RJP binding Jan 1, 2026):** `Pan/Pani/Państwo` + **3rd-person verb** (`Czy może Pan…?`); avoid `Szanowny Panie Kowalski` (use `Szanowny Panie` / `Szanowna Pani Anno`). LLMs emit `–` not `—` (OSF `fy4tr_v1` null). Kill `zrobić różnicę`, `robić sens`, `adresować problem`, `spotkać oczekiwania`, `odgrywa kluczową rolę`.
9. **NL:** lock `je/jij` vs `u`. Close compounds (`klantenservicemedewerker`, no *Engelse ziekte* splits!), `de actiefste` (not `de meest actieve`), `de data zijn`, `actie ondernemen` (not `nemen`). Prefer **ISO 24495-1** clarity over rigid "B1 word lists" (Taalunie/Jansen critique).
10. **UK (2019 Orthography → State Standard Mar 28, 2026):** `проєкт` (not `проект`), `пів години`, feminitives. Kill active participles `-уч/-юч/-ач/-яч` (`діючий закон` → **`чинний закон`**!), `на протязі` → `протягом`, `згідно з`, Cyrillic/Latin homoglyphs, `у/в` & `і/й` euphony errors.

---

## 4. Asian, Middle Eastern & Indic Language Cards (`Not for X: use Y`)

11. **ZH (`zh-CN` vs `zh-TW`/`HK`):** never raw char-convert (`OpenCC s2tw` makes non-local `軟件`/`默認`; `s2twp` still needs human review: `菜單`≠`選單`, `文件`≠`檔案`!). Use topic-comment order + **unmarked notional passives** (`问题解决了`) over `被`; drop light verbs (`进行优化`→`优化`), uncounted `一个`, `值得注意的是`, `总而言之`, `不仅仅是X，更是Y`, long `的` chains.
12. **JA (*文化庁* 2022, JTF v4.0 2026):** lock **ONE** register per surface: `だ・である` (specs/reports) vs `です・ます` (UI/help) vs *keigo* (support). Write auxiliary/functional words in hiragana (`こと`/`もの`/`とき`/`できる`); treat "30% kanji" only as a rough diagnostic, not law! No halfwidth katakana. Kill `あなた/彼`, `〜することができます` (→`〜できます`), `〜することは重要です`, `〜によって` passive, `単なるXではなくYである`, `！` spam.
13. **KO (NIKL):** lock **ONE** speech level (`합쇼체` formal UI / `해요체` conversational / `해라체` reports; never mix!). Space bound nouns (`것`/`수`). Kill double passive `~되어지다` (→`~되다`/active), `당신`, `~하는 것이 중요합니다`, excessive `~적`/`~들`, `~을 가지고 있다`, `단순히 X가 아니라 Y입니다`, `-드리다` spam. *(Nuance: NIKL accepts literal `~을 통해` — flag overuse only.)*
14. **AR (MSA + RTL):** `<html lang="ar" dir="rtl">` + `<bdi>` around Latin/URLs/codes. **Verb-initial `جملة فعلية`** for actions/events, nominal for definitions; *iḍāfa* over `لِـ`/`مِن` chains. Match regional numerals via `Intl.NumberFormat('ar-EG'` vs `'ar-MA')` — never mix `0–9` & `٠–٩` on one screen. Kill `من الجدير بالذكر`, `في عالمنا اليوم`, `ليس مجرد X، بل Y`, `يلعب دوراً محورياً`, `من قِبَل` agentive passive, `قام بـ + مصدر`; prefer internal passive (`أُنجز المشروع`) or active over `تم + مصدر` *(never `تم أُنجز`!)*.
15. **HI (Devanagari):** preserve ZWJ (`U+200D` half-form) vs ZWNJ (`U+200C` visible *virama*). **`आप` + `-एँ` polite imperative** (`सेव करें`, `हटाएँ`) for ALL UI (`तुम`/`तू` banned!). Use everyday Devanagari (`कंप्यूटर`, `फ़ाइल`, `UPI`), **never Romanized Hinglish** in formal/UI/a11y copy (breaks TTS!). Lock `।` vs `.` (never mix, never ASCII `|`, none on buttons). Kill `यह ध्यान रखना महत्वपूर्ण है`, `न केवल X, बल्कि Y`, stiff `द्वारा` passives.
16. **ID (EYD V, 2022):** **`Anda` ALWAYS capitalized**! Attach passive `di-` (`ditulis`), separate locative `di` (`di rumah`). **Keep natural `di-`/proclitic passive** (topic-first idiom — don't force English active!). Never `adalah` + adjective (`bukan` negates nominals). Modifier order = DM (`desain modern`). Kill `sangat penting untuk dicatat`, `bukan sekadar X melainkan Y`, `di mana`/`yang mana` relative-clause calques, `lanskap digital`.
17. **TR (TDK):** **Turkish `I` trap:** `i↔İ`, `ı↔I`! Use locale-independent casing for keys/IDs (`Locale.ROOT`), `toLocaleUpperCase('tr-TR')` for display (guard brand `iOS` so it doesn't become `İOS`!). Proper-noun apostrophes (`İstanbul’da`) — **NO apostrophe** on **institutions** (`Türk Dil Kurumundan`) or **derivational/plural suffixes** (`Türkçenin`, `Ankaralı`, `Türklerin`)! Pro-drop `ben/sen/o`; kill `-(X)yor olacak`, `sadece X değil, aynı zamanda Y`, `dikkat çekmek önemlidir`.
18. **VI:** lock kinship pronouns (`chúng tôi` **exclusive** for company — never `chúng ta`!), **Adj after Noun** (`thiết kế hiện đại`), pick *kiểu cũ* (`hòa/thủy`) OR *kiểu mới* (`hoà/thuỷ`) consistently (never mix!), normalize **Unicode NFC**. Kill `không chỉ X mà còn Y`, extra `một` indefinites, excess `bị/được`.
19. **TH (W3C TLREQ):** clause spaces only (dictionary-boundary wraps, `ๆ` never starts a line!), **no trailing `.`** on sentences/headings, omit `ครับ/ค่ะ` on clean web/SaaS copy, pick `0–9` vs `๐–๙` consistently. Kill `ไม่ใช่แค่ X แต่ยัง Y`, `สิ่งสำคัญที่ควรทราบ`.

---

## 5. Deterministic Locale-Scoped Checks

- Require explicit BCP-47 region tag on `<html>` where variants diverge; enforce **Unicode NFC** (catches decomposed `vi`/`ko`).
- **Script/CSS:** fail `letter-spacing > 0`, `italic`, or `uppercase` on `ar`/`hi`/`th`; require `text-autospace: normal` on `zh*`/`ja`; grep zero-arg `.toLocaleUpperCase()`/`.toLocaleLowerCase()` and `'İ'.toLowerCase()` (`i\u0307`) in code!
- **Typography & mixing:** `de-CH` forbids `ß`; `fr-FR` checks `U+00A0` inside `«»` & `U+202F` before `;!?`; `es` checks `¿`/`¡` pairs & outer `. ,`; `ru`/`uk` check Latin-in-Cyrillic homoglyphs & `ё` consistency (**NO** RU em-dash cap!); `uk` flags `проект`/`діючий`; `hi` flags mixed `।`/`.` & ASCII `|`; `vi` flags mixed *cũ*/*mới* tone placement; `id` flags `\banda\b` & detached `di tulis`; `th` flags trailing `.` & `\nๆ`; `ja`/`ko` flag mixed register endings & halfwidth katakana; `ar` flags ASCII `,;?` and mixed `0–9`/`٠–٩`.
- **Cross-dialect collision & clusters:** fail mixing `pt-PT`+`pt-BR`, `en-US`+`en-GB`, `es-ES` `vosotros`+`es-419`. Warn on **≥2 distinct calque families / 500w** — never solo blocking error.
