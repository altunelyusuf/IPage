# Box 8 of Lineage 4 — independent review

Started: 2026-12-01T08:48:13Z (UTC). Reviewer: Claude Opus 5.5 (claude-opus-5-5), a fresh session that took no part in the box.
Read on branch lineage4-work at 11a7ca7 (the frozen brief), register v0.75.0, archive v1.2.0, framework 5.5.42 (vendored). Scratch work in /tmp/rv only.

## 1. The repairs

### R1 — objectives measured by stored SPARQL queries (AC4_R1): PASS on the criterion; its artifacts carry false claims (defects D2, D3)

What I checked:
- The framework's runner (`backlog_run_measures_v1_1_0.py`, with the archive) on all 28 live objectives (`Obj4v2_*`). Every one ran its stored query. Readings: Execution 14, A_Phases 3, A_Planning 4, A_Artifacts 2, X_Monitor 2, the other ten X_ objectives 1 each, Roadmap 1, Mission 15, every other objective 0. These match the verification report.
- None of the 28 stored queries names a script. The 28 withdrawn objectives keep their shell commands as history and carry `Ach_Withdrawn`.
- Planted facts in copies of the register (/tmp/rv/plant), read with the runner:

| Planted | Mission | X_Done | X_Rules |
|---|---|---|---|
| none | 15 | 1 | 1 |
| R1 set Done | 14 | 1 | 1 |
| R2 set Done | 15 | 1 | 1 |
| Story D16 set Done | 14 | 0 | 1 |
| R1 and R2 set Done | 14 | 1 | 1 |

  The readings move as the queries define. They also show defect D1: R2 moves none of the objectives it is recorded as pursuing.
- Facts held in files: the validate facts carry a SHA-256 and are checked by the framework's evidence bridge. The changes and outside facts carry no hash (see D3).
- Nothing published is gone or changed. The box tool's own `committed_lost`, comparing origin/main `interactive_page_lineage_abox_v0_74_0.ttl` with the current register, finds 0. A plain triple diff finds 10 differences, all exempt: 7 status pointers (Story4_D1–D5, It4_1, Lineage04) and 3 version-header triples. Inside the box (1dec3af to HEAD), the only statements that differ are 5 status pointers (R1, R2, R3, It4_8, one proposal's status).

### R2 — the release check runs the framework's own checks (AC4_R2): PASS on the criterion; see observations O1, O2 and O9

What I checked:
- `release_check_v1_4_0.py --write-manifest` ran on a copy of HEAD (/tmp/rv/ipage, ONTOLOGIES_ROOT set): RELEASE CHECK: PASS. Evidence bridge: 1141 verified, 18 reports, 70 recorded deletions, 8 earlier facts. Lineage 4 pipeline verifier: PASS. Archived digest check: within the baseline. 410 files.
- I ran it again on a fresh clone at the report's own commit 5bacc66: PASS, with 1141 / 70 / 8 (the report prints 1144 / 69 / 6; O9).
- Planted fault 1: the Objective stage digest of Lineage 4 tampered. Result: FAIL "not reproducing: Stage_Objective", and the manifest line passed because it was rewritten first. The release check catches this fault.
- Planted fault 2: one sentence appended to `box4_1_D1_verification_v1_0_0.md`, a verified report of box 1. Result: RELEASE CHECK: PASS. The release check does not catch this fault (O1).
- The release check no longer calls `evidence_audit` or `digest_audit`; they appear only in its docstring. One live version: PASS.
- Without the baseline, the framework's archived digest check fails on Lineage 3. With IPage's baseline file, it passes. This is the framework's ratchet mechanism and is disclosed in the baseline file.

## 2. The stage revision SRev4_4 (ruling IP-R15)

