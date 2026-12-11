# Complete Official Prompt Bank & Slide Directives (Slides 23–34) + Anti-Hallucination Verification Wrappers

All official prompts and workflow directives from the *Scientific Article Preparation* reference framework (Slides 23–34) are preserved verbatim here in English alongside standardized parameter guides and anti-hallucination verification wrappers, and are embedded directly in the `SKILL.md` of each corresponding workflow stage.

---

## Prompt & Slide Directive Placement Map Across the Skill Suite

| Reference Material / Official Prompt | Slide | Embedded Directly In |
|---|---|---|
| Role & Boundaries of AI + AI Acceptance Criteria | Slides 23–24 | `00-ai-research-orchestrator`, `_shared/references/ai_ethics_and_guardrails.md` |
| AI Tool Optimization Table Across Writing Stages | Slide 25 | `00-ai-research-orchestrator`, `_shared/references/prompt_patterns_bilingual.md` |
| **Prompt (a)** Initial Idea Discovery / Brainstorming | Slide 26 | `01-research-discovery/SKILL.md` |
| **Prompt (b)** Scopus-Indexed Paper Outline Structure | Slide 27 | `04-research-planning/SKILL.md` & `07-academic-writing/SKILL.md` |
| Iterative Introduction Outline Review Directive | Slide 28 | `04-research-planning/SKILL.md` & `07-academic-writing/SKILL.md` |
| **Prompt (c)** Drafting the Introduction / State of the Art | Slide 29 | `07-academic-writing/SKILL.md` |
| **Prompt (d)** Critical Paper Reading / IMRD Section Review | Slide 30 | `03-literature-review/SKILL.md` |
| **Prompt (e)** Drafting the Methods Section | Slide 31 | `07-academic-writing/SKILL.md` |
| **Prompt (f)** Dataset Reading, Pattern Detection & Anomaly Screening | Slide 32 | `06-data-analysis/SKILL.md` |
| AI Misuse Patterns & 5 Core Academic Integrity Risks | Slide 33 | All stages (`00`–`08`), `_shared/references/ai_ethics_and_guardrails.md` |
| AI Usage Transparency Declaration | Slide 34 | `08-quality-control-publication/SKILL.md`, `_shared/templates/08_qc_audit_and_declaration.md` |

---

## Slide 25 — AI Tool Optimization Table by Research & Writing Stage

| Workflow Stage (Slide 25) | Authorized AI Role | Reference Tools Cited in Slide 25 | Equivalent Implementation in This Skill Suite |
|---|---|---|---|
| **Topic Ideation** | Research trend recommendations & candidate scoping | Claude, ChatGPT, Perplexity, Scholar GPT | Stage 01 (`01-research-discovery`) |
| **Literature Review** | Structured summaries & search keyword expansion | Elicit, SciSpace, Scite.ai, Perplexity, Connected Papers, Consensus | Stage 03 + `_integrated_skills/paper-lookup`, `literature-search-*`, `paper-finder`, `paper-processing` |
| **Outlining** | Systematic section-by-section manuscript blueprint | ChatGPT, Gemini, Julius | Stage 04 (`04-research-planning`) & Stage 07 |
| **Initial Drafting** | Paraphrasing & preliminary sentence formulation | ChatGPT, Claude, Quillbot | Stage 07 + `_integrated_skills/academic-humanizer` (+ `bahasa-peneliti` when bilingual/Indonesian) |
| **Data Processing** | Controlled numerical data computation (script-verified) | Julius, NumPy, SciPy, Pandas | Stage 06 + `_shared/scripts/data_analysis_helper.py` (NumPy/SciPy/Matplotlib) |
| **Data Reading** | Inspecting data structures, distributions & outputs | SciSpace, Julius, ChatGPT | Stage 06 (`Prompt f`) |
| **Data Interpretation** | Assisting translation of statistical outputs into substantive meaning | Julius, SciSpace, Claude | Stage 06 & Stage 07 (4-Pillar Discussion architecture) |
| **Raw IMRaD Drafting** | Assisting preliminary prose generation across IMRaD sections | Julius, Claude, ChatGPT, JenniAI | Stage 07 (`07-academic-writing`) |
| **Language Editing** | Grammar, academic register & stylistic refinement | Grammarly, DeepL | Stages 07 & 08 + `academic-humanizer` (+ `bahasa-inti`, `bahasa-peneliti` when bilingual/Indonesian) |
| **Plagiarism Screening** | Originality & text-similarity audit | Turnitin, iThenticate | Stage 08 + `_integrated_skills/academic-pipeline/references/plagiarism_detection_protocol.md` + external Turnitin/iThenticate verification reminder |

