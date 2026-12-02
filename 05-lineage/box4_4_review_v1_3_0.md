# Box 4 of Lineage 4 — fourth independent review

Started 2026-12-02T13:10:38Z. Reviewer: Claude Opus 5.5 (claude-opus-5-5). I am a separate agent. I built nothing in this box and wrote none of the three earlier reviews.

Reviewed: HEAD 18043a6 on branch lineage4-work. The working tree was clean. The register is 0.76.0, sha256 f93c625a…, the same as at the third review.

Scratch work is under `/tmp/rv4_b44`. `/tmp/rv4` already existed and held files from 2026-12-01 that are not mine, so I left it untouched and used a new directory.

Each release-check run used its own fresh clone of HEAD with the 8 IPage-v* tags copied in (`/tmp/rv4_b44/mk.sh`). Every run used the command of item 1. Framework: the vendored 5.5.52 (validator 1.22.0, shapes 1.239.0).

## 0. The earlier defects, and attempts to defeat IPD_EVIDENCE, IPR_CARRY and check 5

**Repaired (own plants in the live register of copies).**

- **Copy A** (`scripts/genA.py`). I ran IPage's shapes alone with `scripts/ipshapes.py`, which lists each result by focus node and rule.
- **Copy J** (`scripts/genJ.py`). Same method.
- **Copy B.** Full release check.

| Defect | Plant (Lineage 5 unless stated) | Result | Repaired? |
|---|---|---|---|
| D1 | A: Done story `RV4_D1_S`, its only evidence an unhashed `TestEvidence` | `('RV4_D1_S', 'IPD_EVIDENCE')` | yes |
| N1 | A: `RV4_N1_S`, hash and path only on a `TestEvidence` | `('RV4_N1_S', 'IPD_EVIDENCE')` | yes |
| D1/N1, changed file | B: `RV4_CH_S` with a `TestEvidence` and a hashed `ArtifactEvidence` on CHANGELOG_v1_12_0.md; then a line added to that file | `FAIL every recorded verification ... -- UNVERIF. RV4_CH_A: hash mismatch` | yes, for two separate records (see K1, K2) |
| D2 | A: re-ranked, then re-planned after the review only into an earlier open box (`RV4_D2`); also re-planned only the day before (`RV4_D2b`) | `('RV4_D2_Rev', 'IPR_CARRY', ...)`, `('RV4_D2b_Rev', 'IPR_CARRY', ...)` | yes |
| N2 | A: re-planned into an earlier Done box, with a start (`RV4_N2`) and without one (`RV4_N2b`) | both refused with IPR_CARRY | yes |
| M1a/b/c | J: later box running with no start and planned the day before / box of Lineage04 / Cancelled box | `('RV4_M1a_Rev', 'IPR_CARRY', ...)`, the same for M1b and M1c; the control case `RV4_OKc` (a Proposed later box) is accepted | yes |
| M2 | J: `TestEvidence` attesting the criterion names CHANGELOG_v1_1_0.md; the hashed `ArtifactEvidence` is on VERSION.txt | `('RV4_M2_S', 'IPD_EVIDENCE')` | yes |
| O4 | Artifact+Review evidence: the `probe_D16_dualkind` line is PASS in my HEAD run | — | only for that pair of kinds (K1) |
| D3–D5, N3, N4 | texts re-read (item 3) | unchanged and true | yes |

**Cases the rules and check 5 let through.**

