# Second independent review of box 3 of Lineage 4 (IPage, Governance lineage)

Started: 2026-12-02T00:08:13Z. Reviewer: Claude Opus 5.5 (claude-opus-5-5). This is a fresh session: it did not build the box and did not write the first review. Version 1.1.0.

All runs used clean clones of HEAD `742d28f` (branch lineage4-work) under /tmp. The six IPage-v* tags were copied in, and the vendored framework 5.5.49 was used. Scratch files are under /tmp only.

## 0. The first review's five defects

| Defect | Repaired? | Evidence |
|---|---|---|
| 1. AC4_D9_2 did not hold (Owner as discusser, only box) | **Yes** | Shapes 1.4.0 add IPP_FORECAST_OWNER, IPP_BASEPLAN and IPP_PACKAGE. Three new probes are run by step 10. My live-register plants F, B and P (item 2) are each refused by IPage's rule alone, and the framework's FD_UNDISCUSSED, BP_NOBASEPLAN and RNP_SPRINT_NOPKG stay silent on them. |
| 2. D6 verification, "no warning names … missions" | **Yes** | Part 3 now names the two mission warnings and GOV_UNBOUND_EARLIER. My validator run shows exactly those (`2 x … no goal contributes … on: Mission_L5, Mission_L6`, `2 x … no Goal-stage output …`, `1 x GOV_UNBOUND_EARLIER on: Lineage04`). |
| 3. False claims about the framework's rules | **Yes** | The D9 analysis table, the D9 design and the v1.6.0 paragraph of the release check now match the shapes. FD_UNDISCUSSED reads `forecastDiscussedBy ?db` (any role). BP_NOBASEPLAN has `FILTER EXISTS { ?other … }`, so it exempts only an only box. RNP_SPRINT_NOPKG judges planning events. |
| 4. Undated present-tense claims | **Yes** | D6 design: "Before this story (commit 6c21a05) …". D8 analysis: "at this analysis. Release check 1.5.0 …". D9 analysis: the sentence is gone. |
| 5. Misattribution in missionSource | **In the register, yes; in the D6 design, no** | Both missionSource values now say IP-R1 carries the work "forward to narrow lineages". They take "the repair of the rule shapes first" from the closure report, and Closure_L3's summary does contain it. The D6 design still repeats the old attribution (defect A below). |

## 1. The release check on a clean clone of HEAD

```
cd /tmp/r2main && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_6_0.py --write-manifest
...
PASS the register holds under IPage's own shapes (its lineage rules)
PASS IPage's rule IPQ_ORDER refuses the planted probe D8_order
PASS IPage's rule IPP_FORECAST_OWNER refuses the planted probe D9_owner
PASS IPage's rule IPP_BASEPLAN refuses the planted probe D9_solebox
PASS IPage's rule IPP_PACKAGE refuses the planted probe D9_nopackage
PASS the framework's rule on concurrent lineages refuses the planted probe D8_two
PASS the framework's rule RNP_SPRINT_NOPKG refuses the planted probe D9_packages
PASS the framework's rule FD_UNDISCUSSED refuses the planted probe D9_forecast
PASS the framework's rule BP_NOBASEPLAN refuses the planted probe D9_baseplan
RELEASE CHECK: PASS        (exit 0, 2 min 41 s)
```
The check printed 28 PASS lines and **no FAIL line**.

## 2. Faults I planted in the live register, each in its own clone

None of these plants is one the reports used. For each plant I ran the release check, then IPage's shapes directly with pyshacl, then the framework's validator.

