# Bank Prompt Lengkap & Arahan Resmi PPT (Slides 23–34) + Wrapper Anti-Halusinasi

Seluruh prompt dan arahan dari materi *Penyusunan Artikel Ilmiah* (Slide 23–34) ditempatkan secara utuh (verbatim, tanpa ringkasan) di sini sekaligus disematkan langsung di `SKILL.md` tiap tahap yang sesuai.

---

## Peta Penempatan Prompt & Arahan PPT di Paket Skill

| Materi / Prompt PPT | Slide | Ditempatkan Langsung Di |
|---|---|---|
| Peran & Batas AI + Kriteria Penerimaan AI | Slide 23–24 | `00-ai-research-orchestrator`, `_shared/references/ai_ethics_and_guardrails.md` |
| Tabel Optimasi Alat AI per Tahap Penulisan | Slide 25 | `00-ai-research-orchestrator`, `_shared/references/prompt_patterns_bilingual.md` |
| **Prompt (a)** Mencari Ide Awal / Brainstorming (EN + ID) | Slide 26 | `01-research-discovery/SKILL.md` |
| **Prompt (b)** Struktur Paper Scopus-Indexed (EN + ID) | Slide 27 | `04-research-planning/SKILL.md` & `07-academic-writing/SKILL.md` |
| Arahan Iterasi Tinjauan Kerangka Pendahuluan | Slide 28 | `04-research-planning/SKILL.md` & `07-academic-writing/SKILL.md` |
| **Prompt (c)** Menulis Pendahuluan / State of the Art (EN + ID) | Slide 29 | `07-academic-writing/SKILL.md` |
| **Prompt (d)** Membaca Artikel / Review IMRD (EN + ID) | Slide 30 | `03-literature-review/SKILL.md` |
| **Prompt (e)** Menulis Draft Metode (EN + ID) | Slide 31 | `07-academic-writing/SKILL.md` |
| **Prompt (f)** Membaca Data & Anomali (ID + EN) | Slide 32 | `06-data-analysis/SKILL.md` |
| Penyalahgunaan AI & 5 Risiko Utama | Slide 33 | Semua tahap (`00`–`08`), `_shared/references/ai_ethics_and_guardrails.md` |
| Deklarasi Transparansi Penggunaan AI | Slide 34 | `08-quality-control-publication/SKILL.md`, `_shared/templates/08_qc_audit_and_declaration.md` |

---

## Slide 25 — Tabel Optimasi Alat AI per Tahap (`Table optimasi`)

| Tahap (Slide 25) | Peran AI | Contoh Tool di Materi | Padanan di Paket Skill Ini |
|---|---|---|---|
| **Ide Topik** | Rekomendasi tren riset | Claude, ChatGPT, Perplexity, Scholar GPT | Tahap 01 (`01-research-discovery`) |
| **Literatur** | Ringkasan & kata kunci | Elicit, SciSpace, Scite.ai, Perplexity, Connected Papers, Consensus | Tahap 03 + `_integrated_skills/paper-lookup`, `literature-search-*`, `paper-finder`, `paper-processing` |
| **Kerangka** | Outline sistematis | ChatGPT, Gemini, Julius | Tahap 04 (`04-research-planning`) & Tahap 07 |
| **Draft Awal** | Parafrasa & kalimat awal | ChatGPT, Claude, Quillbot | Tahap 07 + `_integrated_skills/bahasa-peneliti`, `academic-humanizer` |
| **Pengolahan Data** | Melakukan pengolahan data numerik (terbatas) | Julius, NumPy, SciPy, Pandas | Tahap 06 + `_shared/scripts/data_analysis_helper.py` (NumPy/SciPy/Matplotlib) |
| **Membaca Data** | Membaca analisis data | SciSpace, Julius, ChatGPT | Tahap 06 (`Prompt f`) |
| **Interpretasi Data** | Membantu menerjemahkan hasil analisis data/temuan riset | Julius, SciSpace, Claude | Tahap 06 & Tahap 07 (4 Pilar Discussion) |
| **Draft Awal IMRaD** | Membantu menuliskan draft awal (mentah) pada setiap section IMRaD | Julius, Claude, ChatGPT, JenniAI | Tahap 07 (`07-academic-writing`) |
| **Penyuntingan** | Grammar & gaya bahasa | Grammarly, DeepL | Tahap 07 & 08 + `bahasa-inti`, `bahasa-peneliti`, `academic-humanizer` |
| **Cek Plagiat** | Orisinalitas | Turnitin, iThenticate | Tahap 08 + `_integrated_skills/academic-pipeline/references/plagiarism_detection_protocol.md` + pengingat Turnitin eksternal |

*(Syarat wajib dari Slide 25: verifikasi, pemahaman penulis, tidak merekayasa data/referensi, dan sesuai kebijakan jurnal.)*

---

## Prompt (a) — Mencari Ide Awal / Brainstorming (Slide 26 -> Tahap 01)

**English:**
```text
Identify current research trends in the topic [your topic] based on publications from the last five years. Provide 5 recent research ideas in the field of [your field] that are relevant to [specific theme], and explain the reasons for their relevance.
```

**Bahasa Indonesia:**
```text
Identifikasi tren penelitian terkini dalam topik [topik Anda] berdasarkan publikasi 5 tahun terakhir. Berikan 5 ide penelitian terbaru dalam bidang [bidang Anda] yang relevan dengan [tema spesifik], sertakan alasan relevansinya.
```

