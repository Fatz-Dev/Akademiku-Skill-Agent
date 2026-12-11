---
name: data-analysis
description: "Standalone Web Stage 06 of the AI Research & Academic Writing Workflow: inspect datasets, patterns, and anomalies using the verbatim PPT Data Reading Prompt (Slide 32), guard against 16 statistical pitfalls, apply APA 7.0 statistical standards, RoB 2/ROBINS-I, Learning Analytics & Heritage student-work gap analysis, WCAG contrast, and AlphaGenome AVI interpretation inside one SKILL.md for claude.ai."
metadata:
  version: "2.0.0-web"
  stage: "06"
  prev_stage: "research-execution"
  next_stage: "academic-writing"
  web_format: "single-file-standalone"
---

# Stage 06 — Data Analysis & Evidence Synthesis (Standalone Web Edition)

Inspects actual anonymized datasets, runs reproducible statistical or qualitative analyses (using Web Python/Code Execution when available or verified exact formulas), enforces accessible non-screenshot tables and charts, and separates **empirical Results facts** from **Discussion interpretations**.

> [!IMPORTANT] **Hard Rules of Stage 06 (Anti-Falsification & Reproducibility)**
> 1. **Zero Number Manipulation (Slides 15 & 33):** Never alter numbers, silently delete outliers to push $p < 0.05$, switch to unjustified one-tailed tests, or conceal null/non-significant findings.
> 2. **Reproducible Computation Over Mental Guessing:** Never guess test statistics, $p$-values, or standard deviations by eye. Run Python (`numpy`/`scipy`) in Web Code Execution/Analysis whenever enabled; if running in pure chat without Python execution, mark computed gaps cleanly or walk through exact step-by-step formulas transparently with the researcher.
> 3. **Privacy Lock:** Immediately reject any uploaded table/transcript containing real names, IDs, or emails (`[BLOCKED — PII NOT ANONYMIZED]`) and send back to `05-research-execution`.
> 4. **Fact vs. Interpretation Separation (Slide 18):** Empirical figures belong strictly in *Results*; causal mechanisms and meanings go separately into *Discussion Seeds*.

---

## 1. Official PPT Prompt Applied at Stage 06 (Slide 32 — Verbatim)

### Prompt (f) — Reading Data & Detecting Anomalies
```text
Please act as an expert data analyst. I have uploaded data in the form of: {specify format — e.g., CSV, Excel table, SQL dump, or pasted table}. Carefully read and examine the dataset. Explain the data structure and summarize the key results in simple, easy-to-understand language. Describe the research findings supported by the data, highlight observable patterns or trends, and identify any anomalies or suspicious values. Present your analysis in a clear, well-structured, and data-driven manner, including concise recommendations or next steps if appropriate. The dataset is attached/ pasted below: {attach or paste data}.
```

**Verification Wrapper:**
- Confirm PII headers/contents are anonymized **before** analyzing `{attach or paste data}`.
- Report exact row counts ($N$), missing values, IQR outliers ($< Q_1 - 1.5\cdot\text{IQR}$ or $> Q_3 + 1.5\cdot\text{IQR}$), baseline imbalances, and non-significant findings transparently without silent trimming.

---

## 2. Statistical Pitfalls & APA 7.0 Reporting Standards

### A. Guardrails Against Common Statistical Pitfalls
1. **P-Value Misuse (Pitfalls 1–5):**
   - $p$-value $\neq$ probability the null hypothesis is true.
   - $p > 0.05$ (**non-significant**) $\neq$ proof of zero effect (may reflect underpowered $n$, high variance, or small true effect). Report CIs and exact $p$-values transparently.
   - Statistical significance $\neq$ practical importance; report **effect sizes** always.
   - Treat $p = 0.049$ and $p = 0.051$ as nearly identical continuous evidence (avoid *"marginally/almost significant"* hype). Never switch to a one-tailed test merely to pass $0.05$.
