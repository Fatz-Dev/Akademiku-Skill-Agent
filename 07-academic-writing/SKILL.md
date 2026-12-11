---
name: academic-writing
description: "Stage 07 of the AI Research & Academic Writing Workflow: drafts scientific articles systematically (IMRAD or IM-RAD) and adapts a thesis into a journal article (Slide 05). Applies the verbatim PPT prompts for Paper Structure (b), State-of-the-Art Introduction (c), and Methods Draft (e), the 4 Pillars of Discussion (Slide 17), paragraph anatomy (Slide 20), and the Abstract written last (Slide 22). Fully integrates, without summarizing, bahasa-skills, bahasa-inti, bahasa-peneliti, academic-humanizer, deep-research (report_compiler, apa7, argumentation), and antislop-human. Triggers: stage 07, academic writing, write scientific article, draft introduction, draft methods, write discussion, adapt thesis to journal, write abstract, humanize academic manuscript."
metadata:
  version: "2.0.0"
  stage: "07"
  prev_stage: "06-data-analysis"
  next_stage: "08-quality-control-publication"
  integrated_skills:
    - bahasa-skills
    - bahasa-inti
    - bahasa-peneliti
    - academic-humanizer
    - deep-research
    - antislop-human
---

# Stage 07 — Academic Writing (IMRAD / IM-RAD & Thesis Adaptation)

Drafts a scientific article manuscript from Introduction to Conclusion and Abstract with strict evidence discipline, zero hallucinated references/methods, and a natural academic style free of *AI-slop*, in both Indonesian and English.

> [!IMPORTANT] **Stage 07 Hard Rules**
> 1. **Zero Citations From Memory:** Use ONLY real sources from Stage 03 / the user's verified reference list. Claims that still lack a source must be written as `[CITATION NEEDED: <specific claim>]`.
> 2. **Zero Fictitious Method Steps or Numbers (Slide 31):** Do not add stages, instruments, sample sizes, or numbers that do not exist in Stages 05–06; mark information gaps with `[RESEARCHER DETAIL NEEDED: ...]`.
> 3. **No *Over-Claiming*:** Verbs must match the strength of the evidence (*indicates/suggests/shows* — NOT *proves universally*).
> 4. **Abstract Written Last (Slide 22):** Draft the Abstract only after the entire article body is finished and its numbers are locked.

---

## 1. Integrated Original Skill Guides (Must Read & Apply Without Summarizing)

Before writing or editing a single paragraph, read and fully apply the following original modules from `../_integrated_skills/` without shortening any rule:

1. **For Indonesian Manuscripts (`bahasa-skills` + `bahasa-inti` + `bahasa-peneliti`, Complete).** These skills govern writing Indonesian manuscripts; their Indonesian example phrases stay in Indonesian as quoted examples, and everything else is explained here in English:
   - [`bahasa-skills/SKILL.md`](../_integrated_skills/bahasa-skills/SKILL.md) — category guide & register suitability ([CONTOH.md](../_integrated_skills/bahasa-skills/CONTOH.md) & [sumber/](../_integrated_skills/bahasa-skills/sumber/README.md)).
   - [`bahasa-inti/SKILL.md`](../_integrated_skills/bahasa-inti/SKILL.md) — **4 Initial Decisions**, **10 Hard Prohibitions (L1–L10: era clichés such as "Di era globalisasi", ritual closers, negative parallelism, empty triplets, slop vocabulary such as *"hiruk pikuk"/"lanskap"/"ranah"/"krusial"*, stacked transitions, meta sentences, vague hedging, empty praise, format slop & the em-dash `—`)**, **10 Obligations**, **Grammar Rules**, and all references: [ejaan-eyd.md](../_integrated_skills/bahasa-inti/references/ejaan-eyd.md), [frasa-terlarang.md](../_integrated_skills/bahasa-inti/references/frasa-terlarang.md), [kata-baku.md](../_integrated_skills/bahasa-inti/references/kata-baku.md), and [padanan-istilah.md](../_integrated_skills/bahasa-inti/references/padanan-istilah.md).
   - [`bahasa-peneliti/SKILL.md`](../_integrated_skills/bahasa-peneliti/SKILL.md) — the citation-honesty rule (`[CITATION NEEDED]`), the formal passive register + *"penelitian ini"* ("this study"), effective sentences of $\le 25$ words, subjects without a preposition, academic anti-slop, a 150–250-word abstract anatomy, plus [kalimat-akademik.md](../_integrated_skills/bahasa-peneliti/references/kalimat-akademik.md) and [struktur-sitasi.md](../_integrated_skills/bahasa-peneliti/references/struktur-sitasi.md).
2. **For English Manuscripts (`academic-humanizer`, Complete):**
   - [`academic-humanizer/SKILL.md`](../_integrated_skills/academic-humanizer/SKILL.md) and [examples/before-after.md](../_integrated_skills/academic-humanizer/examples/before-after.md) — fully apply **Layers 1–6**:
     - *Layer 1:* General AI-tell catalog (*delve, underscore, intricate, tapestry, testament, landscape, pivotal, showcase, foster, leverage, realm, seamless*, em-dashes, overlong clause-stacked sentences).
     - *Layer 2 (2.1–2.11):* Academic AI tells (over-claiming verbs, significance hype, empty intensifiers, novelty padding, formulaic openers, connective overuse, contribution-list clichés, citation dumping, hedging-by-vagueness, boilerplate emphasis, >30-word sentences).
     - *Layer 3:* Preserve evidence-tied hedging, passive voice, first-person plural *"we"*, and exact numbers/citations.
     - *Layer 4:* Claim-evidence discipline (*every claim earns its number, figure, or citation*).
     - *Layer 5:* Voice and venue matching.
     - *Layer 6:* Funding-proposal mode (NSF/NIH) when the user is drafting a research grant proposal.
