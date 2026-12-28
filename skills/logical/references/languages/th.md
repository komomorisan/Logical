# Thai (`th`) — Natural Writing Reference

## Scope

Modern standard Thai (`th-TH`) for edited prose, UI/product/help copy, polite service chat and email, and formal Thai letters. Covers phrase spacing, spacing around marks, Thai line layout, polite particles, register, and native request formulas. Does not prescribe one regional dialect (Isan, Lanna, Southern), cover literary or archaic registers, or replace native review of royal/monastic protocol, legal drafting, and specialist terminology.

## Rules

1. **Space at phrase and clause boundaries, not between every word.** Thai spaces separate phrases rather than words [3]: use normal spaces at clear clause/sentence breaks and list items, and between title/name units where needed. Do not copy English inter-word spacing; keep spaces meaningful and consistent rather than inserting them by visual guesswork. [1][3]

2. **Set spaces around Thai marks to Royal Society rules.** Put a small space before and after `ๆ` (`เด็กเล็ก ๆ`, `วันหนึ่ง ๆ`, `หลาย ๆ ฉบับ`); a space before an opening quote/parenthesis and after its closing partner (`“ถ้อยคำ”`, `(ข้อความ)`); no space around a hyphen/dash (`ไทย–จีน`); no space before `ฯ`, with a space after it unless another mark follows (`กรุงเทพฯ-เชียงใหม่`); and one space after `,`/`;`, never before. In Thai government letters, use spaces instead of commas. [1][4]

3. **Lay out Thai text by word boundaries, without letter-spacing.** For web and print, let Thai-aware line breaking wrap at word boundaries; do not break inside words or split base characters from attached vowels and tone marks. W3C notes that Thai running text does not normally use inter-letter spacing, and that justification adjusts spaces between phrases [3]. Avoid `word-break: break-all` and manual spaces between every word; test wrapping in the target renderer. [3]

4. **Choose polite particles by speaker gender and sentence function.** Male speakers use `ครับ` for statements, acknowledgments, and questions; female speakers use `ค่ะ` for statements/acknowledgments and `คะ` for questions/requests and after `นะ` (`นะคะ`). Write `คะ`, `ค่ะ`, and `นะคะ` (not `นะค่ะ` or `ค๊ะ/ค๋ะ`), and place one particle at the end of a thought rather than after every clause. Omit chat particles in formal letters. [2][4]

5. **Raise register with established official formulas, not inflated vocabulary.** In formal letters to ordinary recipients, open with `เรียน` and close with `ขอแสดงความนับถือ`; reserve `กราบเรียน` and `ขอแสดงความนับถืออย่างยิ่ง` for the highest dignitaries. Use recognized formal equivalents when the genre requires them: `ใคร→ผู้ใด`, `ที่ไหน→ที่ใด`, `ต้องการ→มีความประสงค์`, `ช่วย→อนุเคราะห์`, `ไม่ใช่→มิใช่`, `ทำ→ดำเนินการ`, `คิดแล้วว่า→พิจารณาแล้วเห็นว่า`, and a purpose-linked closing such as `จึงเรียนมาเพื่อโปรดทราบ/พิจารณา/อนุมัติ`. [4]

6. **Use native request frames and match the channel.** For chat/service, natural softeners include `รบกวนช่วย…ให้หน่อยครับ/คะ`, `ไม่ทราบว่า…ได้ไหมครับ/คะ`, `ขออภัยในความไม่สะดวกค่ะ`, `ขอบคุณล่วงหน้าครับ/ค่ะ`, and `แจ้งให้ทราบ`; for formal requests, prefer `ขอความอนุเคราะห์…`, `ขอความกรุณา…`, and `จึงเรียนมาเพื่อ…`. Avoid stacking `นะคะ/ครับ`, pressure phrasing such as `ต้องการมากเลย`, or repeating `กรุณา` in chat, which sounds official and stiff; never put chat particles inside a formal letter. [2][4]

## Original native before → after examples

These three rewrites are original for this reference, not quotations. Names, company names, requests, and deadlines are unchanged.

### 1. Formal letter — register and native formulas

**Before**

```text
สวัสดีครับคุณสมชาย ผมเป็นตัวแทนบริษัท บัวทอง จำกัด ครับ อยากถามว่าใบอนุญาตจะออกเมื่อไหร่ครับ ช่วยตอบกลับภายในวันศุกร์นี้ด้วยครับ ขอบคุณครับ
```

**After**

```text
เรียน คุณสมชาย

ด้วยข้าพเจ้าเป็นผู้แทนของบริษัท บัวทอง จำกัด มีความประสงค์จะสอบถามกำหนดการออกใบอนุญาต จึงเรียนมาเพื่อโปรดแจ้งรายละเอียดให้ข้าพเจ้าทราบภายในวันศุกร์นี้

ขอแสดงความนับถือ
```

**Why:** Converts chat register to formal-letter register: removes `ครับ`, adds the `เรียน`/`ขอแสดงความนับถือ` frame, and replaces `อยากถาม`/`ช่วยตอบกลับ` with `มีความประสงค์จะสอบถาม`/`โปรดแจ้งรายละเอียด…ให้…ทราบ`. Facts preserved: the same company representative asks the same recipient when the permit will be issued and requests details by this Friday.

### 2. Service chat — clause spacing and particles

**Before**

```text
ได้รับเรื่องแล้วนะคะเดี๋ยวตรวจสอบให้ค่ะถ้ามีอะไรจะแจ้งอีกทีนะคะ
```

**After**

