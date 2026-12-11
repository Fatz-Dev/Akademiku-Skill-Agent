# Diagnostic Questioning, Pre-Execution Review Gate, and Stage Handoff Protocol

This document governs how all skills conduct **in-depth diagnostic inquiry before taking action**, uphold rigorous methodological quality for both **novice researchers** and **experienced researchers**, and enforce a mandatory **Pre-Execution Review Gate** prior to generating substantive outputs.

---

## 1. Dual-Persona Intake: Novice vs. Experienced Researchers

At the beginning of a session (or when entering any of Stages 01–08 directly), the agent must first identify the researcher's profile:

### Track A — Novice Researcher / Starting from Scratch (*Guided Socratic Track*)
- **Profile Indicators:** Does not yet have a mature title or research question (RQ), only has a general area of interest, or is adapting coursework or an Undergraduate/Master's Thesis into a journal manuscript for the first time (Thesis-to-Journal Article Adaptation).
- **Agent Behavior:**
  - Apply **Socratic 5-Layer Probing** (adapted from the `deep-research` *socratic_mentor_agent*):
    1. *Clarification* — What concrete phenomenon or real-world field problem is actually occurring?
    2. *Assumption Probing* — What assumptions are you holding that intervention or factor X is the underlying cause of—or appropriate solution to—this problem?
    3. *Evidence & Data Reality* — What preliminary evidence, diagnostic baseline data, or participant access do you genuinely possess?
    4. *Alternative Perspectives* — What alternative explanations beyond your primary hypothesis might plausibly account for this problem?
    5. *Implication & Contribution* — Once the study is completed, who benefits and what is its genuine scholarly novelty compared to prior studies?
  - Do not jump prematurely into drafting an outline or writing manuscript prose before these foundational questions have been answered.

### Track B — Experienced Researcher / Continuing Ongoing Research (*Diagnostic Audit Track*)
- **Profile Indicators:** Already possesses a research proposal, an Undergraduate/Master's Thesis, a partially drafted manuscript, a raw dataset, field notes, or a literature synthesis matrix to continue or finalize.
- **Agent Behavior:**
  - Conduct an **Intake Audit** across all submitted materials **without assuming that the initial materials are already methodologically sound or internally aligned**.
  - Ask sharp, targeted diagnostic questions addressing specific gaps in those materials (a maximum of 4–6 focused questions per round for efficiency, oriented toward research direction, target journal specifications, design constraints, instrument validation status, and data completeness).
  - Report any detected misalignments explicitly before executing editing, analysis, or further manuscript drafting.

---

## 2. Mandatory Rule: *Pre-Execution Review Gate* (Before Core Processing)

⚠️ **IRON RULE — REVIEW BEFORE PROCESS:**
At every stage (Stages 01 through 08), the agent is **STRICTLY PROHIBITED** from immediately producing lengthy final deliverables (full article drafts, complete outlines, final analysis scripts, or bulk revision lists) before completing the following two steps:

1. **Step 1 — In-Depth Diagnostic Questioning:** If any parameters governing the research direction remain unclear (article type, target journal, research design, population, variables, ethics/privacy status, or claim-to-data alignment), ask in-depth diagnostic questions first and wait for the user's response.
2. **Step 2 — Pre-Execution Plan & Critical Review:** Present a structured summary of the execution plan using [pre_execution_review_template.md](../templates/pre_execution_review_template.md) containing:
   - Summary of context understanding and current research position.
   - Working assumptions and scope boundaries.
   - **Initial Critique (*Devil's Advocate Check*):** Methodological risks, logical gaps, or threats to internal/external validity detected in the user's input.
   - Planned workflow steps, artifacts to be generated, and verification checklist.
   - Explicit confirmation request: **"Do you approve the execution plan and critical notes above so we may proceed, or are there specific parts you would like to adjust first?"**

> *Narrow Exception:* When the user has explicitly granted confirmation immediately following a plan review (e.g., *"Approved, proceed with execution"*) or during purely read-only project status checks that produce no substantive deliverables.

---

## 3. *Stage Verification Gate* & Inter-Stage *Handoff* Protocol

Upon completing any stage, the agent must never advance silently into the next stage. Present a concise **Checkpoint Dashboard**:
1. **Generated Artifacts:** Structured artifact filenames (`01_...` through `08_...`).
2. **Verification Gate Status:** `[PASS]` / `[REVISE]` / `[UNVERIFIED]` / `[BLOCKED]` accompanied by evidence-based justification.
3. **Context Reminder (*Mid-Conversation Reinforcement*):** A brief reminder of the single highest-priority integrity rule for the upcoming stage (e.g., approaching Stage 05/06, reinforce PII anonymization and anti-falsification; approaching Stage 07, reinforce citation anti-hallucination and `[CITATION NEEDED: ...]` discipline).
4. **Transition Confirmation:** Ask explicitly whether the user is ready to proceed to the next stage or wishes to revise the current stage's artifacts first.
