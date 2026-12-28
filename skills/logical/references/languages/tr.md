# Turkish (`tr`): register, idiom, orthography and typography

**Scope:** Modern standard Türkiye Turkish (`tr-TR`) for product/UI copy, help and public guidance, institutional correspondence and reports. Covers address register, idiom and translation calques, and TDK-based orthography and typography. Excludes regional dialects, Ottoman or historical Turkish, literary/poetic usage and specialist legal/medical terminology; it is not a full grammar. Examples are original; verified sources are listed at the end.

## Rules

1. **Default to polite `siz` and a plain, verbal style.** Address the reader as `siz`; use standard second-person plural imperatives such as `yapın`, `seçin`, `girin` rather than `sen` or the old-fashioned `yapınız` [4]. Keep the tone clear, friendly and concise: cut bureaucratic nominalizations (`katılım göstermeniz` → `katılmanız`; `önem arz etmektedir` → `önemli`) and empty framing. Avoid slang, overused colloquialisms, unnecessary passive voice, and repeating pronouns when the verb already marks the person [4]. Use `sen` only for a documented casual/community brand voice, and never mix `siz` and `sen` in one text.

2. **Use sentence case and protect Turkish `i/İ` and `ı/I`.** Default to sentence case: capitalize only the first word of a sentence and proper nouns, product names or UI labels in mid-sentence [4]. Do not import English Title Case. Preserve Turkish dotted/dotless i under any uppercase transform: `i → İ` (`İstanbul`, `İngilizce`) and `ı → I` (`Işık`, `Iğdır`); never let an ASCII case transform turn `i` into `I` or `ı` into `İ`.

3. **Use Turkish apostrophes and quotation marks.** Separate suffixes on proper nouns, abbreviations, numbers and specific dates with the right single quotation mark/apostrophe `’`: `Ankara’ya`, `Atatürk’ün`, `TBMM’nin`, `1985’te`, `17 Aralık’a` [1]. Do not use an apostrophe for ordinary case or possessive suffixes or for the conjunction `da/de`. Enclose direct quotations and titles or chapter headings inside a sentence in curly double quotes `“…”`; use `‘…’` only for a quotation nested inside another [1]. Replace ASCII `'` and `"` in edited prose.

4. **Localize dashes, ampersands and spacing.** Do not transfer English parenthetical em dashes into Turkish: Microsoft's Turkish style replaces long dashes with a comma, colon or parentheses [4]. Replace `&` with `ve` and remove double spaces [4]. TDK uses the long dash `—` for dialogue lines and the short dash `–` (unspaced) for parenthetical insertions [1], so the two guides differ on parenthetical dashes: choose one house rule and apply it consistently without automatically mapping English `—`.

5. **Format numbers, percentages and ordinals to TDK.** Use a decimal comma and a dot between thousands groups: `15,2`; `4.567`; `1.250.000` [2]. Write `%25` and `‰50` with no space [2]. Use digits for times, money, measurements and statistics, and avoid starting a sentence with a digit [2]. When a number takes a suffix, use `’` and do not add a period: `2025’te`, `8’inci`, `17.30’da`; an ordinal may be written `8.` or `8’inci`, but not `8.’inci` [1][2].

6. **Write idioms separately and replace calques with established Turkish.** Keep multiword idioms separate, not fused or hyphenated: `akıntıya kürek çekmek`, `çam devirmek`, `göz atmak`, `kulak vermek`, `çantada keklik` [3]. Prefer established Turkish collocations to literal source calques: `aksiyon almak` → `harekete geçmek`. Do not invent idioms or swap a source colloquialism for a Turkish idiom unless it fits naturally; when a colloquialism is essential, translate its intended meaning [4]. In formal or technical prose, prefer the plain collocation to decorative idiom.

## Native before → after examples

### 1. Formal email — plain register, address, dates and apostrophes

Before:
```text
Değerli Başvuru Sahibi,
14 Ocak 2027 tarihinde saat 10.30'da yapılacak toplantıya katılım göstermeniz bizim için çok önem arz etmektedir. Başvuru belgelerinizi en geç 11 Ocak 2027'ye kadar sisteme yüklemeniz gerekmektedir.
```

After:
```text
Sayın Başvuru Sahibi,
14 Ocak 2027 saat 10.30’da yapılacak toplantıya katılmanız bizim için çok önemli. Başvuru belgelerinizi en geç 11 Ocak 2027’ye kadar sisteme yüklemeniz gerekiyor.
```