The framework's rules hold:
- **Retraction before rebuild.** 086176c holds only the ruling, the revision and four `outputRetracted true` statements. Then d5bfbda (the two proposals and R3 withdrawn). Then one commit per stage: ae273c5 Scope, b5dc8e6 Goal, 7b4d395 Objective, 6d69184 Backlog.
- **Each rebuilt output consumes the last unretracted one.** Out4_Scope4 consumes Out4_Mission, Out4_Goal3 consumes Out4_Scope4, Out4_Objective2 consumes Out4_Goal3, and Out4_Backlog2 consumes Out4_Objective2. Every older Scope, Goal, Objective and Backlog output is retracted.
- **Items re-enter by admission.** All 33 epics, stories and repairs of Lineage 4 are `admittedByOutput Out4_Backlog2`. None is left out.
- **The revision starts below the Mission stage.** `revisesFromStage Stage_Scope`. It is decided by the Owner. StageRevisionShape: no violation.
- **The framework's verifier** (`backlog_pipeline_verify_v1_15_0.py --lineage Lineage04`): 5 of 5 stage outputs reproduce. VERDICT PASS.
- **The rebuilt objectives keep what they replace.** For all 28 pairs (`wasRevisionOf`), I compared goal, metric, target value, direction, baseline, scope, checkpoint, measurement kind, label and `metricMovableBy`. All are identical. The `wasDerivedFrom` trees map one to one.

What is not clean (observations, not rule breaks): O3, O4, O5, O6, O7.

## 3. Definition of Done DoD4 for R1 and R2

Both repairs are still InProgress, so criteria 1 to 3 can only hold at the close.

| Criterion | R1 | R2 | What I checked |
|---|---|---|---|
| 1 evidence exists | owed at close | owed at close | no `hasEvidence` on either yet |
| 2 names its verifier | owed at close | owed at close | no `verifiedBy` yet |
| 3 verifier is not builder | owed at close | owed at close | builder is Run_4_8_Builder; this review is by another session |
| 4 groomed before box opened | holds | holds | Refine4_R1_1 and Refine4_R2_1 at 06:46:29Z; box start 07:28:29Z |
| 5 verification and validation tasks | holds | holds | Plan_4_8_* produce Task_Verification and Task_Validation |
| 6 criterion names its artifact | holds | holds (cites the superseded 1.0.0; O2) | the framework's criterion resolver resolves both |
| 7 not measured by IPage's script | holds | holds | no `measuredWithTool` on AC4_R1 or AC4_R2 |
| 8 validator, no violation | holds | holds | `backlog_validate_v1_22_0.py`: 0 Violation, 201 Warning; CONFORMANT |
| 9 release check passes | holds | holds | PASS on a copy of HEAD |

## 4. The readings

