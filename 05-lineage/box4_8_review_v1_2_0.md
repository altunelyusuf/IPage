# Box 8 of Lineage 4: third independent review

Started: 2026-12-01T09:27:10Z (UTC). Reviewer: Claude Opus 5.5 (claude-opus-5-5). This session did not build the box and did not write the first or second review.
I read branch lineage4-work at a172b3d (the frozen brief v1.2.0), with register v0.75.0, archive v1.2.0 and the vendored framework 5.5.42. Every run was made on a clean clone of HEAD at /tmp/rv3/c. Planted copies are in /tmp/rv3/p_* and my scripts are in /tmp/rv3/s.

## 1. The defects of the second review

### N1. The release check failed on one live version. **Repaired.**

I ran `ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_4_0.py --write-manifest` on a clean clone of a172b3d.
- **FAIL lines: none.** All 15 checks pass, and the result is `RELEASE CHECK: PASS`.
- The one-live-version line passes. In 05-lineage only brief v1.2.0 and review v1.1.0 are left of the box's briefs and reviews, because commits e564417 and a172b3d removed the older ones.
- The evidence line reads 1137 verified, 18 reports, 72 recorded deletions and 10 earlier facts. The manifest holds 411 files.

The same collision will come back with this file (see observation P-1).

### N2. False links on R3 and IA_3. **Repaired for the two statements named. The same false claim still stands on three neighbouring records (new defect N4).**

Commit e564417 appends two corrections:
- `pcl:Defect4_R3 rdfs:comment` says the links to X_Done are wrong.
- `pcl:IA_3 rdfs:comment` says the statement about X_Done is wrong.

I checked the facts these corrections give, and they are true:
- R3 `satisfiesDeliverable Del4_D10`.
- The stored query of Obj4v2_X_Done counts only Del4_D16.
- Obj4_X_Done's label names D16 only.

The repair uses the same append-only form that the second review accepted for R2. The wrong triples stay in the data, so the second review's O-A applies to these two as well. The correction does not reach the change request that IA_3 analyses, or the change request and impact assessment that admitted R2 (see N4).

## 2. The repairs

### R1: objectives measured by stored SPARQL queries (pcl:AC4_R1). **PASS**

- **The runner.** I ran `backlog_run_measures_v1_1_0.py REGISTER --archive ARCHIVE --objective …` one at a time on all 28 live objectives (`Obj4v2_*`). Every objective was read from its stored query, and no live query names a script. The readings are: A_Artifacts 2, A_Phases 3, A_Planning 4, Execution 14, Mission 15, Roadmap 1, X_Monitor 2, and 1 for each of X_Deploy, X_Done, X_Order, X_Packages, X_Review, X_Rules, X_Sprints, X_Tasks, X_TimeBox and X_Trace. The remaining 10 read 0: Branches, Conf, Contained, Handovers, the four H_ objectives, Lifecycle, Outside and Product. These are the same numbers the second review and R1 report 1.1.0 give.
- **`--all` cannot be used on this register.** It is refused because the stored query of Obj3_A10 is a shell command. That is an objective of Lineage 3, outside this box (see observation P-3).
- **No committed record edited.** e564417 changed the register only by two appended lines.
- **Facts held in files.** These are recorded with a hash and checked by the bridge, as R1's criterion asks. The release check does not act on the bridge's finding for facts of earlier runs; that falls under R2 (see N3).

### R2: the release check runs the framework's own checks (pcl:AC4_R2). **FAIL**

What I checked:

