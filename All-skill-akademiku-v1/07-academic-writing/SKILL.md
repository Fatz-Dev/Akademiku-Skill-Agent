---
name: academic-writing
description: "Tahap 07 AI Research & Academic Writing Workflow: menyusun artikel ilmiah secara sistematis (IMRAD atau IM-RAD) maupun mengadaptasi skripsi ke artikel jurnal (Slide 05). Menerapkan verbatim Prompt Struktur Paper (b), Pendahuluan State of the Art (c), dan Draft Metode (e) dari PPT, 4 Pilar Discussion (Slide 17), anatomi paragraf (Slide 20), serta Abstrak terakhir (Slide 22). Memadukan penuh tanpa ringkasan bahasa-skills, bahasa-inti, bahasa-peneliti, academic-humanizer, deep-research (report_compiler, apa7, argumentation), dan antislop-human. Triggers: tahap 07, academic writing, tulis artikel ilmiah, draft pendahuluan, draft metode, tulis pembahasan, adaptasi skripsi ke jurnal, tulis abstrak, humanize naskah akademik."
metadata:
  version: "2.0.0"
  stage: "07"
  prev_stage: "06-data-analysis"
  next_stage: "08-quality-control-publication"
  integrated_skills:
    - bahasa-skills
    - bahasa-inti
    - bahasa-peneliti
    - academic-humanizer
    - deep-research
    - antislop-human
---

# Tahap 07 — Academic Writing (IMRAD / IM-RAD & Skripsi Adaptation)

Menyusun naskah artikel ilmiah dari Pendahuluan hingga Kesimpulan dan Abstrak dengan disiplin bukti ketat, nol halusinasi referensi/metode, dan gaya bahasa akademik alami bebas *AI-slop* dalam bahasa Indonesia maupun bahasa Inggris.

> [!IMPORTANT] **Aturan Keras Tahap 07**
> 1. **Nol Sitasi dari Ingatan:** Gunakan HANYA sumber nyata dari Tahap 03 / daftar rujukan terverifikasi pengguna. Klaim yang belum memiliki sumber wajib ditulis `[RUJUKAN DIPERLUKAN: <klaim spesifik>]` (atau `[CITATION NEEDED: ...]`).
> 2. **Nol Langkah Metode atau Angka Fiktif (Slide 31):** Jangan menambahkan tahapan, instrumen, jumlah sampel, atau angka yang tidak ada di Tahap 05–06; tandai celah informasi dengan `[DETAIL PENELITI DIPERLUKAN: ...]`.
> 3. **Dilarang *Over-Claiming*:** Kata kerja harus sepadan dengan kekuatan bukti (*indicates/suggests/shows* — BUKAN *proves universally*).
> 4. **Abstrak Ditulis Terakhir (Slide 22):** Susun Abstrak hanya setelah seluruh isi artikel selesai dan angkanya terkunci.

---

## 1. Paduan Skill Asli Terintegrasi (Wajib Baca & Terapkan Tanpa Meringkas)

Sebelum menulis atau menyunting satu paragraf pun, baca dan terapkan penuh modul asli berikut dari `../_integrated_skills/` tanpa menyingkat satu aturan pun:

