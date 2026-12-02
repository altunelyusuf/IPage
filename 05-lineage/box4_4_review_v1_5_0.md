# Box 4 of Lineage 4 — sixth independent review

Started 2026-12-02T15:17:33Z. Reviewer: Claude Opus 5.5 (claude-opus-5-5). I am a separate agent. I built nothing in this box and wrote none of the five earlier reviews.

**What I reviewed**
- HEAD 33caf29 on branch lineage4-work, with a clean working tree.
- Register 0.76.0, sha256 f93c625a…
- The framework is the vendored 5.5.52: validator 1.22.0, shapes 1.239.0, vocabulary 1.187.0.

**How I worked**
- Scratch work is in `/tmp/rv6_SaTgYa`, a new directory.
- Each release-check run used its own fresh clone of HEAD with the 8 IPage-v* tags copied in (`scripts/mk.sh`), and the command of item 1 (`scripts/rc.sh`).
- `scripts/ipshapes.py REG SHAPES PLANT` runs IPage's shapes 1.5.0 alone on the register plus one plant. It lists (focus, code, value).
- `scripts/fw.sh PLANT` runs the framework's validator on the register plus one plant (outputs in `comb/`).
- The plants are in `plants/`.

## 0. Are the earlier defects repaired? Can IPD_EVIDENCE, IPR_CARRY and check 5 be defeated?

**The earlier defects, with my own plants in the live register (Lineage 5)**

| Defect | My plant | Result |
|---|---|---|
| D1 | `live_d1n1`: a Done story S_D1 with a TestEvidence and an unhashed ArtifactEvidence | `('S_D1','IPD_EVIDENCE')`. Clone f1, full gate: `FAIL the register holds under IPage's own shapes` (check 10). Repaired. |
| N1 | `live_d1n1`: a Done task T_N1. Its only hashes sit on a ReleaseEvidence and a ReviewEvidence. | `('T_N1','IPD_EVIDENCE')`. Clone f1, check 10 FAIL. Repaired. |
| D1/N1, changed file | Clone f2: a Done Lineage 5 story with a TestEvidence and a hashed ArtifactEvidence on CHANGELOG_v1_9_0.md, then a line appended to that file | `FAIL every recorded verification ... -- UNVERIF. E_CFa: hash mismatch: recorded 67fabe7d2165314c, actual 0dd2aa0fdea87d66`. Repaired. |
| D2 | `live_d2n2`: carried work re-ranked, then re-planned after the review only into an earlier box that is still running | `('Crv','IPR_CARRY','S_D2')`. Clone f1, check 10 FAIL. Repaired. |
| N2 | `live_d2n2`: re-planned into a later box that is already Done | `('Crv','IPR_CARRY','S_N2')`. Clone f1, check 10 FAIL. Repaired. |
| M1, M2, K1, K2, O4 | Their probes, in my HEAD run (item 1) | All PASS. Repaired for the cases they name. |
| P1 | `r_p1`: an ArtifactEvidence naming README.md and VERSION.txt | `('E2','IPW_FORM')`. Repaired. |
| P2 | Clone f5: a hashed ArtifactEvidence names `box4_4_D17_2_design_v0_9_0.md`, which never existed | `FAIL every recorded verification ... -- UNVERIF. RV6_P2: artifact not found`. Repaired. |
| P2, variant | Clone f6: names `box4_4_brief_v1_4_0.txt`, which is in git history, with a hash it never had | check 5 FAIL. Repaired. |
| Q1/Q3 | `r_q1`: a review for Bx0 that closes Bx1 and flags SC | `('Rq','IPW_FORM')` and `('Rq','IPR_CARRY','SC')`. Repaired. |
| Q2 | `r_q2`: the reviewed box has a second start, 1900-01-01, and the work is re-planned into an earlier running box | `('Bx1','IPW_FORM')`. Repaired. |
| — | Times written without a zone (`u7`, `u8`, `u9`) | Refused (`IPW_FORM`, `IPR_CARRY`). rdflib compares such times; no opening here. |

**Does IPW_FORM remove the class of fault?** No.

