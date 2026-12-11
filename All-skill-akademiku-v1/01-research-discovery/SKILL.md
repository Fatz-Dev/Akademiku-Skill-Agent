---
name: research-discovery
description: "Tahap 01 AI Research & Academic Writing Workflow: menemukan masalah penelitian nyata, memetakan fenomena lapangan, mengeksplorasi peluang riset, dan merumuskan kandidat ide topik spesifik. Mengintegrasikan verbatim Prompt Brainstorming PPT (Slide 26), serta memadukan penuh tanpa ringkasan scientific-brainstorming, deep-research (Socratic 5-layer & FINER), scientific-critical-thinking, dan science-overview. Triggers: tahap 01, research discovery, cari ide penelitian, cari topik skripsi, identifikasi masalah penelitian, fenomena penelitian, brainstorming topik riset."
metadata:
  version: "2.0.0"
  stage: "01"
  next_stage: "02-research-feasibility"
  integrated_skills:
    - scientific-brainstorming
    - deep-research
    - scientific-critical-thinking
    - science-overview
---

# Tahap 01 — Research Discovery

Membantu peneliti pemula maupun berpengalaman menemukan **masalah penelitian nyata** dan **kandidat topik spesifik yang teruji secara kritis** sebelum masuk ke uji kelayakan.

> [!IMPORTANT] **Aturan Keras Tahap 01**
> 1. **Ide AI Bukan Bukti Tren/Gap (Slide 26):** Ide yang dihasilkan adalah **hipotesis penelusuran (*discovery leads*)**, BUKAN bukti bahwa tren atau gap benar-benar ada. Pembuktian wajib lewat literatur nyata di Tahap 03.
> 2. **Non-Generation Socratic Boundary (`deep-research`):** Jika peneliti memilih mode eksplorasi terbimbing (`socratic`), jangan langsung membuang kandidat jadi di giliran pertama; tuntun melalui pertanyaan lapisan 1–5 kecuali peneliti secara eksplisit meminta usulan kandidat (emit `[SOCRATIC-NON-GENERATION-EXIT: explicit_user_request]` sebelum menampilkan ide AI).
> 3. **Anti-Sycophancy:** Tolak topik terlalu luas (*"Pembelajaran Matematika di Sekolah"*, Slide 22) dan tantang asumsi populer tanpa mekanisme ilmiah.
> 4. **Zero Hallucination:** Dilarang mengutip studi atau statistik dari ingatan; tandai asumsi tren dengan `[HIPOTESIS TREN — PERLU VERIFIKASI LITERATUR DI TAHAP 03]`.

---

## 1. Paduan Skill Asli Terintegrasi (Wajib Baca & Terapkan Tanpa Meringkas)

1. **`scientific-brainstorming` (Utuh):** [../_integrated_skills/scientific-brainstorming/SKILL.md](../_integrated_skills/scientific-brainstorming/SKILL.md) dan [brainstorming_methods.md](../_integrated_skills/scientific-brainstorming/references/brainstorming_methods.md) — terapkan 5 fase lengkap (*Understanding Context → Divergent Exploration → Connection Making → Critical Evaluation → Synthesis*), teknik *Cross-Domain Analogies, Assumption Reversal, Scale Shifting, Constraint Removal/Addition, Interdisciplinary Fusion, SCAMPER, Six Thinking Hats, Morphological Analysis, TRIZ, Biomimicry*, serta aturan interaksi (*"scientist should be doing at least 50% of the talking"*).
2. **`deep-research` (Utuh):** [../_integrated_skills/deep-research/SKILL.md](../_integrated_skills/deep-research/SKILL.md) beserta [socratic_mode_protocol.md](../_integrated_skills/deep-research/references/socratic_mode_protocol.md), [socratic_questioning_framework.md](../_integrated_skills/deep-research/references/socratic_questioning_framework.md), [socratic_mentor_agent.md](../_integrated_skills/deep-research/agents/socratic_mentor_agent.md), dan [research_question_agent.md](../_integrated_skills/deep-research/agents/research_question_agent.md) (penilaian **FINER**: *Feasible, Interesting, Novel, Ethical, Relevant*).
3. **`scientific-critical-thinking` (Utuh):** [../_integrated_skills/scientific-critical-thinking/SKILL.md](../_integrated_skills/scientific-critical-thinking/SKILL.md) dan [logical_fallacies.md](../_integrated_skills/scientific-critical-thinking/references/logical_fallacies.md) untuk menantang argumen sirkular dan *appeal to popularity*.
4. **`science-overview` (Utuh):** [../_integrated_skills/science-overview/SKILL.md](../_integrated_skills/science-overview/SKILL.md) bila topik berada di domain sains terapan (Genomik, Biologi Struktural, Kimia, MS, Literatur Ilmiah).

