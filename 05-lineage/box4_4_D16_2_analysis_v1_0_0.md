# Box 4, story D16 (successor) — analysis

IPage, Lineage 4, box 4, analysis task of the story "The release gate refuses a task, story or sprint closed without Definition of Done evidence it can re-verify". Version 1.0.0, 2026-12-02.

**Question.** What does the framework (vendored 5.5.52, shapes 1.239.0) refuse of a close without re-verifiable evidence, and what is left for IPage?

| Fault | Framework rule (its words) | Left for IPage |
|---|---|---|
| A task, story or box item is Done with no evidence, or none verified | EvidenceBoundDoneShape ("L2: a Done item must carry at least one Evidence artifact", and the verified form). A task inherits the obligation from the item it was planned for. It judges every work item. | none |
| A Done item's acceptance criterion is attested by no verified evidence | ItemCompletenessLinkageShape ("L3: an acceptance criterion of this Done item is attested by no bridge-verified evidence") | none |
| An item no Definition of Done governs | ItemCompletenessLinkageShape ("L2: no Definition of Done governs this item"), through its own, its container's or an effective one | none |
| Evidence whose file is missing or changed | The framework's evidence bridge leaves it unverified, naming the hash mismatch or the missing path. IPage's release check reads the bridge on the register and fails on any such record that is not history (check 5, from box 8). | A probe, run at every release, showing that the bridge still refuses a changed file |

A box closes only when every member is Done or carried over (story D17), so a box's Definition of Done rests on its members' evidence. **No IPage shape is needed.**

**What the gate needs.** A planted probe for each fault, run at every release, that requires the rule's own words (or, for the bridge, its hash-mismatch refusal).
