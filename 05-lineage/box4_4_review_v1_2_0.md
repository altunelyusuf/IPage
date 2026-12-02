# Box 4 of Lineage 4 — third independent review

Started 2026-12-02T12:31:55Z. Reviewer: Claude Opus 5.5 (claude-opus-5-5). This is a separate agent. It built nothing in this box and wrote neither of the earlier reviews.
Reviewed: HEAD 846150d on branch lineage4-work. All scratch work is under /tmp/rv3. Each release-check run used its own fresh clone of HEAD with the 8 IPage-v* tags copied in (`/tmp/rv3/mk.sh`). Framework: the vendored 5.5.52 (validator 1.22.0, shapes 1.239.0).

## 0. The earlier defects (D1 to D5, N1 to N4)

Plants for the rules were added to the live register of copy R1 (`/tmp/rv3/plant_shapes.ttl`, appended). Plants for the bridge went into copy R2 (`gen.py bridge`). IPage's shapes were also run alone on R1 to name each focus node.

| Defect | My plant | Result | Repaired? |
|---|---|---|---|
| D1 (unhashed evidence) | R1: Done Lineage05 story `RV3_D1_S`, its only evidence a `TestEvidence` with a spec and no hash | `('RV3_D1_S', 'IPD_EVIDENCE')`. R1 gate: `FAIL the register holds under IPage's own shapes ...` | Yes |
| N1 (hash only on TestEvidence) | R1: `RV3_N1_S`, a `TestEvidence` with `hasArtifactPath` and `hasArtifactSHA256` | `('RV3_N1_S', 'IPD_EVIDENCE')` | Yes |
| D1/N1 (changed file behind hashed evidence) | R2: `RV3_CH_E`, an `ArtifactEvidence` with the correct hash of `04-documentation/CHANGELOG_v1_0_0.md`; a line then appended to that file | `FAIL every recorded verification ... -- UNVERIF. RV3_CH_E: hash mismatch: recorded c9c9587073f0c011, actual 76bb38cd9a0d79ce` | Yes |
| D2 (re-planned only into an earlier box) | R1: review of `RV3_D2_Box1` at 12:00 and a score at 13:00. The only planning event goes into the earlier, open `RV3_D2_Box0` at 09:00 the day before | `('RV3_D2_Rev', 'IPR_CARRY', 'RV3_D2_S')` | Yes |
| N2 (into a box already closed) | R1: as D2, but the planning event is after the review (13:00), into the earlier Done `RV3_N2_Box0` | `('RV3_N2_Rev', 'IPR_CARRY', 'RV3_N2_S')` | Yes |
| D3, D4, D5, N3, N4 | Text read against the shapes, the vendored tooling folders and check 5's code | The D10_3 analysis names four probes. The D16_2 analysis has no inheritance claim and says "every member not carried over". The D17_2 quotation is verbatim (shapes line 2972). Check 12's docstring now exempts only "changes" and "outside" facts of an earlier run, which matches the code at lines 263–270 | Yes |

**Other cases the two rules let through.** These are new; see M1 and M2.

- IPR_CARRY accepts three plants, each re-ranked at 13:00 and re-planned at 13:00 after a review at 12:00:
  - **M1a**: into an earlier box still open that records no `iterationStart`. Its sprint planning was held the day before.
  - **M1b**: into a later open box of another lineage (Lineage04).
  - **M1c**: into a later Lineage05 box the Owner dissolved (`ContainerDissolution`, state Cancelled).

  IPage's shapes on R1 name only IPP_BASEPLAN and IPP_PACKAGE for these boxes and give no IPR_CARRY result for `RV3_M1a_Rev`, `RV3_M1b_Rev` or `RV3_M1c_Rev`. On the probe twins (`/tmp/rv3/plant/P1_otherlineage.ttl`, `P2b_dissolved.ttl`, `P3_earlier_nostart.ttl`), the framework's validator adds no line beyond those it prints for `probe_D17_carry_ok`, apart from member/identifier lines for the extra boxes. So the framework does not refuse these cases either.
