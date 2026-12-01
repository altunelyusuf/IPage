# Box 8 of Lineage 4: second independent review

Started: 2026-12-01T09:10:31Z (UTC). Reviewer: Claude Opus 5.5 (claude-opus-5-5). This is a fresh session: it did not build the box and did not write the first review.
Read on branch lineage4-work at 20d4b75 (the frozen brief v1.1.0), with register v0.75.0, archive v1.2.0 and the vendored framework 5.5.42. The published register was read from origin/main 55ce527. All scratch work is in /tmp/rv2 (a clone, four release-check copies and planted registers).

## 0. The repairs made after the first review (commit 1263c35; report 0ac4e0f)

### Defects

| First review | Status | What I found |
|---|---|---|
| **D1.** R2 is recorded as pursuing X_Done | **Partly repaired. Still open for R3 and IA_3.** | **R2 itself.** The correction is appended (`Defect4_R2 pursuesObjective Obj4v2_X_Rules`, `Obj4v2_X_Rules metricMovableBy Defect4_R2`, and a comment saying the X_Done links are wrong). R2 really does serve Del4_D10, and Obj4v2_X_Rules counts that deliverable. But the wrong statement `Defect4_R2 pursuesObjective Obj4v2_X_Done` is still in the data, and only the comment disowns it (see O-A). **R3 and IA_3.** The first review named the same wrong link on R3 and in the impact statement of CR_3. Neither was corrected, and neither carries a comment. `Defect4_R3 pursuesObjective Obj4v2_X_Done` (line 6581) was newly asserted in 7b4d395 (git blame), after R3 had been withdrawn in d5bfbda. `IA_3 hasImpactStatement` still says "serves objective Obj4_X_Done". These false statements still stand (defect N2). |
| **D2.** "The release check runs the probes" (R1 analysis) | **Repaired.** | In analysis 1.1.0, §2.1 now says no re-check exists, and §5 states the correction and its consequence. I confirmed that `05-lineage/probes/` does not exist and that no probe step is in `release_check_v1_4_0.py`. Each gate story D7–D19 has a criterion that asks for a planted-fault probe, as §2.1 says. The missing re-check is carried to the retrospective as a finding. No register record exists for it yet; one is owed at the close. |
| **D3.** "SHA-256 where the file exists" and "recorded deletions" | **Repaired in the two places named. Carried as a finding for the remaining wording.** | R1 report 1.1.0 §2 and the release check's docstring and comment now describe the recorder as it is. The register confirms this: changed-path facts carry hashes only in the 08:18 and 08:23 runs (366 and 367 of them) and none in 08:32. Validator facts are hashed. Still left: the design `box4_8_R1_design_v1_0_0.md` §3 still says "for a file that exists, `hasArtifactSHA256`" and "linked from the run by `backlog:hasEvidence`". Neither is what was built: the runs link by `prov:wasGeneratedBy`, and 0 runs carry `hasEvidence`. All 28 objectives cite this design as their source. The printed label "recorded deletion(s)" also stayed. My plant shows it still counts as a "recorded deletion" a file that existed when it was recorded (see §1, R2, plant B). I rate these as observations (O-B, O-C), not false claims about what the code does, because the docstring now states the behaviour truly. |

### Observations

| First review | Status |
|---|---|
| O1 (18 box-1 reports bound by nothing) | Answered in writing. R2 report 1.2.0 §1 now states the limit and says it goes to the retrospective. Carried. |
| O2 (AC4_R2 stale) | Answered. The 1.2.0 artifact is appended, and a comment explains that the R3 exception is no longer used. The old `satisfiedByArtifact …v1_0_0.md` stays, and the resolver accepts it as a superseded version. |
| O3 (Scope4 and the goals produced by retracted outputs) | Not answered. Carried. Still true: `Scope4 producedByStage Out4_Scope3`, 28 goals on `Out4_Goal2`, and Out4_Scope4 and Out4_Goal3 produce nothing. |
| O4 (tooling in the Objective-stage commit) | History. Carried. |
| O5 (commits named in words) | Carried. |
| O6 (rationales not carried over) | Not answered. Carried. |
| O7 (Mission is not the sum of its children; `metricMovableBy` omits R1) | Not answered. Carried. The asymmetry is now plain: the correction added R2 to X_Rules' `metricMovableBy`, but R1, the only repair that moves Mission directly (15 → 14), is still missing from Mission's list. |
| O8 (partial planting) | Not answered in the report. My plants cover the three objectives the close owes (§4). |
| O9 (counts do not reproduce) | Answered. Report 1.2.0 states 1137 / 18 / 72 / 10 and 411 files. I reproduced exactly these on a clone at 0ac4e0f. |
| O10 (two achievement statuses on the withdrawn objectives) | Not answered. Carried. All 28 withdrawn objectives still have both Ach_Pending and Ach_Withdrawn. |
| O11 (design queries differ from the stored ones) | Not answered. Carried; see also O-B. |
| O12 (AC4_R3 names a file never made) | Not answered. Carried. The resolver still reports 1 unresolved (AC4_R3). |
| O13 (G136 on the two plans) | Carried. It still fires on Plan_4_8_Defect4_R1 and Plan_4_8_Defect4_R2. |