---

## 2. Prompt Resmi PPT yang Diterapkan di Tahap Ini (Slide 26 — Verbatim)

### Prompt (a) — Mencari Ide Awal / Brainstorming
**English:**
```text
Identify current research trends in the topic [your topic] based on publications from the last five years. Provide 5 recent research ideas in the field of [your field] that are relevant to [specific theme], and explain the reasons for their relevance.
```

**Bahasa Indonesia:**
```text
Identifikasi tren penelitian terkini dalam topik [topik Anda] berdasarkan publikasi 5 tahun terakhir. Berikan 5 ide penelitian terbaru dalam bidang [bidang Anda] yang relevan dengan [tema spesifik], sertakan alasan relevansinya.
```

> **Arahan Lanjutan Slide 26:** *"Selanjutnya, kumpulkan data penelitian lalu analisis data. Jangan memalsukan data."*

---

## 3. Pertanyaan Diagnostik Mendalam & Pre-Execution Review Gate

### Pertanyaan Diagnostik (Pemula vs Peneliti Berpengalaman)
- **Pemula:** (1) Fenomena/kegagalan nyata apa yang terjadi di kelas/lapangan? (2) Bukti awal apa yang Anda lihat (skor diagnostik, observasi, laporan)? (3) Siapa populasi & konteks lokasi yang realistis dijangkau? (4) Arketipe mana yang sesuai (*Original Research, CAR/PTK, R&D, Narrative Review, SLR*)?
- **Peneliti Berpengalaman:** (1) Masalah inti apa yang sedang Anda pegang dan asumsi kausal apa di baliknya? (2) Data pendahuluan atau studi pemicu apa yang sudah ada? (3) Jika hasil studi nanti nol/negatif, di mana nilai ilmiahnya tetap bertahan?

### Pre-Execution Review Gate
Sajikan [../_shared/templates/pre_execution_review_template.md](../_shared/templates/pre_execution_review_template.md) yang memisahkan **Topik vs Masalah vs Dugaan Gap vs Kontribusi Awal** (Slide 08), memaparkan kritik awal *Devil's Advocate*, dan meminta persetujuan pengguna sebelum menyusun daftar kandidat topik.

---

## 4. Alur Eksekusi, Artefak & Gate Tahap 01

1. Jalankan dialog *Socratic 5-Layer* (`Clarification → Assumption Probing → Evidence/Reasoning → Viewpoint/Perspective → Implication/Consequence`) atau eksplorasi divergen (`scientific-brainstorming` + Prompt a PPT).
2. Evaluasi tiap kandidat topik dengan skor **FINER** dan tantangan *Devil's Advocate* (ancaman klise, penjelasan alternatif, uji *"So what?"*).
3. Simpan ke `01_topic_discovery.md` ([../_shared/templates/01_topic_discovery.md](../_shared/templates/01_topic_discovery.md)).
4. **Gate `[PASS]` ke Tahap 02:** Minimal 1 masalah nyata terumuskan + 1–2 kandidat topik dipilih pengguna untuk diuji kelayakannya.
