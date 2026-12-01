# IPage 1.19.7

Date: 2026-12-02. A release of Lineage 4 (IPage's Governance lineage), box 2, from the work branch lineage4-work.

- **Lineage 4 restarted from its Mission stage** (the Owner's ruling IP-R16, 2026-12-01). The framework's order check had read Lineage 4 as bypassed: its stage outputs named their closing commits in words, and its first stories came before its Backlog output. The bypass is recorded, the five stage outputs were rebuilt one per commit with their closing commits as hashes, and the earlier items are kept as items that came before the restarted chain. The order check now reads Lineage 4 as in order.
- **Box 2 closed** (stories D7 and D10, the successors, Done). `03-tooling/release_check_v1_5_0.py` replaces 1.4.0 and runs two more of the framework's checks at every release:
  - **The order check.** The framework's order check runs on the register and on a planted probe lineage whose Backlog output comes before its Objective output. The release fails unless the probe is refused.
  - **The release item check.** The framework's release item check runs from the previous release tag. Its governed folders include every folder a live lineage governs by its own record, so the handover inbox is counted. A planted release with no item moved and a bare "None" as its unplanned work must be refused for that reason.
  - **Readings.** Of the three phase-control deliverables, two are now unmet (three before). The rule-enforcement objective reads 0 unmet (one before). The mission's count of unmet deliverables reads 12 (14 before).
  - **Review.** Three independent reviews. The first two found defects (a probe that did not test its rule, an uncounted governed folder, sentences written from memory); each was repaired, and the third found none.
- **Framework 5.5.49 taken up** (the Owner's ruling IP-R17, 2026-12-02). The framework changed the rule that had refused box 2's close, because it read the box's withdrawn stories as blocked. The new copy is vendored beside 5.5.42. The work guard, its hooks and the release check read the new copy. The impediments on box 2 are cleared by the framework's own ways. Ten finished items whose records the restart appended to are re-approved with the framework's step check.
- **Box 2's findings** are answered in the register or carried into the grooming of stories D8 and D11.
- **Release tags** are local only.

**Unplanned work:** the restart of Lineage 4 from its Mission stage, under the Owner's ruling IP-R16 (2026-12-01), and the take-up of framework 5.5.49 with the clearing of box 2's impediments, under the Owner's ruling IP-R17 (2026-12-02).
