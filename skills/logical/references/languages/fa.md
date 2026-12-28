# Persian (`fa`) — Iran, Afghanistan (Dari), Tajikistan

## Scope

This card covers contemporary Persian-language writing across three national norms:

- **Iranian Persian (`fa-IR`)** — Perso-Arabic script, right-to-left. The Academy of Persian Language and Literature (*فرهنگستان زبان و ادب فارسی*) is the main orthographic reference.
- **Afghan Persian / Dari (`fa-AF`, sometimes `prs`)** — Perso-Arabic script, right-to-left. Afghan vocabulary and spelling vary by publication; the 1363 SH (1984) *روش املای زبان دری* is a historical standard, but contemporary practice is less uniform and often mixes Iranian conventions.
- **Tajik (`tg`, `tg-TJ`)** — modified Cyrillic, left-to-right, official in Tajikistan. Its 35-letter alphabet includes **Ғ ғ, Ӣ ӣ, Қ қ, Ӯ ӯ, Ҳ ҳ, Ҷ ҷ**; the 1998 reform dropped **ц, щ, ь, ы**. Tajik spelling, grammar, and vocabulary are not interchangeable with Iranian Persian.

`fa` alone is ambiguous when regional conventions matter. Use a full locale and the correct direction on markup (`<html lang="fa-IR" dir="rtl">`, `<html lang="fa-AF" dir="rtl">`, `<html lang="tg">`). Do not “convert” Iranian Persian to Tajik by replacing the script character-for-character.

## Rules

1. **Lock locale, script, direction, and register before writing.** Choose one variant per surface; do not mix Iranian, Dari, and Tajik forms unless quoting or contrasting them. Use `<bdi>` or `dir="ltr"` for Latin brand names, URLs, email addresses, and code embedded in Persian script. Never apply positive `letter-spacing`, faux italic, or uppercase transforms to Persian script: positive tracking breaks cursive joining.

2. **Use the zero-width non-joiner (ZWNJ, `U+200C`) for word-internal joins in Iranian Persian.** Write `می‌نویسیم`, `نمی‌توانیم`, `کتاب‌ها`, `گزارش‌گیری`, `به‌ویژه`, `بیشتر`, not `می نویسیم`, `مینویسیم`, or `کتاب ها`. The half-space is standard for prefixes such as `می/نمی`, plural `ها`, comparative `تر/ترین`, many suffixes, and many compounds. Do not scatter ZWNJ everywhere: keep lexicalized compounds such as `همچنین` and `بنابراین` joined, and check a spelling dictionary for borderline cases. Dari practice differs: some Afghan standards join `ها` and retain the `ه` in forms such as `زنده‌گی` where Iranian spelling writes `زندگی`.

3. **Use Persian letters and Persian punctuation consistently.** Write Persian `ی` (`U+06CC`) and `ک` (`U+06A9`), not Arabic `ي` (`U+064A`) and `ك` (`U+0643`). In running Persian prose use `،` `؛` `؟` and `«…»` rather than ASCII `,` `;` `?` and straight quotes; leave ASCII punctuation inside code, URLs, and literal identifiers. Pick one visible numeral system, normally Persian digits `۰–۹` for Iranian Persian, and do not mix digit sets in one screen. Use tashdid, hamzeh, and diacritics selectively where standard orthography requires them or where ambiguity is real.

4. **Default to formal `شما` for product and help text; keep informal `تو` separate.** Natural formal imperatives are `ذخیره کنید`, `وارد شوید`, `فرم را پر کنید`, not the colloquial `ذخیره کن`, `وارد شو`, `فرم رو پر کن`. If the voice is explicitly informal or social, use `تو` + `کن` consistently; never alternate `شما کنید` and `تو کن` on the same screen. `لطفاً` is fine once, but repeating it in every instruction or button makes copy sound translated and over-eager.

5. **Prefer direct verbs to stacked nominalizations and calqued rhetoric.** Tighten `مورد بررسی قرار دادیم` → `بررسی کردیم`, `اتخاذ تصمیم نمودیم` → `تصمیم گرفتیم`, and `نسبت به تکمیل فرم اقدام نمایید` → `فرم را پر کنید`. Watch for clusters of translationese: `در دنیای امروز`, `نقش کلیدی ایفا می‌کند`, `نه تنها … بلکه …`, `شایان ذکر است`, `در پایان`. This is a density rule, not a ban on every use of `لطفاً`, `نه تنها`, or Arabic-origin vocabulary; one ordinary phrase is not an AI tell.

6. **Localize vocabulary and conventions instead of “correcting” regional Persian.** For Dari, Afghan terms such as `پوهنتون` (university), `معلومات` (information), `موتر` (car), and `کمپیوتر` (computer) often fit better than Iranian defaults. For Tajik, write Cyrillic and keep Tajik forms such as `донишгоҳ`, `маълумот`, and `мошин`; preserve `ӣ`, `ӯ`, `ҳ`, `ҷ`, `қ`, `ғ`, and joined izofat `-и`. Established Russian and Uzbek loans in Tajik are not automatically errors, and Iranian coinages should not be imposed on Tajik copy.

