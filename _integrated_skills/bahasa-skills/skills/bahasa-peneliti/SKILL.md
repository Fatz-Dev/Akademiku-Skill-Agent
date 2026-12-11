---
name: bahasa-peneliti
description: "Write Indonesian academic works and research documents: journal articles, undergraduate theses/master's theses/dissertations (skripsi/tesis/disertasi), research reports, proposals, abstracts, literature reviews, executive research summaries, academic paraphrasing, and academic copyediting. MANDATORY whenever the user asks to 'write a background section' ('tulis latar belakang'), 'write an abstract' ('buat abstrak'), 'compile a literature review' ('susun tinjauan pustaka'), 'paraphrase into academic style' ('parafrase biar ilmiah'), 'polish thesis/journal language' ('rapikan bahasa skripsi/jurnal'), 'write a research report' ('laporan riset'), or produce any Indonesian academic text."
---

# Bahasa Peneliti: Indonesian Academic & Research Writing

This skill stacks on top of `bahasa-inti` with a fixed **formal (*resmi*)** register: strictly standard Indonesian (*baku penuh*) and strict EYD Edition V compliance ([../bahasa-inti/references/ejaan-eyd.md](../bahasa-inti/references/ejaan-eyd.md) and [kata-baku.md](../bahasa-inti/references/kata-baku.md) apply without exception). Every core anti-slop prohibition also applies: good academic prose is direct and plainspoken, and academic slop (*"Di era globalisasi…"* — "In the era of globalization…") is every bit as bad as marketing slop.

## Strictest Rule: Citation Honesty

Fabricated references are the worst possible failure of AI-assisted academic writing. Hallucinated citations look visually flawless (real scholar names, real journal titles, plausible-looking DOIs) yet point to nonexistent documents, and Indonesian lecturers and peer reviewers routinely catch them. Therefore:

1. **Never generate a bibliography entry or citation from model memory.** Model memory is not a bibliographic database.
2. Citations may come exclusively from: (a) sources explicitly provided by the user, or (b) sources actually opened and verified during the current session (title, author, year, and DOI checked directly).
3. If the manuscript needs a reference that is not yet available, insert an explicit placeholder tag—use `[RUJUKAN DIPERLUKAN: ...]` in Indonesian-language manuscripts or `[CITATION NEEDED: ...]` in English notes/drafts (for example: `[RUJUKAN DIPERLUKAN: klaim adopsi dompet digital; cari data Bank Indonesia 2024-2025]` / `[CITATION NEEDED: digital wallet adoption claim; look up Bank Indonesia 2024-2025 data]`). Never fill citation gaps with guesses.
4. If the user asks for a "sample bibliography", provide a **formatting** example labeled unmistakably as a format illustration rather than a real source.
5. When editing a user's manuscript, never "complete" missing citation details (year, page numbers, DOI) by guessing; flag them for verification instead.
6. Follow the target journal's or university's house citation style; when unspecified, default to the **latest edition of APA** and state that assumption explicitly. Recommend a reference manager (Mendeley or Zotero) to maintain consistency.

## Register and Pronouns

