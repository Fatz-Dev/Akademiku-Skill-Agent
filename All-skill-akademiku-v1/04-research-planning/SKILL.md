---
name: research-planning
description: "Tahap 04 AI Research & Academic Writing Workflow: menentukan jurnal tujuan beserta author guidelines, merumuskan judul spesifik, rumusan masalah (RQ), tujuan, batasan ruang lingkup, matriks keselarasan desain metodologi 5 arketipe, dan kerangka paper lengkap menggunakan verbatim Prompt Struktur Paper PPT (Slide 27 & 28). Memadukan penuh tanpa ringkasan deep-research (research_architect, methodology_patterns, EQUATOR, preregistration), scientific-critical-thinking (experimental_design & common_biases), dan academic-paper-reviewer (top_journals & review_criteria_framework). Triggers: tahap 04, research planning, desain penelitian, rumusan masalah, metodologi penelitian, kerangka paper, outline artikel, pilih jurnal target."
metadata:
  version: "2.0.0"
  stage: "04"
  prev_stage: "03-literature-review"
  next_stage: "05-research-execution"
  integrated_skills:
    - deep-research
    - scientific-critical-thinking
    - academic-paper-reviewer
---

# Tahap 04 — Research Planning

Merancang arsitektur penelitian yang kokoh, dapat direplikasi, selaras dengan *Author Guidelines* jurnal target, dan bebas cacat keselarasan `RQ ↔ Desain ↔ Instrumen ↔ Analisis`.

> [!IMPORTANT] **Aturan Keras Tahap 04**
> 1. **Wajib Pelajari Jurnal Tujuan Terlebih Dahulu (Slide 08 & 19):** Tentukan variasi struktur (`IMRAD` terpisah, `IM-RAD` gabungan, atau + *Theoretical Background* sesuai Prompt b), gaya sitasi, dan batas kata sebelum mengunci kerangka.
> 2. **Keselarasan Tak Terputus:** Setiap RQ harus berpasangan persis dengan desain, sampel, instrumen + validasi, dan teknik analisisnya.
> 3. **Dilarang Menyelundupkan Klaim Kausal Tanpa Desain Pendukung:** Studi deskriptif atau tinjauan naratif tidak boleh merumuskan tujuan menguji pengaruh kausal.

---

## 1. Paduan Skill Asli Terintegrasi (Wajib Baca & Terapkan Tanpa Meringkas)

1. **`deep-research` (Utuh):**
   - [research_architect_agent.md](../_integrated_skills/deep-research/agents/research_architect_agent.md) — perancangan paradigma (*positivist / interpretivist / pragmatist*), metode (*quant / qual / mixed*), strategi data, kerangka analitik, kriteria validitas.
   - [methodology_patterns.md](../_integrated_skills/deep-research/references/methodology_patterns.md)
   - [equator_reporting_guidelines.md](../_integrated_skills/deep-research/references/equator_reporting_guidelines.md) (PRISMA, CONSORT, STROBE, SRQR, COREQ, SPIRIT sesuai desain studi)
   - [preregistration_guide.md](../_integrated_skills/deep-research/references/preregistration_guide.md) & templat [preregistration_template.md](../_integrated_skills/deep-research/templates/preregistration_template.md) serta [prisma_protocol_template.md](../_integrated_skills/deep-research/templates/prisma_protocol_template.md).
2. **`scientific-critical-thinking` (Utuh):** [experimental_design.md](../_integrated_skills/scientific-critical-thinking/references/experimental_design.md) & [common_biases.md](../_integrated_skills/scientific-critical-thinking/references/common_biases.md).
3. **`academic-paper-reviewer` (Utuh):** [top_journals_by_field.md](../_integrated_skills/academic-paper-reviewer/references/top_journals_by_field.md) dan [review_criteria_framework.md](../_integrated_skills/academic-paper-reviewer/references/review_criteria_framework.md) (agar desain dan kerangka sejak awal memenuhi kriteria peninjau jurnal bereputasi).

---

## 2. Prompt Resmi PPT yang Diterapkan di Tahap Ini (Slide 27 & 28 — Verbatim)

### Prompt (b) — Struktur Paper (Slide 27)
**English:**
```text
Act as a research advisor. Create a well-structured outline for this paper [insert the topic]. Here is what I want to write about: [insert idea]. Help me structure the paper for Scopus-indexed journal. The structure consists of Introduction, Theoretical Background, Purpose of the study, Method, Findings, Discussion and Conclusion. For each section, please suggest key points, transitions, and logical flow to improve coherence and say explicitly what I should write in every section.
```

**Bahasa Indonesia:**
```text
Bertindaklah sebagai research advisor. Buatlah kerangka yang terstruktur dengan baik untuk paper ini [masukkan topik]. Berikut adalah ide yang ingin saya tulis: [masukkan ide]. Bantu saya menyusun paper untuk jurnal yang terindeks Scopus. Struktur yang digunakan terdiri dari: Pendahuluan, Landasan Teori, Tujuan Penelitian, Metode, Temuan, Diskusi, dan Kesimpulan. Untuk setiap bagian, sarankan poin-poin utama, transisi, dan alur logis untuk meningkatkan koherensi, serta jelaskan secara eksplisit apa yang harus saya tulis di setiap bagian.
```

### Arahan Iterasi Kerangka (Slide 28)
```text
Jika cocok, lanjutkan menulis bagian pendahuluan dengan outline ini. Jika tidak, lakukan penyesuaian sampai cocok (iterasi berulang).
```

---

## 3. Pertanyaan Diagnostik Mendalam & Pre-Execution Review Gate

1. **Jurnal Target & Struktur:** Jurnal spesifik apa yang dituju (SINTA/Scopus) dan format strukturnya (`IMRAD`, `IM-RAD`, atau + `Theoretical Background` seperti Prompt b)?
2. **Arketipe & Rancangan:** Rancangan spesifik dari 5 arketipe ([../_shared/references/article_archetypes_rubric.md](../_shared/references/article_archetypes_rubric.md)) yang dipilih?
3. **Variabel, Instrumen & Sampel:** Definisi operasional, ukuran sampel ($N$) & teknik sampling, serta strategi kontrol perancu?
4. **Peneliti Berpengalaman (Skripsi/Riset Berjalan):** Adakah ketidaksesuaian antara RQ awal dengan data aktual yang sudah telanjur diambil di lapangan? (Jika ada, selaraskan RQ secara jujur, jangan memanipulasi data.)

Sajikan [../_shared/templates/pre_execution_review_template.md](../_shared/templates/pre_execution_review_template.md) beserta kritik *Devil's Advocate* atas rancangan sebelum menyusun rencana penuh.

---

## 4. Alur Eksekusi, Artefak & Gate Tahap 04

1. Rumuskan **Judul Kerja Spesifik (Slide 22)**, **1–3 RQ**, **Tujuan**, dan **Batasan Ruang Lingkup** + **Matriks Keselarasan** di [../_shared/templates/04_research_plan.md](../_shared/templates/04_research_plan.md).
2. Lengkapi detail arketipe + pedoman pelaporan EQUATOR/PRISMA/preregistrasi (bila relevan).
3. Susun **Outline Paper Sistematis** menggunakan **Prompt (b) verbatim** di atas, lalu jalankan iterasi review bersama peneliti (Slide 28) hingga cocok.
4. **Gate `[PASS]` ke Tahap 05:** Pedoman jurnal tercatat, matriks keselarasan utuh tanpa celah logika, rencana etika/anonimisasi siap, dan outline disetujui peneliti.
