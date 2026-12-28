# Natural Tamil Writing (தமிழ்)

**Scope:** Modern standard written Tamil (`ta`, `ta-IN`, `ta-LK`, `ta-SG`) for UI, help content, product docs, public notices, and official communication in India (Tamil Nadu/Puducherry), Sri Lanka, and Singapore. This is not a guide to classical/literary Tamil (செந்தமிழ்), dialect transcription, or informal chat Tamil; keep those registers separate unless the brief explicitly calls for them.

---

## 1. Actionable Rules

1. **Lock register and address first.** For formal copy, UI actions, and instructions, use the polite imperative in `-வும்` (`சேமிக்கவும்`, `தொடரவும்`, `படிக்கவும்`), not spoken forms (`சேமி`, `சேமிங்க`, `பண்ணு`) or bare English-style commands. Use `நீங்கள்` for polite/plural “you” and `அவர்கள்` consistently for honorific/plural “they”; avoid `நீ`/`உன்` in formal or public-facing copy. Distinguish inclusive `நாம்` (you and us) from exclusive `நாங்கள்` (the organisation, not the reader). Keep spoken Tamil only in chat/social copy where the brand voice deliberately calls for it—never mixed into the same formal screen.

2. **Write verb-led Tamil, not English word order in Tamil words.** Tamil clauses normally put the finite verb at the end and use participles/relative clauses instead of stacked English nouns. Turn heavy nominalisations and passives into direct verbs: `மேற்கொள்ளப்படும்` → `மேற்கொள்வோம்` / `செய்வோம்`; `உறுதிப்படுத்தப்பட வேண்டியுள்ளது` → `உறுதிப்படுத்த வேண்டும்`. Split long “noun + of + noun + for + noun” chains into two short clauses. Tamil is pro-drop: drop repeated `நான்`/`நீங்கள்`/`அவர்கள்` when the verb already makes the subject clear.

3. **Cut translationese and empty padding.** In product/help/public copy, start with the action or fact instead of `இது மிகவும் முக்கியம் என்பதைக் கவனிக்கவும்`, `நவீன டிஜிட்டல் உலகில்`, or `மேற்கூறிய தகவல்களின் அடிப்படையில்` (retain such formulae only where a legal/official template requires them). Use `மற்றும்` sparingly: `பயனர் பெயரும் கடவுச்சொல்லும்` reads more naturally than `பயனர் பெயர் மற்றும் கடவுச்சொல்`. Avoid boosting every sentence with `மிகவும்`/`மிக` and avoid literal `X மட்டுமல்ல, Y உம்` constructions; state the point once, directly.

4. **Use established Tamil terms without forcing artificial purity.** Prefer standard terms such as `கடவுச்சொல்` (password), `சுயவிவரம்` (profile), `பதிவிறக்கு` (download), `பதிவேற்று` (upload), and `இணையதளம்` (website), but follow the local official glossary where terms differ. Rewrite Tanglish and Latin-script Tamil case suffixes in formal copy: `profile-ஐ update பண்ணவும்` → `சுயவிவரத்தைப் புதுப்பிக்கவும்`. Keep product names, acronyms, codes, URLs, and file types in Latin (`UPI`, `PDF`, `HDB`, `CPF`) and gloss an unfamiliar acronym on first use. Do not avoid all loanwords or invent obscure coinages: established transliterations use Tamil script and, where standard, Grantha letters (`ஜ`, `ஷ`, `ஸ`, `ஹ`).

5. **Apply Tamil script and punctuation rules consistently.** Tamil is unicameral: never apply English Title Case, `text-transform: uppercase`, positive `letter-spacing` on Tamil runs, or faux italic; emphasise with weight, size, or colour, declare `lang="ta"`, and test with a proper Tamil font. Normalise to Unicode NFC and keep vowel signs and pulli (`்`) attached to their base letter—never insert a space inside a Tamil word. `ஃ` is the āytham letter in words such as `அஃது`/`எஃகு`, not punctuation. Use modern punctuation `. , ? ! ; :` with no space before it, curly quotes `“…”` (inner `‘…’`) where quotes are called for, and no Devanagari danda `।`. Use Arabic numerals `0–9`; pick one ordinal/spacing convention and keep it throughout (`2ஆம் ஆண்டு` and `2 ஆம் ஆண்டு` both occur, so match the local style guide rather than mixing).

6. **Localise institutions and vocabulary by audience.** India (`ta-IN`): Indian government terms such as `அரசு`, `அமைச்சகம்`, `குடியரசுத் தலைவர்`, `பிரதமர்`, Indian currency/benefit names, and Indian date/amount conventions. Sri Lanka (`ta-LK`): Tamil is an official language; use Sri Lankan administrative vocabulary such as `அரசாங்கம்`, `அமைச்சு`, `ஜனாதிபதி`, `பிரதம அமைச்சர்` and check local legal/technical terms against the Department of Official Languages glossaries (Termino Hub). Singapore (`ta-SG`): use the Ministry/Tamil Language Council English–Tamil Glossary for local institutions, schemes, and terms, and keep Singapore-specific names rather than substituting Indian equivalents. Shared script and core grammar still apply across all three; keep one glossary per locale and do not blend regional terms in the same document set.