1. **Untuk Naskah Bahasa Indonesia (`bahasa-skills` + `bahasa-inti` + `bahasa-peneliti` Utuh):**
   - [`bahasa-skills/SKILL.md`](../_integrated_skills/bahasa-skills/SKILL.md) — pemandu kategori & kesesuaian ragam ([CONTOH.md](../_integrated_skills/bahasa-skills/CONTOH.md) & [sumber/](../_integrated_skills/bahasa-skills/sumber/README.md)).
   - [`bahasa-inti/SKILL.md`](../_integrated_skills/bahasa-inti/SKILL.md) — **4 Keputusan Awal**, **10 Larangan Keras (L1–L10: klise zaman, penutup ritual, paralelisme negatif, tripel kosong, kosakata slop seperti *hiruk pikuk/lanskap/ranah/krusial*, transisi beruntun, kalimat meta, lindung nilai kabur, pujian kosong, slop format & em-dash `—`)**, **10 Kewajiban**, **Kaidah Tata Bahasa**, serta seluruh referensi: [ejaan-eyd.md](../_integrated_skills/bahasa-inti/references/ejaan-eyd.md), [frasa-terlarang.md](../_integrated_skills/bahasa-inti/references/frasa-terlarang.md), [kata-baku.md](../_integrated_skills/bahasa-inti/references/kata-baku.md), dan [padanan-istilah.md](../_integrated_skills/bahasa-inti/references/padanan-istilah.md).
   - [`bahasa-peneliti/SKILL.md`](../_integrated_skills/bahasa-peneliti/SKILL.md) — aturan kejujuran sitasi `[RUJUKAN DIPERLUKAN]`, ragam resmi pasif + *"penelitian ini"*, kalimat efektif $\le 25$ kata, subjek tanpa kata depan, anti-slop akademik, anatomi abstrak 150–250 kata, serta [kalimat-akademik.md](../_integrated_skills/bahasa-peneliti/references/kalimat-akademik.md) dan [struktur-sitasi.md](../_integrated_skills/bahasa-peneliti/references/struktur-sitasi.md).
2. **Untuk Naskah Bahasa Inggris (`academic-humanizer` Utuh):**
   - [`academic-humanizer/SKILL.md`](../_integrated_skills/academic-humanizer/SKILL.md) dan [examples/before-after.md](../_integrated_skills/academic-humanizer/examples/before-after.md) — terapkan penuh **Layers 1–6**:
     - *Layer 1:* General AI-tell catalog (*delve, underscore, intricate, tapestry, testament, landscape, pivotal, showcase, foster, leverage, realm, seamless*, em-dashes, overlong clause-stacked sentences).
     - *Layer 2 (2.1–2.11):* Academic AI tells (over-claiming verbs, significance hype, empty intensifiers, novelty padding, formulaic openers, connective overuse, contribution-list clichés, citation dumping, hedging-by-vagueness, boilerplate emphasis, >30-word sentences).
     - *Layer 3:* Preserve evidence-tied hedging, passive voice, first-person plural *"we"*, and exact numbers/citations.
     - *Layer 4:* Claim-evidence discipline (*every claim earns its number, figure, or citation*).
     - *Layer 5:* Voice and venue matching.
     - *Layer 6:* Funding-proposal mode (NSF/NIH) bila pengguna menyusun proposal hibah riset.
3. **Untuk Penyusunan Argumen, Format APA 7.0 & Pelaporan (`deep-research` + `antislop-human` Utuh):**
   - [report_compiler_agent.md](../_integrated_skills/deep-research/agents/report_compiler_agent.md), [apa7_style_guide.md](../_integrated_skills/deep-research/references/apa7_style_guide.md), [argumentation_reasoning_framework.md](../_integrated_skills/deep-research/references/argumentation_reasoning_framework.md) (model Toulmin, kriteria kausalitas Bradford Hill), serta [prisma_report_template.md](../_integrated_skills/deep-research/templates/prisma_report_template.md).
   - [`antislop-human/SKILL.md`](../_integrated_skills/antislop-human/SKILL.md) & [A11Y-PATTERNS.md](../_integrated_skills/antislop-human/references/A11Y-PATTERNS.md) bila menyajikan tabel/laporan HTML/web interaktif agar semantik heading, label tabel, dan kontras terpenuhi.

---

## 2. Prompt Resmi PPT yang Diterapkan di Tahap Ini (Slides 27–31 — Verbatim)

### Prompt (b) — Struktur Paper (Slide 27) & Iterasi (Slide 28)
**English:**
```text
Act as a research advisor. Create a well-structured outline for this paper [insert the topic]. Here is what I want to write about: [insert idea]. Help me structure the paper for Scopus-indexed journal. The structure consists of Introduction, Theoretical Background, Purpose of the study, Method, Findings, Discussion and Conclusion. For each section, please suggest key points, transitions, and logical flow to improve coherence and say explicitly what I should write in every section.
```

