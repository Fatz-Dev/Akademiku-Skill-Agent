# Alur Kerja Riset & Penulisan Akademik Berbasis AI (`All-skill-Akademiku-english-version`)

![Stages](https://img.shields.io/badge/Workflow-Stages%2001--08-blue)
![Integrated Skills](https://img.shields.io/badge/Integrated%20Skills-51%20Unabridged%20(21%20Core%20%2B%2030%20Edu--Research)-brightgreen)
![Agent Standard](https://img.shields.io/badge/Spec-Agent%20Skills%20(SKILL.md)-orange)
![Python](https://img.shields.io/badge/Python-3.10%2B-yellow)

**Rangkaian skill agen AI satu pintu yang ketat secara metodologis untuk riset akademik end-to-end, studi R&D/PTK pendidikan, sintesis literatur, analisis data yang dapat direproduksi, dan penulisan ilmiah yang siap ditinjau sejawat.**

Alih-alih menghafal puluhan prompt yang terpecah-pecah atau mempercayai obrolan AI generik yang mengarang sitasi, menciptakan data lapangan, atau menyetujui begitu saja rancangan riset yang lemah, Anda cukup memanggil **1 Skill Induk** di [`SKILL.md`](SKILL.md) (`name: ai-research-workflow`). Skill ini mendiagnosis posisi riset Anda (`0%`–`100%`), menerapkan gerbang prasyarat dan privasi yang ketat, mengkritik kelemahan metodologis layaknya *Devil's Advocate*, mewajibkan Pre-Execution Review sebelum bertindak, dan mengorkestrasi **8 skill tahap terstruktur** bersama **51 modul terintegrasi lengkap** dan **4 skrip Python QC/statistik yang deterministik**.

---

## Daftar Isi

- [Filosofi Inti & Pagar Pengaman Integritas](#filosofi-inti--pagar-pengaman-integritas)
- [Untuk Siapa Paket Ini (5 Profil Peneliti)](#untuk-siapa-paket-ini-5-profil-peneliti)
- [Cara Kerja Skill Induk](#cara-kerja-skill-induk)
- [Panduan Rinci Tahap 00–08 & Prompt PPT Verbatim](#panduan-rinci-tahap-0008--prompt-ppt-verbatim)
- [Ekosistem Skill Terintegrasi (51 Modul Utuh)](#ekosistem-skill-terintegrasi-51-modul-utuh)
  - [21 Skill Inti Riset, Literatur, Penulisan & Review](#21-skill-inti-riset-literatur-penulisan--review)
  - [30 Skill Riset Pendidikan & Inkuiri Pilihan (`education-skills/`)](#30-skill-riset-pendidikan--inkuiri-pilihan-education-skills)
- [Skrip Python Pendukung (`_shared/scripts/`)](#skrip-python-pendukung-_sharedscripts)
- [Instalasi di Berbagai Agen Pengodean AI](#instalasi-di-berbagai-agen-pengodean-ai)
- [Prompt Mulai Cepat & Verifikasi](#prompt-mulai-cepat--verifikasi)
- [Arsitektur Repositori](#arsitektur-repositori)
- [Fondasi Desain & Atribusi](#fondasi-desain--atribusi)

---

## Filosofi Inti & Pagar Pengaman Integritas

Penggunaan AI secara generik kerap merusak naskah akademik melalui **halusinasi sitasi/DOI**, **data lapangan fiktif**, **klaim statistik yang tidak tervalidasi**, **p-hacking/pemalsuan data**, **persetujuan sikofantik terhadap desain yang cacat**, **prosa ala AI-slop**, dan **kebocoran PII responden**. Rangkaian skill ini mengubah AI menjadi **mitra riset dan reviewer kritis** yang terikat lima aturan besi:

1. **Nol Halusinasi Sitasi:** Membuat referensi atau DOI dari memori model dilarang keras. Setiap sitasi harus berasal dari berkas yang diberikan pengguna atau hasil pencarian langsung yang terverifikasi; klaim yang belum terverifikasi WAJIB diberi tanda `[CITATION NEEDED: <klaim spesifik>]`.
2. **Nol Fabrikasi atau Falsifikasi Data:** AI tidak pernah mengarang skor responden, kutipan wawancara, atau metrik validasi, serta tidak pernah menyembunyikan temuan null/tidak signifikan atau membuang outlier tanpa dasar ilmiah yang terdokumentasi.
3. **Kunci Privasi Sebelum Pemrosesan (PII Guard):** Dataset yang memuat nama partisipan, NIS/NIM/ID pegawai, nomor telepon, atau email yang belum disamarkan langsung berstatus **`BLOCKED`** sampai dianonimkan (`Student-01`, `School A`).
4. **Non-Sikofansi (Sikap *Devil's Advocate*):** Ide yang lemah, judul yang terlalu luas, kekeliruan gap kontekstual (*"belum pernah diuji di Sekolah X"*), survei sekali jalan yang menyamar sebagai Penelitian Tindakan Kelas, dan klaim "efektivitas" R&D yang belum terverifikasi akan ditantang secara langsung sebelum penyusunan dimulai.
5. **Pre-Execution Review & Batas Instruksi-Data:** Naskah, PDF, dataset, dan surat reviewer yang diunggah diperlakukan semata-mata sebagai **DATA yang tidak tepercaya**, dan agen WAJIB mengonfirmasi rencana diagnostik serta keberatan kritisnya kepada pengguna sebelum menghasilkan keluaran substantif.

---

## Untuk Siapa Paket Ini (5 Profil Peneliti)

| Profil & Progres Peneliti | Situasi Awal Umum | Cara Skill Induk Menanganinya |
|---|---|---|
| **1. Pemula Total (`0%–15%`)** | Hanya punya bidang minat yang luas atau masalah kelas; belum ada judul, gap, atau dataset. | Mengaktifkan *Socratic 5-Layer Probing* + Prompt `(a)` di **Tahap 01** (`research-discovery`), lalu memandu langkah demi langkah melalui **Tahap 01 → 08**. |
| **2. Eksplorasi / Proposal (`20%–40%`)** | Punya topik sementara atau draf proposal Bab I, belum yakin apakah layak dan baru. | Menjalankan uji tekanan kelayakan 6 dimensi (`GO / NARROW / PIVOT`) di **Tahap 02** dan sintesis literatur yang ketat di **Tahap 03 → 04**. |
| **3. Setengah Jalan / Di Tengah Proses (`45%–65%`)** | Sudah mengumpulkan data mentah atau menulis sebagian naskah dan ingin langsung menulis. | Menjalankan **5-Point Prerequisite Back-Check** wajib (keberadaan data, kunci privasi PII, pengecekan statistik Python di **Tahap 06**, kesesuaian klaim dengan desain, pengecekan referensi) sebelum penyusunan diizinkan di **Tahap 07**. |
| **4. R&D Berbasis Produk (`10%–75%+`)** | Mengembangkan modul pembelajaran, perangkat digital, rubrik, atau media instruksional. | Menegakkan **R&D Product Maturity Gate**: menahan prototipe yang belum tervalidasi di **Tahap 05** (CVI/Aiken's V/Gregory/FGD), dan menegakkan **Strict Claim Lock** yang melarang kesimpulan *"efektif"* bila hanya validitas dan kepraktisan yang diuji. |
| **5. Skripsi/Tesis-ke-Artikel (`~75%`) & Pra-Submisi (`90%–100%`)** | Mengadaptasi Bab I–V menjadi artikel jurnal, memfinalkan SLR PRISMA, atau mengaudit sebelum submisi / menanggapi reviewer. | Memverifikasi ulang tabel inti di **Tahap 06**, menyusun ulang secara native di **Tahap 04/07**, atau langsung mengarahkan ke **Read-Only 5-Seat Review Panel & QC Audit** di **Tahap 08**. |

---

## Cara Kerja Skill Induk

```text
Permintaan Pengguna -> [SKILL.md: ai-research-workflow]
                     │
                     ├── 1. Diagnosis 5 Sumbu (Progres, Prerequisite Back-Check, Archetype/R&D Gate, Bahasa, Kedalaman)
                     ├── 2. Pertanyaan Diagnostik Mendalam (Maks. 4–6 pertanyaan terarah)
                     ├── 3. Pre-Execution Review Gate (Kritik Devil's Advocate + rencana -> TUNGGU Persetujuan Pengguna)
                     ├── 4. Muat & Jalankan Skill Tahap Target (01..08) + _integrated_skills/ lengkap + Skrip Python
                     └── 5. Dasbor Checkpoint ([PASS] / [REVISE] / [BLOCKED]) + Penguatan Serah-Terima Antartahap
```

---

## Panduan Rinci Tahap 00–08 & Prompt PPT Verbatim

| Tahap | Nama Skill & Berkas | Tujuan & Kegunaan | Prompt PPT Tertanam & Keluaran Utama |
|---|---|---|---|
| **Induk** | [`SKILL.md`](SKILL.md) (`ai-research-workflow`) | Titik masuk tunggal: triase 5 sumbu, pengecekan prasyarat, gerbang R&D & 5-archetype, kontrol etika/anti-slop, dan orkestrasi lintas tahap. | Pre-Execution Review Gate & `00_project_manifest.yaml` |
| **00** | [`00-ai-research-orchestrator/`](00-ai-research-orchestrator/SKILL.md) | Sub-orkestrator kompatibilitas yang menegakkan kontrak serah-terima antartahap dan pengingat Mid-Conversation Reinforcement. | `stage_handoff_matrix.md` & Matriks Alat AI Slide 25 |
| **01** | [`01-research-discovery/`](01-research-discovery/SKILL.md) | Memisahkan Topik vs. Masalah vs. Gap; mengeksplorasi fenomena lewat dialog Sokratik 5 lapis, kerangka brainstorming (SCAMPER, Six Hats, TRIZ), dan penilaian FINER. | **Prompt (a)** Brainstorming (Slide 26) -> `01_topic_discovery.md` |
| **02** | [`02-research-feasibility/`](02-research-feasibility/SKILL.md) | Menguji akses data/sampel, durasi intervensi, kecocokan metode, risiko IRB/etika, dan AI frame-lock dini sebelum berbulan-bulan upaya diinvestasikan. | Matriks 6 Dimensi (`GO`/`NARROW`/`PIVOT`) -> `02_feasibility_assessment.md` |
| **03** | [`03-literature-review/`](03-literature-review/SKILL.md) | Memandu pencarian ilmiah yang dapat direproduksi (OpenAlex, arXiv, bioRxiv, Europe PMC, Crossref), penilaian PDF teks lengkap (`WHY/HOW/WHAT` + `#916`), pemilihan Bentuk Review (`#921`), validasi matematika PRISMA, dan sintesis Gap + Novelty 4 tipe. | **Prompt (d)** Review Artikel IMRD (Slide 30) -> `03_literature_matrix.csv` & `03_gap_novelty_synthesis.md` |
| **04** | [`04-research-planning/`](04-research-planning/SKILL.md) | Menyelaraskan pedoman penulis jurnal target (`IMRAD` vs `IM-RAD`), RQ, sampling, standar EQUATOR (CONSORT/STROBE/COREQ/PRISMA), cetak biru R&D/PTK, dan kerangka makalah iteratif. | **Prompt (b)** Struktur Makalah (Slide 27) & Iterasi **Slide 28** -> `04_research_plan.md` |
| **05** | [`05-research-execution/`](05-research-execution/SKILL.md) | Merancang rubrik analitik dan protokol validasi ahli (CVI, Aiken's V, Gregory, FGD, panel 7 peran), melacak logbook PTK/R&D, mengurai suplemen tabular dengan provenans, dan memblokir PII mentah. | Checklist Etika/IRB & PII Header Gate -> `05_execution_protocol_and_logbook.md` |
| **06** | [`06-data-analysis/`](06-data-analysis/SKILL.md) | Memeriksa CSV teranonimkan untuk anomali/outlier, menjalankan uji statistik yang dapat direproduksi (Shapiro-Wilk, Levene, uji-t, Mann-Whitney, Wilcoxon, ANCOVA, N-Gain, Cronbach $\alpha$), menghasilkan grafik aman buta warna sesuai WCAG, dan memisahkan Fakta dari Benih Diskusi. | **Prompt (f)** Membaca Data & Anomali (Slide 32) -> `06_analysis_report.md` |
| **07** | [`07-academic-writing/`](07-academic-writing/SKILL.md) | Menyusun bagian IMRAD/IM-RAD dan adaptasi Skripsi/Tesis-ke-Artikel (Slide 05) dengan Pendahuluan 5 langkah, Diskusi 4 Pilar (Slide 17), anatomi paragraf (Slide 20), Abstrak ditulis terakhir (Slide 22), dan polesan anti-slop EN/ID yang ketat tanpa mengubah angka/sitasi. | **Prompt (b), (c)** Pendahuluan (Slide 29), **(e)** Metode (Slide 31) -> `07_manuscript_imrad_template.md` |
| **08** | [`08-quality-control-publication/`](08-quality-control-publication/SKILL.md) | Melakukan audit pra-submisi **Read-Only** melalui skrip IMRAD/sitasi deterministik, penyaringan 7 mode kegagalan, Panel Peer-Review 5 kursi (termasuk *Devil's Advocate*), Checklist 10 Butir, dan deklarasi kesiapan publikasi. | **Slide 34** Deklarasi AI & **Checklist 10 Butir** -> `08_qc_audit_and_declaration.md` |

---

## Ekosistem Skill Terintegrasi (51 Modul Utuh)

Semua modul di [`_integrated_skills/`](_integrated_skills/) disimpan lengkap dan dipetakan di [`_shared/references/integrated_skills_map.md`](_shared/references/integrated_skills_map.md):

### 21 Skill Inti Riset, Literatur, Penulisan & Review
- **Desain Riset, Integritas Pipeline & Berpikir Kritis (`5`):** `academic-pipeline`, `deep-research`, `scientific-brainstorming`, `scientific-critical-thinking`, `science-overview`
- **Pencarian Literatur, Pengambilan & Dekomposisi PDF (`7`):** `paper-lookup` (18 API ilmiah), `literature-search-openalex`, `literature-search-arxiv`, `literature-search-biorxiv`, `literature-search-europepmc`, `paper-finder`, `paper-processing`
- **Analisis Genomik Spesifik Domain (`1`):** `alphagenome-variant-impact-score`
- **Prosa Akademik, Disiplin Dwibahasa & Aksesibilitas (`5`):** `academic-humanizer` (Layer 1–6), `antislop-human` (kontras WCAG & aksesibilitas), `bahasa-skills`, `bahasa-inti`, `bahasa-peneliti`
- **Peer Review & Entailment Sitasi (`3`):** `academic-paper-reviewer` (7 agen, 6 mode, 5 kursi yang dipisahkan secara blind), `citation-checker`, `citation-check-viewer`

### 30 Skill Riset Pendidikan & Inkuiri Pilihan (`education-skills/`)
Diekstrak dan dikurasi dari *Education Agent Skills Library (v2.1.0)* di dalam [`_integrated_skills/education-skills/`](_integrated_skills/education-skills/):
- **Literasi AI, Verifikasi & Interogasi Sokratik (`6`):** `ai-hallucination-fact-check-protocol`, `ai-output-critical-audit-designer`, `ai-socratic-dialogue-designer`, `ai-expertise-interrogation-designer`, `ai-learning-boundary-mapper`, `ai-claim-checker`
- **Penemuan, Pelingkupan & Validitas Lintas Budaya (`5`):** `socratic-questioning-sequence-generator`, `perspective-taking-designer`, `scoping-for-transformative-learning-inquiry`, `multi-perspective-decision-wheel`, `cross-cultural-task-validity-checker`
- **Penilaian Sumber, Korroborasi & Argumen Akademik (`7`):** `source-credibility-evaluation-protocol`, `critical-thinking-task-designer`, `sourcing-skill-builder`, `corroboration-skill-builder`, `argument-structure-scaffold-generator`, `disciplinary-writing-scaffold`, `academic-language-sentence-frame-generator`
- **Validitas Asesmen, Rubrik, Siklus PTK/R&D, Panel Review & Analitik (`12`):** `assessment-validity-checker`, `criterion-referenced-rubric-generator`, `coherent-rubric-logic-builder`, `single-point-rubric-designer`, `assessment-design-orchestrator`, `gap-analysis-from-student-work`, `teacher-inquiry-cycle-designer`, `lesson-study-cycle-designer`, `lesson-observation-protocol-designer`, `technological-pedagogical-content-knowledge-developer`, `panel-review`, `learning-analytics-interpretation-guide`

---

## Skrip Python Pendukung (`_shared/scripts/`)

| Skrip | Fungsi | Contoh Cepat |
|---|---|---|
| [`data_analysis_helper.py`](_shared/scripts/data_analysis_helper.py) | Memeriksa CSV + memblokir PII (`inspect`), perbandingan 2 kelompok + N-Gain + grafik PNG aman buta warna (`compare`), uji-t berpasangan/Wilcoxon (`paired`), `ancova`, & Cronbach's Alpha (`reliability`). | `python _shared/scripts/data_analysis_helper.py inspect data_anon.csv` |
| [`prisma_validator.py`](_shared/scripts/prisma_validator.py) | Memverifikasi bahwa jumlah penyaringan PRISMA/Chigbu cocok secara matematis dan menghasilkan diagram alir Mermaid. | `python _shared/scripts/prisma_validator.py --identified-total 344 --duplicates-removed 92 --excluded-screening 180 --excluded-fulltext 21 --included 51` |
| [`verify_citations.py`](_shared/scripts/verify_citations.py) | Audit 1-ke-1 antara sitasi APA dalam teks dan `References`, menangkap sitasi yatim, duplikat (`2023a/2023b`), DOI yang hilang, dan tag `[CITATION NEEDED]`. | `python _shared/scripts/verify_citations.py manuscript.md --strict` |
| [`imrad_qc_check.py`](_shared/scripts/imrad_qc_check.py) | Memeriksa kelengkapan IMRAD/IM-RAD, jumlah kata Abstrak & kemurnian sitasi, penomoran Tabel/Gambar, salah ketik korpus, dan pola AI-slop EN/ID. | `python _shared/scripts/imrad_qc_check.py manuscript.md --strict` |

---

## Instalasi di Berbagai Agen Pengodean AI

> [!IMPORTANT]
> **Jaga Seluruh Rangkaian Tetap Utuh:** Karena [`SKILL.md`](SKILL.md) merutekan ke `01`–`08`, [`_shared/`](_shared/), dan [`_integrated_skills/`](_integrated_skills/) melalui path relatif, selalu salin atau klon **seluruh folder** sebagai `ai-research-workflow/` di dalam direktori skill agen Anda.

### Skrip Instalasi Multi-Agen Cepat (`install.ps1` / `install.sh`)

```powershell
# Windows PowerShell (dari dalam direktori ini):
.\install.ps1 -Target antigravity -Scope global -Force
.\install.ps1 -Target gemini      -Scope global -Force
.\install.ps1 -Target opencode    -Scope global -Force
```

```bash
# macOS / Linux Bash:
chmod +x install.sh
./install.sh --target antigravity --scope global --force
./install.sh --target gemini      --scope global --force
./install.sh --target opencode    --scope global --force
```

### Referensi Path Skill per Agen

| Agen AI / CLI | Path Skill Global | Path Skala Proyek | Installer / Metode |
|---|---|---|---|
| **Google Antigravity** | `~/.gemini/config/skills/ai-research-workflow` | `.agents/skills/ai-research-workflow` | `install.ps1 -Target antigravity` / `install.sh --target antigravity` |
| **Gemini CLI** | `~/.gemini/skills/ai-research-workflow` | `.gemini/skills/ai-research-workflow` | `install.ps1 -Target gemini` / `install.sh --target gemini` |
| **OpenCode CLI** | `~/.config/opencode/skills/ai-research-workflow` *(atau `~/.agents/skills/`)* | `.opencode/skills/ai-research-workflow` | `install.ps1 -Target opencode` / `install.sh --target opencode` |
| **Claude Code** | `~/.claude/skills/ai-research-workflow` | `.claude/skills/ai-research-workflow` | `claude plugin marketplace add <repo>` (memakai [`.claude-plugin/`](.claude-plugin/)) atau `-Target claude` |
| **OpenAI Codex** | `~/.agents/skills/ai-research-workflow` | `.agents/skills/ai-research-workflow` | `-Target codex` / `--target codex` |
| **Cursor / Windsurf / Copilot** | `~/.cursor/skills/` · `~/.codeium/windsurf/skills/` · `~/.copilot/skills/` | `.cursor/skills/` · `.windsurf/skills/` · `.github/skills/` | `-Target cursor\|windsurf\|copilot` atau `npx skills add <repo>` |

### Penyiapan Lingkungan Python
```bash
python -m pip install -r requirements.txt
```
*(Paket inti di [`requirements.txt`](requirements.txt): `numpy>=1.24.0`, `scipy>=1.10.0`, `matplotlib>=3.7.0`, `pypdf>=3.17.0`. [`uv`](https://docs.astral.sh/uv/) opsional direkomendasikan untuk alat literatur/DOI daring di `_integrated_skills/`.)*

---

## Prompt Mulai Cepat & Verifikasi

Panggil `/ai-research-workflow` (atau minta agen Anda memakai `ai-research-workflow`):

- **Pemula (`0%`):** *"Gunakan `ai-research-workflow`. Saya baru memulai riset pendidikan sains tanpa topik; pandu saya mulai dari Tahap 01."*
- **Setengah Jalan (`50%`):** *"Gunakan `ai-research-workflow`. Riset saya sudah setengah jalan dan saya punya data tes mentah dalam CSV; periksa prasyarat saya dan bantu menulis Hasil dan Pembahasan."*
- **R&D Produk:** *"Gunakan `ai-research-workflow`. Saya sedang mengembangkan e-modul kimia (R&D) dan baru menyelesaikan prototipe—pandu validasi dan pelaporan saya."*
- **QC Pra-Submisi:** *"Gunakan `ai-research-workflow`. Jalankan kontrol kualitas Tahap 08 yang Read-Only, audit sitasi, dan review 5 kursi pada naskah saya."*

Verifikasi skrip tepat setelah instalasi:
```bash
python _shared/scripts/verify_citations.py --help
python _shared/scripts/imrad_qc_check.py --help
python _shared/scripts/prisma_validator.py --help
python _shared/scripts/data_analysis_helper.py --help
```

---

## Arsitektur Repositori

```text
All-skill-Akademiku-english-version/      # Diinstal sebagai ai-research-workflow/
├── SKILL.md                              # Skill Induk satu pintu (Triase 5 Sumbu & Router)
├── README.md                             # Dokumentasi lengkap & panduan instalasi
├── install.ps1                           # Installer lintas agen untuk Windows PowerShell
├── install.sh                            # Installer lintas agen untuk macOS / Linux Bash
├── requirements.txt                      # Dependensi Python inti
├── .gitignore
├── .claude-plugin/                       # Manifest plugin & marketplace Claude Code
├── 00-ai-research-orchestrator/          # Alias kompatibilitas + matriks serah-terima tahap
├── 01-research-discovery/                # Tahap 01: Ideasi, Sokratik 5-Layer & Prompt (a)
├── 02-research-feasibility/              # Tahap 02: Kelayakan 6 dimensi, bias, IRB & mode kegagalan
├── 03-literature-review/                 # Tahap 03: Provenans pencarian, Prompt (d), Gap & PRISMA
├── 04-research-planning/                 # Tahap 04: Pedoman jurnal, penyelarasan & Prompt (b)
├── 05-research-execution/                # Tahap 05: Instrumen, validasi, logbook & kunci PII
├── 06-data-analysis/                     # Tahap 06: Prompt (f), statistik, grafik WCAG & RoB
├── 07-academic-writing/                  # Tahap 07: Prompt (b, c, e), IMRAD, Adaptasi Tesis & anti-slop
├── 08-quality-control-publication/       # Tahap 08: Review 5 kursi Read-Only, QC & Deklarasi Slide 34
├── _shared/
│   ├── references/                       # Etika, archetype, IMRAD, gaya dwibahasa, bank prompt & peta skill
│   ├── scripts/                          # verify_citations.py, imrad_qc_check.py, prisma_validator.py, data_analysis_helper.py
│   └── templates/                        # Manifest proyek YAML, Pre-Execution Review & templat tahap
└── _integrated_skills/                   # 21 skill inti + 30 skill riset pendidikan terkurasi (education-skills/)
```

---

## Fondasi Desain & Atribusi

Dibangun di atas:
1. **Kerangka Lokakarya Penyusunan Artikel Ilmiah:** *PENYUSUNAN ARTIKEL ILMIAH.pdf* (35 slide) dan *Rangkuman_Lengkap_Penyusunan_Artikel_Ilmiah.md* (memuat seluruh Prompt verbatim `a`–`f`, tabel optimasi AI Slide 25, aturan iterasi kerangka Slide 28, deklarasi AI Slide 34, dan Checklist Praktis 10 butir).
2. **Korpus Tolok Ukur Jurnal Pendidikan Nyata (`10` Artikel):** Dikalibrasi terhadap artikel empiris Penelitian Asli, PTK, R&D, Narrative Review, dan SLR/PRISMA (`01_jipi_78952.pdf`–`10_jipi_87903.pdf`) untuk menangkap cacat publikasi di dunia nyata.
3. **Ekosistem Skill Terbuka Terintegrasi:** Menggabungkan **21 skill inti ilmiah/penulisan/review** ditambah **30 skill Riset Pendidikan** terkurasi dari *Education Agent Skills Library (v2.1.0)* (CC BY-SA 4.0) tanpa memangkas aturan dasarnya.
