# Tahap 06 — Data Analysis Report (`06_analysis_report.md`)

**Dataset Sumber (Anonim):** `[nama file CSV/XLSX/transkrip]`  
**Skrip Reproduksi:** `[mis. run_analysis.py atau perintah _shared/scripts/data_analysis_helper.py]`

> **Aturan Keras Analisis:** Seluruh angka di bawah WAJIB dihitung dari dataset aktual peneliti. Jangan membuang pencilan atau mengubah angka untuk menyesuaikan hipotesis.

## 1. Struktur Dataset & Pemeriksaan Kualitas Data (Prompt f, Slide 32)
- **Ukuran & Struktur:** Jumlah baris ($N$), jumlah kelompok, variabel, tipe skala (nominal/ordinal/interval/rasio).
- **Anomali, Nilai Hilang (*Missing Values*) & Pencilan:** `[Laporkan apa adanya beserta keputusan penanganan yang disetujui peneliti]`

## 2. Hasil Uji Prasyarat & Reliabilitas (Jika Kuantitatif)
| Uji | Variabel / Kelompok | Statistik Uji | Nilai $p$ | Kriteria | Keputusan |
|---|---|---|---|---|---|
| Normalitas (Shapiro-Wilk / KS) | | | | $p > 0.05$ | |
| Homogenitas (Levene) | | | | $p > 0.05$ | |

## 3. Hasil Uji Hipotesis / Analisis Utama (Terurut per Pertanyaan Penelitian)
### RQ 1: `[Tulis ulang RQ1]`
- **Statistik Deskriptif / Tabel Ringkas:** *(Disajikan sebagai tabel terformat, bukan screenshot mentah)*
- **Uji Inferensial + Effect Size:** `[mis. t(df) = ..., p = ..., Cohen's d = ... / ANCOVA F = ..., p = ..., partial eta^2 = ... / N-Gain = ...]`
- **Aset Visual:** `[figures/fig1_...png]`

### RQ 2 (atau Analisis Kualitatif / Tematik): `[Tulis ulang RQ2]`
- **Temuan Terstruktur / Matriks Tema & Kode (Miles & Huberman) + Bukti Kutipan Anonim:** `[...]`

## 4. Pemisahan Ketat: Fakta Temuan (*Results*) vs Interpretasi Awal (*Discussion Seeds*)
| Aspek | Fakta Data Aktual (*Results* — Bebas Tafsir) | Makna & Kemungkinan Penjelasan (*Discussion Seeds* + Batasan) |
|---|---|---|
| Temuan 1 | | |
| Temuan 2 | | |

- **Status Gate Tahap 06:** `[PASS / REVISE / BLOCKED]`
