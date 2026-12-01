# Box 8 of Lineage 4: tenth independent review

Started: 2026-12-01T12:23:51Z (UTC). Reviewer: Claude Opus 5.5 (claude-opus-5-5). I did not build this box, and I wrote none of the first nine reviews.

I read branch lineage4-work at 7d36f3d, which holds the frozen brief v1.9.0. The repair under review is 4bbb3d8 (`git diff cac5fa0..HEAD`). The files I read were:
- register v0.75.0, sha256 dfe11cc4068c79866e50aecbc092509d88839f75bf7a55456089e5da84fcb193. It changed from the ninth review's 18d81692… only by the one statement that 4bbb3d8 appended (AC4_R1 `satisfiedByArtifact` R1 report 1.5.0, with its comment). The diff has + lines only.
- archive v1.2.0, sha256 43a0c5839714c80a9e4fe31ee83840e4703bde2c3b0ae5d9c10f866fafedb070 (unchanged).
- the vendored framework 5.5.42.

I made every run on clean clones under /tmp/rv10:
- `c` is HEAD.
- `pA` holds a tampered stage digest, and `pB` has a verified evidence file removed.
- `pl/` holds the register as it stood at 2c78dcb and planted copies of it.

The outputs are in /tmp/rv10/*.txt.

## 1. The defect of the ninth review

**The release check on a clean clone of HEAD.** I ran `ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_4_0.py --write-manifest` (/tmp/rv10/rc_head.txt).
- **FAIL lines: none.** All 15 checks pass, and the result is `RELEASE CHECK: PASS` (exit 0).
- The evidence line reads: 1128 verified, 18 reports, 29 recorded deletions, and 62 facts of earlier runs that have moved on since. The manifest holds 409 files.
- These are the ninth review's counts. 4bbb3d8 renamed one report, replaced one brief and one review, and appended one register statement. None of these moves a count.

### N16. R1 report said the register holds 28 observations. **Repaired.**

R1 report 1.5.0 §1 now reads: "The register holds 36 observations of the rebuilt objectives: 28 first readings and 8 re-readings (two each of Conf, Contained, Product and Outside), each citing its query and the register's sha256."

I checked this against the register at HEAD with rdflib:
- There are 36 `Obs_Obj4v2_*` observations. `grep -c 'Ran the stored measurement query'` also gives 36.
- They were taken at 08:21 (18), 08:22 (10), 08:25 (4) and 08:34 (4). So there are 28 first readings, and 8 re-readings, two each of Conf, Contained, Product and Outside.
- All 36 carry both their query and a register sha256.

4bbb3d8 also changed two other sentences of the report. I checked both against git:
- **Header paragraph.** "Commit 2c78dcb then planned the controls, recorded the facts of the first two recordings with their readings … the third recording and its readings are in commit 5bacc66." This is true:
  - The register at 2c78dcb holds the 08:18 and 08:23 runs (changes, outside, validate) and 32 observations (28, plus 4 at 08:25).
  - The register at 5bacc66 adds the 08:32 runs and the 4 observations at 08:34, which makes 36.
- **§3 lead-in.** "a scratch copy of the register as it stood at commit 2c78dcb". I re-planted two rows on that register (/tmp/rv10/pl):
  - Mission went from 15 to 16 when I added a deliverable with no story.
  - H_Epic went from 0 to 1 when I set Story4_D1 back from Done.
  - Conf, Contained, Product and Outside read 0 on it, the "Before" column of the table.

  Both rows reproduce.

§1 also now reads "0, from the second recording of facts on (and 0 again on the third)". The register agrees: Conf reads 35, 0, 0; Outside 2, 0, 0; Contained and Product 0, 0, 0.

### 1a. Claim-by-claim reading of the box's current artifacts

I read every sentence of:
- analysis 1.3.0;
- design 1.4.0;
- R1 report 1.5.0;
- R2 design 1.1.0;
- R2 report 1.7.0;
- the release check's description (lines 2–43).

Only R1 report 1.5.0 changed since the ninth review. For the unchanged files, I checked the claims that HEAD could have moved:
- **File references.** Every box artifact they name exists at HEAD: design 1.4.0, analysis 1.3.0 and `box4_1_D2_verification_v1_0_0.md`. None of the five artifacts names the renamed R1 report 1.4.0.
- **Readings.** All 28 objectives, read by the runner at HEAD, equal design §2 and R1 report §1 (section 2 below).
- **Counts and digests.** The hash counts of design §3 and R1 report §2 are unchanged (the register's recorded facts did not change). The stage digests that R2 design's dated note relies on reproduce 5 of 5.
- **The rule for recorded facts.** It is the same sentence in R1 report §2, R2 report "Built" and the description, and it matches the release check's output at HEAD.

| # | Artifact and place | Claim | What is true at HEAD | Present or dated | Finding |
|---|---|---|---|---|---|
| 1 | R1 analysis 1.3.0 header against §2.3 and §2.1 | Present tense from §1 on is 07:35's present | As the eighth review's T-1: two sentences speak of what came after 07:35. Both are true today. | Dated as a whole | Observation (T-1, carried) |
| 2 | Design 1.4.0 header | History of versions | It does not say what 1.2.0 changed | Gap, not false | Observation (S-2, carried) |

I found no claim that is false today, whether about the present or undated, in any of the six.

## 2. The repairs

### R1: objectives measured by stored SPARQL queries (pcl:AC4_R1). **PASS**

- **Every live objective has a query.** All 28 `Obj4v2_*` objectives store one SPARQL query, and none names `measure_governance`. 4bbb3d8 did not touch them.
- **Readings with the framework's runner.** I read all 28 with `backlog_run_measures_v1_1_0.py REGISTER --archive ARCHIVE --objective …` (/tmp/rv10/measures.txt):
  - Mission 15;
  - X_Rules, X_Done, X_Order, X_Trace, X_Packages, X_Sprints, X_Tasks, X_Review, X_TimeBox and X_Deploy 1 each, and X_Monitor 2;
  - A_Phases 3, A_Planning 4, A_Artifacts 2, Execution 14;
  - H_Epic, H_Archive, H_ProfileFormat, H_PageVersion and Handovers 0;
  - Lifecycle 0, Roadmap 1, Branches 0;
  - Conf, Contained, Product and Outside 0.

  Each reading equals design §2 and R1 report §1.
- **A planted fact moves the reading.** Mission went from 15 to 16, and H_Epic from 0 to 1 (section 1).
- **Facts are recorded as evidence and checked by the framework's bridge.** The bridge pass holds at HEAD: 1128 verified, no failing fact.
- **No committed record edited.** `committed_lost` from `backlog_box_step_v3_11_0.py`, run on origin/main v0.74.0 against HEAD v0.75.0, returned 0.
- **A report made in the box records this.** R1 report 1.5.0 does, and the latest appended `satisfiedByArtifact` names it.

### R2: the release check runs the framework's own checks (pcl:AC4_R2). **PASS**

| Part of the criterion | Result |
|---|---|
| The framework's verifier and bridge decide; IPage's own audits decide nothing | Holds. The release check calls the bridge, the pipeline verifier and the archived digest check from the vendored 5.5.42, and does not call `digest_audit` or `evidence_audit`. |
| One live version of every versioned file | Holds at HEAD (4bbb3d8 removed review 1.7.0). It will FAIL once this file is added: `box4_8_review_v1_8_0.md` and `box4_8_review_v1_9_0.md` share a stem (Q-7 pattern). |
| Every check passes | PASS, with no FAIL lines. |
| Planted fault: tampered stage digest | `pA`: I changed the Mission digest at line 3146 from `caf1e639…` to `0af1e639…`. Output: `FAIL every closed stage of Lineage04 still holds what it closed on (framework's pipeline verifier) -- not reproducing: Stage_Mission`, then `RELEASE CHECK: FAIL`. |
| Planted fault: verified evidence file removed | `pB`: I removed `box4_1_D2_verification_v1_0_0.md`. Output: `FAIL every recorded verification is checked by the framework's evidence bridge -- UNVERIF. Ev_4_Story4_D2_Verification: spec not found …`, then `RELEASE CHECK: FAIL`. |
| A verification report made in the box records this | R2 report 1.7.0, which the latest `satisfiedByArtifact` on AC4_R2 names. |

### The Definition of Done pcl:DoD4

| Criterion | At HEAD |
|---|---|
| DoD4_1 to DoD4_7 (stored ASK queries, run with rdflib) | All answer false: no criterion is broken. Evidence and an independent verifier stay owed at the close, as the ninth review showed with planted copies. |
| 8: the validator finds no violation | `backlog_validate_v1_22_0.py`: 0 Violation, 201 Warning, CONFORMANT. `--validate-lineage Lineage04`: 0 Violation, 146 Warning, holds clean under the current live shapes. |
| 9: the release check passes | PASS on the clean clone of HEAD. |

The verifier `backlog_pipeline_verify_v1_15_0.py REGISTER ARCHIVE --lineage Lineage04` exits 0 with VERDICT PASS. All five stage digests reproduce:
- Mission caf1e639…
- Scope 95c45412…
- Goal a93ca7bd…
- Objective 25fefa94…
- Backlog 211bb5f0…

## 3. The readings

| Objective | Reading (framework's runner) | My own check |
|---|---|---|
| pcl:Obj4v2_Mission | 15 | Agrees. Scope4 has 20 deliverables. D1–D5 are met (their stories are Done). D6–D19 and Del4_R1 are not: their stories are Proposed, or InProgress (Defect4_R1, Defect4_R2). |
| pcl:Obj4v2_X_Rules | 1 | Agrees. Del4_D10 is served by Story4_D10 (Proposed), Defect4_R2 (InProgress) and Defect4_R3 (Cancelled, so not counted). |
| pcl:Obj4v2_X_Done | 1 | Agrees. Del4_D16's only story, Story4_D16, is Proposed. |

The runner printed register sha256 dfe11cc4068c79866e50aecbc092509d88839f75bf7a55456089e5da84fcb193 and archive sha256 43a0c5839714c80a9e4fe31ee83840e4703bde2c3b0ae5d9c10f866fafedb070 for each reading.

## 4. New defects and observations

### Defects

None.

### Observations (to the retrospective)

- **V-1. The superseded artifacts are still asserted in the graph.** AC4_R1 now carries six `satisfiedByArtifact` values, R1 report 1.0.0 to 1.5.0. Five of those files are no longer in the tree. AC4_R2 and the design comments on Out4_Objective2 are in the same state. "The latest appended" is an order in the Turtle text only; RDF does not keep it. A reader of the graph sees six artifacts with equal standing. Each appended comment says which one counts, so nothing is false. A supersession link, for example `prov:wasRevisionOf` between the reports, or an invalidation record, would let a query know which one counts. An earlier review may already carry this point.
- **U-1, followed this time.** 4bbb3d8 rewrote the whole §1 sentence, the header line and the §3 lead-in together, and each of them holds. This is the whole-paragraph re-reading that the ninth review asked for.
- **Q-7 again.** Adding this file breaks the one-live-version check, which will FAIL until review 1.8.0 leaves the tree.
- **Carried and still standing:** T-1, S-2, U-2 and the earlier observations. I did not repeat them.

## Verdict

**CLOSEABLE.**

- N16 is repaired: R1 report 1.5.0 counts the 36 observations the register holds, and the sentences changed with it are true.
- The release check passes on a clean clone of HEAD with no FAIL line, and both planted faults of AC4_R2 fail it.
- AC4_R1 and AC4_R2 hold on my own runs. DoD4 holds, with evidence and an independent verifier still owed at the close.
- The verifier reproduces all five stages. The readings are Mission 15, X_Rules 1 and X_Done 1, and they agree with my own count.
- I found no false claim in the box's artifacts or in what the register records in this box.

Under IP-R13, the observations above go to the retrospective.
