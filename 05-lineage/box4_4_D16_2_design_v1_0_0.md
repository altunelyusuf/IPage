# Box 4, story D16 (successor) — design

IPage, Lineage 4, box 4, design task of the story "The release gate refuses a task, story or sprint closed without Definition of Done evidence it can re-verify". Version 1.0.0, 2026-12-02.

**Concern: architecture.** The gate runs the framework's rules and its evidence bridge on planted probes, and one rule of IPage for the part they do not check. The model artefact is this design.

**IPage's rule.** `ipo:DeliveryEvidenceHashedShape` in IPage's shapes 1.5.0, code `IPD_EVIDENCE:`. A Done work item (not a box) of a governed production lineage must have evidence of the kind `ArtifactEvidence` that records both a path and the file's hash. The framework's evidence bridge compares a recorded hash only for `ArtifactEvidence`; on a `TestEvidence` it never reads the hash, and check 5 counts that record as a report. So a hash on `ArtifactEvidence` is what lets the bridge find a later change to the file and check 5 fail on it. A Lineage 5 close made with the box tool, which writes `TestEvidence`, adds an `ArtifactEvidence` with the report's path and hash beside it. (Corrected after the box's second review, defect N1.) After the third review (defect M2), the rule requires this: every file named by the item's evidence, or by evidence attesting one of its criteria, has a hashed `ArtifactEvidence` of the same path among that evidence. New probes: `probe_D16_unrelatedhash` and `probe_D16_attestingonly` (refused), `probe_D16_hashed_ok` (accepted). Check 5 now keeps the unverified line of evidence typed with two kinds (observation O4; `probe_D16_dualkind`).

**Release check 1.7.0, check 12.** Each probe in `05-lineage/probes` holds a governed production lineage and the fault it is planted for. Small probes break other rules too, so each step reads only its own rule's words:
- `probe_D16_noevidence_v1_0_0.ttl`: a Done story with no evidence. The framework's validator must fail it and print "L2: a Done item must carry at least one Evidence artifact".
- `probe_D16_unattested_v1_0_0.ttl`: a Done story whose evidence is verified but does not attest its criterion. The validator must print the L3 words on an unattested criterion.
- `probe_D16_nodod_v1_0_0.ttl`: a story in progress that no Definition of Done governs. The validator must print "L2: no Definition of Done governs this item".
- `probe_D16_changedfile_v1_0_0.ttl`: an evidence record names the repository's VERSION.txt with a hash it does not have. The framework's evidence bridge, run on the probe with the repository as its workspace, must leave the record unverified for a hash mismatch.

- `probe_D16_unhashed_v1_0_0.ttl`: a Done story whose only evidence records no hash. IPage's shapes must refuse it with `IPD_EVIDENCE:`.
- `probe_D16_testhashed_v1_0_0.ttl` (added after the second review, defect N1): a Done story whose only evidence is a `TestEvidence` with a path and a hash. IPage's shapes must refuse it with `IPD_EVIDENCE:`.

A missing probe fails the step. The register itself passes these rules in check 4, the validator, and check 5, the bridge.

**What moves.** X_Done counts deliverable D16 while it is unmet. It reads 0 when this story is Done.
