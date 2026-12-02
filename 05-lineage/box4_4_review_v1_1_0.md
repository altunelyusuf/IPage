# Box 4 of Lineage 4 — second independent review

Started 2026-12-02T11:47:23Z. Reviewer: Claude Opus 5.5 (claude-opus-5-5), a separate agent that built nothing in this box and did not write the first review.
Reviewed: HEAD c2d8b10 on branch lineage4-work. Scratch work under /tmp/rv2 only; each release-check run on its own fresh clone of HEAD with the 8 IPage-v* tags copied in (`/tmp/rv2/mk.sh`). Framework: the vendored 5.5.52 (validator 1.22.0, shapes 1.239.0).

## 0. The first review's defects D1 to D5

| Defect | Test | Result | Repaired? |
|---|---|---|---|
| D1, part a | Copy C1: a Done story of Lineage05 with box-tool-style `TestEvidence` (spec, no hash) appended to the live register | `FAIL the register holds under IPage's own shapes ... has no evidence that records its file's hash ...` / `RELEASE CHECK: FAIL` | Yes |
| D1, part b | Copy C2: a Done story of Lineage05 with `ArtifactEvidence` (path + correct SHA-256 of `04-documentation/CHANGELOG_v1_0_0.md`), then a line appended to that file | `FAIL every recorded verification is checked by the framework's evidence bridge -- UNVERIF. PlantE2: hash mismatch: recorded c9c9587073f0c011, actual 8d5f9de147375941` | Yes, for `ArtifactEvidence` |
| D1, own variant | Copy C3: as C2, but the evidence is the box tool's type, `TestEvidence` (hasTestSpec), carrying the same `hasArtifactPath` and `hasArtifactSHA256`; the file then changed | `PASS every recorded verification ... -- 3571 verified, 53 report(s) ...` (52 on the clean clone) and `PASS the register holds under IPage's own shapes`. The change is not found. The only FAIL is check 4 (`21 Violation`, from the bare planted story) | **No: defect N1** |
| D2 | Copy C4: in the live register, Lineage05 boxes PlantBox0 (earlier, Done, reviewed) and PlantBox1 (Done); PlantBox1's review (12:00) flags PlantS4; a score at 13:00; the only planning event goes into PlantBox0, dated 2026-12-01 | `FAIL the register holds under IPage's own shapes ... no planning event, made at or after the review, into another box` / `RELEASE CHECK: FAIL`. IPage's shapes run alone name `['IPP_BASEPLAN', 'IPP_PACKAGE', 'IPR_CARRY']` | Yes, for that case |
| D2, own variant | `/tmp/rv2/plant/C5_register.ttl`: the same, but the planning event into the earlier, closed PlantBox0 is dated 13:00, after the review. Probe-level twin: `/tmp/rv2/plant/A_late_into_earlier.ttl` | IPage's shapes print `['IPP_BASEPLAN', 'IPP_PACKAGE']` and `['IPP_BASEPLAN', 'IPP_PACKAGE', 'IPR_NOREVIEW']`. **IPR_CARRY does not fire.** The framework validator on the probe has no line about planning into an ended box | **No: defect N2** |
| D3 | `ls` of both vendored tooling folders | Four probe files differ (finding kind 1.0.3→1.1.0, lineage scope 1.2.0→1.3.0, story step 1.5.0→1.7.0, urgency tool 1.1.0→1.2.0). The analysis now says four and names them | Yes |
| D4 | Shapes 1.239.0, lines 567–592 | EvidenceBoundDoneShape has no inheritance clause. The new text ("judges every work item on its own evidence") is true | Yes |
| D5 | `grep` of shapes line 2972 | "has already ended, and the story is not Done" is verbatim. The rest is now paraphrased outside the quotation marks | Yes |

## 1. The release check on a clean clone of HEAD

```
cd /tmp/rv2/clone && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest
```
Took 3m57s, exit 0. It printed 40 PASS lines, **no FAIL line** and `RELEASE CHECK: PASS`. Among them: `PASS the register conforms to the framework's shapes -- results : 0 Violation`; `PASS Lineage02/03/04 holds clean`; `PASS every archived lineage reproduces or is in the ratchet baseline`; `PASS the framework's concurrency rule accepts the planted governed pair`; `PASS IPage's rule IPD_EVIDENCE refuses the planted probe D16_unhashed`; `PASS IPage's rule IPR_CARRY refuses the planted probe D17_carry_noplan`; `PASS IPage's rule IPR_CARRY accepts the planted probe D17_carry_ok`.

## 2. My own faults (none of them the reports' or the first review's)

