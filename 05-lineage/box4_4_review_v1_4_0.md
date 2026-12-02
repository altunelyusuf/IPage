# Box 4 of Lineage 4 — fifth independent review

Started 2026-12-02T14:10:43Z. Reviewer: Claude Opus 5.5 (claude-opus-5-5). I am a separate agent. I built nothing in this box and wrote none of the four earlier reviews.

Reviewed: HEAD 069426c on branch lineage4-work, with a clean working tree. The register is 0.76.0, sha256 f93c625a…

Scratch work is in `/tmp/rv5_9e3c2355`, a new directory. `/tmp/rv5` already existed and is not mine, so I did not touch it. Each release-check run used its own fresh clone of HEAD with the 8 IPage-v* tags copied in (`mk.sh`), and the command of item 1. Plants are the live register plus one appended snippet (`scripts/gen.py`, `scripts/genq.py`). `scripts/ipshapes.py` runs IPage's shapes 1.5.0 alone and lists each result as (focus, code, value). The framework is the vendored 5.5.52 (validator 1.22.0, shapes 1.239.0).

## 0. Are the earlier defects repaired? Can IPD_EVIDENCE, IPR_CARRY and check 5 be defeated?

**The earlier defects, tested with my own plants in the live register (Lineage 5)**

| Defect | My plant | Result |
|---|---|---|
| D1 | `a_d1`: a Done story whose evidence is an unhashed ArtifactEvidence and a ReviewEvidence | `('S_D1','IPD_EVIDENCE')` — repaired |
| D1 | `a_task`: a Done task whose only evidence is a TestEvidence | `('T1','IPD_EVIDENCE')` — repaired |
| N1 | `a_n1`: the hash sits on a ReviewEvidence | `('S_N1','IPD_EVIDENCE')` — repaired |
| N1 | `a_n1rel`: the hash sits on a ReleaseEvidence | `('S_N1r','IPD_EVIDENCE')` — repaired |
| D1/N1, changed file | clone `cf`: a Done story with a TestEvidence and a single-path hashed ArtifactEvidence on CHANGELOG_v1_8_0.md, then a line added to that file. Full gate run. | `FAIL every recorded verification ... -- UNVERIF. E_CFb: hash mismatch` — repaired for a single path |
| D2 | `b_d2`: carried work re-ranked, then re-planned after the review only into an earlier box that is still running | `('Rev','IPR_CARRY','SC')` — repaired. Clone `lf` (full gate): `FAIL the register holds under IPage's own shapes` |
| N2 | `b_n2`: re-planned into a later box that is already Done | `('Rev','IPR_CARRY','SC')` — repaired |
| M1, M2, K1, K2, O4 | Their probes, in my HEAD run | `PASS ... D16_testartifact as a failure`, `... D16_borrowrun ...`, `... D16_borrowname ...`, `... D16_history_ok as history`, the D17_carry_* probes and D16_unrelatedhash/attestingonly — repaired for the cases they name |

**Cases that get through**

