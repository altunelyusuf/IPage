# Box 8 of Lineage 4: sixth independent review

Started: 2026-12-01T10:42:31Z (UTC). Reviewer: Claude Opus 5.5 (claude-opus-5-5). I did not build this box and I wrote none of the first five reviews.

I read branch lineage4-work at 9264db8, which holds the frozen brief v1.5.0. The files I read were:
- register v0.75.0, sha256 96fb9263…ee65362;
- archive v1.2.0, sha256 43a0c583…b070;
- the vendored framework 5.5.42.

I made every run on clean clones under /tmp/rv6:
- `c` is HEAD;
- `d` is d5498e6, used to check the report's own run;
- `p_tam` holds a tampered saved output;
- `sib` holds the framework as a sibling clone;
- `pl` holds the planted registers.

The outputs are in /tmp/rv6/rc_*.txt.

## 1. The defects and observations of the fifth review

**The release check on a clean clone of HEAD.** I ran `ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_4_0.py --write-manifest`, which took 1 min 55 s.
- **FAIL lines: none.** All 15 checks pass, and the result is `RELEASE CHECK: PASS`.
- The evidence line reads: 1131 verified, 18 reports, 28 recorded deletions, and 60 facts of earlier runs that have moved on since.
- The manifest holds 409 files.

I took my own count from the framework's evidence bridge (`backlog_evidence_bridge_v1_1_0.py`), run on the tree and on the monorepo clone. It agrees with every figure:
- **1131 verified:** 361 + 361 + 364 changes facts, 10 outside facts and 35 validator facts.
- **28 deletions:** 9 changes facts and 19 outside facts, all from the 08:32 run, which is the latest.
- **60 history:** 6 + 3 and 7 + 3 changes facts from the 08:18 and 08:23 runs, and 22 + 19 outside facts from the same two runs.

### N6. R2 report 1.4.0 §4 said that no fact named the removed outputs. **Repaired.**

R2 report 1.5.0 §4 now says three things:
- "named by no validator fact";
- that `Run4_changes_20261201T082304Z_e48` (hashed) and `Run4_changes_20261201T083221Z_e49`/`_e50` (unhashed) name the two files;
- that e48 counts as history, and e49 and e50 count as recorded deletions.

The register agrees. It holds e48 at line 7479 with a hash, and e49 and e50 at lines 7905–7906 with no hash. The 08:32 run is the latest changes run. Under the current code, e48 counts as history and e49 and e50 count as deletions.

The report's own run on d5498e6 prints "1134 verified … 27 recorded deletion(s), 58 fact(s) of earlier runs". My clean clone of d5498e6 (`/tmp/rv6/rc_d549.txt`) prints exactly that line, with `RELEASE CHECK: PASS` and 409 files.

I also checked the fault the report plants, a line added to `validate_20261201T081855Z.txt`. It still fails at HEAD (copy p_tam): `UNVERIF. Run4_validate_20261201T081855Z_e25: hash mismatch: recorded 8543076b3bce26dd, actual 77a0167b28f3edb0`, then `RELEASE CHECK: FAIL`.

### N7. The release check's description said the framework is read from a sibling clone. **Repaired.**

- **The text.** Lines 17–18 now read: "BRSF_ROOT or, without it, from the vendored copy (packages/backlog-roadmap-framework-v*, the newest; from 1.4.0 a sibling clone is not read)".
- **The code.** `brsf()` (lines 55–60) does exactly this.
- **The FAIL message** at line 181 now reads "no vendored framework and no BRSF_ROOT".
- **Evidence (copy sib).** I moved the vendored framework to a sibling directory, `/tmp/rv6/sib/backlog-roadmap-framework`. The check printed `FAIL the register conforms (backlog framework found) -- no vendored framework and no BRSF_ROOT` and `FAIL the framework's evidence and digest checks ran -- no vendored framework and no BRSF_ROOT`, then `RELEASE CHECK: FAIL`. That is the behaviour the description states.

### Q-6. "Recorded deletions" were mostly facts of earlier runs. **Repaired.**

- **The code.** Lines 218 and 219 are swapped (commit d5498e6). A changes or outside fact of an earlier run is now taken as history before the deletion test is reached.
- **The count.** The deletions now hold only facts of the latest run: 28, all from 08:32, as my count above shows.
- **Pass and fail are unchanged.**
- **A consequence elsewhere.** The swap made a sentence of R1 report 1.1.0 false. See N8.

