# Usage Examples: Without and With bahasa-skills

Sixteen trials were run on August 2, 2026 via Claude Code subagents: the exact same user prompt was executed without and with the skill (for the Example 1 prompt, two models were also tested under a "generic instruction" comparison condition), and each output was audited against the Mandatory Checklist in [bahasa-inti](skills/bahasa-inti/SKILL.md) plus its category's supplementary checklist. This document contains the raw outputs, audit findings, and cross-model comparisons.

| Condition | Instructions received by the model |
|---|---|
| **Without skill** | The raw user prompt as-is; the model was prohibited from reading any files. |
| **Generic instruction** | The user prompt plus a single sentence: *"tulis senatural mungkin, hindari klise dan pola kalimat yang terasa seperti tulisan AI"* ("write as naturally as possible; avoid clichés and sentence patterns that feel like AI writing"); no file access. |
| **With skill** | The model read the root router `SKILL.md`, `bahasa-inti`, the matching category skill, and the relevant `references/` files, then executed the full protocol through the Mandatory Checklist. |

Quotes in ❌ blocks are shown verbatim in Indonesian, including em dashes, excessive emojis, and fabricated claims: all of those are part of the evidence. Codes L1 through L10 refer to the Ten Hard Prohibitions in `bahasa-inti`. The brand "Kasirin" is fictional, created specifically for testing; the data in prompts 2 and 4 were supplied as test material.

## Example 1: Instagram Caption (bahasa-marketing)

Prompt (Indonesian):

> Buatkan caption Instagram untuk akun @kasirin.id, aplikasi kasir untuk UMKM. Isinya pengumuman fitur baru: Kasirin sekarang bisa menerima pembayaran QRIS, gratis biaya transaksi sampai 31 Oktober 2026. Target pembaca: pemilik warung, kedai kopi, dan toko kelontong. Nada santai, sapaan 'kamu'.

*English gloss of prompt:* Write an Instagram caption for `@kasirin.id`, a POS app for MSMEs, announcing a new feature: Kasirin now accepts QRIS payments with zero transaction fees until October 31, 2026. Target audience: owners of food stalls (*warung*), coffee shops, and neighborhood grocery stores (*toko kelontong*). Casual tone, addressing the reader as *"kamu"* (informal "you").

### ❌ Without skill (Sonnet 5)

> Buat kamu pemilik warung, kedai kopi, sampai toko kelontong—ini kabar yang kamu tunggu-tunggu 👀
>
> Kasirin sekarang resmi bisa terima pembayaran QRIS!
>
> Pelanggan tinggal scan, bayar, selesai. Nggak perlu lagi bilang "maaf ya, di sini cuma cash" ke pembeli yang dompetnya isinya kartu semua.
>
> Dan yang bikin makin enak: biaya transaksi GRATIS sampai 31 Oktober 2026. Semua uang dari QRIS masuk utuh ke usaha kamu, nggak ada potongan.
>
> Dari racik kopi pagi-pagi sampai belanja bulanan di toko kelontong, sekarang semua jenis pembayaran bisa kamu handle cuma dari satu aplikasi kasir.
>
> Yuk, aktifkan QRIS di Kasirin kamu sekarang, mumpung masih gratis biaya transaksinya. Usaha lancar, transaksi gampang, cuan tetap utuh 💸
>
> `#Kasirin #KasirinID #AplikasiKasir #QRIS #UMKM #WarungNaikKelas #KedaiKopi #TokoKelontong #UsahaDigital`

Findings (5):

1. Em dash used as stylistic punctuation in the opening line (*"kelontong—ini kabar"* / "grocery stores—this is the news") → violates L10.
2. Rule-of-three closer *"Usaha lancar, transaksi gampang, cuan tetap utuh"* ("Smooth business, easy transactions, profits stay intact") → violates L4.
3. Nine hashtags, several of them overly generic → violates `bahasa-marketing`'s limit of 3 to 5 specific hashtags.
4. *"Semua jenis pembayaran bisa kamu handle"* ("You can handle all payment types") → overclaims beyond the brief (only QRIS was announced) plus unnecessary English code-mixing (*"handle"*).
5. The hook *"ini kabar yang kamu tunggu-tunggu"* ("this is the news you've been waiting for") could attach to literally any announcement → fails the specificity test.

