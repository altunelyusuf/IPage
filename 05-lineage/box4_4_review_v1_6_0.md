# Box 4 of Lineage 4 — seventh independent review

**Started:** 2026-12-02T16:17:19Z.
**Reviewer:** Claude Opus 5.5 (claude-opus-5-5). I am a separate agent. I built nothing in this box, and I wrote none of the six earlier reviews.

**What I reviewed**
- HEAD aa5333f on branch lineage4-work, with a clean working tree.
- Register 0.76.0, sha256 f93c625a…
- The vendored framework 5.5.52: validator 1.22.0, shapes 1.239.0, vocabulary 1.187.0.

**Where my work is**
- Scratch directory: `/tmp/rv7_YicznC`, a new directory.
- `mk.sh NAME` makes a fresh clone of HEAD and copies the 8 IPage-v* tags into it.
- `rc.sh` runs the command of item 1. Its logs are `<clone>.rc.log`.
- `scripts/ipshapes.py REG SHAPES PLANT…` runs IPage's shapes 1.5.0 alone on the register plus the plants, as check 10 does, and lists (focus, code, value).
- `scripts/fw.sh NAME PLANT…` runs the framework's validator on the register plus the plants (output in `comb/`).
- The plants are in `plants/`.

## 0. Are the earlier defects repaired? Can the rules be defeated?

**The defects, with my own plants in the live register (Lineage 5)**

Plant file `m0`:
- `ipshapes` gives `('T_D1','IPD_EVIDENCE')`, `('S_N1','IPD_EVIDENCE')`, `('QR1','IPR_CARRY','S_D2')` and `('QR1','IPR_CARRY','S_N2')`.
- Clone f7 (m0 in the register, with LICENSE changed after its hash was recorded) gives three FAIL lines and `RELEASE CHECK: FAIL`:
  - `FAIL every recorded verification ... -- UNVERIF. E_CF: hash mismatch: recorded c71d239df91726fc, actual 899a0b863de3f56b`
  - `FAIL the register holds under IPage's own shapes`
  - check 4 FAIL, from the bare planted records

| Defect | My plant | Result |
|---|---|---|
| D1 | Done task T_D1, ArtifactEvidence on VERSION.txt with no hash | IPD_EVIDENCE refuses it. Repaired. |
| N1 | Done story S_N1. Its only hashes sit on a TestEvidence and on a ReleaseEvidence package hash. | IPD_EVIDENCE refuses it. Repaired. |
| D1/N1, changed file | S_CF has a hashed ArtifactEvidence on LICENSE. LICENSE is then changed. | Check 5 FAIL (hash mismatch). Repaired. |
| D2 | S_D2 is carried over, re-ranked after the review, and re-planned after it only into Q0, an earlier box that is still running | IPR_CARRY refuses it. Repaired. |
| N2 | S_N2 is re-planned after the review into Q2, a later box already Done | IPR_CARRY refuses it. Repaired. |
| M1, M2, K1, K2, P1, P2, Q1–Q3, O4 | Their probes, in my HEAD run (item 1) | All PASS. |
| U1 | `u_my`: untyped Xu closes Bx1 and flags SC | `('Xu','IPW_FORM')`. Repaired. |
| U3 | `u_my`: SC's score is a RICEScore with two times | `('ScR','IPW_FORM')`. Repaired. |
| U5 | `u_my`: Iteration By with no state, its only member Done | `('By','IPW_FORM')`. Repaired. |
| U-probes | Item 1 | `PASS IPage's rule IPW_FORM refuses the planted probe D17_untypedreview`, and the same for wsjfscore, untypedscore and nostatebox. |

**Does IPW_FORM remove the class of fault? No.**

What IPW_FORM now covers:
- records found by the properties IPage's rules read (closesIteration, flagsForCarryOver, hasPriorityScore, scoredAt, heldAt, plannedInto and the evidence properties);
- boxes typed as boxes.

What the framework also reads to derive a box's state: two more properties, on any node, whatever its type. Rule R1 in shapes 1.239.0 (lines 7391–7452) discounts:
- a member that any node `outScopes`;
- a box that any node `dissolvesContainer`. Such a box gets no derived Done, and the Cancelled check is satisfied.

How the framework checks those two records:
- `PartialScopeDeclarationShape` and `ContainerDissolutionShape` find them by `sh:targetClass` only.
- `ContainerDissolutionShape` holds the rule "this dissolution would hide open work".

IPW_FORM does not pin, type or target either property, and no IPage rule reads them.

