# Box 1, story D5 — verification report

Lineage 4 (Governance), box 1. Verification task of story D5. Written 2026-12-01, inside box 1 (opened 05:50:16 UTC).

**Criterion (AC4_D5).** The archive holds Lineage 2 with its outcome and every one of its items closed. The live register holds only its archived pointer. The digest audit of Lineage 2 passes on the two read together. This report records this, citing the archive by its content hash.

Lineage 2 was set down in IPage 1.13.0 (2026-11-08), before this lineage's backlog existed. The archive is this story's evidence; this report is the artifact made inside the box.

| # | Check | Result |
|---|---|---|
| 1 | The archive holds Lineage 2 | `05-lineage/archive/interactive_page_lineage_abox_archive_v1_2_0.ttl`, sha256 `43a0c5839714c80a9e4fe31ee83840e4703bde2c3b0ae5d9c10f866fafedb070`, last changed in commit de2a343 (2026-11-08) |
| 2 | With its outcome | status `LS_Abandoned`, `lineageArchived true`. Its closure report, "Closure report of Mission 1: replaced, nothing delivered", is marked Cancelled. |
| 3 | Every one of its items closed | 14 items, all Cancelled; the closure report names each as cancelled (5 epics, 9 stories) |
| 4 | The live register holds only its archived pointer | register 0.74.0: Lineage 2 carries only its pointer statements (`LS_Archived`, `lineageArchived true`, the archive file, the archival time and trigger) and a correction comment of 2026-11-08; no item of Lineage 2 is in the live register (0) |
| 5 | The digest audit of Lineage 2 passes on the two read together | run with the framework's own verifier, not with a script of IPage's, on the live register and the archive together: `backlog_pipeline_verify_v1_15_0.py 05-lineage/interactive_page_lineage_abox_v0_74_0.ttl 05-lineage/archive/interactive_page_lineage_abox_archive_v1_2_0.ttl --lineage Lineage02` (framework 5.5.42, vendored). It reports all 5 recorded stage outputs (Mission, Scope, Goal, Objective, Backlog) reproducing, and `VERDICT: PASS - every recorded digest reproduces and the chain is a line`, exit 0. |

Result: the criterion holds.

**Correction, 2026-12-01 (after the independent review).** The first text of check 5 cited `backlog_archived_digest_check_v1_1_0.py --archive ...` as the run that proves this. That run read the archive alone, not the two together, and its overall verdict was `VERDICT: FAIL (1 new)`, because of Lineage 3. Lineage 2 did reproduce in it. Check 5 now cites the run that reads the two together, as the criterion asks.

**Found on the way, outside this story's criterion.** The framework's archived-digest check reports that Lineage 3's recorded stage digests reproduce under none of the framework's digest tables v1 to v5. IPage's own audit script passes Lineage 3, because it sets aside planning tasks, items an owner-decided scope change admitted, and outputs a stage revision retracted. Lineage 3 is archived and stays under the rules of its own day; it is not adapted to newer ones. What remains is that IPage's release check relies on IPage's own script to audit a lineage. That is a finding for this box's review. No defect item exists for it yet: an earlier text of this report said one did, and it did not.
