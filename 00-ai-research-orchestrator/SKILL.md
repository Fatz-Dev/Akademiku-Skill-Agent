---
name: ai-research-orchestrator
description: "Sub-orchestrator compatibility alias for the primary Mother Skill (../SKILL.md — ai-research-workflow). Use the root Mother Skill (../SKILL.md) as the single entry point; this file refers directly to the Mother Skill and maintains the stage handoff matrix."
metadata:
  version: "2.1.0"
  archetype: "orchestrator-alias"
  canonical_mother_skill: "../SKILL.md"
  related_skills:
    - ai-research-workflow
    - research-discovery
    - research-feasibility
    - literature-review
    - research-planning
    - research-execution
    - data-analysis
    - academic-writing
    - quality-control-publication
---

# Sub-Orchestrator Compatibility Alias (`00-ai-research-orchestrator`)

> [!IMPORTANT] **Single Source of Truth — Mother Skill**
> Primary orchestration, the *5-Axis Diagnostic Intake*, the *Prerequisite Back-Check* (for mid-stream / 50%-complete research), the *Archetype & R&D Product Maturity Gate*, and the *Pre-Execution Review Gate* are centralized in the **parent Mother Skill**: [../SKILL.md](../SKILL.md) (`ai-research-workflow`).

When this file is invoked directly (for legacy invocation compatibility):
1. **Immediately read and apply in full** [../SKILL.md](../SKILL.md) along with [_shared/references/mother_routing_scenarios.md](../_shared/references/mother_routing_scenarios.md).
2. Use the transition table and *Mid-Conversation Reinforcement* prompts in [references/stage_handoff_matrix.md](references/stage_handoff_matrix.md) for every stage handoff `01 → 02 → ... → 08`.
3. Apply in full the research integrity rules in [../_shared/references/ai_ethics_and_guardrails.md](../_shared/references/ai_ethics_and_guardrails.md), [../_shared/references/critical_thinking_and_da.md](../_shared/references/critical_thinking_and_da.md), as well as [../_integrated_skills/academic-pipeline/SKILL.md](../_integrated_skills/academic-pipeline/SKILL.md), [../_integrated_skills/deep-research/SKILL.md](../_integrated_skills/deep-research/SKILL.md), [../_integrated_skills/bahasa-skills/SKILL.md](../_integrated_skills/bahasa-skills/SKILL.md), and [../_integrated_skills/science-overview/SKILL.md](../_integrated_skills/science-overview/SKILL.md).