3. **For Argument Building, APA 7.0 Format & Reporting (`deep-research` + `antislop-human`, Complete):**
   - [report_compiler_agent.md](../_integrated_skills/deep-research/agents/report_compiler_agent.md), [apa7_style_guide.md](../_integrated_skills/deep-research/references/apa7_style_guide.md), [argumentation_reasoning_framework.md](../_integrated_skills/deep-research/references/argumentation_reasoning_framework.md) (Toulmin model, Bradford Hill causality criteria), and [prisma_report_template.md](../_integrated_skills/deep-research/templates/prisma_report_template.md).
   - [`antislop-human/SKILL.md`](../_integrated_skills/antislop-human/SKILL.md) & [A11Y-PATTERNS.md](../_integrated_skills/antislop-human/references/A11Y-PATTERNS.md) when presenting tables/HTML reports/interactive web content, so that heading semantics, table labels, and contrast requirements are met.
4. **Curated Education-Research Extensions (`education-skills/`):** [argument-structure-scaffold-generator](../_integrated_skills/education-skills/literacy-critical-thinking/argument-structure-scaffold-generator/SKILL.md) (Toulmin/PEEL/CER), [disciplinary-writing-scaffold](../_integrated_skills/education-skills/literacy-critical-thinking/disciplinary-writing-scaffold/SKILL.md), and [academic-language-sentence-frame-generator](../_integrated_skills/education-skills/eal-language-development/academic-language-sentence-frame-generator/SKILL.md).

---

## 2. Official PPT Prompts Applied at This Stage (Slides 27–31 — Verbatim)

### Prompt (b) — Paper Structure (Slide 27) & Iteration (Slide 28)
```text
Act as a research advisor. Create a well-structured outline for this paper [insert the topic]. Here is what I want to write about: [insert idea]. Help me structure the paper for Scopus-indexed journal. The structure consists of Introduction, Theoretical Background, Purpose of the study, Method, Findings, Discussion and Conclusion. For each section, please suggest key points, transitions, and logical flow to improve coherence and say explicitly what I should write in every section.
```

**Slide 28 direction:** *"If it fits, continue writing the introduction section using this outline. If not, adjust it until it fits (repeated iteration)."*

### Prompt (c) — Writing the Introduction / First Draft (Slide 29)
```text
Act as a journal editor. Create a well-structured introduction, that emphasize the state of the art. Here is what I want to write about: [insert idea].
```

### Prompt (e) — Writing the Methods Draft (Slide 31)
```text
Act as an expert researcher. Write the methods section with a very well-structured format, clear and detailed steps. Use an academic and authoritative tone. The method I have applied is: [describe the method here]
```

Parameter guides & verification wrappers: see [../_shared/references/prompt_patterns_bilingual.md](../_shared/references/prompt_patterns_bilingual.md)

---

## 3. In-Depth Diagnostic Questions & Pre-Execution Review Gate

1. **Writing Mode:** A new draft from Stages 01–06, a **Thesis → Article Adaptation** (Slide 05: select the main findings & restructure, do not simply shorten Chapters I–V), or editing the researcher's existing draft?
2. **Target Journal Conventions:** Separate `IMRAD` or combined `IM-RAD`, whether there is a *Theoretical Background* subsection, manuscript/abstract word limits, and the language (`id` vs `en`)?
3. **Availability of References & Numbers:** Are the citation matrix (`03_literature_matrix.csv`) and the analysis results (`06_analysis_report.md`) ready to be tied in?

**Pre-Execution Review Gate (Slide 28):** First draft and discuss a **Detailed Outline (Prompt b)** together with an initial *Devil's Advocate* critique; wait for approval before writing the full draft in [../_shared/templates/07_manuscript_imrad_template.md](../_shared/templates/07_manuscript_imrad_template.md).

---

## 4. Staged Writing Flow & Stage 07 Gate

1. **Introduction** (Prompt c + the 5-step flow of Slides 11–12 + paragraph anatomy of Slide 20).
2. **Methods** (Prompt e + design, setting, participants, instrument + validation, procedure, analysis, ethics — Slides 13–14, no fictitious steps).
3. **Results** (ordered by RQ, actual data, clean tables/charts — Slides 15 & 18).
4. **Discussion** (**4 Pillars of Slide 17:** Finding → Interpretation → Comparison with theory/prior studies → Implications & Limitations).
5. **Conclusion & Acknowledgments**.
6. **Title, Abstract (written LAST, 150–250 words, no citations — Slide 22) & Keywords**.
7. **References + Anti-Slop Sweep** (`bahasa-inti`/`bahasa-peneliti` for ID, `academic-humanizer` Layers 1–5 for EN).
8. **`[PASS]` Gate to Stage 08:** The manuscript is complete in every section, has zero fictitious numbers/steps, and is free of AI slop.
