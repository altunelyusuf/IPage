# Box 4 of Lineage 4 — independent review

Started 2026-12-02T11:18:57Z. Reviewer: Claude Opus 5.5 (claude-opus-5-5), a separate agent that did not build the box.
The review covers HEAD 50f3b71 on branch lineage4-work. Scratch work was done under /tmp/rv. Each run used a fresh clone with the 8 IPage-v* tags copied in.

## 1. The release check on a clean clone

```
cd /tmp/rv/clone && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest
```
The run took 3m48s and printed 36 PASS lines and no FAIL line. Among them:
```
PASS the register conforms to the framework's shapes -- results     : 0 Violation
PASS the framework's concurrency rule accepts the planted governed pair
PASS the framework's rule on Done without evidence refuses the planted probe D16_noevidence
PASS the framework's evidence bridge leaves the planted changed file unverified
PASS IPage's rule IPR_NOREVIEW refuses the planted probe D17_noreview
PASS IPage's rule IPR_CARRY refuses the planted probe D17_carry
RELEASE CHECK: PASS
```

## 2. Faults I planted myself (none of them is the fault the reports planted)

All runs used the same command as item 1, each on its own copy.

| Story | Where | Fault I planted | Result |
|---|---|---|---|
| Take-up (D10_3) | probe | In copy A, I removed `governsLineage` from probe_D10_governedpair. | `FAIL the framework's concurrency rule accepts the planted governed pair` |
| D16_2 | probe | In copy A, I added `pr:E1 backlog:attestsCriterion pr:AC1` to probe_D16_unattested. | `FAIL the framework's rule on an unattested criterion refuses the planted probe D16_unattested` |
| D16_2 | live register | In copy C, I deleted `05-lineage/box4_3_D8_analysis_v1_0_0.md`, the evidence file of a Done story. | `FAIL every recorded verification ... -- UNVERIF. Ev_4_Story4_D8_2_Analysis: spec not found` |
| D16_2 | live register | In copy B, I appended a line to `05-lineage/box4_3_D8_verification_v1_0_0.md`, the evidence file of the Done story Story4_D8_2. | **`PASS every recorded verification is checked by the framework's evidence bridge`**: the change is not caught (defect D1). |
| D17_2 | live register | In copy B, I added a Done box of Lineage 5 with a review that closes it and flags a story for carry-over. The story was never re-ranked or planned again. | `FAIL the register holds under IPage's own shapes ... no score made at or after the review ... or no planning event into another box`. Run alone, IPage's shapes name IPR_CARRY, IPP_BASEPLAN and IPP_PACKAGE. |
| D17_2 | probe, pyshacl directly | `/tmp/rv/plant/carry_earlier.ttl`: a story carried over from Box1 has a new score. Its only planning events are the old one into the earlier Box0 and the one into Box1 itself. | IPage's shapes print only `['IPP_BASEPLAN', 'IPP_PACKAGE']`, and **IPR_CARRY does not fire** (defect D2). |

The overall verdict of every release-check copy was `RELEASE CHECK: FAIL`. Copy B failed because of the register plant, not because of the changed file.

## 3. Claims in the nine artifacts and in checks 11 and 12, checked against the present

I checked these claims and found them true:
- The vendored copy is identical to the published 5.5.52. I ran `diff -rq` against a clone of github.com/altunelyusuf/backlog-roadmap-framework at 5adf478: no difference in 01, 02 or 03, and the VERSION file is the same.
- The guard's configuration, both hooks, the CI workflow and `.claude/settings.json` all name `backlog-roadmap-framework-v5_5_52`.
- The version changes of the shapes, vocabulary and reference register are as stated.
- The changelog statements about CT-S29, S30 and S31 are true. The shapes call CT-S31 a defect.
- Practice guide 1.2.1, line 57, says what the analysis quotes ("four files").
- The concurrency rule prints its refusal once under 5.5.49 and zero times under 5.5.52, both on the probe and on a register copy with Lineage05 set Scoped (`s_49: 1, VERDICT NON-CONFORMANT (1)`; `s_52: 0, CONFORMANT`).
- The bridge hash `6169104f6ef34c75` matches VERSION.txt.
- All 36 lines are PASS.
- The review counts are right: Lineage 4's Done boxes It4_1, 2, 3 and 8 each have one review.
- IPage's shapes 1.4.0 are in the archive.
- The code of checks 11 and 12 matches its description.

