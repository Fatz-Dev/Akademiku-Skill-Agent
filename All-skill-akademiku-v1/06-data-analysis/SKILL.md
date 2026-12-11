---
name: data-analysis
description: "Tahap 06 AI Research & Academic Writing Workflow: membaca struktur dataset, pola, tren, dan anomali menggunakan verbatim Prompt Membaca Data PPT (Slide 32), menjalankan uji statistik reproduktif via Python, membuat tabel & grafik beraksesibilitas tinggi bebas screenshot, serta memisahkan fakta Results vs interpretasi Discussion tanpa falsifikasi. Memadukan penuh tanpa ringkasan scientific-critical-thinking (statistical_pitfalls), deep-research (meta_analysis, risk_of_bias), academic-paper-reviewer (statistical_reporting_standards), antislop-human (WCAG contrast-check), dan alphagenome-variant-impact-score (AVI & co-plotting). Triggers: tahap 06, data analysis, analisis data, olah data statistik, uji normalitas, anova, ancova, t-test, n-gain, interpretasi data, buat grafik penelitian."
metadata:
  version: "2.0.0"
  stage: "06"
  prev_stage: "05-research-execution"
  next_stage: "07-academic-writing"
  integrated_skills:
    - scientific-critical-thinking
    - deep-research
    - academic-paper-reviewer
    - antislop-human
    - alphagenome-variant-impact-score
---

# Tahap 06 — Data Analysis & Evidence Synthesis

Membantu peneliti memeriksa, mengolah secara reproduktif, memvisualisasikan dengan aksesibilitas tinggi, dan menafsirkan **data aktual** tanpa rekayasa angka.

> [!IMPORTANT] **Aturan Keras Tahap 06 (Anti-Falsification & Reproducibility)**
> 1. **Nol Rekayasa Angka (Slide 15 & 33):** Dilarang mengubah angka, membuang pencilan secara diam-diam agar $p < 0.05$, atau menyembunyikan hasil tidak signifikan.
> 2. **Hitung dengan Skrip, Bukan Estimasi Mental:** Untuk data numerik (CSV/tabel), wajib jalankan Python (`_shared/scripts/data_analysis_helper.py` atau skrip terdokumentasi) dan laporkan angka persis keluaran skrip.
> 3. **Privacy Gate:** Tolak dataset yang masih mengandung PII (nama/email/NIM/NIS); kembalikan ke Tahap 05.
> 4. **Pisahkan Fakta vs Tafsir (Slide 18):** Fakta data masuk *Results*; interpretasi makna masuk *Discussion Seeds* secara terpisah.

---

## 1. Paduan Skill Asli Terintegrasi (Wajib Baca & Terapkan Tanpa Meringkas)

1. **`scientific-critical-thinking` (Utuh):** [statistical_pitfalls.md](../_integrated_skills/scientific-critical-thinking/references/statistical_pitfalls.md) ($p$-value misuse, multiple comparisons, small sample power, effect sizes, correlation vs causation, regression traps), [evidence_hierarchy.md](../_integrated_skills/scientific-critical-thinking/references/evidence_hierarchy.md), dan [logical_fallacies.md](../_integrated_skills/scientific-critical-thinking/references/logical_fallacies.md).
2. **`academic-paper-reviewer` (Utuh):** [statistical_reporting_standards.md](../_integrated_skills/academic-paper-reviewer/references/statistical_reporting_standards.md) (standar pelaporan APA 7.0 untuk uji parametrik/non-parametrik, regresi, SEM, serta daftar *red flags*).
3. **`deep-research` (Utuh):** [meta_analysis_agent.md](../_integrated_skills/deep-research/agents/meta_analysis_agent.md), [risk_of_bias_agent.md](../_integrated_skills/deep-research/agents/risk_of_bias_agent.md) (RoB 2 & ROBINS-I), dan [systematic_review_toolkit.md](../_integrated_skills/deep-research/references/systematic_review_toolkit.md) (I² heterogeneity, GRADE) bila riset berupa SLR/Meta-analisis.
4. **`antislop-human` (Utuh — Aksesibilitas Visual & Grafik):** [../_integrated_skills/antislop-human/SKILL.md](../_integrated_skills/antislop-human/SKILL.md) beserta skrip [contrast-check.py](../_integrated_skills/antislop-human/contrast-check.py) dan [WCAG.md](../_integrated_skills/antislop-human/references/WCAG.md):
   - Verifikasi rasio kontras warna teks ($\ge 4.5:1$ normal, $\ge 3:1$ teks besar) dan elemen grafik non-teks ($\ge 3:1$, WCAG 1.4.11) menggunakan `contrast-check.py` (jangan mengira-ngira kontras dengan mata — *anti Grey-on-Grey Hallucination*).
   - Terapkan larangan *Color-Only Feedback*: setiap perbedaan seri grafik wajib disertai label angka, pola arsir/garis, atau penanda bentuk.