**Cases that get through.** Each was planted in the live register with a base plan and a package (plant `base`: box Bx1 of Lineage 5, Done story Sd with hashed evidence, story SC In Progress, planning ceremony, typed review Rv for Bx1, held after its start, closing Sd).

| # | What the record does while the fault stands | IPage's shapes | Framework, Violation lines against a control | Gate |
|---|---|---|---|---|
| **V1** | Bx1 is Done. Its typed review Rv records no `closesIteration` and flags nothing. An untyped node X `outScopes` SC, so SC is neither Done nor flagged for carry-over. It is never re-ranked or re-planned. | `base + v1`: `conforms True []` | `v1` against `ctl0` (base alone): the only difference is that `Bx1 L1: a container's asserted state disagrees with the state derived from its members` **disappears**. Nothing names X. | Clone f1: `PASS every recorded verification ...` and `PASS the register holds under IPage's own shapes`. The only FAIL is check 4 (38 Violations: Sd 21, SC 12, Pl1 2, Bx1 2 (L3 duration, L4 deployment), Rv 1 (G167)). These are bare-record completeness lines that the control has too. None is on Bx1's state, X, or SC's carry-over. **Gets through.** |
| **V2** | Box Bx1 is set Cancelled, with SC (In Progress) and Sd in it. No review exists. An untyped node Z `dissolvesContainer Bx1`. SC is dropped without review, carry-over or re-plan. | `conforms True []` | `v4` against `c4` (the same with no Z): both `Bx1 L1: ... asserted state disagrees ...` and `Bx1 L1: this container asserts Cancelled with no dissolution behind it` **disappear**. Nothing names Z. A typed dissolution would be refused here ("would hide open work"). | Clone f2: checks 5 and 10 PASS. The only FAIL is check 4 (35 Violations, all on Sd, SC and Pl1, bare records). **Gets through.** |
| — | V1 with X typed as a well-formed `PartialScopeDeclaration` (declaresGapFor Lineage05, describesUncoveredScope, decidedBy Owner) | `conforms True []` | Again only the Bx1 disagreement disappears. | An owner decision that the framework allows. See O1. |
| — | V2 with a dissolution of a Done box that has a review | — | `v3` against `ctl0`: no difference. The disagreement line stays. | Caught. |
| — | Carried work re-planned into a later Proposed box that a typed dissolution dissolves | `conforms True []` | `B8 L1: a container's asserted state disagrees ...` appears. | Caught. |
| — | An untyped node used as a box only through `memberOfContainer`, with Done asserted | IPD_EVIDENCE targets it | `Su L1: memberOfContainer must point to a real container.` | Caught. |
| — | An untyped review that names its box, a time and the closed box | Only `Value does not have class backlog:SprintReviewCeremony`, with no `IPW_FORM:` code | — | Caught by check 10. See O2. |

V1 is the fault that AC4_D17_2 names: "a review leaves a member story neither Done nor flagged for carry-over". It closes its box through a record that IPW_FORM does not see.

V2 ends a box with no review and hides open work. It does this through a record that the framework finds by class alone. That is the same class of fault as U1.

## 1. The release check on a clean clone of HEAD

`cd /tmp/rv7_YicznC/clean && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest`

- It ran from 16:19:08 to 16:23:41 and exited 0.
- It printed **66 PASS lines and no FAIL line**, then `RELEASE CHECK: PASS`.
- Among the PASS lines:
  - `PASS every recorded verification is checked by the framework's evidence bridge -- 3571 verified, 52 report(s) ..., 26 recorded deletion(s), 190 fact(s) of earlier runs moved on since, 5 evidence file(s) replaced by a newer version`
  - `PASS the register holds under IPage's own shapes (its lineage rules)`
  - `PASS the framework's concurrency rule accepts the planted governed pair`

## 2. My own faults (each in its own clone, full release check, at most two at once)

