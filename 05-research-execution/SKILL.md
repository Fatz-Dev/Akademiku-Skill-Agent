---
name: research-execution
description: "Stage 05 of the AI Research & Academic Writing Workflow: prepares research instruments and expert validation sheets (CVI, Gregory EAI, FGD), drafts data collection protocols and cycle logbooks (CAR/classroom action research) or phase logbooks (R&D), extracts supplementary tables with cell-level provenance, checks ethics/IRB and PII anonymization, and supports the dedicated AlphaGenome AVI genomics research module. Fully integrates, without summarizing, scientific-critical-thinking, deep-research (ethics & IRB), paper-processing (file_parsers), and alphagenome-variant-impact-score. Triggers: stage 05, research execution, research instruments, instrument validation, data collection, research logbook, data anonymization, expert validation sheet."
metadata:
  version: "2.0.0"
  stage: "05"
  prev_stage: "04-research-planning"
  next_stage: "06-data-analysis"
  integrated_skills:
    - scientific-critical-thinking
    - deep-research
    - paper-processing
    - alphagenome-variant-impact-score
---

# Stage 05 — Research Execution & Instrument Preparation

Helps researchers prepare research instruments, design expert validation sheets, document real fieldwork (*logbook*), safely extract raw data files, and protect participant confidentiality before analysis.

> [!IMPORTANT] **Stage 05 Hard Rules (Anti-Fabrication & Privacy Lock)**
> 1. **AI Is Not a Data Collector (Slides 23 & 33):** The AI is STRICTLY FORBIDDEN from producing fictitious test scores, simulated questionnaire answers presented as research data, fake observation notes, or invented interview transcripts.
> 2. **Mandatory Privacy Gate (Slide 33):** Before any dataset/transcript is processed by the AI, all PII (full names of students/teachers/informants, student/employee/national ID numbers, phone numbers, emails, sensitive school names) must be replaced with pseudonym codes (`Student-01`, `School A`).
> 3. **Honesty About Field Deviations:** Record respondent attrition (e.g., 8 -> 5 students in Cycle 2 in `03_ljtp_70849.pdf`) or cancelled procedures exactly as they happened.

---

## 1. Integrated Original Skill Guides (Must Read & Apply Without Summarizing)

1. **`scientific-critical-thinking` (Complete):** [experimental_design.md](../_integrated_skills/scientific-critical-thinking/references/experimental_design.md), [common_biases.md](../_integrated_skills/scientific-critical-thinking/references/common_biases.md), and [scientific_method.md](../_integrated_skills/scientific-critical-thinking/references/scientific_method.md) to audit instrument blueprints, *blinding*, variable control, and observer-bias prevention.
2. **`deep-research` (Complete):** [ethics_review_agent.md](../_integrated_skills/deep-research/agents/ethics_review_agent.md), [ethics_checklist.md](../_integrated_skills/deep-research/references/ethics_checklist.md), and [irb_decision_tree.md](../_integrated_skills/deep-research/references/irb_decision_tree.md) for human-subjects compliance and research permits.
3. **`paper-processing` (Complete):** [../_integrated_skills/paper-processing/SKILL.md](../_integrated_skills/paper-processing/SKILL.md) — use `scripts/file_parsers.py` (`read_tabular_file`) when converting supplementary `.xlsx`/`.xls`/`.csv`/`.tsv`/`.docx`/`.zip` files with cell-coordinate tracking (`_row_index`, `_sheet_name`, `_cell_coords`), without dumping large raw datasets into the prompt context.
4. **Genomics Domain Module — `alphagenome-variant-impact-score` (Complete):** [../_integrated_skills/alphagenome-variant-impact-score/SKILL.md](../_integrated_skills/alphagenome-variant-impact-score/SKILL.md) — **MUST be read in full and followed without exception** whenever the research uses genetic variant data (`chr:pos:ref>alt`, VCF, mutagenesis window scans, or GTF annotation):
   - **Research Use Only & Clinical Safety Rules:** DO NOT give medical advice, clinical diagnoses, or patient prognoses. Frame all findings as predictions of molecular/functional impact.
   - **GENCODE v46 GTF Rule:** Use only `scripts/alphagenome_atlas_avi.py gtf` for gene/exon/*splice* junction annotation; DO NOT query any other external source, so that coordinates match the Atlas scores.
   - Follow the CLI execution contract (`uv run scripts/alphagenome_atlas_avi.py query|annotate|region|metadata|gtf`) along with the file export rules (`-o <file.json|tsv|parquet>`) and the Python SDK `atlas.create(api_key)` with 0-based vs 1-based indexing.
5. **Curated Education-Research Extensions (`education-skills/`):** [assessment-validity-checker](../_integrated_skills/education-skills/curriculum-assessment/assessment-validity-checker/SKILL.md), [criterion-referenced-rubric-generator](../_integrated_skills/education-skills/curriculum-assessment/criterion-referenced-rubric-generator/SKILL.md), [coherent-rubric-logic-builder](../_integrated_skills/education-skills/original-frameworks/coherent-rubric-logic-builder/SKILL.md), [single-point-rubric-designer](../_integrated_skills/education-skills/original-frameworks/single-point-rubric-designer/SKILL.md), [lesson-observation-protocol-designer](../_integrated_skills/education-skills/professional-learning/lesson-observation-protocol-designer/SKILL.md), and [panel-review](../_integrated_skills/education-skills/professional-learning/panel-review/SKILL.md) (7-role validation panel for R&D framework artifacts).

---

## 2. In-Depth Diagnostic Questions & Pre-Execution Review Gate

1. **Execution Status:** Are you only preparing instruments and validation sheets (CVI, Gregory EAI, FGD), or do you already have actual field data (what is the initial vs. final $N$ after exclusions)?
2. **Archetype-Specific Protocol:** Real CAR cycles ($\ge 2$), R&D validator revisions (*before -> after*), or SLR search/selection logs?
3. **Initial Privacy Check:** Has the raw data been cleaned of PII?

Present [../_shared/templates/pre_execution_review_template.md](../_shared/templates/pre_execution_review_template.md) (including a critique of how well the instrument items match the RQ indicators) and wait for approval before drafting instruments or reading data files.

---

## 3. Execution Flow, PII Checks & Stage 05 Gate

1. Draft the instrument blueprint, analytic rubric (Slide 14), and expert validation sheet in [../_shared/templates/05_execution_protocol_and_logbook.md](../_shared/templates/05_execution_protocol_and_logbook.md).
2. For incoming CSV data, run the PII header check first:
   ```powershell
   python _shared/scripts/data_analysis_helper.py inspect <path_to_data.csv>
   ```
   If `privacy_gate` = `BLOCKED`, hold the analysis and require anonymization.
3. **`[PASS]` Gate to Stage 06:** Instruments & validation evidence are genuinely recorded, the actual dataset passes the privacy check (`PASS`), there is zero fictitious data, and all field deviations are honestly recorded.
