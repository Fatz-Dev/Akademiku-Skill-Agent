# Skenario Routing Detail untuk Mother Skill (`All-skill/SKILL.md`)

Panduan ini berisi contoh keputusan diagnosis 5 sumbu, *Prerequisite Back-Check*, kritik awal *Devil's Advocate*, dan rute eksekusi persis untuk 7 skenario pengguna nyata.

---

## Skenario 1 — Orang Awam / Pemula (Progres 0%–15%)
**Input tipikal:** *"Saya mahasiswa semester akhir pendidikan IPA, masih bingung mau meneliti apa, belum punya judul atau data."*
- **Estimasi Progres:** `~0%` (Pemula *From-Scratch*).
- **Pertanyaan Diagnostik Tajam:**
  1. Fenomena nyata/kesulitan siswa atau guru apa yang pernah Anda lihat langsung saat observasi/magang?
  2. Apakah Anda lebih mampu melakukan pengajaran di kelas (Eksperimen / CAR), membuat produk/media ajar (R&D), atau mengkaji literatur (SLR/Narrative Review)?
  3. Lokasi/populasi mana yang realistis dijangkau dan diberi izin dalam waktu riset Anda?
- **Pre-Execution Review & Kritik Awal:** Tolak judul umum; pisahkan **Topik vs Masalah vs Gap vs Kontribusi** (Slide 08).
- **Rute Eksekusi Berurutan:**
  `01-research-discovery` (Prompt `a` + `scientific-brainstorming` + `deep-research` *Socratic 5-Layer*) → `02-research-feasibility` (`GO/NARROW/PIVOT`) → `03-literature-review` (pencarian berprovenansi + 4 Gap + Novelty) → `04` → `05` → `06` → `07` → `08`.

---

## Skenario 2 — Peneliti Setengah Jadi (Progres ~50%: Sudah di Tahap Writing)
**Input tipikal:** *"Penelitian saya sudah 50%, data tes sudah terkumpul, saya sudah tulis draf pendahuluan, sekarang tolong langsung bantu tulis bagian Hasil dan Pembahasan (Tahap 07)."*
- **Estimasi Progres:** `~50%` (Melanjutkan Riset Berjalan — Masuk di *Mid-Entry*).
- **Prerequisite Back-Check Wajib (Jangan Langsung Menulis!):**
  1. **Cek Privasi (PII):** Apakah file dataset sudah dianonimkan? *(Jalankan `data_analysis_helper.py inspect` — jika ada `nama`/`email`/`nim`, status `BLOCKED` di Tahap 05.)*
  2. **Cek Perhitungan Data Aktual:** Apakah angka statistik (normalitas, homogenitas, uji hipotesis, *effect size*, N-Gain) sudah dihitung lewat skrip/perhitungan valid di Tahap 06? *(Jika baru data mentah CSV, wajib singgah dulu ke `06-data-analysis` memakai Prompt `f` + `data_analysis_helper.py` sebelum boleh menulis *Results* di Tahap 07!)*
  3. **Cek Keselarasan Desain vs Klaim (`04`):** Apakah rumusan masalah, desain, dan instrumen di draf pendahuluan cocok dengan data yang dikumpulkan? *(Tolak jika desain deskriptif mau mengklaim efektivitas kausal.)*
  4. **Cek Sitasi (`03`):** Apakah sumber untuk pembanding di *Discussion* sudah ada dari pengguna/API nyata? *(Jika belum, pasang `[RUJUKAN DIPERLUKAN]` — dilarang mengarang.)*
- **Rute Eksekusi:**
  - *Jika data masih mentah:* Audit singkat (`04`/`05` PII check) → **`06-data-analysis`** (hitung statistik & buat grafik aman buta warna) → **`07-academic-writing`** (Results per RQ + 4 Pilar Discussion + Abstrak terakhir) → **`08-quality-control-publication`**.
  - *Jika analisis sudah terverifikasi & bebas PII:* **`07-academic-writing`** (Audit outline Slide 28 → lengkapi naskah dengan anti-slop ID/EN) → **`08-quality-control-publication`**.

---