| Story | Where | Fault | Result |
|---|---|---|---|
| Take-up (D10_3) | Vendored copy, copy C6 | In `packages/backlog-roadmap-framework-v5_5_52/02-shacl-safeguards`, shapes 1.239.0 replaced by 5.5.49's 1.238.0. This is a validator taken up without its own shapes, against the four-files rule | `FAIL the framework's concurrency rule accepts the planted governed pair` / `RELEASE CHECK: FAIL`, and no other FAIL |
| D16_2 | Live register, copy C1 | Done Lineage05 story, evidence without a hash | FAIL (IPD_EVIDENCE), see item 0 |
| D16_2 | Live register, copy C2 | Hashed `ArtifactEvidence`, file changed | FAIL (check 5, hash mismatch) |
| D16_2 | Live register, copy C3 | Hashed `TestEvidence`, file changed | **Not caught** (N1) |
| D17_2 | Live register, copy C4 | Carry-over re-planned only into an earlier box, before the review | FAIL (IPR_CARRY) |
| D17_2 | Live-register copy, IPage's shapes run directly | Carry-over re-planned after the review into an earlier, closed box | **Not caught** (N2) |

## 3. Claims in the nine artifacts and in the description of checks 11 and 12

Checked and true today:
- The vendored 5.5.52 is the published release. `diff -rq -x __pycache__` against a clone of github.com/altunelyusuf/backlog-roadmap-framework at 5adf478 shows no difference in 01, 02 or 03, and VERSION.txt is the same (5.5.52).
- `.backlog-guard.json`, `.githooks/commit-msg`, `.githooks/pre-push`, `.github/workflows/backlog-work-guard.yml` and `.claude/settings.json` all name `backlog-roadmap-framework-v5_5_52`. Only the probes, the story step and the urgency tool changed version between 5.5.49 and 5.5.52.
- The version changes of the shapes, vocabulary and reference register match the folders. The changelog entries for CT-S29, S30, S31 and CT-S28 match. Shapes 1.239.0 line 7985 cites G227 and line 7987 cites G104. Practice guide 1.2.1 says "copy four files".
- The governed-pair probe gets the concurrency refusal once from the 5.5.49 validator and zero times from the 5.5.52 validator.
- The rule wordings quoted for EvidenceBoundDoneShape, ItemCompletenessLinkageShape (L2, L3), ContainerShape (L1) and IterationNotCleanedShape are verbatim.
- Shapes 1.4.0 are in `02-shacl-safeguards/archive`.
- The probe descriptions in the designs and in check 12 match the probe files.
- The verification reports' run results are dated to commits (5200572 and df089db), and my HEAD run agrees with them (40 PASS lines).

False today:
- **D16_2 analysis, row 4**: "With it, IPage's release check, which reads the bridge on the register (check 5), fails on a changed file." **D16_2 design**: "With the hash, the framework's evidence bridge finds a later change to the file, and check 5 fails on it." Both are false when the hashed evidence is a `TestEvidence`, the kind the box tool writes. The bridge's `check_test` never reads `hasArtifactSHA256` (bridge 1.1.0, lines 72–88). Copy C3 passes. See N1.
- **D16_2 analysis, paragraph under the table**: "so a box is Done only when its members are". Rule R1a (shapes 7384–7400) leaves out members that a closing review flags for carry-over. My plant `/tmp/rv2/plant/boxcarry.ttl` is a Done box whose member S1 is InProgress and carried over. The validator gives no "asserted state disagrees" line on Box1, only identifier, duration and deployment. See N3.
- **Release check docstring, check 12**: a hash mismatch is something "which check 5 counts as a failure for any record but a fact of an earlier release-check run". In check 5 (lines 258–270), only a *changes* or *outside* fact of an earlier run counts as history. A *validator* fact of an earlier run whose hash no longer matches falls to `bad`, a failure. The 1.4.0 paragraph of the same docstring says so ("a validator fact fails"). See N4.

## 4. What the framework already refuses (shapes 1.239.0)

- **D16, rows 1 to 3.** True. EvidenceBoundDoneShape (no evidence; no `evidenceVerified true`) targets every WorkItem. ItemCompletenessLinkageShape has the L2 rule (no Definition of Done; own, container or effective) and the L3 rule (criterion unattested).
- **D16, row 4.** The framework part is true: the bridge flags a missing path or a hash mismatch for `ArtifactEvidence`. The claim about what IPage's rule achieves is false for `TestEvidence` (N1).
- **D16, box level.** True except for carry-over (N3).
- **D17.** True:
  - IterationNotCleanedShape is as quoted.
  - SprintReviewCeremonyShape has five L1 messages, four of which are the four faults listed.
  - No framework rule names a Done box that has no review.
  - Carry-over is only advisory (line 2972, Warning).
  - The framework does not refuse planning into an already closed box either (`A_val.txt`: no such line). So the "later box" part of N2 is left to IPage.

## 5. The criteria, from my own runs (HEAD clone)

- `backlog_validate_v1_22_0.py <register>`: `VERDICT : CONFORMANT (0 violations ...)`, exit 0.
- `--validate-lineage Lineage04`: `counts : 0 Violation, 217 Warning, 0 Info` / `holds clean under CURRENT, live shapes`, exit 0.
- `backlog_lineage_order_check_v1_25_0.py <register>`: `VERDICT : PASS`, exit 0. The three box-4 stories are disclosed as PLANNED_LATE (7f284bc < 6baf2fc).
- **AC4_D10_3: holds.** The copy is the published release, and the guard, hooks and CI read it. The register is conformant and the archived lineages hold clean. The governed-pair probe PASSes at every release (and fails with the wrong shapes, C6). X_Rules reads 0 on the Done copy.
- **AC4_D16_2: does not hold in full.** It holds for no evidence, an unattested criterion, no Definition of Done, unhashed evidence (C1) and a changed file behind hashed `ArtifactEvidence` (C2). It fails for a changed file behind hashed `TestEvidence` (C3, N1).
- **AC4_D17_2: does not hold in full.** It holds for no review, an uncleaned review, no re-rank (probe), and a re-plan only before the review (C4). It fails for "planned into a later box" when the new planning event goes into an earlier, closed box (N2).
- **DoD4**, ASK queries 1–7 (`/tmp/rv2/dod.py`):
  - On the copy with the three stories Done, DoD4_3 to DoD4_7 return false, so they hold.
  - DoD4_1 and DoD4_2 return true: the three stories have no evidence or verifier yet. Both are written at the close, so they are owed by the close, not broken.
  - On the register as it is, all seven hold.
  - DoD4_8 holds (0 Violation). DoD4_9 holds (`RELEASE CHECK: PASS`).
  - Each criterion's artifact exists (the three verification reports).

## 6. The readings (`backlog_run_measures_v1_1_0.py <register> --archive 05-lineage/archive/interactive_page_lineage_abox_archive_v1_3_0.ttl --objective <O>`)

| Objective | Register as it is | Copy with the three stories Done |
|---|---|---|
| Obj4v2_X_Rules | 1 | 0 |
| Obj4v2_X_Done | 1 | 0 |
| Obj4v2_X_Review | 1 | 0 |
| Obj4v2_A_Phases | 2 | 0 |
| Obj4v2_Execution | 11 | 8 |
| Obj4v2_Mission | 10 | 7 |

## Defects

- **N1 (D16_2: criterion, analysis and design; the rest of D1).** Hashed evidence of the box tool's kind does not catch a changed file.
  - **What happens.** IPD_EVIDENCE accepts any evidence that has `hasArtifactPath` and `hasArtifactSHA256`, whatever its kind. The bridge compares hashes only for `ArtifactEvidence`. For a `TestEvidence` it prints "spec exists but no --test-command given", and check 5 counts that line as a report.
  - **Evidence.** Copy C3: a changed file passes check 5 (53 reports, up from 52) and passes IPage's shapes.
  - **Why it matters.** The natural way to satisfy IPD_EVIDENCE on a box-tool close is to add a hash to its `TestEvidence`, and that is exactly this case.
  - **Possible remedy.** Require `ArtifactEvidence` in IPD_EVIDENCE, or make check 5 compare any recorded `hasArtifactSHA256`. Add a probe for this case.
- **N2 (D17_2: criterion; the rest of D2).** IPR_CARRY takes a planning event made at or after the review into *any* other box, including an earlier box that is already closed. AC4_D17_2 asks for "a later box".
  - **Evidence.** C5_register.ttl and A_late_into_earlier.ttl: IPR_CARRY does not fire.
  - **Possible remedy.** Require the target box to start after the reviewed box (`iterationStart`), or not to be Done.
- **N3 (D16_2 analysis, false sentence).** "a box is Done only when its members are" does not cover members carried over (R1a; plant boxcarry.ttl). The conclusion still holds for the members that are not carried over. Suggested wording: "only when every member not carried over is Done".
- **N4 (release check 1.7.0 docstring, check 12, false sentence).** It says check 5 exempts a hash mismatch on any fact of an earlier run. It exempts only changes and outside facts; validator facts of earlier runs fail (lines 263–270).

## Observations

- **O1.** In the D17_2 analysis, the "Left for IPage" cell still describes IPR_CARRY as "a planning event into another box", without the date condition the repair added. The design and the shapes state the condition. The cell is incomplete rather than false.
- **O2.** IPD_EVIDENCE binds only governed production lineages. Lineage 4's own Done items, including this box's, still rest on unhashed `TestEvidence`. A later change to their verification reports is not found. This is outside AC4_D16_2's scope, so it is not a defect.
- **O3.** The box tool writes unhashed `TestEvidence`. Every Lineage 5 close made with it will be refused by IPD_EVIDENCE until a hash is added by hand. The remedy of N1 should say what kind of record to add.
- **O4.** That the guard, hooks and CI read 5.5.52 (AC4_D10_3) holds today, but no check of the release check re-reads it at each release. Only the governed-pair probe does, and only indirectly.
- **O5.** The It4_4 title still names D15. The dated appended comment explains this, which is acceptable.

## Verdict

**NOT CLOSEABLE.** Under IP-R13, AC4_D16_2 (N1) and AC4_D17_2 (N2) do not hold in full, and the false claims N1, N3 and N4 stand. AC4_D10_3 holds. The first review's D3, D4 and D5 are repaired. D1 and D2 are repaired only for the cases that review planted (C1, C2, C4). The remedies listed under N1 to N4 go to change management in this box or to the retrospective.

Finished 2026-12-02T12:11:30Z.
