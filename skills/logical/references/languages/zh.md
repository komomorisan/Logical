# Chinese (zh-CN / zh-TW / zh-HK, with written Cantonese)

## Scope

Edited copy for Mainland Chinese (`zh-CN`), Taiwan Traditional Chinese (`zh-TW`), and Hong Kong Traditional Chinese (`zh-HK`): UI, product/help content, formal notices, and editorial prose. Standard Written Chinese is the default register in all three locales. Written Cantonese (`yue-Hant-HK`) is an explicit mode for Cantonese dialogue, subtitles, social copy, or requests for 廣東話/粵語; `zh-HK` locale alone does not call for Cantonese particles or colloquial syntax. Do not extend these defaults to other Chinese-speaking markets without local review.

## Rules

1. **Separate locale from language variety and register.** Default to Standard Written Chinese for `zh-CN`, `zh-TW`, and `zh-HK`. For formal Hong Kong copy, use plain 白話文; sparse 文言 may add concision or gravity, but avoid 口語、方言、空洞套語. Use written Cantonese only when the brief explicitly calls for it, and then write idiomatic Cantonese (`唔`, `係`, `喺`, `咗`, `嘅`, `啲`, `冇`, `佢`) rather than Mandarin wording dressed in Cantonese characters. [3][4]

2. **Localize terminology, not just characters.** Keep one regional term set per text. Typical choices: CN 项目 / TW 專案 / HK 項目; CN 质量 / TW 品質 / HK 質素; CN 视频 / TW、HK 影片; CN 出租车 / TW 計程車 / HK 的士; CN 土豆 / TW 馬鈴薯 / HK 薯仔. Remember that 質量 in Taiwan usually means “mass”; use 品質 for product quality. Term choices are tendencies, not absolute bans—match the audience and client glossary. [1][3]

3. **Use native idiom and collocation, not cross-region calques.** Paraphrase region-marked colloquialisms unless the target variety uses them naturally: Mainland 靠谱 → Taiwan 可靠／妥當; HK formal 可靠／穩妥, Cantonese 穩陣. Mainland 接地氣 → Taiwan 親民／貼近民眾; HK/Cantonese 貼地. Keep four-character set phrases sparse in formal writing; do not bolt Mainland officialese or internet slang onto Taiwan/HK copy, or Cantonese colloquialisms onto Standard Written Chinese. [3][4]

4. **Match quotation and title-mark conventions to the locale.**
   - **Mainland:** outer quotes `“ ”`, inner `‘ ’`; nested book-title marks `《…〈…〉…》`; normally omit `、` between parallel quoted or book-title items (GB/T 15834-2011). [1]
   - **Taiwan:** outer quotes `「 」`, inner `『 』`; `《 》` mainly for books, `〈 〉` mainly for articles/chapters; MOE examples keep `、` between parallel quoted/title items. [2]
   - **Hong Kong:** the CSB manual acknowledges both curved and corner quotes, while its horizontal examples use `“ ”`; many HK publishers use `「」`/`『』`. Pick one system per document and stay consistent. Use `《》`/`〈〉` for titles, not quotation marks. [3]

5. **Edit register without padding or caricature.** Mainland formal copy tends toward compact modern written Chinese; Taiwan formal copy favors standard 書面語 and local collocations; HK formal copy favors plain, clean written Chinese. In Cantonese mode, use Cantonese particles, word order, and vocabulary together, not isolated particles. Avoid both literal translationese and overdone regional slang. [3][4]

6. **Preserve typography and facts through script conversion.** Keep fullwidth Chinese punctuation and paired marks; do not run naive S2T/T2S over punctuation or quotation glyphs. Watch character traps such as 里/裡, 台/臺, 着/著, 面/麵. Keep names, figures, amounts, dates, and UI paths unchanged unless the task authorizes a content change. [1][2]

## Original before → after examples

**1 — `zh-CN` · product feedback**

Before:
```
这个专案的品质很差，使用者说视频加载很慢，请尽快处理。
```
After:
```
这个项目的质量很差，用户反馈视频加载很慢，请尽快处理。
```
Why: replaces Taiwan-tinged 专案/品质/使用者 with Mainland 项目/质量/用户; 说 becomes 反馈. The complaint, cause, and request are unchanged.

**2 — `zh-TW` · product feedback**

Before:
```
這個項目質量很差，用戶反映視頻載入很慢，要求改善。
```
After:
```
這個專案的品質很差，使用者反映「影片載入很慢」，要求改善。
```
Why: 項目 → 專案, 質量 → 品質 (avoiding the “mass” sense), 用戶 → 使用者, 視頻 → 影片; adds Taiwan-style `「 」` around the reported complaint. All facts and the demand for improvement remain unchanged.

**3 — `yue-Hant-HK` · explicit Cantonese social copy**

Before:
```
這個項目質素欠佳，使用者反映影片載入緩慢，請盡快處理。
```
After:
```
呢個項目質素麻麻，用家話條片載入得好慢，快啲搞掂佢。
```
Why: Standard Written Chinese 這個/使用者/影片/請盡快處理 becomes Cantonese 呢個/用家/條片/快啲搞掂佢, with 麻麻 for “mediocre.” Use this register only when Cantonese is explicitly wanted, not for HK formal notices.

## Verified sources

1. [GB/T 15834-2011《标点符号用法》— PRC Ministry of Education (PDF)](http://www.moe.gov.cn/ewebeditor/uploadfile/2015/01/13/20150113091548267.pdf) — Mainland punctuation baseline, including quotation marks, enumeration commas, and nested book-title marks.
2. [《重訂標點符號手冊》修訂版 — Taiwan Ministry of Education (PDF)](https://language.moe.gov.tw/001/Upload/FILES/SITE_CONTENT/M0001/HAU/Revised_Handbook_of_Punctuation.pdf) — Taiwan punctuation baseline for `「」`/`『』` and `《》`/`〈〉`.
3. [《政府公文寫作手冊（第三版）總論》— Hong Kong Civil Service Bureau (PDF)](https://csb.gov.hk/tc_chi/publications_stat/publication/files/general_principles_3ed.pdf) — formal writing register, punctuation, and terminology guidance for HK official Chinese.
4. [Hong Kong Education Bureau, *Teacher’s Handbook* (PDF)](https://edb.gov.hk/attachment/tc/student-parents/ncs-students/support-to-teacher/teachers%20handbook.pdf) — native guidance on Cantonese speech versus Standard Written Chinese, including the 啲→的 and 攞→拿/取 examples.

**Caveats:** Hong Kong quotation style is not monolithic: the CSB manual acknowledges curved and corner quotes, and publishers differ, so follow the client’s house style rather than forcing Taiwan’s `「」` everywhere. GB/T’s omission of `、` between parallel quoted/title items is a “usually” rule, not absolute; Taiwan MOE and HK CSB examples often retain `、`. Official handbooks set baselines, not exhaustive house style; Taiwan publishers also vary on 甲式/乙式 book-title marks. Written Cantonese has no single fully standardized orthography; avoid mixing Mandarin calques into it, and keep it out of formal HK copy unless the brief says otherwise. The EDB handbook dates from 2009 and is older guidance, though still official.