These claims are false today:
- **D10_3 analysis**: "Three probes have new versions." Four probe files changed between 5.5.49 and 5.5.52: finding_kind_probe (1.0.3 to 1.1.0), lineage_scope_probe (1.2.0 to 1.3.0), story_step_probe (1.5.0 to 1.7.0) and urgency_tool_probe (1.1.0 to 1.2.0). This is defect D3.
- **D16_2 analysis, row 1**: "EvidenceBoundDoneShape ... A task inherits the obligation from the item it was planned for." EvidenceBoundDoneShape has no clause that lets a task inherit. The inheritance clauses belong to GovernedDoneShape and to the harness rule. My plant `/tmp/rv/plant/task_inherit.ttl` was a Done task with no evidence, planned from a story that has verified evidence. The framework refused the task itself: `[Violation] T1 L2: a Done item must carry at least one Evidence artifact.` This is defect D4.
- **D16_2 analysis, row 4**: the bridge "naming the hash mismatch or the missing path. IPage's release check ... fails on any such record that is not history", with only a probe left for IPage. This is false for an evidence record that carries no hash. See defect D1.
- **D17_2 analysis, row 4**: the text in quotation marks, "can be recovered with an ordinary planning event", is not the advisory's wording. Shapes line 2972 reads: "Recovering or carrying forward unfinished work is achievable today with an ordinary PlanningEvent into a new iteration". This is defect D5.

## 4. What the framework already refuses, against shapes 1.239.0

- **D16, rows 1 to 3.** These are true: EvidenceBoundDoneShape has the no-evidence and not-verified forms, and ItemCompletenessLinkageShape has the L2 rule (no Definition of Done) and the L3 rule (criterion not attested). The exception is the task-inheritance sentence (D4). Iteration is a WorkItemContainer, not a WorkItem, so these rules do not judge a box directly. The claim "a box's Definition of Done rests on its members' evidence" still holds. My plant `/tmp/rv/plant/box_dirty.ttl` set a box Done while a member was in progress and gave it a review without `closesIteration`. The framework refused it with "L1: a container's asserted state disagrees with the state derived from its members." The analysis credits this to story D17, but it is the framework's container-state rule (observation O1).
- **D16, row 4.** This claim is false (D1).
- **D17.** The analysis is true:
  - IterationNotCleanedShape and the four L1 rules of SprintReviewCeremonyShape are as stated.
  - The framework has no rule for a Done box with no review. On probe_D17_noreview, the validator names only membership, identifier, duration and deployment on Box1, and nothing about a review.
  - Carry-over is only an advisory (Warning) in the framework.

## 5. The criteria, from my own runs

Framework runs on the HEAD clone:
- `backlog_validate_v1_22_0.py <register>`: `VERDICT : CONFORMANT (0 violations ...)`, exit 0.
- `--validate-lineage Lineage04`: `0 Violation, 217 Warning ... holds clean`, exit 0.
- `backlog_lineage_order_check_v1_25_0.py`: `VERDICT : PASS`, exit 0. It lists the three box-4 stories as disclosed PLANNED_LATE.

Results by story:
- **AC4_D10_3: holds.** The copy is the published one, the guard and CI read it, the register and archive are conformant, the probe is accepted only under 5.5.52, and X_Rules reads 0 on the Done copy.
- **AC4_D16_2: does not hold in full.** It holds for no evidence, for an unattested criterion, for a missing Definition of Done and for a missing evidence file. It fails for a changed evidence file when the evidence record carries no hash (D1).
- **AC4_D17_2: does not hold in full.** It holds for a box with no review, for a review that leaves a member unclosed, and for carry-over with neither a new score nor a new planning event. It fails when the "later box" is an earlier box (D2).
- **DoD4.** I ran the ASK queries of DoD4_1 to DoD4_7 on the copy with the three stories set Done:
  - DoD4_3 to DoD4_7 hold. The refinements are dated 10:42:12 and the box opened at 10:56:54. The verification and validation tasks exist, and each criterion names its artifact.
  - DoD4_1 (evidence) and DoD4_2 (verifier) do not hold yet. Both are written at the close, so they are owed by the close, not broken.
  - DoD4_8 holds (0 violations) and DoD4_9 holds (PASS) on HEAD.

