# Box 8 of Lineage 4: seventh independent review

Started: 2026-12-01T11:07:49Z (UTC). Reviewer: Claude Opus 5.5 (claude-opus-5-5). I did not build this box and I wrote none of the first six reviews.

I read branch lineage4-work at ca0c844, which holds the frozen brief v1.6.0. The files I read were:
- register v0.75.0, sha256 a232dbad7e4dc8b1b0ffefe940ee655cb153b98618fa2e4919726f247fb9939b (changed from the sixth review's 96fb9263… by the six statements d473e33 appended);
- archive v1.2.0, sha256 43a0c5839714c80a9e4fe31ee83840e4703bde2c3b0ae5d9c10f866fafedb070;
- the vendored framework 5.5.42.

I made every run on clean clones under /tmp/rv7:
- `c` is HEAD;
- `c2` is HEAD with one print line added to the release check, so that it lists how it classes each fact (output in /tmp/rv7/cls.txt);
- `pA` holds a tampered stage digest, and `pB` has a verified evidence file removed;
- `pl` holds a planted register.

The scripts are in /tmp/rv7/s, and the outputs are in /tmp/rv7/*.txt.

## 1. The defects and observations of the sixth review

**The release check on a clean clone of HEAD.** I ran `ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_4_0.py --write-manifest` (/tmp/rv7/rc_head.txt).
- **FAIL lines: none.** All 15 checks pass, and the result is `RELEASE CHECK: PASS` (exit 0).
- The evidence line reads: 1128 verified, 18 reports, 29 recorded deletions, and 62 facts of earlier runs that have moved on since.
- The manifest holds 409 files.

These counts differ from the sixth review's (1131, 28 and 60). The reason is that d473e33 renamed five artifacts and removed review 1.4.0 after the last recording (08:32). The changed paths that the recordings named for those files are now absent: one of them is from the latest run and counts as a deletion, and two are from earlier runs and count as history. Nothing else changed.

### N8. R1 report 1.1.0 described how facts of earlier runs print as it worked before the Q-6 repair. **Not repaired: the rewrite replaced one false sentence with another.**

R1 report 1.2.0 §2 now ends with: "A validator fact, of whatever run, fails when its saved output is missing or changed. A changed path of an earlier run that the bridge cannot find is printed as history; one of the latest run, as a recorded deletion. A fact the bridge finds is printed as verified."
- The first two sentences are true. They match lines 216–220 of the release check and my classification run.
- The last sentence is false at HEAD. The first two recordings (08:18 and 08:23) hashed their changed paths. A path that is still in the tree but whose content changed is found by the bridge and reported as `hash mismatch`. The release check then prints it as **history** (line 218), not as verified.
- At HEAD six facts are in this state: `Run4_changes_20261201T081855Z_e7`, `_e45` and `_e65`, and `Run4_changes_20261201T082304Z_e7`, `_e45` and `_e66` (/tmp/rv7/bridge_tree.txt). For example, e45 is the register itself: `hash mismatch: recorded 7285d3f66bde365a, actual a232dbad7e4dc8b1`.
- So the 62 history facts are 56 that the bridge cannot find (7 + 8 changes facts and 22 + 19 outside facts) and 6 that it finds with a changed hash.
- The sixth review's own table (row 1) said "A found fact of an earlier run prints as verified". That was also wrong, and the correction seems to have copied it.

This is a defect: a claim about the present that is false. See N12.

### N9. The "met" rule counted Cancelled stories in three artifacts and one register note. **Partly repaired.**

| Place | Now | Status |
|---|---|---|
| Analysis 1.2.0 §2.1 | "met when at least one story that is not Cancelled satisfies it and every such story is Done … D10 is met only when D10 and R2 are Done; R3 … is not counted" | Repaired. In the register, D10 is served by Story4_D10 (Proposed), Defect4_R2 (InProgress) and Defect4_R3 (Cancelled). |
| R1 report 1.2.0 §3 note | "every story serving it that is not Cancelled is Done … R3 is Cancelled and not counted" | Repaired |
| R1 report 1.2.0 "How it was built" | "designed in `box4_8_R1_design_v1_2_0.md`" | The pointer is now correct for the queries in §2 of the design. See observation S-3. |
| Register, new note on `pcl:Out4_Objective2` | gives the rule as built | Repaired, and the note is true |
| **Design 1.2.0 §1** | The sentence of the rule is corrected. The next sentence still reads "The repairs R1–R3 are typed as stories, so they count", and the SPARQL filter shown "on `?d`" is unchanged, with no Cancelled exclusion. | **Not repaired.** See N13. |

### N10. R1 analysis said the build still waits on BRSF. **Repaired.**

- The header now marks the analysis as "a dated account of the analysis as it stood at 07:35 UTC". Analysis 1.0.0 was committed at 07:34:55Z (a9b4067).
- §3 opens with "At the time of this analysis it could not", and it carries a dated note. The note's facts hold:
  - Ontologies d604f795 is dated 2026-12-01T11:14:19+03:00, which is 08:14 UTC;
  - the route taken was SRev4_4, the fourth StageRevision, under IP-R15;
  - design §4 describes it.
- §4 is now in the past tense, and it names the stage revision.

### N11. R2 report 1.5.0 said every run in it was made at c6842ca. **Repaired.**

R2 report 1.6.0 says that sections 1 to 3a were run at c6842ca and §4 at d5498e6. c6842ca's release check already prints the phrase "fact(s) of earlier runs moved on since" that §1 shows.

### R-1. Design §1–§2 wording. **Repaired.**

- The heading now reads "The queries".
- The Weights paragraph now limits `VALUES (?d ?w)` to the gate and hand-over objectives.

### R-2. The planned control's label named the first recorder's filter. **Repaired by an appended correction.**

The comment on `pcl:Ctl4_8_Outside` states the recorder's real filter. The label stays, as a released record should.

### R-4. R2 report's opening left §1 unnamed. **Repaired** (see N11).

### R-5. R2 design 1.0.0 was a dated pre-build account with no note. **Repaired.**

1.1.0 carries a dated note. Its facts hold:
- R3 was withdrawn "before it started": `Ev8_Defect4_R3_Withdraw`, via `T_WithdrawProposed` at 08:14:30Z, so R3 was still Proposed.
- The stages reproduce: the verifier gives 5 of 5.
- The release check passes them.

### 1a. Claim-by-claim reading of the box's current artifacts

I read every sentence of analysis 1.2.0, design 1.2.0, R1 report 1.2.0, R2 design 1.1.0, R2 report 1.6.0 and the release check's description, against the code, the register and git at HEAD.

Claims I checked and found true include:
- the five revision commits and 2c78dcb;
- 5bacc66 carrying `Work-Item: Defect4_R2`;
- `committed_lost(origin/main v0.74.0, HEAD v0.75.0)` = 0;
- all 28 stored `Obj4v2_*` queries identical, after whitespace normalisation, to the 28 blocks of design §2, with none naming `measure_governance`;
- the readings in design §2 and R1 report §1;
- Scope4 with 20 deliverables, 15 of them not met;
- the work paths of analysis §2.2 (`pcl:Lineage04 backlog:governsWorkPath`: the accepted, deferred and rejected folders and the log, with pending left out);
- no `05-lineage/probes/` folder (analysis §5);
- only `validate_20261201T081855Z.txt` left in `release_facts/` (R2 report §4);
- the 08:32 run being the latest;
- the 18 box 1 reports;
- R3's withdrawal time and route;
- the docstring's numbered list and framework lookup;
- the guard's five protected paths.

The table lists every claim I found false at HEAD.

| # | Artifact and place | Claim | What is true at HEAD | Present or dated | Finding |
|---|---|---|---|---|---|
| 1 | R1 report 1.2.0 §2, last sentence | "A fact the bridge finds is printed as verified." | Six hashed changed paths of the 08:18 and 08:23 runs are found by the bridge with a changed hash and are printed as history (release check line 218). | Present, undated | **Defect N12** |
| 2 | Design 1.2.0 §1, second sentence | "The repairs R1–R3 are typed as stories, so they count." | R3 is Cancelled, and by the sentence just before it, and by every stored query, it does not count. | Present: the header says the design describes what was built | **Defect N13** |
| 3 | Design 1.2.0 §1, the SPARQL block introduced by "As a SPARQL filter on `?d`" | The filter expresses the rule stated just before it. | The block has no Cancelled exclusion, so it gives the old rule. Planted with Story4_D10 and Defect4_R2 set to Done (R3 still Cancelled): the §1 filter reads 1 for D10, while the stored X_Rules query reads 0 (/tmp/rv7/s/q.py). The framework's runner on the same planted register reads X_Rules 0 and Mission 14. | Present | **Defect N13** |
| 4 | Analysis 1.2.0 §2.3, last sentence | "The verification states both" (Mission 15 natively, and the last recorded 14 by the script's sum) | R1 report 1.0.0, 1.1.0 and 1.2.0 §1 all give only "Mission 15 … 5 are met". 14 does not appear for Mission in any version of it. Design §2's table is the place that states both. | Present tense about an existing artifact, false at every time. Under the header's date it was a plan, not a past state. | **Defect N14** |
| 5 | Analysis 1.2.0 header | "sections 3 and 4 say so where the state has changed since" | §1, headed "What is measured today", still says that each of the 28 objectives stores a shell command and that the runner refuses all 28. Those are now the withdrawn 28, and nothing in §1 says so. §2.1, on the other hand, already holds the post-07:35 state (R3 Cancelled, the as-built rule). | The document is dated as a whole | Observation S-1 |
| 6 | Design 1.2.0 header | "It builds on the analysis `05-lineage/box4_8_R1_analysis_v1_1_0.md`" | The live analysis is 1.2.0, and 1.1.0 is in git history only. The header says what 1.1.0 changed but not what 1.2.0 changed. | Reference to an earlier version | Observation S-2 |
| 7 | Register rationale of each of the 28 `Obj4v2_*` objectives | "Designed and tested in box 8 (05-lineage/box4_8_R1_design_v1_0_0.md)" | Design 1.0.0 (04e6a68) has no Cancelled filter, while every stored query has one. The appended notes on `pcl:Out4_Objective2` give the current design and the rule as built, which is the append-only remedy. | Released record, corrected by an appended note | Observation S-3 |
| 8 | Design 1.2.0 §3, "The first two recordings, before this was settled, hashed them"; R1 report §2, "The first two runs … carry hashes on changed paths" | Both recordings hashed both kinds of changed path. | Changes facts: 367 of 370 hashed at 08:18 and 368 of 371 at 08:23. Outside facts: 10 of 32 hashed at 08:18 and **0 of 19** at 08:23. | Account of the build | Observation S-4 |
| 9 | Release check docstring (lines 28–30) and R2 report 1.6.0 "Built" | "a changed path of an earlier run is history, whatever its hash says" | 730 changed paths of earlier runs (720 changes and 10 outside) are found with a matching hash and are printed as verified. This is the sixth review's R-3 and still stands. It now contradicts R1 report §2 (row 1) in the other direction: the two reports give opposite, and each incomplete, accounts of the same rule. | Present | Observation (R-3, carried) |

## 2. The repairs

### R1: objectives measured by stored SPARQL queries (pcl:AC4_R1). **PASS**

- **Every live objective has a query.** All 28 `Obj4v2_*` objectives store exactly one SPARQL query, none names IPage's script, and each equals its block in design 1.2.0 §2.
- **Readings with the framework's runner.** I read 14 live objectives with `backlog_run_measures_v1_1_0.py REGISTER --archive ARCHIVE --objective …` (/tmp/rv7/measures.txt). The readings were: Mission 15, X_Rules 1, X_Done 1, Conf 0, Contained 0, Product 0, Outside 0, X_Monitor 2, A_Planning 4, Execution 14, Handovers 0, Lifecycle 0, Roadmap 1, Branches 0. They agree with design §2 and R1 report §1.
- **A planted fact moves the reading.** I set Story4_D10 and Defect4_R2 to Done in /tmp/rv7/pl. The runner then reads X_Rules 0 (from 1) and Mission 14 (from 15), as the metric defines with R3 Cancelled.
- **No committed record edited.** `committed_lost` from `backlog_box_step_v3_11_0.py` (origin/main v0.74.0 against HEAD v0.75.0) returns 0. d473e33 only appended.
- **Facts are recorded as evidence and checked by the bridge.** The release check's bridge pass holds at HEAD.

The criterion holds. Defects N12 to N14 are false claims in the box's artifacts, not failures of the criterion.

### R2: the release check runs the framework's own checks (pcl:AC4_R2). **PASS**

| Part of the criterion | Result |
|---|---|
| Stages are audited by the framework's verifier and evidence by its bridge; IPage's own audits decide nothing | Holds. The bridge, `backlog_pipeline_verify` and `backlog_archived_digest_check` come from the vendored 5.5.42. `digest_audit` and `evidence_audit` are not called. |
| One live version of every versioned file | Holds at HEAD. It will FAIL once this file is added: `box4_8_review_v1_5_0.md` and `box4_8_review_v1_6_0.md` share a stem (the Q-7 pattern again). |
| Every check passes (the R3 exception is no longer used) | Holds: PASS, no FAIL lines. |
| Planted fault: a tampered stage digest | **Re-planted at HEAD** (copy pA: Mission digest `caf1e639…` changed to `0af1e639…`). Output: `FAIL every closed stage of Lineage04 still holds what it closed on (framework's pipeline verifier) -- not reproducing: Stage_Mission`, then `RELEASE CHECK: FAIL`. |
| Planted fault: a verified evidence file removed | **Re-planted at HEAD** (copy pB: `box4_1_D2_verification_v1_0_0.md` removed). Output: `FAIL every recorded verification is checked by the framework's evidence bridge -- UNVERIF. Ev_4_Story4_D2_Verification: spec not found …`, then `RELEASE CHECK: FAIL`. |
| A verification report made in the box records this | R2 report 1.6.0, which the latest appended `satisfiedByArtifact` on AC4_R2 names. I found no false claim in it beyond the carried R-3 wording. |

### The Definition of Done pcl:DoD4 for R1 and R2

I ran DoD4_1 to DoD4_7, which are ASK queries, with rdflib (/tmp/rv7/s/dod.py).

| Criterion | At HEAD | R1 and R2 Done | Done, with evidence and verifier |
|---|---|---|---|
| 1 evidence exists | holds | fires (owed at the close) | holds |
| 2 names its verifier | holds | fires (owed at the close) | holds |
| 3 verifier is not the builder | holds | holds | holds. It fires when the builder `Run4_Builder0` is planted as verifier. |
| 4 groomed before the box opened | holds | holds | holds. Refine4_R1_1 and Refine4_R2_1 are dated 06:46:29Z, before It4_8's start at 07:28:29Z. |
| 5 verification and validation tasks | holds | holds | holds |
| 6 criterion names its artifact | holds | holds | holds |
| 7 not measured by IPage's script | holds | holds | holds |
| 8 validator, no violation | `backlog_validate_v1_22_0.py`: 0 Violation, 201 Warning, CONFORMANT. `--validate-lineage Lineage04` holds clean inside the release check. | | |
| 9 release check passes | PASS on the clean clone of HEAD | | |

The verifier `backlog_pipeline_verify_v1_15_0.py REGISTER ARCHIVE --lineage Lineage04` reproduces 5 of 5 stage digests (Mission caf1e639…, Scope 95c45412…, Goal a93ca7bd…, Objective 25fefa94…, Backlog 211bb5f0…), with exit 0 and VERDICT PASS.

## 3. The readings

| Objective | Reading (framework's runner) | My own check |
|---|---|---|
| pcl:Obj4v2_Mission | 15 | Agrees. Scope4 has 20 deliverables. D1–D5 are met. D6–D19 and Del4_R1 are not: Del4_R1's only story, Defect4_R1, is InProgress. |
| pcl:Obj4v2_X_Rules | 1 | Agrees. Del4_D10 is served by Story4_D10 (Proposed), Defect4_R2 (InProgress) and Defect4_R3 (Cancelled, not counted). |
| pcl:Obj4v2_X_Done | 1 | Agrees. Del4_D16's only story, Story4_D16, is Proposed. |

The runner took each reading on register sha256 a232dbad7e4dc8b1b0ffefe940ee655cb153b98618fa2e4919726f247fb9939b and archive sha256 43a0c5839714c80a9e4fe31ee83840e4703bde2c3b0ae5d9c10f866fafedb070, as it prints.

## 4. New defects and observations

### Defects

**N12. R1 report 1.2.0 §2 says a fact the bridge finds is printed as verified.**
- **The text:** "A fact the bridge finds is printed as verified."
- **The code:** at line 218, any changes or outside fact of an earlier run that is not `VERIFIED` is counted as history. That includes one the bridge finds with a changed hash.
- **Evidence:** six such facts at HEAD (listed under N8), all printed as history.
- **Remedy:** state the rule as the code has it. For example: "A changed path of an earlier run that the bridge does not verify (not found, or found with a changed hash) is printed as history; one of the latest run that is not found, as a recorded deletion; a fact that verifies, as verified." Bring the docstring and R2 report's "whatever its hash says" into line with it at the same time (R-3).

**N13. Design 1.2.0 §1 still shows the old "met" rule in its filter and counts R3.**
- **The text:**
  - "The repairs R1–R3 are typed as stories, so they count."
  - The SPARQL block after "As a SPARQL filter on `?d`": `NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { … FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } }`
- **The facts:** the sentence just before these, every query in §2, and the register's new Out4_Objective2 note all exclude Cancelled stories. R3 is Cancelled.
- **Evidence:** on the planted register, the §1 filter reads D10 as not met (1), while the stored query and the runner read it as met (0).
- **Status:** this is the half of the sixth review's N9 that was not repaired. The first review's O11 already named this filter.
- **Remedy:** add the `FILTER NOT EXISTS { … backlog:Cancelled }` to both branches of the §1 block, as in §2, and change "R1–R3 … so they count" to "R1 and R2 count; R3, Cancelled, does not".

**N14. R1 analysis §2.3 says the verification states both Mission readings.**
- **The text:** "So the first native reading is not comparable with the last recorded one, 14, taken on 19 deliverables by the script's sum. The verification states both."
- **The facts:** no version of the R1 verification report gives 14 for Mission. Each gives 15 with "5 are met". The design's §2 table gives both.
- **Why the date does not cover it:** the analysis's dated header does not make this true of any past state. At 07:35 no verification existed, and it is in the present tense about an artifact that exists now.
- **Remedy:** "The design (section 2) states both", or add the earlier 14 to R1 report §1.

### Observations (to the retrospective)

- **S-1. Analysis 1.2.0's header is only partly honoured.**
  - The header says sections 3 and 4 mark where the state has changed. §1 ("What is measured today") is not marked, and §2.1 mixes the 07:35 state with the post-revision rule.
  - Nothing in it is false once the header's date is applied.
  - A one-line dated note in §1 would help the reader.
- **S-2. Design 1.2.0's header** names the analysis 1.1.0 (not in the tree) and does not say what 1.2.0 changed.
- **S-3. The design reference.** R1 report "How it was built" cites design 1.2.0, which did not exist at the build. The 28 rebuilt objectives' rationales cite design 1.0.0, whose queries lack the Cancelled filter that the stored queries carry. The appended Out4_Objective2 notes are the append-only remedy and are true. The report could say "copied in" rather than "designed in".
- **S-4. Hashes on outside facts.** Design §3 and R1 report §2 say the first two recordings hashed changed paths. For outside facts, only the first did, and only for 10 of 32. The second recording's 19 outside facts carry no hash.
- **Q-7 again.** This file, `box4_8_review_v1_6_0.md`, collides with `box4_8_review_v1_5_0.md`. The one-live-version check will FAIL until v1.5.0 leaves the tree.
- **Carried and still standing:**
  - R-3 (see 1a row 9);
  - the fifth review's Q-5;
  - the earlier reviews' O-A to O-H, P-2, P-3 and Q-1.

  I did not repeat them.

## Verdict

**NOT CLOSEABLE.**

What holds:
- N10, N11, R-1, R-2, R-4 and R-5 are repaired.
- The release check passes on a clean clone of HEAD with no FAIL line.
- Both planted faults of AC4_R2 fail it at HEAD.
- AC4_R1 and AC4_R2 hold on my own runs.
- DoD4 holds, or is owed only at the close (evidence and an independent verifier).
- The readings are Mission 15, X_Rules 1 and X_Done 1, and they agree with my own count.

Under IP-R13, false claims about the present still stand:
- **N12** (N8 not repaired): R1 report 1.2.0 §2 says a fact the bridge finds is printed as verified. Six hashed facts of earlier runs are found and printed as history.
- **N13** (N9 partly repaired): design 1.2.0 §1 still counts R3 and still shows a filter without the Cancelled exclusion.
- **N14**: analysis 1.2.0 §2.3 says the verification states both Mission readings, and it does not.

Each needs a sentence-level correction or a corrected SPARQL block in an artifact. None needs a change to code, stored queries or readings.