## 1. The repairs

### R1: objectives measured by stored SPARQL queries (AC4_R1). **PASS**

What I checked:
- **The runner.** I ran the framework's runner (`backlog_run_measures_v1_1_0.py`, with the archive) on all 28 live objectives (`Obj4v2_*`, each Ach_Pending, none withdrawn). Each read its stored SELECT query: Execution 14, A_Phases 3, A_Planning 4, A_Artifacts 2, X_Monitor 2, the ten other X_ objectives 1 each, Roadmap 1, Mission 15, and 0 for Branches, Conf, Contained, Product, Outside, Lifecycle, Handovers and the four H_ objectives. No live query names a script.
- **Plants.** I planted facts in copies of the register (`/tmp/rv2/plant.py`, states changed and re-read with the runner):

| Planted | Mission | X_Rules | X_Done | Execution |
|---|---|---|---|---|
| none | 15 | 1 | 1 | 14 |
| R1 Done | 14 | 1 | 1 | 14 |
| R2 Done | 15 | 1 | 1 | 14 |
| Story4_D10 Done | 15 | 1 | 1 | 14 |
| Story4_D10 and R2 Done | 14 | 0 | 1 | 13 |
| as above, R3 set back to Proposed | 15 | 1 | 1 | 14 |
| Story4_D16 Done | 14 | 1 | 0 | 13 |
| R1 and R2 Done | 14 | 1 | 1 | 14 |

  Every reading moves as the query defines. Two things follow. First, the Cancelled filter works: R3 counts only when it is not Cancelled. Second, R2 moves X_Rules only together with Story4_D10, and never moves X_Done.
- **Facts held in files.** The validator facts carry a SHA-256 and are checked by the framework's evidence bridge. Run directly, the bridge gives 1129 VERIFIED; the hashless changed paths read "artifact exists (no hash recorded to compare)". Changed paths are facts of git, not delivered files, as R1 report §2 now says.
- **Nothing published is gone or changed.** The box tool's own `committed_lost` (published v0.74.0 against the current register) finds 0. A plain triple diff finds 10 differences, all on exempt predicates: 7 status values and 3 version-header triples. Since the first review (11a7ca7 to HEAD), nothing has been removed from the register; 7 statements were appended. Since the box opened (1dec3af to HEAD), the only removed statements are 5 status values.

### R2: the release check runs the framework's own checks (AC4_R2). **FAIL at HEAD, PASS at 0ac4e0f**

What I checked (release check run with `--write-manifest`, `ONTOLOGIES_ROOT=/home/claude/ontologies`):
- **On a clone at HEAD (20d4b75): RELEASE CHECK: FAIL.** The failing line is `FAIL one live version of every versioned file -- 05-lineage: box4_8_brief_v1_0_0.txt, box4_8_brief_v1_1_0.txt`. Every other line passes. The criterion requires "every versioned file has one live version", so it does not hold on the tree as it stands (defect N1).
- **On a clone at 0ac4e0f** (the commit of report 1.2.0): PASS. The evidence line reads 1137 verified, 18 reports, 72 recorded deletions and 10 earlier facts; 411 files. This is the same as the report.
- **On HEAD with the old brief removed** (copy `c_base`): PASS, with the same counts.
- **Plant A, an objective's target changed** (Obj4v2_X_Done target 0 → 1, copy `c_tgt`): FAIL. The validator reports 2 violations (L1: target equals baseline; L3: met while every movable item is Proposed), and Lineage04 no longer holds clean. The fault is caught. The framework's pipeline verifier did not see it, though: the Objective stage still "reproduces" (O-D).
- **Plant B, a box-8 file removed** (`box4_8_R2_design_v1_0_0.md`, recorded hashless in the 08:32 changes run; copy `c_del`): **PASS**. The bridge counts it as one more "recorded deletion" (73), and its two hashed earlier-run facts become "history" (12). The release check does not catch this fault (O-C).
- **IPage's own audits.** `evidence_audit` and `digest_audit` are not called. The self-tests of IPage's measurement scripts still run, but they decide no lineage criterion.

## 2. The stage revision SRev4_4 (ruling IP-R15)

