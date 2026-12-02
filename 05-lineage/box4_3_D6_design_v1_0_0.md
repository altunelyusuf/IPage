# Box 3, story D6 (successor) — design

IPage, Lineage 4, box 3, design task of the story "Queue the Delivery lineages to come, each at Opened with its mission, the rule-check repair first". Version 1.0.0, 2026-12-02.

**Concern: data.** The work is records in the register. No file other than the register changes.

## Records of each queued lineage

The records follow the form the framework's lineage template writes for a lineage and its mission (`backlog_lineage_template` 1.3.0, its `foundation` part), with IPage's own names (`Lineage05`, `Mission_L5`). The template derives the mission's name from a lineage named `L_X`, and IPage's lineages are named `LineageNN`. The opening block comes from the framework's `backlog_open_lineage` 1.5.0 under Profile_AgenticAdaptive, the profile Lineage 4 opened with.

| Record | Lineage 5 | Lineage 6 |
|---|---|---|
| ordinal, status | 5, Opened | 6, Opened |
| role | production (LR_Production) | production (LR_Production) |
| governed by | Lineage 4 (`Lineage04 governsLineage`) | Lineage 4 |
| depth, domain | full chain; ontology (shapes and the rule check) | full chain; infrastructure (the release) |
| mission | every one of IPage's 28 page rules refuses a page that breaks it, naming the rule, and RDODI receives in its own inbox what it needs to take up the stories moved to its agenda | every IPage release re-runs its measurements from a fresh clone and gets the figures recorded for that release |
| carried-forward stories | Lineage 3's S5 and S13 | Lineage 3's S12 |

**Who decides the mission.** Under the framework's rule, a mission is the Owner's declaration and names him as its decider (decidedBy Owner, the person accountable). Its origin is `Origin_Derived`. Its source names what it is derived from: the closure report of Lineage 3, the Owner-decided partial-scope declaration that moved five stories to RDODI, the Owner's ruling IP-R1 (carry the open work forward to narrow lineages), the closure report's "the repair of the rule shapes first", and the clause of Lineage 4's Owner-accepted mission ("laid out as a roadmap of narrow Delivery lineages, … the repair of the rule checks first"). Each mission is linked to the stories it carries forward (`prov:wasDerivedFrom`).

**Lineage 4's role.** Before this story (commit 6c21a05), Lineage 4 stated no role. The framework asks a lineage that governs others to state one (`hasLineageRole`, functional), so Lineage 4 gets `LR_Governance` in the same step.

**How it is kept.** The records are appended in one step, checked with the framework's step check (`keep`) and then with the validator, and committed as a record commit.

**What moves.** The stored query of Obj4v2_Roadmap counts no Opened lineage after Lineage 4 with a mission as 1, and any as 0. It reads 0 after this step.