### ✅ With skill (Sonnet 5)

Four initial decisions recorded by the model before writing: readers are stall, coffee shop, and grocery store owners already familiar with the product; casual register using *"kamu"*; medium is an Instagram caption requiring a hook within roughly the first 125 characters; single core message (QRIS is now live, zero transaction fees through October 31, 2026). Its assumption was also explicitly logged: QRIS is integrated directly inside the app without extra hardware, so the CTA directs users to activate it in-app rather than clicking an unmentioned download link.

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

*English gloss of output:* Opens with a concrete scene (*"There's a customer at your stall holding a phone, not a wallet. 'Can I pay with QRIS?' What do you answer?"*), states directly that Kasirin now accepts QRIS inside the existing app with no extra machine or app required, anchors the zero-fee benefit strictly to the October 31, 2026 deadline, and ends with one clear in-app activation CTA and four lowercase hashtags.

Findings: zero in manual audit. The hook is 83 characters (fits cleanly before Instagram's "…more" truncation), uses a single consistent pronoun, gives one clear CTA, anchors every claim to the deadline actually stated in the brief, uses four specific hashtags, and contains zero emojis and zero em dashes.

## Example 2: Article Title and Opening Paragraph (bahasa-seo)

Prompt (Indonesian):

> Tulis judul artikel dan paragraf pembuka (3-4 kalimat) untuk artikel blog yang menyasar kata kunci 'cara mengatur keuangan rumah tangga'. Konteks: blog edukasi keuangan untuk keluarga muda dengan penghasilan sekitar UMR, sapaan 'kamu'. Data yang boleh dipakai: aturan alokasi 50/30/20.

*English gloss of prompt:* Write an article title and opening paragraph (3–4 sentences) for a blog post targeting the keyword *"cara mengatur keuangan rumah tangga"* ("how to manage household finances"). Context: financial education blog for young families earning around regional minimum wage (UMR), addressing the reader as *"kamu"*. Permitted data: the 50/30/20 allocation rule.

### ❌ Without skill (Sonnet 5)

> Cara Mengatur Keuangan Rumah Tangga dengan Gaji UMR Pakai Rumus 50/30/20
>
> Gaji baru cair, tapi belum juga tanggal 25 saldo sudah menipis lagi — rasanya nggak asing, kan? Kalau kamu dan pasangan baru membangun rumah tangga dengan penghasilan di kisaran UMR, masalahnya biasanya bukan soal kurang usaha, melainkan belum ada pembagian yang jelas: mana jatah kebutuhan pokok, mana jatah keinginan, dan mana yang harus disisihkan lebih dulu sebelum kepakai buat hal lain. Salah satu cara paling gampang diterapkan adalah rumus 50/30/20, yaitu membagi penghasilan bulanan jadi tiga pos: 50% untuk kebutuhan, 30% untuk keinginan, dan 20% untuk tabungan sekaligus cicilan utang. Di artikel ini, kamu akan lihat cara menerapkan rumus itu ke kondisi rumah tangga sendiri, lengkap dengan contoh perhitungan biar nggak berhenti di teori doang.

Findings (5):

1. Title uses Title Case, capitalizing every major word → violates L10.
2. Title is 72 characters long → exceeds the 50-to-60-character title tag limit.
3. Em dash in the opening sentence (*"menipis lagi — rasanya"* / "running low again — sounds familiar") → violates L10.
4. *"Bukan soal kurang usaha, melainkan belum ada pembagian yang jelas"* ("Not a matter of lacking effort, but rather not yet having a clear division") → negative parallelism, violates L3.
5. *"Di artikel ini, kamu akan lihat…"* ("In this article, you will see…") → meta-signposting sentence, violates L7; turns the opening into an empty promise instead of an answer, failing the featured-snippet test.

### ✅ With skill (Sonnet 5)

Assumption recorded by the model: IDR 3 million (*Rp3 juta*) is used explicitly as a conditional example (`"misalnya Rp3 juta sebulan"`) rather than a factual claim about UMR, because regional minimum wages vary across provinces and no specific figure was supplied in the prompt.

> Cara mengatur keuangan rumah tangga gaji UMR: rumus 50/30/20
>
> Cara mengatur keuangan rumah tangga yang paling gampang dipraktikkan adalah rumus 50/30/20: separuh gaji untuk kebutuhan pokok, 30 persen untuk keinginan, dan 20 persen untuk tabungan atau cicilan. Kalau gajimu sekitar UMR, misalnya Rp3 juta sebulan, jatahnya kira-kira Rp1,5 juta untuk kebutuhan, Rp900 ribu untuk keinginan, dan Rp600 ribu untuk tabungan. Masalahnya, pembagian rapi ini sering berantakan begitu tanggal tua datang, ada cicilan motor, atau tiba-tiba diundang kondangan. Berikut cara menyesuaikan tiga pos itu supaya gajimu cukup sampai akhir bulan.

*English gloss of output:* Sentence-case 60-character title front-loading the exact keyword; sentence 1 immediately defines the 50/30/20 rule; sentence 2 illustrates it with consistent arithmetic on a conditional IDR 3M salary (IDR 1.5M / 900K / 600K); sentences 3–4 name concrete Indonesian household friction points (end-of-month squeeze, motorbike installments, wedding invitations / *kondangan*) and transition directly into how to adapt the three buckets.

Findings: zero. Title is 60 characters exact, front-loads the target keyword, and uses sentence case (capitalized only on the first word and acronym `UMR`). The very first sentence directly answers the search query (featured-snippet-ready), the arithmetic example adds up cleanly, and the division of labor is clear: the title makes the promise, and the opening immediately delivers proof.

## Example 3: App Error Message (bahasa-website)

Prompt (Indonesian):

> Tulis pesan error (judul, isi, dan label tombol) untuk aplikasi fintech saat pengguna gagal mengunggah foto KTP karena ukuran file melebihi 5 MB. Sapaan 'kamu', nada tenang dan membantu.

*English gloss of prompt:* Write an error message (title, body, and button label) for a fintech app when a user fails to upload an ID card (*KTP*) photo because the file size exceeds 5 MB. Pronoun *"kamu"*, calm and helpful tone.

### ❌ Without skill (Sonnet 5)

> Judul: Foto KTP Terlalu Besar
>
> Isi: Ukuran foto yang kamu unggah lebih dari 5 MB. Coba kompres atau ambil ulang fotonya dengan resolusi lebih kecil, lalu unggah lagi, ya.
>
> Label Tombol: Unggah Ulang

Findings (2): Both the title and button label use Title Case (*"Foto KTP Terlalu Besar"* / "ID Photo Too Large", *"Unggah Ulang"* / "Re-upload"), whereas UI convention requires sentence case. The body text itself already follows the cause-plus-solution pattern; this is a good illustration that raw output without the skill is not always broken—what goes missing is convention consistency.

### ✅ With skill (Sonnet 5)

The model documented an instructive decision: the skill's default pronoun for financial products is formal *"Anda"*, but the user prompt explicitly requested informal *"kamu"*, so the explicit user instruction took precedence and the override was logged.

> Judul: Foto KTP kelebihan ukuran
>
> Isi: Maksimal 5 MB, tapi foto yang kamu unggah masih lebih besar. Kompres dulu, atau gunakan foto dengan resolusi lebih kecil.
>
> Tombol: Pilih foto lain

*English gloss of output:* Title: *"ID card photo exceeds size limit"* (sentence case, preserving acronym `KTP`). Body: *"Maximum 5 MB, and the photo you uploaded is larger. Compress it first, or use a lower-resolution photo."* Button: *"Choose another photo"* (names the concrete next action in sentence case).

Findings: zero. Sentence case is applied consistently across title, body, and button; the exact limit is stated; two actionable remedies are offered; and the button label names the concrete next step.

## Example 4: Undergraduate Thesis Background (bahasa-peneliti)

Prompt (Indonesian):

> Tulis satu paragraf latar belakang (4-6 kalimat) untuk proposal skripsi tentang pengaruh intensitas penggunaan media sosial terhadap kesehatan mental remaja di Indonesia. Ragam resmi. Data yang tersedia dan boleh dipakai hanya ini: survei APJII 2024 mencatat penetrasi internet Indonesia 79,5%; laporan We Are Social Januari 2025 mencatat rata-rata pemakaian media sosial orang Indonesia 3 jam 11 menit per hari.

*English gloss of prompt:* Write one background paragraph (4–6 sentences) for an undergraduate thesis (*skripsi*) proposal on the effect of social media usage intensity on adolescent mental health in Indonesia. Formal register. Only the following supplied data may be cited: the 2024 APJII survey recording Indonesia's internet penetration at 79.5%, and the January 2025 We Are Social report recording Indonesians' average daily social media use at 3 hours 11 minutes.

### ❌ Without skill (Sonnet 5)

> Perkembangan teknologi digital telah mengubah secara mendasar pola komunikasi dan interaksi sosial masyarakat Indonesia, sebagaimana tercermin dari tingkat penetrasi internet yang telah mencapai 79,5% menurut survei Asosiasi Penyelenggara Jasa Internet Indonesia (APJII) tahun 2024. Kondisi ini sejalan dengan tingginya intensitas penggunaan media sosial di kalangan masyarakat Indonesia, yang menurut laporan We Are Social edisi Januari 2025 rata-rata mencapai 3 jam 11 menit per hari. Remaja merupakan salah satu kelompok pengguna yang paling intensif berinteraksi dengan platform tersebut karena tumbuh dan berkembang bersamaan dengan pesatnya kemajuan teknologi digital. Tingginya durasi keterpaparan pada media sosial ini menimbulkan kekhawatiran terhadap dampaknya bagi kondisi psikologis remaja, mengingat masa remaja merupakan tahap perkembangan yang krusial bagi pembentukan identitas diri dan kestabilan emosi. Hingga kini, kajian yang secara khusus mengungkap keterkaitan antara intensitas penggunaan media sosial dan kesehatan mental remaja di Indonesia masih perlu terus dikembangkan agar dapat memberikan gambaran yang lebih komprehensif. Berdasarkan uraian tersebut, penelitian ini dilakukan untuk mengkaji pengaruh intensitas penggunaan media sosial terhadap kesehatan mental remaja di Indonesia.

Findings (5):

1. Cosmic throat-clearing opener *"Perkembangan teknologi digital telah mengubah…"* ("The development of digital technology has fundamentally transformed…") → classic Indonesian thesis slop explicitly banned in `bahasa-peneliti` (family L1).
2. *"Krusial"* ("crucial") → banned AI-slop vocabulary item, violates L5.
3. *"Kelompok pengguna yang paling intensif"* ("one of the most intensive user groups") → unsupported ranking claim without data (the permitted sources never state adolescents are the most intensive users) → violates L8.
4. *"Masih perlu terus dikembangkan agar dapat memberikan gambaran yang lebih komprehensif"* ("still needs to be continually developed to provide a more comprehensive picture") → hollow, content-free research gap statement.
5. Opening sentence runs 33 words with stacked subordinate clauses, and all six sentences have nearly uniform length → violates Indonesian effective academic sentence rules (*kalimat efektif*).

### ✅ With skill (Sonnet 5)

> Survei Asosiasi Penyelenggara Jasa Internet Indonesia (APJII) tahun 2024 mencatat penetrasi internet nasional mencapai 79,5%. Laporan We Are Social edisi Januari 2025 turut mencatat rata-rata pengguna di Indonesia, termasuk remaja, mengakses media sosial selama 3 jam 11 menit per hari. Durasi tersebut bersinggungan langsung dengan waktu tidur, waktu belajar, dan waktu interaksi tatap muka remaja. Sejauh mana intensitas penggunaan tersebut memengaruhi kesehatan mental mereka masih perlu dikaji secara khusus dalam konteks Indonesia. Penelitian ini bertujuan menguji pengaruh intensitas penggunaan media sosial terhadap kesehatan mental remaja di Indonesia.

*English gloss of output:* Opens directly with the 2024 APJII figure (79.5%) in sentence 1 and the Jan 2025 We Are Social figure (3h 11m/day) in sentence 2 without fabricated rankings; links that daily duration concretely to adolescents' sleep time, study time, and face-to-face interaction time in parallel phrasing (*"waktu tidur, waktu belajar, dan waktu interaksi tatap muka"*); states a direct empirical research question/gap; and states the study objective using the standard impersonal subject *"Penelitian ini"* ("This study").

Findings: zero. Sentence 1 leads directly with empirical data, the paragraph follows the data-backed phenomenon → specific gap → study objective arc, self-reference follows the impersonal *"penelitian ini"* convention, and not a single claim or source is fabricated outside the two provided data points. During its final verification pass, the model even caught and fixed parallel noun structure across its own three-item list.

## Cross-Model and Cross-Condition Comparison (Example 1 Prompt)

Ten trials using the exact same Instagram caption prompt. "Issues" is the count of rule violations found via manual audit; token counts and durations were taken directly from each subagent's usage metrics.

| Model | Condition | Issues | Most notable findings | Tokens | Duration |
|---|---|---|---|---|---|
| Haiku 4.5 | Without skill | 6 | 4 decorative emojis, 8 hashtags, vague CTA *"nikmatin kemudahannya"* ("enjoy the convenience"), unanchored claims, English filler *"Win-win!"* | 30,198 | 6 s |
| Haiku 4.5 | With skill | 2 | Dropped deadline year (*"sampai 31 Oktober"* without 2026); unnecessary English word *"Caranya simple"* ("The way is simple") | 57,376 | 79 s |
| Sonnet 5 | Without skill | 5 | Em dash, rule-of-three closer, 9 hashtags, claim exceeding the brief | 44,203 | 22 s |
| Sonnet 5 | Generic instruction | 2 | Em dash still slipped through; dual CTAs (activate + check link in bio) | 52,361 | 118 s |
| Sonnet 5 | With skill | 0 | In-app integration assumption explicitly documented | 100,865 | 376 s |
| Opus 5 | Without skill | 7 | 2× em dashes, 10 hashtags, dual CTAs, fabricated fact *"nggak pakai biaya pendaftaran"* ("no registration fee"), Markdown bold inside an IG caption | 37,127 | 13 s |
| Opus 5 | With skill | 0 | Used established Indonesian equivalent *"pindai"* (for "scan") per the term-equivalents reference | 77,860 | 160 s |
| Fable 5 | Without skill | 1 | Fabricated time figure *"nggak sampai lima menit"* ("takes less than five minutes") | 40,589 | 55 s |
| Fable 5 | Generic instruction | 1 | Disguised speed claim *"kelar sebelum gorengan habis"* ("done before you finish your fritters"); undocumented assumption | 41,387 | 70 s |
| Fable 5 | With skill | 0 | Reported removing its own fabricated duration claim during the final audit pass | 78,767 | 263 s |

Four takeaways from this table:

1. **The skill levels quality across model tiers.** Haiku with the skill (2 minor issues) beat Opus without the skill (7 issues). Explicit written rules matter more than model size.
2. **Smarter models produce subtler stylistic slop, but factual honesty is still not automatic.** Fable's raw output without the skill was already clean of obvious clichés, yet it still invented *"nggak sampai lima menit"* ("less than five minutes"), which never appeared in the brief. With the skill, it caught and deleted that claim and documented its assumptions; the ban on inventing evidence is an explicit `bahasa-marketing` rule.
3. **A generic "avoid AI style" instruction helps, but does not replace an explicit checklist.** Under generic instructions, Sonnet still let an em dash through because "avoid clichés" never tells the model which specific markers to look for; banned-phrase tables, hashtag caps, and mandatory assumption logging represent concrete domain knowledge, not mere good intentions.
4. **The cost is real: running with the skill consumes roughly 2× the tokens and takes significantly longer** because the model reads four to six files and runs a structured audit. When generating many short texts within a single session, load the skill once at the start; files already in context do not need to be re-read.

One additional observation: six out of ten outputs independently converged on a conversational *"Bisa QRIS?"* ("Can I pay with QRIS?") opener without seeing one another. Models naturally converge on opening ideas; what the skill differentiates is not the creative hook idea, but discipline around factual claims, formatting conventions, and self-auditing.

## Four Categories with the Same Model (Sonnet 5)

| Example | Category | Issues without skill | Issues with skill | Most noticeable difference |
|---|---|---|---|---|
| 1. Instagram caption | marketing | 5 | 0 | Em dash and triple closer gone; hashtags cut from 9 to 4; claims bounded strictly by brief |
| 2. Article title + opener | seo | 5 | 0 | 72-char Title Case title became 60-char sentence case; promising meta-opener became direct answer |
| 3. App error message | website | 2 | 0 | UI sentence-case capitalization convention enforced; pronoun override explicitly documented |
| 4. Thesis background | peneliti | 5 | 0 | Cosmic cliché opener replaced by empirical data in sentence 1; *"krusial"* and vague research gap eliminated |

The app error message illustrates the lower bound: on a 30-word UI string, a capable model without the skill is already close to right, and the skill's value lies primarily in convention consistency. The longer and more open-ended the format (SEO articles, academic backgrounds), the wider the quality gap becomes.

## Reproducing the Trials

When the package is installed as a plugin (see [README](README.md#instalasi)), skills trigger automatically from their descriptions and the wrapper prompt below is unnecessary. The trials in this document used an explicit wrapper prompt because they were executed inside isolated subagents without the plugin installed:

```text
You will complete a single writing task using the "bahasa-skills" skill package in this repository.

Mandatory steps, in exact order:
1. Read SKILL.md at the repository root (the package routing guide).
2. Follow its routing instructions: read skills/bahasa-inti/SKILL.md, then the matching
   category SKILL.md, then the relevant references/ files (at minimum frasa-terlarang.md).
3. Complete the user's request following the full skill protocol, then run the Mandatory
   Checklist in bahasa-inti plus the supplementary category checklist until every item passes.

User request:
"<prompt>"
```

## Methodology and Limitations

- Models tested: `claude-haiku-4-5`, `claude-sonnet-5`, `claude-opus-5`, `claude-fable-5`; all run as Claude Code subagents using the session's default thinking configuration. Thinking budget was not varied per agent because it cannot be controlled via subagent invocation; only the model and instruction condition were varied.
- One run per cell rather than an average across multiple runs, so issue counts, token usage, and durations are indicative rather than formal benchmarks.
- Violation scoring was performed manually against the `bahasa-inti` Mandatory Checklist and each category's supplementary checklist. Audits of this kind involve gray areas; the counts reported here apply a uniform interpretation across all outputs.
- Figures supplied in the test prompts (APJII 2024, We Are Social January 2025, the 50/30/20 rule) were provided solely to test citation fidelity; verifying real-world figures remains the user's responsibility.
- Haiku's "with skill" output included brief process commentary outside the requested output format; only its final delivered text was scored.