| Story | Clone | Fault | Result |
|---|---|---|---|
| D10_3 | f5 (live register) | Lineage 4's role set to `LR_Production` | `FAIL the register conforms to the framework's shapes -- 2 Violation`: `GOV_ROLES` and `GOV_NOGOVERNOR` on Lineage04. Also `FAIL Lineage04 holds clean under the current shapes`, then `RELEASE CHECK: FAIL`. Caught. |
| D16_2 | f3 (live register) | S16a: hashed ArtifactEvidence on README.md, plus a ReviewEvidence `LICENSE#section-2` with no hash for LICENSE. S16b: ArtifactEvidence on VERSION.txt carrying README's hash. | `FAIL ... UNVERIF. E16b1: hash mismatch: recorded f07f4f6847304fdd, actual 6169104f6ef34c75`, and `FAIL the register holds under IPage's own shapes` (`('S16a','IPD_EVIDENCE')`), then `RELEASE CHECK: FAIL`. Caught. |
| D17_2 | f4 (live register) | Carried story S7: re-ranked after the review, re-planned into a later Proposed box, but its planning event is dated one second before the review | `FAIL the register holds under IPage's own shapes` (`('Rv7','IPR_CARRY','S7')`), then `RELEASE CHECK: FAIL`. Caught. Control f6 (the planning event at the review's time) gives `PASS the register holds under IPage's own shapes`. |
| D16/D17 | f7 (live register) | D1, N1, changed file, D2, N2 | See item 0. Caught. |
| D17_2 | f1, f2 (live register) | V1, V2 | Checks 5 and 10 PASS. **Not caught.** |

## 3. False claims in the nine artifacts and in checks 11 and 12

**Checked and true**
- The vendored copy equals the published `5adf478` ("v5.5.52 public distribution"): `diff -rq` of 01–03 is empty, and VERSION.txt reads 5.5.52.
- `.backlog-guard.json`, both hooks, the CI workflow and `.claude/settings.json` name 5_5_52.
- The D10_3 artifacts and check 11 hold no false claim.
- The dated counts in the verification reports are dated accounts of past runs. 66 PASS matches D17_2 §13.
- Check 12's description of IPW_FORM is true of the records it lists:
  - a node closing a box or flagging carry-over is a typed review;
  - a score is any object of hasPriorityScore;
  - any node with a time held;
  - a box has exactly one state.
- IPR_CARRY's "not dissolved" holds: a dissolved box that asserts Proposed is refused by the framework.

**False today**
- **D17_2 analysis, "After the sixth review"**: "IPW_FORM now finds every record the framework reads by the properties it reads".
  - Why it is false: the framework also reads `outScopes` and `dissolvesContainer` on any node to derive a box's state. IPW_FORM finds neither (V1, V2).
- **D17_2 analysis, row 1** (a review leaving a member neither Done nor flagged; "Left for IPage: none").
  - Why it is false: IterationNotCleanedShape reads only a review that records `closesIteration`. A box closed by a review without it, with the member out-scoped by an untyped node, is refused by no rule (V1).
- **D17_2 analysis, row 3** ("A closed box that no review names → IPR_NOREVIEW").
  - Why it is false: a box that ends Cancelled through an untyped dissolution, with an open member, has no review, and nothing refuses it (V2).
- **D16_2 analysis, paragraph on boxes**: "so a box is Done only when every member not carried over by its review is Done; IPage's rule IPW_FORM makes that review a typed review for that box".
  - Why it is false: a member out-scoped by any node is discounted (V1).
- **D16_2 design, "After the fifth review"**: "IPW_FORM now pins every property the two rules and check 5 read".
  - Why it does not stand: the claim is undated in its present tense. In addition, the bridge that check 5 runs reads `hasPackageSHA256` and `hasTestId`, which IPW_FORM does not pin. This part is minor, because IPD_EVIDENCE does not rely on them.

## 4. What the framework already refuses (shapes 1.239.0)

**D16**
- Rows 1–3: true.
  - EvidenceBoundDoneShape and ItemCompletenessLinkageShape target work items.
  - My plant `bu` shows `L2: a Done item must carry at least one bridge-verified Evidence artifact`.
- Row 4: true.
  - The bridge compares a hash only in `check_artifact`, and only on exact `ArtifactEvidence` (backlog_evidence_bridge_v1_1_0.py, lines 101–116 and the KINDS list).
  - IPage's part holds for D1, N1 and the changed file (item 0).
- The box paragraph is false (item 3).

**D17**
- Row 2: true. See SprintReviewCeremonyShape, lines 5273–5291.
- Row 1: the framework part is true only for a review that records `closesIteration` (lines 5313–5323). The "none left" part is false (V1).
- Row 3: the framework part is true (no rule). IPage's part is incomplete (V2).
- Row 4: the framework part is true (advisory only). IPage's part holds for every case I planted on the carry-over itself.

## 5. The criteria, from my own runs (on the HEAD clone)

**The framework's tools**
- Validator on the register: `results : 0 Violation, 275 Warning`, `VERDICT : CONFORMANT`, exit 0.
- `--validate-lineage Lineage04`: `counts : 0 Violation, 217 Warning`, `holds clean under CURRENT, live shapes`, exit 0.
- Order check (`backlog_lineage_order_check_v1_25_0.py`): `VERDICT : PASS`, exit 0. The three stories are disclosed as `PLANNED_LATE ... 7f284bc < ... 6baf2fc`.
- The archive: the release check's holds-clean and archived-digest lines PASS (item 1).

**The acceptance criteria**
- **AC4_D10_3: holds.** Evidence: items 1, 2 (f5) and 3, and X_Rules reads 0 on the Done copy.
- **AC4_D16_2: holds.** Every fault I planted is refused: D1, N1, a changed file, an unhashed review record, a wrong hash, and a container with no type. The register passes, and X_Done reads 0 on the Done copy.
- **AC4_D17_2: does not hold in full.**
  - A review that leaves a member neither Done nor flagged gets through (V1).
  - A box that ends with no review and hides open work gets through (V2).
  - The rest holds: IPR_NOREVIEW, IPR_CARRY and IPW_FORM refuse every case of D2, N2, M1, Q1–Q3 and U1–U5 that I planted.

**The Definition of Done (DoD4)**
- `scripts/dod.py` runs DoD4_1–7's ASK queries.
- On the register: all false, so they hold.
- On the Done copy (2ee8fd84…):
  - DoD4_3–7 are false, so they hold.
  - DoD4_1 and DoD4_2 are true. The stories have no `hasEvidence` or `verifiedBy` yet. These are owed by the close.
- DoD4_8 holds (0 Violation). DoD4_9 holds on HEAD (item 1).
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

- **V1** (against AC4_D17_2; makes the claims of item 3 false: the D17_2 analysis, row 1 and "After the sixth review", and the D16_2 analysis box paragraph)
  - What is wrong: an untyped node that `outScopes` an unfinished member lets a reviewed box be Done while that member is neither Done nor flagged, and never re-ranked or re-planned.
  - Why nothing refuses it: IterationNotCleanedShape needs `closesIteration`, PartialScopeDeclarationShape finds by class, and IPW_FORM does not target `outScopes`.
  - Evidence: `v1` against `ctl0`; clone f1, where checks 5 and 10 PASS.
  - Possible remedy:
    - IPW_FORM targets `sh:targetSubjectsOf backlog:outScopes` with `sh:class backlog:PartialScopeDeclaration`.
    - A review of a Done box of a governed lineage records `closesIteration`, or an IPage rule reads every member of a Done box: Done, flagged by its review, or out-scoped by a typed declaration.
    - Add a probe.
- **V2** (against AC4_D17_2; makes the D17_2 analysis row 3 and its "After the sixth review" false)
  - What is wrong: an untyped node that `dissolvesContainer` a box lets the box end Cancelled with an open member and no review.
  - Why nothing refuses it: ContainerDissolutionShape ("would hide open work") finds by class only, and IPR_NOREVIEW reads only Done.
  - Evidence: `v4` against `c4`; clone f2, where checks 5 and 10 PASS.
  - Possible remedy:
    - IPW_FORM targets `sh:targetSubjectsOf backlog:dissolvesContainer` with `sh:class backlog:ContainerDissolution`.
    - Add a probe.

## Observations

- **O1.** An owner-decided, well-formed PartialScopeDeclaration, or a typed dissolution after out-scoping, removes a box member mid-lineage with no carry-over. The framework accepts it.
  - Whether a governed Delivery box may close this way, rather than by carry-over, is not stated in the D17 artifacts.
  - It is worth a ruling at the retrospective.
- **O2.** The `sh:class` constraints of FormReviewShape and FormIterationShape carry no `IPW_FORM:` message.
  - An untyped review that is otherwise complete is refused only with pySHACL's default words.
  - The live register is still refused (check 10), but a probe step that requires `IPW_FORM:` would not see it.
- **O3.** Earlier observations, not re-tested and still open:
  - future-dated scores and plans;
  - a plan into a box that the story never joins;
  - check 5 bridges only the live register;
  - the gate does not itself confirm that the guard, the hooks and CI read 5.5.52;
  - the register and the archive validated together give 2 Violations, older than this box.
- **O4.** The published framework is now at 5.5.53 (`4a87477` reads 5.5.53). AC4_D10_3 names 5.5.52.

## Verdict

**NOT CLOSEABLE.** Under IP-R13:

- AC4_D17_2 does not hold in full (V1, V2).
- The false claims of item 3 stand in the D16_2 and D17_2 analyses and in the D16_2 design.
- AC4_D10_3 and AC4_D16_2 hold.

Finished 2026-12-02T16:55:50Z
