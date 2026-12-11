# Stage Handoff Matrix & Mid-Conversation Reinforcement

Tabel ini memandu `00-ai-research-orchestrator` saat memeriksa kelengkapan artefak sebelum memindahkan proyek dari satu tahap ke tahap berikutnya.

| Transisi | Artefak Masuk | Syarat *Verification Gate* Wajib | Pengingat Inti (*Reinforcement*) untuk Tahap Berikutnya |
|---|---|---|---|
| **01 → 02** | `01_topic_discovery.md` | Minimal 1 masalah nyata teridentifikasi + 1–2 kandidat topik dipilih + keberatan *Devil's Advocate* tercatat. | Jangan jatuh cinta pada ide awal; uji secara kritis ketersediaan data, waktu, etika, dan potensi kontribusinya di Tahap 02. |
| **02 → 03** | `02_feasibility_assessment.md` | Keputusan eksplisit `GO` (atau `NARROW` yang sudah disetujui) pada 6 dimensi kelayakan. | Ide AI bukan bukti tren atau *research gap*. Di Tahap 03 dilarang mengarang sitasi/DOI; gunakan hanya sumber nyata atau `[RUJUKAN DIPERLUKAN]`. |
| **03 → 04** | `03_literature_matrix.csv`, `03_gap_novelty_synthesis.md` | Matriks literatur terverifikasi + pernyataan *Gap* (4 tipe) & *Novelty* tertaut ke studi konkret + aritmetika PRISMA `PASS` (jika SLR). | Pastikan desain, populasi, instrumen, dan teknik analisis di Tahap 04 benar-benar mampu menjawab RQ dan selaras dengan *Author Guidelines* jurnal target. |
| **04 → 05** | `04_research_plan.md` | Keselarasan 1-to-1 `Masalah ↔ RQ ↔ Desain ↔ Instrumen ↔ Analisis` + persetujuan *Pre-Execution Review*. | Toleransi nol untuk data/wawancara fiktif (*fabrication*). Anonimkan seluruh PII partisipan sebelum analisis AI. |
| **05 → 06** | `05_execution_protocol_and_logbook.md` + dataset anonim | Validasi instrumen tercatat + cek PII `PASS` + dataset/catatan aktual tersedia. | Hitung angka dengan skrip Python terverifikasi; laporkan seluruh anomali dan hasil tidak signifikan apa adanya tanpa *falsification*. |
| **06 → 07** | `06_analysis_report.md` + tabel/grafik | Angka konsisten dengan dataset aktual + pemisahan tegas fakta *Results* vs *Discussion seeds*. | Tulis *Results* per RQ, *Discussion* dengan 4 pilar (Slide 17), *Abstract* paling akhir, dan patuhi aturan anti-slop ID/EN + `[RUJUKAN DIPERLUKAN]` bila belum ada sumber. |
| **07 → 08** | `07_manuscript_draft.md` | Seluruh bagian IMRAD/IM-RAD + Conclusion + Abstract + Title lengkap. | Tahap 08 bersifat *Read-Only Audit* (kritis + *Devil's Advocate*), jalankan skrip cek sitasi & IMRAD, lalu wajib sertakan Deklarasi AI & *Process Record*. |