| Part of the criterion | Result |
|---|---|
| Stages audited with the framework's verifier, and evidence with the framework's bridge; IPage's own audits decide nothing | Holds. Neither evidence_audit nor digest_audit is called. |
| Every versioned file has one live version | Holds at HEAD. |
| Every check passes | Holds at HEAD: PASS, with no FAIL lines. |
| Planted fault: a tampered stage digest | **Caught.** I tampered with Stage_Scope's digest on line 6070 (copy p_dig). The run printed `FAIL every closed stage of Lineage04 … not reproducing: Stage_Scope` and `RELEASE CHECK: FAIL`. |
| Planted fault: a verified evidence file removed | **Not caught** (copy p_del). I removed `05-lineage/release_facts/validate_20261201T081855Z.txt`. At HEAD the bridge VERIFIES its hashed facts: the 35 facts of the 08:18 validate run, plus the hashed changed-path facts of the 08:18 and 08:23 runs. After the removal the result was `RELEASE CHECK: PASS`. The evidence line moved from 1137 verified / 72 deletions / 10 earlier facts to 1099 / 73 / 47. |
| The same file altered instead of removed | **Not caught** (copy p_tam). I appended one line to the file. The result was `RELEASE CHECK: PASS`, with 1100 verified and 47 earlier facts. |

The criterion does not hold (defect N3). Report 1.2.0 §3 planted its fault on a box-1 report, which the release check does catch. The class of evidence that R1 introduced into this box, the hashed facts of earlier recorder runs, can be removed or changed without the check failing.

### The Definition of Done pcl:DoD4 for R1 and R2

DoD4_1 to DoD4_7 are ASK queries. I ran them with rdflib (`/tmp/rv3/s/dod.py`) at HEAD, then on a copy with R1 and R2 set to Done, then on that copy with evidence and a verifier added as the close would add them.

| Criterion | At HEAD | R1 and R2 Done | Done, with evidence and verifier |
|---|---|---|---|
| 1 evidence exists | holds | fires (owed at close) | holds |
| 2 names its verifier | holds | fires (owed at close) | holds |
| 3 verifier is not builder | holds | holds | holds. The builder is Run4_Builder0 / Run_4_8_Builder; the verifier written at close must be neither. |
| 4 groomed before box opened | holds | holds | holds |
| 5 verification and validation tasks | holds | holds | holds |
| 6 criterion names its artifact | holds | holds | holds |
| 7 not measured by IPage's script | holds | holds | holds |
| 8 validator, no violation | `backlog_validate_v1_22_0.py`: 0 Violation, 201 Warning, CONFORMANT. `--validate-lineage Lineage04`: holds clean (0 Violation, 146 Warning). | | |
| 9 release check passes | PASS at HEAD | | |

The verifier `backlog_pipeline_verify_v1_15_0.py REGISTER ARCHIVE --lineage Lineage04` reproduces 5 of 5 stage digests (Mission caf1e639…, Scope 95c45412…, Goal a93ca7bd…, Objective 25fefa94…, Backlog 211bb5f0…), with VERDICT PASS.

DoD4 as written holds, or is owed only at the close. R2 cannot be Done, though, because its acceptance criterion fails (N3). The DoD comment requires "its acceptance criterion holds on the release that carries it".

## 3. The readings