## 6. The readings, from the framework's runner with `--archive`

```
python3 backlog_run_measures_v1_1_0.py <register> --archive 05-lineage/archive/interactive_page_lineage_abox_archive_v1_3_0.ttl --objective <O>
```

| Objective | Register as it is | Copy with the three stories Done |
|---|---|---|
| Obj4v2_X_Rules | 1 | 0 |
| Obj4v2_X_Done | 1 | 0 |
| Obj4v2_X_Review | 1 | 0 |
| Obj4v2_A_Phases | 2 | 0 |
| Obj4v2_Execution | 11 | 8 |
| Obj4v2_Mission | 10 | 7 |

## Defects

- **D1 (D16_2: criterion and analysis).** A changed evidence file of a Done story is not refused.
  - **Evidence.** In copy B, I appended a line to the evidence file of Story4_D8_2. The release check still printed `PASS every recorded verification ...`. The bridge prints `UNVERIF. Ev_4_Story4_D8_2  spec exists but no --test-command given`, and check 5 counts that line as a "report whose proof is the box's independent review" (`elif "no --test-command given" in l`) before it looks at anything else.
  - **Cause.** The evidence the box tool writes is a TestEvidence record with no `hasArtifactSHA256`, and the register asserts `evidenceVerified true` on it. Check 5 does not filter by lineage, so a Delivery lineage closed the same way has the same gap.
  - **Effect.** AC4_D16_2 says the gate refuses "evidence whose file ... is ... changed", and the analysis says nothing is left for IPage but a probe. The probe works only because it carries a hash.
- **D2 (D17_2: criterion).** IPR_CARRY accepts any planning event into a box other than the reviewed one, including an earlier box, and it does not compare dates. AC4_D17_2 asks for work "planned into a later box".
  - **Evidence.** `/tmp/rv/plant/carry_earlier.ttl`: a story carried over from Box1 whose only other planning event is the old one into Box0. IPR_CARRY does not fire.
- **D3 (D10_3 analysis).** The analysis says three probes changed; four did.
- **D4 (D16_2 analysis).** It wrongly says a task inherits EvidenceBoundDoneShape's obligation (plant task_inherit).
- **D5 (D17_2 analysis).** The quotation of the carry-over advisory is not its wording.

## Observations

- **O1.** The box-level part of D16 rests on the framework's container-state rule (L1, asserted state disagrees with derived state), not on story D17. The D16 analysis should name that rule.
- **O2.** The register's It4_4 title still reads "Box 4, package 4: D16, D17, D15", but D15's successor moved to box 6.
- **O3.** The check-12 description says a hash mismatch is "the case the check above treats as a failure". Check 5 counts the mismatch of an earlier run's fact as history, so it is a failure only for other records.
- **O4.** The D16 design says each probe holds "one fault". Each probe carries many incidental violations, and the step reads only the rule's words.
- **O5.** The IPR_CARRY probe lacks both legs (score and plan), so a rule that checked only one of them would still pass it. One probe per leg would be stronger.
- **O6.** IPR_NOREVIEW's message says "IPage's governance lineage", but the query accepts any governing lineage.

## Verdict

**NOT CLOSEABLE.** Under IP-R13, AC4_D16_2 (D1) and AC4_D17_2 (D2) do not hold in full, and the false claims D1 and D3 to D5 stand. AC4_D10_3 holds. The remedies (a hash or re-runnable command required on the evidence of a Done item of a governed Delivery lineage, with its probe; IPR_CARRY requiring a planning event dated at or after the review; corrected wording) go to the retrospective or to change management in this box.