| Plant | Change in the copy | Release check | IPage's shapes alone | Framework's validator on the target fault |
|---|---|---|---|---|
| Q: queue order | Lineage05 given ordinal 7, `LS_Goaled`, `parentLineage Lineage04`; Lineage06 (ordinal 6) still Opened | `FAIL … IPage's own shapes (its lineage rules) -- … still waits at Opened …` · `RELEASE CHECK: FAIL` | `IPQ_ORDER` on Lineage05 | no L1 (2 side violations: Mission_L5 L2, Profile) |
| T: two unconnected active | Lineage05 (the right first) set `LS_InProgress`, no link | `FAIL … framework's shapes -- 4 Violation` · `RELEASE CHECK: FAIL` | conforms (right) | `[Violation] Lineage05 L1: this lineage and another are both active …` |
| F: forecast owner | A Lineage05 objective whose forecast is discussed, at a later time, by `pcl:ZR_SomeAgent` | `FAIL … IPage's own shapes … not discussed with the Owner …` · `FAIL` | `IPP_FORECAST_OWNER` on ZR_Cp5 | no FD_UNDISCUSSED (16 side violations on the bare objective) |
| B: base plan | Lineage05's only box InProgress, on a roadmap package, base plan present but `isCurrentBaseline false` | `FAIL … no current base plan …` · `FAIL` | `IPP_BASEPLAN` on ZR_It5_1 | no BP_NOBASEPLAN |
| P: package | Lineage05 box with a current base plan; its package targets it but is on no roadmap | `FAIL … targeted by no package … placed on a roadmap …` · `FAIL` | `IPP_PACKAGE` on ZR_It5_1 | no RNP_SPRINT_NOPKG |

Each of IPage's four rules fires on a fault in the live register, and each fires alone among IPage's rules. The framework's concurrency rule fires on plant T.

## 3. Claims checked against code, register, archive and git

I checked every sentence of the nine artifacts, of the step 10 and v1.6.0 text of release check 1.6.0, and of the two missions. These all hold today:
- D6 analysis: 32 node shapes and 28 named rules at 8b7cb0d; Lineage 3 has 7 Done and 8 Cancelled; PSD3 out-scopes S6, S7, S8, S10 and S11 and is `decidedBy Owner`; the hand-over log has no outgoing row to RDODI.
- D6 design: the template is 1.3.0 with `foundation` and `Mission_{L[2:]}`; open_lineage is 1.5.0; the Roadmap query is `IF(?c>0,0,1)`.
- D6 verification parts 1 to 4 (item 5).
- D8 analysis and design: the shape's statusRank 2 to 6, its connections and `maintainedBy`; Lineage 4 opened under AgenticAdaptive and adopts RS_ConcurrentLineages; 1.3.0 is in the shapes archive; Find_4_ProbeRoleByLabel exists.
- D8 and D9 verifications: the runs are anchored to f5b2b4f and b03731b, and 69c5ffe relabels the step.
- D9 analysis and design: the four rule sets are in both lineages' adoptsRuleSet; the three shapes are as described; A_Planning counts D9, D13, D14 and D18.
- Release check: step 10 lists eight probes, which match the code; the v1.6.0 paragraph matches the shapes.
- Mission_L5: there are 28 rule shapes. Mission_L5 and Mission_L6, missionSource: the closure report contains the quoted clause; Mission_G4 is accepted on 2026-11-08.

One claim is false today:

**A. D6 design, "Who decides the mission":** "Its source names … the Owner's ruling IP-R1 (carry the open work forward to narrow lineages, the rule shapes first)". IP-R1's statement (Ruling_IP1, line 535 of the register) does not contain "the rule shapes first". Its order clause is "the Delivery lineages open one at a time". The missionSource it describes was corrected in b03731b to credit that clause to the closure report, so the design now misdescribes both IP-R1 and the record. This is the same misattribution as the first review's defect 5. It was repaired in the register but not in this artifact. The sentence is undated.

## 4. Do the two queued missions come from verified gaps only?

- Archive 1.2.0: Closure_L3 says Lineage 3 did not deliver "rules as shapes that actually refuse a page …, a measured release path, or the hand-over". PSD3_OutRDODI out-scopes S6, S7, S8, S10 and S11 (`decidedBy Owner`). That leaves S5, S12 and S13.
- S5 is open in part. Shapes 1.4.0 hold the 28 RuleCheck shapes, but no release-check step runs a page measurement and then these shapes. Step 3 runs self-tests only.
- S12 is open. No step compares a re-run with recorded figures; `release_facts/` holds validator output only.
- S13 is open. HANDOVER_LOG.md has no outgoing row to RDODI.

Mission_L5 (S5 + S13) and Mission_L6 (S12) come from these gaps only. **Verified.**

