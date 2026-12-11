# Stage 06 — Data Analysis Report (`06_analysis_report.md`)

**Source Dataset (Anonymized):** `[CSV/XLSX/transcript filename]`  
**Reproduction Script:** `[e.g., run_analysis.py or _shared/scripts/data_analysis_helper.py command]`

> **Hard Analysis Rule:** Every figure reported below MUST be computed directly from the researcher's actual dataset. Never discard outliers or alter numerical values to force alignment with a hypothesis.

## 1. Dataset Structure & Data Quality Inspection (Prompt f, Slide 32)
- **Size & Structure:** Row count ($N$), number of groups, variables, and measurement scales (nominal/ordinal/interval/ratio).
- **Anomalies, *Missing Values* & Outliers:** `[Report transparently alongside the handling decisions approved by the researcher]`

## 2. Assumption & Reliability Test Results (If Quantitative)
| Test | Variable / Group | Test Statistic | $p$-Value | Criterion | Decision |
|---|---|---|---|---|---|
| Normality (Shapiro-Wilk / KS) | | | | $p > 0.05$ | |
| Homogeneity (Levene) | | | | $p > 0.05$ | |

## 3. Hypothesis Testing / Primary Analysis Results (Ordered by Research Question)
### RQ 1: `[Restate RQ1]`
- **Descriptive Statistics / Summary Table:** *(Presented as a clean formatted table, not a raw software screenshot)*
- **Inferential Test + Effect Size:** `[e.g., t(df) = ..., p = ..., Cohen's d = ... / ANCOVA F = ..., p = ..., partial eta^2 = ... / N-Gain = ...]`
- **Visual Asset:** `[figures/fig1_...png]`

### RQ 2 (or Qualitative / Thematic Analysis): `[Restate RQ2]`
- **Structured Findings / Theme & Code Matrix (Miles & Huberman) + Anonymized Verbatim Quotes:** `[...]`

## 4. Strict Separation: Empirical Findings (*Results*) vs. Preliminary Interpretation (*Discussion Seeds*)
| Aspect | Actual Data Facts (*Results* — Interpretation-Free) | Meaning & Plausible Explanations (*Discussion Seeds* + Limitations) |
|---|---|---|
| Finding 1 | | |
| Finding 2 | | |

- **Stage 06 Gate Status:** `[PASS / REVISE / BLOCKED]`