IPW_FORM's shapes find their records by class (`sh:targetClass`). IPR_CARRY finds a review by `a backlog:SprintReviewCeremony`, and IPR_NOREVIEW finds a box by an asserted `hasState backlog:Done`. The framework reads the same properties on any node, whatever its class:
- R1 discounts a member flagged by any `?cv closesIteration $this ; flagsForCarryOver ?m` (shapes 1.239.0, lines 7391–7452).
- ContainerShape compares the asserted state with the derived state only when a state is asserted (line 257).
- No shape of the framework requires a node with `closesIteration` or `flagsForCarryOver` to be a review: `grep closesIteration` finds only IterationNotCleanedShape and R1.
- IPage's shapes run with no vocabulary and no inference (release check line 417). A score typed `backlog:WSJFScore` or `backlog:RICEScore`, or not typed, is therefore not a target of FormScoreShape.

**Cases that get through**

Each was planted in the live register of a copy with a base plan and a package for its box, so that IPP_BASEPLAN and IPP_PACKAGE are met.

| # | What the record does while the fault stands | IPage's shapes | Framework (diff of Violation lines against a control) |
|---|---|---|---|
| **U1** | Box Bx1 of Lineage 5 is Done. Its typed review Rv names Bx1 and closes the Done story Sd. It has no `closesIteration` and no flags. An untyped node X has `closesIteration Bx1 ; flagsForCarryOver SC`. SC is never re-ranked or re-planned. | `u1b`: `conforms True []`. IPR_CARRY never targets X, IPW_FORM does not see it, and IPR_NOREVIEW is met by Rv. | `u1b` against `u1okb` (the same box, with a proper review that flags SC, a new score and a new plan): **no Violation is in u1b alone**. Against `u1none` (no X): the line `Bx1 L1: a container's asserted state disagrees with the state derived from its members` disappears, so X closes the box. Against `u0` (X typed as a review): X's three L1 lines and IPW_FORM appear. **Gets through.** Clone f4, full gate: `PASS every recorded verification ...` and `PASS the register holds under IPage's own shapes`. The only FAIL is check 4, from the bare planted records (72 completeness Violations, none on X, SC's carry-over or Bx1's state). |
| **U3** | SC is flagged by a proper review and re-planned into a later box. Its "re-rank" is one score with two `scoredAt` values: 2026-11-01, before the review, and 2026-11-26. The score is typed `backlog:WSJFScore` (`u3`) or not typed (`u3untyped`). | `u3` and `u3untyped`: `conforms True []`. The control `u3ctl`, typed `PriorityScore`: `('Sc','IPW_FORM')`. | `u3` against `u3single` (one time): no difference. `u3untyped` has fewer Violations than `u3single`: an untyped score is not asked for a method or components. **Gets through.** This is the fifth review's Q2 class (two values), on a property IPW_FORM says it pins. |
| **U5** | Box By of Lineage 5 asserts no state. Its only member is Done, so R1 derives Done. No review names it. | `u5`: `conforms True []`. The control `u5D`, with `hasState Done`: `('By','IPR_NOREVIEW')`. | `u5` against `u5D`: nothing in `u5` alone. Its only line on By is `L1: a container must have exactly one string identifier`. FormIterationShape pins `hasState` to at most one, not at least one. **Gets through.** |
| — | A Done story with no `belongsToLineage`, a member of a Lineage 5 box, with unhashed evidence (`u4`) | Not targeted by IPD_EVIDENCE | Refused: `Sn L2: this work item or container belongs to no lineage`. Caught. |
| — | Carried work re-planned into a Package of the same lineage that is Proposed and has no start (`u6`) | Accepted by IPR_CARRY: its `?it2` is not required to be an Iteration | Refused: `Pe L1: what a planning event is planned into is an iteration.` Caught. |
| — | An evidence path that is a directory, or that lies outside the workspace | — | The bridge reports `not found` or `lies outside the workspace` (`check_artifact`, lines 101–116), and check 5 counts that line as a failure. Caught. |

## 1. The release check on a clean clone of HEAD

`cd /tmp/rv6_SaTgYa/clean && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest`

- It ran in 4m27s and exited 0.
- It printed **62 PASS lines and no FAIL line**, then `RELEASE CHECK: PASS`.
- Among them: `PASS every recorded verification ... -- 3571 verified, 52 report(s) ..., 26 recorded deletion(s), 190 fact(s) of earlier runs moved on since, 5 evidence file(s) replaced by a newer version`.

## 2. My own faults (each in its own clone, full release check, at most two at once)

| Story | Clone | Fault | Result |
|---|---|---|---|
| D10_3 | f3 (live register) | Lineage 5 set `LS_InProgress`, and Lineage 4's `governsLineage` reduced to Lineage 6 | `FAIL the register conforms to the framework's shapes -- results : 5 Violation`. Among them: `Lineage05 L1: this lineage and another are both active ... and nothing connects them`. `RELEASE CHECK: FAIL`. Caught. The positive control, Lineage 5 in progress with the governing link kept (validator only), has no concurrency line. |
| D16_2 | f1, f2, f5, f6 (live register) | D1, N1, a changed file, P2 and its history variant | Check 10 or check 5 FAIL, then `RELEASE CHECK: FAIL`. Caught. |
| D17_2 | f1 (live register) | D2, N2 | Check 10 FAIL (IPR_CARRY). Caught. |
| D17_2 | f4 (live register) | U1 and U5 | Checks 5 and 10 PASS. **Not caught** (check 4 fails only on the bare records). |

