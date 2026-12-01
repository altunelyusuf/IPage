# Box 8 of Lineage 4: fifth independent review

Started: 2026-12-01T10:15:13Z (UTC). Reviewer: Claude Opus 5.5 (claude-opus-5-5). I did not build this box and did not write any of the first four reviews.

I read branch lineage4-work at 48261c1, which holds the frozen brief v1.4.0. The files were register v0.75.0 (sha256 37a1a9a5…ac9321), archive v1.2.0 (sha256 43a0c583…b070) and the vendored framework 5.5.42. I made every run on a clean clone of HEAD at /tmp/rv5/c. Planted copies are in /tmp/rv5/p_del, p_tam, p_rec, pl and sib; their outputs are in /tmp/rv5/rc_*.txt.

## 1. The defect and observations of the fourth review

**The release check on a clean clone of HEAD** (`ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_4_0.py --write-manifest`, 1 min 59 s):
- **FAIL lines: none.** All 15 checks pass, and the result is `RELEASE CHECK: PASS`.
- The evidence line reads 1134 verified, 18 reports, 74 recorded deletions and 11 facts of earlier runs moved on since. These are the numbers that R2 report 1.4.0 §4 prints.
- The manifest holds 409 files.

**Planted faults on the one saved validator output** (`05-lineage/release_facts/validate_20261201T081855Z.txt`, which the 35 hashed facts `Run4_validate_20261201T081855Z_e1…e35` name):

| Copy | Fault | Result |
|---|---|---|
| p_del | Removed the file | **FAIL**: `UNVERIF. Run4_validate_20261201T081855Z_e14: artifact not found …`, then `RELEASE CHECK: FAIL` |
| p_tam | Appended one line | **FAIL**: `hash mismatch: recorded 8543076b3bce26dd, actual d4e55856ed129ff6`, then `RELEASE CHECK: FAIL` |

### N5. Two false descriptions of how the release check treats facts of earlier runs. **Repaired.**

1. **The release check's docstring** (v1.4.0 paragraph) now says that a validator fact of whatever run fails when its saved output is missing or changed, that a changed path of an earlier run is history whatever its hash says, and that any other missing spec or artifact or mismatched hash fails.
   - This matches the code (lines 206–220) on what passes and what fails.
   - The code comment at lines 195–198 says the same.
   - One wording about how the passing facts are counted is still imperfect. See Q-6.
2. **R2 report 1.4.0, "Built" paragraph**, now gives the same rule and no longer says that the latest run decides for validator facts. It agrees with the report's opening paragraph and with the code.

### Q-2. AC4_R2 named three report versions with nothing to say which one counts. **Repaired.**

The register appends to `pcl:AC4_R2` a link to `box4_8_R2_verification_v1_4_0.md` and a correction comment: "of the reports this criterion names, the one that counts is the latest … the earlier versions are in git history only."

### Q-4. The newest saved validator outputs were protected by nothing. **Repaired.**

- **Recorder.** `record_facts()` now writes the validator's output only `if viol or unclean` (line 104).
  - I tested this on copy p_rec with `--record-facts --write-manifest`. The run recorded "0 violation(s) …; 0 live lineage(s) not holding clean" and saved no new file. `release_facts/` still holds only `validate_20261201T081855Z.txt`, and the check passed.
- **Tree.** The two unprotected outputs, `validate_20261201T082304Z.txt` and `validate_20261201T083221Z.txt`, have left the tree. The one output left is named by 35 hashed validator facts, and removing or changing it fails the check (p_del, p_tam above).
- **Remaining wording problem.** R2 report 1.4.0 describes this repair falsely. See N6.

## 2. The repairs

### R1: objectives measured by stored SPARQL queries (pcl:AC4_R1). **PASS**

- **28 live objectives.** All 28 `Obj4v2_*` objectives have a stored SPARQL query.
- **All 28 read with the runner.** I ran `backlog_run_measures_v1_1_0.py REGISTER --archive ARCHIVE --objective …` once for each objective. (`--all` refuses because a Lineage 3 objective, Obj3_A10, stores a python3 command. That objective is outside this box.) The readings are:
  - A_Artifacts 2, A_Phases 3, A_Planning 4, Execution 14, Mission 15, X_Monitor 2, Roadmap 1;
  - 1 for each of X_Deploy, X_Done, X_Order, X_Packages, X_Review, X_Rules, X_Sprints, X_Tasks, X_TimeBox and X_Trace;
  - 0 for Branches, Conf, Contained, Handovers, the four H_ objectives, Lifecycle, Outside and Product.

  These are the same numbers the fourth review gives.
