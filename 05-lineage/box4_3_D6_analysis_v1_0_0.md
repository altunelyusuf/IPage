# Box 3, story D6 (successor) — analysis

IPage, Lineage 4, box 3, analysis task of the story "Queue the Delivery lineages to come, each at Opened with its mission, the rule-check repair first". Version 1.0.0, 2026-12-02.

**Question.** Which verified gaps give each queued Delivery lineage its mission? Which carried-forward deliverables does each take, and in what order?

## Where the carried-forward work is recorded

Lineage 3 is archived in `05-lineage/archive/interactive_page_lineage_abox_archive_v1_2_0.ttl`.
- Its closure report (`Closure_L3`) says it did not deliver several things: rules as shapes that refuse a page and name the rule; rules as Stage 4 gates; the check of the pages already shipped; a page for every profile; the course page as one profile's page; a measured release path; and the hand-over. It carries that open work forward "to narrow lineages, the repair of the rule shapes first".
- The Owner-decided partial-scope declaration `PSD3_OutRDODI` moves five of those stories to RDODI's own agenda: S6 (the Stage 4 gates), S7 (RDODI's shipped pages), S8 (RDODI's profiles), and S10 and S11 (RDODI's course page). They change RDODI's files, which IPage's exclusion X1 forbids. RDODI takes them up using what IPage publishes.

That leaves three stories of Lineage 3 for IPage's own Delivery lineages: S5, S12 and S13. Each was checked against the repository at commit 8b7cb0d.

| Lineage 3 story and its criterion | Check today | Gap |
|---|---|---|
| S5: "Given a recorded rule, When a page that breaks it is checked, Then its shape refuses the page and names the rule." | IPage's shapes (`02-shacl-safeguards/interactive_page_ontology_shacl_v1_3_0.ttl`) hold 32 node shapes. 28 of them, one per rule, refuse a rule-check result that reads failed and name the rule ("Rule 28 -- …"); they read the output of the browser measurement (`06-page-measure/measure_page_rules_v1_1_0.py --out`), not a page itself. No check of IPage runs the measurement on a page and then these shapes: release check 1.5.0 validates the ontology against its shapes and runs the measurement's self-test only. | **Open in part.** The shapes exist and name their rule, but nothing runs them on a page, so no page is refused (the closure report's "built, but inert in the project's own checks"). |
| S12: "Given a published release, When the measurements are re-run from a fresh clone, Then they equal the figures recorded for that release." | Release check 1.5.0 runs each measurement script's self-test (its step 3). It does not compare a re-run against the figures recorded for a release. | **Open.** |
| S13: "Given the work is complete, When the hand-over is written, Then it states what is complete, what is open and how to check it, and it sits in the inbox of the session that takes over." | IPage's handover log records no outgoing hand-over to RDODI about what IPage publishes for RDODI's out-scoped stories. | **Open.** It can only be written once S5 has delivered what RDODI takes up. |

## The queue

The lineages are narrow, one closeable slice each, and the rule repair comes first, as the closure report and Lineage 4's scope clause require.

1. **Lineage 5, the page rules that refuse.** It takes S5 and the hand-over that follows it (S13). Mission, from the two open gaps: every one of IPage's 28 page rules refuses a page that breaks it and names the rule, and RDODI receives in its own inbox what it needs to take up its out-scoped stories. S13 goes in this lineage because its content is the published S5 and it has no work of its own.
2. **Lineage 6, releases that reproduce their measurements.** It takes S12. Mission, from the open gap: every IPage release re-runs its measurements from a fresh clone and gets the figures recorded for that release.

Lineage 6 follows Lineage 5 because its measurements include the rule checks Lineage 5 builds. The two lineages share no items, so under story D8 they run one at a time, in this order.

## What the records need (for the design)

Each queued lineage needs:
- the next free ordinal after Lineage 4, and the status Opened;
- its mission, decided by the Owner's recorded rulings: IP-R1 (carry the open work forward to narrow lineages) and Lineage 4's own scope, which he decided;
- the framework's production role, and Lineage 4 as its governing lineage (governsLineage);
- the carried-forward stories it takes, named on the mission.

The framework's lineage template writes a lineage, its mission and its seed (`--seed-only`), and opens it with a profile's rule sets. Lineage 4 opened under the agentic adaptive profile (Profile_AgenticAdaptive), so the queued lineages open under the same one.
