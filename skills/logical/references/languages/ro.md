# Romanian (`ro-RO` / `ro-MD`) — Natural Writing Reference

## Scope

Use this for contemporary standard Romanian in Latin script: product UI and microcopy, onboarding and support, marketing and editorial copy, and formal correspondence for audiences in Romania and the Republic of Moldova. The two locales share the standard orthography covered here, though vocabulary and address habits can differ by region and audience.

Out of scope: historical texts, dialect transcription, Aromanian/Megleno-Romanian, and Moldovan Cyrillic. For Romanian-origin copy, rewrite meaning and rhythm instead of calquing English sentence structure.

## Rules

1. **Keep diacritics and comma-below letters intact.** Write `ă`, `â`, `î`, `ș`, `ț`; use `ș` (U+0219) and `ț` (U+021B), not cedilla `ş`/`ţ` (U+015F/U+0163). Write `â` inside words (`pâine`, `pârâu`, `român`) and `î` at word edges (`în`, `a coborî`). Normalize to NFC, and do not strip diacritics from user-facing names, labels, or search suggestions.

2. **Fuse determiners and hyphenate clitics correctly.** Use `niciun`, `nicio`, `vreun`, `vreo` as one word when they determine a noun (`Nicio problemă`; `N-a venit niciun client`; `Ai vreo întrebare?`). Keep the two-word spelling only when `nici` + `o` means “not even one.” Join unstressed pronouns with a hyphen and no spaces (`s-a dus`, `i-a spus`, `într-un`, `dintr-o`); never write `s - a` or `nici un/o` by default.

3. **Lock one address register.** Use either informal `tu` (`Apasă`, `Poți`, `trimite`) or polite `dumneavoastră` (`Apăsați`, `Puteți`, `trimiteți`) consistently across a flow—never mix them in adjacent sentences. Consumer products often use `tu`; formal support, legal, and institutional copy usually use `dumneavoastră`. Keep `dumneavoastră` lowercase mid-sentence (capitalize it at sentence start or under a consistent correspondence style). Avoid `dumneata` in UI/help: it is familiar-polite and easy to confuse with the other registers.

4. **Replace English calques with Romanian idioms.** Prefer `a avea sens` over `a face sens`; `a rezolva o problemă` or `a se ocupa de o problemă` over `a adresa o problemă`; and, for applications, `a candida`, `a depune cererea`, or `a solicita` rather than blanket `a aplica`. Context matters: `a adresa un mesaj` (“to address/send a message”) and `Aplică filtrul` (“Apply the filter”) are normal Romanian; the calque is the borrowed meaning, not the word family.

5. **Use Romanian quotation marks and punctuation spacing.** Outer quotes are `„…”` (low-high); use `«…»` for a quote inside a quote, with no spaces just inside either pair. Keep final punctuation inside the marks for a full independent quotation; put the host sentence’s punctuation outside for an integrated fragment. Separate direct vocatives with commas (`Bună, Maria!`, `Mulțumesc, Ana!`). Never put a space before `, . ; : ! ?`; use one space after it.

6. **Distinguish hyphen, pause dash, and dialogue dash.** The hyphen `-` takes no surrounding spaces (`s-a`, `într-un`, `Cluj-Napoca`). The pause dash `–` (en dash) is spaced on both sides and sets off an aside (`Prețul – fără TVA – se afișează la final`). The dialogue dash `—` (em dash) starts a new line, is followed by one space, and introduces each speaker’s turn (`— Unde mergem?`). Never replace either dash with ASCII `-`, `--`, or an unspaced hyphen; keep one editorial convention throughout.

## Native Before → After Examples

### 1. Register consistency — onboarding banner

- **Before:** `Te rugăm să completezi formularul. Dacă întâmpinați probleme, ne poți scrie.`
- **After:** `Completează formularul. Dacă întâmpini probleme, ne poți scrie.`
- **Why:** The original slips from `tu` (`completezi`, `poți`) into `dumneavoastră` (`întâmpinați`). The revision stays in `tu` and tightens the banner. Formal alternative: `Vă rugăm să completați formularul. Dacă întâmpinați probleme, ne puteți scrie.`

### 2. English calques and straight quotes — feature announcement

- **Before:** `Funcția nouă face sens pentru echipele care vor să adreseze rapid problemele. Apasă "Activează" pentru a continua.`
- **After:** `Funcția nouă are sens pentru echipele care vor să rezolve rapid problemele. Apasă „Activează” pentru a continua.`
- **Why:** `a face sens` → `a avea sens`, `a adresa problemele` → `a rezolva problemele`, and English-style straight quotes → Romanian `„…”`.

### 3. Vocative, hyphens, and dashes — pickup reminder

- **Before:** `Bună Maria - termenul de ridicare, valabil până mâine la 18:00 - se aplică doar comenzilor plătite.`
- **After:** `Bună, Maria! Termenul de ridicare – valabil până mâine la 18:00 – se aplică doar comenzilor plătite.`
- **Why:** Add the comma after the vocative, replace hyphen-minus with spaced en dashes for the parenthetical, and end the greeting before the next sentence.

## Verified Sources

- [DOOM3 — Studiu introductiv complet](https://doom.lingv.ro/studiu_introductiv_complet) — Academia Română's official DOOM3 introduction: comma-below `ș`/`ț`, `â`/`î`, fused `niciun/nicio`, `vreun/vreo`, clitic hyphenation, punctuation, and `a face sens` among English calques.
- [dexonline — Semnele citării (ghilimelele)](https://dexonline.ro/article/08._Semnele_cit%C4%83rii_(ghilimelele)) — §§268–274 on `„…”`, nested `«…»`, titles, and punctuation relative to quotation marks.
- [dexonline wiki — Punctuația](https://wiki.dexonline.ro/wiki/Articol/Punctua%C8%9Bie/Punctua%C8%9Bia) — hyphen vs pause dash vs dialogue dash and their spacing.
- [Wikipedia în română — Greșeli frecvente în traducerile din engleză](https://ro.wikipedia.org/wiki/Ajutor:Gre%C8%99eli_frecvente_%C3%AEn_traducerile_din_englez%C4%83) — community examples of calques (`a face sens`, `a adresa o problemă`, `a aplica`) and Romanian quote style.

## Caveats

- **Register is a style decision, not an orthographic rule.** DOOM3 settles spelling and punctuation, not whether a product should use `tu` or `dumneavoastră`. Choose per product and market, document it, and apply it across UI, notifications, emails, and legal text. `ro-RO` and `ro-MD` share the standard orthography but can differ in vocabulary and register preferences.
- **Polite-pronoun capitalization varies by house style.** Lowercase `dumneavoastră` in running text is the safe default; some formal correspondence capitalizes `Dumneavoastră` as a courtesy. Be consistent, and do not capitalize it mid-sentence in ordinary product copy without a deliberate style reason.
- **Dash and quotation conventions have editorial variants.** DOOM3 requires the pause dash to be longer than a hyphen and spaced; Romanian publications vary between `–` and `—` for dialogue and differ on punctuation at quotation edges. The conventions above are a clean modern default, not the only printed practice; follow a publisher’s style sheet for literary, academic, or legal work.
- **Some borrowed verbs are legitimate in context.** `A adresa un mesaj` and `Aplică filtrul` are idiomatic Romanian; only the English-derived senses (`a adresa o problemă`, default `a aplica` for submitting an application) are the issue. The Wikipedia translation page is community guidance, not an Academia Română norm, so verify domain terminology in DOOM3 and specialist glossaries.