2. **Multiplicity & Fishing (Pitfalls 6–8):** Testing multiple outcomes/subgroups inflates Type I error (`~65%` chance across 20 tests at $\alpha=0.05$). Apply Bonferroni or FDR correction, prespecify primary outcomes, use interaction tests for subgroups, and never suppress non-significant outcomes.
3. **Sample Size & Power (Pitfalls 9–11):** Flag $n < 30$ limitations carefully; rely on confidence intervals and non-parametric checks when assumptions fail; **never compute *post-hoc power*** on observed data (it is mathematically redundant with the $p$-value).
4. **Effect Size Discipline (Pitfalls 12–14):** Always report standardized effect sizes alongside tests:
   - **Cohen's $d$** (independent/paired) or **Hedges' $g$**; **partial $\eta^2$** (ANCOVA/ANOVA); **$r$** (correlation / Mann-Whitney $r = Z/\sqrt{N}$); **Normalized Gain (N-Gain):** $g = \frac{\text{Post} - \text{Pre}}{\text{MaxScore} - \text{Pre}}$ (Hake criteria: `< 0.30` Low, `0.30 <= g < 0.70` Medium, `>= 0.70` High).
5. **Correlation vs. Causation & Ecological Fallacy (Pitfalls 15–16):** Never claim causation from correlational or group-aggregated data; verify assumption checks (Shapiro-Wilk/KS normality + Levene homogeneity) before selecting parametric vs. non-parametric tests (`Independent/Welch t-test` vs. `Mann-Whitney U`; `Paired t-test` vs. `Wilcoxon Signed-Rank`; `ANCOVA` checking covariate homogeneity of regression slopes).
6. **Reliability Check:** Compute `Cronbach's Alpha` ($\alpha = \frac{k}{k-1}(1 - \frac{\sum s_i^2}{s_T^2})$) for multi-item scales and document item counts + sample $N$.

### B. APA 7.0 Reporting Standards & Red Flags
- **Descriptive:** Report $M$ and $SD$ (parametric) or $Mdn$ and $IQR$ (skewed/non-parametric), exact $n$ per group.
- **Inferential:** Include test symbol, degrees of freedom, statistic, exact $p$-value (3 decimals, or $p < .001$), and effect size + 95% CI where applicable:
  - Example: `t(62) = 4.86, p < .001, Cohen's d = 1.22` | `F(1, 61) = 9.42, p = .003, partial eta^2 = .13`.
- **Red Flags to Reject:** Raw SPSS/Excel screenshots pasted as figures; reporting $p = 0.000$ instead of $p < .001$; reporting $t$-tests without assumption checks or effect sizes; claiming *"proven effective"* from gain scores without a comparison group or from R&D validity/practicality ratings alone.

---

## 3. Qualitative, SLR / Meta-Analysis & Genomics Protocols

### A. Qualitative & Mixed-Methods Analysis
- Follow explicit transparent coding (e.g., **Miles & Huberman**: data condensation/reduction → structured display matrix → conclusion drawing & verification).
- Pair thematic findings with pseudonymized verbatim quotes (`Student-04`, `Teacher-A`) and inter-coder/triangulation notes.

### B. SLR Risk-of-Bias & Meta-Analysis Rules
- **RCTs:** Apply **Cochrane RoB 2** (randomization, deviations, missing outcome data, measurement, selective reporting).
- **Non-Randomized Studies:** Apply **ROBINS-I** (confounding, selection, classification, deviations, missing data, measurement, reporting).
- **Heterogeneity & Certainty:** Quantify $I^2$ heterogeneity (justify fixed vs. random-effects model; inspect subgroup/sensitivity effects) and grade body of evidence certainty via **GRADE** (downgrade for risk of bias, inconsistency, indirectness, imprecision, publication bias; upgrade for large effect / dose-response).

