---
name: academic-writing
description: "Standalone Web Stage 07 of the AI Research & Academic Writing Workflow: draft IMRAD/IM-RAD articles or adapt theses (Slide 05) using verbatim PPT Prompts (b), (c), (e), Slide 28 outline iteration, 4-Pillar Discussion, Toulmin/PEEL/CER & Halliday SFL genre scaffolds, academic-humanizer Layers 1-6, and EN/ID anti-slop rules inside one SKILL.md for claude.ai."
metadata:
  version: "2.0.0-web"
  stage: "07"
  prev_stage: "data-analysis"
  next_stage: "quality-control-publication"
  web_format: "single-file-standalone"
---

# Stage 07 — Academic Writing: IMRAD, Thesis Adaptation & Anti-Slop (Standalone Web Edition)

Drafts or refines scientific articles systematically from Introduction through Conclusion and Abstract with strict evidence discipline, zero hallucinated citations/methods, and natural scholarly prose in English or Indonesian. All prompts, section architectures, anti-slop rules, and manuscript templates are embedded directly inside this file.

> [!IMPORTANT] **Hard Rules of Stage 07**
> 1. **Zero Memory Citations:** Use ONLY verified sources from Stage 03 or supplied by the user. Any assertion still needing a source MUST carry `[CITATION NEEDED: <specific claim requiring primary source>]` (or `[RUJUKAN DIPERLUKAN: ...]` in Indonesian manuscripts).
> 2. **Zero Fictitious Methods or Numbers (Slide 31):** Never invent procedures, instruments, sample sizes, psychometric indices, or results absent from Stages 05–06. Flag missing operational facts with `[RESEARCHER DETAIL NEEDED: <missing specification>]`.
> 3. **Evidence-Bound Verbs (No *Over-Claiming*):** Empirical studies *indicate*, *suggest*, or *show* — never *prove universally* or *guarantee*. Never write *"significantly"* without naming a statistical test and $p$-value/effect size.
> 4. **Abstract Written LAST (Slide 22):** Draft the Abstract ONLY after the full article body is finished and every figure/statistic is locked.
> 5. **Strict R&D / Non-Causal Claim Locks:** R&D studies without an empirical classroom trial may only claim *valid and practical* (never *effective*); Narrative Reviews and correlational surveys must not claim causal effects.

---

## 1. Official PPT Prompts Applied at Stage 07 (Slides 27–31 — Verbatim)

### Prompt (b) — Scopus-Indexed Paper Structure (Slide 27) & Iteration Directive (Slide 28)
```text
Act as a research advisor. Create a well-structured outline for this paper [insert the topic]. Here is what I want to write about: [insert idea]. Help me structure the paper for Scopus-indexed journal. The structure consists of Introduction, Theoretical Background, Purpose of the study, Method, Findings, Discussion and Conclusion. For each section, please suggest key points, transitions, and logical flow to improve coherence and say explicitly what I should write in every section.
```
**Slide 28 Mandatory Directive:**
> *"If the outline fits your research design and target journal, proceed to draft the Introduction using this outline. If not, refine and adjust the outline iteratively until full alignment is achieved before drafting full prose."*

### Prompt (c) — Writing the Introduction / State of the Art (Slide 29)
```text
Act as a journal editor. Create a well-structured introduction, that emphasize the state of the art. Here is what I want to write about: [insert idea].
```
*(Parameter & Verification Rule: Supply `[insert idea]` from the approved 5-step funnel outline and verified Stage 03 literature matrix; cite ONLY verified references or insert `[CITATION NEEDED: ...]`.)*

### Prompt (e) — Writing the Methods Section (Slide 31)
```text
Act as an expert researcher. Write the methods section with a very well-structured format, clear and detailed steps. Use an academic and authoritative tone. The method I have applied is: [describe the method here]
```
*(Parameter & Verification Rule: Include exact design, anonymized setting/timeframe, population/sample $N$ & sampling, validated instruments + coefficients, chronological procedures, assumption/inferential/qualitative analysis, and ethics approval. Insert `[RESEARCHER DETAIL NEEDED: ...]` for any unconfirmed detail.)*

---

## 2. IMRAD / IM-RAD Architecture, Paragraph Craft & Thesis Adaptation

### A. Structural Variants (Slides 09–10, 19)
- **Variant A — Separated IMRAD:** `Title` → `Authors/Affiliations/ORCID` → `Abstract` → `Keywords` → `Introduction` → `Methods` → `Results` → `Discussion` → `Conclusion` → `Acknowledgments` → `References`. *(Insert `Theoretical Background` between Intro & Methods when required by target journal.)*
- **Variant B — Combined IM-RAD:** `Results and Discussion` share one top heading, yet **empirical data facts** and **authorial interpretation** must stay unmistakably distinct inside every subsection.

