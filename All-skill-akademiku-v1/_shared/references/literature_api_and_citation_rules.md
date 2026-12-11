# Literature Retrieval, Provenance, and Citation Verification Rules

Dokumen ini memadukan prinsip Slide 21 (*Teknik Sitasi & Referensi*) dengan aturan ketahanan API dan audit bibliografi dari `paper-lookup`, `citation-checker`, `literature-search-openalex`, `literature-search-arxiv`, `literature-search-europepmc`, `literature-search-biorxiv`, `paper-finder`, dan `paper-processing`.

---

## 1. Hukum Emas Anti-Halusinasi Referensi

1. **Dilarang memproduksi sitasi atau daftar pustaka dari memori model.**
2. Setiap sitasi dalam naskah hanya boleh berasal dari:
   - Berkas PDF/RIS/BibTeX/CSV/daftar rujukan yang **diberikan langsung oleh pengguna**, ATAU
   - Rekaman yang **benar-benar diambil dan diverifikasi** selama sesi aktif melalui pencarian terverifikasi (DOI, judul persis, penulis, tahun, jurnal).
3. **Jika klaim membutuhkan rujukan yang belum diverifikasi:** Wajib tulis penanda eksplisit:
   - Indonesia: `[RUJUKAN DIPERLUKAN: <klaim spesifik yang perlu didukung sumber>]`
   - Inggris: `[CITATION NEEDED: <specific claim requiring primary source>]`
4. **Utamakan Sumber Primer:** Hindari mengutip kutipan (*"A dalam B"*) kecuali sumber asli benar-benar tidak dapat diakses dan dinyatakan secara eksplisit.
5. **1-to-1 Match Wajib:** Setiap kutipan di badan teks harus ada di `References`, dan setiap entri di `References` harus dirujuk di badan teks — tanpa entri duplikat (`2023a`/`2023b` identik).

---

## 2. Provenansi Pencarian & Jebakan API Ilmiah (*Silent Failures*)

Saat melakukan penelusuran literatur untuk Tahap 03 atau Tahap 08, agen wajib mendokumentasikan provenansi penuh (*database, string Boolean, rentang tahun, tanggal akses, jumlah hit awal, jumlah setelah duplikasi & skrining*).

Jika menggunakan alat/skrip atau API ilmiah online (OpenAlex, Crossref, arXiv, Europe PMC, bioRxiv/medRxiv, PubMed, Semantic Scholar, CORE):
- **Waspadai *HTTP 200 Silent Failures*:** Respons kode 200 tidak selalu berarti sukses. Contoh jebakan nyata: arXiv mengembalikan `totalResults: 1` berisi entri berjudul `Error` bila sintaks salah; PMC eFetch dapat mengembalikan XML tanpa `<body>` bila penerbit melarang redistribusi penuh; bioRxiv tidak mendukung pencarian kata kunci di server sehingga rentang tanggal luas akan gagal/timeout; halaman paywall HTML kadang menyamar sebagai `.pdf` (cek header `%PDF-`).
- **Validasi DOI & Retraksi:** Periksa apakah DOI benar-benar merujuk ke artikel yang dimaksud dan cek status koreksi/retraksi jika relevan (jangan mengarang DOI seperti `10.xxxx/...` dari tebakan pola).
- **Tautan atau Hasil Kosong Dilaporkan Jujur:** Jika database mengembalikan 0 hasil atau tidak terindeks, nyatakan apa adanya; jangan menggantinya dengan referensi tebakan.

---

## 3. Peta Integrasi Opsional dengan Skill Eksternal Terpasang

Jika pengguna telah menyetujui penggunaan skill literatur terpasang di lingkungan Antigravity (sesuai *Skill Approval Policy*), Tahap 03 dan Tahap 08 dapat mendelegasikan tugas teknis berikut:

| Kebutuhan Tugas | Skill Terpasang yang Dapat Dipanggil (Bila Disetujui) | Alternatif Mandiri (Offline / Tanpa API) |
|---|---|---|
| Pencarian lintas bidang & metadata DOI/OpenAlex | `literature-search-openalex` / `paper-lookup` | Matriks CSV dari ekspor Publish or Perish / Zotero / Mendeley pengguna |
| Preprint CS/Fisika/Matematika | `literature-search-arxiv` | Daftar/PDF yang diunggah pengguna |
| Artikel & teks penuh Biomedis/Sains Hayati | `literature-search-europepmc` / `literature-search-biorxiv` | Daftar/PDF yang diunggah pengguna |
| Unduh PDF & dekomposisi struktur/tabel PDF | `paper-finder` + `paper-processing` | Pembacaan PDF langsung atau ekstraksi teks Python lokal |
| Audit eksistensi referensi & cek klaim ke PDF | `citation-checker` + `citation-check-viewer` | Jalankan `_shared/scripts/verify_citations.py` + cek manual DOI/judul |

---

## 4. Konvensi Cepat Gaya Sitasi APA 7th (Sesuai Korpus Jurnal Contoh)

Kecuali jurnal tujuan mensyaratkan gaya lain (IEEE, Vancouver, Chicago), gunakan **APA 7th Edition**:
- **Dalam teks (parenthetical):** 1 penulis `(OECD, 2019c)`; 2 penulis `(Bararena & Ningrum, 2026)`; $\ge$ 3 penulis `(Imron et al., 2025)`.
- **Dalam teks (narrative):** `Imron et al. (2025) found that...`
- **Entri Artikel Jurnal:** `Author, A. A., & Author, B. B. (Year). Title of article in sentence case. *Journal Title in Title Case*, *volume*(issue), start–end. https://doi.org/xxxxx`
- **Cek Wajib:** Pastikan huruf kapital judul artikel mengikuti *sentence case*, nama jurnal *Title Case* dan *miring*, volume *miring*, dan format URL DOI aktif (`https://doi.org/...`).
