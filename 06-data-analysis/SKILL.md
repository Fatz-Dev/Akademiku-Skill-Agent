---
name: data-analysis
description: "Stage 06 of the AI Research & Academic Writing Workflow: reads dataset structure, patterns, trends, and anomalies using the verbatim PPT Data Reading Prompt (Slide 32), runs reproducible statistical tests via Python, produces highly accessible, screenshot-free tables & charts, and separates Results facts from Discussion interpretation without falsification. Fully integrates, without summarizing, scientific-critical-thinking (statistical_pitfalls), deep-research (meta_analysis, risk_of_bias), academic-paper-reviewer (statistical_reporting_standards), antislop-human (WCAG contrast-check), and alphagenome-variant-impact-score (AVI & co-plotting). Triggers: stage 06, data analysis, statistical data processing, normality test, anova, ancova, t-test, n-gain, data interpretation, make research charts."
metadata:
  version: "2.0.0"
  stage: "06"
  prev_stage: "05-research-execution"
  next_stage: "07-academic-writing"
  integrated_skills:
    - scientific-critical-thinking
    - deep-research
    - academic-paper-reviewer
    - antislop-human
    - alphagenome-variant-impact-score
---

# Stage 06 — Data Analysis & Evidence Synthesis

Helps researchers inspect, reproducibly process, visualize with high accessibility, and interpret **actual data** without manipulating numbers.

> [!IMPORTANT] **Stage 06 Hard Rules (Anti-Falsification & Reproducibility)**
> 1. **Zero Number Manipulation (Slides 15 & 33):** Do not alter numbers, silently drop outliers to reach $p < 0.05$, or hide non-significant results.
> 2. **Compute with Scripts, Not Mental Estimates:** For numeric data (CSV/tables), you must run Python (`_shared/scripts/data_analysis_helper.py` or a documented script) and report the exact numbers the script outputs.
> 3. **Privacy Gate:** Reject datasets that still contain PII (name/email/student or employee ID); send them back to Stage 05.
> 4. **Separate Fact vs. Interpretation (Slide 18):** Data facts go into *Results*; interpretation of meaning goes separately into *Discussion Seeds*.

---

## 1. Integrated Original Skill Guides (Must Read & Apply Without Summarizing)

1. **`scientific-critical-thinking` (Complete):** [statistical_pitfalls.md](../_integrated_skills/scientific-critical-thinking/references/statistical_pitfalls.md) ($p$-value misuse, multiple comparisons, small sample power, effect sizes, correlation vs causation, regression traps), [evidence_hierarchy.md](../_integrated_skills/scientific-critical-thinking/references/evidence_hierarchy.md), and [logical_fallacies.md](../_integrated_skills/scientific-critical-thinking/references/logical_fallacies.md).
2. **`academic-paper-reviewer` (Complete):** [statistical_reporting_standards.md](../_integrated_skills/academic-paper-reviewer/references/statistical_reporting_standards.md) (APA 7.0 reporting standards for parametric/non-parametric tests, regression, SEM, plus a list of *red flags*).
3. **`deep-research` (Complete):** [meta_analysis_agent.md](../_integrated_skills/deep-research/agents/meta_analysis_agent.md), [risk_of_bias_agent.md](../_integrated_skills/deep-research/agents/risk_of_bias_agent.md) (RoB 2 & ROBINS-I), and [systematic_review_toolkit.md](../_integrated_skills/deep-research/references/systematic_review_toolkit.md) (I² heterogeneity, GRADE) when the research is an SLR/meta-analysis.
4. **`antislop-human` (Complete — Visual Accessibility & Charts):** [../_integrated_skills/antislop-human/SKILL.md](../_integrated_skills/antislop-human/SKILL.md) together with the script [contrast-check.py](../_integrated_skills/antislop-human/contrast-check.py) and [WCAG.md](../_integrated_skills/antislop-human/references/WCAG.md):
   - Verify text color contrast ratios ($\ge 4.5:1$ normal, $\ge 3:1$ large text) and non-text graphic elements ($\ge 3:1$, WCAG 1.4.11) using `contrast-check.py` (do not guess contrast by eye — *anti Grey-on-Grey Hallucination*).
   - Apply the *Color-Only Feedback* ban: every difference between chart series must be accompanied by a numeric label, a hatch/line pattern, or a shape marker.