### B. Section-by-Section Craft Rules (Slides 11–22)
1. **Introduction — 5-Step Funnel Flow:** (1) Verified field context (zero cosmic era clichés) → (2) Concrete problem & discrepancy backed by diagnostic evidence → (3) Synthesized *State of the Art* (group studies thematically — never A said X, B said Y, C said Z) → (4) Specific **Research Gap** (*Empirical, Theoretical, Methodological, or Contextual + scientific rationale*) & **Novelty Statement** → (5) Explicit aligned **Research Objectives / RQs**.
2. **Methods:** Operational precision across Design, Setting, Participants/Sample, Instruments (+ validation/reliability metrics), Procedures, Data Analysis, and Research Ethics.
3. **Results:** Ordered strictly **by Research Question**; clean Markdown/journal tables (NO raw software screenshots) + accessible chart references + transparent reporting of non-significant/null findings.
4. **Discussion — 4 Mandatory Pillars (Slide 17):** For each major finding, move systematically through:
   - **Pillar 1 — Finding:** Brief anchor to key empirical pattern (without re-reciting full tables).
   - **Pillar 2 — Interpretation:** Meaning and underlying mechanisms (*Toulmin* Claim–Grounds–Warrant–Qualifier–Rebuttal reasoning; apply *Bradford Hill* caution before suggesting causality).
   - **Pillar 3 — Comparison:** Explicit dialogue with theory and prior studies (agreements, divergences, causes of divergence, and concrete study novelty).
   - **Pillar 4 — Implications & Limitations:** Theoretical & practical implications, **candid methodological limitations**, and targeted future-work directions.
5. **Conclusion:** Direct, concise answers to each RQ proportional to evidence; zero overclaiming.
6. **Title, Abstract & Keywords (Write Abstract LAST):**
   - **Title:** Specific, informative, $\le$ 12–16 words covering focus/variables and context.
   - **Abstract:** Single paragraph, **150–250 words** (unless journal states otherwise), 4–5 elements in order: Context & Objective → Methods (design, sample, instruments, analysis) → Main Empirical Results (with exact numbers) → Conclusion & Implications. **Zero in-text citations.**
   - **Keywords:** 3–5 specific terms (avoid generic meta-words like *"research"*, *"analysis"*).

### C. Academic Paragraph Anatomy (Slide 20)
Every paragraph advances **1 controlling idea** with 4 components: (1) **Main Idea / Topic Sentence** → (2) **Evidence** (verified data or synthesized primary citations) → (3) **Explanation** (authorial analysis linking evidence to the idea) → (4) **Linking Sentence** (conceptual transition to the next paragraph).

### D. Thesis-to-Journal Article Adaptation (Slide 05 — 4 Rules)
Converting an Undergraduate/Master's Thesis into a journal manuscript is **NOT** mechanically shrinking Chapters I–V:
1. **Sharpen Focus:** Select the 1–2 highest-contribution RQs as the article's spine.
2. **Dissolve Chapter II Literature Review:** Integrate core theory and prior studies directly into the *Introduction* (*State of the Art* & Gap) and *Discussion* (Comparison), unless a standalone *Theoretical Background* section is mandated.
3. **Streamline Chapters III–IV:** Distill institutional padding into dense replicable Methods and highest-signal tables/figures.
4. **Rewrite Natively in IMRAD Flow:** Rebuild transitions so the manuscript reads as an independent journal paper.

---

## 3. English Academic Humanizer Rules (`academic-humanizer` Layers 1–6 Inline)

Apply **Layers 1–5** to every English academic draft (and **Layer 6** for grant proposals):
- **Layer 1 — General AI-Tell Catalog (Strip & Rewrite):**
  - Banned vocabulary: *delve, underscore, intricate, tapestry, testament, landscape (figurative), pivotal, showcase, foster, leverage (filler), realm, seamless, groundbreaking*.
  - Remove superficial `-ing` tails (*"..., highlighting its pivotal role"*), inflated significance, rule-of-three adjective padding, copula avoidance (*"serves as"* → *"is"*), negative parallelisms (*"not just X, but Y"*), elegant variation (cycling synonyms for one referent), filler (*"in order to"*, *"it is worth noting that"*), and **ALL em-dashes (`—`)** (recast with commas, colons, parentheses, or separate sentences).