*(Mandatory Slide 25 preconditions across all rows: independent human verification, full authorial comprehension, zero fabrication of data or references, and strict compliance with target journal policies.)*

---

## Prompt (a) — Initial Idea Discovery / Brainstorming (Slide 26 -> Stage 01)

**Official Verbatim Prompt (English):**
```text
Identify current research trends in the topic [your topic] based on publications from the last five years. Provide 5 recent research ideas in the field of [your field] that are relevant to [specific theme], and explain the reasons for their relevance.
```

**Parameter Guide & Anti-Hallucination Verification Wrapper:**
- **Parameters:** Replace `[your topic]` with the broad phenomenon under study, `[your field]` with your academic discipline (e.g., science education, applied linguistics, bioinformatics), and `[specific theme]` with your target population, intervention, or analytical lens.
- **Slide 26 Follow-Up Directive:** *"Next, collect empirical research data and analyze the actual data. Never fabricate data."*
- **Verification Wrapper:** Treat all LLM-generated trend claims and candidate ideas strictly as **unverified search hypotheses** tagged `[TREND HYPOTHESIS — NEEDS LITERATURE VERIFICATION IN STAGE 03]`. Subject candidate ideas to feasibility stress-testing in Stage 02 and empirical bibliographic verification against real indexed publications in Stage 03 before adopting them as factual literature claims.

---

## Prompt (b) — Scopus-Indexed Paper Outline Structure (Slides 27 & 28 -> Stage 04 & Stage 07)

**Official Verbatim Prompt (English):**
```text
Act as a research advisor. Create a well-structured outline for this paper [insert the topic]. Here is what I want to write about: [insert idea]. Help me structure the paper for Scopus-indexed journal. The structure consists of Introduction, Theoretical Background, Purpose of the study, Method, Findings, Discussion and Conclusion. For each section, please suggest key points, transitions, and logical flow to improve coherence and say explicitly what I should write in every section.
```

**Slide 28 Directive — Iterative Review of the Introduction Outline:**
```text
If the outline fits your research design and target journal, proceed to draft the Introduction using this outline. If not, refine and adjust the outline iteratively until full alignment is achieved before drafting full prose.
```

**Parameter Guide & Anti-Hallucination Verification Wrapper:**
- **Parameters:** Populate `[insert the topic]` with the validated working title/focus and `[insert idea]` with the core research question, gap statement, design, and empirical scope established in Stages 01–04. If the target journal follows strict separated `IMRAD` or combined `IM-RAD` without a standalone `Theoretical Background` heading, merge theoretical constructs into the `Introduction` and `Discussion` per `_shared/references/imrad_and_paragraph_guide.md`.
- **Verification Wrapper:** Outlines must map exclusively to verified literature gaps (Stage 03) and actual planned/executed methods; reserve `[WRITE LAST — AFTER FULL MANUSCRIPT IS COMPLETE]` for the Abstract and never pre-populate placeholder empirical results before Stage 06 data analysis is complete.

---

## Prompt (c) — Drafting the Introduction / State of the Art (Slide 29 -> Stage 07)

**Official Verbatim Prompt (English):**
```text
Act as a journal editor. Create a well-structured introduction, that emphasize the state of the art. Here is what I want to write about: [insert idea].
```

**Parameter Guide & Anti-Hallucination Verification Wrapper:**
- **Parameters:** Supply `[insert idea]` using the user-approved Introduction outline (5-step funnel: Research Context → Research Problem → Previous Studies / *State of the Art* → Research Gap & Novelty → Research Objective / Questions) together with the verified Stage 03 synthesis matrix.
- **Verification Wrapper:** Cite **only** verified records present in the Stage 03 reference ledger or explicitly provided by the user. Never invent author-year citations to pad the *State of the Art*; flag any assertion still awaiting bibliographic backing with `[CITATION NEEDED: <specific claim requiring primary source>]`.