- **Planted facts move the readings** (copy pl). I appended a later validate run with one fact and set Story4_D16 to Done. Conf moved 0 → 1, X_Done 1 → 0 and Mission 15 → 14, as their metrics define.
- **No committed record edited.** The register's only change since the fourth review's brief is two appended lines in 1c14db2.

### R2: the release check runs the framework's own checks (pcl:AC4_R2). **PASS**

| Part of the criterion | Result |
|---|---|
| Stages are audited by the framework's verifier and evidence by its bridge. IPage's own audits decide nothing. | Holds. `evidence_audit` and `digest_audit` are not called. The bridge, the pipeline verifier and the archived digest check come from `packages/backlog-roadmap-framework-v5_5_42/`. |
| One live version of every versioned file | Holds at HEAD. It will fail once this file is added (Q-7). |
| Every check passes | Holds at HEAD: PASS, no FAIL lines. |
| Planted fault: a verified evidence file removed | Caught (p_del). A tampered file is also caught (p_tam). |
| Planted fault: tampered stage digest | Not re-planted. I re-ran the verifier at HEAD instead (all five digests reproduce). The fourth review's p_dig run, and the earlier ones, caught this fault, and this box did not change that code path since. |

### The Definition of Done pcl:DoD4 for R1 and R2

I ran DoD4_1 to DoD4_7, which are ASK queries, with rdflib. I ran them at HEAD, then with R1 and R2 set to Done, then with evidence and a verifier added as the close would add them. Finally I set the builder as verifier, to check that DoD4_3 fires.

| Criterion | At HEAD | R1 and R2 Done | Done, with evidence and verifier |
|---|---|---|---|
| 1 evidence exists | holds | fires (owed at the close) | holds |
| 2 names its verifier | holds | fires (owed at the close) | holds |
| 3 verifier is not the builder | holds | holds | holds. It fires when I plant `Run_4_8_Builder` as verifier. |
| 4 groomed before the box opened | holds | holds | holds. Refine4_R1_1 and Refine4_R2_1 are dated 06:46:29Z, before the box start at 07:28:29Z. |
| 5 verification and validation tasks | holds | holds | holds |
| 6 criterion names its artifact | holds | holds | holds |
| 7 not measured by IPage's script | holds | holds | holds |
| 8 validator, no violation | `backlog_validate_v1_22_0.py`: 0 Violation, 201 Warning, CONFORMANT. `--validate-lineage Lineage04`: 0 Violation, 146 Warning, holds clean. | | |
| 9 release check passes | PASS on the clean clone of HEAD. | | |

The verifier `backlog_pipeline_verify_v1_15_0.py REGISTER ARCHIVE --lineage Lineage04` reproduces 5 of 5 stage digests:
- Mission caf1e639…, Scope 95c45412…, Goal a93ca7bd…, Objective 25fefa94…, Backlog 211bb5f0…;
- VERDICT PASS.

## 3. The readings

