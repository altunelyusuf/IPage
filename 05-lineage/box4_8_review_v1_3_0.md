# Box 8 of Lineage 4: fourth independent review

Started: 2026-12-01T09:47:36Z (UTC). Reviewer: Claude Opus 5.5 (claude-opus-5-5). I did not build this box and did not write any of the first three reviews.

I read branch lineage4-work at edb9b02, which holds the frozen brief v1.3.0. The files were register v0.75.0 (sha256 3267ab0e…e295), archive v1.2.0 (sha256 43a0c583…b070) and the vendored framework 5.5.42. I made every run on a clean clone of HEAD at /tmp/rv4/c. Planted copies are in /tmp/rv4/p_* and /tmp/rv4/pl, and my scripts are in /tmp/rv4/s.

The brief's "WHAT TO WRITE" section asks for "N1 and N2". Its "WHAT TO JUDGE" section names the third review's defects, N3 and N4. I treat "N1 and N2" as left over from the earlier brief, so §1 covers N3 and N4 (see observation Q-1).

## 1. The defects of the third review

### N3. A verified evidence file could be removed or changed and the release check still passed. **Repaired in the check. The false claim that N3 also named is not repaired (see N5).**

Commit c6842ca changed `release_check_v1_4_0.py`. A fact recorded by a validator run must now always verify, whichever run recorded it. Only a changed path of an earlier changes or outside run is still counted as "history".

I planted faults in copies of HEAD and ran `--write-manifest`:

| Copy | Fault | Result |
|---|---|---|
| p_del | Removed `05-lineage/release_facts/validate_20261201T081855Z.txt`, which the 35 hashed facts `Run4_validate_20261201T081855Z_e1…e35` name | **FAIL**: `UNVERIF. Run4_validate_20261201T081855Z_e6: artifact not found …`, then `RELEASE CHECK: FAIL` |
| p_tam | Appended one line to the same file | **FAIL**: `hash mismatch: recorded 8543076b3bce26dd, actual 06f7e58e4103e527`, then `RELEASE CHECK: FAIL` |
| p_rep | Removed the box-1 report `box4_1_D2_verification_v1_0_0.md` | **FAIL**: `UNVERIF. Ev_4_Story4_D2: spec not found …` |
| p_dig | Tampered Stage_Mission's recorded digest (caf1e639… set to 0000…) | **FAIL**: `not reproducing: Stage_Mission` |

The case that N3 named is now caught.

The rest of N3 is not repaired. The docstring still says, without any limit, "a missing spec or artifact, or a hash that does not match, fails". That is still false for 745 hashed facts of earlier runs: the 367 + 368 hashed changed-path facts of the 08:18 and 08:23 changes runs, and the 10 hashed facts of the 08:18 outside run. These facts include saved validator outputs. See N5.

**The release check on a clean clone of HEAD** (`ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_4_0.py --write-manifest`, 1 min 47 s):
- **FAIL lines: none.** All 15 checks pass, and the result is `RELEASE CHECK: PASS`.
- The evidence line reads 1137 verified, 18 reports, 72 recorded deletions and 10 facts of earlier runs moved on since.
- The manifest holds 411 files.

### N4. Three records still linked R2 and R3 to the wrong objective, X_Done. **Repaired, and no other false link was found.**

Commit c6842ca appended corrections to `pcl:CR_2`, `pcl:IA_2` and `pcl:CR_3`. Each says that the X_Done link or statement is wrong and that D10, which X_Rules counts, is the right deliverable. I checked these facts and they are true:
- `Defect4_R2` and `Defect4_R3` each `satisfiesDeliverable Del4_D10`.
- The stored query of Obj4v2_X_Done counts only `Del4_D16`, and Obj4_X_Done's label names D16 only.