| # | What the record does while the fault stands | Where planted | Result |
|---|---|---|---|
| K1 | One evidence record typed both `TestEvidence` and `ArtifactEvidence`, hashed, its file then changed | C: on Done `Story4_D5`, CHANGELOG_v1_13_0.md. H: on Done Lineage 5 story `RV4_L5H1_S`, CHANGELOG_v1_16_0.md | **Gets through.** C: `RELEASE CHECK: PASS` (52 PASS). Check 5 counts it as a report: `53 report(s)` against 52 at HEAD. H: `PASS every recorded verification ...` and `PASS the register holds under IPage's own shapes`. The only FAIL in H is check 4, and its 22 violations are all completeness lines of the bare planted story; none concerns the file. |
| K2 | Hashed `ArtifactEvidence` with `prov:wasGeneratedBy pcl:Run4_changes_20261201T081855Z` (an earlier Changes run), its file then changed | D: on `Story4_D5`, CHANGELOG_v1_14_0.md. I: on Lineage 5 story `RV4_L5H2_S`, with its TestEvidence, CHANGELOG_v1_17_0.md | **Gets through.** D: `RELEASE CHECK: PASS`. The mismatch is counted as history (`193 fact(s) of earlier runs` against 190). I: checks 5 and 10 PASS. |
| K2' | Hashed `ArtifactEvidence` in another namespace (`rv:Run4_changes_20261201T082304Z_e2`), whose local name is that of an earlier Changes fact; its file then changed | E: on `Story4_D5`, CHANGELOG_v1_15_0.md | **Gets through.** `RELEASE CHECK: PASS`. Check 5 keys both its bridge lines and its facts by local name. |
| H3 | A Done task of a Lineage 5 story that has no `belongsToLineage`, so IPD_EVIDENCE does not target it | A | Refused by the framework (`L2: this work item or container belongs to no lineage`) |
| H12 | Planning time typed as a string | A | Refused by the framework (`L1: a planning event must record when it happened`) |
| H11 | Carried work re-planned after the review into the reviewed box itself | A | Refused, IPR_CARRY |
| H8 | Closed box whose only review names another box | A | Refused, IPR_NOREVIEW |
| H5 | Score and planning event dated 2099 | A | Gets through IPR_CARRY. The framework has no rule on it (O1). |
| H6 | Planning event into a later box, while the story stays a member only of the closed box | A | Gets through. The framework has no rule on it (O1). |
| H9 | "Later" box started one minute after the reviewed box and running alongside it | A | Gets through, as the rule defines a later box (O1). |
| H10 | Later box, no start, with a planning ceremony before the reviewed box's start whose `heldAt` is an `xsd:string` | A | Gets through. The framework does not type that `heldAt` (O1). |
| H7 | Closed box whose only review was held a month before the box started | A | Gets through IPR_NOREVIEW and the framework (O1). |
| F | Hashed evidence file deleted and replaced by a newer version of the same name with other content | F | `RELEASE CHECK: PASS`, `6 evidence file(s) replaced`. This is the documented 1.5.0 exemption (O2). |

**Why K1 and K2 get through.** Both are in check 5, in `release_check_v1_7_0.py` lines 239–282.

- **K1.**
  - The bridge checks kinds in the order Test, Release, Artifact, Review.
  - `bridge()` keeps the first UNVERIF line of a record. For the dual record that is the TestEvidence line `spec exists but no --test-command given`.
  - The later `hash mismatch` line is dropped.
  - The kept line is then counted under `elif "no --test-command given" in l: reports += 1`.
- **K2.** The history exemption, `fact_act.get(name) in ("changes","outside") and not current`, trusts two things:
  - a record's own `prov:wasGeneratedBy` link;
  - any record whose local name matches a fact.

## 1. The release check on a clean clone of HEAD

```
cd /tmp/rv4_b44/clone && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest
```

It ran in 3m57s and exited 0. It printed 52 PASS lines and **no FAIL line**, then `RELEASE CHECK: PASS`. These lines are among them:

- `PASS every recorded verification ... -- 3571 verified, 52 report(s) ..., 26 recorded deletion(s), 190 fact(s) of earlier runs moved on since, 5 evidence file(s) replaced by a newer version`
- `PASS the register holds under IPage's own shapes (its lineage rules)`
- `PASS the framework's concurrency rule accepts the planted governed pair`

## 2. My own faults (copies, full release check)

