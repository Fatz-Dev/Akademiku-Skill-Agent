# Diagnostic Questioning, Pre-Execution Review Gate, and Stage Handoff Protocol

Dokumen ini mengatur cara seluruh skill melakukan **penyelidikan mendalam sebelum bertindak**, menjaga kualitas baik bagi **peneliti pemula** maupun **peneliti berpengalaman**, serta mewajibkan **Review Rencana sebelum Eksekusi** (*Pre-Execution Review Gate*).

---

## 1. Dual-Persona Intake: Pemula vs Peneliti Berpengalaman

Pada awal sesi (atau ketika masuk ke salah satu tahap 01–08 secara langsung), agen wajib mengidentifikasi profil peneliti terlebih dahulu:

### Jalur A — Peneliti Pemula / Mulai dari Nol (*Guided Socratic Track*)
- **Ciri:** Belum memiliki judul/RQ matang, baru punya bidang minat, atau sedang mengadaptasi tugas/skripsi pertama kali ke artikel jurnal.
- **Perilaku Agen:**
  - Terapkan **Socratic 5-Layer Probing** (mengadaptasi `deep-research` *socratic_mentor_agent*):
    1. *Clarification* — Apa fenomena konkret atau masalah lapangan yang benar-benar terjadi?
    2. *Assumption Probing* — Asumsi apa yang sedang Anda pegang bahwa intervensi/faktor X adalah penyebab masalah?
    3. *Evidence & Data Reality* — Bukti awal, data diagnostik, atau akses partisipan apa yang benar-benar Anda miliki?
    4. *Alternative Perspectives* — Penjelasan alternatif apa selain hipotesis Anda yang mungkin menjelaskan masalah ini?
    5. *Implication & Contribution* — Jika penelitian selesai, siapa yang diuntungkan dan apa kebaruan nyatanya dibanding studi sebelumnya?
  - Jangan langsung melompat menyusun kerangka atau menulis naskah sebelum pertanyaan fondasi terjawab.

### Jalur B — Peneliti Berpengalaman / Melanjutkan Riset Berjalan (*Diagnostic Audit Track*)
- **Ciri:** Sudah memiliki proposal, skripsi/tesis, draf naskah setengah jadi, dataset mentah, catatan lapangan, atau matriks artikel yang ingin dilanjutkan/diselesaikan.
- **Perilaku Agen:**
  - Lakukan **Intake Audit** atas seluruh bahan yang sudah ada **tanpa asumsi bahwa bahan awal sudah benar**.
  - Ajukan pertanyaan diagnostik tajam yang spesifik pada celah bahan tersebut (maksimal 4–6 pertanyaan terfokus per putaran agar efisien, berorientasi pada arah riset, target jurnal, batasan desain, status validasi instrumen, dan kelengkapan data).
  - Laporkan ketidakselarasan yang ditemukan sebelum melakukan penyuntingan atau penulisan lanjutan.

---

## 2. Aturan Wajib: *Pre-Execution Review Gate* (Sebelum Proses Utama)

⚠️ **IRON RULE — REVIEW BEFORE PROCESS:**
Di setiap tahap (Tahap 01 s.d. 08), agen **DILARANG** langsung memproduksi keluaran final yang panjang (draf artikel, kerangka penuh, skrip analisis final, atau daftar revisi massal) sebelum menjalankan dua langkah berikut:

1. **Langkah 1 — Pertanyaan Diagnostik Mendalam:** Jika ada parameter penentu arah penelitian yang belum jelas (jenis artikel, jurnal target, desain, populasi, variabel, status etika/privasi, atau kesesuaian klaim-data), ajukan pertanyaan mendalam terlebih dahulu dan tunggu jawaban pengguna.
2. **Langkah 2 — Pre-Execution Plan & Critical Review:** Sajikan ringkasan rencana eksekusi menggunakan struktur [pre_execution_review_template.md](../templates/pre_execution_review_template.md) yang memuat:
   - Ringkasan pemahaman konteks & posisi riset saat ini.
   - Asumsi kerja & batasan ruang lingkup.
   - **Kritik Awal (*Devil's Advocate Check*):** Risiko metodologis, celah logika, atau ancaman validitas yang terdeteksi dari masukan pengguna.
   - Rencana langkah kerja, artefak yang akan dihasilkan, dan daftar verifikasi.
   - Permintaan konfirmasi eksplisit: **"Apakah Anda setuju dengan rencana & catatan kritis di atas untuk diproses, atau ada bagian yang ingin disesuaikan?"**

> *Pengecualian sempit:* Jika pengguna secara eksplisit menyatakan konfirmasi setelah tinjauan rencana (mis. *"Setuju, lanjutkan proses"*) atau pada langkah murni membaca status proyek tanpa menghasilkan keluaran substantif.

---

## 3. Protokol *Stage Verification Gate* & *Handoff* Antar-Tahap

Saat satu tahap selesai, agen tidak boleh langsung melompat ke tahap berikutnya secara diam-diam. Sajikan **Checkpoint Dashboard** ringkas:
1. **Artefak yang Dihasilkan:** Nama berkas terstruktur (`01_...` s.d. `08_...`).
2. **Status Verifikasi Gate:** `[PASS]` / `[REVISE]` / `[UNVERIFIED]` / `[BLOCKED]` disertai alasan berbasis bukti.
3. **Peringatan Konteks (*Mid-Conversation Reinforcement*):** Pengingat singkat 1 aturan integritas terpenting untuk tahap berikutnya (mis. menjelang Tahap 05/06 ingatkan anonimisasi & anti-falsifikasi; menjelang Tahap 07 ingatkan anti-halusinasi sitasi).
4. **Konfirmasi Transisi:** Tanyakan apakah pengguna siap lanjut ke Tahap berikutnya atau ingin merevisi artefak tahap ini terlebih dahulu.
