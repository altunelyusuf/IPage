# Box 2, story D10 (successor) — design

IPage, Lineage 4, box 2, design task of the story "The release gate runs, for every live lineage, the checks of the rule sets it adopted". Version 1.0.0, 2026-12-01.

**Concern: interface.** IPage's release check calls the framework's release item check and reads its VERDICT line. It does not judge the changelog itself.

**Step 9 of the release check (`03-tooling/release_check_v1_5_0.py`).**
1. It finds the baseline as the analysis says (the newest `IPage-v*` ancestor tag that is not the version being released). It then runs the vendored release item check on the span from that tag to HEAD with the globs and folders of the analysis. The step passes only when the VERDICT line says PASS.
2. The planted probe runs at every release. The check builds a scratch git repository that holds a copy of the register and one tool file, and tags it `IPage-v0.0.1`. It then commits a change to the tool file with no item moved, together with a changelog whose unplanned-work line is "None". The release item check runs on that span. The step passes only when a VERDICT is returned and it is not PASS. The scratch repository is removed afterwards.

**Why a scratch repository.** The fault is a release, so it needs a git span; planting it in IPage's own history would publish a false release. The scratch repository is made and removed inside each run.

**The validator.** Step 4 is unchanged (D10 analysis).

**What moves.** The objective X_Rules counts one deliverable, this story's (a release-gate check that refuses a planted fault for the rule sets every live lineage adopted), while it is not yet met. Its stored query is read by the framework's measurement runner, and it reads 0 when this story is Done.
