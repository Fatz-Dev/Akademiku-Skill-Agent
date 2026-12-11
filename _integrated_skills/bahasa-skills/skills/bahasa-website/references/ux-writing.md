# UX Writing: Interface Components

The four standards (clear, concise, consistent, useful) cascade down to every component. Examples below use *kamu* (casual "you"); swap to *Anda* (formal "you") for formal products, and never mix the two.

## Product Voice

Personification (method used by Gojek and tiket.com practitioners): first write 3 adjectives defining the product persona (for example, `"teman yang sigap, hangat, tidak lebay"` [a responsive, warm friend who isn't over-dramatic]), then test every string against it: "would this person say it like this?"

Gojek's voice pillars as a reference example (not a default for every product): *colloquial* (everyday conversational Indonesian, light dad-joke humor allowed), *bright* (looks on the bright side even when things fail, never whiny), *empathetic* (focused on helping the user). A digital bank will choose very different pillars: calm, precise, reassuring.

Empathy does not mean apologizing excessively. One `"maaf"` (sorry) on a system failure is enough; three `"mohon maaf atas ketidaknyamanannya"` (we apologize for the inconvenience) in a single flow sounds like a panicking robot.

## Buttons & Links

- Verb + object/outcome: `"Simpan perubahan"` (Save changes), `"Kirim ulasan"` (Submit review), `"Bayar Rp150.000"` (Pay Rp150,000 — stating the exact amount on a payment button reduces sticker shock).
- Prohibitions: `"Klik di sini"` (Click here), `"Submit"`, `"OK"` for consequential actions, `"Ya/Tidak"` (Yes/No) on destructive dialogs.
- Action pairs: primary button uses the action verb; secondary uses `"Batal"` (Cancel) or an honest alternative (`"Nanti saja"` [Maybe later]).
- Inline links name their destination: `"Lihat syarat lengkap"` (View full terms), never `"di sini"` (here).
- Label capitalization: sentence case (`"Simpan perubahan"`), not Title Case; keep consistent product-wide.

## Error Messages

Formula: **[what happened, in plain language] + [how to fix it] (+ action button)**. Never blame the user (`"karena Anda…"` [because you…]), never dramatize (`"GAGAL TOTAL"` [TOTAL FAILURE]), and never use raw technical jargon (`"unprocessable entity"`).

| Situation | Poor | Good |
|---|---|---|
| Email validation | `"Email tidak valid"` (Invalid email) | `"Formatnya belum lengkap. Contoh: nama@domain.com"` (Format isn't complete yet. Example: name@domain.com) |
| Login failed | `"Autentikasi gagal"` (Authentication failed) | `"Email atau kata sandi salah. Coba lagi, atau klik 'Lupa kata sandi'."` (Incorrect email or password. Try again, or click 'Forgot password'.) |
| Connection | `"Network error occurred"` | `"Internetmu terputus. Cek koneksi, lalu coba lagi."` (Your internet disconnected. Check your connection, then try again.) + `[Coba lagi]` (Retry) |
| Server (5xx) | `"Terjadi kesalahan sistem"` (System error occurred) | `"Servernya lagi bermasalah, bukan salahmu. Tunggu sebentar, lalu coba lagi. Masih gagal? Hubungi kami di …"` (Our server is having trouble — not your fault. Wait a moment, then try again. Still failing? Contact us at …) |
| Out of stock at checkout | `"Item unavailable"` | `"Yah, ukuran M baru saja habis. Ukuran L masih ada, atau simpan dulu di wishlist?"` (Aw, size M just sold out. Size L is still available, or save it to your wishlist first?) |

Local metaphors (Gojek style: calling a busy server `"padat merayap"` [bumper-to-bumper traffic]) are appropriate only when the product persona is genuinely playful, and a way out of the error must still be stated.

## Forms

- Place labels above fields, always visible. Placeholders hold sample inputs (`"cth: 081234567890"` [e.g., 081234567890]) and disappear on typing; therefore, placeholders never replace labels.
- Show helper text *before* an error occurs for strict formats: `"Min. 8 karakter dengan 1 angka"` (Min. 8 characters with 1 number).
- Validate inline when the user finishes filling a field (on blur), not after clicking submit.
- One specific error message per field. Never summarize `"Ada 3 kesalahan pada form"` (There are 3 errors in the form) without flagging the exact fields.
- Mark optional fields with `"(opsional)"` (optional), rather than marking required ones with asterisks alone.
- Ask only for necessary data; every extra field lowers form completion rates.

## Empty States

Three jobs: (1) state that it is empty, (2) explain how to populate it, (3) provide one starter button.

> ❌ "Belum ada data." *(No data yet.)*
> ✅ "Belum ada transaksi bulan ini. Transaksi pertamamu akan muncul di sini begitu ada penjualan. [Buat transaksi]"
> *(Gloss: "No transactions this month yet. Your first transaction will appear here as soon as you make a sale. [Create transaction]")*

Tokopedia pattern (wishlist): `"Yah, Wishlist-mu masih kosong"` (Aw, your Wishlist is still empty) + how to add (`"ketuk ♡ pada produk idamanmu"` [tap ♡ on your dream products]) + `[Telusuri Produk]` (Browse Products). Notice `"produk idaman"` (dream/coveted product): an idiomatic Indonesian phrase rather than a stiff literal translation like `"daftar keinginan"` (wish list).

## Onboarding & Permissions

- Request permissions (notifications, location, camera) with a user-benefiting reason right before they are needed: `"Nyalakan notifikasi biar tahu pas pesananmu sampai"` (Turn on notifications so you know right when your order arrives). Never trigger permission prompts in the very first second of opening the app.
- Maximum 3 intro screens, each highlighting one concrete benefit; always provide `"Lewati"` (Skip).
- Never explain what is already obvious (`"Ini tombol beranda"` [This is the home button]).

## Notifications, Toasts, Dialogs

- Success toast: news + key detail: `"Tersimpan. Draf bisa diakses di menu Draf."` (Saved. You can access drafts in the Drafts menu.) Auto-dismisses; never use a toast for errors that require user action.
- Push notifications: put the core message in the first line, not `"Halo!"` (Hello!), because users decide from the lock screen. Never send `"Kami kangen kamu 🥺"` (We miss you 🥺) with zero substance.
- Interruption dialogs are strictly for decisions that genuinely halt the flow. Make the title the question and the buttons the answers (`"Simpan sebagai draf?"` [Save as draft?] `[Buang]` [Discard] `[Simpan]` [Save]).

## Frequently Bungled Micro-Details

- `"Silakan"` (standard spelling for "please go ahead", NOT *silahkan*). Most interface prompts do not even need `"silakan"`: `"Masukkan email"` (Enter email) is already polite.
- `"Gratis"` (Free) does not need `"100%"`.
- Interface numbers use Indonesian formatting: `Rp1.500.000` (periods for thousands, no space after `Rp`); `"10rb"` (10k) is fine in tight spaces if used consistently.
- Dates: `"14 Sep 2026"` or `"14 September 2026"` (day-month-year); never mix English month-first order like `"Sep 14"`.
- State the Indonesian time zone when relevant: `"Webinar 19.00 WIB"` (WIB = Western Indonesian Time; period separator between hours and minutes).
- Ellipsis on in-progress states: `"Mengunggah…"` (Uploading… — three dots / single ellipsis character), never `"Mengunggah...."` (four dots).
