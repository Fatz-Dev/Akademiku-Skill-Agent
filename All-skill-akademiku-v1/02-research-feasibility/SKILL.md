---
name: research-feasibility
description: "Tahap 02 AI Research & Academic Writing Workflow: mengukur kelayakan topik penelitian secara objektif berdasarkan urgensi, akses data/partisipan, waktu/instrumen, kesesuaian metode, etika/privasi, dan potensi kontribusi (GO / NARROW / PIVOT). Memadukan penuh tanpa ringkasan scientific-critical-thinking, deep-research (Devil's Advocate, IRB decision tree, preregistration, failure paths), dan academic-pipeline (7-mode AI failure modes). Triggers: tahap 02, research feasibility, uji kelayakan topik, apakah topik ini layak, feasibility study penelitian, cek kecukupan data dan kontribusi."
metadata:
  version: "2.0.0"
  stage: "02"
  prev_stage: "01-research-discovery"
  next_stage: "03-literature-review"
  integrated_skills:
    - scientific-critical-thinking
    - deep-research
    - academic-pipeline
---

# Tahap 02 — Research Feasibility

Menguji secara kritis apakah topik dari Tahap 01 (atau proyek penelitian berjalan pengguna) **layak secara ilmiah, praktis, metodologis, dan etis** sebelum menginvestasikan waktu pada tinjauan pustaka penuh atau pengumpulan data.

> [!IMPORTANT] **Aturan Keras Tahap 02**
> 1. **Anti-Sycophancy / No Rubber-Stamping:** Jika akses data lemah, sampel tidak memadai, durasi terlalu singkat, atau kontribusinya hanya "pindah lokasi sekolah tanpa alasan ilmiah" (Slide 12), WAJIB beri verdict `NARROW` atau `PIVOT` — bukan `GO`.
> 2. **Cek Kesesuaian Arketipe:** Tolak penyamaran desain (contoh cacat korpus `04_cp_61743.pdf`: survei deskriptif satu kali disebut *Classroom Action Research*).

---

## 1. Paduan Skill Asli Terintegrasi (Wajib Baca & Terapkan Tanpa Meringkas)

1. **`scientific-critical-thinking` (Utuh):** [../_integrated_skills/scientific-critical-thinking/SKILL.md](../_integrated_skills/scientific-critical-thinking/SKILL.md) beserta seluruh `references/` tanpa kecuali:
   - [core_capabilities.md](../_integrated_skills/scientific-critical-thinking/references/core_capabilities.md) (7 kapabilitas kritik)
   - [experimental_design.md](../_integrated_skills/scientific-critical-thinking/references/experimental_design.md) (ancaman validitas, kontrol, sampling, *blinding*, *confounding*)
   - [common_biases.md](../_integrated_skills/scientific-critical-thinking/references/common_biases.md) (bias seleksi, pengukuran, kognitif)
   - [evidence_hierarchy.md](../_integrated_skills/scientific-critical-thinking/references/evidence_hierarchy.md) (hierarki bukti & GRADE)
   - [scientific_method.md](../_integrated_skills/scientific-critical-thinking/references/scientific_method.md) & [logical_fallacies.md](../_integrated_skills/scientific-critical-thinking/references/logical_fallacies.md)
2. **`deep-research` (Utuh):** [devils_advocate_agent.md](../_integrated_skills/deep-research/agents/devils_advocate_agent.md) (Checkpoint 1), [irb_decision_tree.md](../_integrated_skills/deep-research/references/irb_decision_tree.md) (keamanan subjek manusia/anak sekolah), [preregistration_guide.md](../_integrated_skills/deep-research/references/preregistration_guide.md), dan [failure_paths.md](../_integrated_skills/deep-research/references/failure_paths.md).
3. **`academic-pipeline` (Utuh):** [ai_research_failure_modes.md](../_integrated_skills/academic-pipeline/references/ai_research_failure_modes.md) untuk mencegah jebakan desain (*shortcut reliance* & *frame-lock*) sejak awal.

---

## 2. Pertanyaan Diagnostik Mendalam & Pre-Execution Review Gate

### Pertanyaan Diagnostik
1. **Akses Data & Partisipan Nyata:** Lokasi, izin resmi, jumlah subjek ($N$) atau jumlah studi yang realistis terkumpul, dan kriteria inklusi/eksklusi?
2. **Instrumen & Durasi:** Apakah instrumen sudah ada (dan tervalidasi) atau perlu pengembangan/uji psikometri? Berapa minggu/pertemuan durasi riil intervensi (waspada temuan korpus `03_ljtp_70849.pdf`: 3 pertemuan sering tidak cukup)?
3. **Kesiapan Teknis & Analisis:** Teknik analisis apa yang dibutuhkan dan apakah peneliti mampu memverifikasi hasilnya?
4. **Etika Subjek Manusia (`irb_decision_tree.md`):** Apakah melibatkan anak usia dini/siswa/pasien atau data sensitif yang butuh *informed consent* dan anonimisasi ketat?
5. **Uji *"So What?"*:** Apa kontribusi teoretis/metodologis/empirisnya di luar sekadar lokasi baru?

### Pre-Execution Review Gate
Sajikan [../_shared/templates/pre_execution_review_template.md](../_shared/templates/pre_execution_review_template.md) yang memaparkan fakta akses pengguna dan skenario kegagalan utama (*pre-mortem*) untuk dikonfirmasi sebelum menilai matriks kelayakan.

---

## 3. Matriks Kelayakan 6 Dimensi & Keputusan Gate

Evaluasi dan simpan di `02_feasibility_assessment.md` ([../_shared/templates/02_feasibility_assessment.md](../_shared/templates/02_feasibility_assessment.md)):
1. **Urgensi Ilmiah & Praktis**
2. **Ketersediaan & Akses Data/Partisipan**
3. **Kecukupan Instrumen, Waktu & Sumber Daya**
4. **Kesesuaian Metode vs Pertanyaan** (mis. R&D tanpa uji kelas hanya sah mengklaim *validitas & kepraktisan*, bukan *efektivitas*, seperti `06_jipi_70941.pdf`)
5. **Etika, Izin & Perlindungan Privasi**
6. **Potensi Kontribusi & Novelty**

**Verdict Gate:** `GO` | `NARROW` (persempit klaim/cakupan) | `PIVOT` (ubah desain/topik). Pengguna wajib menyetujui keputusan `GO` / revisi sebelum masuk Tahap 03.
