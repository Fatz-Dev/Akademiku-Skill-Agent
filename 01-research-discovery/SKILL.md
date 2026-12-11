---
name: research-discovery
description: "Stage 01 of the AI Research & Academic Writing Workflow: discover real research problems, map field phenomena, explore research opportunities, and formulate specific topic-idea candidates. Integrates the verbatim Brainstorming PPT Prompt (Slide 26) and fully merges, without summarizing, scientific-brainstorming, deep-research (Socratic 5-layer & FINER), scientific-critical-thinking, and science-overview. Triggers: stage 01, research discovery, find research ideas, find thesis topic, identify research problem, research phenomenon, research topic brainstorming."
metadata:
  version: "2.0.0"
  stage: "01"
  next_stage: "02-research-feasibility"
  integrated_skills:
    - scientific-brainstorming
    - deep-research
    - scientific-critical-thinking
    - science-overview
---

# Stage 01 — Research Discovery

Helps novice and experienced researchers find a **real research problem** and **critically tested, specific topic candidates** before moving on to the feasibility check.

> [!IMPORTANT] **Hard Rules of Stage 01**
> 1. **AI Ideas Are Not Evidence of a Trend/Gap (Slide 26):** The ideas generated are **discovery leads (hypotheses for investigation)**, NOT proof that a trend or gap actually exists. Verification MUST come from real literature in Stage 03.
> 2. **Non-Generation Socratic Boundary (`deep-research`):** If the researcher chooses guided exploration mode (`socratic`), do not dump finished candidates on the first turn; guide them through question layers 1–5 unless the researcher explicitly asks for candidate suggestions (emit `[SOCRATIC-NON-GENERATION-EXIT: explicit_user_request]` before showing AI ideas).
> 3. **Anti-Sycophancy:** Reject topics that are too broad (*"Mathematics Learning in Schools"*, Slide 22) and challenge popular assumptions that lack a scientific mechanism.
> 4. **Zero Hallucination:** Never cite studies or statistics from memory; flag trend assumptions with `[TREND HYPOTHESIS — NEEDS LITERATURE VERIFICATION IN STAGE 03]`.

---

## 1. Integrated Original Skill Guide (Must Read & Apply Without Summarizing)

1. **`scientific-brainstorming` (Complete):** [../_integrated_skills/scientific-brainstorming/SKILL.md](../_integrated_skills/scientific-brainstorming/SKILL.md) and [brainstorming_methods.md](../_integrated_skills/scientific-brainstorming/references/brainstorming_methods.md) — apply all 5 phases (*Understanding Context → Divergent Exploration → Connection Making → Critical Evaluation → Synthesis*), the techniques *Cross-Domain Analogies, Assumption Reversal, Scale Shifting, Constraint Removal/Addition, Interdisciplinary Fusion, SCAMPER, Six Thinking Hats, Morphological Analysis, TRIZ, Biomimicry*, and the interaction rule (*"scientist should be doing at least 50% of the talking"*).
2. **`deep-research` (Complete):** [../_integrated_skills/deep-research/SKILL.md](../_integrated_skills/deep-research/SKILL.md) together with [socratic_mode_protocol.md](../_integrated_skills/deep-research/references/socratic_mode_protocol.md), [socratic_questioning_framework.md](../_integrated_skills/deep-research/references/socratic_questioning_framework.md), [socratic_mentor_agent.md](../_integrated_skills/deep-research/agents/socratic_mentor_agent.md), and [research_question_agent.md](../_integrated_skills/deep-research/agents/research_question_agent.md) (**FINER** assessment: *Feasible, Interesting, Novel, Ethical, Relevant*).
3. **`scientific-critical-thinking` (Complete):** [../_integrated_skills/scientific-critical-thinking/SKILL.md](../_integrated_skills/scientific-critical-thinking/SKILL.md) and [logical_fallacies.md](../_integrated_skills/scientific-critical-thinking/references/logical_fallacies.md) to challenge circular arguments and *appeal to popularity*.
4. **`science-overview` (Complete):** [../_integrated_skills/science-overview/SKILL.md](../_integrated_skills/science-overview/SKILL.md) when the topic falls in an applied-science domain (Genomics, Structural Biology, Chemistry, MS, Scientific Literature).
5. **Curated Education-Research Extensions (`education-skills/`):** [ai-socratic-dialogue-designer](../_integrated_skills/education-skills/ai-literacy/ai-socratic-dialogue-designer/SKILL.md), [ai-claim-checker](../_integrated_skills/education-skills/student-learning/ai-claim-checker/SKILL.md), [socratic-questioning-sequence-generator](../_integrated_skills/education-skills/questioning-discussion/socratic-questioning-sequence-generator/SKILL.md), [perspective-taking-designer](../_integrated_skills/education-skills/questioning-discussion/perspective-taking-designer/SKILL.md), and [scoping-for-transformative-learning-inquiry](../_integrated_skills/education-skills/original-frameworks/scoping-for-transformative-learning-inquiry/SKILL.md).

---

## 2. Official PPT Prompt Applied at This Stage (Slide 26 — Verbatim)

### Prompt (a) — Finding Initial Ideas / Brainstorming
```text
Identify current research trends in the topic [your topic] based on publications from the last five years. Provide 5 recent research ideas in the field of [your field] that are relevant to [specific theme], and explain the reasons for their relevance.
```
Parameter guide & verification wrapper: see [../_shared/references/prompt_patterns_bilingual.md](../_shared/references/prompt_patterns_bilingual.md)

> **Slide 26 Follow-Up Instruction:** *"Next, collect the research data and then analyze it. Do not fabricate data."*

---

## 3. In-Depth Diagnostic Questions & Pre-Execution Review Gate

### Diagnostic Questions (Novice vs Experienced Researcher)
- **Novice:** (1) What real phenomenon/failure is occurring in the classroom/field? (2) What initial evidence do you see (diagnostic scores, observations, reports)? (3) Who is the population, and what site/context can you realistically reach? (4) Which archetype fits (*Original Research, CAR/Classroom Action Research, R&D, Narrative Review, SLR*)?
- **Experienced Researcher:** (1) What core problem are you working on, and what causal assumptions lie behind it? (2) What preliminary data or triggering studies already exist? (3) If the study's results later turn out null/negative, where does the scientific value still hold?

### Pre-Execution Review Gate
Present [../_shared/templates/pre_execution_review_template.md](../_shared/templates/pre_execution_review_template.md), which separates **Topic vs Problem vs Suspected Gap vs Initial Contribution** (Slide 08), sets out the initial *Devil's Advocate* critique, and asks for user approval before drafting the list of topic candidates.

---

## 4. Execution Flow, Artifacts & Gate of Stage 01

1. Run the *Socratic 5-Layer* dialogue (`Clarification → Assumption Probing → Evidence/Reasoning → Viewpoint/Perspective → Implication/Consequence`) or divergent exploration (`scientific-brainstorming` + PPT Prompt a).
2. Evaluate each topic candidate with a **FINER** score and the *Devil's Advocate* challenge (cliché threat, alternative explanations, the *"So what?"* test).
3. Save to `01_topic_discovery.md` ([../_shared/templates/01_topic_discovery.md](../_shared/templates/01_topic_discovery.md)).
4. **`[PASS]` Gate to Stage 02:** At least 1 real problem formulated + 1–2 topic candidates chosen by the user for the feasibility test.
