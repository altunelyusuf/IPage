# Box 8 of Lineage 4: ninth independent review

Started: 2026-12-01T12:00:48Z (UTC). Reviewer: Claude Opus 5.5 (claude-opus-5-5). I did not build this box, and I wrote none of the first eight reviews.

I read branch lineage4-work at cac5fa0, which holds the frozen brief v1.8.0. The repair under review is c4923d2 (`git diff 0b8ccae..HEAD`). The files I read were:
- register v0.75.0, sha256 18d81692a52aa76af3a3d9aceccbcfc00b61a99c92a38ace1c74bf0173a6c2a2. It changed from the eighth review's da6c115d… only by the three statements that c4923d2 appended (two corrections on AC4_R1, one on Out4_Objective2).
- archive v1.2.0, sha256 43a0c5839714c80a9e4fe31ee83840e4703bde2c3b0ae5d9c10f866fafedb070 (unchanged).
- the vendored framework 5.5.42.

I made every run on clean clones under /tmp/rv9:
- `c` is HEAD.
- `c3` is HEAD run without `--write-manifest`.
- `pA` holds a tampered stage digest, and `pB` has a verified evidence file removed.
- `pl/pl1.ttl` and `pl/pl2.ttl` are planted registers.

My scripts are in /tmp/rv9/s, and the outputs are in /tmp/rv9/*.txt.

## 1. The findings of the eighth review

**The release check on a clean clone of HEAD.** I ran `ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_4_0.py --write-manifest` (/tmp/rv9/rc_head.txt).
- **FAIL lines: none.** All 15 checks pass, and the result is `RELEASE CHECK: PASS` (exit 0).
- The evidence line reads: 1128 verified, 18 reports, 29 recorded deletions, and 62 facts of earlier runs that have moved on since. The manifest holds 409 files.
- These are the eighth review's counts. c4923d2 renamed two artifacts and replaced one review with another, and none of these files is named by a recorded fact in a way that moves a count.

### N15. Which first-run facts carry hashes. **Repaired.**

I counted the hashed facts of each recording in the register (/tmp/rv9/s/h.py):

| Run | Facts | With a hash | Without a hash |
|---|---|---|---|
| changes 08:18:55 | 370 | 367 | 3 |
| changes 08:23:04 | 371 | 368 | 3 |
| changes 08:32:21 | 373 | 0 | 373 |
| outside 08:18:55 | 32 | 10 | 22 |
| outside 08:23:04 | 19 | 0 | 19 |
| outside 08:32:21 | 19 | 0 | 19 |
| validate 08:18:55 | 35 | 35 | 0 |

The three changes facts without a hash are the same in both runs: `03-tooling/release_check_v1_1_0.py`, `05-lineage/interactive_page_lineage_abox_v0_57_0.ttl` and `07-handover-inbox/pending/HANDOVER_to_BRSF_epic-closure-cascade_v1_0_0.md`. Git shows all three were deleted before 08:18 (106fc94 and 13d59c3 on 2026-11-08, and c3c8c07 at 06:00:19Z on 2026-12-01).

- **R1 report 1.4.0 §2** now reads: "the changes facts of the 08:18 and 08:23 runs whose file existed then (367 and 368; 3 deleted paths in each run carry none), and the outside facts of the 08:18 run whose file existed (10 of 32). The later runs carry none." Every figure matches the table.
- **Design 1.4.0 §3** now reads: "the changes facts of the 08:18 and 08:23 runs whose file existed then (3 deleted paths in each run carry no hash), and the outside facts of the 08:18 run whose file existed." This is true.

### T-2. R1 report §1, "ran once for each of the 28". **Repaired. The repair leaves the next sentence's count wrong: see defect N16.**

The sentence now reads: "ran for each of the 28 (four of them, the objectives read from recorded facts, were read again after each later recording)." The register agrees:
- Conf, Contained, Product and Outside each carry three query-run observations: 08:22 (after the 08:18 recording), 08:25 (after 08:23) and 08:34 (after 08:32).
- The other 24 objectives carry one each.

### T-3. Code comment at release check lines 195–198. **Repaired.**

The comment now repeats the description's rule word for word: "Every fact the bridge verifies counts as verified, whatever run recorded it. Of the rest: …". It matches the classing code below it (lines 213–220).

### 1a. Claim-by-claim reading of the box's current artifacts

I read every sentence of:
- analysis 1.3.0 (unchanged since the eighth review);
- design 1.4.0;
- R1 report 1.4.0;
- R2 design 1.1.0 (unchanged);
- R2 report 1.7.0 (unchanged);
- the release check's description (lines 2–43).

I checked each one against the code, the register and git at HEAD. For the unchanged files, I checked again the claims that HEAD could have moved.

Claims I checked and found true include:
- **The new hash counts** (the table above), and the deletion dates of the three unhashed paths.
- **Design 1.4.0 header.** "1.4.0 corrects which first-run facts carry hashes (box 8's eighth review)" is true. The analysis it names, 1.3.0, is in the tree.
- **R1 report 1.4.0.**
  - The pointer to `box4_8_R1_design_v1_4_0.md` resolves.
  - The revision commits and 2c78dcb are as stated.
  - The 28 readings and the planted-fact table hold. I re-planted two rows (section 2).
  - `committed_lost` is 0.
  - "each citing its query and the register's sha256" is true of all 36 query-run observations.
- **The rule for recorded facts.** The rule in R1 report §2, R2 report "Built", the description and the code comment are now the same sentence. It matches the code: an unverified, non-report fact of a changes or outside run that is not the latest is history; an unhashed, not-found fact of the latest run is a deletion; everything else that is unverified fails.
- **The three appended register statements.** `AC4_R1 satisfiedByArtifact` names R1 report 1.4.0, and `Out4_Objective2` names design 1.4.0. Both files exist. The statements only append: the diff 0b8ccae..HEAD of the register has + lines only.
- **R2 report 1.7.0 and R2 design 1.1.0.** These hold as the eighth review found. The runs are pinned to c6842ca and d5498e6, and the dated note of the design holds (the verifier gives 5 of 5).

The table lists every claim I found false at HEAD, and every claim whose wording I flag.

| # | Artifact and place | Claim | What is true at HEAD | Present or dated | Finding |
|---|---|---|---|---|---|
| 1 | R1 report 1.4.0 §1, second sentence | "The 28 observations are in the register, each citing its query and the register's sha256." | The sentence just before it now says that four objectives were read again after each later recording, with `--record`. The register holds **36** query-run observations of the `Obj4v2_*` objectives: 28 at 08:21:45–08:22:08Z, 4 at 08:25:18–21Z and 4 at 08:34:29–33Z (`grep -c 'Ran the stored measurement query'` = 36). The count was already wrong in 1.3.0. It was hidden behind "ran once", and it now contradicts the corrected sentence before it. | Present ("are in the register") | **Defect N16** |
| 2 | R1 analysis 1.3.0 header against §2.3 and §2.1 | Present tense from §1 on is 07:35's present | As the eighth review's T-1: §2.3's "The design's table states both readings" and §2.1's mention of R3's later withdrawal speak of what came after 07:35. Both are true today. | Dated as a whole | Observation (T-1, carried) |
| 3 | Design 1.4.0 header | History of versions | It says what 1.4.0, 1.3.0 and 1.1.0 changed, but not 1.2.0. | Gap in history, not false | Observation (S-2, carried) |

I found nothing false in the release check's description, R2 design 1.1.0 or R2 report 1.7.0.

## 2. The repairs

### R1: objectives measured by stored SPARQL queries (pcl:AC4_R1). **PASS**

- **Every live objective has a query.** All 28 `Obj4v2_*` objectives store one SPARQL query, and none names `measure_governance`. c4923d2 did not touch them: the register diff only appends statements on AC4_R1 and Out4_Objective2.
- **Readings with the framework's runner.** I read all 28 live objectives with `backlog_run_measures_v1_1_0.py REGISTER --archive ARCHIVE --objective …` (/tmp/rv9/measures.txt):
  - Mission 15, X_Rules 1, X_Done 1, X_Order 1, X_Trace 1, X_Monitor 2, X_Packages 1, X_Sprints 1, X_Tasks 1, X_Review 1, X_TimeBox 1, X_Deploy 1;
  - A_Phases 3, A_Planning 4, A_Artifacts 2, Execution 14;
  - H_Epic, H_Archive, H_ProfileFormat, H_PageVersion and Handovers 0;
  - Lifecycle 0, Roadmap 1, Branches 0;
  - Conf, Contained, Product and Outside 0.

  Every reading equals design §2 and R1 report §1.
- **A planted fact moves the reading.**
  - `pl1`: I set Story4_D10 and Defect4_R2 to Done. X_Rules read 0 (from 1) and Mission 14 (from 15). H_Epic stayed 0. R3 is Cancelled and is not counted.
  - `pl2`: I set Story4_D1 to InProgress and added a deliverable with no story to Scope4. H_Epic read 1 (from 0) and Mission 17 (from 15, one for each fact). X_Rules stayed 1.
- **Facts are recorded as evidence and checked by the framework's bridge.** The bridge pass holds at HEAD: 1128 verified, no failing fact.
- **No committed record edited.** I loaded `committed_lost` from `backlog_box_step_v3_11_0.py` and ran it on origin/main v0.74.0 against HEAD v0.75.0. It returned 0.
- **A report made in the box records this.** R1 report 1.4.0 does, and the latest appended `satisfiedByArtifact` names it.

The criterion holds. N16 is a false count in the report, not a failure of the criterion.

### R2: the release check runs the framework's own checks (pcl:AC4_R2). **PASS**

| Part of the criterion | Result |
|---|---|
| Stages are audited by the framework's verifier and evidence by its bridge; IPage's own audits decide nothing | Holds. `backlog_evidence_bridge`, `backlog_pipeline_verify` and `backlog_archived_digest_check` come from the vendored 5.5.42. `digest_audit` and `evidence_audit` are not called. |
| One live version of every versioned file | Holds at HEAD. It will FAIL once this file is added, because `box4_8_review_v1_7_0.md` and `box4_8_review_v1_8_0.md` share a stem (the Q-7 pattern again). |
| Every check passes (the R3 exception is no longer used) | Holds: PASS, no FAIL lines. |
| Planted fault: a tampered stage digest | Re-planted at HEAD in `pA` (line 3146, Mission digest `caf1e639…` changed to `0af1e639…`). Output: `FAIL every closed stage of Lineage04 still holds what it closed on (framework's pipeline verifier) -- not reproducing: Stage_Mission`, then `RELEASE CHECK: FAIL`. |
| Planted fault: a verified evidence file removed | Re-planted at HEAD in `pB` (`box4_1_D2_verification_v1_0_0.md` removed). Output: `FAIL every recorded verification is checked by the framework's evidence bridge -- UNVERIF. Ev_4_Story4_D2_Verification: spec not found …`, then `RELEASE CHECK: FAIL`. |
| A verification report made in the box records this | R2 report 1.7.0, which the latest appended `satisfiedByArtifact` on AC4_R2 names. |

In `pA` and `pB` the manifest line also failed. I ran those copies without `--write-manifest`, and the committed manifest is that of release 1.19.5 (55ce527). So on any clone of the work branch, the manifest check fails until the manifest is rewritten, as `c3` shows. R2 report §1 says the manifest is written first, so no claim is false.

### The Definition of Done pcl:DoD4 for R1 and R2

I ran the stored ASK queries of DoD4_1 to DoD4_7 with rdflib. A query that answers true means the criterion is broken.

| Criterion | At HEAD | R1 and R2 planted Done | Done, with evidence and an independent verifier |
|---|---|---|---|
| 1 evidence exists | holds | fires (owed at the close) | holds |
| 2 names its verifier | holds | fires (owed at the close) | holds |
| 3 verifier is not the builder | holds | holds | holds. It fires when `Run_4_8_Builder` is planted as R1's verifier. |
| 4 groomed before the box opened | holds | holds | holds |
| 5 verification and validation tasks | holds | holds | holds |
| 6 criterion names its artifact | holds | holds | holds |
| 7 not measured by IPage's script | holds | holds | holds |
| 8 validator, no violation | `backlog_validate_v1_22_0.py`: 0 Violation, 201 Warning, CONFORMANT. `--validate-lineage Lineage04`: 0 Violation, 146 Warning, holds clean under the current live shapes. | | |
| 9 release check passes | PASS on the clean clone of HEAD | | |

The verifier `backlog_pipeline_verify_v1_15_0.py REGISTER ARCHIVE --lineage Lineage04` reproduces 5 of 5 stage digests, with exit 0 and VERDICT PASS:
- Mission caf1e639…
- Scope 95c45412…
- Goal a93ca7bd…
- Objective 25fefa94…
- Backlog 211bb5f0…

## 3. The readings

| Objective | Reading (framework's runner) | My own check |
|---|---|---|
| pcl:Obj4v2_Mission | 15 | Agrees. Scope4 has 20 deliverables. D1–D5 are met. D6–D19 and Del4_R1 are not: their non-Cancelled stories are Proposed, or InProgress (Defect4_R1, Defect4_R2). |
| pcl:Obj4v2_X_Rules | 1 | Agrees. Del4_D10 is served by Story4_D10 (Proposed), Defect4_R2 (InProgress) and Defect4_R3 (Cancelled, not counted). |
| pcl:Obj4v2_X_Done | 1 | Agrees. Del4_D16's only story, Story4_D16, is Proposed. |

The runner took each reading on register sha256 18d81692a52aa76af3a3d9aceccbcfc00b61a99c92a38ace1c74bf0173a6c2a2 and archive sha256 43a0c5839714c80a9e4fe31ee83840e4703bde2c3b0ae5d9c10f866fafedb070, as it prints.

## 4. New defects and observations

### Defects

**N16. R1 report 1.4.0 §1 says the register holds 28 observations from the runs. It holds 36.**
- **The text.** "`backlog_run_measures_v1_1_0.py … --record OUT` ran for each of the 28 (four of them, the objectives read from recorded facts, were read again after each later recording). The 28 observations are in the register, each citing its query and the register's sha256."
- **The facts.** Each re-reading was recorded. Conf, Contained, Product and Outside each have three query-run observations, for example `Obs_Obj4v2_Conf_Q20261201082204_…`, `…082518_…` and `…083429_…`. The other 24 have one each, which makes 28 + 4 + 4 = 36. Each of the 36 cites its query and a register sha256: c2624f9c… at 08:22, 3dcfc8d9… at 08:25 and 0a80d13f… at 08:34.
- **Why it is a defect.** The sentence counts records in the register now, and the count is wrong. Before T-2's repair, the wrong count matched the wrong "ran once". The repair corrected one and not the other, so the two sentences now disagree.
- **Remedy.** One phrase, for example: "The 36 observations (28 first readings, and 8 re-readings of the four) are in the register, each citing its query and the register's sha256." No change is needed to the code, the stored queries, the register records or the readings.

### Observations (to the retrospective)

- **U-1. A check of the whole note after each repair.** N12, N15 and now N16 each came from a sentence next to a repaired one: the repair fixed the flagged phrase and left its neighbour inconsistent. Re-reading the whole paragraph against the register after each repair would have caught N16.
- **U-2. The release check was changed in place.** c4923d2 (like d5498e6 before it) changed `release_check_v1_4_0.py` without a new versioned name. 1.4.0 is not yet published (origin/main carries 1.3.0), so this does not break the one-live-version rule. But each of the box's markdown artifacts takes a new version for every correction, while the release check does not, so the two kinds of file follow different practices.
- **Q-7 again.** This file collides with `box4_8_review_v1_7_0.md`. The one-live-version check will FAIL until v1.7.0 leaves the tree.
- **Carried and still standing:**
  - T-1 (the analysis's blanket dating) and S-2 (the design header does not say what 1.2.0 changed);
  - S-3, Q-5, O-A to O-H, P-2, P-3 and Q-1.

  I did not repeat them.

## Verdict

**NOT CLOSEABLE.**

What holds:
- N15, T-2 and T-3 are repaired.
- The release check passes on a clean clone of HEAD with no FAIL line, and both planted faults of AC4_R2 fail it at HEAD.
- AC4_R1 and AC4_R2 hold on my own runs.
- DoD4 holds, or is owed only at the close (evidence and an independent verifier).
- The verifier reproduces 5 of 5 stages.
- The readings are Mission 15, X_Rules 1 and X_Done 1, and they agree with my own count.

Under IP-R13, one false claim about the present still stands:
- **N16**: R1 report 1.4.0 §1 says "The 28 observations are in the register". The runs it describes recorded 36, and the register holds 36.

The remedy is one phrase in one artifact. If the Owner reads "the 28 observations" as "one per objective" rather than as a count, nothing else stands against closing, and every other finding goes to the retrospective.
