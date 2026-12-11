<p align="center">
  <img src="assets/thumbnail.webp" alt="bahasa-skills" width="800">
</p>

# bahasa-skills

A skill package for Claude Code, Codex, and OpenCode for writing high-quality Indonesian: precise diction, accurate grammar and orthography, situation-appropriate register, and **zero AI slop** (cliché phrases, generic structures, and machine-sounding vocabulary).

Repo: https://github.com/alvinindra/bahasa-skills

## Why This Package Exists

Two problems equally undermine AI-generated Indonesian writing:

1. **AI slop.** Openers like *"Di era digital yang serba cepat ini…"* ("In this fast-paced digital era…"), closers like *"Semoga bermanfaat!"* ("Hope this is useful!"), words like *"hiruk pikuk"* (hustle and bustle), *"lanskap"* (figurative "landscape"), *"krusial"* (crucial), negative parallelisms like *"bukan hanya X, tetapi juga Y"* ("not only X, but also Y"), em dashes everywhere, and emojis used as list bullets. Indonesian readers already recognize these patterns as telltale signs of machine-generated text.
2. **Off-target language choices.** Non-standard (*nonbaku*) words in formal text, stiff phrasing in casual captions, mixing forms of address *"Anda"* (formal "you") and *"kamu"* (informal "you"), using English terms when natural Indonesian equivalents are established, or conversely forcing rigid coined equivalents (*"tetikus"* for mouse, *"peladen"* for server) that alienate readers.

This package addresses both using Ivan Lanin's framework: writing must be **correct** (*benar* — conforming to language rules) as well as **appropriate** (*baik* — suited to context), and *"baku tak mesti kaku"* ("standard Indonesian does not have to be stiff").

## Before and After

Same prompt, same model (Sonnet 5); the only difference is whether the skill was installed or not. Two excerpts from [CONTOH.md](CONTOH.md); the ❌ quotes are shown verbatim in Indonesian as evidence.

**Instagram caption** announcing a QRIS payment feature for the POS app "Kasirin" (a fictional test brand):

❌ Without skill, 5 issues found: stylistic em dash (`kelontong—ini kabar`), generic hook that could attach to any announcement (*"ini kabar yang kamu tunggu-tunggu"* / "this is the news you've been waiting for"), claims exceeding the brief, rule-of-three closer (*"Usaha lancar, transaksi gampang, cuan tetap utuh"* / "Smooth business, easy transactions, profits stay intact"), and nine hashtags.

> Buat kamu pemilik warung, kedai kopi, sampai toko kelontong—ini kabar yang kamu tunggu-tunggu 👀 […] Usaha lancar, transaksi gampang, cuan tetap utuh 💸
>
> `#Kasirin #KasirinID #AplikasiKasir #QRIS #UMKM #WarungNaikKelas #KedaiKopi #TokoKelontong #UsahaDigital`

✅ With skill, zero issues: an 83-character problem-specific hook (*"There's a customer at your stall holding a phone, not a wallet. 'Can I pay with QRIS?' What do you say?"*), claims bounded strictly by the brief, a single CTA, and four hashtags.

> Ada pembeli di warungmu pegang HP, bukan dompet. "Bisa bayar QRIS?" Kamu jawab apa?
>
> Sekarang jawabannya gampang: bisa.
> Kasirin sekarang terima pembayaran QRIS, langsung dari aplikasi yang biasa kamu pakai buat catat transaksi. Nggak perlu mesin tambahan, nggak perlu pasang aplikasi lain.
>
> Biaya transaksinya gratis sampai 31 Oktober 2026: uang dari tiap transaksi QRIS masuk utuh ke kamu, nggak kepotong sepeser pun.
>
> Buka aplikasi Kasirin, lalu aktifkan QRIS di menu pembayaran sekarang.
>
> `#kasirin #umkmnaikkelas #qriswarung #kasiraplikasi`

**SEO article title** for the target keyword *"cara mengatur keuangan rumah tangga"* ("how to manage household finances"):

> ❌ Cara Mengatur Keuangan Rumah Tangga dengan Gaji UMR Pakai Rumus 50/30/20

72 characters (truncated in search results), Title Case (*"How to Manage Household Finances with a Minimum-Wage Salary Using the 50/30/20 Rule"*).

> ✅ Cara mengatur keuangan rumah tangga gaji UMR: rumus 50/30/20

Exactly 60 characters, target keyword front-loaded, sentence case (capitalized only on the first word and acronym).

Across ten cross-model trials with the same caption prompt: Haiku 4.5 **with** the skill (2 issues) outperformed Opus 5 **without** the skill (7 issues). Explicit written rules matter more than model size. Raw outputs, audit findings, token counts, and methodology are in [CONTOH.md](CONTOH.md).

## Package Contents