The framework's rules for a StageRevision (Standard v1.169.0, §2.5c-xxi-h) hold:
- **Retraction before rebuild.** 086176c holds only the ruling, the revision and the four `outputRetracted true` statements (`retractsOutput` Out4_Scope3, Out4_Goal2, Out4_Objective and Out4_Backlog). Then d5bfbda withdrew the proposals and R3.
- **Each stage in its own commit.** ae273c5 Scope, b5dc8e6 Goal, 7b4d395 Objective, 6d69184 Backlog.
- **Each rebuilt output consumes the last unretracted one.** Out4_Scope4 consumes Out4_Mission, Out4_Goal3 consumes Out4_Scope4, Out4_Objective2 consumes Out4_Goal3, and Out4_Backlog2 consumes Out4_Objective2.
- **Items re-enter by admission.** All 33 epics, stories and defects of Lineage 4 are `admittedByOutput Out4_Backlog2`; none is missing and none is extra.
- **Not from the Mission stage, and decided by the Owner.** `revisesFromStage Stage_Scope`; `decidedBy Owner`.
- **The framework's verifier** (`--lineage Lineage04`): 5 of 5 stage outputs reproduce. VERDICT PASS.
- **The rebuilt objectives keep what they replace.** I compared all 28 `wasRevisionOf` pairs on goal, metric, target value, direction, baseline, scope, checkpoint, measurement kind and `metricMovableBy` (leaving out the R2 link appended after the review). There are 0 differences, and the `wasDerivedFrom` trees map one to one.
- **One change after sealing.** In 1263c35, `Obj4v2_X_Rules metricMovableBy Defect4_R2` was appended to an objective of the sealed Objective stage. The verifier does not see it, and no change record carries it (O-E).

O3, O4, O5 and O6 from the first review still apply.

## 3. The Definition of Done DoD4 for R1 and R2

Both repairs are InProgress. I set them to Done in a copy and ran the DoD's own ASK queries.

| Criterion | R1 | R2 | What I checked |
|---|---|---|---|
| 1 evidence exists | owed at close | owed at close | no `hasEvidence` yet; the ASK fires when they are set to Done |
| 2 names its verifier | owed at close | owed at close | no `verifiedBy` yet; same as criterion 1 |
| 3 verifier is not builder | holds now | holds now | the builder is Run_4_8_Builder; both reviews are by other sessions; must hold when `verifiedBy` is written |
| 4 groomed before box opened | holds | holds | Refine4_R1_1 and Refine4_R2_1 groom It4_8 at 06:46:29Z; the box started at 07:28:29Z |
| 5 verification and validation tasks | holds | holds | Plan_4_8_* produce Task_Verification and Task_Validation (R1 also Analysis, Design, Implementation; R2 also Design, Implementation, Integration) |
| 6 criterion names its artifact | holds | holds | the framework's resolver resolves AC4_R1 and AC4_R2 |
| 7 not measured by IPage's script | holds | holds | no `measuredWithTool` on AC4_R1 or AC4_R2 |
| 8 validator, no violation | holds | holds | `backlog_validate_v1_22_0.py`: 0 Violation, 201 Warning; CONFORMANT |
| 9 release check passes | **fails at HEAD** | **fails at HEAD** | FAIL on one live version (N1); PASS at 0ac4e0f |

Two warnings fall on these items: "every acceptance criterion … reads as an enumeration of files" on Defect4_R1 and Defect4_R2, and G136 on T_4_Defect4_R1_Validation and T_4_Defect4_R2_Validation (no executor brief recorded). Both are advisories.

## 4. The readings

