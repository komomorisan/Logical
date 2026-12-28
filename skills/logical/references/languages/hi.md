# Hindi (हिंदी) — Natural Writing Reference

## Scope

Modern standard Hindi in Devanagari for UI copy, product/help documentation, formal correspondence, and editorial prose, chiefly Indian usage. Covers address and politeness, idiom and register, Hindi–English mixing, and Devanagari typography. Does not cover Urdu, Sanskrit, dialect writing, or Romanized Hinglish chat; localize region- and house-specific conventions rather than assuming one style is universal.

## Rules

1. **Default to आप and lock verb agreement.** In formal, public, or unfamiliar-reader copy, address the reader as आप with plural verb forms: `आप करें`, `आप कीजिए`, `क्या आप … सकेंगे?`. Use तुम only for informal peers, juniors, or intimates; use तू only for marked intimacy/affection, small children, poetry/divine address, or deliberate rudeness. Keep one address level within a letter, screen, or conversation; do not drift from आप to तुम. For requests, prefer interrogative or conditional frames (`क्या आप … सकेंगे?`, `यदि संभव हो तो …`). `कृपया` does not by itself make a bare imperative polite.

2. **Write issue-focused, idiomatic Hindi—not translationese or officialese.** Focus on the problem, evidence, or next step rather than the person; disagree with a specific claim and invite verification instead of attacking the writer. Avoid false optionality for mandatory tasks, `ज़रा` for large requests, rhetorical questions such as `क्या आप चुप रहेंगे?`, and `बुरा न मानें, लेकिन…` before criticism. Do not add `मुझे लगता है/शायद` automatically when you mean a firm conclusion. Formal register does not require ornate Sanskritized vocabulary or padded honorifics; choose the clearest standard Hindi that fits the genre.

3. **Keep Hindi as the matrix language in formal writing; allow settled loans.** Hinglish is a continuum—Hindi-matrix speech with English insertions at one end and English-matrix speech with Hindi insertions at the other—not one register or simply “bad Hindi.” In formal docs, UI, and correspondence, use Hindi grammar and sentence order, avoid gratuitous English insertions, retain established technical loans (`ईमेल`, `फ़ोन`, `लिंक`, `फ़ाइल`) with Hindi verbs, and gloss only unfamiliar terms. Transliterate English loans by standard pronunciation, using `ॅ` where needed: `कॉलेज`, `ऑफिस`.

4. **Follow standard Hindi word division and spelling.** Under Central Hindi Directorate (CHD) rules:
   - Separate noun + postposition (`राम ने`, `सेवा में`), join pronoun + postposition (`आपने`, `तुमसे`, `उसको`, `मुझसे`), and with two postpositions join the first and separate the second (`उसके लिए`, `इसमें से`).
   - Separate compound verbs (`कर सकता है`, `जमा कर दी`). Join `वाला` as a suffix (`घरवाला`, `दूधवाला`) but keep it separate in `करने वाला`; note the meaning contrast `गांववाला` (villager) vs `गांव वाला मकान` (house in the village).
   - Use a hyphen for dvandva and similarity (`राम-लक्ष्मण`, `लेन-देन`, `तुम-सा`), not for every compound.
   - Use anusvara in `संबंध`, `मंदिर`, `पंकज`; chandrabindu in `माँ`, `हूँ`, `आँख`, `चाँद`; and a dot where an upper matra occupies the headline (`में`, `बेंत`). CHD avoids nukta in assimilated Urdu words (`कलम`, `किला`, `दाग`) but keeps it for Urdu-source transliteration; modern publishing often retains nukta, so follow the house style consistently.

5. **Use Unicode Devanagari and deliberate punctuation.** Use Unicode text with a shaping-capable font; check conjuncts, reph, and pre-base matras in the target renderer. Treat a conjunct/orthographic syllable as one editing unit; insert ZWJ/ZWNJ only deliberately to force or block a conjunct, never as decoration. Use `।` (U+0964) for sentence or phrase boundaries and `॥` (U+0965) for double danda—not two single dandas. Either put no space before the danda and one space after, or spaces on both sides, but never let a danda begin a new line. A full stop is also standard in modern Hindi; pick one house style and apply it consistently.

## Original Before → After Examples

These three rewrites are authored for this reference, not quotations. Each preserves the original facts.

### 1. Formal request — address, request frame, and register

