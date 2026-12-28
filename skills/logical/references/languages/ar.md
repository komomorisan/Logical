# Arabic (`ar`) — natural prose, register, numerals and RTL

## Scope

Modern edited Arabic for pan-Arab and institutional copy, UI/help text, and editorial web content, with contemporary MSA (الفصحى المعاصرة) as the baseline. Covers MSA versus regional usage, native idiom, number grammar, punctuation, and RTL/mixed-direction typography. Does not cover classical rhetoric, dialect-only creative copy as a norm, or Qur'anic/religious orthography. No single pan-Arab authority governs every choice; treat the rules below as defaults to apply consistently and document house style.

## Rules

1. **Default to contemporary MSA; use dialect only for a specific market and voice.** In pan-Arab, official, or informational copy, write light modern MSA: «سجّل الآن»، «اطّلع على أحدث العروض». Dialect markers such as «الحين» (Gulf), «دلوقتي» (Egyptian), «هلّق» (Levantine), or «هسه» (Iraqi) are valid in market-specific or conversational copy, but do not sprinkle them into neutral copy or mix them with MSA in the same text. Avoid both archaic style and English-shaped formalese.

2. **Prefer direct Arabic verbs and established collocations.** Replace «تم / قام بـ + مصدر» chains with finite verbs: «تم عقد الاجتماع» → «عُقد الاجتماع»; «قامت اللجنة بإعداد التقرير» → «أعدّت اللجنة التقرير». Use native collocations such as «عقد اجتماعًا»، «اتخذ قرارًا»، «أصدر تقريرًا»، «أقرّ الخطة»، «وقّع مذكرة تفاهم». Trim stacked «بشكل/بصورة + مصدر»: «بشكل نهائي» → «نهائيًا».

3. **Choose one numeral system per artifact and observe number grammar.** Eastern Arabic-Indic glyphs (`٠١٢٣٤٥٦٧٨٩`) are standard in much Mashriq publishing; Western digits (`0123456789`) in much of the Maghreb and digital UI. Pick one per document/field, do not mix them, and name the glyph set explicitly: «الأرقام العربية» and «الأرقام الهندية» are used inconsistently. Keep phone numbers, IBAN, URLs, codes, and version numbers in Latin digits. Match separators to the system and house style — Arabic decimal/thousands separators `٫` (U+066B) and `٬` (U+066C) with Eastern digits, and test font support. Watch agreement: «خمسة تقارير» (3–10 polarity), «خمسة عشر تقريرًا» (11–99 takes singular accusative). For spelled numbers, the KSAA language adviser prefers «ثمانمئة» over «ثمان مائة».

4. **Use Arabic punctuation and set RTL direction explicitly.** In Arabic prose use `،` (U+060C), `؛` (U+061B), `؟` (U+061F), `٪` (U+066A), and consistent quotation marks («…» or “…”); do not leave ASCII `, ; ?` inside Arabic sentences, and attach marks to the preceding word with no space before. Use `؛` with intent: Cairo’s Arabic Language Academy cites two uses — between two long sentences, or where the second sentence gives the cause of the first («سهرت الليل كله؛ لأنجز بعض الأعمال»). Set `dir="rtl" lang="ar"` on Arabic containers; isolate inline Latin names, URLs, and codes with `<bdi>` or `dir="ltr"` (plain text: U+2066 LRI … U+2069 PDI). Do not manually reverse brackets or numbers, and do not rely on `dir="auto"` for full Arabic pages.

5. **Avoid Latin-first typography on Arabic script.** Never apply positive `letter-spacing`, synthetic italics/oblique, or uppercase transforms to Arabic: tracking breaks cursive joins. Avoid heavy tatweel in UI and headings, and avoid forced full justification in short or interface copy. Use `text-align: start` in RTL containers, choose fonts with full Arabic coverage, and test mixed Arabic–Latin strings, digits, punctuation, and diacritics in the actual renderer.