5. **`alphagenome-variant-impact-score` (Utuh — Bila Data Genomik):** [../_integrated_skills/alphagenome-variant-impact-score/SKILL.md](../_integrated_skills/alphagenome-variant-impact-score/SKILL.md) — terapkan interpretasi skor AVI Phred (`>=40` Top 0.01% s.d. `<10` Bottom 90%), ko-plot wajib *splicing* + ekspresi RNA-seq kontinu, serta **Mandatory Atlas Deep-Linking** ke AlphaGenome Atlas untuk setiap varian yang dibahas.

---

## 2. Prompt Resmi PPT yang Diterapkan di Tahap Ini (Slide 32 — Verbatim Lengkap)

### Prompt (f) — Membaca Data
**Bahasa Indonesia:**
```text
[Upload Data]. Bertindaklah sebagai seorang analis data ahli. Saya telah memberikan data dalam bentuk [sebut bentuk apa]. Bacalah data tersebut dengan cermat, jelaskan hasilnya dengan bahasa yang mudah dipahami. Jelaskan temuan hasil riset yang diberikan data. temukan pola atau tren yang terlihat, serta identifikasi anomali atau nilai yang mencurigakan. Sajikan analisis secara runtut, jelas, dan berbasis data.
```

**English:**
```text
Please act as an expert data analyst. I have uploaded data in the form of: {specify format — e.g., CSV, Excel table, SQL dump, or pasted table}. Carefully read and examine the dataset. Explain the data structure and summarize the key results in simple, easy-to-understand language. Describe the research findings supported by the data, highlight observable patterns or trends, and identify any anomalies or suspicious values. Present your analysis in a clear, well-structured, and data-driven manner, including concise recommendations or next steps if appropriate. The dataset is attached/ pasted below: {attach or paste data}.
```

---

## 3. Pertanyaan Diagnostik Mendalam & Pre-Execution Review Gate

1. **Bentuk & Keutuhan Data:** Format berkas (CSV/XLSX/SPSS/transkrip/VCF) dan status *missing values* / data tidak lengkap?
2. **Skala Pengukuran & Prasyarat:** Apakah data berskala nominal/ordinal (Likert mentah vs interval MSI/Rasch) atau rasio, dan apakah normalitas/homogenitas sudah dicek?
3. **Pemetaan RQ:** Kolom atau tema mana yang menjawab RQ1, RQ2, dst.? *(Slide 15: hasil disajikan menurut urutan RQ.)*

Sajikan [../_shared/templates/pre_execution_review_template.md](../_shared/templates/pre_execution_review_template.md) beserta peringatan *Statistical Pitfalls* dan tunggu konfirmasi sebelum menjalankan skrip atau analisis penuh.

---

## 4. Alur Eksekusi, Skrip Reproduksi & Gate Tahap 06

1. **Inspeksi & Cek Privasi:** `python _shared/scripts/data_analysis_helper.py inspect <dataset_anon.csv>`
2. **Uji Statistik Reproduktif (`_shared/scripts/data_analysis_helper.py`):**
   - `compare` (Shapiro-Wilk/KS + Levene + Independent/Welch t-test + Mann-Whitney U + Cohen's $d$ + N-Gain + grafik PNG aman buta warna)
   - `paired` (Paired t-test + Wilcoxon + Cohen's $d_z$ + N-Gain)
   - `ancova` ($F$, $p$, partial $\eta^2$)
   - `reliability` (Cronbach's Alpha)
3. **Verifikasi Kontras Palet Grafik (`antislop-human`):**
   ```powershell
   python _integrated_skills/antislop-human/contrast-check.py "#0072B2" "#FFFFFF"
   ```
4. **Penyajian Hasil & Pemisahan:** Susun tabel Markdown rapi (BUKAN *screenshot* SPSS mentah!) dan pisahkan fakta *Results* vs *Discussion Seeds* di [../_shared/templates/06_analysis_report.md](../_shared/templates/06_analysis_report.md).
5. **Gate `[PASS]` ke Tahap 07:** Semua angka cocok 100% dengan skrip/dataset aktual, uji prasyarat & *effect size* tercantum, visual terverifikasi kontrasnya, dan *Results* bersih dari spekulasi.