### Q-8. The design of R1 no longer described the recorder. **Repaired where it was named.**

Design 1.1.0 §3 now describes the recorder as built:
- facts are linked by `prov:wasGeneratedBy`;
- a SHA-256 is kept only on validator facts;
- the output is saved only when there are findings;
- the first two recordings hashed the changed paths.

All 28 query blocks of §2 are identical to the stored `backlog:hasMeasurementQuery` values after whitespace normalisation (`/tmp/rv6`, a script comparing each one).

§1 was not brought to what was built. See N9.

### Q-9. The release check's numbered list was stale. **Repaired.**

Item 4 now reads: "the register conforms to the backlog framework's shapes, and every lineage of it with a stage output holds clean under them". That matches lines 180–188, which run the validator on the register alone and run `--validate-lineage` on Lineage02, 03 and 04 over the register and archive together.

### 1a. Claim-by-claim reading of the box's current artifacts

The table below lists every claim I found false at HEAD. Claims I checked and found true are not listed. Among them:
- the five commits of the revision;
- 0 statements lost against origin/main, which I checked with `committed_lost` from `backlog_box_step_v3_11_0.py`;
- the three planned controls (`plannedInBox It4_8`, `WorkKind_Monitoring`);
- the work guard's five files;
- the 308-file impediment Imp_4_4, which was raised and then resolved;
- the 28 rebuilt objectives keeping their goal, metric, target, direction, baseline and checkpoint (`prov:wasRevisionOf`), whose only differing link is O-E's `metricMovableBy`;
- 28 first observations, with Conf, Contained, Product and Outside observed three times each;
- the runner refusing when no run exists (`REFUSED: … returns 0 row(s)`);
- the placeholder line in the first validate output;
- the archived digest check (Lineage 2 reproduces; Lineage 3 is in the baseline).