## Native before → after examples

These are original illustrative edits, not sourced quotations. The “before” versions are deliberately bureaucratic, unlocalized, or typographically inconsistent.

### 1. Iranian Persian: trim the bureaucratic frame and use a direct verb

- **Before (`fa-IR`):** `لطفاً جهت انجام بررسی‌های لازم، نسبت به تکمیل فرم زیر اقدام نمایید.`
- **After (`fa-IR`):** `لطفاً فرم زیر را پر کنید تا درخواستتان را بررسی کنیم.`
- **Why:** The first sentence stacks `جهت انجام`, `نسبت به`, `تکمیل`, and `اقدام نمایید`. The revision keeps the same polite request and purpose, but states who does what with ordinary verbs.

### 2. Iranian Persian: fix letter choice, half-spaces, digits, and punctuation

- **Before (`fa-IR`, Arabic `ي/ك`, plain spaces, Latin digit):** `مي توانيم گزارش ها را تا ساعت 9 بررسي كنيم؟`
- **After (`fa-IR`):** `می‌توانیم گزارش‌ها را تا ساعت ۹ بررسی کنیم؟`
- **Why:** Restores Persian `ی/ک`, joins `می‌توانیم` and `گزارش‌ها` with `U+200C`, uses Persian `۹`, and keeps the Persian question mark. The exact code points matter: visually similar Arabic letters and ordinary spaces are common copy-paste defects.

### 3. Dari: localize an Iranian-default sentence without changing its meaning

- **Before (`fa-IR` default):** `لطفاً اطلاعات خود را در سامانهٔ دانشگاه ثبت کنید.`
- **After (`fa-AF`):** `لطفاً معلومات خود را در سیستم پوهنتون ثبت کنید.`
- **Why:** This is localization, not grammar correction. `اطلاعات`, `سامانه`, and `دانشگاه` are understandable in Afghanistan, but `معلومات`, `سیستم`, and `پوهنتون` read as local Dari. Keep the Afghan sentence in Perso-Arabic script; a Tajik version would be composed separately in Cyrillic, not transliterated from this line.

## Verified links

- **Academy of Persian Language and Literature, *Name-ye Farhangestan*:** “نگاهی به نیم‌فاصله از دریچهٔ دستور زبان و نگارش” — <https://nf.apll.ir/article_196773.html>. Verified for ZWNJ terminology, its distribution across word classes, and its connection to *دستور خط فارسی*. It is an Academy journal article, not the full official standard.
- ***Signal and Data Processing* (RCISP), “جدول راهنمای دستور خط زبان فارسی”:** <https://jsdp.rcisp.ac.ir/find-1.124.23.fa.html>. Verified as a secondary summary that explicitly prioritizes the Academy’s *دستور خط فارسی*. Useful for half-space, plural, punctuation, and compound spellings; editorial choices in a summary are not automatically binding norms.
- **BBC Persian, “یگانه‌گی روش املای زبان فارسی دری در افغانستان یک نیاز جدّی‌ست”:** <https://www.bbc.com/persian/arts-55920740>. Verified for Afghan Dari spelling history (including the 1363 SH / 1984 booklet), differences from Iranian practice, and the lack of a uniformly followed current standard. This is journalism, not a normative style guide.
- **Encyclopaedia Iranica, “TAJIK ii. TAJIK PERSIAN”:** <https://www.iranicaonline.org/articles/tajik-ii-tajiki-persian/>. Verified for Tajik’s modified Cyrillic alphabet, the 1998 reform, joined izofat/clitics, and regional and dialect variation. It is a scholarly overview, not a Tajik orthography manual.

## Caveats

- **Standards are not interchangeable.** Iranian Academy rules do not govern Dari or Tajik. Afghan practice is mixed and has shifted over time; Tajikistan has its own Cyrillic standard. For legal, governmental, educational, medical, or branded copy, follow the target institution’s style guide and a named native editor over this card.
- **Allow legitimate variation.** ZWNJ placement in borderline compounds, alternative accepted spellings, and optional diacritics are not automatic errors. Regional usage also varies by city, community, and diaspora; a diaspora text may legitimately mix conventions.
- **Do not over-correct.** Empty bureaucratic phrasing is a density problem, not a ban on `لطفاً`, `نسبت به`, or Arabic-origin vocabulary. Russian and Uzbek loans in Tajik are part of its standard history, not proof of “bad Persian.” Localize dates, currencies, and examples rather than assuming Iranian defaults.
- **Sources have limits.** The Afghan material here is historical and journalistic, and the Iranian orthography guide is a secondary summary. The links were fetched and checked in December 2026; verify current official publications before citing a rule as law.