| # | What the record does while the fault stands | Result |
|---|---|---|
| **P1** | One hashed ArtifactEvidence names two paths, `VERSION.txt` and `04-documentation/CHANGELOG_v1_9_0.md`, with the hash of VERSION.txt. CHANGELOG_v1_9_0.md is then changed. | IPD_EVIDENCE accepts it (`a_p1`: `conforms True`). The bridge reads only one path (`g.value`) and prints `VERIFIED E_P1b artifact exists and hash matches` three times out of three. **Gets through.** Clone `p1d` (on Done Story4_D5): `PASS every recorded verification ...`, `RELEASE CHECK: PASS` (56 PASS). Clone `p1l` (on a Done Lineage 5 story): checks 5 and 10 PASS. Its only FAIL is check 4, with 22 completeness violations of the bare story. |
| **P2** | A hashed ArtifactEvidence names `05-lineage/box4_4_D16_2_verification_v0_1_0.md`, a file that never existed, with a zero hash. A newer version of that name exists. | IPD_EVIDENCE accepts it (`a_p2`). The bridge prints `artifact not found`. Check 5's "replaced by a newer version" exemption applies to an item's evidence, so it counts the file as replaced. **Gets through.** Clone `p2d`: `... 6 evidence file(s) replaced by a newer version`, `RELEASE CHECK: PASS` (56 PASS). |
| **Q1** | Review R2 names an older box (`ceremonyFor BxZ`, started 2026-11-01). It also closes the reviewed box Bx1 (`closesIteration Bx1`, started 2026-11-20) and flags SC. SC is re-planned into Bx0, a running box that started on 2026-11-10, before Bx1. A second review names Bx1 and closes a story. | Not refused by IPage's shapes. IPR_CARRY measures "later" from R2's `ceremonyFor`, but the framework's R1 and IterationNotCleanedShape read `closesIteration`. The control `q0` (one review naming Bx1 and closing it) is refused by IPR_CARRY. The framework adds no violation on the split, only the bare records' completeness lines (diff against `q3x`). **Gets through.** |
| **Q3** | As Q1, but R2's `ceremonyFor` is a Lineage 4 box (`It4_3`). SC is never re-ranked and never re-planned. | Not refused by IPage's shapes: IPR_CARRY does not target the review at all. The framework accepts the box as Done: Bx1's "asserted state disagrees" violation, present in `q3x`, disappears. It adds only G167 (no work kind) and G170 (review before its control run), which are obligations of any real review. **Gets through.** |
| **Q2** | The reviewed box records two `iterationStart` values, the real one and 1900-01-01. Carried work is re-planned into an earlier box that is still running. | Not refused by IPR_CARRY (`b_twostart`). The vocabulary declares `iterationStart` FunctionalProperty, but no shape enforces it, and the validator names no violation on the second start. **Gets through.** |
| — | A review holds two `heldAt` values, and the score is dated before the real one (`b_twoheld`) | Refused by IPR_CARRY. The framework's maxCount 1 also refuses it. |
| — | A box is Cancelled or Suspended after it started, with a member in progress and no review (`b_cancel`, `b_suspend`) | Refused by the framework (`L1: this container asserts Cancelled with no dissolution behind it`, and the asserted-versus-derived rule). Dissolution remains possible (O2). |

## 1. The release check on a clean clone of HEAD

`cd /tmp/rv5_9e3c2355/head && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest`

- It ran in 4m09s and exited 0.
- It printed 56 PASS lines and **no FAIL line**, then `RELEASE CHECK: PASS`.
- Among them: `PASS every recorded verification ... -- 3571 verified, 52 report(s) ..., 26 recorded deletion(s), 190 fact(s) of earlier runs moved on since, 5 evidence file(s) replaced by a newer version`.

## 2. My own faults (each in its own clone, full release check)

| Story | Clone | Fault | Result |
|---|---|---|---|
| D10_3 | f10 | Only the validator file of 5.5.52 deleted, so the gate falls back to 5.5.49's validator | `FAIL the framework's concurrency rule accepts the planted governed pair`, `RELEASE CHECK: FAIL` — caught |
| D16_2 | lf (live register) | `a_d1` and `a_task` on Lineage 5 | `FAIL the register holds under IPage's own shapes` (IPD_EVIDENCE on S_D1 and T1) — caught |
| D16_2 | cf (live register) | changed file behind a single-path hashed ArtifactEvidence | check 5 FAIL — caught |
| D16_2 | p1d, p2d (live register) | P1, P2 | `RELEASE CHECK: PASS` — **not caught** |
| D17_2 | lf (live register) | `b_d2` | check 10 FAIL (IPR_CARRY) — caught |
| D17_2 | plants q1, q3, b_twostart | Q1, Q3, Q2 | not refused by IPage's shapes or the framework — **not caught** |

## 3. False claims in the nine artifacts and in checks 11 and 12

**Checked and true**