---

## 2. Native Before → After Examples (Original)

### Example 1 — Register, English UI label, and punctuation

**Before (translationese/Tanglish):**
> உங்கள் கடவுச்சொல்லை மறந்துவிட்டால், கீழே உள்ள 'Reset Password' பட்டனை க்ளிக் செய்யவும் மற்றும் புதிய கடவுச்சொல்லை உள்ளிடவும்.

**After (natural standard Tamil):**
> கடவுச்சொல்லை மறந்துவிட்டீர்களா? கீழே உள்ள ‘கடவுச்சொல்லை மீட்டமை’ என்பதைத் தேர்ந்தெடுத்துப் புதிய கடவுச்சொல்லை உள்ளிடவும்.

**Why:** Uses a natural question instead of a literal conditional opener, replaces the English button label and `க்ளிக்` with Tamil UI wording, removes the English-style `மற்றும்` chain, uses curly Tamil quotation marks, and ends with the polite `-வும்` register.

### Example 2 — Empty padding and passive nominalisation

**Before (wordy/officialese):**
> இந்த ஆவணத்தில் உள்ள தகவல்கள் அனைத்தும் மிகவும் முக்கியம் என்பதைக் கவனிக்க வேண்டும். எனவே, அதனைப் படித்து புரிந்துகொள்ளுமாறு கேட்டுக்கொள்ளப்படுகிறது.

**After (natural standard Tamil):**
> தேவையான தகவலை அறிய இந்த ஆவணத்தைப் படிக்கவும்.

**Why:** Removes the inflated `மிகவும் முக்கியம் … கவனிக்க வேண்டும்` padding and passive `கேட்டுக்கொள்ளப்படுகிறது`; states the reader’s action once in a direct, polite imperative.

### Example 3 — Tanglish and English light verbs

**Before (Tanglish):**
> உங்கள் profile-ஐ update பண்ணி, documents-களை upload செய்யவும்.

**After (natural standard Tamil):**
> உங்கள் சுயவிவரத்தைப் புதுப்பித்து, ஆவணங்களைப் பதிவேற்றவும்.

**Why:** Replaces Latin-script words with established Tamil terms and correct accusative/sandhi forms (`சுயவிவரத்தைப்`, `ஆவணங்களைப்`), and replaces the English light verb `update செய்` / `பண்ணு` with a single Tamil verb (`புதுப்பித்து`, `பதிவேற்றவும்`).

---

## 3. Verified Sources & Caveats

- **India — Tamil Virtual Academy, `தமிழ் நடைக் கையேடு`:** https://tamilvu.org/ta/library-lA432-html-lA432004-151241
  Verified via Keenable fetch (2026-12-28): records the Tamil style manual’s production with the Central Institute of Indian Languages (Mysuru), Tamil University (Thanjavur), and Moli Trust (Chennai), first published 1999 and reissued 2004. **Caveat:** this page gives publication background, not the manual’s complete rules; consult the full manual for exact prescriptions.

- **Sri Lanka — Department of Official Languages, Glossary Unit:** https://languagesdept.gov.lk/web?Itemid=132&catid=2&id=12:glossary-unit&lang=en&option=com_content&view=article
  Verified via Keenable fetch (2026-12-28): describes the department’s glossary programme and 92 glossaries on its “Termino Hub” page, alongside Tamil’s official-language role. **Caveat:** the page confirms scope/process, not individual translations; check the current Termino Hub entry for a specific Sri Lankan term.

- **Singapore — Tamil Language Council, English to Tamil Glossary Book:** https://tamil.org.sg/en
  Verified via Keenable fetch (2026-12-28): identifies the English–Tamil Glossary Book produced by the Ministry of Digital Development and Information (formerly MCI) with Tamil Language Council support, aimed at Singapore terms. **Caveat:** the homepage confirms the resource and purpose; download/check the glossary e-book for exact terminology.

- **Singapore — National Library Board, “Tamil in Government”:** https://www.nlb.gov.sg/main/article-detail?cmsuuid=465b774e-4dfa-4f13-91b1-08bd9a9a1e3b
  Verified via Keenable fetch (2026-12-28): confirms Tamil use in Parliament and government communications and notes translation-consistency initiatives. **Caveat:** this is an explanatory article, not a prescriptive style guide.

**General caveats:** There is no single pan-Tamil authority covering India, Sri Lanka, and Singapore. Regional differences are mainly in official/institutional vocabulary, legal titles, and local style; verify legal, medical, financial, and government terms against the current local glossary. Orthography and punctuation details such as ordinal spacing or quotation-mark style can vary by publisher, so set a locale/domain convention and apply it consistently. Do not treat these sources as a substitute for native review or certified translation.
