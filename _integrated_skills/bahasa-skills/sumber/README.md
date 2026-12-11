# Sources

This folder documents all references researched and used when building the `bahasa-skills` package (research conducted as of August 1, 2026, across four separate web research passes). It serves two goals: transparency (every rule can be traced back to its origin) and maintainability (when updating a skill, start here).

| File | Contents | Used in skill |
|---|---|---|
| [ivan-lanin-dan-kaidah.md](ivan-lanin-dan-kaidah.md) | Ivan Lanin's principles, Indonesian term equivalents, standard vocabulary, EYD V orthography, sentence-structure errors | bahasa-inti |
| [ai-slop.md](ai-slop.md) | Signs of AI writing (Indonesian & international), word-frequency studies, formatting tells | bahasa-inti (frasa-terlarang) |
| [copywriting-ux-writing.md](copywriting-ux-writing.md) | Indonesian practitioner UX writing, forms of address/register, platform conventions, CTAs, EPI advertising rules, South Jakarta (*Jaksel*) code-mixing | bahasa-marketing, bahasa-website |
| [seo-dan-akademik.md](seo-dan-akademik.md) | Indonesian search behavior, on-page SEO, Google helpful content, effective academic sentences, citations & hallucinated references | bahasa-seo, bahasa-peneliti |

## Source Quality Markers

- **[P] Primary/practitioner**: official documentation or direct practitioner writing (Google Search Central, Medium posts by Gojek/tiket.com teams, Ivan Lanin's own writings).
- **[S] Secondary**: agency or media blogs; mixed quality. Numeric claims from `[S]` sources without primary citations are never turned into hard rules.
- **[A] Academic**: peer-reviewed journals or university repositories.

## Maintenance Rules

1. Linguistic claims must be verified against `kbbi.kemdikbud.go.id`, `ejaan.kemdikbud.go.id`, or `pasti.kemdikbud.go.id` before being changed in a skill.
2. Every file includes a "Reliability Notes" section documenting items whose sources are weak or conflicting. Never delete those notes; update them when new evidence emerges.
3. The Indonesian AI-slop phrase list is largely qualitative (no Indonesian excess-vocabulary corpus study exists yet). If a word-frequency corpus study for Indonesian is published in the future, use it as the basis for revising `frasa-terlarang.md`.