**Bahasa Indonesia:**
```text
Bertindaklah sebagai research advisor. Buatlah kerangka yang terstruktur dengan baik untuk paper ini [masukkan topik]. Berikut adalah ide yang ingin saya tulis: [masukkan ide]. Bantu saya menyusun paper untuk jurnal yang terindeks Scopus. Struktur yang digunakan terdiri dari: Pendahuluan, Landasan Teori, Tujuan Penelitian, Metode, Temuan, Diskusi, dan Kesimpulan. Untuk setiap bagian, sarankan poin-poin utama, transisi, dan alur logis untuk meningkatkan koherensi, serta jelaskan secara eksplisit apa yang harus saya tulis di setiap bagian.
```

**Arahan Slide 28:** *"Jika cocok, lanjutkan menulis bagian pendahuluan dengan outline ini. Jika tidak, lakukan penyesuaian sampai cocok (iterasi berulang)."*

### Prompt (c) — Menulis Pendahuluan / Draft Awal (Slide 29)
**English:**
```text
Act as a journal editor. Create a well-structured introduction, that emphasize the state of the art. Here is what I want to write about: [insert idea].
```

**Bahasa Indonesia:**
```text
Bertindaklah sebagai editor sebuah jurnal ilmiah. Buatlah pendahuluan yang terstruktur dengan baik dan menekankan state of the art. Berikut adalah outline pendahuluan yang ingin saya tulis: [masukkan ide].
```

### Prompt (e) — Menulis Draft Metode (Slide 31)
**English:**
```text
Act as an expert researcher. Write the methods section with a very well-structured format, clear and detailed steps. Use an academic and authoritative tone. The method I have applied is: [describe the method here]
```

**Bahasa Indonesia:**
```text
Bertindaklah sebagai seorang peneliti ahli. Tulislah bagian metode dengan struktur yang sangat baik, jelas dan detail tahapannya. Tonenya akademik, authoritatif. Metode yang telah saya terapkan adalah: {jabarkan disini metode]
```

---

## 3. Pertanyaan Diagnostik Mendalam & Pre-Execution Review Gate

1. **Mode Penulisan:** Penulisan baru dari Tahap 01–06, **Adaptasi Skripsi → Artikel** (Slide 05: pilih temuan utama & tata ulang, bukan memendekkan Bab I–V), atau penyuntingan draf berjalan peneliti?
2. **Konvensi Jurnal Target:** `IMRAD` terpisah atau `IM-RAD` gabungan, ada/tidaknya subbab *Theoretical Background*, batas kata naskah/abstrak, dan bahasa (`id` vs `en`)?
3. **Ketersediaan Rujukan & Angka:** Apakah matriks sitasi (`03_literature_matrix.csv`) dan hasil analisis (`06_analysis_report.md`) sudah siap diikat?

**Pre-Execution Review Gate (Slide 28):** Wajib susun dan diskusikan **Outline Rinci (Prompt b)** terlebih dahulu bersama kritik awal *Devil's Advocate*; tunggu persetujuan sebelum menulis draf penuh di [../_shared/templates/07_manuscript_imrad_template.md](../_shared/templates/07_manuscript_imrad_template.md).

---

## 4. Alur Penulisan Bertahap & Gate Tahap 07

1. **Introduction** (Prompt c + alur 5 langkah Slide 11–12 + anatomi paragraf Slide 20).
2. **Methods** (Prompt e + desain, setting, partisipan, instrumen + validasi, prosedur, analisis, etika — Slide 13–14, tanpa langkah fiktif).
3. **Results** (urutan per RQ, data aktual, tabel/grafik bersih — Slide 15 & 18).
4. **Discussion** (**4 Pilar Slide 17:** Temuan → Interpretasi → Perbandingan teori/studi terdahulu → Implikasi & Keterbatasan).
5. **Conclusion & Acknowledgments**.
6. **Title, Abstract (ditulis PALING AKHIR, 150–250 kata, tanpa sitasi — Slide 22) & Keywords**.
7. **References + Sapuan Anti-Slop** (`bahasa-inti`/`bahasa-peneliti` untuk ID, `academic-humanizer` Layers 1–5 untuk EN).
8. **Gate `[PASS]` ke Tahap 08:** Naskah lengkap seluruh bagian, zero angka/langkah fiktif, dan bebas slop AI.
