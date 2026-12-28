# Japanese (`ja-JP`) — Natural Writing, Register & Typography

## Scope

Applies to modern standard Japanese (`ja-JP`) for public-facing and business/institutional prose: service pages, notices, instructions, website body copy, and UI text. Covers register, person reference and pronouns, sentence design, punctuation and spacing, numerals, kana, and symbol variation. Does not cover literary dialogue, dialect, legal drafting, academic notation, or specialist conventions where publishers often differ.

## Rules

1. **Fix the register by document and layer.** Unify 敬体（です・ます）or 常体（である・だ）within the same document; JTA requires sentences to be consistent in one register [3]. ISCT uses です・ます for body text and である調 or 体言止め for headings [2]. For reader-facing web copy, です・ます is a safe default; headings may deliberately use noun-final phrases. Use 尊敬語 for the reader or another party, 謙譲語 for your own side, and avoid stacking honorifics. Reserve 「させていただきます」 for clear permission or benefit contexts; otherwise 「いたします」 is usually cleaner [1].

2. **Prefer role or context over pronouns.** In public prose, use 申請者, ご利用の方, 当社, etc., and omit the person when already clear. 文化庁『敬語の指針』 notes that 「あなた」 is difficult to use toward superiors and can sound cold when the person’s name is known [1]. Generic or repeated 「あなた」 is a translationese smell. For self-reference, 「わたし」 fits ordinary formal contexts and 「私（わたくし）」 fits highly formal public contexts [1].

3. **Keep actors clear and respect honorific perspective.** Japanese naturally omits subjects, so omit only when the actor is unambiguous; name the actor at responsibility handoffs. Do not use 尊敬語 for your own in-group, e.g. ×「父は来週海外へいらっしゃいます」. When an action is directed toward the reader or a third party, use 謙譲語 appropriately [1].

4. **Write one main point per sentence.** Split long chained sentences at 「。」 instead of piling up clauses with 「、」. JTA notes that short sentences separated by 句点 are often clearer than adding more 読点 [3]. Cut nominalizations and padding: 「〜することにより」 → 「〜すると」, 「お問い合わせいただくことをお勧めいたします」 → 「お問い合わせください」.

5. **Standardize Japanese punctuation, brackets, and spacing.** Use 「、」「。」 for Japanese prose, not full-width 「，」「．」 or half-width 「,」「.」 [3]. Use full-width Japanese brackets and symbols such as 「」 （） ・ ： ／ in Japanese text; keep digits, Latin text, URLs, and their internal punctuation half-width [2]. Do not use full-width spaces (`U+3000`) for spacing; where spacing is needed, use `U+0020` [3]. ISCT also omits final 「。」 in headings, labels, and word-only list items [2].

6. **Standardize numerals, kana, and symbol shapes.** Use Arabic numerals for quantities and order, and kanji numerals for idioms (e.g. 1月, 100円; 一般) [2][3]. Follow 「現代仮名遣い」and「送り仮名の付け方」; normalize auxiliary kana according to house style, e.g. 「下さい」→「ください」, 「お願い致します」→「お願いいたします」 [3]. Avoid half-width katakana and circled numbers; use (1)(2)(3) instead [2][3]. Unify tilde, dash, and interpunct choices document-wide: ISCT uses 「～」 for ranges, 「—」 for subtitle dashes, and 「・」 between katakana name elements [2].

## Original native before → after examples

### 1. Register, pronouns, and honorific padding

**Before**

> あなたが本サービスを利用される場合、あなたはまず利用規約に同意していただく必要があります。私たちはあなたの個人情報を適切に管理させていただきます。

**After**

> 本サービスをご利用の際は、利用規約への同意が必要です。当社では、お預かりした個人情報を適切に管理いたします。

Removes repeated 「あなた」「私たち」, replaces 「させていただきます」 with 「いたします」, and keeps です・ます register consistent. Facts preserved: using the service requires agreement to the terms, and the company appropriately manages the personal information it receives.

### 2. Long sentence and padding

**Before**

> 本手続については、申請者が窓口において所定の申請書に必要事項を記入した上で、本人確認書類を提示することにより申請することができますので、ご不明な点がある場合には、事前に当窓口までお問い合わせいただくことをお勧めいたします。

**After**

> 本手続は、窓口で申請書に必要事項を記入し、本人確認書類を提示すれば申請できます。ご不明な点は、事前に当窓口へお問い合わせください。

Splits into two sentences, drops redundant 「申請者が」 and nominalized 「ことにより」, and replaces 「お勧めいたします」 with a direct request. Facts preserved: application is made at the counter by completing the form and presenting ID, and questions can be directed to the counter in advance.

### 3. Typography and house-style kana

**Before**

> 受付時間は9:00～17:00です(土日・祝日を除く)。詳しくは、https://example.go.jp をご覧下さい。なお、お問い合わせは0120-000-000までお願い致します。

**After**

> 受付時間は9:00～17:00です（土日・祝日を除く）。詳しくは、https://example.go.jp をご覧ください。なお、お問い合わせは0120-000-000までお願いいたします。

Changes half-width parentheses to full-width 「（）」 and normalizes 「下さい」→「ください」, 「致します」→「いたします」; keeps half-width digits, URL, and time punctuation. Facts preserved: hours are 9:00–17:00 excluding weekends and holidays, with the same URL and phone number.

## Verified sources

1. [文化庁「敬語の指針」— 平成19年（2007年）2月2日 文化審議会答申](https://www.bunka.go.jp/seisaku/bunkashingikai/kokugo/hokoku/pdf/keigo_tosin.pdf) — honorific categories, self/other perspective, and person-reference guidance.
2. [ISCT Design System「日本語ページの表記」](https://design-system.isct.ac.jp/ja/documents/writing-guidelines/basic-policy/japanese) — institutional Japanese web-writing guideline; no publication date shown.
3. [JTA「翻訳日本語表記ガイド」— 2023/1/23](https://jta-net.or.jp/pdf/jta_hyoki_guide.pdf) — register consistency, punctuation, spacing, numerals, and kana/okurigana references.

## Caveats

- These are institutional and industry guides, not one binding Japanese standard. They differ on specifics: ISCT prescribes full-width Japanese symbols and 「～」, while JTA requires consistency in 常体/敬体 and uses half-width spaces. Choose one house style; do not mix rules sentence by sentence.
- 文化庁「公用文作成の考え方」（2021） appeared in search results, but the official PDF/HTML could not be extracted through Keenable. It is not among the verified sources above; check it separately if strict public-sector 公用文 compliance is required.
- Pronoun avoidance is a default, not a prohibition: 「あなた」 can be appropriate in surveys, legal forms, or specific interpersonal contexts. Subject omission is natural Japanese, but make the actor explicit wherever ambiguity or accountability matters.
- Source freshness varies: 『敬語の指針』 is from 2007, ISCT’s page is undated, and JTA’s document is dated 2023/1/23. Verify the client’s current house style before enforcing symbol or kana choices.
- The before → after examples are original edits written for this reference, not quotations from the sources. Preserve facts, figures, names, URLs, and UI paths when adapting them.