- **Before:** “तुम आज मीटिंग का ड्राफ्ट भेज दो।”
- **After:** “क्या आप बैठक का मसौदा आज ही भेज सकेंगे?”
- **What changed:** imperative `भेज दो` becomes an interrogative request; `तुम` becomes formal `आप` with future `सकेंगे`; informal English mixing (`मीटिंग/ड्राफ्ट`) becomes standard Hindi (`बैठक/मसौदा`).
- **Facts preserved:** the addressee is asked to send the meeting draft today.

### 2. Support reply — translationese and natural verb choice

- **Before:** “अगर आपको कोई भी प्रॉब्लम है, तो हमें कॉल करने की कृपया करें।”
- **After:** “कोई समस्या हो तो हमें फ़ोन कीजिए।”
- **What changed:** removes the stiff `अगर…तो` frame and the awkward `कॉल करने की कृपया करें`; `प्रॉब्लम` becomes `समस्या`, and the settled loan `फ़ोन` takes a natural Hindi imperative (`कीजिए`).
- **Facts preserved:** if the reader has any problem, they should call us.

### 3. Report sentence — spelling, word division, and agreement

- **Before:** “रामने सोमवार को स्कूल मे रिपोर्ट लिखि और जमा करदि।”
- **After:** “राम ने सोमवार को स्कूल में रिपोर्ट लिखी और जमा कर दी।”
- **What changed:** `राम ने` separates the postposition; `में` uses the dot with an upper matra; `लिखी` has the correct feminine perfective form; `कर दी` separates the compound verb and agrees with `रिपोर्ट`.
- **Facts preserved:** Ram wrote and submitted the report at school on Monday.

## Verified Sources

1. **केंद्रीय हिंदी निदेशालय (Central Hindi Directorate), *देवनागरी लिपि एवं हिंदी वर्तनी का मानकीकरण*** (2024) — <https://chd.education.gov.in/sites/default/files/devanagarilipiandhindivartanikamankikaran.pdf>. Official Government of India spelling and standardisation guide; see especially §§3.2–3.8, 3.13, and 3.15 for postpositions, compound verbs, `वाला`, nasalisation, nukta, and English-loan transliteration. **Caveat:** prescriptive, and the PDF text layer is OCR-noisy in places; verify exact examples against the printed booklet.
2. **W3C, *Devanagari Layout Requirements*** (editor’s draft) — <https://w3c.github.io/iip/devanagari/>. Script and layout reference for orthographic syllables, conjuncts, danda/double danda, and line breaking. **Caveat:** an editor’s draft, not a final Recommendation; it focuses on Hindi and Marathi.
3. **English Language & Linguistics (Cambridge Core), “Decoding Bollywood: why Hindi–English code-switching and standard English outrank Indian English”** — <https://www.cambridge.org/core/journals/english-language-and-linguistics/article/decoding-bollywood-why-hindienglish-codeswitching-and-standard-english-outrank-indian-english/EE5E177FA532B9FCB4DF32EDAFBC8D12>. Peer-reviewed source for Hinglish as a Hindi-dominant-to-English-dominant continuum and for register-sensitive switching. **Caveat:** analyses Bollywood film dialogue, not a representative sample of all Hindi speakers.
4. **Flumi, “अप्रत्यक्ष अनुरोध, असहमति और विनम्र दूरी”** — <https://flumi.io/grammar/hi/apratyaksh-anurodh-asahmati-aur-vinamra-duri>. Practical Hindi guidance on request frames, issue-focused disagreement, and when indirectness becomes unclear or coercive. **Caveat:** pedagogical site, not an official standard; politeness depends on relationship, region, and context.

## Caveats

- **Prescriptive standard vs actual usage:** CHD is official but prescriptive. Nukta, anusvara vs chandrabindu (especially in feminine plurals), danda vs full stop, and English-loan spellings vary by publisher, region, and house style. Follow a client stylesheet where one exists; do not “correct” names, quotations, or established local usage against a single standard.
- **Politeness is relational:** `आप` can signal distance or irony; `तू` can be affectionate, intimate, divine, or rude. Indirectness can obscure a request, so keep the action, owner, and deadline explicit. Flumi is a pedagogical summary, not a corpus study.
- **Mixing varies by context:** The Cambridge study examines film dialogue; Hinglish differs by class, generation, region, and medium. English insertions are not automatically errors, and formal contexts may legitimately choose English-only or Hindi-only prose.
- **Typography needs testing:** W3C guidance is an editor’s draft, and shaping support varies by font and renderer. Test conjuncts, reph, matras, and danda line-breaking in the target environment. Links checked 2026-12-28.