### C. Genomics Domain — AlphaGenome AVI Interpretation & Plotting Rules
When analyzing genetic variant datasets:
- **Research Use Only:** Frame strictly as molecular/functional mechanism predictions (no clinical diagnosis or medical advice).
- **AVI Phred Scale (`Phred = -10 * log10(1 - quantile)`):** `>= 40` (Top 0.01%), `>= 30` (Top 0.10%), `>= 20` (Top 1.0%), `>= 15` (Top 3.16%), `>= 10` (Top 10.0%), `< 10` (Bottom 90%).
- **Top Percentile Formula:** `10^(-Phred / 10) * 100%`.
- **Mandatory Splicing Co-Plot Rule:** Whenever plotting or interpreting splicing variants (`SPLICE_JUNCTIONS`, `SPLICE_SITE_USAGE`, `SPLICE_SITES`), ALWAYS pair with **continuous RNA-seq expression** tracks to inspect both splice alteration and transcript abundance changes.
- **Mandatory Atlas Deep-Linking:** Always include clickable deep-links to `https://deepmind.google.com/science/alphagenome/atlas` for every variant analyzed or tabulated.

### D. Learning Analytics & Student-Work Gap Interpretation (`learning-analytics-interpretation-guide`, `gap-analysis-from-student-work`)
For educational, LMS/telemetry, or classroom assessment datasets:
1. **Decision-First & Distribution-Over-Averages Rule (Siemens & Long, 2011; Bienkowski, 2012; Mandinach & Gummer, 2016; Wise, 2014):**
   - Begin interpretation from the **pedagogical or research decision** (`RQ`), never from dashboard vanity metrics.
   - Always inspect **distributions, dispersion ($SD$, $IQR$), and subgroup breakdowns**—never rely on aggregate class means alone, which conceal bimodal splits and marginalized subgroup performance.
   - **Signal vs. Noise & Validity Blind Spots:** Separate meaningful learning shifts from measurement noise/small-$N$ volatility, never extrapolate correlational LMS clicks into causal learning gains, and explicitly state **what the dataset does NOT show** (affect, out-of-platform study, uncaptured misconceptions).
2. **Heritage (2010) & Hattie-Timperley Student-Work Gap Classification:**
   - Code student errors/outputs across three distinct diagnostic gap types before recommending interventions: **(a) Conceptual gaps** (faulty mental models/misconceptions), **(b) Procedural gaps** (execution/algorithm slips despite sound concept), and **(c) Communication/Discourse gaps** (understood concept but imprecise academic expression).
   - Map instructional next steps directly to Hattie & Timperley's three feedback anchors: *Where is the learner going?*, *How are they going now?*, and *Where to next?*

---

## 4. Accessible Tables & WCAG Colorblind-Safe Figures (`antislop-human`)

1. **No Raw Software Screenshots:** Convert every SPSS/R/Excel output into clean publication Markdown/LaTeX/DOCX tables (only horizontal top, header-bottom, and table-bottom rules; uniform decimals; sample $N$ and abbreviations in footnotes).
2. **WCAG 2.x Contrast Thresholds (Verify Numerically — Zero *Grey-on-Grey Hallucination*):**
   - **Normal Text:** Contrast ratio $\ge 4.5:1$.
   - **Large Text ($\ge$ 18px) & Non-Text Chart Elements (bars, lines, borders, WCAG 1.4.11):** Contrast ratio $\ge 3.0:1$.
   - **WCAG Formula:**
     `Contrast = (L1 + 0.05) / (L2 + 0.05)` where `L = 0.2126*R + 0.7152*G + 0.0722*B` (`c_lin = c/12.92` if `c <= 0.03928` else `((c + 0.055)/1.055)^2.4` for `c = hex/255`). Check unrounded (`4.498 < 4.5` fails!).
   - **Verified Reference Pairings:** Black on white (`21.00:1` PASS), `#333333` on white (`12.63:1` PASS), `#0072B2` on white (`5.14:1` PASS), `#666666` on white (`5.74:1` PASS), `#777777` on white (`4.48:1` FAIL normal text), `#999999` on white (`2.85:1` FAIL all).