| Objective | Number (framework's runner) | What I observed |
|---|---|---|
| pcl:Obj4v2_Mission | 15 | **Agrees with my own count.** I counted without SPARQL, from `Scope4 requiresDeliverable`. Of 20 deliverables, 15 are not met: D6–D19 have open stories, and Del4_R1's only story, R1, is InProgress. D1–D5 are met (their stories are Done). It reads 14 with R1 Done, and 15 with R2 Done alone. |
| pcl:Obj4v2_X_Rules | 1 | **Agrees.** Del4_D10 is satisfied by Story4_D10 (Proposed), Defect4_R2 (InProgress) and Defect4_R3 (Cancelled, so not counted). It is not met. It reads 0 only when both Story4_D10 and R2 are Done. |
| pcl:Obj4v2_X_Done | 1 | **Agrees.** Del4_D16's only story, Story4_D16, is Proposed. R2 cannot move it (R2 Done gives 1); Story4_D16 Done gives 0. |

## 5. Defects and observations

### Defects

**N1. The release check fails on the tree as it stands, so AC4_R2 and DoD4_9 do not hold at HEAD.**
- Evidence: on a clean clone at 20d4b75, `release_check_v1_4_0.py --write-manifest` prints `FAIL one live version of every versioned file -- 05-lineage: box4_8_brief_v1_0_0.txt, box4_8_brief_v1_1_0.txt` and `RELEASE CHECK: FAIL`.
- Cause: commit 20d4b75 added brief v1.1.0 beside v1.0.0.
- The same collision will follow from this review file: `box4_8_review_v1_0_0.md` and `box4_8_review_v1_1_0.md`.
- Precedent: R2 itself removed box 1's older brief and review (f7fd915).
- Report 1.2.0's PASS was true at its own commit, but the release that carries the repair must pass.

**N2. D1 is only partly corrected: false links on R3 and IA_3 still stand.**
- `pcl:Defect4_R3 backlog:pursuesObjective pcl:Obj4v2_X_Done` (line 6581). It was asserted in 7b4d395, after R3's withdrawal in d5bfbda.
- `pcl:IA_3 backlog:hasImpactStatement "… serves objective Obj4_X_Done …"`.
- The first review named both. The correction of 1263c35 covers only R2, and its comment does not mention R3 or IA_3.
- R3 is Cancelled, so no reading depends on it. But the brief and IP-R13 leave no room for a false claim left standing.

### Observations (to the retrospective)

- **O-A. R2's wrong link stays as data.** `Defect4_R2 pursuesObjective Obj4v2_X_Done` is still asserted; only a comment disowns it. A tool that follows `pursuesObjective` to write one closing observation per objective (the close-by-links practice) will owe an X_Done reading for R2. The framework has no record that retracts a single link. The statement was never published, so `committed_lost` would not have refused its removal. Removing it would still have conflicted with IPage's append-only practice inside the box.
- **O-B. The design was not brought to what was built.** `box4_8_R1_design_v1_0_0.md` §3 says changed paths carry a hash when the file exists, and that runs link evidence by `hasEvidence`. §4 says the queries are "appended" once BRSF gives a route. What was built: changed paths have no hash, runs link by `prov:wasGeneratedBy`, and the objectives were rebuilt by a stage revision. All 28 objectives cite this design as the source of their query (see also O11).
- **O-C. "Recorded deletion" still covers removals made after recording.** Plant B: removing the R2 design, a file present when it was recorded, passes the release check as a "recorded deletion". The docstring now says this, but the printed label and R2 report 1.2.0 (line 16: "a path recorded with no hash as a recorded deletion") read as if each such path were a deletion recorded at the time. Once R1 and R2 carry `hasEvidence`, their own reports will be bound by the bridge. Until then, any box-8 artifact can disappear with the release check passing (the manifest is rewritten first).
- **O-D. The pipeline verifier does not see a changed objective target** (plant A). Only the validator caught it. This is a property of the framework's digest table v5, not of this box.
- **O-E. A link appended to a sealed objective with no change record.** `Obj4v2_X_Rules metricMovableBy Defect4_R2` (1263c35) changes Objective-stage content after Out4_Objective2 sealed. The verifier still reproduces, so the digest does not cover it. It is a correct link, but it entered with no change request.
- **O-F. Stale statements in analysis 1.1.0.** The analysis was reissued after R3's withdrawal and the stage revision, yet it still says:
  - "D10 is met only when D10, R2 and R3 are all Done. That is the true condition today". This is wrong: R3 is Cancelled and the query excludes it, as the plant shows.
  - "The build is blocked until BRSF offers a way". The stage revision cleared that.
  
  §5 corrects only the probe sentence.
- **O-G. Story4_D6's criterion still names IPage's script** ("When measure_governance is run, Then Roadmap reads 0"). DoD4_7 forbids it. That story is not in this box, but R1's purpose is that nothing in Lineage 4 is measured by that script.
- **O-H. No retrospective records yet.** The findings carried "to the retrospective" (D2's lost re-check, O1's 18 unbound reports, and those above) exist only in markdown. They are owed as register records at the close.

## Verdict

**NOT CLOSEABLE.**

Under IP-R13 a box is closeable when every story's criterion holds and no false claim stands. Two things stop it now:
- **N1:** AC4_R2 and DoD4_9 fail on the tree at HEAD, because of the one-live-version check.
- **N2:** the false objective links that the first review named on R3 and IA_3 still stand, uncorrected.

Everything else checks out:
- AC4_R1 holds.
- The stage revision follows the framework's rules.
- The three readings agree with my own counts: Mission 15, X_Rules 1, X_Done 1.
- D2 is repaired, and D3 is repaired where it was named.

Both remedies are small: leave one live version of the brief and of the review, and append corrections for R3 and IA_3. The observations go to the retrospective.
