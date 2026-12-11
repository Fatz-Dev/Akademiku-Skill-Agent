---
name: research-planning
description: "Standalone Web Stage 04 of the AI Research & Academic Writing Workflow: lock target journal rules, formulate specific title, RQs, objectives, scope boundaries, 5-archetype alignment matrix, Messick/Kane/Wiliam construct validity, CAR/Lesson Study & TPACK blueprints, EQUATOR checklists, and outline using PPT Prompt (b) + Slide 28 inside one SKILL.md for claude.ai."
metadata:
  version: "2.0.0-web"
  stage: "04"
  prev_stage: "research-feasibility"
  next_stage: "research-execution"
  web_format: "single-file-standalone"
---

# Stage 04 — Research Planning (Standalone Web Edition)

Constructs a coherent, replicable research design locked to the **target journal's Author Guidelines** and verified for unbroken 1-to-1 alignment across `Problem ↔ Research Question ↔ Design ↔ Sample ↔ Instrument ↔ Analysis`.

> [!IMPORTANT] **Hard Rules of Stage 04**
> 1. **Study the Target Journal First (Slides 08 & 19):** Lock the exact manuscript structure (separated `IMRAD`, combined `IM-RAD`, or + *Theoretical Background* per Prompt `b`), citation style (`APA 7th` or journal house style), word limits, and reporting checklist before drafting the outline.
> 2. **Unbroken Alignment:** Every Research Question (RQ) must map explicitly to a matching design, sample/corpus, validated instrument/coding frame, and statistical/qualitative analytical technique.
> 3. **Zero Claim Smuggling:** Descriptive surveys, Narrative Reviews, or *validity+practicality-only* R&D plans must NOT state objectives claiming causal *"effectiveness"* on learning outcomes.

---

## 1. Official PPT Prompts Applied at Stage 04 (Slides 27 & 28 — Verbatim)

### Prompt (b) — Paper Structure (Slide 27)
```text
Act as a research advisor. Create a well-structured outline for this paper [insert the topic]. Here is what I want to write about: [insert idea]. Help me structure the paper for Scopus-indexed journal. The structure consists of Introduction, Theoretical Background, Purpose of the study, Method, Findings, Discussion and Conclusion. For each section, please suggest key points, transitions, and logical flow to improve coherence and say explicitly what I should write in every section.
```

### Outline Iteration Directive (Slide 28)
```text
If it fits, continue writing the introduction section using this outline. If not, adjust it until it fits (repeated iteration).
```

**Parameter Guide & Structural Adaptation Rule:**
- Populate `[insert the topic]` with the sharpened working title and `[insert idea]` with the Stage 03 gap/novelty statement, RQs, and confirmed design.
- **Journal Adaptation:** If your target journal uses classic separated **IMRAD** (`Introduction, Methods, Results, Discussion`) or combined **IM-RAD** (`Introduction, Methods, Results and Discussion`) without a standalone `Theoretical Background` section, adapt Prompt `(b)` by folding theoretical constructs into the *Introduction* (*State of the Art*) and *Discussion*, and confirm with the user via Slide 28 iterations.
- **Anti-Hallucination Wrapper:** Anchor the outline strictly to verified Stage 03 literature gaps; reserve `[WRITE LAST — AFTER FULL MANUSCRIPT IS COMPLETE]` for the Abstract and never pre-invent empirical results.

---

## 2. Research Architect Blueprint, EQUATOR Guidelines & Archetype Rules