- IPD_EVIDENCE is met by any hashed `ArtifactEvidence`, whatever file it names (**M2**). In R2, the Done story `RV3_M2_S` has its criterion attested by a `TestEvidence` on `04-documentation/CHANGELOG_v1_1_0.md`, and also has a hashed `ArtifactEvidence` on the unchanged `VERSION.txt`. I appended a line to CHANGELOG_v1_1_0.md.
  - Bridge: `UNVERIF. RV3_M2_T spec exists but no --test-command given` and `VERIFIED RV3_M2_A artifact exists and hash matches`.
  - R2 gate: `PASS the register holds under IPage's own shapes`. Check 5 fails only on `RV3_CH_E`. The change to the attesting file is not found.

## 1. The release check on a clean clone of HEAD

```
cd /tmp/rv3/clone && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest
```
Took 3m52s, exit 0. It printed 43 PASS lines, **no FAIL line** and `RELEASE CHECK: PASS`. Among them:
- `PASS the register conforms to the framework's shapes -- results : 0 Violation`
- `PASS every recorded verification ... -- 3571 verified, 52 report(s) ...`
- `PASS the framework's concurrency rule accepts the planted governed pair`
- the probe lines for D16_noevidence, unattested, nodod, changedfile, unhashed and testhashed, and for D17_uncleaned, noreview, carry, carry_noscore, carry_noplan, carry_intodone, carry_intoearlier and carry_ok

## 2. My own faults

All runs used the command of item 1, each on its own copy.

