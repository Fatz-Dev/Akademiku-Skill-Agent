# Detailed Routing Scenarios for the Mother Skill (`All-skill-english-version/SKILL.md`)

This reference guide provides concrete 5-axis diagnostic decisions, *Prerequisite Back-Checks*, initial *Devil's Advocate* critiques, and exact stage routing paths across 7 real-world researcher scenarios.

---

## Scenario 1 — Layperson / Novice Researcher (Progress 0%–15%)
**Typical Input:** *"I am a final-year science education student; I am still unsure what to research and do not yet have a title or data."*
- **Estimated Progress:** `~0%` (Novice *From-Scratch*).
- **Sharp Diagnostic Questions:**
  1. What concrete classroom phenomenon or specific student/teacher difficulty have you observed firsthand during field observations or teaching practicums?
  2. Are you better positioned to conduct classroom instruction/intervention (Quasi-Experiment / CAR (Classroom Action Research)), develop an instructional product or assessment instrument (R&D), or synthesize existing published studies (SLR / Narrative Review)?
  3. Which study site and participant population can you realistically access with formal permission within your available research timeline?
- **Pre-Execution Review & Initial Critique:** Reject overly broad titles; explicitly separate **Topic vs. Problem vs. Gap vs. Contribution** (Slide 08).
- **Sequential Execution Route:**
  `01-research-discovery` (Prompt `a` with `[TREND HYPOTHESIS — NEEDS LITERATURE VERIFICATION IN STAGE 03]` tagging + `scientific-brainstorming` + `deep-research` *Socratic 5-Layer*) → `02-research-feasibility` (`GO/NARROW/PIVOT`) → `03-literature-review` (provenance-documented search + 4 Gap types + Novelty) → `04` → `05` → `06` → `07` → `08`.

---

## Scenario 2 — Mid-Stream Researcher (Progress ~50%: Entering Directly at the Writing Stage)
**Typical Input:** *"My research is 50% complete—test data have been collected and I have drafted the Introduction. Please help me directly write the Results and Discussion section (Stage 07)."*
- **Estimated Progress:** `~50%` (Continuing Ongoing Research — *Mid-Entry*).
- **Mandatory Prerequisite Back-Check (Do Not Start Writing Immediately!):**
  1. **Privacy Check (PII):** Has the dataset file been anonymized? *(Run `data_analysis_helper.py inspect` — if direct identifier columns such as `name`, `email`, or `student_id` remain present, set gate status to `BLOCKED` at Stage 05.)*
  2. **Actual Data Computation Check:** Have the statistical metrics (normality, homogeneity, hypothesis tests, *effect size*, N-Gain) already been computed via validated scripts/calculations in Stage 06? *(If only raw CSV data exist, the workflow must first route through `06-data-analysis` using Prompt `f` + `data_analysis_helper.py` before drafting *Results* in Stage 07 is permitted!)*
  3. **Design-to-Claim Alignment Check (`04`):** Do the research questions, research design, and instruments in the drafted Introduction match the data actually collected? *(Reject causal effectiveness claims if the underlying design is purely descriptive.)*
  4. **Citation Verification Check (`03`):** Are verified primary sources already available from the user or live scholarly APIs for comparative synthesis in the *Discussion*? *(If not, insert `[CITATION NEEDED: <specific claim requiring primary source>]` — fabricating references is strictly prohibited.)*
- **Execution Route:**
  - *If data remain raw/unanalyzed:* Rapid audit (`04`/`05` PII check) → **`06-data-analysis`** (compute verified statistics & generate colorblind-safe figures) → **`07-academic-writing`** (Results structured per RQ + 4-Pillar Discussion + Abstract `[WRITE LAST — AFTER FULL MANUSCRIPT IS COMPLETE]`) → **`08-quality-control-publication`**.
  - *If analysis is already verified and PII-free:* **`07-academic-writing`** (Slide 28 outline audit → complete manuscript draft with academic anti-slop discipline) → **`08-quality-control-publication`**.

---