- The vendored copy is identical to the published 5adf478 ("v5.5.52 public distribution"): `diff -rq` of 01–03 is empty, and VERSION.txt is the same.
- The guard, both hooks, the CI workflow and `.claude/settings.json` name 5_5_52.
- The dated run counts are true: 56 PASS matches D16_2 verification §11, and the check 5 counts match.
- The framework texts quoted in the analyses exist in shapes 1.239.0 (lines 2972, 5273, 5309, 257).
- I found no false claim in the D10_3 artifacts, in check 11, or in check 12's own text.

**False today**

- **D16_2 analysis, row 4.** It says: "With it, IPage's release check, which reads the bridge on the register (check 5), fails on a changed file." This is false for P1 (p1d: `RELEASE CHECK: PASS` with CHANGELOG_v1_9_0.md changed).
- **D16_2 design.** It says: "So a hash on `ArtifactEvidence` is what lets the bridge find a later change to the file and check 5 fail on it." This is false for an ArtifactEvidence that names more than one path (P1). The bridge compares one path only.
- **D17_2 analysis, row 4, and the D17_2 design's IPR_CARRY bullet.** They say that for each story a review flags for carry-over there must be a re-rank and a re-plan into a box later than the reviewed box. This is false when:
  - the flagging review's `ceremonyFor` is not the box it closes (Q1, Q3);
  - the reviewed box records two starts (Q2).

## 4. What the framework already refuses (shapes 1.239.0)

- **D16 rows 1–3: true.**
  - EvidenceBoundDoneShape targets WorkItem, with both L2 messages.
  - ItemCompletenessLinkageShape gives the L2 and L3 refusals.
  - A Done task is refused on its own evidence (`a_task`).
- **D16, the paragraph on boxes: true.** A box is not a WorkItem (Iteration ⊂ WorkItemContainer). Its state is derived by R1 and compared by ContainerShape.
  - R1 discounts members flagged by any review that has `closesIteration` on the box, not only by the box's own review. That is the opening Q3 uses.
- **D16 row 4.**
  - The framework part is true: only `check_artifact` compares a hash, and it reads a single `hasArtifactPath`.
  - IPage's part is incomplete (P1, P2).
- **D17 rows 1–3: true.** IterationNotCleanedShape keys on `closesIteration`. SprintReviewCeremonyShape has its four L1 rules. No rule refuses a closed box with no review.
- **D17 row 4.**
  - The framework part is true: it is advisory only.
  - IPage's rule keys on `ceremonyFor`, and no framework rule ties `closesIteration` to `ceremonyFor` (grep: `closesIteration` appears only in IterationNotCleanedShape and R1). Hence Q1 and Q3.

## 5. The criteria, from my own runs

- **Framework runs on the HEAD clone.**
  - Validator: `results : 0 Violation, 275 Warning`, `VERDICT : CONFORMANT`, exit 0.
  - `--validate-lineage Lineage04`: `counts : 0 Violation, 217 Warning`, `holds clean under CURRENT, live shapes`, exit 0.
  - Order check: `VERDICT : PASS`, exit 0, with the three stories disclosed `PLANNED_LATE ... 7f284bc < ... 6baf2fc`.
- **AC4_D10_3: holds.** The copy is the published one, and the guard, hooks and CI read it. The register is conformant, and Lineage04 holds clean. The governed-pair probe passes, and the f10 fault is caught. X_Rules reads 0 on the Done copy.
- **AC4_D16_2: does not hold in full.** It holds for the cases in item 0. It fails for:
  - a changed file behind a multi-path hashed record (P1);
  - evidence naming a missing file, which check 5 accepts as "replaced" (P2).
  
  In both cases the whole gate passes.
- **AC4_D17_2: does not hold in full.** Work flagged for carry-over is not re-ranked or not planned into a later box, and nothing refuses it (Q1, Q2, Q3).
- **DoD4.** The ASK queries DoD4_1–7 on the register are all false (they hold).
  - On the Done copy (ad0b308a…), DoD4_3–7 are false (hold).
  - DoD4_1 and DoD4_2 are true: the stories have no `hasEvidence` or `verifiedBy` yet. These are owed by the close.
  - DoD4_8 holds (0 Violation). DoD4_9 holds on HEAD.
  - Each criterion's `satisfiedByArtifact` names its verification report.