| Story | Where | Fault | Result |
|---|---|---|---|
| D10_3 | copy R3, vendored folder | A folder `packages/backlog-roadmap-framework-v5_5_60` added holding 5.5.49's files, so the "newest copy" is the old release | `FAIL the framework's concurrency rule accepts the planted governed pair` / `RELEASE CHECK: FAIL` (42 PASS, only FAIL) |
| D10_3 | copy R4, guard | `.backlog-guard.json`, both hooks, the CI workflow and `.claude/settings.json` pointed back to `v5_5_49` | `RELEASE CHECK: PASS`, 43 PASS: **not caught** (O1) |
| D16_2 | live register, R1/R2 | D1, N1 and changed-file plants | FAIL (item 0) |
| D16_2 | live register, R2 | M2 | **Not caught** |
| D17_2 | live register, R1 | D2 and N2 plants | FAIL (IPR_CARRY) |
| D17_2 | live register, R1 | M1a, M1b, M1c | **Not caught** by IPR_CARRY (R1 still fails, on the other plants) |

## 3. Claims in the nine artifacts and in checks 11 and 12

Checked and true today:
- **The vendored copy.** `diff -rq -x __pycache__` of 01, 02 and 03 against the published framework at 5adf478 ("v5.5.52 public distribution") finds no difference, and VERSION.txt is the same.
- **Version changes.** 5.5.49 holds shapes 1.238.0, vocabulary 1.186.0 and reference register 1.237.0; 5.5.52 holds 1.239.0, 1.187.0 and 1.240.0. Only four pairs of tooling files differ (finding kind, lineage scope, story step 1.2.0→1.4.0 and its probe, urgency 1.4.0→1.5.0 and its probe). The release check calls none of them. The work guard 1.6.0 and the hook 1.1.0 exist in both copies.
- **The guard.** The guard, both hooks, CI and `.claude/settings.json` name `v5_5_52`. The copies of 5.5.42 and 5.5.49 remain.
- **The governed pair on the register.** A register copy with Lineage05 set Scoped prints the concurrency refusal once under 5.5.49 (`NON-CONFORMANT (1 violations)`) and zero times under 5.5.52 (`CONFORMANT`).
- **Probes and archive.** The probe files match the descriptions in the designs and in the docstring of checks 11 and 12. Shapes 1.4.0 are in `02-shacl-safeguards/archive`.
- **The shapes and the code.** The texts of IPD_EVIDENCE, IPR_NOREVIEW and IPR_CARRY match the shapes. The code of checks 11 and 12 matches its description. The bridge compares a hash only in `check_artifact`.
- **Dated runs.** The run results in the verification reports are dated to commits (5200572, df089db and 94c3dea). My HEAD run agrees with the 43 PASS lines of 94c3dea.

False today:
- **D16_2 analysis, row 4.** It says: "With it, IPage's release check, which reads the bridge on the register (check 5), fails on a changed file." This is false when the hashed `ArtifactEvidence` names another file than the evidence that attests the criterion (M2).
- **D16_2 design.** It says a box-tool close "adds an `ArtifactEvidence` with the report's path and hash beside it". The rule does not require the report's path, so this is not guaranteed (M2).
- **D17_2 analysis, last row, and D17_2 design.** They define a later box as "one not Done and not started at or before the reviewed box". They present this as covering "planned into a later box". That is false for a box with no recorded start, for a box of another lineage, and for a dissolved box (M1).

## 4. What the framework already refuses (shapes 1.239.0)

- **D16, rows 1 to 3: true.**
  - The L2 messages of EvidenceBoundDoneShape are at lines 572 and 579.
  - ItemCompletenessLinkageShape has the L2 rule (no Definition of Done) and the L3 rule (unattested criterion).
  - The L1 rule of ContainerShape (line 257, with R1a at line 7385) excludes members flagged by a closing review.
- **D16, row 4.** The framework part is true. The part left for IPage is incomplete (M2).
- **D16, box level.** A box whose only member is carried over by a closing review is Done with no evidence, and the framework does not refuse it. My plant `/tmp/rv3/plant/boxallcarried.ttl` gets no "asserted state disagrees" line on Box1 (O2).
- **D17: true.**
  - IterationNotCleanedShape is at line 5316.
  - On `probe_D17_noreview`, the validator prints no line that mentions a review.
  - Carry-over is advisory only (line 2972, Warning).
  - The framework does not refuse re-planning into a box with no start, into a box of another lineage, or into a dissolved box (M1 probes). These parts are left for IPage, and IPR_CARRY does not cover them.

## 5. The criteria, from my own runs on the HEAD clone

- **Framework runs.**
  - `backlog_validate_v1_22_0.py <register>`: `VERDICT : CONFORMANT (0 violations ...)`, exit 0.
  - `--validate-lineage Lineage04`: `counts : 0 Violation, 217 Warning, 0 Info` / `holds clean under CURRENT, live shapes`, exit 0.
  - `backlog_lineage_order_check_v1_25_0.py`: `VERDICT : PASS`, exit 0. The three stories are disclosed as PLANNED_LATE (7f284bc < 6baf2fc).
- **AC4_D10_3: holds.** The copy is the published 5.5.52, and the guard, hooks and CI read it. The register and archive are conformant. The governed-pair probe passes at every release, and R3 shows that it fails when an older copy is taken as the newest. X_Rules reads 0 on the Done copy.
- **AC4_D16_2: does not hold in full.**
  - It holds for no evidence, an unattested criterion, no Definition of Done, unhashed evidence (D1), a hash on TestEvidence (N1), and a changed file behind hashed ArtifactEvidence.
  - It fails for a changed file of the attesting evidence when an unrelated hashed ArtifactEvidence satisfies IPD_EVIDENCE (M2).
- **AC4_D17_2: does not hold in full.**
  - It holds for no review, an uncleaned review, no re-rank, a re-plan before the review (D2), and a re-plan into an earlier closed or started box (N2).
  - "Planned into a later box" is not enforced for a box with no recorded start, a box of another lineage, or a dissolved box (M1).
- **DoD4.** I ran the ASK queries of DoD4_1 to DoD4_7.
  - All hold on the register as it is.
  - On the copy with the three stories Done, DoD4_3 to DoD4_7 hold. DoD4_1 (evidence) and DoD4_2 (verifier) return true, because both are written at the close. They are owed by the close, not broken.
  - DoD4_8 holds (0 Violation). DoD4_9 holds (`RELEASE CHECK: PASS`).
  - Each criterion names its verification report (`satisfiedByArtifact`).

## 6. The readings

```
python3 backlog_run_measures_v1_1_0.py <register> --archive 05-lineage/archive/interactive_page_lineage_abox_archive_v1_3_0.ttl --objective <O>
```

| Objective | Register as it is (sha256 f93c625a…) | Copy with the three stories Done |
|---|---|---|
| Obj4v2_X_Rules | 1 | 0 |
| Obj4v2_X_Done | 1 | 0 |
| Obj4v2_X_Review | 1 | 0 |
| Obj4v2_A_Phases | 2 | 0 |
| Obj4v2_Execution | 11 | 8 |
| Obj4v2_Mission | 10 | 7 |

## Defects

- **M1 (D17_2: criterion; analysis and design).** IPR_CARRY's test of a "later box" has three gaps:
  - **What lets them through.**
    - The start comparison sits inside `FILTER NOT EXISTS { ?it2 iterationStart ?s2 . ?it iterationStart ?s1 . FILTER (?s2 <= ?s1) }`. It is passed whenever either box records no start.
    - The target box is not required to belong to the reviewed box's lineage.
    - A dissolved (Cancelled) box counts, because only Done is excluded.
  - **Evidence.**
    - R1: the plants M1a (an earlier open box with no start, its planning held the day before), M1b (an open Lineage04 box) and M1c (a dissolved Lineage05 box) get no IPR_CARRY result. The D2 and N2 plants in the same register do.
    - The probe twins show that the framework does not refuse these cases either.
  - **Possible remedy.**
    - Require the target box to belong to the same lineage and not to be Done or Cancelled.
    - Require a recorded start after the reviewed box's start, or no start and a state of Proposed.
    - Add one probe per gap.
- **M2 (D16_2: criterion; analysis row 4 and design).** IPD_EVIDENCE accepts any hashed `ArtifactEvidence` on the Done item. It does not require that evidence to name the file of the evidence that attests the criterion, or the box tool's report.
  - **Evidence.** In R2, the attesting TestEvidence's file was changed, and both the gate's IPage-shapes check and check 5 pass on it.
  - **Possible remedy.** Require an `ArtifactEvidence` whose `hasArtifactPath` equals the `hasTestSpec` of each `TestEvidence` of the item, or require that the hashed `ArtifactEvidence` attests the criterion. Add a probe.

## Observations

- **O1.** Nothing in the release check confirms at each release that the guard, hooks and CI read 5.5.52. Copy R4, with all of them pointed back to 5.5.49, passes the release check. AC4_D10_3 holds today, but this part is not checked at each release.
- **O2.** A box whose every member is carried over by its closing review is Done with no evidence anywhere (`boxallcarried.ttl`). AC4_D16_2's words "a task, story or box is Done with no bridge-verified evidence" are met for boxes only through their members. The analysis should say this, or IPage should decide whether such a box needs evidence of its own.
- **O3.** The framework published 5.5.53 at 2026-12-02T11:48Z (b55cc8a), after this box was groomed. AC4_D10_3 names 5.5.52 and holds. The story's title, "runs the framework's current release", no longer describes the vendored copy. 5.5.53's changelog has nothing on evidence, carry-over or review rules that would replace IPage's rules.
- **O4.** Check 5 keys bridge lines by local name in a dict. Evidence typed with two kinds (for example `ArtifactEvidence` and `ReviewEvidence`) gets one line per kind, and the last kind checked wins, so a hash mismatch line can be overwritten by a verified review line. I did not plant this. It is noted for the retrospective.

## Verdict

**NOT CLOSEABLE.** Under IP-R13, AC4_D16_2 (M2) and AC4_D17_2 (M1) do not hold in full, and the false claims of M1 and M2 stand. AC4_D10_3 holds. All earlier defects (D1 to D5, N1 to N4) are repaired for the cases they named. The remedies listed under M1 and M2 go to change management in this box. O1 to O4 go to the retrospective.

Finished 2026-12-02T12:54:10Z.