## 3. False claims in the nine artifacts and in checks 11 and 12

**Checked and true**
- The vendored copy equals the published 5adf478 ("v5.5.52 public distribution"): `diff -rq` of 01–03 is empty, and VERSION.txt is the same.
- The guard, both hooks, the CI workflow and `.claude/settings.json` name 5_5_52.
- The tool changes 5.5.49 → 5.5.52 listed in the D10_3 analysis match `diff` of the tooling folders. The changelog entries (CT-S29, CT-S30, CT-S31, the four-file rule of practice guide 1.2.1) are as stated.
- The dated counts are true: 62 PASS matches D16_2 §14 and D17_2 §11.
- The D10_3 artifacts and check 11 hold no false claim.

**False today**
- **"IPW_FORM pins every property the rules read …, a score's time …, a review closing only the box it is for"**
  - Where it stands: release check, description of check 12. The same claim is in:
    - the D16_2 design, "IPW_FORM now pins every property the two rules and check 5 read";
    - the D17_2 analysis, row 4, "The records it reads are pinned by rule IPW_FORM … a review … closes only that box";
    - the D17_2 design, "a score has at most one time".
  - Why it is false: a node that is not typed as a review closes a box and flags work (U1). A WSJF, RICE or untyped score carries two times (U3).
- **D17_2 analysis, row 4, and the D17_2 design's IPR_CARRY bullet.** They say that work a review flags for carry-over must be re-ranked and re-planned into a later box. This is false for U1 and U3.
- **D17_2 analysis, row 3.** It says a closed box that no review names is left to IPR_NOREVIEW, which refuses it. This is false for a box whose Done state is derived but not asserted (U5).
- **D16_2 analysis, paragraph on boxes.** It says "a box is Done only when every member not carried over by its review is Done". This is false: a member flagged by any node with `closesIteration` is discounted (U1).

## 4. What the framework already refuses (shapes 1.239.0)

- **D16, rows 1–3: true.**
  - EvidenceBoundDoneShape (line 567) and ItemCompletenessLinkageShape (line 1210) target WorkItem.
  - Their words are at lines 572, 1224 and 1246.
- **D16, row 4: true.**
  - The framework part: `check_artifact` compares one `hasArtifactPath` and only on ArtifactEvidence.
  - IPage's part holds for the evidence plants of item 0.
- **D17, rows 1–2: true.** See lines 5273–5325.
- **D17, row 3.**
  - The framework part is true: no rule refuses a closed box with no review.
  - IPage's part is incomplete (U5).
- **D17, row 4.**
  - The framework part is true: line 2972 is advisory.
  - IPage's part is incomplete (U1, U3).

## 5. The criteria, from my own runs (on the HEAD clone)

**The framework's tools**
- Validator on the register: `results : 0 Violation, 275 Warning`, `VERDICT : CONFORMANT`, exit 0.
- `--validate-lineage Lineage04`: `counts : 0 Violation, 217 Warning`, `holds clean under CURRENT, live shapes`, exit 0.
- Order check: `VERDICT : PASS`, exit 0. The three stories are disclosed as `PLANNED_LATE … 7f284bc < … 6baf2fc`.
- The archive under the framework's archive shapes: `0 violation(s)`, `VERDICT : CONFORMANT`.
- The release check reports `Lineage02/03/04 holds clean`.

**The acceptance criteria**
- **AC4_D10_3: holds.** It holds on items 1, 2 (f3) and 3, and X_Rules reads 0 on the Done copy.
- **AC4_D16_2: holds.** Every fault I planted is refused: D1, N1, a changed file, P1, P2 and its variant, and a missing lineage. The register passes, and X_Done reads 0 on the Done copy.
- **AC4_D17_2: does not hold in full.**
  - Work flagged for carry-over that is not re-ranked and re-planned gets through: U1, U3.
  - A box that closes with no review gets through: U5.