- **Layer 2 — Academic AI Tells (2.1–2.11):**
  - *2.1 Over-claiming verbs:* Replace *prove, establish universally, guarantee* with *shows, indicates, suggests, improves by X (Table Y, p < .01)*.
  - *2.2 Significance hype:* Cut *paves the way for, opens new avenues, sheds light on, bridges the gap, of paramount importance* — state the exact gap/failure solved.
  - *2.3 Empty intensifiers:* Replace *extensive/comprehensive/wide range of/numerous* with exact counts (*"evaluated across three schools (N = 192)"*).
  - *2.4 Novelty padding:* Avoid repeating *"novel"*, *"to the best of our knowledge"*, *"for the first time"*. State concretely how prior work differs.
  - *2.5 Formulaic openers:* Cut *"In recent years, X has attracted increasing attention..."*, *"With the rapid development of..."*, *"Despite recent advances..."* — open with the concrete empirical limitation or discrepancy.
  - *2.6 Connective overuse:* Never chain *Moreover / Furthermore / Additionally* at the start of consecutive sentences.
  - *2.7 Contribution clichés:* List specific measurable results, not vague labels.
  - *2.8 Citation dumping:* Never stack `[1, 2, 3, 4, 5]` without synthesis; explain what the 1–3 key studies actually found/differed on.
  - *2.9 Hedging-by-vagueness:* Cut *somewhat, relatively, fairly, quite* — quantify or drop.
  - *2.10 Boilerplate emphasis:* Cut *"Notably," / "Importantly," / "It should be emphasized that"*.
  - *2.11 Overlong stacked sentences (> 30 words / 3+ subordinate clauses):* Split into crisp single-idea sentences.
- **Layer 3 — Preserve Legitimate Scholarship:** Keep calibrated evidence-tied hedging (*suggests, is consistent with, may indicate*), appropriate passive voice, first-person plural *"we"* (where journal style allows), semicolons in moderation, formal equations/symbols, and **100% unaltered numbers and citations**.
- **Layer 4 — Claim-Evidence Discipline:** Every empirical claim earns its number, table, figure, or citation; lead comparisons against the strongest baseline using ranges/exact magnitudes.
- **Layer 5 — Voice & Venue Matching:** Match target journal register (terse/results-forward vs. expository).
- **Layer 6 — Funding-Proposal Mode (NSF / NIH R01):** Preserve credible vision/ambition language up front (`Overview, Intellectual Merit, Broader Impacts` for NSF; 1-page `Specific Aims` + `Significance, Innovation, Approach` for NIH), ensure the hook/gap/aims/payoff appear in pages 1–3, ban *method-as-aim* and *dominoed aims*, enforce strict **claim $\leftrightarrow$ feasibility** backed by real preliminary data/track record (never fabricate preliminary data or letters).

### E. Disciplinary Genre Pedagogy, Argument Scaffolds & Academic Discourse Frames
Apply these structural scaffolds from educational linguistics when tightening academic arguments:
- **Toulmin (1958) / PEEL / CER Argument Architecture (`argument-structure-scaffold-generator`):** Ensure high-stakes claims in the Introduction and Discussion move explicitly across **Claim → Grounded Data/Evidence → Theoretical Warrant → Backing → Qualifier → Rebuttal** (Graham & Perin, 2007; Hillocks, 2011). Never leave an unqualified *"proves"* claim without explicit boundary qualifiers and counter-argument handling.
- **Disciplinary Genre & SFL Register Control (`disciplinary-writing-scaffold`):** Use **Halliday's (1993) Systemic Functional Linguistics** and **Martin & Rose's (2008) / Shanahan & Shanahan's** disciplinary literacy conventions purposefully: calibrate nominalization for conciseness without burying agency, hedge empirical claims accurately (*"suggests"*, *"appears consistent with"*), and maintain authentic IMRAD genre moves rather than generic filler.
- **Academic "Mortar" Connectors Over Isolated "Bricks" (`academic-language-sentence-frame-generator`):** Pair technical domain vocabulary (*bricks*, Dutro & Moran, 2003) with transparent logical-reasoning connectors (*mortar*, Gibbons, 2015; Zwiers, 2014) encoding cause–effect, contrast, concession, and methodological synthesis cleanly across paragraphs.

---

## 4. Indonesian Academic Writing & Anti-Slop Standards (Inline Summary for `id` Manuscripts)

