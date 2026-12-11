---
name: research-feasibility
description: "Stage 02 of the AI Research & Academic Writing Workflow: objectively assess the feasibility of a research topic based on urgency, data/participant access, time/instruments, method fit, ethics/privacy, and potential contribution (GO / NARROW / PIVOT). Fully merges, without summarizing, scientific-critical-thinking, deep-research (Devil's Advocate, IRB decision tree, preregistration, failure paths), and academic-pipeline (7-mode AI failure modes). Triggers: stage 02, research feasibility, topic feasibility test, is this topic feasible, research feasibility study, check data sufficiency and contribution."
metadata:
  version: "2.0.0"
  stage: "02"
  prev_stage: "01-research-discovery"
  next_stage: "03-literature-review"
  integrated_skills:
    - scientific-critical-thinking
    - deep-research
    - academic-pipeline
---

# Stage 02 — Research Feasibility

Critically tests whether the topic from Stage 01 (or the user's ongoing research project) is **scientifically, practically, methodologically, and ethically feasible** before time is invested in a full literature review or data collection.

> [!IMPORTANT] **Hard Rules of Stage 02**
> 1. **Anti-Sycophancy / No Rubber-Stamping:** If data access is weak, the sample is inadequate, the duration is too short, or the contribution is merely "moving to a different school without a scientific reason" (Slide 12), you MUST give a `NARROW` or `PIVOT` verdict — not `GO`.
> 2. **Check Archetype Fit:** Reject design disguises (example of a corpus flaw, `04_cp_61743.pdf`: a one-off descriptive survey labeled *Classroom Action Research*).

---

## 1. Integrated Original Skill Guide (Must Read & Apply Without Summarizing)

1. **`scientific-critical-thinking` (Complete):** [../_integrated_skills/scientific-critical-thinking/SKILL.md](../_integrated_skills/scientific-critical-thinking/SKILL.md) with all `references/` without exception:
   - [core_capabilities.md](../_integrated_skills/scientific-critical-thinking/references/core_capabilities.md) (7 critique capabilities)
   - [experimental_design.md](../_integrated_skills/scientific-critical-thinking/references/experimental_design.md) (validity threats, controls, sampling, *blinding*, *confounding*)
   - [common_biases.md](../_integrated_skills/scientific-critical-thinking/references/common_biases.md) (selection, measurement, cognitive biases)
   - [evidence_hierarchy.md](../_integrated_skills/scientific-critical-thinking/references/evidence_hierarchy.md) (evidence hierarchy & GRADE)
   - [scientific_method.md](../_integrated_skills/scientific-critical-thinking/references/scientific_method.md) & [logical_fallacies.md](../_integrated_skills/scientific-critical-thinking/references/logical_fallacies.md)
2. **`deep-research` (Complete):** [devils_advocate_agent.md](../_integrated_skills/deep-research/agents/devils_advocate_agent.md) (Checkpoint 1), [irb_decision_tree.md](../_integrated_skills/deep-research/references/irb_decision_tree.md) (safety of human subjects/schoolchildren), [preregistration_guide.md](../_integrated_skills/deep-research/references/preregistration_guide.md), and [failure_paths.md](../_integrated_skills/deep-research/references/failure_paths.md).
3. **`academic-pipeline` (Complete):** [ai_research_failure_modes.md](../_integrated_skills/academic-pipeline/references/ai_research_failure_modes.md) to prevent design traps (*shortcut reliance* & *frame-lock*) from the outset.
4. **Curated Education-Research Extensions (`education-skills/`):** [ai-output-critical-audit-designer](../_integrated_skills/education-skills/ai-literacy/ai-output-critical-audit-designer/SKILL.md), [ai-expertise-interrogation-designer](../_integrated_skills/education-skills/ai-literacy/ai-expertise-interrogation-designer/SKILL.md), [ai-learning-boundary-mapper](../_integrated_skills/education-skills/ai-literacy/ai-learning-boundary-mapper/SKILL.md), [cross-cultural-task-validity-checker](../_integrated_skills/education-skills/global-cross-cultural-pedagogies/cross-cultural-task-validity-checker/SKILL.md), [multi-perspective-decision-wheel](../_integrated_skills/education-skills/original-frameworks/multi-perspective-decision-wheel/SKILL.md), and [critical-thinking-task-designer](../_integrated_skills/education-skills/literacy-critical-thinking/critical-thinking-task-designer/SKILL.md).

---

## 2. In-Depth Diagnostic Questions & Pre-Execution Review Gate

### Diagnostic Questions
1. **Real Data & Participant Access:** Location, official permits, number of subjects ($N$) or number of studies realistically obtainable, and inclusion/exclusion criteria?
2. **Instruments & Duration:** Does the instrument already exist (and is it validated), or does it need development/psychometric testing? What is the real duration of the intervention in weeks/sessions (note the corpus finding `03_ljtp_70849.pdf`: 3 sessions are often not enough)?
3. **Technical Readiness & Analysis:** What analysis technique is needed, and can the researcher verify its results?
4. **Human-Subject Ethics (`irb_decision_tree.md`):** Does the study involve young children/students/patients or sensitive data that require *informed consent* and strict anonymization?
5. ***"So What?"* Test:** What is the theoretical/methodological/empirical contribution beyond merely a new location?

### Pre-Execution Review Gate
Present [../_shared/templates/pre_execution_review_template.md](../_shared/templates/pre_execution_review_template.md), which sets out the user's access facts and the main failure scenarios (*pre-mortem*) for confirmation before the feasibility matrix is assessed.

---

## 3. 6-Dimension Feasibility Matrix & Gate Decision

Evaluate and save in `02_feasibility_assessment.md` ([../_shared/templates/02_feasibility_assessment.md](../_shared/templates/02_feasibility_assessment.md)):
1. **Scientific & Practical Urgency**
2. **Data/Participant Availability & Access**
3. **Adequacy of Instruments, Time & Resources**
4. **Method vs Question Fit** (e.g., R&D without a classroom trial may only legitimately claim *validity & practicality*, not *effectiveness*, as in `06_jipi_70941.pdf`)
5. **Ethics, Permits & Privacy Protection**
6. **Potential Contribution & Novelty**

**Gate Verdict:** `GO` | `NARROW` (narrow the claim/scope) | `PIVOT` (change the design/topic). The user MUST approve the `GO` decision / revisions before moving on to Stage 03.