3. **No Color-Only Encoding:** Use colorblind-safe Okabe-Ito palettes (`#0072B2` blue vs `#D55E00` vermilion/orange) **paired with** direct numeric labels, hatching patterns (`//`, `..`), line styles (`solid` vs `dashed`), or distinct marker shapes (`o`, `^`, `s`) so charts remain legible in grayscale print. Label all axes with units and include $N$ in figure captions.

---

## 5. In-Depth Diagnostic Questions, Pre-Execution Gate & Deliverable

### Diagnostic Questions & Pre-Execution Review Gate
Ask before running calculations or drafting the report:
1. **Data Format & Completeness:** File format (CSV/XLSX/transcript/VCF), missing-value counts, and confirmation that PII has been stripped?
2. **Measurement Scale & Assumptions:** Nominal/ordinal (raw Likert vs. interval Rasch/MSI) or ratio, and planned assumption checks?
3. **RQ Mapping:** Which columns, variables, or interview codes answer RQ1, RQ2, etc. (Slide 15: organize Results strictly by RQ)?

Present the **Pre-Execution Review Gate** (flagging statistical pitfalls such as small-$N$ power or missing covariates) and wait for approval before running Web Python analysis or generating tables.

### Stage 06 Output Template (`06_analysis_report.md`)
```markdown
# Stage 06 — Data Analysis Report (`06_analysis_report.md`)

**Anonymized Source Data:** `[filename]`
**Verification Method:** `[Web Python Code Execution (numpy/scipy) / Verified Analytical Equations]`

## 1. Dataset Structure & Anomaly Inspection (Prompt f, Slide 32)
- **Structure & Scale:** `N = ...`, groups, variables, measurement scales
- **Missing Values & IQR Outliers:** `[Transparent counts + researcher-approved handling]`

## 2. Assumption & Reliability Tests
| Test | Variable / Group | Statistic | Exact $p$-Value | Criterion | Decision |
|---|---|---|---|---|---|
| Normality (Shapiro-Wilk / KS) | | | | $p > 0.05$ | |
| Homogeneity (Levene) | | | | $p > 0.05$ | |
| Reliability (Cronbach $\alpha$) | | | — | $\ge 0.70$ | |

## 3. Primary Findings Ordered by RQ
### RQ 1: `[Restate RQ1]`
- **Publication-Ready Summary Table:** `[Clean Markdown table — NO screenshots]`
- **Inferential Test & Effect Size (APA 7.0):** `[e.g., t(62) = ..., p = ..., Cohen's d = ..., N-Gain = ...]`
- **Accessible Chart Specification:** `[Okabe-Ito palette + direct labels + hatch/markers + units + N in caption]`

## 4. Strict Fact vs. Interpretation Separation (Slide 18)
| Finding | Empirical Data Fact (*Results* — Zero Speculation) | Analytical Meaning (*Discussion Seeds* + Limitations) |
|---|---|---|
| 1 | | |

- **Stage 06 Gate Status:** `[PASS | REVISE | BLOCKED]`
```

### `[PASS]` Gate to Next Stage (`07-academic-writing`)
- 100% of numerical figures match verified dataset outputs; non-significant/anomalous values reported candidly.
- Prerequisite assumption tests & effect sizes reported in APA 7.0 format; visuals meet WCAG contrast & non-color-only rules.
- *Results* facts cleanly separated from *Discussion seeds*.
- **Reinforcement Reminder for Stage 07:** Organize Results by RQ, anchor Discussion on the 4 Pillars (Slide 17), write the Abstract LAST, enforce EN/ID anti-slop rules, and mark unverified citations `[CITATION NEEDED: ...]`.