| Story | Copy | Fault | Result |
|---|---|---|---|
| D10_3 | G | 5.5.49's shapes 1.238.0 put in place of 1.239.0 inside the 5.5.52 folder, so the four parts are no longer from one release | `FAIL the framework's concurrency rule accepts the planted governed pair`, `RELEASE CHECK: FAIL` (51 PASS) — caught |
| D16_2 | B (live register) | changed file behind separate hashed ArtifactEvidence | FAIL check 5 — caught |
| D16_2 | C, D, E (live register); H, I (Lineage 5) | K1, K2, K2' | **not caught** |
| D17_2 | A (live register) | D2, D2b, N2, N2b, H8, H11 | IPR_CARRY / IPR_NOREVIEW; `RELEASE CHECK: FAIL` — caught |
| D17_2 | A | H5, H6, H7, H9, H10 | not caught (O1) |

## 3. False claims in the nine artifacts and in checks 11 and 12

**Checked and true today:**

- **The vendored copy.** It is identical to the published 5adf478 ("v5.5.52 public distribution"): `diff -rq` of folders 01–03 is empty and VERSION.txt is the same.
- **The tooling changes.** Only four pairs of tooling files differ from 5.5.49, as the D10_3 analysis says.
- **The guard.** The guard, both git hooks, the CI workflow and `.claude/settings.json` name `v5_5_52`.
- **The older copies.** The register names files in 5.5.42 and in 5.5.49 (905 lines), as the D10_3 design says.
- **The governed-pair probe.** Both lineages adopt `RS_ConcurrentLineages`.
- **IPage's rules.** The texts of IPD_EVIDENCE, IPR_NOREVIEW and IPR_CARRY match the shapes. The descriptions of the D16 and D17 probes match the files.
- **The run counts.** The counts "52 PASS lines, no FAIL" match my HEAD run, and the earlier counts are dated to commits.

**False today (K1, K2):**

- **D16_2 analysis, row 4.** It says: "With it, IPage's release check, which reads the bridge on the register (check 5), fails on a changed file." This is false for a record of both kinds (H) and for a record that claims an earlier Changes run (I).
- **D16_2 design.** It says: "Check 5 now keeps the unverified line of evidence typed with two kinds." For TestEvidence with ArtifactEvidence, the kept unverified line is the report line. The hash mismatch is dropped and counted as a report (C).
- **Check 12's description** in the docstring:
  - It says a hash mismatch is something "which check 5 counts as a failure for any record except the changed or outside paths of an earlier release-check run". This is false:
    - C: counted as a report.
    - E: a record no run generated, counted as history.
    - D: a record that only asserts its run.
  - It says "for evidence typed with two kinds, check 5 keeps the unverified line". This is false for the Test+Artifact pair (C).

I found no false claim in the D10_3 or D17_2 artifacts.

## 4. What the framework already refuses (shapes 1.239.0)

- **D16, rows 1–3: true.**
  - EvidenceBoundDoneShape is at line 567. It targets `WorkItem`, and its two L2 messages are present.
  - ItemCompletenessLinkageShape has the L2 rule (no Definition of Done) and the L3 rule (unattested criterion), as the third review found.
  - A task with no lineage is refused (H3).
- **D16, row 4.** The framework part is true: the bridge's `check_artifact` is the only place a hash is compared (bridge 1.1.0, lines 101–116). The IPage part is incomplete (K1, K2).
- **D17: true.**
  - SprintReviewCeremonyShape (line 5273) has four L1 rules. `heldAt` has minCount 1 and no datatype.
  - IterationNotCleanedShape is at line 5309.
  - There is no rule for a closed box without a review, and no rule that refuses carry-over left un-replanned. A1 confirms both.

## 5. The criteria, from my own runs on the HEAD clone

- **Framework runs.**
  - Validator: `results : 0 Violation, 275 Warning`, `VERDICT : CONFORMANT`, exit 0.
  - `--validate-lineage Lineage04`: `counts : 0 Violation, 217 Warning` / `holds clean under CURRENT, live shapes`, exit 0.
  - Order check: `VERDICT : PASS`, exit 0. The three stories are disclosed as `PLANNED_LATE ... 7f284bc < ... 6baf2fc`.
- **AC4_D10_3: holds.** The vendored copy is the published 5.5.52, and the guard, hooks, CI and release check read it. The register is conformant, and Lineage04 holds clean. The governed-pair probe passes, and fails when the parts are mixed (G). X_Rules reads 0 on the Done copy.
- **AC4_D16_2: does not hold in full.**
  - It holds for: no evidence, an unattested criterion, no Definition of Done, D1, N1, M2, and a changed file behind a separate hashed ArtifactEvidence (B).
  - It fails for a changed file of a Done Lineage 5 item when its hash sits on a record of two kinds (K1), or on a record that names an earlier Changes run (K2). In both cases checks 5 and 10 pass (H, I), and on an existing Done item the whole gate passes (C, D, E).
- **AC4_D17_2: holds.**
  - Every case the criterion names is refused: no review, an uncleaned review, no re-rank, no re-plan, a re-plan into an earlier, closed, other-lineage or cancelled box, and a re-plan into the reviewed box itself.
  - The cases in O1 meet the criterion's words.
- **DoD4.** ASK queries DoD4_1–7 on the register: all false (hold).
  - On the copy with the three stories Done, DoD4_3–7 are false (hold).
  - DoD4_1 and DoD4_2 are true: no story has `hasEvidence` or `verifiedBy` yet. Both are owed by the close, not broken.
  - DoD4_8 holds (0 Violation). DoD4_9 holds on HEAD (`RELEASE CHECK: PASS`).
  - Each acceptance criterion names its verification report (`satisfiedByArtifact`).

## 6. The readings

```
python3 backlog_run_measures_v1_1_0.py <register> --archive 05-lineage/archive/interactive_page_lineage_abox_archive_v1_3_0.ttl --objective <O>
```

| Objective | Register as it is (f93c625a…) | Copy with the three stories Done (ad0b308a…) |
|---|---|---|
| Obj4v2_X_Rules | 1 | 0 |
| Obj4v2_X_Done | 1 | 0 |
| Obj4v2_X_Review | 1 | 0 |
| Obj4v2_A_Phases | 2 | 0 |
| Obj4v2_Execution | 11 | 8 |
| Obj4v2_Mission | 10 | 7 |

## Defects

- **K1 (D16_2: criterion; analysis row 4; design; check 12's description).** Check 5 does not find a changed file when its hashed evidence record is also typed TestEvidence.
  - **Cause.** `bridge()` keeps the first UNVERIF line, and for this pair that is the TestEvidence report line. That line is counted as a report.
  - **Evidence.** C: `RELEASE CHECK: PASS` with CHANGELOG_v1_13_0.md changed behind hashed evidence. H: the same on a Done Lineage 5 story, with checks 5 and 10 PASS.
  - **Possible remedy.** Rank the bridge lines of a record (hash mismatch or not found before report, report before verified). Alternatively, have IPD_EVIDENCE refuse an ArtifactEvidence that is also TestEvidence. Add a probe of the Test+Artifact pair.
- **K2 (D16_2: criterion; analysis row 4; check 12's description).** Check 5's history exemption can be claimed by a Done item's own evidence:
  - by asserting `prov:wasGeneratedBy` an earlier Changes run (D, I);
  - by sharing the local name of an earlier fact (E).
  - **Evidence.** D and E: `RELEASE CHECK: PASS` with the file changed. I: on Lineage 5, checks 5 and 10 PASS.
  - **Possible remedy.**
    - Key facts and bridge lines by full IRI.
    - Exempt only records that are no item's evidence (no `hasEvidence` or `attestsCriterion` points at them) and whose run is a recorded ControlRun of the release check.
    - Have IPD_EVIDENCE refuse a Done item's ArtifactEvidence that names a ControlRun.
    - Add two probes.

## Observations

- **O1. IPR_CARRY and IPR_NOREVIEW accept these cases, and so does the framework.**
  - A score and plan dated in the future (H5).
  - A plan into a later box the story never joins (H6).
  - A "later" box started during the reviewed box (H9).
  - A planning ceremony whose `heldAt` is a string (H10).
  - A review held before its box started (H7).

  Each meets the words of AC4_D17_2. They are record-integrity gaps for the retrospective, for example: times not after now, membership following the planning event, and a review after the box's start.
- **O2.** An evidence file can be deleted and replaced by a newer version with any content (F). Check 5 accepts this as "replaced" (OE BP-D7). The Done item's evidence then proves nothing about the new file.
- **O3.** As at the third review (its O1), nothing in the release check confirms at each release that the guard, hooks and CI read 5.5.52. Check 11 reads only the probe. Copy G shows that mixing the parts is caught.
- **O4.** The framework has published 5.5.53 (b55cc8a, 7d56d60), as the third review noted (its O3). AC4_D10_3 names 5.5.52 and holds.

## Verdict

**NOT CLOSEABLE.** Under IP-R13:

- AC4_D16_2 does not hold in full (K1, K2).
- The false claims of K1 and K2 stand in the D16_2 analysis, the D16_2 design and check 12's description.
- AC4_D10_3 and AC4_D17_2 hold.
- D1–D5, N1–N4, M1 and M2 are repaired for the cases they named. O4 of the third review is repaired only for the Artifact+Review pair.

The remedies under K1 and K2 go to change management in this box. O1–O4 go to the retrospective.

Finished 2026-12-02T13:49:32Z.