## Skenario 3 — Penelitian Research & Development (R&D Berbasis Produk)
**Input tipikal:** *"Saya meneliti pengembangan e-modul/media/instrumen asesmen berbasis PjBL/STEM (R&D)."*
- **Estimasi Progres & Gerbang Kematangan Produk (*R&D Product Gate*):**
  Mother Skill wajib bertanya pada tahap mana produk saat ini berada:
  - **Kondisi 3A (Baru Ide Produk — 10%):** Belum ada model R&D & prototipe produk.
    → Rute: `01`/`02` → **`04-research-planning`** (tetapkan model: 4D Thiagarajan / Plomp / ADDIE / Churches, dan batasan: apakah sampai uji efektivitas atau berhenti di validitas/kepraktisan seperti `06_jipi_70941.pdf`) → **`05-research-execution`** (kisi-kisi & lembar validasi ahli).
  - **Kondisi 3B (Produk Sudah Dibuat, Belum Divalidasi Ahli — 40%):** Prototipe ada, belum ada skor validator.
    → **Tahan dari Tahap 07!** Rute ke **`05-research-execution`** untuk menyiapkan rubrik validasi (CVI / Aiken's V / Gregory EAI / FGD), catatan revisi *before–after*, dan uji coba kepraktisan lapangan.
  - **Kondisi 3C (Produk Sudah Divalidasi Ahli & Diuji Kepraktisan, Belum Uji Efektivitas — 60%):**
    → Rute ke **`06-data-analysis`** (rekap skor validator, reliabilitas, persentase kepraktisan) → **`07-academic-writing`** dengan **Kunci Klaim Ketat:** boleh menyimpulkan produk *valid dan praktis*, **DILARANG** mengklaim *"efektif meningkatkan hasil belajar"* tanpa uji kelas empiris.
  - **Kondisi 3D (Validasi + Kepraktisan + Uji Efektivitas Lengkap — 75%+):**
    → Rute ke **`06-data-analysis`** (CVI/Gregory + EFA/CFA atau N-Gain/t-test/ANCOVA) → **`07-academic-writing`** → **`08-quality-control-publication`**.

---

## Skenario 4 — Adaptasi Skripsi / Tesis ke Artikel Jurnal (Progres ~75%, Slide 05)
**Input tipikal:** *"Skripsi saya sudah selesai Bab I–V, bantu ubah menjadi artikel untuk jurnal SINTA/Scopus."*
- **Audit Awal (*Anti-Truncate Rule*):** Jelaskan kepada pengguna bahwa artikel ilmiah **bukan** ringkasan mekanis Bab I–V (Slide 05).
- **Pertanyaan Diagnostik:** (1) Jurnal target (`IMRAD` vs `IM-RAD`, batas kata, bahasa ID/EN)? (2) Dari seluruh rumusan masalah di skripsi, 1–2 temuan utama mana yang paling bernilai kebaruan untuk dijadikan tulang punggung artikel? (3) Apakah seluruh referensi di Bab II & IV tersedia lengkap beserta DOI-nya?
- **Rute Eksekusi:**
  **`06-data-analysis`** (verifikasi ulang tabel/angka inti skripsi & hapus screenshot SPSS) → **`04-research-planning`** (Prompt `b` penyusunan ulang kerangka jurnal) → **`07-academic-writing`** (tulis ulang ringkas, padat, anti-slop ID/EN, 4 Pilar Discussion, Abstrak terakhir) → **`08-quality-control-publication`**.

---

## Skenario 5 — Systematic Literature Review (SLR / PRISMA) atau Narrative Review
**Input tipikal:** *"Saya punya 200 hasil ekspor Publish or Perish / Google Scholar dan ingin menyusun Systematic Literature Review."*
- **Aturan Review-Form Note (`deep-research` #921):** Konfirmasikan pilihan pengguna (*SLR/PRISMA* vs *Narrative/Integrative Review* vs *Scoping Review*).
- **Rute Eksekusi:**
  **`03-literature-review`** (`three-way-scan` + Prompt `d` + tabel kriteria inklusi/eksklusi + `prisma_validator.py` wajib `PASS`) → **`04-research-planning`** (`equator_reporting_guidelines.md` PRISMA) → **`06-data-analysis`** (frekuensi tren, *risk of bias*, meta-analisis jika kuantitatif) → **`07-academic-writing`** (`prisma_report_template.md`, larangan kesimpulan kausal pada Narrative Review seperti `08_jpa_3001.pdf`) → **`08-quality-control-publication`**.

---

## Skenario 6 — Naskah Sudah Jadi / Ada Komentar Reviewer (Progres 90%–100%)
**Input tipikal:** *"Ini draf artikel saya, tolong cek sebelum submit"* atau *"Saya dapat komentar Major Revision dari reviewer jurnal."*
- **Rute Eksekusi:**
  Langsung ke **`08-quality-control-publication`** (Mode `full` atau `re-review` + *External Review Protocol*):
  1. Jalankan skrip lokal `imrad_qc_check.py` dan `verify_citations.py` (+ `prisma_validator.py` bila SLR).
  2. Jika pengguna setuju verifikasi online, aktifkan `citation-checker` + `citation-check-viewer`.
  3. Terapkan panel *Read-Only 5 Kursi* (`academic-paper-reviewer`, termasuk *Devil's Advocate*) + *10 Checklist Praktis PPT* + *Deklarasi Transparansi AI* (Slide 34).
  4. Jika butuh perbaikan draf, kembalikan secara terarah ke **`07-academic-writing`** dengan *Revision Roadmap* berprioritas, lalu audit ulang di Tahap `08`.

---

## Skenario 7 — Riset Domain Khusus Genomik / Sains Terapan
**Input tipikal:** *"Saya menganalisis dampak varian genetik `chr9:128225994:G>A` atau file VCF untuk makalah bioinformatika."*
- **Rute Eksekusi:**
  Mother Skill menyematkan `science-overview` pada eksplorasi awal (**Tahap 01/03**) dan mewajibkan pengaktifan modul utuh `_integrated_skills/alphagenome-variant-impact-score/` pada **Tahap 05** (*GENCODE v46 GTF rule*, *CLI/SDK*) dan **Tahap 06** (*Research-Use-Only / No Clinical Diagnosis*, skor Phred, ko-plot *splicing* + RNA-seq, *Mandatory Atlas Deep-Linking*) sebelum menulis di **Tahap 07** dan audit di **Tahap 08**.
