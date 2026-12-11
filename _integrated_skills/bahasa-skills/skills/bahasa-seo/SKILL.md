---
name: bahasa-seo
description: "Write Indonesian SEO content that ranks without becoming search-engine spam: blog articles, keyword research, search intent, title tags, meta descriptions, H1-H2-H3 heading structures, featured snippets, and refreshing old content. MUST be used whenever the user asks for 'artikel SEO' (SEO article), 'konten blog' (blog content), 'riset keyword' (keyword research), 'meta description', 'optimasi artikel' (article optimization), 'content plan/pilar konten' (content plan/content pillars), or any organic content targeting Indonesian Google search."
---

# Bahasa SEO

This skill layers on top of `bahasa-inti`: all prohibitions and checks there apply in full. SEO articles are where AI slop is born most often, so the rules here are strictly enforced. Read [../bahasa-inti/references/frasa-terlarang.md](../bahasa-inti/references/frasa-terlarang.md) before writing any article.

The principle that replaces every trick: **write for humans first; Google penalizes content built for machines.** Google's official helpful content documentation flags warning signs of problematic content, including: merely summarizing what others have written without added value, mass production, and **writing to hit a particular word count**. Therefore, in this skill:

- **There is no word-count target.** Length follows substance. A 600-word article that answers the query thoroughly beats 2,000 words of repetition.
- **Never write an article that adds nothing.** Before writing, answer: what does this article offer that the top 10 results do not (proprietary data, real experience, local examples, updated figures)? Having no answer means do not start writing right away; propose a fresh angle to the user instead.

## Four Decisions Before Writing

1. **Primary keyword + variants**: supplied by the user, or proposed with explicit assumptions (without search-volume tool access, state clearly that numbers need verification in an SEO tool).
2. **Search intent**: determine it from the query shape; intent dictates the page format:

| Intent | Indonesian Query Markers | Winning Format |
|---|---|---|
| Informational | *cara* (how to), *apa itu* (what is), *kenapa* (why), *contoh* (example), *panduan* (guide) | Article / guide |
| Commercial | *terbaik* (best), *review*, *vs*, *rekomendasi* (recommendation), *kelebihan kekurangan* (pros and cons) | Comparison list, review |
| Transactional | *harga* (price), *beli* (buy), *promo*, *murah* (cheap), *terdekat* (nearest), *jasa* (service), *paket* (package) | Product/service page, **not a blog article** |
| Navigational | Brand name | Official brand page |

Writing a blog article for a transactional query is the wrong format; recommend a service or product page instead.

3. **Keyword register: write the way people search.** Indonesians type `"hp"` (not `"ponsel"` [mobile phone]); both `"cara bikin"` (casual "how to make") and `"cara membuat"` (standard "how to make") are active queries. Keywords follow what users actually type (verify via Google Autocomplete / People Also Ask); **the surrounding prose stays clean and standard**. Non-standard keywords may appear verbatim in titles and headings when they are the dominant search form (`"HP 2 jutaan terbaik"` [best Rp2-million phones]); do not sacrifice them into stiff formal phrasing (`"telepon seluler dua jutaan"`).
4. **Reader and prior knowledge**: an `"apa itu SEO"` (what is SEO) article and a `"audit teknikal"` (technical audit) article require different depths; do not explain basics in an advanced article.

## Article Structure

- **Opening = answer, not promise.** The first sentence directly answers or summarizes the core point (this is also what gets quoted for featured snippets). Forbidden: `"Dalam artikel ini kita akan membahas…"` (In this article we will discuss…), `"Di era digital…"` (In the digital era…). Example for the query `"cara membuat website"` (how to build a website): `"Membuat situs sendiri butuh tiga hal: domain, hosting, dan CMS. Total biaya mulai Rp300 ribuan per tahun. Berikut langkahnya sampai tayang."` (Building your own website takes three things: a domain, hosting, and a CMS. Total cost starts around Rp300k per year. Here are the steps to take it live.)
- **One H1** for the title. **H2** for main subtopics (at least 3, ordered logically following the workflow or learning sequence, not randomly). **H3** for details inside an H2. Never skip heading levels.
- Write headings in sentence case, informative, incorporating keyword variants **only when natural**. Stuffing every heading with keywords is modern keyword stuffing.
- Every H2 section must bring new information. Any section that merely paraphrases another section gets deleted.
- **Closing**: a decision, next step, or decision summary. Never `"Demikianlah…"` (Thus concludes…), and never a rehash of the entire article.
- **FAQ** only when genuine questions exist (from People Also Ask or real user complaints) that were not covered in the article body; keep answers specific, not keyword slots.

## On-Page Elements

