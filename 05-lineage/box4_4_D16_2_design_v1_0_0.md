# Box 4, story D16 (successor) — design

IPage, Lineage 4, box 4, design task of the story "The release gate refuses a task, story or sprint closed without Definition of Done evidence it can re-verify". Version 1.0.0, 2026-12-02.

**Concern: architecture.** The gate runs the framework's rules and its evidence bridge on planted probes. The model artefact is this design.

**Release check 1.7.0, check 12.** Each probe in `05-lineage/probes` holds a governed production lineage and one fault:
- `probe_D16_noevidence_v1_0_0.ttl`: a Done story with no evidence. The framework's validator must fail it and print "L2: a Done item must carry at least one Evidence artifact".
- `probe_D16_unattested_v1_0_0.ttl`: a Done story whose evidence is verified but does not attest its criterion. The validator must print the L3 words on an unattested criterion.
- `probe_D16_nodod_v1_0_0.ttl`: a story in progress that no Definition of Done governs. The validator must print "L2: no Definition of Done governs this item".
- `probe_D16_changedfile_v1_0_0.ttl`: an evidence record names the repository's VERSION.txt with a hash it does not have. The framework's evidence bridge, run on the probe with the repository as its workspace, must leave the record unverified for a hash mismatch.

A missing probe fails the step. The register itself passes these rules in check 4, the validator, and check 5, the bridge.

**What moves.** X_Done counts deliverable D16 while it is unmet. It reads 0 when this story is Done.
