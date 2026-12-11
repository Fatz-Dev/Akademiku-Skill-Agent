# AI Research & Academic Writing Workflow — Suite Mother Skill

![Stages](https://img.shields.io/badge/Alur%20Kerja-Tahap%2001--08-blue)
![Integrated Skills](https://img.shields.io/badge/Skill%20Terpadu-21%20Utuh-brightgreen)
![Agent Standard](https://img.shields.io/badge/Spesifikasi-Agent%20Skills%20(SKILL.md)-orange)
![Python](https://img.shields.io/badge/Python-3.10%2B-yellow)

Paket skill riset ilmiah dan penulisan artikel akademik **satu pintu (*single-entry*)** yang dikendalikan oleh **1 Mother Skill utama** di [`SKILL.md`](SKILL.md) (`name: ai-research-workflow`).

Pengguna cukup memanggil **1 Mother Skill ini saja** — baik sebagai **orang awam (`0%`)** yang mulai dari nol tanpa topik, **peneliti setengah jadi (`~50%`)** yang masuk langsung di tahap analisis atau penulisan, **peneliti R&D berbasis produk**, pengadaptasi **skripsi ke artikel jurnal**, penyusun **SLR/PRISMA**, maupun peneliti yang siap menjalani **audit QC pra-submit**.

---

## Daftar Isi

- [Mengapa Paket Skill Ini Dibuat](#mengapa-paket-skill-ini-dibuat)
- [Instalasi Multi-Agen](#instalasi-multi-agen)
  - [1. Universal Agent Skills CLI (`npx skills`)](#1-universal-agent-skills-cli-npx-skills)
  - [2. Google Antigravity](#2-google-antigravity)
  - [3. Claude Code (Plugin atau Skill Langsung)](#3-claude-code-plugin-atau-skill-langsung)
  - [4. OpenAI Codex & OpenCode](#4-openai-codex--opencode)
  - [5. Cursor, Gemini CLI, Windsurf & GitHub Copilot](#5-cursor-gemini-cli-windsurf--github-copilot)
  - [6. Dependensi Python (Untuk Skrip Verifikasi & Analisis)](#6-dependensi-python-untuk-skrip-verifikasi--analisis)
- [Cara Pakai Cepat & Contoh Prompt](#cara-pakai-cepat--contoh-prompt)
- [Verifikasi Setelah Instalasi](#verifikasi-setelah-instalasi)
- [Struktur Repositori](#struktur-repositori)
- [Peta Mother Skill, 8 Tahap & Prompt PPT](#peta-mother-skill-8-tahap--prompt-ppt)
- [21 Skill Asli Terpadu (Utuh Tanpa Disingkat)](#21-skill-asli-terpadu-utuh-tanpa-disingkat)
- [Skrip Python Pendukung (`_shared/scripts/`)](#skrip-python-pendukung-_sharedscripts)
- [Landasan Desain](#landasan-desain)

---

## Mengapa Paket Skill Ini Dibuat

Prompt AI umum sering merusak naskah ilmiah lewat lima kegagalan fatal: **halusinasi sitasi/DOI**, **fabrikasi data lapangan**, **sikap membenarkan desain lemah (*sycophancy*)**, **prosa *AI slop***, serta **kebocoran data pribadi (PII) responden**.

Paket ini menerapkan gerbang pemeriksaan ketat di seluruh siklus riset:
1. **Diagnosis 5 Sumbu & *Prerequisite Back-Check*:** Mendeteksi progres riil Anda (`0%`–`100%`) dan menahan penulisan draf bila data belum bersih dari PII, belum diolah skrip secara reprodusibel, atau produk R&D belum divalidasi ahli.
2. **Sikap Kritis *Devil's Advocate*:** Menguji kebaruan (*novelty*), keselarasan desain dan klaim (mis. menolak survei sekali ukur yang diberi label PTK, atau menolak klaim R&D "efektif" sebelum uji lapangan), serta asumsi statistik.
3. **Zero Citation Hallucination:** Melarang keras pembuatan daftar pustaka dari memori model; mewajibkan sumber terverifikasi atau penanda jujur `[RUJUKAN DIPERLUKAN: ...]`.
4. **Pre-Execution Review Gate:** Wajib meminta konfirmasi diagnosis, metode, dan rencana skrip kepada peneliti sebelum memproses draf atau data.

---

## Instalasi Multi-Agen

> [!IMPORTANT]
> **Pertahankan Struktur Folder Utuh:** Karena [`SKILL.md`](SKILL.md) merutekan antar-tahap `01`–`08`, [`_shared/`](_shared/), dan [`_integrated_skills/`](_integrated_skills/) memakai tautan relatif, **clone atau salin seluruh repositori ini ke dalam 1 folder `ai-research-workflow`** di direktori skill agen Anda. Jangan menyalin `SKILL.md` saja.

### 1. Universal Agent Skills CLI (`npx skills`)

Jika repositori ini sudah diunggah ke GitHub, pasang lintas-agen menggunakan CLI standar [Agent Skills](https://agentskills.io):

```bash
npx skills add https://github.com/<YOUR_USERNAME>/<REPO_NAME>
```

---

### 2. Google Antigravity

**Opsi A — Memakai skrip installer bawaan (Direkomendasikan setelah `git clone`):**

*Windows (PowerShell):*
```powershell
git clone https://github.com/<YOUR_USERNAME>/<REPO_NAME>.git
cd <REPO_NAME>
# Cakupan proyek (direkomendasikan: di dalam workspace penelitian Anda)
.\install.ps1 -Target antigravity -Scope project -ProjectPath "C:\path\ke\workspace-penelitian"
# Atau cakupan global pengguna:
.\install.ps1 -Target antigravity -Scope global
```

*macOS / Linux (Bash):*
```bash
git clone https://github.com/<YOUR_USERNAME>/<REPO_NAME>.git
cd <REPO_NAME>
chmod +x install.sh
# Cakupan proyek (di dalam workspace penelitian Anda)
./install.sh --target antigravity --scope project --project-path /path/ke/workspace-penelitian
# Atau cakupan global pengguna:
./install.sh --target antigravity --scope global
```

**Opsi B — `git clone` langsung ke dalam workspace:**
```bash
# Jalankan di folder root workspace penelitian Anda
mkdir -p .agents/skills
git clone https://github.com/<YOUR_USERNAME>/<REPO_NAME>.git .agents/skills/ai-research-workflow
```

---

### 3. Claude Code (Plugin atau Skill Langsung)

**Metode A — Pasang sebagai Plugin Claude Code (memakai [`.claude-plugin/`](.claude-plugin/)):**
```bash
claude plugin marketplace add <YOUR_USERNAME>/<REPO_NAME>
```
Lalu di dalam sesi Claude Code jalankan:
```text
/plugin install ai-research-workflow@ai-research-workflow
```

**Metode B — Clone langsung sebagai skill (Global atau Proyek):**
```bash
# Global
mkdir -p "$HOME/.claude/skills"
git clone https://github.com/<YOUR_USERNAME>/<REPO_NAME>.git "$HOME/.claude/skills/ai-research-workflow"

# Atau cakupan proyek (di dalam root proyek)
mkdir -p .claude/skills
git clone https://github.com/<YOUR_USERNAME>/<REPO_NAME>.git .claude/skills/ai-research-workflow
```

---

### 4. OpenAI Codex & OpenCode

Baik Codex maupun OpenCode memindai paket `SKILL.md` secara otomatis dari `.agents/skills/`:

```bash
# Instalasi global (tersedia di seluruh proyek)
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/<YOUR_USERNAME>/<REPO_NAME>.git "$HOME/.agents/skills/ai-research-workflow"

# Instalasi cakupan proyek (di dalam repositori aktif)
mkdir -p .agents/skills
git clone https://github.com/<YOUR_USERNAME>/<REPO_NAME>.git .agents/skills/ai-research-workflow
```

*Windows PowerShell (Global):*
```powershell
New-Item -ItemType Directory -Path "$env:USERPROFILE\.agents\skills" -Force | Out-Null
git clone https://github.com/<YOUR_USERNAME>/<REPO_NAME>.git "$env:USERPROFILE\.agents\skills\ai-research-workflow"
```

---

### 5. Cursor, Gemini CLI, Windsurf & GitHub Copilot

Clone atau jalankan `install.ps1` / `install.sh` sesuai direktori skill masing-masing agen:

| Agen | Lokasi Cakupan Proyek | Lokasi Global | Flag Installer |
|---|---|---|---|
| **Cursor** | `.cursor/skills/ai-research-workflow` | `~/.cursor/skills/ai-research-workflow` | `--target cursor` / `-Target cursor` |
| **Gemini CLI** | `.gemini/skills/ai-research-workflow` | `~/.gemini/skills/ai-research-workflow` | `--target gemini` / `-Target gemini` |
| **Windsurf** | `.windsurf/skills/ai-research-workflow` | `~/.codeium/windsurf/skills/ai-research-workflow` | `--target windsurf` / `-Target windsurf` |
| **GitHub Copilot** | `.github/skills/ai-research-workflow` | `~/.copilot/skills/ai-research-workflow` | `--target copilot` / `-Target copilot` |

---

### 6. Dependensi Python (Untuk Skrip Verifikasi & Analisis)

Skrip inspeksi data, statistik, PRISMA, audit IMRAD, dan verifikasi sitasi di [`_shared/scripts/`](_shared/scripts/) membutuhkan **Python 3.10+** dan paket pada [`requirements.txt`](requirements.txt):

```bash
python -m pip install -r requirements.txt
```

*(Opsional)* Untuk verifikasi DOI/PDF daring atau modul genomik di `_integrated_skills/` (`citation-checker`, `paper-lookup`, `alphagenome-variant-impact-score`), pasang juga [`uv`](https://docs.astral.sh/uv/).

---

## Cara Pakai Cepat & Contoh Prompt

Setelah terpasang, panggil `/ai-research-workflow` atau arahkan agen ke [`SKILL.md`](SKILL.md):

- **Pemula (`0%`):**
  > *"Gunakan `ai-research-workflow`. Saya baru mulai penelitian pendidikan IPA, belum punya topik, tolong bimbing dari awal."*
  → Mother Skill mengarahkan mulai **Tahap 01 → 08** secara terstruktur (*Socratic 5-Layer* + Prompt `a`).
- **Setengah Jadi (`~50%` di Tahap Writing):**
  > *"Gunakan `ai-research-workflow`. Penelitian saya sudah 50%, data tes CSV sudah ada, bantu langsung menulis Bab Hasil dan Pembahasan."*
  → Mother Skill menjalankan *Prerequisite Back-Check* (cek privasi PII & olah data reprodusibel di **Tahap 06**), memberi review kritis rencana, lalu merutekan ke **Tahap 06 → 07 → 08**.
- **Penelitian R&D Berbasis Produk:**
  > *"Gunakan `ai-research-workflow`. Saya mengembangkan e-modul/media (R&D), produk baru selesai dibuat."*
  → Mother Skill memeriksa kematangan produk (*R&D Product Gate*), menahan klaim efektivitas sebelum validasi ahli, dan merutekan ke **Tahap 05** (validasi CVI/Gregory/FGD) → **06** → **07** (batas klaim valid & praktis vs efektif).
- **Adaptasi Skripsi → Artikel / SLR PRISMA / Audit Pra-Submit:**
  > *"Gunakan `ai-research-workflow`. Audit naskah IMRAD saya sebelum dikirim ke jurnal Scopus."*
  → Otomatis terdeteksi melalui diagnosis 5 sumbu (lihat 7 skenario lengkap di [`_shared/references/mother_routing_scenarios.md`](_shared/references/mother_routing_scenarios.md)).

---

## Verifikasi Setelah Instalasi

Pastikan direktori skill terpasang dan seluruh skrip QC Python berjalan normal:

```bash
# Jalankan di dalam folder ai-research-workflow yang terpasang:
python _shared/scripts/verify_citations.py --help
python _shared/scripts/imrad_qc_check.py --help
python _shared/scripts/prisma_validator.py --help
python _shared/scripts/data_analysis_helper.py --help
```

---

## Struktur Repositori

```text
ai-research-workflow/
├── SKILL.md                              # Mother Skill satu pintu (Diagnosis 5 Sumbu & Router)
├── README.md                             # Dokumentasi repositori & panduan instalasi multi-agen
├── install.ps1                           # Installer Windows PowerShell lintas-agen
├── install.sh                            # Installer macOS / Linux Bash lintas-agen
├── requirements.txt                      # Dependensi Python inti (numpy, scipy, matplotlib, pypdf)
├── .gitignore
├── .claude-plugin/                       # Manifest plugin & marketplace Claude Code
│   ├── plugin.json
│   └── marketplace.json
├── 00-ai-research-orchestrator/          # Alias kompatibilitas -> merujuk ke SKILL.md utama
├── 01-research-discovery/                # Tahap 01: Masalah, fenomena & brainstorming (Prompt a)
├── 02-research-feasibility/              # Tahap 02: Kelayakan, etika/IRB & Devil's Advocate
├── 03-literature-review/                 # Tahap 03: Pencarian API, review IMRD (Prompt d), Gap & PRISMA
├── 04-research-planning/                 # Tahap 04: Gaya selingkung, keselarasan RQ & outline (Prompt b)
├── 05-research-execution/                # Tahap 05: Instrumen, validasi R&D, logbook & kunci privasi PII
├── 06-data-analysis/                     # Tahap 06: Baca data (Prompt f), uji statistik & grafik WCAG
├── 07-academic-writing/                  # Tahap 07: Penulisan IMRAD/IM-RAD (Prompt b, c, e) & anti-slop
├── 08-quality-control-publication/       # Tahap 08: Review panel Read-Only 5 kursi, sitasi & Slide 34
├── _shared/
│   ├── references/                       # Panduan etika, rubrik arketipe, IMRAD, dwibahasa & bank prompt
│   ├── scripts/                          # verify_citations.py, imrad_qc_check.py, prisma_validator.py, data_analysis_helper.py
│   └── templates/                        # Manifest YAML + template artifak tahap & review pra-eksekusi
└── _integrated_skills/                   # 21 skill asli tersimpan utuh tanpa disingkat (256 berkas)
```

---

## Peta Mother Skill, 8 Tahap & Prompt PPT

| Layer / Tahap | Folder / Berkas | Prompt Resmi PPT yang Disematkan Verbatim | Skill Asli yang Dipadukan |
|---|---|---|---|
| **Mother Skill** | [`SKILL.md`](SKILL.md) | Diagnosis 5 Sumbu, *Prerequisite Back-Check*, *R&D Product Gate*, *Pre-Execution Review* | Mengorkestrasi semua 8 tahap, 4 skrip, & 21 skill utuh |
| **00 (Alias)** | [`00-ai-research-orchestrator/SKILL.md`](00-ai-research-orchestrator/SKILL.md) | Alias kompatibilitas → merujuk ke [`SKILL.md`](SKILL.md) + `stage_handoff_matrix.md` | `academic-pipeline`, `deep-research`, `bahasa-skills`, `science-overview` |
| **01** | [`01-research-discovery/`](01-research-discovery/SKILL.md) | **Prompt (a)** Mencari Ide Awal / Brainstorming (Slide 26) | `scientific-brainstorming`, `deep-research` (Socratic & FINER), `scientific-critical-thinking`, `science-overview` |
| **02** | [`02-research-feasibility/`](02-research-feasibility/SKILL.md) | Uji kelayakan & kesesuaian desain (Slide 08, 12) | `scientific-critical-thinking`, `deep-research` (`devils_advocate`, `irb`, `preregistration`), `academic-pipeline` (`ai_research_failure_modes`) |
| **03** | [`03-literature-review/`](03-literature-review/SKILL.md) | **Prompt (d)** Membaca Artikel / Review IMRD (Slide 30) | `paper-lookup`, `literature-search-{openalex,arxiv,biorxiv,europepmc}`, `paper-finder`, `paper-processing`, `deep-research`, `scientific-critical-thinking`, `science-overview` |
| **04** | [`04-research-planning/`](04-research-planning/SKILL.md) | **Prompt (b)** Struktur Paper (Slide 27) & Iterasi (Slide 28) | `deep-research` (`research_architect`, EQUATOR, preregistration), `scientific-critical-thinking`, `academic-paper-reviewer` |
| **05** | [`05-research-execution/`](05-research-execution/SKILL.md) | Instrumen informatif & Etika/Privasi (Slide 13–14, 33) | `scientific-critical-thinking`, `deep-research` (Ethics/IRB), `paper-processing`, `alphagenome-variant-impact-score` |
| **06** | [`06-data-analysis/`](06-data-analysis/SKILL.md) | **Prompt (f)** Membaca Data & Anomali (Slide 32) | `scientific-critical-thinking` (`statistical_pitfalls`), `academic-paper-reviewer`, `deep-research` (meta-analysis/RoB), `antislop-human`, `alphagenome-variant-impact-score` |
| **07** | [`07-academic-writing/`](07-academic-writing/SKILL.md) | **Prompt (b)**, **(c)** Pendahuluan (Slide 29), **(e)** Metode (Slide 31) | `bahasa-skills`, `bahasa-inti`, `bahasa-peneliti`, `academic-humanizer`, `deep-research`, `antislop-human` |
| **08** | [`08-quality-control-publication/`](08-quality-control-publication/SKILL.md) | Slide 34 Deklarasi AI & 10 Checklist Praktis | `academic-paper-reviewer`, `academic-pipeline`, `citation-checker`, `citation-check-viewer`, `scientific-critical-thinking`, `academic-humanizer`, `bahasa-peneliti`, `bahasa-inti`, `antislop-human`, `paper-lookup`, `paper-finder` |

---

## 21 Skill Asli Terpadu (Utuh Tanpa Disingkat)

Seluruh berkas asli (`SKILL.md`, `references/`, `agents/`, `templates/`, `examples/`, `scripts/`) dari ke-21 skill berikut disimpan utuh di [`_integrated_skills/`](_integrated_skills/) dan dipetakan lengkap di [`_shared/references/integrated_skills_map.md`](_shared/references/integrated_skills_map.md):

- **Desain Riset & Berpikir Kritis:** `academic-pipeline`, `deep-research`, `scientific-brainstorming`, `scientific-critical-thinking`, `science-overview`
- **Pencarian & Pengolahan Literatur:** `paper-lookup`, `literature-search-openalex`, `literature-search-arxiv`, `literature-search-biorxiv`, `literature-search-europepmc`, `paper-finder`, `paper-processing`
- **Modul Domain Khusus:** `alphagenome-variant-impact-score`
- **Penulisan Akademik & Anti-Slop (ID & EN):** `bahasa-skills`, `bahasa-inti`, `bahasa-peneliti`, `academic-humanizer`, `antislop-human`
- **Peer Review & Verifikasi:** `academic-paper-reviewer`, `citation-checker`, `citation-check-viewer`

---

## Skrip Python Pendukung (`_shared/scripts/`)

- [`verify_citations.py`](_shared/scripts/verify_citations.py): Audit 1-to-1 sitasi teks $\leftrightarrow$ `References`, deteksi duplikat (`2023a/2023b`), placeholder belum terverifikasi (`[RUJUKAN DIPERLUKAN]` / `[CITATION NEEDED]`), dan DOI/URL.
- [`imrad_qc_check.py`](_shared/scripts/imrad_qc_check.py): Audit kelengkapan IMRAD/IM-RAD, panjang & kemurnian Abstrak, penomoran ganda/terlewati Tabel & Gambar, daftar typo, dan AI-slop ID/EN.
- [`prisma_validator.py`](_shared/scripts/prisma_validator.py): Validasi aritmetika PRISMA & pembangkit diagram Mermaid.
- [`data_analysis_helper.py`](_shared/scripts/data_analysis_helper.py): Inspeksi CSV + cek kebocoran PII (`inspect`), perbandingan 2 kelompok + N-Gain + grafik aman buta warna (`compare`), uji berpasangan (`paired`), ANCOVA (`ancova`), dan Cronbach's Alpha (`reliability`).

*(Ditambah seluruh skrip asli masing-masing modul di `_integrated_skills/*/scripts/`.)*

---

## Landasan Desain

Suite skill ini dibangun dari:
1. **Materi Acuan Workshop:** *PENYUSUNAN ARTIKEL ILMIAH.pdf* (35 slide) & *Rangkuman_Lengkap_Penyusunan_Artikel_Ilmiah.md* — mencakup seluruh prompt verbatim Slides 25–34.
2. **Korpus 10 Artikel Contoh Nyata:** `01_jipi_78952.pdf` s.d. `10_jipi_87903.pdf` yang mencakup 5 arketipe (*Original Research, CAR/PTK, R&D, Narrative Review, SLR/PRISMA*) sebagai dasar daftar cacat wajib periksa di [`_shared/references/article_archetypes_rubric.md`](_shared/references/article_archetypes_rubric.md).