## 5. Criteria and the Definition of Done, with my own runs

```
backlog_validate_v1_22_0.py <register>                         results: 0 Violation, 266 Warning; VERDICT : CONFORMANT   (exit 0)
backlog_validate_v1_22_0.py --validate-lineage Lineage04 <reg> 0 Violation, 206 Warning; holds clean under CURRENT, live shapes
backlog_lineage_order_check_v1_25_0.py <register>              Lineage04 ORDERED outputs=5 items=93; VERDICT : PASS   (exit 0)
```
(Note: `--validate-lineage` with the full IRI answers "no real Lineage named … found". The local name works.)

**The corrections:**
- **AC4_D8_2 (corrected at analysis): justified.** Plant T is refused by the framework's L1 alone, and plant Q by IPQ_ORDER alone.
- **AC4_D6_2 (corrected at verification): justified.** The order check passes over a lineage with no stage output (NO_OUTPUTS), and its output names only Lineage04. The first wording had no check that could run.
- **AC4_D9_2 (corrected at analysis, comment corrected after the first review): justified now.** The comment says the framework covers the faults "in part" and names IPage's three rules for the rest. Plants F, B and P show both halves.

**Per story:**
- **D6: AC4_D6_2 holds.** Roadmap reads 0. Lineages 5 and 6 are `LS_Opened` and `LR_Production`, governed by Lineage04, with missions and ordinals 5 then 6. The validator is conformant and the order check passes.
- **D8: AC4_D8_2 holds.** Step 10 passes on the live register and refuses both probes. Plants Q and T are refused. X_Order reads 1 now and 0 with the stories Done.
- **D9: AC4_D9_2 holds.** Every fault has a probe whose rule's own code is required (six D9 probes in all). The live register passes. Plants F, B and P are refused. A_Planning reads 4 now and 3 with the stories Done.

**DoD4**, by its stored ASK queries (rdflib) on HEAD and on a copy with D6_2, D8_2 and D9_2 Done:
- **DoD4_1 and DoD4_2:** they hold on HEAD and read *violated* on the Done copy. Each story has 0 `hasEvidence` and no `verifiedBy`. These are owed at the close, as the first review said.
- **DoD4_3:** holds (no verifier yet).
- **DoD4_4:** holds. The refinements are dated 2026-12-01T23:08:27 and It4_3 starts at 23:15:06.
- **DoD4_5:** holds. Each story has Verification and Validation tasks.
- **DoD4_6:** holds. Each criterion names its verification report.
- **DoD4_7:** holds. No criterion names Tool_MeasureGovernance.
- **DoD4_8:** holds (0 Violation).
- **DoD4_9:** holds (RELEASE CHECK: PASS, item 1).

## 6. Readings with the framework's runner (`backlog_run_measures_v1_1_0.py … --archive archive/…_v1_2_0.ttl --objective …`)

| Objective | Register as it is | Copy with the three stories Done | Target |
|---|---|---|---|
| Obj4v2_Roadmap | 0 | 0 | 0 |
| Obj4v2_X_Order | 1 | 0 | 0 |
| Obj4v2_A_Planning | 4 | 3 | 0 |
| Obj4v2_Execution | 12 | 10 | 0 |
| Obj4v2_Mission | 12 | 9 | 0 |

## Defects

1. **False claim in the D6 design (item 3, A).** The design attributes "the rule shapes first" to IP-R1 and says the mission's source does the same. Neither is true at HEAD: Ruling_IP1 has no such clause, and missionSource now credits it to Closure_L3. Remedy: correct the sentence to match the corrected missionSource.

## Observations

