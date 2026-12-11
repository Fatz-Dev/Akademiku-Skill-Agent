---
name: bahasa-website
description: "Write Indonesian website and interface text: UX writing, microcopy, button labels, error messages, empty states, forms, notifications, onboarding, landing pages, product pages, about us, FAQs, and 404 pages. MUST be used whenever the user asks for 'copy website' (website copy), 'teks landing page' (landing page text), 'microcopy', 'UX writing', 'pesan error' (error messages), 'wording tombol' (button wording), 'copy halaman' (page copy), 'konten web company profile' (company profile web content), or any text displayed on an Indonesian website or app."
---

# Bahasa Website

This skill layers on top of `bahasa-inti`: all prohibitions and checks there apply in full. When available, also read [../bahasa-inti/references/frasa-terlarang.md](../bahasa-inti/references/frasa-terlarang.md).

Interface copy differs from articles: it is scanned mid-task, often while the user is frustrated. There are four standards, formulated by Indonesian UX writing practitioners (dwinawan.com; Gojek and tiket.com UX writers use similar variants): **clear** (unambiguous), **concise** (uncluttered), **consistent** (same terminology and tone across the entire product), and **useful** (guides the next action). When you have to choose, clarity beats brevity, and both beat cleverness.

## Three Decisions Before Writing

1. **Product persona**: imagine the product as a person. A friend? An assistant? A consultant? (Method used by Gojek and tiket.com practitioners.) Every piece of text comes from that single voice.
2. **Form of address**: *kamu* (casual "you" — consumer apps) or *Anda* (formal "you" — financial, B2B, legal documents). One product, one form of address, all the way down to the deepest error message.
3. **Terminology glossary**: before writing across multiple screens, lock in standard terms for recurring concepts (see table below). If the product is already live, follow its existing terms; never introduce synonyms.

## Standard Interface Terminology

There is no national mandate dictating `"Masuk"` vs `"Login"`; what is non-negotiable is **internal consistency**. This skill defaults to standard Indonesian equivalents.

| Concept | Default (Indonesian) | Notes |
|---|---|---|
| Log in / Sign in | **Masuk** | |
| Sign up / Register | **Daftar** | |
| Log out | **Keluar** | |
| Password | **Kata sandi** | |
| Submit | **Kirim** (or outcome verb: **Simpan** [Save], **Bayar** [Pay]) | Never use `"Submit"` |
| Save / Cancel / Delete | **Simpan / Batal / Hapus** | |
| Next / Back | **Lanjut / Kembali** | |
| Retry | **Coba lagi** | |
| Search | **Cari** | |
| Settings | **Pengaturan** | |
| Upload / Download | **Unggah / Unduh** | |
| Edit | **Ubah** | `"Edit"` is acceptable; pick one and stick to it |
| Sign in with Google | **Masuk dengan Google** | |

If an existing product already uses `"Login"`, use `"Login"` everywhere: mixing `"Masuk"` on one screen and `"Login"` on another is worse than choosing either option.

## Rules by Component