6. **Localize terms, currencies, and dates at market level.** Use neutral labels in cross-border copy — «هاتف محمول»، «سيارة أجرة»، «ريال سعودي» — and use local synonyms only for a specific market or quotation. Write month names instead of ambiguous all-numeric dates, adapting the month name to market (`أبريل/إبريل` or `نيسان`), and use ISO codes (`SAR`, `EGP`, `AED`) in tables.

## Original before → after examples

These three rewrites are authored for this reference, not quotations. Each preserves the original facts, offer, action, and figure.

### 1. Gulf marketing — register

- **Before:** «تبي تشوف أحدث العروض؟ سجّل الحين ولا تفوّتك الفرصة!»
- **After:** «تريد الاطلاع على أحدث العروض؟ سجّل الآن قبل فوات الفرصة!»
- **What changed:** Gulf forms «تبي»، «الحين»، «تفوّتك» give way to neutral MSA «تريد الاطلاع»، «الآن»، «قبل فوات الفرصة»; the offer, registration action, and deadline remain the same.

### 2. Administrative update — idiom and verb style

- **Before:** «تم عقد الاجتماع من أجل مناقشة خطة العمل الجديدة، وتمت الموافقة عليها بشكل نهائي.»
- **After:** «عُقد الاجتماع لمناقشة خطة العمل الجديدة، وأُقرّت الخطة نهائيًا.»
- **What changed:** «تم عقد» → «عُقد»; «تمت الموافقة عليها بشكل نهائي» → «أُقرّت الخطة نهائيًا»; the meeting, its topic, and the final approval are unchanged.

### 3. Product note — numerals, date, bidi and punctuation

- **Before:**
  ```html
  <p dir="ltr">أطلقنا النسخة التجريبية (Beta) في 3 أبريل 2026; ويمكنكم تجربتها الآن.</p>
  ```
- **After:**
  ```html
  <p dir="rtl" lang="ar">أطلقنا النسخة التجريبية <bdi dir="ltr">Beta</bdi> في ٣ أبريل ٢٠٢٦. يمكنكم تجربتها الآن.</p>
  ```
- **What changed:** the paragraph is explicitly RTL; the Latin label `Beta` is isolated with `<bdi>`; Western digits become Eastern Arabic-Indic digits consistent with Mashriq copy; ASCII `;` is replaced by a full stop where no causal semicolon link is needed. The product, launch, date (3 April 2026), and availability are unchanged.

## Verified sources and caveats

1. [مجمع اللغة العربية بالقاهرة — الفاصلة المنقوطة (؛)](https://arabicacademy.gov.eg/ar/items/%D8%A7%D9%84%D9%81%D8%A7%D8%B5%D9%84%D8%A9_%D8%A7%D9%84%D9%85%D9%86%D9%82%D9%88%D8%B7%D8%A9_%D8%9B) — full answer fetched; lists the two semicolon uses with examples.
2. [المستشار اللغوي، مجمع الملك سلمان العالمي للغة العربية — الكتابة الصحيحة للأرقام](https://almustashar.ksaa.gov.sa/bank/74) — page fetched; prefers «ثمانمئة» to «ثمان مائة».
3. [دليل الكتابة الإدارية — مكتبة مجمع الملك سلمان العالمي للغة العربية (2026)](https://library.ksaa.gov.sa/index/book/494) — catalog page fetched; official guide to functional administrative writing. Only catalog metadata and description were extracted, not its internal rules.
4. [W3C — Arabic & Persian Layout Requirements](https://www.w3.org/TR/alreq/) — live technical reference for Arabic-script layout and bidirectional text. The page was confirmed live, but its body was not extracted during the capped research pass; treat it as a pointer for typography verification.

**Caveats:** Arabic style authorities and national guides differ, so no rule here is a pan-Arab statute; pick one house style and keep it consistent. Numeral choice is regional/editorial convention, not correctness — Western digits are not “non-Arabic,” and consistency matters more than which system you choose. The semicolon guidance above reflects one Academy answer; edited prose varies. Bidi output depends on the renderer, so explicit direction plus isolation is more robust than manual directional marks.