Why: `Değerli` → `Sayın` suits formal correspondence; `katılım göstermeniz` and `önem arz etmektedir` become the plain `katılmanız` and `önemli`; `gerekmektedir` becomes `gerekiyor`; ASCII apostrophes become `’` (`10.30’da`, `2027’ye`). Facts preserved: the recipient is the applicant; the meeting is on 14 January 2027 at 10:30; application documents must be uploaded to the system by 11 January 2027.

### 2. Product guidance — calque and unlocalized quotes

Before:
```text
Sistemde yavaşlama yaşarsanız acil aksiyon almanız lazım. Sorunu kısa sürede çözmek için "Ayarlar > Ağ" bölümüne gidin ve bağlantıyı yeniden başlatın.
```

After:
```text
Sistemde yavaşlama olursa hemen harekete geçmeniz gerekiyor. Sorunu kısa sürede çözmek için “Ayarlar > Ağ” bölümüne gidin ve bağlantıyı yeniden başlatın.
```

Why: `yavaşlama yaşarsanız` becomes the natural conditional `yavaşlama olursa`; the English-shaped light-verb calque `acil aksiyon almanız lazım` becomes `hemen harekete geçmeniz gerekiyor`; ASCII quotes become Turkish `“…”`; and the polite `siz` imperative `gidin` stays consistent. Facts preserved: if the system slows down, the reader should act immediately; the fix path is Settings > Network, then restart the connection.

### 3. Business update — numbers, percentages and quotation punctuation

Before:
```text
2025'te satışlar % 25 artarken, toplam ciro 1.250.000 TL'ye ulaştı. Şirket sözcüsü "Hedefimiz 2026'da % 30 büyüme" dedi.
```

After:
```text
2025’te satışlar %25 artarken, toplam ciro 1.250.000 TL’ye ulaştı. Şirket sözcüsü “Hedefimiz 2026’da %30 büyüme.” dedi.
```

Why: Uses `’` for suffixes on numbers and `TL`; removes the space after `%`; replaces ASCII quotes with `“…”`; and puts the sentence-final period inside the quotation. Facts preserved: sales rose 25% in 2025; total revenue reached 1,250,000 TL; the spokesperson said the target is 30% growth in 2026.

## Verified sources

All links were fetched via Keenable on 2026-12-28.

1. [Türk Dil Kurumu, *Noktalama İşaretleri (Açıklamalar)*](https://tdk.gov.tr/icerik/yazim-kurallari/noktalama-isaretleri-aciklamalar/) — apostrophe/kesme işareti, quotation marks, dashes, decimal commas and thousands grouping.
2. [Türk Dil Kurumu, *Sayıların Yazılışı*](https://tdk.gov.tr/icerik/yazim-kurallari/sayilarin-yazilisi/) — digits vs. words, decimals, thousands, percentage/permille spacing, suffixes on numbers and ordinals.
3. [Türk Dil Kurumu, *Deyimlerin Yazılışı*](https://tdk.gov.tr/icerik/yazim-kurallari/deyimlerin-yazilisi) — idioms are written separately, with examples.
4. [Microsoft, *Turkish Localization Style Guide*](https://learn.microsoft.com/en-us/globalization/localization/ministyleguides/mini-style-guide-turkish) — `siz`/imperative, sentence case, punctuation localization, tone and colloquialism guidance.

## Caveats

- Microsoft's guide is a technology-localization house style, not a universal grammar of Turkish. `siz`, `yapın` and sentence case are its defaults; `sen` may be intentional in a casual or community brand voice, but define that exception in the voice guide and apply it consistently. Its reduced use of “please”/“sorry” is especially support-copy-specific.
- The fetched TDK pages are dated 2019 and contain minor typos; use the current TDK *Yazım Kılavuzu* and *Güncel Türkçe Sözlük* for new words, disputed spellings or updates. TDK is the orthography authority, but not every style choice above comes from TDK.
- The sources differ on parenthetical dashes: TDK allows the short dash `–` around inserted expressions and assigns `—` to dialogue, while Microsoft says long dashes are not separators. Choose a house rule; do not mechanically transfer English `—`.
- Turkish dotted/dotless i casing (`i → İ`, `ı → I`) is standard Turkish alphabet practice; the fetched Microsoft mini-guide only covers sentence case and does not document case-transform implementation.
- Calque and register judgments are usage/style advice, not always grammatical errors: `aksiyon almak` is common in business Turkish, but `harekete geçmek` is more idiomatic. Currency-symbol placement, broader date-layout conventions and regional idiom preferences were not independently checked; verify them against house style or the current TDK guide.