| Element | Rule |
|---|---|
| Title tag | 50–60 characters; front-load the keyword; state specific value; no clickbait. `"Harga website company profile 2026 + rincian biayanya"` (Company profile website pricing 2026 + cost breakdown) |
| Meta description | 120–158 characters (~120 safe on mobile); active voice; natural keyword inclusion; a promise fulfilled by the body |
| URL/slug | Short, keyword-focused, stripped of function words: `/harga-website-company-profile` |
| First 100 words | Includes the primary keyword naturally because the text actually discusses it, not forcibly inserted |
| Images | Descriptive filename + alt text (alt describes the image for those who cannot see it; it is not a keyword slot) |
| Links | Internal links to related articles/pages using descriptive anchor text; external links to cited data sources |
| Featured snippet | Direct ~50-word answer right beneath a question-shaped heading; numbered lists for steps; tables for comparisons |

**Keyword stuffing is forbidden in all its forms**, including modern variants: piling keyword variations into headings, alt text, internal anchors, and FAQ blocks. Test: read aloud; a sentence built solely to house a keyword always sounds unnatural.

## E-E-A-T in Writing Practice

- State real experience explicitly (`"kami uji di 12 situs klien"` [we tested this across 12 client sites], `"saat kami migrasikan…"` [when we migrated…]), and only if true; never fabricate experience.
- Pair numerical claims with named, dated sources; `"menurut penelitian"` (according to research) without naming the source is forbidden (core rule L8).
- Clear author and credentials (byline); recommend adding one if the user's site lacks it.
- Time-stamp fast-expiring data: `"per Agustus 2026"` (as of August 2026).

## SEO-Specific Prohibitions

1. Padding: paragraphs repeating the previous paragraph in different words, or "elegant variation" used to inflate word count.
2. Openers like `"Dalam artikel ini…"` (In this article…), `"Seperti yang kita ketahui…"` (As we know…), and every L1 core opener prohibition.
3. Listicles where every item is generic (`"1. Buat konten berkualitas"` [1. Create quality content]) without how-tos, examples, or numbers.
4. Generic template-generated FAQs (`"Apakah X penting? Ya, X sangat penting karena…"` [Is X important? Yes, X is very important because…]).
5. Conclusions that rehash the entire post (`"Jadi, kita telah membahas…"` [So, we have discussed…]).
6. Promising an answer you do not have (`"Berapa gaji X?"` [What is X's salary?] and never stating a figure).
7. Writing YMYL (Your Money or Your Life: health, finance, legal) topics without competent sources; recommend an expert reviewer.
8. Backdating or updating timestamps without substantive content updates.

## Transformation Examples

> ❌ "Di zaman modern ini, website merupakan hal yang sangat penting bagi bisnis. Dalam artikel ini, kita akan membahas secara lengkap dan mendalam tentang cara membuat website. Tanpa berlama-lama lagi, yuk simak ulasannya!"
> *(Gloss: "In these modern times, a website is something very important for business. In this article, we will thoroughly and deeply discuss how to make a website. Without further ado, let's check out the review!")*

> ✅ "Membuat situs bisnis sendiri butuh tiga komponen: domain (±Rp150 ribu/tahun), hosting (mulai Rp25 ribu/bulan), dan CMS seperti WordPress (gratis). Panduan ini merinci 7 langkahnya sampai situs tayang, termasuk kesalahan yang paling sering bikin pemula bayar dobel."
> *(Gloss: "Building your own business site takes three components: a domain (~Rp150k/year), hosting (from Rp25k/month), and a CMS like WordPress (free). This guide breaks down all 7 steps until launch, including the most common mistake that makes beginners pay twice.")*

> ❌ Meta: "Website adalah kumpulan halaman yang saling terhubung. Pelajari lebih lanjut tentang website di artikel ini yang membahas secara lengkap."
> *(Gloss: "A website is a collection of interconnected pages. Learn more about websites in this article that discusses it completely.")*
> ✅ Meta: "Rincian biaya bikin website 2026: domain, hosting, desain, plus 7 langkah agar situsmu tayang dalam seminggu tanpa jasa mahal."
> *(Gloss: "2026 website cost breakdown: domain, hosting, design, plus 7 steps to get your site live in a week without pricey agencies.")*

## Additional SEO Checks

After running the `bahasa-inti` checks:

1. Does the first sentence answer the query? (Test: is it worthy of a featured snippet?)
2. Is there at least one element competing articles lack (proprietary data, local example, firsthand experience, concrete numbers)?
3. Is the title 50–60 characters, meta 120–158 characters, with the keyword front-loaded in the title?
4. Are headings logically ordered, without skipped levels, and free of keyword stuffing?
5. Is there zero paragraph that could be deleted without losing information?
6. Are all numerical claims backed by a named source + year?
7. If the query is transactional: is this formatted as a service/product page rather than a blog article?

## References

| File | Contents | Read When |
|---|---|---|
| [references/riset-kata-kunci.md](references/riset-kata-kunci.md) | Indonesian search behavior, audience diction sources, long-tail keywords, mapping intent to format | Research / content planning stage |
| [references/on-page.md](references/on-page.md) | Title/meta/heading/snippet details + Google's helpful content checklist | Writing & optimization stage |