| File | Purpose |
|---|---|
| [SKILL.md](SKILL.md) (root) | **Router** for clone installations (Method 2): reads requirements from the user prompt, then routes to the core rules and the matching category skill. In plugin installations, each skill's description performs this role automatically. |
| [bahasa-inti](skills/bahasa-inti/SKILL.md) | Foundation rules for all writing: anti-slop prohibitions, register selection, standard vocabulary (*kata baku*), term equivalents (*padanan istilah*), and EYD V orthography. All other skills layer on top of it. |
| [bahasa-marketing](skills/bahasa-marketing/SKILL.md) | Marketing materials: social media captions (Instagram, TikTok, X, LinkedIn, Facebook), ads, emails, taglines, and brand voice. |
| [bahasa-website](skills/bahasa-website/SKILL.md) | Website and interface copy: UX writing, microcopy, buttons, error messages, landing pages, product pages, about us pages, and FAQs. |
| [bahasa-seo](skills/bahasa-seo/SKILL.md) | Organic search content: keyword research, search intent, title tags and meta descriptions, heading hierarchy, and Google's helpful content standards. |
| [bahasa-peneliti](skills/bahasa-peneliti/SKILL.md) | Academic and scientific writing: scholarly register, effective sentences, IMRaD structure, abstracts, and an absolute ban on fabricated references. |
| [sumber/](sumber/) | Documentation of every research reference used to build this package, complete with source-quality notes. |
| [CONTOH.md](CONTOH.md) | Before-and-after evidence: 16 real trials comparing outputs without vs. with the skill across models (Haiku, Sonnet, Opus, Fable), complete with audit findings, token usage, and durations. |

<a id="instalasi"></a>

## Installation

**Claude Code: install as a plugin** (skills trigger automatically via their respective descriptions):

```bash
claude plugin marketplace add alvinindra/bahasa-skills
```

Then inside a Claude Code session run `/plugin install bahasa-skills@bahasa-skills`.

**Codex: global installation.** Codex discovers `SKILL.md` files under `~/.agents/skills/`. Clone the repository there so both the router and category skills are available:

```bash
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/alvinindra/bahasa-skills.git "$HOME/.agents/skills/bahasa-skills"
```

**OpenCode: global installation.** OpenCode also scans `~/.agents/skills/`, so the exact same command above installs the package for OpenCode. For a project-scoped installation, clone into `.agents/skills/` inside your repository:

```bash
mkdir -p .agents/skills
git clone https://github.com/alvinindra/bahasa-skills.git .agents/skills/bahasa-skills
```

Both Codex and OpenCode read the `SKILL.md` format from `.agents/skills/`. For Claude Code without using the plugin system, copy the needed skill folders into `.claude/skills/`; always include `bahasa-inti` because the category skills reference its files.

## How It Works

The workflow is straightforward: identify the category, read the core rules and category skill, load only the relevant references, then write and run the applicable checks. There is no need to load every reference file or repeat identical checks.

## Reference Foundation

All sources are documented in [sumber/](sumber/). In summary:

- Ivan Lanin: the *"baik, benar, luwes"* (appropriate, correct, natural/supple) framework, five formality registers, *Xenoglosofilia: Kenapa Harus Nginggris?* (2018), *Recehan Bahasa* (2020), and Narabahasa.
- EYD 5th Edition (`ejaan.kemdikbud.go.id`), KBBI Online (`kbbi.kemdikbud.go.id`), and PASTI (`pasti.kemdikbud.go.id`).
- Wikipedia's *Signs of AI writing* and excess-vocabulary research (Kobak et al., *Science Advances* 2025), adapted to Indonesian AI-slop markers.
- Indonesian industry practices: UX writing principles from Gojek, tiket.com, and Tokopedia; *Etika Pariwara Indonesia* (Indonesian Advertising Ethics superlative rules); and official Google Search Central documentation (helpful content, E-E-A-T).

## Structure

```
bahasa-skills/
├── SKILL.md                  # router for all Indonesian-language writing tasks
├── .claude-plugin/           # plugin & marketplace manifests
├── assets/                   # repository thumbnail
├── skills/
│   ├── bahasa-inti/          # SKILL.md + references/ (banned phrases, standard words, term equivalents, EYD V)
│   ├── bahasa-marketing/     # SKILL.md + references/ (social media, copywriting)
│   ├── bahasa-website/       # SKILL.md + references/ (UX writing, site pages)
│   ├── bahasa-seo/           # SKILL.md + references/ (keyword research, on-page SEO)
│   └── bahasa-peneliti/      # SKILL.md + references/ (academic sentences, structure & citations)
├── sumber/                   # research reference documentation
├── CONTOH.md                 # cross-model before-and-after evidence
└── README.md
```

## Maintenance

Lists of standard words (*kata baku*) and Indonesian term equivalents (*padanan istilah*) follow KBBI/PASTI as of August 2026. Whenever in doubt about an entry, the final authority is always `kbbi.kemdikbud.go.id`, not the lists in this repository.

## Versioning and Releases

The package version applies to the entire skill collection and is recorded in `.claude-plugin/plugin.json`; individual skills are not versioned separately. This repository follows Semantic Versioning: **patch** for backwards-compatible fixes and editorial refinements, **minor** for backwards-compatible new capabilities (such as support for a new host), and **major** for rule changes that break compatibility or incompatibly alter behavior. Record notable changes in [CHANGELOG.md](CHANGELOG.md).

Current version: **1.3.0**. For subsequent releases, move notes from `Unreleased` under the new version number and release date, update the version in `plugin.json`, and create an annotated Git tag `vX.Y.Z` on the release commit. Codex and OpenCode users can pin their installations to that tag for reproducible clones.