**Buttons**: verb naming the outcome of the action, maximum ~3 words: `"Simpan perubahan"` (Save changes), `"Buat akun"` (Create account), `"Bayar Rp150.000"` (Pay Rp150,000). Never use `"Klik di sini"` (Click here), `"OK"`, or `"Ya/Tidak"` (Yes/No) for actions with consequences. Match the button register to the register of the text above it (formal body copy + a slangy `"Gaskeun"` [Let's go!] button is a consistency flaw).

**Error messages**: mandatory formula is **what happened (in plain language) + how to fix it**, without blaming the user, without technical jargon, and without raw error codes.
- ❌ `"Terjadi kesalahan. Silahkan coba lagi."` *(An error occurred. Please try again. — empty, plus misspelled 'silahkan' instead of standard 'silakan')*
- ❌ `"Error 422: Unprocessable Entity"`
- ❌ `"Karena Anda salah memasukkan data…"` *(Because you entered the wrong data… — blames the user)*
- ✅ `"Kata sandi salah. Coba lagi, atau atur ulang lewat 'Lupa kata sandi'."` *(Incorrect password. Try again, or reset it via 'Forgot password'.)*
- ✅ `"Koneksi terputus. Cek Wi-Fi atau kuotamu, lalu coba lagi."` *(Connection lost. Check your Wi-Fi or mobile data, then try again.)* (+ `"Coba lagi"` [Retry] button)

**Empty states**: three jobs. State that it is empty, explain how to fill it, and provide one starter button. Tokopedia pattern example: `"Wishlist-mu masih kosong"` (Your Wishlist is still empty) + how to add items + `"Telusuri Produk"` (Browse Products) button.

**Forms**: labels must always remain visible (placeholders are not a substitute for labels); specific validation messages per error (`"Email belum pakai @"` [Email is missing @], not `"input tidak valid"` [invalid input]); helper text shown *before* errors happen for strict formats (passwords, *NIK* [national ID number]).

**Destructive action confirmations**: name the object and its consequence, and label buttons with the exact actions. `"Hapus 3 foto? Foto yang dihapus tidak bisa dikembalikan."` (Delete 3 photos? Deleted photos cannot be recovered.) `[Batal]` (Cancel) `[Hapus]` (Delete). Never write `"Apakah Anda yakin?"` (Are you sure?) `[Ya]` (Yes) `[Tidak]` (No).

**Notifications & toasts**: single sentence, news first, details second: `"Pesanan dikirim. Perkiraan tiba Kamis."` (Order shipped. Estimated arrival Thursday.) Never open notifications with `"Selamat! 🎉"` (Congratulations! 🎉) for routine events.

## Pages (Landing, Product, About Us)

- **Landing headline**: specific benefit in ~10 words, not a slogan. `"Situs company profile tayang 14 hari, mulai Rp2 juta"` (Company profile website live in 14 days, starting from Rp2 million) beats `"Solusi digital terbaik untuk bisnis Anda"` (The best digital solution for your business). The subheadline explains the mechanism or target user.
- Keep proof adjacent to claims: numbers, client logos, and named testimonials on the same screen/viewport as the claim.
- One page, one primary CTA, repeated across sections with a consistent label.
- **About us (*Tentang kami*)**: specific story (year founded, who, why, numbers), never `"berkomitmen memberikan solusi terbaik dengan mengedepankan profesionalisme"` (committed to providing the best solutions by prioritizing professionalism).
- **FAQ**: questions users genuinely ask, answered directly in the first sentence. FAQs are not a place to stuff keywords.
- **404**: acknowledge the page does not exist and offer a way home (Search / Home / popular links). Light playfulness is fine if the persona supports it; an exit path remains mandatory.

Detailed component and page breakdowns: [references/ux-writing.md](references/ux-writing.md) and [references/halaman-situs.md](references/halaman-situs.md).

## Transformation Examples

> ❌ Button: `"KLIK DISINI UNTUK INFORMASI SELENGKAPNYA!"` *(CLICK HERE FOR COMPLETE INFORMATION! — also misspells 'di sini' as 'disini')*
> ✅ `"Lihat detail paket"` *(View package details)*

> ❌ Hero: `"Selamat datang di website kami. Kami adalah perusahaan yang bergerak di bidang teknologi informasi yang berkomitmen memberikan solusi terbaik."`
> *(Gloss: "Welcome to our website. We are a company operating in the field of information technology committed to providing the best solutions.")*
> ✅ `"Aplikasi kasir untuk warung dan kafe kecil. Catat penjualan, stok, dan laba dari satu ponsel. Gratis untuk 1 outlet."`
> *(Gloss: "POS app for small stalls and cafes. Track sales, stock, and profit from a single phone. Free for 1 outlet.")*

> ❌ Upload error: `"Upload gagal. Silahkan ulangi kembali lagi."` *(Upload failed. Please repeat again once more. — redundant + non-standard spelling)*
> ✅ `"Fotonya kebesaran (maks. 5 MB). Kompres dulu, lalu unggah lagi."` *(The photo is too large (max. 5 MB). Compress it first, then upload again.)*

## Additional Website Checks

After running the `bahasa-inti` checks:

1. Are all labels for the same concept identical across every screen and page?
2. Is the form of address uniform all the way down to error messages and transactional emails?
3. Does every error message explain how to recover from the problem?
4. Do buttons name the outcome of clicking them?
5. Can a first-time visitor understand the headline in a single read?
6. Does the text still make sense when truncated (narrow buttons, single-line notifications)?

## References

| File | Contents | Read When |
|---|---|---|
| [references/ux-writing.md](references/ux-writing.md) | Interface components: buttons, errors, forms, empty states, onboarding, notifications + Gojek/Tokopedia case studies | Writing app/interface microcopy |
| [references/halaman-situs.md](references/halaman-situs.md) | Pages: landing, product, pricing, about us, FAQ, 404 | Writing full-page website copy |