- **The register's Turtle comment over the corrections still says "corrected at analysis, before any build".** The corrected `rdfs:comment` values below it say the correction went into the same commit as the first build and that git cannot show the order. The comment is outside the nine artifacts and is not a record.
- **The "before" in time is not checked.** IPP_PACKAGE is structural. Its message says "Packages are chosen before a box opens", but the rule cannot see time, and the framework's Package has no date. The order in time rests on the framework's kick-off rule (RS_PlanBeforeStart), which the D9 analysis names. "Read against it at the box's end" likewise rests on the box tool's close, not on a rule.
- **IPP_BASEPLAN is stricter than the framework's ruling G231**, which exempts a first box. This is allowed for an adopting package and agrees with Del4_D9. Lineage 5's first box will need `backlog_box_step baseline`, which takes its pace from the whole register's earlier boxes, so Lineage 4's boxes give it one.
- **The D9 verification states the criterion with words it does not have.** Its bullets ("or a box opens that no package targets (IPage's IPP_PACKAGE)" and the like) extend AC4_D9_2's Gherkin, which was not changed after the first review. The extension is stricter, so nothing false follows.
- **Carried from the first review, still open:**
  - Tool_ReleaseCheck's `scriptFileName` still reads `release_check_v1_3_0.py`.
  - Mission_L5 and Mission_L6 are `decidedBy Owner` with `Origin_Derived` and no record of his acceptance.
  - The queued lineages are at `LS_Opened` with no Mission stage output.
  - The order check lists PLANNED_LATE for the three stories.
  - GOV_UNBOUND_EARLIER on Lineage04 is not yet answered. The D6 verification says it "is carried to the retrospective", and no record does this yet.
  - Gap_PageOntology_ProfilePageFormat and Gap_PageOntology_PageVersion are taken by no queued lineage.
- **Corrected artifacts kept version 1.0.0.** The D9 analysis, design and verification, and shapes 1.4.0 and release check 1.6.0, were changed after the first review without a new version. Each carries a "Corrected after the box's first review" note, and all are unreleased.
- **The D6 design reads more narrowly than the commit.** It says "No file other than the register changes". The commit of D6 (6c21a05) also added the analysis and the design, but the records were the only work product.

## Verdict

**NOT CLOSEABLE.** Under IP-R13:
- Every story's criterion holds: AC4_D6_2, AC4_D8_2 and AC4_D9_2, each corrected with facts.
- The first review's five defects are repaired in the register, the shapes, the release check and eight of the nine artifacts.
- One false claim stands: the D6 design's attribution of "the rule shapes first" to IP-R1 (defect 1).

Once that sentence is corrected, the box is closeable. DoD4_1 and DoD4_2 (evidence and verifier) are still owed at the close itself. The observations go to the retrospective.

## Re-check after 6ca81ca (2026-12-02T00:28:08Z)

Scope, set by the coordinator under the frozen brief: whether the D6 design still holds a false claim, and whether the repair adds a new false claim to that file or to the register's section comment.

What I ran:
- `git diff 742d28f..6ca81ca`. Three files changed: the D6 design (1 line), the register (1 Turtle comment line), and this review (added as written; `cmp` with the working file shows it identical).
- `git show f5b2b4f`. That commit adds both corrected `rdfs:comment`s on AC4_D8_2 and AC4_D9_2, together with shapes 1.4.0 and release check 1.6.0.
- Ruling_IP1 and the missionSource of Mission_L5 and Mission_L6 in the register, and Closure_L3's summary in archive 1.2.0.
- rdflib parse of the register: 20733 triples, no parse error.

What I saw:
- **D6 design, "Who decides the mission".** The sentence now gives IP-R1 as "carry the open work forward to narrow lineages". It gives "the repair of the rule shapes first" to the closure report. The list follows the five sources of both missionSource values, in their order. Closure_L3's summary contains the quoted phrase, and Ruling_IP1 does not claim it. The quote of Mission_G4 ("laid out as a roadmap of narrow Delivery lineages, … the repair of the rule checks first") matches its statement, with "each with its package" elided by the ellipsis. Defect 1 is repaired. The file's other sentences are unchanged and were checked in item 3.
- **Register section comment.** It now reads "corrected at analysis, before release, in the same commit as the first build (f5b2b4f) (the framework checks part of what they named)". This is true: f5b2b4f holds both the corrections and the first build. It agrees with the two comments below it. The first observation above is therefore settled.
- No new false claim is introduced in either file.

**Verdict after 6ca81ca: CLOSEABLE.** Under IP-R13, every story's criterion holds and no false claim stands. DoD4_1 and DoD4_2 (evidence and verifier) remain owed at the close itself. The other observations go to the retrospective.