| # | Artifact and place | Claim | What is true at HEAD | Present or dated | Finding |
|---|---|---|---|---|---|
| 1 | R1 verification 1.1.0 §2, last sentence | "A changed path it cannot find is printed as a recorded deletion; a fact of an earlier run is printed as history." | Since d5498e6, a changed path of an earlier run that cannot be found prints as history (54 such facts), not as a deletion. A validator fact of an earlier run is never history: it verifies or it fails. A found fact of an earlier run prints as verified. | Present, undated | **Defect N8** |
| 2 | R1 design 1.1.0 §1 | "A deliverable is met when at least one story satisfies it and every story that satisfies it is Done. The repairs R1–R3 are typed as stories, so they count." The SPARQL filter that follows has no Cancelled exclusion. | Every stored query excludes Cancelled stories (§2 of the same file). R3 is Cancelled and does not count. Planted case: with Story4_D10 and R2 Done, X_Rules reads 0 although R3 is not Done. | Present (1.1.0 says it describes what was built) | **Defect N9** |
| 3 | R1 analysis 1.1.0 §2.1 | "so D10 is met only when D10, R2 and R3 are all Done. That is the true condition today" | Same as row 2: D10 is met when D10 and R2 are Done. | Present ("today") | **Defect N9** |
| 4 | R1 verification 1.1.0 §3, note | "its deliverable is met only when every story serving it is Done … That is the rule of the design." | R3 serves D10, is Cancelled, and is not required. The reading (1) is right, but the rule stated is not the one built. | Present | **Defect N9** |
| 5 | R1 verification 1.1.0, "How it was built" | "each carries the stored SPARQL query designed in `box4_8_R1_design_v1_0_0.md`" | Design 1.0.0 has no Cancelled filter in any query (`git show 8a2ba66^:…`, 0 matches). The stored queries all carry one (the first review's O11). | Account of the build, undated | **Defect N9** |
| 6 | Register, `pcl:Out4_Objective2` note appended in 8a2ba66 | design 1.1.0 "describes what was built and copies each stored query from the register" | The copying holds. "Describes what was built" fails for §1 (row 2). | Present | **Defect N9** |
| 7 | R1 analysis 1.1.0 §3 | "The route is asked of BRSF in the hand-over … The design proceeds so the queries are ready to append once the route exists." | The hand-over was withdrawn (Ontologies d604f795; register `Prop4_BRSF_QueryReplace`, "Withdrawn"). The queries were never appended: new objectives carry them (IP-R15). Analysis 1.1.0 was written in 1263c35, after both. | Present, undated | **Defect N10** |
| 8 | R1 analysis 1.1.0 §4 | "The build is blocked until BRSF offers a way to give a released objective a new query." | The build was done in 2c78dcb, by the stage revision, before 1.1.0 was written. Imp_4_3 was resolved at 08:25:49Z. | Present, undated | **Defect N10** |
| 9 | R2 verification 1.5.0, paragraph before §1 | "Every run below is of the release check at commit c6842ca" | §4 holds runs on d5498e6, as the report's own opening says. | Present (about the report itself) | **Defect N11** |
| 10 | R2 design 1.0.0 §3 | Lineage 4's verifier "fails Scope, Goal, Objective and Backlog … R3, waiting on BRSF … the release itself stays held until R3 is Done" | All five stages reproduce. R3 is Cancelled. | Dated: the design names the files it read (`release_check_v1_3_0.py`, no longer in the tree) and was written before IP-R15 | Observation R-5 |
| 11 | Release check docstring (lines 28–30) and R2 report 1.5.0 "Built" | "a changed path of an earlier run is history, whatever its hash says" | True as a pass/fail rule. As a count it is loose: 722 changed paths of earlier runs still print as verified. Only the 60 unfound ones count as history. | Present | Observation R-3 |

## 2. The repairs

### R1: objectives measured by stored SPARQL queries (pcl:AC4_R1). **PASS**

- **Every live objective has a query.** All 28 `Obj4v2_*` objectives store a SPARQL query, and none names IPage's script. Each query matches the copy in design 1.1.0 §2.
- **Readings with the framework's runner.** `backlog_run_measures_v1_1_0.py REGISTER --archive ARCHIVE --objective …` gave, on ten objectives: Mission 15, X_Rules 1, X_Done 1, Conf 0, Contained 0, Product 0, Outside 0, X_Monitor 2, A_Planning 4, Execution 14. These are the readings that design 1.1.0 and the earlier reviews give.
- **Planted facts move the readings** (scratch registers in /tmp/rv6/pl, read by the runner):

  | Plant | X_Rules | X_Done | Mission |
  |---|---|---|---|
  | Story4_D10 set to Done | 1 | 1 | 15 |
  | Story4_D10 and Defect4_R2 set to Done | 0 | 1 | 14 |
  | Story4_D16 set to Done | 1 | 0 | 14 |

  Each moves as its metric defines. The second row is also the evidence for N9.
- **Facts held in files.** The facts are recorded with their run, checked by the bridge and counted by the queries. With the validate runs removed, the runner refuses Conf rather than print 0.
- **No committed record edited.** `committed_lost(origin/main v0.74.0, HEAD v0.75.0)` returns 0.

### R2: the release check runs the framework's own checks (pcl:AC4_R2). **PASS**

| Part of the criterion | Result |
|---|---|
| Stages are audited by the framework's verifier and evidence by its bridge, and IPage's own audits decide nothing | Holds. The bridge, `backlog_pipeline_verify` and `backlog_archived_digest_check` come from the vendored framework. `digest_audit` and `evidence_audit` are not called. |
| One live version of every versioned file | Holds at HEAD. It will fail once this file is added: `box4_8_review_v1_4_0.md` and `box4_8_review_v1_5_0.md` share a stem (the fifth review's Q-7 pattern). |
| Every check passes | Holds at HEAD: PASS, no FAIL lines. |
| Planted fault: a verified evidence file changed | Caught (p_tam): a hash mismatch, then FAIL. |
| Planted fault: a tampered stage digest | Not re-planted. The verifier at HEAD reproduces all five digests (below). This code path has not changed since the runs of the earlier reviews, which caught this fault. |
| A verification report made in the box records this | R2 report 1.5.0, the one the register's latest correction on AC4_R2 names. One sentence in it is false (N11). |

### The Definition of Done pcl:DoD4 for R1 and R2

I ran DoD4_1 to DoD4_7, which are ASK queries, with rdflib, in four states: at HEAD; with R1 and R2 set to Done; with evidence and an independent verifier added, as the close would add them; and with the builder `Run_4_8_Builder` planted as verifier.

| Criterion | At HEAD | R1 and R2 Done | Done, with evidence and verifier |
|---|---|---|---|
| 1 evidence exists | holds | fires (owed at the close) | holds |
| 2 names its verifier | holds | fires (owed at the close) | holds |
| 3 verifier is not the builder | holds | holds | holds. It fires when the builder is planted as verifier. |
| 4 groomed before the box opened | holds | holds | holds. Refine4_R1_1 and Refine4_R2_1 are dated 06:46:29Z, before the box start at 07:28:29Z. |
| 5 verification and validation tasks | holds | holds | holds |
| 6 criterion names its artifact | holds | holds | holds |
| 7 not measured by IPage's script | holds | holds | holds |
| 8 validator, no violation | `backlog_validate_v1_22_0.py`: 0 Violation, 201 Warning, CONFORMANT. `--validate-lineage Lineage04`: 0 Violation, 146 Warning, holds clean. | | |
| 9 release check passes | PASS on the clean clone of HEAD. | | |

The verifier `backlog_pipeline_verify_v1_15_0.py REGISTER ARCHIVE --lineage Lineage04` reproduces 5 of 5 stage digests (Mission caf1e639…, Scope 95c45412…, Goal a93ca7bd…, Objective 25fefa94…, Backlog 211bb5f0…). VERDICT PASS.

## 3. The readings

| Objective | Reading (framework's runner) | My own check |
|---|---|---|
| pcl:Obj4v2_Mission | 15 | Agrees. I counted with rdflib, Stories only, with Cancelled stories excluded, as the stored query does. Scope4 has 20 deliverables. The 15 not met are D6 to D19, and Del4_R1, whose only story R1 is InProgress. |
| pcl:Obj4v2_X_Rules | 1 | Agrees. Del4_D10 is served by Story4_D10 (Proposed), Defect4_R2 (InProgress) and Defect4_R3 (Cancelled, so not counted). |
| pcl:Obj4v2_X_Done | 1 | Agrees. Del4_D16's only story, Story4_D16, is Proposed. |

The runner took each reading on register sha256 96fb92637f91baaa3bb083eaa34c0efc918445433ff781fdc79ec47a3ee65362 and archive sha256 43a0c5839714c80a9e4fe31ee83840e4703bde2c3b0ae5d9c10f866fafedb070, as it prints.

## 4. New defects and observations

### Defects

**N8. R1 report 1.1.0 describes how the release check prints facts of earlier runs as it worked before the Q-6 repair.**
- **The text** (§2, last sentence): "A changed path it cannot find is printed as a recorded deletion; a fact of an earlier run is printed as history."
- **The code since d5498e6** (lines 216–220):
  - a changed path of an earlier run that is not found is history (line 218);
  - only a changed path of the latest run is a deletion (line 219);
  - a validator fact of any run verifies or fails;
  - a found fact of any run is verified.
- **Evidence.** At HEAD, 54 not-found changed paths of the 08:18 and 08:23 runs (6 + 7 changes, 22 + 19 outside) print as history, not as deletions. 35 validator facts and 722 found changed paths of earlier runs print as verified, not as history.
- **Why it was missed.** The Q-6 repair corrected the release check's description and R2 report 1.5.0, but not R1's report, which states the same rule.
- **Remedy.** One sentence that gives the rule as the docstring now states it.

**N9. Three artifacts and one register note state a "met" rule that counts Cancelled stories. The built queries do not count them.**
- **The places:**
  - design 1.1.0 §1 (rule, SPARQL filter, "R1–R3 … count");
  - analysis 1.1.0 §2.1 ("D10 is met only when D10, R2 and R3 are all Done. That is the true condition today");
  - R1 report 1.1.0 §3 note ("met only when every story serving it is Done … the rule of the design") and its "How it was built" ("the stored SPARQL query designed in `box4_8_R1_design_v1_0_0.md`", whose queries have no Cancelled filter);
  - the register note on `pcl:Out4_Objective2` (8a2ba66), which says design 1.1.0 "describes what was built".
- **Evidence.** All 28 stored queries carry `FILTER NOT EXISTS { … backlog:hasState backlog:Cancelled }` in both branches. With Story4_D10 and Defect4_R2 set to Done and R3 left Cancelled, the runner reads X_Rules 0 and Mission 14. Under the stated rule, D10 would still be unmet.
- **History.** The first review raised the design's missing filter (O11), and the second review raised the analysis sentence (O-F). Both were classed as observations. Under this brief's rule, a claim about the present that is false is a defect. The analysis sentence says "today", and design 1.1.0 says it is as built.
- **Remedy.**
  - In design §1, add "and is not Cancelled" to the rule and the filter, and drop R3 from "count".
  - Correct the analysis and report sentences the same way.
  - Append a correction to the Out4_Objective2 note, or let the corrected design make it true.

**N10. R1 analysis 1.1.0 still says the build waits on BRSF.**
- **The text:**
  - §3: "The route is asked of BRSF in the hand-over … The design proceeds so the queries are ready to append once the route exists".
  - §4: "The build is blocked until BRSF offers a way to give a released objective a new query."
- **The facts:**
  - The hand-over was withdrawn (Ontologies d604f795; `pcl:Prop4_BRSF_QueryReplace` "Withdrawn … before the framework answered").
  - Imp_4_3 was resolved at 08:25:49Z by `Mth_RedoInOrder`.
  - The queries were never appended to the released objectives: 28 new objectives carry them, by the stage revision of IP-R15 (7b4d395).
  - Analysis 1.1.0 was written in 1263c35 (12:05 +0300), after all of these (11:14–11:26 +0300). It does not mark §3 or §4 as the state before the build.
- **Remedy.** A dated line in §5 saying that §3 and §4 describe the state before IP-R15, and that the build went by the stage revision. The second review's O-F carried the §4 sentence as an observation.

**N11. R2 report 1.5.0 says every run in it was made at c6842ca, and §4 was not.**
- **The text** (paragraph before §1): "Every run below is of the release check at commit c6842ca".
- **The facts.** §4's two runs are on d5498e6, as the report's own opening paragraph says. The report contradicts itself. The sentence was already false in 1.4.0, whose §4 ran on 1c14db2.
- **Remedy.** Say "Every run of sections 1 to 3a".

### Observations (to the retrospective)

- **R-1. Design 1.1.0 §1–§2 wording.**
  - The heading "The 24 queries over register records" stands over 28 query blocks.
  - "The queries sum the weights … with `VALUES (?d ?w)`" is not true of Mission, Lifecycle, Roadmap, Branches or the four fact queries.

  Both are imprecise rather than false in substance.
- **R-2. The planned control's label still names the first recorder's filter.** `pcl:Ctl4_8_Outside` reads "commits naming IPage". From the 08:23 run on, the recorder counts only commits IPage's session authored, and R1 report §1 records the correction. The label was not corrected.
- **R-3. The evidence line's "fact(s) of earlier runs moved on since" counts only the unfound ones.** A found changed path of an earlier run is counted as verified (722 at HEAD). The docstring's "is history, whatever its hash says" is right for pass and fail but loose for the counts.
- **R-4. R2 report 1.5.0's opening** attributes sections 2 to 3a to c6842ca and leaves §1 unnamed, although §1 is the c6842ca run (1137 verified, 411 files, the same as in 1.3.0). 1.4.0 said "1 to 3a".
- **R-5. R2 design 1.0.0 is a dated pre-build account.**
  - It names `release_check_v1_3_0.py` and says R3 waits on BRSF and four stages fail. Both are no longer so.
  - It is dated by what it read, so this is not a defect.
  - A one-line note that R3 was withdrawn and every stage reproduces would help a reader.
- **Q-7 again.** This file, `box4_8_review_v1_5_0.md`, collides with `box4_8_review_v1_4_0.md`. The one-live-version check will FAIL until v1.4.0 leaves the tree.
- **Carried and still standing:**
  - the fifth review's Q-5 (AC4_D10 and AC4_D16 still end with "measure_governance reads … as 0");
  - the earlier reviews' O-A to O-H, P-2, P-3 and Q-1.

  I did not repeat them.

## Verdict

**NOT CLOSEABLE.**

- N6, N7, Q-6, Q-8 (where named) and Q-9 are repaired.
- The release check passes on a clean clone of HEAD with no FAIL line.
- AC4_R1 and AC4_R2 hold on my own runs.
- DoD4 holds, or is owed only at the close (evidence and an independent verifier).
- The readings are Mission 15, X_Rules 1 and X_Done 1, and they agree with my own count.

Under IP-R13, false claims about the present still stand:
- **N8:** R1 report 1.1.0 gives the old rule for deletions and history.
- **N9:** design 1.1.0 §1, analysis 1.1.0 §2.1, R1 report 1.1.0 and the Out4_Objective2 note state a "met" rule that counts Cancelled stories, unlike every built query.
- **N10:** analysis 1.1.0 §3 and §4 say that the build waits on a BRSF route, which was withdrawn and not used.
- **N11:** R2 report 1.5.0 says that every run in it was made at c6842ca.

Each needs a sentence-level correction to an artifact, or a dated note. None needs a change to code, queries or readings.
