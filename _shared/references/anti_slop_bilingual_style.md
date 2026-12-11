# Anti-Slop & Bilingual Academic Writing Standards (ID & EN)

This guide combines the discipline of `bahasa-inti` + `bahasa-peneliti` (for Indonesian-language manuscripts) and `academic-humanizer` Layers 1–5 (for English-language manuscripts), plus accessibility standards for presenting tables and figures (`antislop-human`).

---

## 1. Rules for Scientific Writing in Indonesian (`bahasa-inti` + `bahasa-peneliti`)

> [!NOTE]
> This section applies only to manuscripts written in Indonesian. The Indonesian words, phrases, and spelling examples below are kept in Indonesian on purpose, because they are the very forms the rules refer to. All explanations are in English.

### Register, Spelling & Perspective
- **Fully Formal Register & EYD V (Indonesian spelling standard):** Standard forms are mandatory without exception (`analisis/menganalisis` not *analisa*, `praktik` not *praktek*, `risiko` not *resiko*, `sekadar` not *sekedar*, `silakan` not *silahkan*, `mengubah` not *merubah*, `izin` not *ijin*, `aktivitas` not *aktifitas*, `memengaruhi` not *mempengaruhi*, `jadwal` not *jadual*).
- **Perspective & Pronouns:** Avoid personal pronouns (*saya, kami, kita, Anda*). Default for Indonesian journals: **passive sentences** or the subject **"penelitian ini"** ("this study") (*"Penelitian ini menguji…", "Data dikumpulkan melalui…"*), unless the target journal's guidelines explicitly allow *kami/we*.
- **Foreign Terms & Consistency:** Write unassimilated foreign terms in *italics* and give the Indonesian equivalent at first mention, for example `beban kognitif (cognitive load)`. Use **one term per concept** throughout the manuscript (choose *peserta didik* or *siswa* or *partisipan*; do not alternate).

### Effective Sentences & Indonesian Anti-Slop
1. **One sentence, one idea (ideally $\le$ 25 words):** Split compound sentences that stack more than two subordinate clauses.
2. **A subject must not begin with a preposition:**
   - ❌ *"Dalam penelitian ini menunjukkan bahwa…"* / *"Berdasarkan hasil uji menyatakan bahwa…"*
   - ✅ *"Penelitian ini menunjukkan bahwa…"* / *"Hasil uji menunjukkan bahwa…"*
3. **Do not use `di mana / yang mana` as a connector:** Replace it with `yang`, `tempat`, `saat`, `sehingga`, or split the sentence.
4. **Do not use the em-dash (`—`) as a stylistic punctuation mark:** In formal scientific register, replace it with a comma, parentheses, the word *"sampai"* (to), or a number range hyphen following convention.
5. **Banned Clichéd Openings & Closings:**
   - ❌ *"Di era globalisasi / digital yang serba cepat ini…"*, *"Seiring perkembangan zaman…"*, *"Pendidikan merupakan hal yang sangat penting…"*, *"Demikianlah penelitian ini…"*
   - ✅ Start directly with a **data-backed phenomenon and a specific problem** (example: *"Hasil PISA 2018 menempatkan skor literasi sains peserta didik Indonesia pada angka 396, di bawah rata-rata global 489 (OECD, 2019c)."* — only if a real source is available; if not, add `[CITATION NEEDED]`).
6. **Banned Vocabulary & Slop Patterns:**
   - Indonesian AI words: *hiruk pikuk, lanskap (figurative), ranah, krusial, menyelami, menggarisbawahi, menyoroti (figurative), mulus/tanpa hambatan, garda terdepan, mercusuar, permadani/jalinan (figurative), membuka potensi, game changer*.
   - Clichéd negative parallelism: *"bukan hanya X, melainkan juga Y"*, *"bukan sekadar X, tetapi Y"*.
   - Empty adjective triplets: *"cepat, mudah, dan akurat"* without evidence.
   - Mechanical transitions in succession (*Selain itu,… Selanjutnya,… Oleh karena itu,…* at the start of every paragraph).
   - Pleonasms: *adalah merupakan, agar supaya, disebabkan karena, dalam rangka untuk, sejak dari*.

---

## 2. Rules for Scientific Writing in English (`academic-humanizer`)

### Core Principle
Good English academic voice is **neutral, precise, direct, and evidence-bound** (*every claim earns its number, figure, or citation, and no verb is stronger than its evidence*).

### Catalog of English AI-Tells That Must Be Removed/Fixed
1. **AI-Slop Vocabulary:** *delve, underscore, intricate, tapestry, testament, landscape (abstract), pivotal, showcase, foster, leverage (filler), realm, seamless, groundbreaking, paramount, sheds light on, paves the way for, opens new avenues, bridges the gap*.
2. **Clichéd Openings:** *"In recent years, X has attracted increasing attention…"*, *"With the rapid development of…"*, *"Despite recent advances…"*. Replace them directly with a structural constraint or a specific research problem.
3. **Over-Claiming Verbs:** Empirical studies use *shows, indicates, suggests, provides evidence* — **NOT** *proves, establishes universally, guarantees*. Do not write *"significantly"* without naming the statistical test and the $p$ value/effect size.
4. **Empty Intensifiers & Novelty Padding:** Avoid *extensive/comprehensive/thorough experiments*, *a wide range of*, *numerous*, and repeated use of *"novel"* or *"to the best of our knowledge / for the first time"*. State real numbers (*"evaluated across three junior high schools (N = 192)"*) and explain how the work differs from prior studies.
5. **Citation Dumping (citations stacked without synthesis):**
   - ❌ *"Many studies examined PjBL [1, 2, 3, 4, 5]."*
   - ✅ Explain the findings/differences of the 1–3 most relevant studies in substance.
6. **Long Stacked Sentences (> 30 words, 3+ clauses) & Em-Dash (`—`):** Split into concise sentences; replace the em-dash with a comma, colon, parentheses, or a separate sentence.
7. **Preserve Legitimate Scientific *Hedging*:** Do not change *"these findings suggest..."* into *"these findings prove..."*. Keep honest uncertainty markers (*suggests, is consistent with, may indicate, appears to*), *passive voice* when the actor is irrelevant, and *"we"* where it fits the target English-language journal's style.

---

## 3. Standards for Table and Figure Readability & Visual Accessibility

Adapting the visual clarity principles (`antislop-human` + `PENYUSUNAN ARTIKEL ILMIAH.pdf`):
1. **No Raw Screenshots:** SPSS/R/Excel output tables must be converted into journal-formatted Markdown/DOCX/LaTeX tables (only the main horizontal rules above the header, below the header, and at the bottom; consistent decimal alignment; abbreviations explained in table footnotes).
2. **Contrast & Chart Accessibility:**
   - Use a high-contrast color palette that is safe for people with color blindness (*colorblind-safe*, e.g., dark blue `#1B4F72` vs orange `#D35400` / distinct hatching patterns).
   - **Do not rely on color alone (*no color-only coding*):** Include direct numeric labels, hatching/line patterns (*solid vs dashed*), or shape markers (*circle vs triangle*) so the chart stays readable when printed in black and white.
   - Axis labels must be complete with units, and the sample size ($N$) must appear in the figure caption.