| Objective | Number (framework's runner) | What I observed |
|---|---|---|
| Obj4v2_Mission | 15 | Agrees with my own count. Of Scope4's 20 required deliverables, 15 are not met: D6 to D19 have open stories, and Del4_R1 has R1 InProgress. D1 to D5 are met. R1 Done reads 14. |
| Obj4v2_X_Done | 1 | Agrees with my own count. D16's only story, Story4_D16, is Proposed. It reads 0 only when Story4_D16 is Done. R2 Done leaves it at 1 (D1). |

## 5. Defects

**D1. R2 is recorded as pursuing an objective it cannot move.**
- The record: `pcl:Defect4_R2 backlog:pursuesObjective pcl:Obj4v2_X_Done`. It was re-asserted in this box by 7b4d395 and carried from the grooming in 1dec3af.
- Why it is wrong: Obj4v2_X_Done counts only Del4_D16, and its `metricMovableBy` is only Story4_D16. R2 satisfies Del4_D10, which belongs to Obj4v2_X_Rules.
- Planted: with R2 set Done, X_Done stays 1. X_Rules also stays 1, because Story4_D10 is open.
- Effect: the close's "reading of each objective the repair moves" rests on a false link. The same wrong link sits on R3 (withdrawn) and in the impact statement of CR_3.

**D2. A false claim in R1's analysis.**
- The claim, in `box4_8_R1_analysis_v1_0_0.md` §2.1: "the release check runs the probes at every release, and a regression is raised as an obstacle". The analysis uses it to justify counting a gate check as "met" once its story is Done.
- Why it is false: no version of the release check runs probes. `release_check_v1_3_0.py` at 1dec3af has no probe step, and neither does 1.4.0. `05-lineage/probes/` does not exist. Only `measure_governance` read probes, and it now decides nothing.
- Effect: the 16 gate objectives (the X_ and A_ objectives, and Execution) lose the re-check that the withdrawn objectives had ("never by a file or a claim"). A gate that stops refusing a fault would still read as met.

**D3. False claims about the recorded facts.**
- What the reports and the docstring say: R1's verification report §2, and the release check's docstring, say each ArtifactEvidence carries "SHA-256 where the file exists".
- What the committed code does: since 5bacc66, it hashes validate facts only.
- Example: `Run4_changes_20261201T083221Z_e41` (path `05-lineage/box4_8_R1_verification_v1_0_0.md`, which exists) has no hash.
- A second false label: the release check's comment says "a path recorded with no hash was absent when recorded (a deletion)". So any hashless changes fact whose file is later removed is printed as a "recorded deletion", even when the file was present when recorded.
- Traceability: the change to R1's recorder went in under Work-Item Defect4_R2, and R1's report was not updated after it.

## 6. Observations

- **O1. The release check overrides the bridge on 18 box-1 reports.** For the 18 box-1 verification reports, the bridge says UNVERIFIED ("existence alone does not prove passing"). The release check accepts them by its own rule (disclosed in the R2 design §2). Their content is bound by nothing: the tampered D1 report passed. "The framework decides" (R2 report §1) is therefore too strong for these 18. A remedy would be to record a hash on each TestEvidence the box tool writes.
- **O2. AC4_R2 is stale.** It cites `box4_8_R2_verification_v1_0_0.md`, which is removed from the tree. The resolver accepts it as a superseded version, but that version predates the revision. The criterion text still carves out stages "which defect R3 repairs", and R3 is withdrawn. It was not regroomed after IP-R15.
- **O3. Scope and goals are left on retracted outputs.** Scope4 is still `producedByStage Out4_Scope3`, and the 28 goals are still `producedByStage Out4_Goal2`, both retracted. The rebuilt Out4_Scope4 and Out4_Goal3 produce nothing. The framework's own fourth revision of Lineage 29 re-produced its scope and goals under the new outputs. The rules, as written for items, hold.
- **O4. Tooling in a stage commit.** The Objective-stage commit 7b4d395 also changes the release check by 69 lines. Each stage still has its own commit.
- **O5. Commits are named in words.** `revisedAtCommit` and the four new `closedAtCommit` values are words, not hashes. This is the same convention the order check already reports as WITNESS_BROKEN (story D7).
- **O6. Two rationales were not carried over.** The rebuilt objectives drop the withdrawn ones' rationale on the four moments of use (ruling IP-R6), and the "never by a file or a claim" condition. Goal, metric, target and direction are kept.
- **O7. The Mission objective is not the sum of its children.** Obj4v2_Mission is typed Derived from its four children, but its query counts deliverables directly. Today both give 15 by coincidence. With R1 Done the query reads 14 while the children sum to 15: D12 weighs 2 in Execution, and Del4_R1 sits under no child. `metricMovableBy` on Obj4v2_Mission omits Defect4_R1, though R1 moves it.
- **O8. Planting coverage is partial.** R1's report planted facts for 10 of the 28 objectives. The one X_-template case (X_Rules) did not move, so the template's movement was not shown there. My Story4_D16 plant shows it (X_Done 1 to 0).
- **O9. The report's counts do not reproduce.** R2's report §1 says it ran "at that commit". At 5bacc66 the counts are 1141 / 70 / 8, not 1144 / 69 / 6. The verdict lines are the same.
- **O10. Two achievement statuses on the withdrawn objectives.** Each withdrawn objective carries both `Ach_Pending` and `Ach_Withdrawn`. The property is not functional and no shape fires, but a reader sees two outcomes.
- **O11. The design's queries differ from the stored ones.** The queries in `box4_8_R1_design_v1_0_0.md` lack the Cancelled filter that the stored queries have. The objectives cite the design as their source.
- **O12. R3's criterion names a file never made.** AC4_R3 names `box4_8_R3_verification_v1_0_0.md`. The framework's criterion resolver reports 1 unresolved (VERDICT FAIL without --strict).
- **O13. A validator advisory (G136) on the plans.** Plan_4_8_Defect4_R1 and Plan_4_8_Defect4_R2 are dated 2 s after the box start. This comes from the box tool's own sequence.

## Verdict

**NOT CLOSEABLE.**

Both acceptance criteria hold on what they literally require, and the stage revision follows the framework's rules. But false claims stand in the box's artifacts and register:
- D1: R2's pursued objective.
- D2: the probe re-check that does not exist.
- D3: the hashes and "recorded deletions".

Under IP-R13 these must be corrected before the close. The observations go to the retrospective.
