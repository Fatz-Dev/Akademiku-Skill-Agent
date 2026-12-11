---
name: research-planning
description: "Stage 04 of the AI Research & Academic Writing Workflow: select the target journal and its author guidelines, formulate a specific title, research questions (RQ), objectives, scope limitations, a 5-archetype methodological design alignment matrix, and a complete paper outline using the verbatim Paper Structure PPT Prompt (Slides 27 & 28). Fully merges, without summarizing, deep-research (research_architect, methodology_patterns, EQUATOR, preregistration), scientific-critical-thinking (experimental_design & common_biases), and academic-paper-reviewer (top_journals & review_criteria_framework). Triggers: stage 04, research planning, research design, problem statement, research methodology, paper outline, article outline, choose target journal."
metadata:
  version: "2.0.0"
  stage: "04"
  prev_stage: "03-literature-review"
  next_stage: "05-research-execution"
  integrated_skills:
    - deep-research
    - scientific-critical-thinking
    - academic-paper-reviewer
---

# Stage 04 — Research Planning

Design a sound, replicable research architecture that is aligned with the target journal's *Author Guidelines* and free of alignment flaws across `RQ ↔ Design ↔ Instrument ↔ Analysis`.

> [!IMPORTANT] **Hard Rules of Stage 04**
> 1. **Study the Target Journal First (Slides 08 & 19):** Determine the structural variation (separate `IMRAD`, combined `IM-RAD`, or + *Theoretical Background* per Prompt b), citation style, and word limit before locking the outline.
> 2. **Unbroken Alignment:** Every RQ must be paired exactly with its design, sample, instrument + validation, and analysis technique.
> 3. **No Smuggling in Causal Claims Without a Supporting Design:** A descriptive study or narrative review must not state an objective of testing causal effects.

---

## 1. Integrated Original Skill Guide (Must Read & Apply Without Summarizing)

1. **`deep-research` (Complete):**
   - [research_architect_agent.md](../_integrated_skills/deep-research/agents/research_architect_agent.md) — design of the paradigm (*positivist / interpretivist / pragmatist*), method (*quant / qual / mixed*), data strategy, analytic framework, and validity criteria.
   - [methodology_patterns.md](../_integrated_skills/deep-research/references/methodology_patterns.md)
   - [equator_reporting_guidelines.md](../_integrated_skills/deep-research/references/equator_reporting_guidelines.md) (PRISMA, CONSORT, STROBE, SRQR, COREQ, SPIRIT according to study design)
   - [preregistration_guide.md](../_integrated_skills/deep-research/references/preregistration_guide.md) & the templates [preregistration_template.md](../_integrated_skills/deep-research/templates/preregistration_template.md) and [prisma_protocol_template.md](../_integrated_skills/deep-research/templates/prisma_protocol_template.md).
2. **`scientific-critical-thinking` (Complete):** [experimental_design.md](../_integrated_skills/scientific-critical-thinking/references/experimental_design.md) & [common_biases.md](../_integrated_skills/scientific-critical-thinking/references/common_biases.md).
3. **`academic-paper-reviewer` (Complete):** [top_journals_by_field.md](../_integrated_skills/academic-paper-reviewer/references/top_journals_by_field.md) and [review_criteria_framework.md](../_integrated_skills/academic-paper-reviewer/references/review_criteria_framework.md) (so that the design and outline meet the reviewer criteria of reputable journals from the start).
4. **Curated Education-Research Extensions (`education-skills/`):** [assessment-validity-checker](../_integrated_skills/education-skills/curriculum-assessment/assessment-validity-checker/SKILL.md), [assessment-design-orchestrator](../_integrated_skills/education-skills/original-frameworks/assessment-design-orchestrator/SKILL.md), [teacher-inquiry-cycle-designer](../_integrated_skills/education-skills/professional-learning/teacher-inquiry-cycle-designer/SKILL.md) (CAR/PTK), [lesson-study-cycle-designer](../_integrated_skills/education-skills/professional-learning/lesson-study-cycle-designer/SKILL.md), [technological-pedagogical-content-knowledge-developer](../_integrated_skills/education-skills/professional-learning/technological-pedagogical-content-knowledge-developer/SKILL.md) (R&D ed-tech/TPACK), and [cross-cultural-task-validity-checker](../_integrated_skills/education-skills/global-cross-cultural-pedagogies/cross-cultural-task-validity-checker/SKILL.md).

---

## 2. Official PPT Prompts Applied at This Stage (Slides 27 & 28 — Verbatim)

### Prompt (b) — Paper Structure (Slide 27)
```text
Act as a research advisor. Create a well-structured outline for this paper [insert the topic]. Here is what I want to write about: [insert idea]. Help me structure the paper for Scopus-indexed journal. The structure consists of Introduction, Theoretical Background, Purpose of the study, Method, Findings, Discussion and Conclusion. For each section, please suggest key points, transitions, and logical flow to improve coherence and say explicitly what I should write in every section.
```
Parameter guide & verification wrapper: see [../_shared/references/prompt_patterns_bilingual.md](../_shared/references/prompt_patterns_bilingual.md)

### Outline Iteration Instruction (Slide 28)
```text
If it fits, continue writing the introduction section using this outline. If not, adjust it until it fits (repeated iteration).
```

---

## 3. In-Depth Diagnostic Questions & Pre-Execution Review Gate

1. **Target Journal & Structure:** Which specific journal is targeted (SINTA/Scopus) and what is its structural format (`IMRAD`, `IM-RAD`, or + `Theoretical Background` as in Prompt b)?
2. **Archetype & Design:** Which specific design among the 5 archetypes ([../_shared/references/article_archetypes_rubric.md](../_shared/references/article_archetypes_rubric.md)) has been chosen?
3. **Variables, Instruments & Sample:** Operational definitions, sample size ($N$) & sampling technique, and the strategy for controlling confounders?
4. **Experienced Researcher (Thesis/Ongoing Research):** Is there a mismatch between the original RQ and the actual data already collected in the field? (If so, align the RQ honestly; do not manipulate the data.)

Present [../_shared/templates/pre_execution_review_template.md](../_shared/templates/pre_execution_review_template.md) together with the *Devil's Advocate* critique of the design before drafting the full plan.

---

## 4. Execution Flow, Artifacts & Gate of Stage 04

1. Formulate the **Specific Working Title (Slide 22)**, **1–3 RQs**, **Objectives**, and **Scope Limitations** + the **Alignment Matrix** in [../_shared/templates/04_research_plan.md](../_shared/templates/04_research_plan.md).
2. Complete the archetype details + EQUATOR/PRISMA/preregistration reporting guidelines (where relevant).
3. Draft the **Systematic Paper Outline** using the **verbatim Prompt (b)** above, then run review iterations with the researcher (Slide 28) until it fits.
4. **`[PASS]` Gate to Stage 05:** Journal guidelines recorded, alignment matrix intact with no logic gaps, ethics/anonymization plan ready, and outline approved by the researcher.