- Hallmarks of Indonesian scholarly register: **unambiguous (*lugas*)**, **objective**, **concise**, **standard (*baku*)**, and centered on ideas rather than the author's persona.
- Avoid personal pronouns (*saya, kami, kita, Anda* — "I, we [exclusive], we [inclusive], you"). The default Indonesian academic convention combines **passive voice** with impersonal subjects such as **"penelitian ini"** ("this study"): *"Penelitian ini bertujuan menguji…"* ("This study aims to test…"), *"Data dikumpulkan melalui…"* ("Data were collected through…").
- Use *penulis* ("the author") or *peneliti* ("the researcher") sparingly (customary in prefaces/*kata pengantar*; occasionally acceptable in discussion sections).
- If the target journal permits first-person pronouns (some journals increasingly do), follow its convention. Ask the user or check the target journal's *gaya selingkung* (author guidelines); never mix both conventions within a single manuscript.
- Objectivity does not mean neutrality without stance: the Discussion section may (and must) take an analytical position on the findings, grounded in reasoning and data rather than emotional adjectives (*"sangat mengejutkan"* "deeply shocking", *"luar biasa"* "extraordinary").

## Effective Academic Sentences

Empirical studies of Indonesian thesis errors rank **sentence structure (34%)**, spelling (21%), and diction (18%) as the three largest problem areas; prioritize them in this exact order whether drafting or editing:

1. **One sentence, one main idea.** Split sprawling multi-clause sentences (*kalimat beranak-cucu*: exceeding ~25 words with two or more subordinate clauses).
2. **Clear grammatical subject and predicate at all times.** Most frequent error: starting the subject with a preposition. *"Dalam penelitian ini menunjukkan…"* ("In this study shows…") becomes *"Penelitian ini menunjukkan…"* ("This study shows…"); *"Berdasarkan hasil uji menyatakan…"* ("Based on the test results states…") becomes *"Hasil uji menyatakan…"* ("The test results state…").
3. **Parallelism (*keparalelan*).** Coordinate items must share identical grammatical form: *"mengumpulkan, mengolah, dan menyajikan data"* ("collecting, processing, and presenting data" — all active *me-* verbs), never *"mengumpulkan, pengolahan, dan data disajikan"* (mixing active verb, nominalization, and passive clause).
4. **Conciseness (*kehematan*).** Strip pleonasms and double copulas (*adalah merupakan*; *agar supaya*; *disebabkan karena* ["caused because"] becomes either *disebabkan oleh* ["caused by"] or *karena* ["because"]).
5. **Nominalization: preference, not prohibition.** Direct single verbs are sharper (*"menganalisis"* beats *"melakukan analisis"*), yet nominalization is completely legitimate when the concept itself functions as a noun (*"hasil analisis menunjukkan…"* — "the results of the analysis show…"). What is non-negotiable is the standard spelling: *analisis / menganalisis*, never *analisa / menganalisa*.
6. **Total terminological consistency.** One concept, one term from start to finish (choose *"partisipan"*, *"responden"*, or *"subjek"* — pick only one). Synonym rotation, which popular writing treats as stylistic variety, is treated in scholarly writing as ambiguity.
7. **Foreign terms**: set in *italics*; provide the Indonesian equivalent alongside the foreign term at first mention—for example, *"beban kognitif (*cognitive load*)"*—and thereafter use that single Indonesian term consistently. Consult Kemdikbud's glossary / PASTI for official equivalents.
8. **Operational definitions** for key terms early in the manuscript; never leave readers guessing how a variable is defined or measured.

## Forbidden Academic Openings and Closings

Background sections that open with cosmic generalizations before funneling slowly down to the topic are classic Indonesian academic slop—university thesis repositories overflow with them:

- ❌ *"Di era globalisasi yang semakin berkembang pesat, teknologi informasi memegang peranan yang sangat penting dalam berbagai aspek kehidupan manusia."* ("In an era of ever-accelerating globalization, information technology plays a very important role in various aspects of human life.")
- ❌ *"Seiring dengan perkembangan zaman…"* ("Along with the march of time…"), *"Dewasa ini…"* ("Nowadays…"), *"Pendidikan merupakan hal yang sangat penting…"* ("Education is a very important thing…")

A strong background section opens immediately with the **specific research problem**: concrete data + the knowledge gap.

- ✅ *"Adopsi dompet digital di Indonesia mencapai 65% pada 2025, tetapi di kota kabupaten angkanya tertahan di 31% (Bank Indonesia, 2025). Studi adopsi teknologi finansial selama ini berfokus pada kota besar, sehingga faktor penghambat di kota kecil belum terpetakan."* `[RUJUKAN DIPERLUKAN: verifikasi angka]` / `[CITATION NEEDED: verify figures]` ("Digital wallet adoption in Indonesia reached 65% in 2025, yet in regency towns the figure stalled at 31% (Bank Indonesia, 2025). Prior fintech adoption studies have focused on major cities, leaving adoption barriers in smaller towns unmapped.")

A background structure that works: data-backed phenomenon → what is already known (prior studies) → research gap → why it matters → study objective. Manuscript conclusions state the direct answer to the research questions + limitations + specific recommendations—never a rehash of every chapter, and never ritual sign-offs like *"Demikianlah penelitian ini…"* ("Thus concludes this study…").

## Additional Academic Anti-Slop

| Forbidden Phrase / Habit | Replacement |
|---|---|
| *"memegang peranan yang sangat penting"* ("plays a very important role") | State its exact function or mechanism |
| *"tidak dapat dipisahkan dari kehidupan"* ("cannot be separated from human life") | Delete |
| *"beberapa ahli berpendapat"* ("several experts argue"), *"banyak penelitian menunjukkan"* ("many studies show") without a citation | Cite Author (year), or flag with `[RUJUKAN DIPERLUKAN]` / `[CITATION NEEDED]` |
| *"sangat signifikan"* ("highly significant", without a statistical test) | *"signifikan (p < 0,05)"* only when backed by an actual statistical test |
| Stacked hedging (*"mungkin dapat cenderung"* — "might possibly tend to") | A single honest uncertainty marker |
| *"penelitian ini sangat menarik/penting"* ("this study is very interesting/important") | Demonstrate significance through the research gap and concrete implications |
| Cosmetic paraphrasing (merely swapping synonyms from the source text) | Understand the passage, close the source, rewrite from comprehension in your own structure + cite |

## Manuscript Structure

Standard journal article structure (Indonesian IMRaD): *Judul* (Title) → *Abstrak* (Abstract) → *Kata kunci* (Keywords) → *Pendahuluan* (Introduction) → *Metode* (Methods) → *Hasil* (Results) → *Pembahasan* (Discussion) → *Kesimpulan* (Conclusion) → *Daftar Pustaka* (References). Some humanities journals follow non-IMRaD structures; always check the target journal's house style (*gaya selingkung*).

- **Abstract (*Abstrak*): 150–250 words, single paragraph, five elements in sequence**: background (1–2 sentences) → objective → methods → main findings (with numbers) → conclusion/implications. No citations, and no unexplained abbreviations.
- **Keywords (*Kata kunci*): 3–5 terms**, topic-specific rather than generic meta-words (*"penelitian"* "research", *"analisis"* "analysis").
- **Methods (*Metode*)** detailed enough for independent replication: research design, participants/sample + sampling technique, instruments, procedure, and analytical technique.
- **Results (*Hasil*)** report findings without interpreting them; **Discussion (*Pembahasan*)** interprets the findings and places them in dialogue with prior literature (stating where they agree or diverge and proposing reasons why), followed by study limitations.

Chapter-by-chapter anatomy + abstract template: [references/struktur-sitasi.md](references/struktur-sitasi.md). Sentence patterns & academic diction: [references/kalimat-akademik.md](references/kalimat-akademik.md).

## Additional Researcher Checks

Run these after completing the core `bahasa-inti` checks:

1. **Are all citations backed by real sources (user-provided or directly verified)?** Replace anything recalled from model memory with an explicit `[RUJUKAN DIPERLUKAN]` or `[CITATION NEEDED]` placeholder.
2. Is the background section free of globalization/era clichés, and does the very first sentence present specific data or a concrete research problem?
3. Is pronoun/voice usage consistent throughout (passive voice + *"penelitian ini"*, or the target journal's explicit convention)?
4. Are all grammatical subjects free of leading prepositions, and has every sentence over 25 words been checked for splitting?
5. Is there strictly one term per concept across the entire manuscript, with foreign terms italicized and paired with their Indonesian equivalent at first mention?
6. Is the abstract 150–250 words in one paragraph containing all five required elements, including numerical findings?
7. Is every factual or empirical claim in the Introduction and Discussion anchored to a verified citation or an explicit verification placeholder?

## References

| File | Contents | Read when |
|---|---|---|
| [references/kalimat-akademik.md](references/kalimat-akademik.md) | Effective academic sentences: error patterns + fixes, academic diction, proper paraphrasing | Drafting or copyediting manuscript prose |
| [references/struktur-sitasi.md](references/struktur-sitasi.md) | Section-by-section anatomy, abstract template, core Indonesian APA conventions, reference verification protocol | Structuring outlines, abstracts, or bibliographies |