| Objective | Number (framework's runner) | My own check |
|---|---|---|
| pcl:Obj4v2_Mission | 15 | Agrees. I counted without the stored query (`/tmp/rv3/s/st.py`). Of the 20 deliverables of Scope4, 15 are not met: D6 to D19 have open stories, and Del4_R1's only story, R1, is InProgress. D1 to D5 are met. |
| pcl:Obj4v2_X_Rules | 1 | Agrees. Del4_D10 is served by Story4_D10 (Proposed), Defect4_R2 (InProgress) and Defect4_R3 (Cancelled, so not counted). |
| pcl:Obj4v2_X_Done | 1 | Agrees. Del4_D16's only story, Story4_D16, is Proposed. |

Each reading was taken on register sha256 5d39ab23…2676 and archive sha256 43a0c583…b070, as the runner prints.

## 4. New defects and observations

### Defects

**N3. A verified evidence file can be removed or altered and the release check still passes. AC4_R2 does not hold, and the release check's description of itself is false.**
- **Evidence.** See the plants p_del and p_tam in §2. In both, the release check passes after a file whose facts the bridge VERIFIES at HEAD is removed or changed.
- **Cause.** `release_check_v1_4_0.py` lines 206–214 sort each bridge row that is not VERIFIED. If it is a fact of a ControlRun that is not the latest run of its activity, it is counted as "history" and never as bad. A missing file and a hash mismatch are treated alike.
- **Criterion broken.** AC4_R2 requires "a planted fault (… a verified evidence file removed) makes it fail". For every fact recorded by an earlier run, that does not happen.
- **False claim.** The docstring (v1.4.0 paragraph) says "a missing spec or artifact, or a hash that does not match, fails". For the facts of earlier runs this is false. The comment at line 194 ("A fact of an earlier run is history") contradicts it.
- **The latest run is not protected either.** As R2 report §4 already states, the latest validate run (08:32) records no fact, so its saved output is protected only by the manifest. `--write-manifest` rewrites the manifest before checking. In practice, none of the three saved validator outputs is protected by the release check.
- **Possible remedies.** Keep "history" for the reading only: a fact of an earlier run that is still hashed must still verify. Or record the decision to drop earlier facts as a framework record and change the criterion and the docstring through change management.

**N4. The false objective link that N2 corrected for R3/IA_3 and that D1 corrected for R2 still stands on three neighbouring records, uncorrected.**

| Record | Line | Statement | Why it is false |
|---|---|---|---|
| `pcl:CR_2` | 5554 | `backlog:supportsObjective pcl:Obj4_X_Done` | CR_2 admits R2. Its own rationale says the work "is the release gate deliverable D10", and its 2026-12-01 comment (line 5643) says "R2 serves it [D10]". X_Done counts D16 only. The record now contradicts itself. |
| `pcl:IA_2` | 5555 | `hasImpactStatement "… serves objective Obj4_X_Done …"` | The same false claim as IA_3, for the change that admitted R2. |
| `pcl:CR_3` | 5739 | `backlog:supportsObjective pcl:Obj4_X_Done` | This is the change request that IA_3 analyses. Its rationale says "It serves the release gate deliverable D10". The IA_3 correction covers the impact statement only. |

These records were appended at the replanning (06:52 and 07:07), before the box opened. So were IA_3 and R2's first link, which the earlier reviews treated as in scope. They are change records of this box's own items. No reading depends on them, but IP-R13 leaves no room for a false claim left standing. Remedy: append corrections in the form of e564417.

### Observations (to the retrospective)

- **P-1. This review file collides with the one before it.** On a copy of HEAD with `box4_8_review_v1_2_0.md` added (copy p_rev), the release check prints `FAIL one live version of every versioned file -- 05-lineage: box4_8_review_v1_1_0.md, box4_8_review_v1_2_0.md`. The builder must again remove v1.1.0 from the tree before the release, as e564417 did for v1.0.0. A brief that names the next review's file in the same versioned stem guarantees this at every review round.
- **P-2. The corrections reach only the records a reviewer names.** D1 was raised on R2, R3 and IA_3. The first repair took R2, and the second took R3 and IA_3. Neither looked for the same link on the sibling change records (N4). A query run once, for example every `supportsObjective` or `pursuesObjective` of Lineage 4 checked against the deliverables its objective's query counts, would have found all of them in one step.
- **P-3. The runner's `--all` is refused on this register.** The cause is the archived Lineage 3 objective Obj3_A10, whose stored "query" is a shell command. Every Lineage 4 objective must be read one by one. Outside this box.
- The second review's observations O-A to O-H, and those it carried from the first review, still apply. I did not repeat them.

## Verdict

**NOT CLOSEABLE.**

Under IP-R13 a box is closeable when every story's criterion holds and no false claim stands. N1 is repaired, and N2 is repaired for the two statements it named. Two things stop the close:
- **N3:** AC4_R2 does not hold. Removing or altering a verified evidence file of an earlier recorder run leaves the release check passing, and the release check's docstring claims otherwise.
- **N4:** the false `supportsObjective Obj4_X_Done` and "serves objective Obj4_X_Done" claims on CR_2, IA_2 and CR_3 stand uncorrected.

AC4_R1 holds. DoD4 holds or is owed only at the close. The three readings, Mission 15, X_Rules 1 and X_Done 1, agree with my own count.
