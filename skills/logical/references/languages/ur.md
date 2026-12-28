# Urdu (اردو) — Natural Writing Reference

## Scope

Modern standard Urdu prose for UI copy, product/help documentation, and editorial web content, using the Urdu script and primarily Pakistani conventions (Nastaliq heritage, shared with Indian Urdu). Covers register, idiom, punctuation, and digital typography. Does not cover Roman Urdu chat, classical poetry, or ceremonial/religious registers. No single living authority enforces Urdu style, so rules below are defaults to apply consistently, not statute.

## Rules

1. **Use Urdu punctuation, attached to the preceding word.** Write `۔` (U+06D4, ختمہ), `،` (U+060C, سکتہ), `؟` (U+061F), `؛` (U+061B, وقفہ), and `”…“` or `«…»` for quotations; never ASCII `. , ? ;` in Urdu prose. Put **no space before** a mark and **one space after** (`کیا حال ہے؟`, never `کیا حال ہے ؟`). Statements end in `۔`, direct questions in `؟`; do not end a خبریہ sentence with `؟` or a question with `.`

2. **Protect script, direction, and shaping.** Set `lang="ur" dir="rtl"` on the page or component and isolate embedded Latin names, URLs, code, and version strings. Use a font that shapes Urdu properly, testing that the line height does not clip Nastaliq text. Avoid synthetic italics and extra letter spacing that disrupt joining. Use Urdu characters such as `ہ` U+06C1, `ی` U+06CC, `ے` U+06D2, and `ک` U+06A9 for Urdu text; preserve the characters of quoted passages in other languages.

3. **Lock one numeral system and one script per surface.** Choose either Urdu digits (`۰۱۲۳۴۵۶۷۸۹`) or Western digits (`0–9`) and never mix them within a paragraph, list, or table. Keep code, IDs, URLs, versions, and shortcuts in LTR ASCII digits. In running prose prefer `15 فیصد` over `15%`, and keep the chosen form consistent. Do not ship Roman Urdu (`aap password enter karein`) in formal UI or docs; transliteration belongs to informal chat.

4. **Default to neutral `آپ` + `کریں` register.** For UI, help, and product copy, address the user as `آپ` with the plain imperative (`محفوظ کریں`, `دوبارہ کوشش کریں`, `لاگ ان کریں`). Avoid `تم`/`تو` and ceremonial padding (`براہِ کرم`, `تشریف لائیے`, `نوازش فرمائیں`, `عنایت فرمائیں`) except in genuine invitations or social prose. Prefer modern verbs to Persianized officialese (`کیجیے` → `کریں`, `تشریف لے جائیں` → `جائیں`, `براہِ کرم اطلاع دیں` → `بتائیں`). Naturalized English tech terms (`پاس ورڈ`, `فائل`, `لنک`, `انسٹال`, `ایپ`) are fine when written in Urdu script and inflected with Urdu verbs (`انسٹال کریں`); avoid raw English insertions and hybrid clichés such as `ٹینشن نہ لیں`, `میرا ویٹ کریں`, `بیک سائیڈ` → `پریشان نہ ہوں`, `میرا انتظار کریں`, `پیچھے`.

5. **Write Urdu syntax, not English word order.** Keep the verb at the end of the clause and unpack English noun stacks into postpositional phrases (`data privacy compliance` → `ڈیٹا کی رازداری سے متعلق قواعد`, not `ڈیٹا پرائیویسی کمپلائنس`). Do not coin word-for-word calques of English idioms: “reach out to us” is `ہم سے رابطہ کریں` / `ہمیں بتائیں`, not `ہم تک پہنچیں`. Check agreement: `عوام` is plural masculine (`عوام کہہ رہے ہیں`, not `عوام کہہ رہی ہے`), and `آپ` takes a plural verb (`آپ جا رہے ہیں`). Settled calques (`ایک صفحے پر ہونا`, `زمینی حقائق`, `سفید ہاتھی`) are acceptable; fresh ones need a native check.

