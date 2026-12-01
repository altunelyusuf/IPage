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
| 5 | The digest audit of Lineage 2 passes on the two read together | run with the framework's own check, not with a script of IPage's: `backlog_archived_digest_check_v1_1_0.py --archive 05-lineage/archive/interactive_page_lineage_abox_archive_v1_2_0.ttl` (framework 5.5.42, vendored). It proves itself first ("a reproducing chain classifies PASS, a chain with one tampered digest classifies FAIL"), then reports 2 archived lineages, 1 reproducing: Lineage 2. |

Result: the criterion holds.

**Found on the way, outside this story's criterion.** The same run reports that Lineage 3's recorded stage digests reproduce under none of the framework's digest tables v1 to v5. IPage's own audit script has passed Lineage 3 in every release check, because it sets aside planning tasks, items an owner-decided scope change admitted, and outputs a stage revision retracted; the framework's check sets none of them aside. This is a finding for the box's review, with its remedy carried as a defect item of Lineage 4.