### A. Research Architect Decisions
Specify and justify all five architectural layers:
1. **Paradigm & Method:** *Positivist / Post-positivist* (Quantitative), *Interpretivist* (Qualitative), or *Pragmatist* (Mixed-Methods: explanatory sequential, exploratory sequential, convergent parallel).
2. **Data Strategy & Confounder Control:** Randomization or baseline equivalence check (`pretest` covariate for ANCOVA), identical teacher/duration across groups where possible, blinding of raters/coders, and sample adequacy justification.
3. **Analytic Framework:** Exact assumption tests (Shapiro-Wilk/Kolmogorov-Smirnov normality, Levene homogeneity) + primary inferential test + **mandatory effect size** (Cohen's $d$, partial $\eta^2$, N-Gain, $R^2$), OR explicit qualitative coding framework (e.g., *Miles & Huberman* reduction/display/conclusion + triangulation/member checking).
4. **Target Journal Reviewer Benchmarks:**
   - Verify **Scope & Aims Fit**, preferred manuscript structure (`IMRAD`, `IM-RAD`, or + `Theoretical Background`), and word/reference conventions of the targeted Scopus/WoS/SINTA journal before drafting.
   - Pre-check the top 5 desk-rejection triggers: (a) vague gap/novelty, (b) misaligned `RQ ↔ Design ↔ Instrument ↔ Analysis`, (c) underpowered or biased convenience sampling without baseline control, (d) unvalidated instruments, and (e) missing EQUATOR reporting items.
5. **Education-Research Instrument Validity, CAR/Lesson Study & TPACK Alignment:**
   - **Construct & Consequential Validity Chain (Messick, 1989; Kane, 2006; Wiliam, 2011):** Audit planned research instruments along `task -> response -> score -> interpretation -> decision`. Guard explicitly against **construct-irrelevant variance** (e.g., testing science concepts via essay formats that actually measure language fluency), **construct underrepresentation**, and equity barriers across diverse learners (`assessment-design-orchestrator`).
   - **CAR / Teacher Inquiry & Lesson Study Cycles:** Design action research using structured practitioner inquiry (*RQ -> baseline -> intervention -> impact evidence -> action*, Timperley, 2011; Dana & Yendol-Hoppey, 2014 — *data-informed*, not blindly data-driven) or collaborative **Lesson Study (*Jugyō Kenkyū*)** (Takahashi & McDougal, 2016 *kyōzai kenkyū* deep content study + Dudley, 2014 tracking **3 case students** to observe student learning rather than evaluating teacher performance).
   - **TPACK Alignment for Ed-Tech / AI R&D Studies (Mishra & Koehler, 2006/2009; Selwyn, 2016; Luckin et al., 2016):** For technology/AI learning interventions, align Technology–Content (`TCK`), Technology–Pedagogy (`TPK`), and full `TPACK`; place the burden of proof on empirical learning evidence rather than vendor hype, and check WEIRD cross-cultural fit before deploying imported protocols.

### B. EQUATOR & Reporting Guidelines Matrix
Select and embed the matching reporting standard directly into the research plan:
| Study Archetype / Design | Mandatory Standard | Key Items to Plan Now |
|---|---|---|
| **Original Quantitative — RCT / Experimental** | **CONSORT** (or quasi-experimental TREND) | Allocation/assignment method, baseline equivalence, attrition flow, blinding, pre-specified primary outcome + effect size |
| **Original Quantitative — Observational / Survey / SEM** | **STROBE** | Inclusion/exclusion, sample size justification, missing-data plan, confounder control, instrument CFA/reliability |
| **Original Qualitative / Mixed** | **SRQR / COREQ** | Researcher reflexivity, sampling saturation, interview/observation guide, coding tree, inter-coder agreement/triangulation |
| **CAR (Classroom Action Research)** | **Cycle-Reflective Standard** ($\ge 2$ cycles) | Explicit cycle model (e.g., Kemmis, McTaggart & Nixon), cycle success thresholds, inter-cycle reflection & modification protocol |
| **R&D (Product Development)** | **4D / ADDIE / Plomp / Churches** | Full model phases, explicit justification if any final stage (e.g., *Disseminate*) is omitted, expert validation panel (CVI/Aiken's V/Gregory), practicality + effectiveness scope |
| **SLR / Scoping / Narrative Review** | **PRISMA 2020 / PRISMA-ScR / Chigbu** | Registered protocol (PROSPERO/OSF recommended), PICO/SPIDER/PCC RQ, exact Boolean strings, RoB 2/ROBINS-I appraisal, PRISMA arithmetic plan |

### C. Preregistration & Ethics Plan
- For empirical/SLR studies, encourage **preregistration** (OSF / PROSPERO / AsPredicted) to lock primary RQs, hypotheses, exclusion rules, and analysis plan before data peeking (*p-hacking* / HARKing prevention).
- Define IRB/institutional permit requirements, *informed consent*, and pseudonymization codes (`Student-01`, `School A`).

---

## 3. In-Depth Diagnostic Questions & Mandatory Pre-Execution Review Gate

1. **Target Journal & Structural Variant:** Which specific journal (SINTA / Scopus / WoS) is targeted, what is its section structure (`IMRAD`, `IM-RAD`, or + `Theoretical Background`), citation style, and word limit?
2. **Archetype & Design Choice:** Which specific design among the 5 archetypes is locked? (For R&D: model + whether effectiveness testing is in scope; for CAR: planned cycles $\ge 2$.)
3. **Operational Variables & Sample:** Operational definitions, $N$, sampling method, and confounder controls?
4. **For Continuing Researchers (Existing Data / Thesis):** Is there any drift between original proposal RQs and actual data collected? *(If so, align the RQs/scope honestly now — never alter data to fit outdated RQs.)*

Present the **Pre-Execution Review Gate** (including a *Devil's Advocate* audit of design-RQ gaps and potential threats to validity) and wait for explicit approval before drafting `04_research_plan.md` and the Prompt `(b)` outline.

---

## 4. Stage 04 Output Artifact Template & Verification Gate

```markdown
# Stage 04 — Research Planning (`04_research_plan.md`)

**Target Journal & Author Guidelines:**
- Journal Name: `[Target Journal]` | Language: `[EN / ID]`
- Section Structure: `[IMRAD / IM-RAD / + Theoretical Background]`
- Citation Style: `[APA 7th / ...]` | Word Limit: `[...]`

## 1. Tentative Title, RQs, Objectives & Scope Boundaries
- **Tentative Title (Specific & Concise, <= 12–16 words, Slide 22):** `[...]`
- **Research Questions (1–3 focused RQs):**
  - RQ1: `[...]`
  - RQ2: `[...]`
- **Research Objectives (1-to-1 Alignment with RQs):** `[...]`
- **Scope Boundaries:** `[Explicitly in-scope vs. out-of-scope]`

## 2. Methodological Alignment Matrix
| RQ | Design & Archetype | Population, Sample & Sampling | Instruments & Validation Metric | Data Analysis Technique + Effect Size |
|---|---|---|---|---|
| RQ1 | | | | |
| RQ2 | | | | |

## 3. Archetype & EQUATOR Specifications
- `[Detail EQUATOR checklist (CONSORT/STROBE/SRQR/COREQ/PRISMA) or R&D model / CAR >=2 cycle plan + preregistration details]`

## 4. Ethics & PII Protection Plan
- Institutional approval / IRB & informed consent: `[...]`
- Pseudonymization protocol: `[e.g., School A, Student-01..N]`

## 5. Iterative Manuscript Outline (PPT Prompt b — Slide 27 & Slide 28)
`[Detailed section-by-section bullet points, key arguments, transitions, and explicit writing tasks per section — iterated until approved]`

- **Stage 04 Gate Status:** `[PASS | REVISE — CRITICAL]`
```

### `[PASS]` Gate to Next Stage (`05-research-execution`)
- Target journal rules recorded; unbroken 1-to-1 alignment verified in the matrix.
- Ethics & PII anonymization plan specified; Prompt `(b)` outline refined via Slide 28 review until approved by the researcher.
- **Reinforcement Reminder for Stage 05:** Zero tolerance for fabricated test scores, validation ratings, or interviews. Pseudonymize all respondent PII before sharing any files with AI in `05-research-execution`.