**The Definition of Done**
- **DoD4.** The ASK queries DoD4_1–7 on the register are all false, so they hold.
- On the Done copy (2ee8fd84…):
  - DoD4_3–7 are false, so they hold.
  - DoD4_1 and DoD4_2 are true. The stories have no `hasEvidence` or `verifiedBy` yet. These are owed by the close.
- DoD4_8 holds (0 Violation). DoD4_9 holds on HEAD.
- Each criterion's `satisfiedByArtifact` names its verification report.

## 6. The readings

`python3 -I backlog_run_measures_v1_1_0.py <register> --archive 05-lineage/archive/interactive_page_lineage_abox_archive_v1_3_0.ttl --objective <O>`

| Objective | Register (f93c625a…) | Copy with the three stories Done (2ee8fd84…) |
|---|---|---|
| Obj4v2_X_Rules | 1 | 0 |
| Obj4v2_X_Done | 1 | 0 |
| Obj4v2_X_Review | 1 | 0 |
| Obj4v2_A_Phases | 2 | 0 |
| Obj4v2_Execution | 11 | 8 |
| Obj4v2_Mission | 10 | 7 |

## Defects

- **U1 (D17_2: criterion; the IPW_FORM claim in check 12's description and in the D16_2 and D17_2 analyses and designs; D16_2 analysis on boxes).**
  - What is wrong: a node that is not typed SprintReviewCeremony, carrying `closesIteration` and `flagsForCarryOver`, closes a box under the framework's R1. Neither IPR_CARRY nor IPW_FORM targets it, so the flagged work is never re-ranked or re-planned.
  - Evidence: `u1b` against `u1okb`, `u1none` and `u0`; clone f4, where checks 5 and 10 PASS.
  - Possible remedy:
    - IPW_FORM targets `sh:targetSubjectsOf backlog:closesIteration, backlog:flagsForCarryOver` and requires `sh:class`, or an exact type, SprintReviewCeremony.
    - IPR_CARRY targets subjects of `flagsForCarryOver` whatever their type.
    - Add a probe.
- **U3 (D17_2: criterion; the "a score's time" claim).**
  - What is wrong: FormScoreShape targets only `backlog:PriorityScore`, without the vocabulary's subclasses. A WSJFScore, a RICEScore or an untyped score with two `scoredAt` values meets IPR_CARRY's re-rank. One of the values may be before the review.
  - Evidence: `u3` and `u3untyped` against `u3ctl`; the framework adds nothing (`u3` against `u3single`).
  - Possible remedy:
    - Target `sh:targetObjectsOf backlog:hasPriorityScore` (or `targetSubjectsOf scoredAt`).
    - Require one typed time.
    - Add a probe.
- **U5 (D17_2: criterion; D17_2 analysis, row 3).**
  - What is wrong: IPR_NOREVIEW reads only an asserted `hasState Done`. A box whose state is not asserted is derived Done by R1, has no review, and nothing refuses it. IPW_FORM pins a box's state to at most one, not exactly one.
  - Evidence: `u5` against `u5D`; clone f4.
  - Possible remedy:
    - IPW_FORM requires `hasState` minCount 1 on a box of a governed lineage, or IPR_NOREVIEW also targets a box whose members derive Done.
    - Add a probe.

## Observations

- **O1.** Earlier observations, not re-tested and still open:
  - check 5 bridges only the live register (fifth review, O3);
  - future-dated scores, and a plan into a box the story never joins (fourth review, O1);
  - the gate does not itself confirm that the guard, the hooks and CI read 5.5.52 (fourth review, O3).
- **O2.** IPR_CARRY does not require its later box to be an Iteration (`u6`). The framework refuses that case, so nothing gets through. A type condition would make the rule stand alone.
- **O3.** Validating the register together with the archive gives 2 Violations: `Lineage02 G162` and `Lineage06 RNP_LINEAGE_NOPKG`.
  - The same 2 appear under 5.5.49, so they are older than this box.
  - The gate judges the archive by the framework's archive shapes (CONFORMANT) and by each lineage's holds-clean line. AC4_D10_3 holds on those.
- **O4.** The published framework is now at 5.5.53 and beyond. AC4_D10_3 names 5.5.52.

## Verdict

**NOT CLOSEABLE.** Under IP-R13:

- AC4_D17_2 does not hold in full (U1, U3, U5).
- The false claims listed in item 3 stand in check 12's description and in the D16_2 and D17_2 analyses and designs.
- AC4_D10_3 and AC4_D16_2 hold.

Finished 2026-12-02T16:03:20Z
