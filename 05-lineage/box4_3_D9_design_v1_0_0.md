# Box 3, story D9 (successor) — design

IPage, Lineage 4, box 3, design task of the story "The release gate refuses a Delivery lineage that opens a box before its packages are chosen and its forecast discussed". Version 1.0.0, 2026-12-02.

**Concern: architecture.** The gate runs the framework's own rules and proves each one with a probe. No IPage shape is added, because no gap is left (analysis).

**Release check 1.6.0, step 10.** The framework's validator runs on three probes in `05-lineage/probes`. Each holds one production lineage that adopts the rule set it tests:
- `probe_D9_packages_v1_0_0.ttl`: a planning event takes a story into a box, but no package targeting that box delivers the story's deliverable. The step requires `RNP_SPRINT_NOPKG:`.
- `probe_D9_forecast_v1_0_0.ttl`: a checkpoint's date is predicted by a forecast that has no discussion record. The step requires `FD_UNDISCUSSED:`.
- `probe_D9_baseplan_v1_0_0.ttl`: a second box is in progress with no base plan. The first box is exempt, by the framework's ruling G231. The step requires `BP_NOBASEPLAN:`.

For each probe, the step passes only when the validator fails and prints the code. A missing probe fails the step. On the live register these rules run in the validator step (step 4), which must pass.

**What moves.** A_Planning counts four planning deliverables (D9, D13, D14, D18) while they are unmet. It reads one less when this story is Done.