*(Apply whenever the researcher selects Indonesian as the manuscript language:)*
1. **Register & Perspective:** Strictly formal Indonesian (*baku penuh*) under **EYD V**; default to **passive voice + impersonal `"penelitian ini"`** (*"Penelitian ini menguji..."*, *"Data dikumpulkan..."*), avoiding *"saya/kami/kita/Anda"* unless target journal guidelines permit *kami*. Italicize unassimilated foreign terms with Indonesian equivalent at first mention (*"beban kognitif (cognitive load)"*); maintain **1 term per concept** (*siswa* OR *peserta didik*, never rotate).
2. **10 Strict Prohibitions (`bahasa-inti` L1–L10):** Ban era clichés (*"Di era globalisasi / digital yang serba cepat..."*, *"Seiring perkembangan zaman..."*, *"Tidak dapat dipungkiri..."*), ritual closings (*"Demikianlah..."*, *"Semoga bermanfaat"*), negative parallelisms (*"bukan hanya X, melainkan juga Y"*), empty triplets, slop vocabulary (**hiruk pikuk**, figurative *lanskap, ranah, krusial, menyelami, menggarisbawahi, menyoroti, mulus/tanpa hambatan, garda terdepan, mercusuar, membuka potensi, game changer*), chained transitions (*Selain itu / Oleh karena itu* on consecutive paragraphs), meta-sentences (*"Artikel ini akan membahas..."*), vague attributions, puffery, and **stylistic em-dashes (`—`)** (replace with commas, parentheses, or *"sampai"* for ranges).
3. **Indonesian Grammar & Effective Sentences (`bahasa-peneliti`):** Keep sentences $\le$ 25 words; **never open a subject with a preposition** (*"Dalam penelitian ini menunjukkan..."* → *"Penelitian ini menunjukkan..."*); never use *"di mana / yang mana"* as relative connectors; eliminate pleonasms (*adalah merupakan, agar supaya, disebabkan karena, dalam rangka untuk*); enforce **D-M word order** (*media sosial*, not *sosial media*); enforce EYD V standard spelling (*analisis/menganalisis, praktik, risiko, sekadar, silakan, mengubah, izin, aktivitas, memengaruhi, jadwal, Anda* capitalized); use `[RUJUKAN DIPERLUKAN: ...]` for unverified claims; use decimal commas (`0,05`) in Indonesian manuscripts.

---

## 5. In-Depth Diagnostic Questions, Pre-Execution Gate & Manuscript Template

1. **Writing Mode:** Fresh IMRAD draft from Stages 01–06, **Thesis-to-Article Adaptation** (Slide 05), or editing an existing manuscript draft?
2. **Target Journal Conventions:** Separated `IMRAD` vs. combined `IM-RAD`, optional *Theoretical Background*, word limit, citation style (`APA 7th`), and language (`en` vs. `id`)?
3. **Inputs Verified:** Are the verified Stage 03 literature records and Stage 06 statistical report ready?

**Pre-Execution Review Gate (Slide 28):** Present and iterate the **Detailed Prompt (b) Outline** + initial *Devil's Advocate* audit first; wait for explicit user approval before writing full manuscript prose into this template:

```markdown
# [Specific Informative Title <= 16 Words — Finalize Last]

**Authors:** `[Author 1*, Author 2]` | **Affiliations:** `[...]` | **Corresponding Email & ORCID:** `[...]`

## Abstract
`[WRITE LAST — 150–250 words, 1 paragraph: (1) Context & Objective, (2) Design, Sample, Instruments & Analysis, (3) Key Empirical Findings with Numbers, (4) Conclusion & Implications. NO CITATIONS.]`

**Keywords:** `[3–5 specific terms]`

## Introduction
`[5-step funnel: Data Context -> Concrete Problem -> Synthesized State of the Art -> 4-Type Gap & Novelty -> RQs/Objectives]`

## Method *(or Research Method)*
`[Design -> Anonymized Setting & Timeframe -> Sample & Sampling -> Instruments + Validation/Reliability -> Procedures -> Data Analysis -> Research Ethics]`

## Results *(or Results and Discussion per target journal)*
`[Ordered by RQ; clean publication tables & accessible figure callouts; zero data fabrication or manipulation]`

## Discussion *(or integrated cleanly with clear fact/interpretation boundaries)*
`[4 Pillars (Slide 17) per major finding: Finding -> Interpretation -> Literature Comparison -> Implications & Candid Limitations]`

## Conclusion
`[Direct answers to RQs proportional to empirical evidence; no overclaiming]`

## Acknowledgments & AI Transparency Disclosure
`[Funding/validators + Slide 34 disclosure where applicable]`

## References
`[APA 7th (or journal house style), 100% 1-to-1 verified against primary sources; zero unresolved [CITATION NEEDED] markers before submission]`
```

### `[PASS]` Gate to Next Stage (`08-quality-control-publication`)
- Complete IMRAD/IM-RAD draft + Abstract (written last) + Keywords + References; zero unflagged memory citations or fabricated methods.
- Anti-slop polish (`academic-humanizer` Layers 1–6 / `bahasa-inti` + `bahasa-peneliti`) applied without modifying any numbers or citations.
- **Reinforcement Reminder for Stage 08:** Switch to strict **Read-Only Audit** posture in `08-quality-control-publication` — inspect citations 1-to-1, run the 5-seat review panel + Devil's Advocate, verify the 10-item Practical Checklist, and attach the Slide 34 AI Transparency Declaration.
