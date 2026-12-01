# Box 8 of Lineage 4: eighth independent review

Started: 2026-12-01T11:34:28Z (UTC). Reviewer: Claude Opus 5.5 (claude-opus-5-5). I did not build this box, and I wrote none of the first seven reviews.

I read branch lineage4-work at 0b8ccae, which holds the frozen brief v1.7.0. The files I read were:
- register v0.75.0, sha256 da6c115d4ff12b3bf3e2e37ff89f087a12fae02790ace4ff64ab7e47c5d630f5. It changed from the seventh review's a232dbad… only by the five statements that 06f436a appended.
- archive v1.2.0, sha256 43a0c5839714c80a9e4fe31ee83840e4703bde2c3b0ae5d9c10f866fafedb070 (unchanged).
- the vendored framework 5.5.42.

I made every run on clean clones under /tmp/rv8:
- `c` is HEAD.
- `c2` is HEAD with one print line added to the release check, so that it lists how it classes each fact (/tmp/rv8/cls.txt).
- `h_c6842ca` and `h_d5498e6` are the two commits on which R2 report 1.7.0 says its runs were made.
- `pA` holds a tampered stage digest, `pB` has a verified evidence file removed, and `pV` has a line added to a saved validator output.
- `pl1` and `pl2` are planted registers.

