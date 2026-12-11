---
name: ai-research-orchestrator
description: "Alias kompatibilitas sub-orkestrator untuk Mother Skill utama (../SKILL.md — ai-research-workflow). Gunakan Mother Skill root All-skill/SKILL.md sebagai pintu masuk tunggal; berkas ini merujuk langsung ke Mother Skill dan menyimpan matriks handoff tahap."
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
> Orkestrasi utama, *5-Axis Diagnostic Intake*, *Prerequisite Back-Check* (untuk riset setengah jadi 50%), *Archetype & R&D Product Maturity Gate*, serta *Pre-Execution Review Gate* kini berpusat di **Mother Skill induk**: [../SKILL.md](../SKILL.md) (`ai-research-workflow`).

Saat berkas ini dipanggil langsung (untuk kompatibilitas pemanggilan lama):
1. **Segera baca dan terapkan penuh** [../SKILL.md](../SKILL.md) beserta [_shared/references/mother_routing_scenarios.md](../_shared/references/mother_routing_scenarios.md).
2. Gunakan tabel transisi dan *Mid-Conversation Reinforcement* pada [references/stage_handoff_matrix.md](references/stage_handoff_matrix.md) untuk setiap perpindahan tahap `01 → 02 → ... → 08`.
3. Terapkan penuh aturan integritas pada [../_shared/references/ai_ethics_and_guardrails.md](../_shared/references/ai_ethics_and_guardrails.md), [../_shared/references/critical_thinking_and_da.md](../_shared/references/critical_thinking_and_da.md), serta [../_integrated_skills/academic-pipeline/SKILL.md](../_integrated_skills/academic-pipeline/SKILL.md), [../_integrated_skills/deep-research/SKILL.md](../_integrated_skills/deep-research/SKILL.md), [../_integrated_skills/bahasa-skills/SKILL.md](../_integrated_skills/bahasa-skills/SKILL.md), dan [../_integrated_skills/science-overview/SKILL.md](../_integrated_skills/science-overview/SKILL.md).