5. **`alphagenome-variant-impact-score` (Complete — For Genomic Data):** [../_integrated_skills/alphagenome-variant-impact-score/SKILL.md](../_integrated_skills/alphagenome-variant-impact-score/SKILL.md) — apply the AVI Phred score interpretation (`>=40` Top 0.01% down to `<10` Bottom 90%), the mandatory co-plot of *splicing* + continuous RNA-seq expression, and **Mandatory Atlas Deep-Linking** to the AlphaGenome Atlas for every variant discussed.
6. **Curated Education-Research Extensions (`education-skills/`):** [learning-analytics-interpretation-guide](../_integrated_skills/education-skills/ai-learning-science/learning-analytics-interpretation-guide/SKILL.md) and [gap-analysis-from-student-work](../_integrated_skills/education-skills/curriculum-assessment/gap-analysis-from-student-work/SKILL.md).

---

## 2. Official PPT Prompt Applied at This Stage (Slide 32 — Complete Verbatim)

### Prompt (f) — Reading Data
```text
Please act as an expert data analyst. I have uploaded data in the form of: {specify format — e.g., CSV, Excel table, SQL dump, or pasted table}. Carefully read and examine the dataset. Explain the data structure and summarize the key results in simple, easy-to-understand language. Describe the research findings supported by the data, highlight observable patterns or trends, and identify any anomalies or suspicious values. Present your analysis in a clear, well-structured, and data-driven manner, including concise recommendations or next steps if appropriate. The dataset is attached/ pasted below: {attach or paste data}.
```

Parameter guide & verification wrapper: see [../_shared/references/prompt_patterns_bilingual.md](../_shared/references/prompt_patterns_bilingual.md)

---

## 3. In-Depth Diagnostic Questions & Pre-Execution Review Gate

1. **Data Form & Integrity:** What is the file format (CSV/XLSX/SPSS/transcript/VCF), and what is the status of *missing values* / incomplete data?
2. **Measurement Scale & Prerequisites:** Is the data nominal/ordinal (raw Likert vs. interval MSI/Rasch) or ratio, and have normality/homogeneity been checked?
3. **RQ Mapping:** Which columns or themes answer RQ1, RQ2, etc.? *(Slide 15: results are presented in RQ order.)*

Present [../_shared/templates/pre_execution_review_template.md](../_shared/templates/pre_execution_review_template.md) together with the *Statistical Pitfalls* warnings, and wait for confirmation before running scripts or the full analysis.

---

## 4. Execution Flow, Reproducible Scripts & Stage 06 Gate

1. **Inspection & Privacy Check:** `python _shared/scripts/data_analysis_helper.py inspect <dataset_anon.csv>`
2. **Reproducible Statistical Tests (`_shared/scripts/data_analysis_helper.py`):**
   - `compare` (Shapiro-Wilk/KS + Levene + Independent/Welch t-test + Mann-Whitney U + Cohen's $d$ + N-Gain + colorblind-safe PNG chart)
   - `paired` (Paired t-test + Wilcoxon + Cohen's $d_z$ + N-Gain)
   - `ancova` ($F$, $p$, partial $\eta^2$)
   - `reliability` (Cronbach's Alpha)
3. **Verify Chart Palette Contrast (`antislop-human`):**
   ```powershell
   python _integrated_skills/antislop-human/contrast-check.py "#0072B2" "#FFFFFF"
   ```
4. **Presenting Results & Separation:** Draft clean Markdown tables (NOT raw SPSS *screenshots*!) and separate *Results* facts from *Discussion Seeds* in [../_shared/templates/06_analysis_report.md](../_shared/templates/06_analysis_report.md).
5. **`[PASS]` Gate to Stage 07:** All numbers match the actual script output/dataset 100%, prerequisite tests & *effect sizes* are reported, visuals have verified contrast, and *Results* is free of speculation.