---

## Prompt (d) — Critical Paper Reading / IMRD Section Review (Slide 30 -> Stage 03)

**Official Verbatim Prompt (English):**
```text
[Upload the paper]. Review this paper. Provide the review of each section, focus on the findings/results. Highlight the strength and weakness of Introduction, Method, Result, and Discussion.
```

**Parameter Guide & Anti-Hallucination Verification Wrapper:**
- **Parameters:** Attach the full-text PDF or decomposed full text extracted via `paper-processing` (`[Upload the paper]`).
- **Verification Wrapper:** Anchor every extracted finding, sample size, statistical metric, strength, and methodological weakness directly to explicit text or tables in the uploaded document. If the source paper omits key methodological details (e.g., sampling frame, effect sizes, or reliability indices), record that omission explicitly as a methodological limitation rather than inferring unstated facts.

---

## Prompt (e) — Drafting the Methods Section (Slide 31 -> Stage 07)

**Official Verbatim Prompt (English):**
```text
Act as an expert researcher. Write the methods section with a very well-structured format, clear and detailed steps. Use an academic and authoritative tone. The method I have applied is: [describe the method here]
```

**Parameter Guide & Anti-Hallucination Verification Wrapper:**
- **Parameters:** Populate `[describe the method here]` with the researcher's actual operational specifications: research design (including cycle/phase architecture for CAR (Classroom Action Research) or R&D), anonymized setting and timeframe, population/sample ($N$) and sampling criteria, instruments and empirical validity/reliability coefficients, chronological procedures, prerequisite and inferential statistical tests (or qualitative coding protocol), and research ethics clearance.
- **Verification Wrapper:** Never fabricate sample sizes, psychometric indices, ethical approval numbers, or statistical procedures that the researcher did not actually execute. Insert `[RESEARCHER DETAIL NEEDED: <missing methodological specification>]` wherever operational details remain incomplete.

---

## Prompt (f) — Dataset Reading, Pattern Detection & Anomaly Screening (Slide 32 -> Stage 06)

**Official Verbatim Prompt (English):**
```text
Please act as an expert data analyst. I have uploaded data in the form of: {specify format — e.g., CSV, Excel table, SQL dump, or pasted table}. Carefully read and examine the dataset. Explain the data structure and summarize the key results in simple, easy-to-understand language. Describe the research findings supported by the data, highlight observable patterns or trends, and identify any anomalies or suspicious values. Present your analysis in a clear, well-structured, and data-driven manner, including concise recommendations or next steps if appropriate. The dataset is attached/ pasted below: {attach or paste data}.
```

**Parameter Guide & Anti-Hallucination Verification Wrapper:**
- **Parameters:** Specify `{specify format...}` and provide `{attach or paste data}` **only after** verifying that all personally identifiable information (PII) has been stripped or pseudonymized under the Stage 05 privacy gate.
- **Verification Wrapper:** Pair narrative inspection with deterministic Python computation (`_shared/scripts/data_analysis_helper.py`) so that all descriptive statistics, assumption tests, effect sizes, missing-value counts, and outlier flags come from executed code rather than LLM mental arithmetic. Report non-significant, null, or anomalous findings transparently without data trimming or p-hacking.

---

## Slide 34 — AI Usage Transparency Declaration (Stage 08)

**Official Verbatim Declaration Template (English):**
```text
The authors used [AI tool name and version] to assist with [purpose of use]. All AI-generated outputs were reviewed, verified, and edited by the authors. The authors take full responsibility for the accuracy and integrity of the manuscript.
```

**Parameter Guide & Journal Compliance Notes:**
- **Parameters:** Specify `[AI tool name and version]` (e.g., exact model and environment used) and `[purpose of use]` (e.g., initial topic brainstorming, literature matrix structuring, code-assisted statistical verification, academic English editing, or pre-submission quality auditing).
- **Compliance Wrapper:** Cross-check the target journal's current generative AI disclosure policy (e.g., COPE, ICMJE, Elsevier, Springer Nature, Taylor & Francis, or IEEE guidelines). AI tools must never be listed as co-authors, and this declaration should be placed in the dedicated *Declaration of Generative AI and AI-Assisted Technologies in the Writing Process* or *Acknowledgments* section during Stage 08 pre-submission verification.