```text
ได้รับเรื่องแล้วค่ะ เดี๋ยวจะตรวจสอบให้ หากมีอะไรจะแจ้งให้ทราบอีกครั้งค่ะ
```

**Why:** Assumes a female service agent. Splits the run-on message into clauses, uses `ค่ะ` for the acknowledgment and final statement, removes redundant particles after nearly every clause, and replaces `ถ้ามี`/`แจ้งอีกที` with `หากมี`/`แจ้งให้ทราบอีกครั้ง`. Facts preserved: the request has been received, it will be checked, and if anything comes up the agent will inform the customer again.

### 3. Polite request — `ๆ` spacing and punctuation

**Before**

```text
รบกวนช่วยตรวจทานเอกสารแนบหลายๆฉบับให้หน่อยครับมีจุดไหนต้องแก้บอกผมได้เลยครับ(ขอบคุณล่วงหน้าครับ)
```

**After**

```text
รบกวนช่วยตรวจทานเอกสารแนบหลาย ๆ ฉบับให้หน่อยครับ หากมีจุดไหนต้องแก้ไข บอกผมได้เลยครับ (ขอบคุณล่วงหน้าครับ)
```

**Why:** Adds Royal Society spaces around `ๆ` (`หลาย ๆ ฉบับ`), separates clauses with spaces, adds `หาก` to mark the condition, uses `แก้ไข`, and puts a space before the opening parenthesis while keeping its contents tight. Facts preserved: the same person asks for a review of many attached documents, asks to be told of anything needing correction, and thanks the recipient in advance.

## Verified sources and caveats

1. [Office of the Royal Society — หลักเกณฑ์การเว้นวรรค](https://orst.go.th/iwfm_list.asp?i=0040002104011001/63ERK0317031) — official spacing rules for phrases, lists, `ๆ`, quotes, parentheses, `ฯ`, commas/semicolons, and dashes; draws on the 6th edition of the Royal Society punctuation and spacing guide (pp. 56–66). **Caveat:** prescriptive print-era rules; the web page is undated.
2. [Office of the Royal Society — คำลงท้ายในภาษาไทย (5 November 2013)](http://legacy.orst.go.th/?knowledges=%E0%B8%84%E0%B8%B3%E0%B8%A5%E0%B8%87%E0%B8%97%E0%B9%89%E0%B8%B2%E0%B8%A2%E0%B9%83%E0%B8%99%E0%B8%A0%E0%B8%B2%E0%B8%A9%E0%B8%B2%E0%B9%84%E0%B8%97%E0%B8%A2-%E0%B9%95-%E0%B8%9E%E0%B8%A4%E0%B8%A8%E0%B8%88) — official particle guidance: `ครับ` for male speakers; `ค่ะ` for female statements/acknowledgments; `คะ` in questions and after `นะ` (`นะคะ`). **Caveat:** hosted on the legacy site; describes standard Thai particles, not every colloquial or regional usage.
3. [W3C — Thai Layout Requirements (W3C Note, 30 June 2024)](https://www.w3.org/TR/2024/DNOTE-thai-lreq-20240630/) — Thai spaces separate phrases rather than words; running Thai does not normally use inter-letter spacing; phrase spaces are adjusted during justification. **Caveat:** informational web-layout note, not a normative orthography standard; line-breaking quality depends on the renderer.
4. [Thai Department of Agriculture — คู่มือการเขียนหนังสือราชการ (PDF, 2024)](https://doa.go.th/nitikan/wp-content/uploads/2024/10/%E0%B8%84%E0%B8%B9%E0%B9%88%E0%B8%A1%E0%B8%B7%E0%B8%AD%E0%B8%81%E0%B8%B2%E0%B8%A3%E0%B9%80%E0%B8%82%E0%B8%B5%E0%B8%A2%E0%B8%99%E0%B8%AB%E0%B8%99%E0%B8%B1%E0%B8%87%E0%B8%AA%E0%B8%B7%E0%B8%AD%E0%B8%A3%E0%B8%B2%E0%B8%8A%E0%B8%81%E0%B8%B2%E0%B8%A3.pdf) — government-letter register: `เรียน`/`กราบเรียน`, `ขอแสดงความนับถือ`/`ขอแสดงความนับถืออย่างยิ่ง`, formal vocabulary substitutions, spaces instead of commas in Thai official letters, and TH Sarabun PSK 16 pt for official documents. **Caveat:** government correspondence manual, not a general email or chat style guide; check current agency templates.

**General caveats:** Official rules are prescriptive, not a snapshot of all usage: casual online Thai often writes `เล็กๆ` without the prescribed space around `ๆ` and uses looser punctuation. Normalize only for edited or official copy, or follow the client’s house style. Do not over-apply formal-letter register: `ขอความอนุเคราะห์`, `ข้าพเจ้า`, and `จึงเรียนมาเพื่อโปรดพิจารณา` suit formal correspondence, but sound distant in ordinary email or chat; conversely, `ครับ/ค่ะ/นะคะ` belong in speech and informal/service copy, not in formal official letters. Particles mark the speaker’s gender, not the recipient’s; for gender-neutral copy, rewrite without particles rather than guessing. Regional and generational speech varies in particle use, while `คะ/ค่ะ/นะคะ` is the spelling standard for edited copy. Royal, noble, and monastic recipients require verified special formulas; do not guess titles from the general `เรียน` model. Source freshness varies (2013 particle article, undated spacing page, 2024 government PDF and W3C note); test Thai wrapping in the target browser or typesetting system. The before → after examples are original edits, not quotations.