6. **Judge words by Urdu usage, not source-language etymology.** Arabic and Persian loans live by Urdu grammar and meaning: `مشکور` (thankful), `تبدیلی`, `اہلیت`, and `ماتحت` are standard Urdu even where Arabic or Persian purists object; do not “correct” them back. Conversely, do not over-purify: common English loanwords and settled calques are ordinary Urdu. Choose the consistent, natural register over lexical purity.

## Original Before → After Examples

These three rewrites are authored for this reference, not quotations.

### 1. UI microcopy — register, calque, punctuation

- **Before:** `براہِ کرم اپنا پاس ورڈ انٹر کریں , اور پھر لاگ ان بٹن پر کلک کریں .`
- **After:** `اپنا پاس ورڈ درج کریں، پھر لاگ ان کریں۔`
- **What changed:** dropped redundant `براہِ کرم` and the “enter” calque `انٹر کریں` in favour of `درج کریں`; shortened the button instruction to the natural verb `لاگ ان کریں`; replaced spaced ASCII comma/period with `،` and `۔` attached to the word.

### 2. Support reply — translationese and idiom

- **Before:** `اگر آپ کے کوئی سوالات ہیں تو براہِ کرم ہم تک پہنچیں۔`
- **After:** `کوئی سوال ہو تو ہمیں بتائیں۔`
- **What changed:** `ہم تک پہنچیں` is a literal calque of “reach us”; natural Urdu says `ہمیں بتائیں` or `ہم سے رابطہ کریں`. Dropped the English “if you have any questions” frame and plural `سوالات`, plus the filler `براہِ کرم`.

### 3. News/data sentence — agreement, numerals, terminal mark

- **Before:** `عوام کہہ رہی ہے کہ 2026 میں بجلی 15% مہنگی ہو گی?`
- **After:** `عوام کہہ رہے ہیں کہ 2026 میں بجلی 15 فیصد مہنگی ہوگی۔`
- **What changed:** `عوام` takes plural masculine agreement (`کہہ رہے ہیں`); a statement ends in `۔`, not `?`; `15%` becomes the natural prose form `15 فیصد` while digits stay in one (Western) set; no space before the final mark.

## Verified Sources & Caveats

1. **W3C, *Urdu Layout Requirements*** (Group Draft Note, 19 July 2024) — <https://www.w3.org/TR/arab-ur-lreq/>. Background on Urdu direction, bidi, and layout. **Caveat:** W3C marks this note **retired** and redirects current work to *Arabic Script Resources* (<https://www.w3.org/TR/arab-lreq/>), which is script-wide rather than Urdu-specific.
2. **Rauf Parekh, “Calque and Urdu: from aik safhe par to deevaar se lagaanaa,” *Dawn*, 8 July 2024** — <https://www.dawn.com/news/1844578>. Attested Urdu calques (`ایک صفحے پر ہونا`, `زمینی حقائق`, `سفید ہاتھی`) and the distinction between accepted loan translation and bad literal translation. **Caveat:** a feature column, not a standard; it argues some calques are now natural Urdu, so do not ban calques wholesale.
3. **“Punctuation and Urdu: what, when, where and why?,” *Dawn*, 24 June 2024** — <https://www.dawn.com/news/1841609>. Reviews Dr Shams Badayuni’s *Rumooz-i-Auqaaf* and Rasheed Hasan Khan’s *Urdu Imla*; documents that Urdu punctuation evolved without one unified code. **Caveat:** historical book review, not an actionable rule list; the primary references are print books.
4. **“Urdu & the media — word usage and origins,” *Dawn*, 6 February 2011** — <https://www.dawn.com/news/604312>. Source for `عوام` as plural masculine (`عوام کہہ رہے ہیں`) and for treating naturalized Arabic/Persian loans by Urdu usage, citing Syed Sulaiman Nadvi. **Caveat:** older, opinionated column; the usage claims reflect dictionary standard, but its purist framing is dated.

**General caveats:** Pakistani and Indian Urdu differ in some vocabulary and orthographic habits; print Nastaliq and digital Naskh differ in shaping needs. Both `۰–۹` and `0–9` appear widely in Pakistani publications, so consistency matters more than which set you pick. Urdu punctuation and spelling conventions are spread across print references and publisher house styles rather than a single current online style manual; verify brand names, honorifics, and religious terminology with a native editor.
