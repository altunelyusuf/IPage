# Box 4, story D16 (successor) — analysis

IPage, Lineage 4, box 4, analysis task of the story "The release gate refuses a task, story or sprint closed without Definition of Done evidence it can re-verify". Version 1.0.0, 2026-12-02.

**Question.** What does the framework (vendored 5.5.52, shapes 1.239.0) refuse of a close without re-verifiable evidence, and what is left for IPage?

| Fault | Framework rule (its words) | Left for IPage |
|---|---|---|
| A task or story is Done with no evidence, or none verified | EvidenceBoundDoneShape ("L2: a Done item must carry at least one Evidence artifact", and the verified form). It judges every work item on its own evidence; a Done task with none of its own is refused. | none |
| A Done item's acceptance criterion is attested by no verified evidence | ItemCompletenessLinkageShape ("L3: an acceptance criterion of this Done item is attested by no bridge-verified evidence") | none |
| An item no Definition of Done governs | ItemCompletenessLinkageShape ("L2: no Definition of Done governs this item"), through its own, its container's or an effective one | none |
| Evidence whose file is missing or changed | The framework's evidence bridge leaves evidence unverified when its recorded file is missing, or when the file's hash differs from the one recorded. Evidence that records no hash (a check that exists, with no command to re-run, as the box tool writes) is left as a report, and a later change to its file goes unfound. | Rule **IPD_EVIDENCE**: a Done item of a governed Delivery lineage has `ArtifactEvidence` that records its file's hash (the bridge compares a hash only on that kind; a hash on `TestEvidence` is never read), and every file its evidence names (its own evidence, and evidence attesting one of its criteria: a test spec, an artifact path or a review record) has a hashed `ArtifactEvidence` of the same path among that evidence, so a hash on an unrelated file does not count (third review, defect M2). With it, IPage's release check, which reads the bridge on the register (check 5), fails on a changed file. Also a probe, at every release, showing that the bridge still refuses a changed file |

A box's own state is derived from its members: the framework refuses a container whose asserted state disagrees with the state derived from them (ContainerShape, "L1: a container's asserted state disagrees with the state derived from its members"), so a box is Done only when every member not carried over by its review is Done. A box whose closing review carries over every member is Done with no evidence of its own; that is a box that finished nothing, which Scrum allows as a sprint outcome, and the carried members' evidence is owed when they close (third review, observation O2), and a box's Definition of Done rests on its members' evidence. **One IPage shape is needed, IPD_EVIDENCE.** The first version of this analysis said none was; the box's first review found the gap (defect D1).

**What the gate needs.** A planted probe for each fault, run at every release, that requires the rule's own words (or, for the bridge, its hash-mismatch refusal).