**The whole register, checked by one query** (`/tmp/rv4/s/links.py`). I collected every Lineage 4 record that links to an objective:
- 153 `pursuesObjective`, 3 `supportsObjective`, 46 `roadmapRealises`, 12 `dcterms:subject` (control runs), and the structural links `observationFor`, `wasDerivedFrom` and `wasRevisionOf`;
- every literal that names an objective (`Obj4…`, `X_Done`, `X_Rules`, and "objective").

For each link from an item, I compared the deliverables the item serves, through its parents and children, with the deliverables the objective counts. For the withdrawn Obj4_ objectives, that is the deliverables their labels name. For the Obj4v2_ objectives, it is the deliverables their stored queries name.

- Only seven links did not match. All seven now carry a correction:
  - R2 → Obj4_X_Done and R2 → Obj4v2_X_Done (D1's correction on R2)
  - R3 → Obj4_X_Done and R3 → Obj4v2_X_Done (N2's correction on R3)
  - CR_2 → Obj4_X_Done and CR_3 → Obj4_X_Done (N4's corrections)
  - Epic4_Execution → Obj4v2_Execution. This one is not false: the epic's child stories carry D7 to D19, which Execution counts.
- `Roadmap4 roadmapRealises` lists all 28 objectives, which is right for a roadmap.
- CR_1 and IA_1 name Obj4_Mission, and the item they admitted, R1, serves Del4_R1, which is in Scope4. That is right.
- The 12 control-run subjects match their activities: validate → Conf, changes → Contained/Product, outside → Outside.
- The only statements in text that name X_Done wrongly are IA_2 and IA_3, and both are corrected.
- The `metricMovableBy` links of the Obj4v2_ objectives contain no false link. Obj4v2_X_Rules now names Defect4_R2.

## 2. The repairs

### R1: objectives measured by stored SPARQL queries (pcl:AC4_R1). **PASS**

- **28 live objectives.** All 28 live objectives of Lineage 4 (`Obj4v2_*`, none Withdrawn) have a stored query that is SPARQL, and none names a script.
- **All 28 read with the runner.** I ran `backlog_run_measures_v1_1_0.py REGISTER --archive ARCHIVE --objective …` on all 28. The readings are:
  - A_Artifacts 2, A_Phases 3, A_Planning 4, Execution 14, Mission 15, X_Monitor 2, Roadmap 1;
  - 1 for each of X_Deploy, X_Done, X_Order, X_Packages, X_Review, X_Rules, X_Sprints, X_Tasks, X_TimeBox and X_Trace;
  - 0 for Branches, Conf, Contained, Handovers, the four H_ objectives, Lifecycle, Outside and Product.

  These are the same numbers the third review and R1 report 1.1.0 give.
- **Planted facts move the readings** (copy /tmp/rv4/pl). I appended a later validate run with one fact and set Story4_D16 to Done. Conf moved 0 → 1, X_Done 1 → 0 and Mission 15 → 14, as their metrics define.
- **No committed record edited.** The commits since the third review only append lines to the register (c6842ca: 3 lines, aa37a9e: 1 line).

### R2: the release check runs the framework's own checks (pcl:AC4_R2). **PASS, with the reservation stated in N5**

| Part of the criterion | Result |
|---|---|
| Stages are audited by the framework's verifier and evidence by its bridge. IPage's own audits decide nothing. | Holds. Neither evidence_audit nor digest_audit is called. |
| One live version of every versioned file | Holds at HEAD. |
| Every check passes | Holds at HEAD: PASS, no FAIL lines. |
| Planted fault: tampered stage digest | Caught (p_dig). |
| Planted fault: verified evidence file removed | Caught for a box-1 report (p_rep) and for the saved validator output that validator facts name (p_del, p_tam). |

**Reservation.** In the copies p_d23 and p_t23, I removed or altered `release_facts/validate_20261201T082304Z.txt`. At HEAD the bridge VERIFIES this file through the hashed fact `Run4_changes_20261201T082304Z_e48`. Both runs printed `RELEASE CHECK: PASS`, counting the fact as history (11 instead of 10).
- I do not count this against the criterion. A changed-path hash is a snapshot of a file that later work may legitimately change, and 10 such snapshots have already moved on. Failing them would fail every release.
- The check's own description says otherwise, and that is the false claim in N5.

### The Definition of Done pcl:DoD4 for R1 and R2

I ran DoD4_1 to DoD4_7, which are ASK queries, with rdflib (`/tmp/rv4/s/dod.py`). I ran them at HEAD, then on a copy with R1 and R2 set to Done, then on that copy with evidence and a verifier added, as the close would add them.

| Criterion | At HEAD | R1 and R2 Done | Done, with evidence and verifier |
|---|---|---|---|
| 1 evidence exists | holds | fires (owed at the close) | holds |
| 2 names its verifier | holds | fires (owed at the close) | holds |
| 3 verifier is not the builder | holds | holds | holds. The builders are Run4_Builder0 and Run_4_8_Builder; the verifier written at the close must be neither. |
| 4 groomed before the box opened | holds | holds | holds |
| 5 verification and validation tasks | holds | holds | holds |
| 6 criterion names its artifact | holds | holds | holds |
| 7 not measured by IPage's script | holds | holds | holds |
| 8 validator, no violation | `backlog_validate_v1_22_0.py`: 0 Violation, 201 Warning, CONFORMANT. `--validate-lineage Lineage04`: 0 Violation, 146 Warning, holds clean. | | |
| 9 release check passes | PASS on the clean clone of HEAD. It will fail once this file is added, until review v1.2.0 leaves the tree (Q-3). | | |

The verifier `backlog_pipeline_verify_v1_15_0.py REGISTER ARCHIVE --lineage Lineage04` reproduces 5 of 5 stage digests:
- Mission caf1e639…, Scope 95c45412…, Goal a93ca7bd…, Objective 25fefa94…, Backlog 211bb5f0…;
- VERDICT PASS.

DoD4 holds, or is owed only at the close. Its comment says an item is Done when "its acceptance criterion holds … and every criterion here holds". Under IP-R13, though, a false claim must not stand at the close (N5).

## 3. The readings

| Objective | Reading (framework's runner) | My own check |
|---|---|---|
| pcl:Obj4v2_Mission | 15 | Agrees. I counted with rdflib, without the stored query. Of Scope4's 20 deliverables, 15 are unmet: D6 to D19 have open stories, and Del4_R1's only story, R1, is InProgress. D1 to D5 are met. |
| pcl:Obj4v2_X_Rules | 1 | Agrees. Del4_D10 is served by Story4_D10 (Proposed), Defect4_R2 (InProgress) and Defect4_R3 (Cancelled, so not counted). |
| pcl:Obj4v2_X_Done | 1 | Agrees. Del4_D16's only story, Story4_D16, is Proposed. |

The runner took each reading on register sha256 3267ab0e6526e15f51791f332a2d79c57100d6527a3751f15f2c9309ed43e295 and archive sha256 43a0c5839714c80a9e4fe31ee83840e4703bde2c3b0ae5d9c10f866fafedb070, as it prints.

## 4. New defects and observations

### Defects

**N5. Two false claims about how the release check treats facts of earlier runs still stand.**

1. **The docstring of `03-tooling/release_check_v1_4_0.py`** (v1.4.0 paragraph, lines 26–27) says: "Evidence: backlog_evidence_bridge on the live register; a missing spec or artifact, or a hash that does not match, fails".
   - The code (lines 205 and 216) counts a hashed fact of an earlier changes or outside run as history whether it is missing or mismatched. That applies to 745 hashed facts in the register.
   - Evidence: p_d23 and p_t23 in §2. A file the bridge VERIFIES at HEAD (`Run4_changes_20261201T082304Z_e48`) was removed in one copy and altered in the other, and both printed `RELEASE CHECK: PASS`.
   - The comment at line 194 states the real rule ("A changed path of an earlier run is history"), so the file contradicts itself.
   - N3 named this false claim. Commit c6842ca changed the code comment but not the docstring.
2. **Report `box4_8_R2_verification_v1_3_0.md`, "Built" paragraph**, says the release check learnt to check "a fact of an earlier run as history, the latest run deciding".
   - At c6842ca, the commit the report says it ran on, that is false for validator facts, which now always verify.
   - It contradicts the report's own opening paragraph ("fails on a validator fact that is missing or changed, whatever run recorded it").

**Remedy.** Qualify both statements: a hashed changed-path or outside fact of an earlier run is a snapshot that may move on, and a validator fact must always verify. If the Owner wants those snapshots protected, the criterion should say so through change management.

### Observations (to the retrospective)

- **Q-1. The frozen brief v1.3.0 asks for "N1 and N2".** Its "WHAT TO WRITE" section is still the wording of the brief before it, while its "WHAT TO JUDGE" section names N3 and N4. The brief's frozen hash keeps the slip. Briefs should be generated from the open defect list rather than edited by hand.
- **Q-2. AC4_R2 now names three report versions with nothing to say which one counts.**
  - Line 5411 names v1.0.0, line 8277 v1.2.0 and line 8284 v1.3.0.
  - The line-8284 append carries no correction comment. AC4_R1's appends each say which version they replace.
  - Report 1.2.0 concluded "the criterion holds", which the third review showed was not so, and the register still names it.
  - The report's own header says that 1.3.0 replaces the earlier versions. Remedy: add a correction comment like the one on AC4_R1.
- **Q-3. This file collides with review v1.2.0, as P-1 predicted.** On a copy of HEAD with `box4_8_review_v1_3_0.md` added (p_rev), the release check prints `FAIL one live version of every versioned file -- 05-lineage: box4_8_review_v1_2_0.md, box4_8_review_v1_3_0.md`. v1.2.0 must leave the tree before the release.
- **Q-4. The newest saved validator outputs are protected by nothing.** The 08:23 and 08:32 validate runs found no violation, so they record no validator fact.
  - Their saved outputs (`validate_20261201T082304Z.txt`, `validate_20261201T083221Z.txt`) are named only by changed-path facts: a hashed one of an earlier run, and an unhashed one of the latest run.
  - Removing `validate_20261201T083221Z.txt` (p_del2) gives `RELEASE CHECK: PASS`. The fact is counted as a "recorded deletion": 1136 verified, 73 deletions.
  - Report 1.3.0 §4 says such a tamper "was caught only by the manifest". That holds only when the manifest is written before the tamper. `--write-manifest`, which the brief and the release use, rewrites the manifest first and catches nothing.
  - The Obj4v2_Conf reading of 0 rests on the latest of these runs.
- **Q-5. Two acceptance criteria outside this box still name IPage's own script.** AC4_D10 and AC4_D16, the criteria of Story4_D10 and Story4_D16, end with "measure_governance reads X_Rules/X_Done as 0". DoD4_7 forbids a criterion measured by that script, so these must be re-groomed before those stories are planned.
- The observations of the earlier reviews (O-A to O-H, P-2, P-3) still apply. I did not repeat them.

## Verdict

**NOT CLOSEABLE.**

- **N3** is repaired in the check: a removed or altered validator output that recorded facts name now fails the release check.
- **N4** is repaired, and a register-wide query found no other false objective link.
- AC4_R1 and AC4_R2 hold.
- DoD4 holds, or is owed only at the close.
- The readings are Mission 15, X_Rules 1 and X_Done 1, and they agree with my own count.

Under IP-R13, one thing still stops the close:
- **N5:** the release check's docstring and R2 report 1.3.0 both state rules about earlier-run facts that the code does not follow. This is the false-claim part of N3, which was left unrepaired.
