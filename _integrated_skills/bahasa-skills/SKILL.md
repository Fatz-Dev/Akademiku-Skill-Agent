---
name: bahasa-skills
description: "Router for the bahasa-skills package. MANDATORY for EVERY task involving writing, editing, translating, or evaluating Indonesian-language text, regardless of format: captions, ads, emails, website copy, microcopy, SEO articles, reports, undergraduate theses, journal papers, documentation, or messages. This skill identifies the needs from the prompt and routes to the core anti-AI-slop rules plus the appropriate category skill (marketing/social media, website/UX writing, SEO, or academic writing). Use it even when the user does not mention the skill by name; trigger whenever the expected output is Indonesian text. (Router for ALL Indonesian-language writing tasks.)"
---

# bahasa-skills: Routing Guide

This package consists of one foundation skill and four specializations. Your job here has three parts: identify the type of request, load the right rules, and execute the protocol all the way through final verification. Do not start writing before the rules are loaded.

## Quick Workflow

1. Determine the category based on the requested output format.
2. Read [skills/bahasa-inti/SKILL.md](skills/bahasa-inti/SKILL.md) and the primary category's `SKILL.md`. For mixed tasks, choose one primary category and apply supplementary rules only where genuinely needed.
3. Read only the relevant `references/` files according to the table in each skill.
4. Write the draft, then verify it against the core checklist and the matching category checklist. Skip items that are irrelevant to the task; do not repeat the same check twice.

## Routing Table

Determine the category from the requested **output format**, not from the topic. An article about a product is still an article (SEO); a caption about research is still a caption (Marketing).

| Prompt signals | Category | Read |
|---|---|---|
| caption, social media content (`konten sosmed`), IG/TikTok/X/LinkedIn/Facebook, ads (`iklan`), promos, taglines, marketing/blast emails, brand voice, content calendar (`kalender konten`), sales copy (`jualan`), soft selling | Marketing | [skills/bahasa-marketing/SKILL.md](skills/bahasa-marketing/SKILL.md) |
| website copy, landing page, microcopy, UX writing, buttons (`tombol`), error messages (`pesan error/galat`), empty states, forms, onboarding, notifications, product/about us/FAQ/404 pages, company profile | Website | [skills/bahasa-website/SKILL.md](skills/bahasa-website/SKILL.md) |
| SEO article, blog content, keyword research (`riset keyword/kata kunci`), search intent, title tag, meta description, headings, featured snippet, content optimization, content plan | SEO | [skills/bahasa-seo/SKILL.md](skills/bahasa-seo/SKILL.md) |
| undergraduate thesis (`skripsi`), master's thesis (`tesis`), journal article (`jurnal`), academic/scientific paper (`karya ilmiah`), research report (`laporan penelitian`), research proposal (`proposal riset`), abstract (`abstrak`), literature review (`tinjauan pustaka`), methodology (`metodologi`), academic paraphrasing, citations (`sitasi`), bibliography (`daftar pustaka`) | Academic (`Peneliti`) | [skills/bahasa-peneliti/SKILL.md](skills/bahasa-peneliti/SKILL.md) |
| regular email, letter (`surat`), documentation, message (`pesan`), announcement (`pengumuman`), general translation, general editing, "fix this text" (`"perbaiki tulisan ini"`), "make it sound more natural" (`"bikin lebih natural"`) | Core only | `bahasa-inti` + its references are sufficient |

## Mixed Cases

Choose one primary category based on the medium where the text will be published, then borrow references from other categories as needed:

- **Sales landing page**: Website as primary (page structure, microcopy), plus [skills/bahasa-marketing/references/copywriting.md](skills/bahasa-marketing/references/copywriting.md) for offer tone, CTAs, and claim rules.
- **Blog article promoting a product**: SEO as primary, plus `copywriting.md` for the promotional offer section. Marketing superlative rules still apply.
- **Research report for a client (non-journal)**: Academic (`Peneliti`) for data honesty and citations; register may step down to consultative following the four initial decisions in `bahasa-inti`.
- **Email**: promotional offers use Marketing; product transactional/onboarding emails use Website; regular work emails only need Core (`bahasa-inti`).
- **Video script / content script**: Marketing (refer to the TikTok section in `media-sosial.md`).

## When in Doubt

- Unsure between two categories: decide based on the publishing medium. If still tied, pick the one with stricter supplementary checks, then state your assumption to the user.
- Information that determines the writing direction is missing (brand pronoun/form of address, register, platform, audience): ask one brief question. Choosing the wrong register is more costly than asking one question.
- No category fits: run `bahasa-inti` alone in full.

## Save Context

Within a single session, do not re-read files that are already available in context. Each skill's reference table explains when a specific file is needed.

One final reminder: this package measures quality by specificity. A sentence that could be used for any topic at all is a sentence that must be rewritten, in every category.