| Objective | Reading (framework's runner) | My own check |
|---|---|---|
| pcl:Obj4v2_Mission | 15 | Agrees. I counted with rdflib, Stories only, as the query does. Of Scope4's 20 deliverables, D1 to D5 are met. The 15 unmet are D6 to D19, whose stories are open, and Del4_R1, whose only story R1 is InProgress. |
| pcl:Obj4v2_X_Rules | 1 | Agrees. Del4_D10 is served by Story4_D10 (Proposed), Defect4_R2 (InProgress) and Defect4_R3 (Cancelled, so not counted). |
| pcl:Obj4v2_X_Done | 1 | Agrees. Del4_D16's only story, Story4_D16, is Proposed. |

The runner took each reading on register sha256 37a1a9a55906cbc6804108efdf25f84b99ccfd3e05c41322f2253e0746ac9321 and archive sha256 43a0c5839714c80a9e4fe31ee83840e4703bde2c3b0ae5d9c10f866fafedb070, as it prints.

## 4. New defects and observations

### Defects

**N6. R2 report 1.4.0 §4 says the two removed validator outputs were named by no fact. Three recorded facts named them, and one was hashed and verified.**

- **The text.** "The fourth review showed it, removing an output that no fact named", and "The two outputs … (validate_20261201T082304Z.txt, validate_20261201T083221Z.txt) named no fact, and they leave the tree. The changes run that listed them sees them as recorded deletions."
- **The register.** It holds three facts that name those files:
  - `Run4_changes_20261201T082304Z_e48` names `validate_20261201T082304Z.txt` with SHA-256 22cc22b4…a057. The file at c6842ca has exactly this hash (`git show c6842ca:… | sha256sum`), so the bridge VERIFIED it. The fourth review said the same.
  - `Run4_changes_20261201T083221Z_e49` and `_e50` name both files, without a hash.
- **Wrong count.** "The changes run that listed them" is in fact two runs, and they are not both counted as recorded deletions:
  - e48 now counts as a fact of an earlier run moved on. That is why the history count went from 10 to 11.
  - e49 and e50 count as recorded deletions.
- **Why it matters.** The sentence hides the very point of the fourth review's reservation: a hashed and verified fact named the file, and the check still passed when the file was removed.
- **Remedy.** Say "no validator fact", and say that the hashed changed-path fact e48 of the 08:23 run now counts as history.

**N7. The release check's own description still says the framework is read from a sibling clone. Since this box it is not.**

- **The text.** Lines 18–19 of `03-tooling/release_check_v1_4_0.py` say: "The backlog framework is read from BRSF_ROOT or a sibling clone (backlog-roadmap-framework, or ontologies/backlog-roadmap-framework)".
- **The code.** Commit f7fd915 (box 8, R2) changed `brsf()` to read BRSF_ROOT or the vendored `packages/backlog-roadmap-framework-v*` only. The sibling-clone lookup was removed. The v1.4.0 paragraph of the same docstring states the new rule, so the file contradicts itself.
- **Evidence** (copy sib). I moved the vendored framework to a sibling directory, `/tmp/rv5/sib/backlog-roadmap-framework`, and ran the check. It printed `FAIL the register conforms (backlog framework found) -- no backlog-roadmap-framework clone; set BRSF_ROOT` and `FAIL the framework's evidence and digest checks ran -- no vendored framework and no BRSF_ROOT`, then `RELEASE CHECK: FAIL`.
- **Remedy.** Rewrite the sentence to the vendored rule. Optionally, also fix the FAIL message "no backlog-roadmap-framework clone", which names the old rule.

### Observations (to the retrospective)

- **Q-6. The evidence line's "recorded deletions" are mostly facts of earlier runs.**
  - The docstring and R2 report 1.4.0 say that a missing changed path of the latest run is a recorded deletion, and that a changed path of an earlier run is history.
  - In the code, line 218 comes before line 219, so any unhashed fact that is not found counts as a deletion, whatever run recorded it.
  - Of the 74 recorded deletions at HEAD, 66 belong to earlier runs: 3 + 3 changes facts of 08:18 and 08:23, and 22 + 19 outside facts of 08:18 and 08:23. Only 8 + 19 belong to the latest run (08:32 changes and outside). My count is in `/tmp/rv5/del.py`.
  - The "11 facts of earlier runs moved on" are only the hashed ones.
  - Pass and fail are not affected. Only the labels of the counts are.
- **Q-7. This file collides with review v1.3.0, as Q-3 and P-1 predicted for earlier reviews.** With `box4_8_review_v1_4_0.md` added, the stem `box4_8_review` has two live versions, and the "one live version" check will FAIL until v1.3.0 leaves the tree.
- **Q-8. The design of R1 no longer describes the recorder.** `box4_8_R1_design_v1_0_0.md` line 183 says the validate run always saves its output and links it by `backlog:hasEvidence`. The recorder links facts by `prov:wasGeneratedBy` and now saves output only when there are findings. The R1 report 1.1.0 already notes that the recorder changed after 1.0.0. The design could say it was superseded.
- **Q-9. The release check's numbered list is stale.** Item 4 ("Lineage 3's register conforms … and the lineage holds clean") predates this box. The code validates the whole register and every lineage with stage outputs (Lineage02, 03 and 04), as the v1.2.0 note says. The list is incomplete rather than false.
- **Q-5 of the fourth review still stands.** AC4_D10 and AC4_D16 still end with "measure_governance reads … as 0". The observations of the earlier reviews (O-A to O-H, P-2, P-3, Q-1) still apply. I did not repeat them.

## Verdict

**NOT CLOSEABLE.**

- **N5** is repaired. So are Q-2 and Q-4: the recorder saves output only when facts name it, and the one saved output fails the check when it is removed or changed.
- AC4_R1 and AC4_R2 hold on my own runs.
- DoD4 holds, or is owed only at the close (evidence and an independent verifier).
- The readings are Mission 15, X_Rules 1 and X_Done 1, and they agree with my own count.

Under IP-R13, two false claims still stand in the box's artifacts:
- **N6:** R2 report 1.4.0 §4 says the removed outputs were named by no fact.
- **N7:** the release check's description says the framework is read from a sibling clone.

Each needs a one-sentence correction. Neither needs a change to what the check does.
