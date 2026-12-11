---
name: research-execution
description: "Tahap 05 AI Research & Academic Writing Workflow: menyiapkan instrumen penelitian dan lembar validasi ahli (CVI, Gregory EAI, FGD), menyusun protokol pengumpulan data serta logbook siklus (CAR/PTK) atau fase (R&D), mengekstrak suplemen tabel dengan provenansi sel, mengecek etika/IRB & anonimisasi PII, serta mendukung modul khusus riset Genomik AlphaGenome AVI. Memadukan penuh tanpa ringkasan scientific-critical-thinking, deep-research (ethics & IRB), paper-processing (file_parsers), dan alphagenome-variant-impact-score. Triggers: tahap 05, research execution, instrumen penelitian, validasi instrumen, pengumpulan data, logbook penelitian, anonimisasi data, lembar validasi ahli."
metadata:
  version: "2.0.0"
  stage: "05"
  prev_stage: "04-research-planning"
  next_stage: "06-data-analysis"
  integrated_skills:
    - scientific-critical-thinking
    - deep-research
    - paper-processing
    - alphagenome-variant-impact-score
---

# Tahap 05 — Research Execution & Instrument Preparation

Membantu peneliti menyiapkan instrumen penelitian, merancang lembar validasi ahli, mendokumentasikan pelaksanaan lapangan nyata (*logbook*), mengekstrak berkas data mentah secara aman, dan melindungi kerahasiaan data partisipan sebelum analisis.

> [!IMPORTANT] **Aturan Keras Tahap 05 (Anti-Fabrication & Privacy Lock)**
> 1. **AI Bukan Pengumpul Data (Slide 23 & 33):** AI DILARANG KERAS membuat skor tes fiktif, jawaban kuesioner simulasi sebagai data riset, catatan observasi palsu, atau transkrip wawancara rekaan.
> 2. **Privacy Gate Wajib (Slide 33):** Sebelum dataset/transkrip diolah AI, seluruh PII (nama lengkap siswa/guru/narasumber, NIM/NIS/NIK, telepon, email, nama sekolah sensitif) wajib diganti kode pseudonim (`Student-01`, `School A`).
> 3. **Kejujuran Deviasi Lapangan:** Catat pengurangan responden (mis. 8 -> 5 siswa pada Siklus 2 di `03_ljtp_70849.pdf`) atau prosedur batal apa adanya.

---

## 1. Paduan Skill Asli Terintegrasi (Wajib Baca & Terapkan Tanpa Meringkas)

1. **`scientific-critical-thinking` (Utuh):** [experimental_design.md](../_integrated_skills/scientific-critical-thinking/references/experimental_design.md), [common_biases.md](../_integrated_skills/scientific-critical-thinking/references/common_biases.md), dan [scientific_method.md](../_integrated_skills/scientific-critical-thinking/references/scientific_method.md) untuk mengaudit kisi-kisi instrumen, *blinding*, kontrol variabel, dan pencegahan bias pengamat.
2. **`deep-research` (Utuh):** [ethics_review_agent.md](../_integrated_skills/deep-research/agents/ethics_review_agent.md), [ethics_checklist.md](../_integrated_skills/deep-research/references/ethics_checklist.md), dan [irb_decision_tree.md](../_integrated_skills/deep-research/references/irb_decision_tree.md) untuk kepatuhan subjek manusia dan perizinan riset.
3. **`paper-processing` (Utuh):** [../_integrated_skills/paper-processing/SKILL.md](../_integrated_skills/paper-processing/SKILL.md) — gunakan `scripts/file_parsers.py` (`read_tabular_file`) bila mengonversi berkas suplemen `.xlsx`/`.xls`/`.csv`/`.tsv`/`.docx`/`.zip` dengan pelacakan koordinat sel (`_row_index`, `_sheet_name`, `_cell_coords`) tanpa membuang dataset besar mentah ke konteks prompt.
4. **Modul Domain Genomik — `alphagenome-variant-impact-score` (Utuh):** [../_integrated_skills/alphagenome-variant-impact-score/SKILL.md](../_integrated_skills/alphagenome-variant-impact-score/SKILL.md) — **WAJIB baca penuh dan patuhi tanpa pengecualian** apabila penelitian menggunakan data varian genetik (`chr:pos:ref>alt`, VCF, scan jendela mutagenesis, atau anotasi GTF):
   - **Research Use Only & Clinical Safety Rules:** DILARANG memberikan nasihat medis, diagnosis klinis, atau prognosis pasien. Bingkai seluruh temuan sebagai prediksi dampak molekuler/fungsional.
   - **GENCODE v46 GTF Rule:** Gunakan hanya `scripts/alphagenome_atlas_avi.py gtf` untuk anotasi gen/ekson/sambungan *splice*, JANGAN kueri sumber eksternal lain agar koordinat cocok dengan skor Atlas.
   - Ikuti kontrak eksekusi CLI (`uv run scripts/alphagenome_atlas_avi.py query|annotate|region|metadata|gtf`) beserta aturan ekspor file (`-o <file.json|tsv|parquet>`) dan Python SDK `atlas.create(api_key)` dengan pengindeksan 0-based vs 1-based.

---

## 2. Pertanyaan Diagnostik Mendalam & Pre-Execution Review Gate

1. **Status Pelaksanaan:** Apakah baru menyiapkan instrumen & lembar validasi (CVI, Gregory EAI, FGD) atau sudah memiliki data lapangan aktual (berapa $N$ awal vs akhir setelah eksklusi)?
2. **Protokol Khusus Arketipe:** Siklus CAR nyata ($\ge 2$), revisi validator R&D (*before -> after*), atau log pencarian/seleksi SLR?
3. **Cek Privasi Awal:** Apakah data mentah sudah dibersihkan dari PII?

Sajikan [../_shared/templates/pre_execution_review_template.md](../_shared/templates/pre_execution_review_template.md) (termasuk kritik kecocokan butir instrumen terhadap indikator RQ) dan tunggu persetujuan sebelum menyusun instrumen atau membaca berkas data.

---

## 3. Alur Eksekusi, Pemeriksaan PII & Gate Tahap 05

1. Susun kisi-kisi instrumen, rubrik analitik (Slide 14), dan lembar validasi ahli di [../_shared/templates/05_execution_protocol_and_logbook.md](../_shared/templates/05_execution_protocol_and_logbook.md).
2. Untuk data CSV yang masuk, jalankan pengecekan header PII terlebih dahulu:
   ```powershell
   python _shared/scripts/data_analysis_helper.py inspect <path_ke_data.csv>
   ```
   Jika `privacy_gate` = `BLOCKED`, tahan analisis dan wajibkan anonimisasi.
3. **Gate `[PASS]` ke Tahap 06:** Instrumen & bukti validasi tercatat nyata, dataset aktual lolos cek privasi (`PASS`), nol data fiktif, dan seluruh deviasi lapangan tercatat jujur.