## Scenario 3 — Product-Based Research & Development (R&D)
**Typical Input:** *"I am conducting R&D to develop a PjBL/STEM-based e-module, instructional media, or assessment instrument."*
- **Estimated Progress & Product Maturity Gate (*R&D Product Gate*):**
  The Mother Skill must first determine which maturity stage the product currently occupies:
  - **Condition 3A (Product Concept Only — 10%):** No R&D framework selected and no product prototype built yet.
    → Route: `01`/`02` → **`04-research-planning`** (establish development model: Thiagarajan 4D / Plomp / ADDIE / Churches, and define scope boundaries: whether extending through empirical effectiveness testing or concluding at validity and practicality evaluation as in `06_jipi_70941.pdf`) → **`05-research-execution`** (instrument blueprint & expert validation sheets).
  - **Condition 3B (Prototype Built, Not Yet Expert-Validated — 40%):** Prototype exists, but expert validator ratings have not yet been collected.
    → **Hold from entering Stage 07!** Route to **`05-research-execution`** to prepare expert validation rubrics (CVI / Aiken's V / Gregory EAI / FGD protocol), *before–after* revision logs, and field practicality trial instruments.
  - **Condition 3C (Expert-Validated & Practicality-Tested, Without Effectiveness Testing — 60%):**
    → Route to **`06-data-analysis`** (compile validator agreement indices, reliability metrics, and practicality percentages) → **`07-academic-writing`** under a **Strict Claim Lock:** conclusions may state that the product is *valid and practical*, but are **STRICTLY PROHIBITED** from claiming it is *"effective in improving learning outcomes"* without an empirical classroom effectiveness trial.
  - **Condition 3D (Complete Validation + Practicality + Empirical Effectiveness Testing — 75%+):**
    → Route to **`06-data-analysis`** (CVI/Gregory + EFA/CFA or N-Gain/t-test/ANCOVA) → **`07-academic-writing`** → **`08-quality-control-publication`**.

---

## Scenario 4 — Thesis-to-Journal Article Adaptation (Progress ~75%, Slide 05)
**Typical Input:** *"My Undergraduate/Master's Thesis (Chapters I–V) is complete; please help adapt it into an article for a SINTA- or Scopus-indexed journal."*
- **Initial Audit (*Anti-Truncate Rule*):** Clarify to the user that Thesis-to-Journal Article Adaptation is **not** a mechanical abridgment of Chapters I–V (Slide 05).
- **Diagnostic Questions:** (1) Target journal specifications (`IMRAD` vs. `IM-RAD`, word limit, English or regional language)? (2) Across all research questions in the Undergraduate/Master's Thesis, which 1–2 core findings carry the strongest scholarly novelty to serve as the manuscript's analytical backbone? (3) Are all references cited in Chapters II & IV available in full with verified DOIs?
- **Execution Route:**
  **`06-data-analysis`** (re-verify core thesis tables/statistics & replace raw SPSS screenshots with publication-grade tables) → **`04-research-planning`** (Prompt `b` journal outline restructuring) → **`07-academic-writing`** (concise native IMRAD rewrite, academic anti-slop filtering, 4-Pillar Discussion, Abstract `[WRITE LAST — AFTER FULL MANUSCRIPT IS COMPLETE]`) → **`08-quality-control-publication`**.

---

## Scenario 5 — Systematic Literature Review (SLR / PRISMA) or Narrative Review
**Typical Input:** *"I have 200 exported records from Publish or Perish / Google Scholar and want to write a Systematic Literature Review."*
- **Review-Form Note Rule (`deep-research` #921):** Explicitly confirm the user's chosen synthesis design (*SLR/PRISMA* vs. *Narrative/Integrative Review* vs. *Scoping Review*).
- **Execution Route:**
  **`03-literature-review`** (`three-way-scan` + Prompt `d` + inclusion/exclusion criteria table + `prisma_validator.py` mandatory `PASS`) → **`04-research-planning`** (`equator_reporting_guidelines.md` PRISMA checklist) → **`06-data-analysis`** (trend frequencies, *risk of bias* assessment, meta-analysis if quantitative) → **`07-academic-writing`** (`prisma_report_template.md`, enforcing strict non-causal claim boundaries for Narrative Reviews as exemplified by `08_jpa_3001.pdf`) → **`08-quality-control-publication`**.

---

## Scenario 6 — Completed Manuscript Draft / Responding to Peer-Reviewer Comments (Progress 90%–100%)
**Typical Input:** *"Here is my completed article draft; please review it before submission"* or *"I received Major Revision comments from journal reviewers."*
- **Execution Route:**
  Route directly to **`08-quality-control-publication`** (`full` or `re-review` mode + *External Review Protocol*):
  1. Run local automated quality scripts `imrad_qc_check.py` and `verify_citations.py` (+ `prisma_validator.py` when auditing an SLR).
  2. If the user approves online verification, activate `citation-checker` + `citation-check-viewer`.
  3. Convene the *5-Seat Read-Only Editorial Review Panel* (`academic-paper-reviewer`, including *Devil's Advocate*) + *10-Point Practical Pre-Submission Checklist* + *AI Transparency Declaration* (Slide 34).
  4. If prose revisions are required, route back in a targeted pass to **`07-academic-writing`** with a prioritized *Revision Roadmap*, then re-audit in Stage `08`.

---

## Scenario 7 — Domain-Specific Genomics / Applied Science Research
**Typical Input:** *"I am analyzing the functional impact of genetic variant `chr9:128225994:G>A` or a VCF file for a bioinformatics manuscript."*
- **Execution Route:**
  The Mother Skill embeds `science-overview` during initial scoping (**Stages 01/03**) and mandates full activation of `_integrated_skills/alphagenome-variant-impact-score/` in **Stage 05** (*GENCODE v46 GTF rule*, *CLI/SDK execution*) and **Stage 06** (*Research-Use-Only / No Clinical Diagnosis enforcement*, Phred-scaled AVI scores, *splicing* + RNA-seq co-plots, and *Mandatory Atlas Deep-Linking*) prior to manuscript drafting in **Stage 07** and pre-submission auditing in **Stage 08**.