## 6. The readings

`python3 -I backlog_run_measures_v1_1_0.py <register> --archive 05-lineage/archive/interactive_page_lineage_abox_archive_v1_3_0.ttl --objective <O>`

| Objective | Register (f93c625a…) | Copy with the three stories Done (ad0b308a…) |
|---|---|---|
| Obj4v2_X_Rules | 1 | 0 |
| Obj4v2_X_Done | 1 | 0 |
| Obj4v2_X_Review | 1 | 0 |
| Obj4v2_A_Phases | 2 | 0 |
| Obj4v2_Execution | 11 | 8 |
| Obj4v2_Mission | 10 | 7 |

## Defects

- **P1 (D16_2: criterion; analysis row 4; design).** A hashed ArtifactEvidence can name several paths. IPD_EVIDENCE accepts it for each path, but the bridge (`g.value(ev, hasArtifactPath)`) checks only one, so a change to another path goes unfound.
  - **Evidence:** p1d, `RELEASE CHECK: PASS` with the file changed.
  - **Possible remedy:** IPD_EVIDENCE refuses an ArtifactEvidence with more than one path or hash; add a probe.
- **P2 (D16_2: criterion).** Check 5's "replaced by a newer version" exemption is open to an item's own evidence. Evidence naming a file that never existed passes as long as a higher version of the name exists.
  - **Evidence:** p2d, `6 evidence file(s) replaced`, `RELEASE CHECK: PASS`.
  - This goes beyond the fourth review's O2 (a deleted file): here nothing ever matched the record.
  - **Possible remedy:** deny the exemption to `item_ev`, as already done for history and deletion, or require the path in git history with the recorded hash; add a probe.
- **Q1/Q3 (D17_2: criterion; analysis row 4; design).** IPR_CARRY reads the review's `ceremonyFor`. The framework's box closing (R1, IterationNotCleanedShape) reads `closesIteration`, and nothing ties the two together. A review that closes box X but names another box escapes IPR_CARRY, or is judged against the wrong box.
  - **Evidence:** plants q1 and q3, not refused, against the control q0, which is refused.
  - **Possible remedy:** IPR_CARRY keys on `closesIteration` (or both), and an IPage rule requires `closesIteration` = `ceremonyFor`; add two probes.
- **Q2 (D17_2: criterion).** A reviewed box with two `iterationStart` values lets an earlier, running box count as later.
  - **Evidence:** plant b_twostart, not refused. The validator does not enforce the vocabulary's FunctionalProperty.
  - **Possible remedy:** IPage rule maxCount 1 on `iterationStart` for governed boxes (or compare with the latest start); a probe.

## Observations

- **O1.** The fourth review's O1 cases (future-dated scores, a plan into a box the story never joins, a review held before its box started, a string `heldAt`) and its O3 (the gate does not itself confirm that the guard, hooks and CI read 5.5.52) were not re-tested and are not repaired. They go to the retrospective.
- **O2.** A box ended by dissolution (`dissolvesContainer`, derived Cancelled) needs no review, and its unfinished members need no re-plan. This is the framework's owner-decided path, outside AC4_D17_2's words.
- **O3.** Check 5 bridges only the live register (`src or reg`). When Lineage 5 is set down in the archive, its Done items' evidence would no longer be hash-checked by check 5.
- **O4.** The framework has published 5.5.53 (b55cc8a, 7d56d60). AC4_D10_3 names 5.5.52 and holds.

## Verdict

**NOT CLOSEABLE.** Under IP-R13:

- AC4_D16_2 does not hold in full (P1, P2), and AC4_D17_2 does not hold in full (Q1, Q2, Q3).
- The false claims of P1 and Q1/Q3 stand in the D16_2 analysis and design and the D17_2 analysis and design.
- AC4_D10_3 holds.
- D1–D5, N1–N4, M1, M2, O4 and K1, K2 are repaired for the cases they named.

Finished 2026-12-02T14:46:03Z.