> **Arahan Lanjutan Slide 26:** *"Selanjutnya, kumpulkan data penelitian lalu analisis data. Jangan memalsukan data."* Ide yang dihasilkan diperlakukan sebagai **kandidat penelusuran** untuk diuji di Tahap 02 dan diverifikasi literatur nyatanya di Tahap 03.

---

## Prompt (b) — Struktur Paper (Slide 27 & 28 -> Tahap 04 & Tahap 07)

**English:**
```text
Act as a research advisor. Create a well-structured outline for this paper [insert the topic]. Here is what I want to write about: [insert idea]. Help me structure the paper for Scopus-indexed journal. The structure consists of Introduction, Theoretical Background, Purpose of the study, Method, Findings, Discussion and Conclusion. For each section, please suggest key points, transitions, and logical flow to improve coherence and say explicitly what I should write in every section.
```

**Bahasa Indonesia:**
```text
Bertindaklah sebagai research advisor. Buatlah kerangka yang terstruktur dengan baik untuk paper ini [masukkan topik]. Berikut adalah ide yang ingin saya tulis: [masukkan ide]. Bantu saya menyusun paper untuk jurnal yang terindeks Scopus. Struktur yang digunakan terdiri dari: Pendahuluan, Landasan Teori, Tujuan Penelitian, Metode, Temuan, Diskusi, dan Kesimpulan. Untuk setiap bagian, sarankan poin-poin utama, transisi, dan alur logis untuk meningkatkan koherensi, serta jelaskan secara eksplisit apa yang harus saya tulis di setiap bagian.
```

**Arahan Slide 28 — Iterasi Meninjau Kerangka Pendahuluan:**
```text
Jika cocok, lanjutkan menulis bagian pendahuluan dengan outline ini. Jika tidak, lakukan penyesuaian sampai cocok (iterasi berulang).
```

---

## Prompt (c) — Menulis Pendahuluan / Draft Awal (Slide 29 -> Tahap 07)

**English:**
```text
Act as a journal editor. Create a well-structured introduction, that emphasize the state of the art. Here is what I want to write about: [insert idea].
```

**Bahasa Indonesia:**
```text
Bertindaklah sebagai editor sebuah jurnal ilmiah. Buatlah pendahuluan yang terstruktur dengan baik dan menekankan state of the art. Berikut adalah outline pendahuluan yang ingin saya tulis: [masukkan ide].
```

---

## Prompt (d) — Membaca Artikel (Slide 30 -> Tahap 03)

**English:**
```text
[Upload the paper]. Review this paper. Provide the review of each section, focus on the findings/results. Highlight the strength and weakness of Introduction, Method, Result, and Discussion.
```

**Bahasa Indonesia:**
```text
[Unggah Artikel]. Tinjau makalah ini. Tinjau setiap bagian dan fokuslah pada hasil. Soroti kekuatan dan kelemahan dari bagian Pendahuluan, Metode, Hasil, dan Diskusi.
```

---

## Prompt (e) — Menulis Draft Metode (Slide 31 -> Tahap 07)

**English:**
```text
Act as an expert researcher. Write the methods section with a very well-structured format, clear and detailed steps. Use an academic and authoritative tone. The method I have applied is: [describe the method here]
```

**Bahasa Indonesia:**
```text
Bertindaklah sebagai seorang peneliti ahli. Tulislah bagian metode dengan struktur yang sangat baik, jelas dan detail tahapannya. Tonenya akademik, authoritatif. Metode yang telah saya terapkan adalah: {jabarkan disini metode]
```

---

## Prompt (f) — Membaca Data (Slide 32 -> Tahap 06)

**Bahasa Indonesia:**
```text
[Upload Data]. Bertindaklah sebagai seorang analis data ahli. Saya telah memberikan data dalam bentuk [sebut bentuk apa]. Bacalah data tersebut dengan cermat, jelaskan hasilnya dengan bahasa yang mudah dipahami. Jelaskan temuan hasil riset yang diberikan data. temukan pola atau tren yang terlihat, serta identifikasi anomali atau nilai yang mencurigakan. Sajikan analisis secara runtut, jelas, dan berbasis data.
```

**English:**
```text
Please act as an expert data analyst. I have uploaded data in the form of: {specify format — e.g., CSV, Excel table, SQL dump, or pasted table}. Carefully read and examine the dataset. Explain the data structure and summarize the key results in simple, easy-to-understand language. Describe the research findings supported by the data, highlight observable patterns or trends, and identify any anomalies or suspicious values. Present your analysis in a clear, well-structured, and data-driven manner, including concise recommendations or next steps if appropriate. The dataset is attached/ pasted below: {attach or paste data}.
```

---

## Slide 34 — Deklarasi Transparansi Penggunaan AI (Tahap 08)

**Bahasa Indonesia:**
```text
Penulis menggunakan [nama AI dan versi] untuk membantu [tujuan penggunaan]. Seluruh keluaran AI telah diperiksa dan disunting. Penulis bertanggung jawab penuh atas keakuratan dan integritas isi artikel.
```

**English:**
```text
The authors used [AI tool name and version] to assist with [purpose of use]. All AI-generated outputs were reviewed, verified, and edited by the authors. The authors take full responsibility for the accuracy and integrity of the manuscript.
```