My scripts are in /tmp/rv8/s, and the outputs are in /tmp/rv8/*.txt.

## 1. The findings of the seventh review

**The release check on a clean clone of HEAD.** I ran `ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_4_0.py --write-manifest` (/tmp/rv8/rc_head.txt).
- **FAIL lines: none.** All 15 checks pass, and the result is `RELEASE CHECK: PASS` (exit 0).
- The evidence line reads: 1128 verified, 18 reports, 29 recorded deletions, and 62 facts of earlier runs that have moved on since. The manifest holds 409 files.
- These are the same counts as the seventh review found. 06f436a changed no file that a recorded fact names in a way that moves a count.

**How the 1237 bridge rows are classed at HEAD** (from /tmp/rv8/cls.txt):

| Kind of fact | Run | Bridge says | Count | Printed as |
|---|---|---|---|---|
| validator | 08:18 (earlier) | verified | 35 | verified |
| changes, hashed | 08:18, 08:23 (earlier) | verified | 720 | verified |
| changes, unhashed | 08:32 (latest) | verified | 363 | verified |
| outside, hashed | 08:18 (earlier) | verified | 10 | verified |
| changes, hashed | earlier | not found | 9 | history |
| changes, hashed | earlier | hash mismatch | 6 | history |
| changes, unhashed | earlier | not found | 6 | history |
| outside, unhashed | earlier | not found | 41 | history |
| changes, unhashed | latest | not found | 10 | recorded deletion |
| outside, unhashed | latest | not found | 19 | recorded deletion |
| box 1 reports | none | no command given | 18 | report |

So verified = 1128, history = 62, deletions = 29. The latest outside run's 19 facts name hand-over files in BRSF's `pending` folder that have since moved. I checked that they are absent from the monorepo clone (d604f795).

### N12. R1 report said that a fact the bridge finds is printed as verified. **Repaired.**

R1 report 1.3.0 §2 now reads: "Every fact the bridge verifies counts as verified, whatever run recorded it. Of the rest: a validator fact fails (its saved output is missing or changed); a changed path of an earlier run that the bridge cannot find, or whose recorded hash no longer matches, counts as history, the latest run deciding; a changed path of the latest run that the bridge cannot find counts as a recorded deletion."

This matches lines 216–220 of the release check and every row of the table above. The six found-with-a-changed-hash facts that N12 named now fall under "whose recorded hash no longer matches". The same sentence now stands in the release check's description and in R2 report 1.7.0 "Built".

I also tested the validator branch at HEAD. In copy pV I added one line to `validate_20261201T081855Z.txt` and rewrote the manifest first, so that only the evidence check could catch it. The output was `FAIL every recorded verification … UNVERIF. Run4_validate_20261201T081855Z_e13: hash mismatch …`, then `RELEASE CHECK: FAIL`. Those facts come from an earlier validate run (the 08:32 run is the latest), so "whatever run" holds.

### N13. Design §1 still showed the old "met" rule. **Repaired.**

- The sentence now reads "The repairs R1–R3 are typed as stories, so R1 and R2 count; R3, Cancelled, does not." This is true: all three carry `a backlog:Story`, R1 and R2 are InProgress, and R3 is Cancelled.
- The §1 filter block now carries the Cancelled exclusion in both branches. After whitespace normalisation, it appears word for word inside every one of the 24 deliverable-based stored queries (/tmp/rv8/s/chk.py).

### N14. R1 analysis said the verification states both Mission readings. **Repaired.**

§2.3 now ends with "The design's table states both readings (design, section 2)." The design §2 Mission row gives 15 and 14 (box 1 close). The register agrees: `Obs_4_Obj4_Mission_B1` = 14.0 at 06:34:32Z, and `Obs_Obj4v2_Mission_Q20261201082145_…` = 15.0.

### S-1. Analysis header only partly honoured. **Repaired, with a residue (observation T-1).**

The header now dates the whole analysis at 07:35 UTC, "its present tense, from section 1's 'What is measured today' on, is that moment's present". §1 is now covered. The residue is in T-1 below.

### S-2. Design header. **Partly repaired (observation, carried).**

The header now names analysis 1.3.0, which is in the tree, and says what 1.3.0 changed. It still does not say what 1.2.0 changed. That is a gap in the history, not a false claim.

### S-4. Hashes on outside facts. **Rewritten, but the new wording is false for six records. See defect N15.**

### R-3. "A changed path of an earlier run is history, whatever its hash says." **Repaired in the description and in R2 report 1.7.0.**

Both now state the rule above, which accounts for the 730 earlier-run changed paths that verify. One remnant is in a code comment, which is not on the brief's list of artifacts. See observation T-3.

### 1a. Claim-by-claim reading of the box's current artifacts

I read every sentence of:
- analysis 1.3.0;
- design 1.3.0;
- R1 report 1.3.0;
- R2 design 1.1.0;
- R2 report 1.7.0;
- the release check's description (lines 2–43).

I checked each one against the code, the register and git at HEAD.

Claims I checked and found true include:
- **The revision commits.** The five revision commits (086176c retraction, ae273c5 Scope, b5dc8e6 Goal, 7b4d395 Objective, 6d69184 Backlog) and 2c78dcb.
- **5bacc66.** It carries `Work-Item: Defect4_R2`. It changed the recorder from `sha_abs(fp) if os.path.isfile(fp)` to hashing validator facts only.
- **Nothing published was edited.** `committed_lost(origin/main v0.74.0, HEAD v0.75.0)` = 0, run with the framework's own function. 06f436a only appended.
- **The stored queries.**
  - All 28 `Obj4v2_*` objectives store exactly one query.
  - None names `measure_governance`.
  - All 28 equal the design §2 blocks after whitespace normalisation (0 differences).
- **The rebuilt objectives** keep their goal, metric, target, direction, baseline value and checkpoint through `prov:wasRevisionOf`. The only differing links are achievement status, producing stage and derivations.
- **The readings.**
  - The design §2 readings and the "last recorded" column: the 2026-11-09 observations, and the box 1 close observations at 06:34:32Z.
  - R1 report §1: Conf 35 on the first run (08:22), then 0 at 08:25 and 08:34; Outside 2, then 0.
- **The register and the release check from v0.75.0 on.** Register v0.75.0 already existed at 07:35 (added in ab8e480, 06:35Z), as the analysis header implies. The release check runs no probes, and `05-lineage/probes/` does not exist (analysis §5).
- **The controls and the facts they record.**
  - The three planned controls (`plannedInBox It4_8`, `WorkKind_Monitoring`) and the subjects of each run.
  - The validator output is saved only when there are findings. Only `validate_20261201T081855Z.txt` is in `release_facts/`.
  - `Run4_changes_20261201T082304Z_e48` is classed as history, and `…083221Z_e49` and `_e50` as recorded deletions (R2 report §4).
- **The 308-file obstacle** is in the register.
- **The guard has five files**: `.backlog-guard.json`, `.githooks/commit-msg`, `.githooks/pre-push`, the workflow file and `.claude/settings.json`.
- **The R2 report's runs reproduce.**
  - §1: c6842ca gives 1137 / 18 / 72 / 10, 411 files, PASS.
  - §4: d5498e6 gives 1134 / 18 / 27 / 58, 409 files, PASS.
  - The fact-classing lines of the code are the same at c6842ca and at HEAD, so the "Built" rule describes the code those runs used.
- **The new appended statements.** AC4_R1 → R1 report 1.3.0, AC4_R2 → R2 report 1.7.0, and Out4_Objective2 → design 1.3.0. All three files exist.

The table lists every claim I found false at HEAD, and every claim whose wording I flag.

| # | Artifact and place | Claim | What is true at HEAD | Present or dated | Finding |
|---|---|---|---|---|---|
| 1 | R1 report 1.3.0 §2, last sentence of the first paragraph | "The first recordings carry hashes on some changed paths (the changes facts of the 08:18 and 08:23 runs; the outside facts of the 08:18 run whose file existed)" | Of the changes facts, 367 of 370 at 08:18 and 368 of 371 at 08:23 carry a hash. Three in each run carry none: `03-tooling/release_check_v1_1_0.py`, `05-lineage/interactive_page_lineage_abox_v0_57_0.ttl` and `07-handover-inbox/pending/HANDOVER_to_BRSF_epic-closure-cascade_v1_0_0.md`. These are deleted paths: the old recorder hashed a path only when its file existed. The qualifier "whose file existed" is given to the outside facts only, so the sentence says that every changes fact of those runs carries a hash. Six records in the register contradict it. | Present: "carry" describes records in the register now | **Defect N15** |
| 2 | Design 1.3.0 §3, "Changes and outside facts carry no hash" bullet | "The first recordings … hashed some of them: the changes facts of the 08:18 and 08:23 runs, and the outside facts of the 08:18 run whose file existed." | Same six facts as row 1. The old recorder's rule (5bacc66 diff) was "every recorded path whose file existed", the same for both kinds. | Dated (08:18, 08:23), but false at its own date as well, so the date does not cover it (as the seventh review held for N14) | **Defect N15** |
| 3 | R1 analysis 1.3.0 header against §2.3, last sentence | The header says the present tense from §1 on is 07:35's present. §2.3 ends in the present tense: "The design's table states both readings." | Analysis 1.0.0 was committed at 07:34:55Z and design 1.0.0 at 07:37:50Z, so at 07:35 no design existed. Read under the header, the sentence is about a moment when it was not yet true. Read plainly, it is true today. §2.1's "R3, withdrawn (Cancelled) later the same day" also reaches past 07:35, though it says so. | True of the present; the header's blanket rule does not fit sentences added later | Observation T-1 |
| 4 | R1 report 1.3.0 §1, first sentence | "`backlog_run_measures_v1_1_0.py … --record OUT` ran once for each of the 28." | Conf, Contained, Product and Outside were read three times each (08:22, 08:25, 08:34), and twice before the build commit 2c78dcb (08:26:09Z). The same section reports "from the second run", so a reader is not misled. | Account of the build, disclosed in the same section | Observation T-2 |
| 5 | Release check, code comment at lines 195–198 (not the description) | "a changed path carries no hash …; A changed path of an earlier run is history: the latest run decides." | Changed paths of the 08:18 and 08:23 runs carry hashes, and 730 earlier-run changed paths are counted as verified. The description above it (lines 27–29) is now right; the comment still gives the pre-repair wording of R-3. | Present; outside the brief's list | Observation T-3 |
| 6 | Design 1.3.0 header | "It builds on the analysis `…_analysis_v1_3_0.md`." | The design was built at 07:37 on analysis 1.0.0. 1.3.0 is the current version, and the header does not say what design 1.2.0 changed. | Reference to the current version | Observation (S-2, carried) |

I found nothing false in R2 design 1.1.0. It is dated, its dated note holds, and the stage verifier gives 5 of 5. I also found nothing false in R2 report 1.7.0: both runs it names reproduce exactly at their commits.

## 2. The repairs

### R1: objectives measured by stored SPARQL queries (pcl:AC4_R1). **PASS**

- **Every live objective has a query.** All 28 `Obj4v2_*` objectives store exactly one SPARQL query, none names IPage's script, and each equals its block in design 1.3.0 §2.
- **Readings with the framework's runner.** I read all 28 live objectives with `backlog_run_measures_v1_1_0.py REGISTER --archive ARCHIVE --objective …` (/tmp/rv8/measures.txt):
  - Mission 15, X_Rules 1, X_Done 1, X_Order 1, X_Trace 1, X_Monitor 2, X_Packages 1, X_Sprints 1, X_Tasks 1, X_Review 1, X_TimeBox 1, X_Deploy 1;
  - A_Phases 3, A_Planning 4, A_Artifacts 2, Execution 14;
  - H_Epic, H_Archive, H_ProfileFormat, H_PageVersion and Handovers 0;
  - Lifecycle 0, Roadmap 1, Branches 0;
  - Conf, Contained, Product and Outside 0.

  Every reading equals design §2 and R1 report §1.
- **A planted fact moves the reading.**
  - In `pl1` I set Story4_D10 and Defect4_R2 to Done. X_Rules read 0 (from 1) and Mission 14 (from 15). R3 is Cancelled and is not counted.
  - In `pl2` I set Story4_D1 back to InProgress and added a deliverable with no story to Scope4. H_Epic read 1 (from 0) and Mission 17 (from 15, one for each fact).
- **Facts are recorded as evidence and checked by the framework's bridge.** The bridge pass holds at HEAD. A changed saved validator output fails it (pV).
- **No committed record edited.** `committed_lost` = 0.
- **A report made in the box records this.** R1 report 1.3.0 does, and the latest appended `satisfiedByArtifact` names it.

The criterion holds. N15 is a false sentence in the report, not a failure of the criterion.

### R2: the release check runs the framework's own checks (pcl:AC4_R2). **PASS**

| Part of the criterion | Result |
|---|---|
| Stages are audited by the framework's verifier and evidence by its bridge; IPage's own audits decide nothing | Holds. `backlog_evidence_bridge`, `backlog_pipeline_verify` and `backlog_archived_digest_check` come from the vendored 5.5.42. `digest_audit` and `evidence_audit` are not called anywhere in the release check. |
| One live version of every versioned file | Holds at HEAD. It will FAIL once this file is added, because `box4_8_review_v1_6_0.md` and `box4_8_review_v1_7_0.md` share a stem (the Q-7 pattern again). |
| Every check passes (the R3 exception is no longer used) | Holds: PASS, no FAIL lines. |
| Planted fault: a tampered stage digest | Re-planted at HEAD in `pA`: the Mission digest `caf1e639…` was changed to `0af1e639…`. Output: `FAIL every closed stage of Lineage04 still holds what it closed on (framework's pipeline verifier) -- not reproducing: Stage_Mission`, then `RELEASE CHECK: FAIL`. |
| Planted fault: a verified evidence file removed | Re-planted at HEAD in `pB`: `box4_1_D2_verification_v1_0_0.md` was removed. Output: `FAIL every recorded verification is checked by the framework's evidence bridge -- UNVERIF. Ev_4_Story4_D2: spec not found …`, then `RELEASE CHECK: FAIL`. |
| A verification report made in the box records this | R2 report 1.7.0, which the latest appended `satisfiedByArtifact` on AC4_R2 names. Its two runs reproduce exactly. |

### The Definition of Done pcl:DoD4 for R1 and R2

I ran DoD4_1 to DoD4_7, which are ASK queries, with rdflib (/tmp/rv8/s/dod.py).

| Criterion | At HEAD | R1 and R2 planted Done | Done, with evidence and an independent verifier |
|---|---|---|---|
| 1 evidence exists | holds | fires (owed at the close) | holds |
| 2 names its verifier | holds | fires (owed at the close) | holds |
| 3 verifier is not the builder | holds | holds | holds. It fires when the builder `Run4_Builder0` is planted as verifier. |
| 4 groomed before the box opened | holds | holds | holds. Refine4_R1_1 and Refine4_R2_1 are dated 06:46:29Z, before It4_8's start at 07:28:29Z. |
| 5 verification and validation tasks | holds | holds | holds |
| 6 criterion names its artifact | holds | holds | holds |
| 7 not measured by IPage's script | holds | holds | holds |
| 8 validator, no violation | `backlog_validate_v1_22_0.py`: 0 Violation, 201 Warning, CONFORMANT. `--validate-lineage Lineage04`: 0 Violation, 146 Warning, holds clean. | | |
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
| pcl:Obj4v2_Mission | 15 | Agrees. Scope4 has 20 deliverables. D1–D5 are met. D6–D19 and Del4_R1 are not: Del4_R1's only story, Defect4_R1, is InProgress. |
| pcl:Obj4v2_X_Rules | 1 | Agrees. Del4_D10 is served by Story4_D10 (Proposed), Defect4_R2 (InProgress) and Defect4_R3 (Cancelled, not counted). |
| pcl:Obj4v2_X_Done | 1 | Agrees. Del4_D16's only story, Story4_D16, is Proposed. |

The runner took each reading on register sha256 da6c115d4ff12b3bf3e2e37ff89f087a12fae02790ace4ff64ab7e47c5d630f5 and archive sha256 43a0c5839714c80a9e4fe31ee83840e4703bde2c3b0ae5d9c10f866fafedb070, as it prints.

## 4. New defects and observations

### Defects

**N15. R1 report 1.3.0 §2 and design 1.3.0 §3 say that every changes fact of the first two recordings carries a hash. Six do not.**
- **The text.**
  - R1 report: "The first recordings carry hashes on some changed paths (the changes facts of the 08:18 and 08:23 runs; the outside facts of the 08:18 run whose file existed); the later runs carry none."
  - Design: "The first recordings, before this was settled, hashed some of them: the changes facts of the 08:18 and 08:23 runs, and the outside facts of the 08:18 run whose file existed."
- **The facts.**
  - `Run4_changes_20261201T081855Z` has 370 facts, and 367 carry a hash. `Run4_changes_20261201T082304Z` has 371, and 368 carry a hash.
  - The three without a hash in each run are paths deleted since Lineage 4 opened: `03-tooling/release_check_v1_1_0.py`, `05-lineage/interactive_page_lineage_abox_v0_57_0.ttl` and `07-handover-inbox/pending/HANDOVER_to_BRSF_epic-closure-cascade_v1_0_0.md`.
  - The recorder before 5bacc66 hashed any recorded path whose file existed (`sha_abs(fp) if os.path.isfile(fp)`). That one rule explains both kinds:
    - outside facts at 08:18: 10 of 32 hashed, matching the files that existed in the monorepo at 08:18:55Z (/tmp/rv8/s/hash.py);
    - outside facts at 08:23: none of 19 hashed.
  - The six unhashed changes facts are the "changes, unhashed, earlier, not found → history" row of the table in section 1.
- **Why it is a defect.**
  - The report's "carry" is about records in the register now.
  - The design's dated sentence was false at its own date too.
  - This is the rewrite of the seventh review's S-4, so it is new text and not a carried observation.
- **Remedy.** One phrase in each artifact. For example: "The first recordings hashed every changed path whose file existed when it was recorded: all but three changes facts in each of the 08:18 and 08:23 runs (the three are deleted paths), 10 of the 32 outside facts at 08:18, and none of the 19 at 08:23; the later runs hash none." It needs no change to code, stored queries or readings.

### Observations (to the retrospective)

- **T-1. The analysis's blanket dating.** The header makes every present tense from §1 on mean 07:35. §2.3's corrected last sentence and §2.1's mention of R3's later withdrawal speak of what came after 07:35. Both are true today and neither misleads. A header that excepts corrected sentences, or a dated mark on each, would be exact.
- **T-2. R1 report §1, "ran once for each of the 28".** Four objectives were read three times. The section discloses the second reading, so nothing is hidden, but "first ran once for each" would be exact.
- **T-3. Code comment at release check lines 195–198.** It still reads "a changed path carries no hash" and "A changed path of an earlier run is history", which is the pre-repair wording of R-3. The description at the top of the file is right. The comment should follow it at the next change of the file.
- **Q-7 again.** This file, `box4_8_review_v1_7_0.md`, collides with `box4_8_review_v1_6_0.md`. The one-live-version check will FAIL until v1.6.0 leaves the tree.
- **Carried and still standing:**
  - S-2 (the design header still does not say what 1.2.0 changed) and S-3;
  - the fifth review's Q-5;
  - the earlier reviews' O-A to O-H, P-2, P-3 and Q-1.

  I did not repeat them.

## Verdict

**NOT CLOSEABLE.**

What holds:
- N12, N13 and N14 are repaired. S-1 and R-3 are repaired. S-2 is partly repaired, with no false claim left in it.
- The release check passes on a clean clone of HEAD with no FAIL line.
- Both planted faults of AC4_R2, and a changed validator output, fail it at HEAD.
- AC4_R1 and AC4_R2 hold on my own runs.
- DoD4 holds, or is owed only at the close (evidence and an independent verifier).
- The verifier reproduces 5 of 5 stages.
- The readings are Mission 15, X_Rules 1 and X_Done 1, and they agree with my own count.

Under IP-R13, one false claim about the present still stands:
- **N15** (from the S-4 rewrite): R1 report 1.3.0 §2 says that the changes facts of the 08:18 and 08:23 runs carry hashes, and design 1.3.0 §3 says that they were hashed. Six of them (three deleted paths in each run) carry none.

The remedy is one phrase in each of the two artifacts. No change to code, stored queries, register records or readings is needed. If the Owner reads this sentence as imperfect wording rather than a false claim, nothing else stands against closing, and every other finding goes to the retrospective.
