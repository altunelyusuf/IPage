# Independent review of box 3 of Lineage 4 (IPage, Governance lineage)

Started: 2026-12-01T23:38:50Z. Reviewer: Claude Opus 5.5 (claude-opus-5-5), a fresh session that did not build the box. Version 1.0.0.

Everything was run on clean clones of HEAD `29b2df5` (branch lineage4-work) under /tmp, with the six IPage-v* tags copied in, and with the vendored framework 5.5.49. The scratch files are under /tmp only.

## 1. The release check on a clean clone of HEAD

```
cd /tmp/rv && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_6_0.py --write-manifest
...
PASS the register holds under IPage's own shapes (queue order)
PASS IPage's rule IPQ_ORDER refuses the planted probe D8_order
PASS the framework's rule on concurrent lineages refuses the planted probe D8_two
PASS the framework's rule RNP_SPRINT_NOPKG refuses the planted probe D9_packages
PASS the framework's rule FD_UNDISCUSSED refuses the planted probe D9_forecast
PASS the framework's rule BP_NOBASEPLAN refuses the planted probe D9_baseplan
RELEASE CHECK: PASS          (exit 0, 2 min 21 s)
```
It printed 25 PASS lines and **no FAIL line**.

## 2. Faults I planted (each in its own clone; none is a plant the reports used)

| Plant | Change to the register in the copy | Release check | What refused it |
|---|---|---|---|
| A: queue order | Lineage 6 set to `LS_Scoped`, and given `parentLineage Lineage04` so the framework's concurrency rule stays quiet. Lineage 5 still at Opened. | `FAIL the register holds under IPage's own shapes (queue order) -- … earlier Delivery lineage … still waits at Opened` · `RELEASE CHECK: FAIL` | Only IPQ_ORDER. The framework's shapes passed (`0 Violation`), so the queue order is IPage's own rule. |
| B: two unconnected active | Lineage 5 (the correct first) set to `LS_Scoped` while Lineage 4 is In progress | `FAIL the register conforms to the framework's shapes -- 1 Violation` · `RELEASE CHECK: FAIL` | validator: `[Violation] Lineage05 L1: this lineage and another are both active …`. IPQ_ORDER passed, which is right. |
| C: packages | Added a planning event that plans Story4_D6_2 into box It4_4, whose package (P4) does not deliver D6 | `FAIL … framework's shapes -- 4 Violation` · `RELEASE CHECK: FAIL` | `[Violation] ZPlant_Plan RNP_SPRINT_NOPKG: …` (plus three side violations) |
| D: forecast | Removed `forecastDiscussedAt` from Fc4_A_Planning | `FAIL … 1 Violation` · `RELEASE CHECK: FAIL` | `[Violation] CP4_A_Planning FD_UNDISCUSSED: …` |
| E: base plan | Removed `baselineFor It4_3` from PB4_3 | `FAIL … 2 Violation` · `RELEASE CHECK: FAIL` | `[Violation] It4_3 BP_NOBASEPLAN: …` |

Each of the five rules fires on a fault in the live register, not only on its probe. Three more probes I ran with the validator alone show where the rules stop. Each of them **is not refused**:
- F: `probe_D9_baseplan` with the Done box removed, so the box in progress is the lineage's only box. Result: `grep -c BP_NOBASEPLAN` = 0.
- G: `probe_D9_forecast` with a discussion record by `backlog:Builder`, not the Owner. Result: `grep -c FD_UNDISCUSSED` = 0.
- The unmodified `probe_D9_baseplan` gives `BP_NOBASEPLAN` on **Box1 and Box2**, so the first box is refused too.

## 3. Claims checked against code, register, archive and git

Most sentences hold. Two examples: D6 analysis and design (the archive records, 28 of 32 node shapes naming their rule, and the hand-over log having no outgoing row to RDODI), and D8 analysis and design (the concurrency shape's connections and statuses, and that `governsLineage` is not a connection). The claims that are false today are these:

1. **D6 verification, part 3:** "no warning names Lineage 5, Lineage 6 or their missions". The full validator listing (the node lists not cut at 4) shows two warnings on `Mission_L5, Mission_L6`: "no goal contributes to this mission" and "this mission has no goal and no Goal-stage output exists". Neither mission has changed since 6c21a05, so the claim was also false at f5b2b4f.
2. **D9 analysis, table and the sentence after it:** "A forecast behind a checkpoint has no record that it was discussed with the role that decides" and "**No gap is left for an IPage shape.**" FD_UNDISCUSSED accepts a discussion by any role (`forecastDiscussedBy ?db`, whose range is Role; plant G). BP_NOBASEPLAN does not refuse an only box without a base plan (plant F). No framework shape checks that a base plan is read at the box's end. No framework shape checks that packages are chosen *before* the first box opens: RNP_SPRINT_NOPKG is structural and has no time in it.
3. **D9 analysis ("The framework exempts a lineage's own first box from the base-plan rule (G231)") and D9 design ("The first box is exempt, by the framework's ruling G231"):** The shape exempts a box only while it is the lineage's only box (`FILTER EXISTS { ?other … }`). Once a second box exists, the first box is refused as well. The unmodified probe shows this, and the D9 verification itself records "twice (on both of its boxes)" without seeing that this contradicts the design.
4. **Release check 1.6.0, the v1.6.0 paragraph of its description:** "The framework already refuses … the three planning faults; IPage adds only the queue order". This is false for the faults as deliverable Del4_D9 states them, for the same reasons as item 2.
5. **D6 design:** "Lineage 4 states no role today." Lineage 4 states `LR_Governance`, written in the same commit (6c21a05), so the sentence is undated and was never true of a committed state.
6. **D8 analysis:** "It does not yet validate the register against IPage's own shapes, and no probe shows either refusal." **D9 analysis:** "no probe shows the gate refusing each fault". Both are written in the present tense with no anchor date, and both are false today (release check 1.6.0 step 10). Unlike the D6 analysis, which says "checked … at commit 8b7cb0d", neither says which state it describes.
7. **Mission_L5 and Mission_L6, missionSource:** "the Owner's ruling IP-R1 … (… carried forward to narrow lineages, the repair of the rule shapes first)". IP-R1's statement (Ruling_IP1) does not say "rule shapes first". That clause is in the summary of Closure_L3 and in Lineage 4's mission. The order is still grounded, through Mission_G4, but it is attributed to the wrong record.

## 4. Do the two missions come from verified gaps only?

```
archive v1_2_0: Closure_L3 says it did not deliver "rules as shapes that actually refuse a page … a measured release path, or the hand-over"
PSD3_OutRDODI outScopes S6, S7, S8, S10, S11 (decidedBy Owner)
Lineage 3 stories: S1 S2 S3 S4 S9 S14 S15 Done; S5 S6 S7 S8 S10 S11 S12 S13 Cancelled
```
What is left for IPage is S5, S12 and S13, as the D6 analysis says. I checked each against HEAD:
- **S5 is open in part.** The shapes file 1.4.0 has 28 `RuleCheck_NN` shapes, each naming its rule ("Rule 01 -- …"). No release-check step runs the page measurement on a page and then these shapes: step 3 runs self-tests only.
- **S12 is open.** No step compares a re-run with the recorded figures.
- **S13 is open.** HANDOVER_LOG.md has no outgoing row to RDODI.

Mission_L5 (S5 + S13) and Mission_L6 (S12) come from these gaps and from nothing else. **The missions come from verified gaps.**

Observation: the register records two more gaps, Gap_PageOntology_ProfilePageFormat and Gap_PageOntology_PageVersion. Both say "it goes to the Delivery lineage on profiles and page formats" or "… that models" page versions. No queued lineage takes them, and the D6 analysis does not mention them.

## 5. Criteria and the Definition of Done, with my own runs

```
backlog_validate_v1_22_0.py <register>                      VERDICT : CONFORMANT (0 violations …)   24 warning kinds
backlog_validate_v1_22_0.py --validate-lineage Lineage04 …  0 Violation, 206 Warning; holds clean under CURRENT, live shapes
backlog_lineage_order_check_v1_25_0.py <register>           Lineage04 ORDERED …; VERDICT : PASS   (Lineage05/06 not named: NO_OUTPUTS)
backlog_run_measures_v1_1_0.py <register> --archive <archive v1_2_0> --objective …   (item 6)
```

**The corrections:**
- **AC4_D8_2 (corrected at analysis): justified.** The framework's UnconnectedActiveLineagesShape refuses the fault (plant B), and only the order is left for IPage (plant A).
- **AC4_D6_2 (corrected at verification): justified by facts.** The order check `continue`s on NO_OUTPUTS. Even with a Mission stage output, a lineage with no items is classed AWAITING_BACKLOG, never ORDERED or UNWITNESSED, so the first clause could never be met by a lineage in the queue.
- **AC4_D9_2 (corrected at analysis): not fully justified.** Its comment says the framework "already refuse[s] the three faults". The correction replaced "first box opens before the packages it plans are chosen" with a structural test that has no time in it. It silently dropped "read against it at the box's end". It kept "discussed with the Owner", which no rule checks. The criterion says "a rule in IPage's shapes only for a fault the framework does not check", and no IPage rule was added for those faults.

**Per story:**
- **D6: AC4_D6_2 holds.** Roadmap = 0. Lineages 5 and 6 are at Opened with production role, governed by Lineage 4 and with their missions. The validator is conformant and the order check gives PASS.
- **D8: AC4_D8_2 holds.** The gate passes the live register, refuses plants A and B and both probes, and X_Order reads 1 now and 0 with the stories Done.
- **D9: AC4_D9_2 does not hold as worded.** "Whose forecast carries no record that it was discussed with the Owner … refused": plant G is not refused. "Whose box has no base plan … refused": plant F is not refused. Both are faults the framework does not check, and IPage has no rule for them. The probes and the A_Planning reading (4 now, 3 Done) do hold.

**Definition of Done pcl:DoD4**, by its stored ASK queries, on the register and on a copy with the three stories Done:
- **DoD4_1 and DoD4_2 (evidence, verifier):** they read violated on the Done copy. Each story has 0 `hasEvidence` and 0 `verifiedBy`. These are owed at the close, not yet a defect.
- **DoD4_3 (verifier is not the builder):** this follows at the close.
- **DoD4_4 holds.** Refinements are dated 23:08:27 and It4_3 starts at 23:15:06.
- **DoD4_5 holds.** Each story has Verification and Validation tasks.
- **DoD4_6 holds.** Each criterion names its artifact.
- **DoD4_7 holds by its query.** See the observation on the release check below.
- **DoD4_8 holds.** 0 violations.
- **DoD4_9 holds.** RELEASE CHECK: PASS.

## 6. Readings with the framework's runner (archive v1_2_0)

| Objective | Register as it is | Copy with D6_2, D8_2, D9_2 Done | Target |
|---|---|---|---|
| Obj4v2_Roadmap | 0 | 0 | 0 |
| Obj4v2_X_Order | 1 | 0 | 0 |
| Obj4v2_A_Planning | 4 | 3 | 0 |
| Obj4v2_Execution | 12 | 10 | 0 |
| Obj4v2_Mission | 12 | 9 | 0 |

At 8b7cb0d, before story D6, Roadmap read 1, which confirms the D6 verification's "before that commit it read 1".

## Defects

1. **AC4_D9_2 does not hold, and its correction is not fully justified by facts (section 5; plants F and G).**
   - The criterion says the framework refuses a forecast not discussed with the Owner. FD_UNDISCUSSED accepts a discussion by the Builder.
   - The criterion says the framework refuses a box with no base plan. BP_NOBASEPLAN accepts a lineage's only box without one.
   - The correction comment claims the framework already refuses all three faults. The correction also dropped, without saying so, two parts of deliverable Del4_D9 and objective A_Planning: the reading of the base plan at the box's end, and the packages chosen *before* the first box.
2. **False claim in the D6 verification, part 3:** "no warning names … their missions" (section 3, item 1).
3. **False claims about the framework's rules (section 3, items 2 to 4):**
   - The D9 analysis says "No gap is left for an IPage shape" and "with the role that decides".
   - The D9 analysis and design say "the first box is exempt" (the probe shows Box1 refused).
   - The release check 1.6.0 description says "the three planning faults" are already refused.
4. **Undated present-tense claims that are false today (section 3, items 5 and 6):**
   - D6 design: "Lineage 4 states no role today."
   - D8 analysis: "does not yet validate … no probe shows either refusal."
   - D9 analysis: "no probe shows the gate refusing each fault."
5. **Misattribution in the missionSource of Mission_L5 and Mission_L6 (section 3, item 7):** "the repair of the rule shapes first" is ascribed to IP-R1, which does not say it.

## Observations

- **Missions recorded as the Owner's decision.** Mission_L5 and Mission_L6 are `decidedBy Owner` with `Origin_Derived`, but their source says "Derived by the IPage session", and the register holds no record of the Owner accepting them. Mission_G4 was recorded as `Origin_SessionDrafted` with his acceptance. The standing ruling that recommendations are accepted by default is cited in PSD3_OutRDODI, not in these missions.
- **Opened with no Mission stage output.** The queued lineages are at `LS_Opened` with no Mission stage output. The framework defines LS_Opened as "The Mission stage output is active", although its template's foundation/`--seed-only` writes the same state and the validator accepts it.
- **New warnings on the box's own items, not answered:**
  - GOV_UNBOUND_EARLIER on Lineage04 is new, raised by the `LR_Governance` that story D6 added.
  - "groomed for a design concern but no task performs it" on Story4_D8_2 and Story4_D9_2 (concern: architecture).
  - The lessons ask that every warning on the lineage's own items be answered.
- **PLANNED_LATE in the order check.** It lists Story4_D6_2, D8_2 and D9_2 as PLANNED_LATE: each story appears first at grooming 88ef7ef and its planning event at a183a34. The verdict is still ORDERED and PASS, so this is advisory, but nothing in the box answers it.
- **The release check is IPage's own script.** AC4_D8_2 and AC4_D9_2 are `measuredWithTool pcl:Tool_ReleaseCheck`, IPage's own script. DoD4_7's query names only measure_governance, so it passes, but its label ("a script of IPage's own") reads more widely. Box 2 set the same precedent.
- **Stale file name.** Tool_ReleaseCheck's `scriptFileName` still reads `release_check_v1_3_0.py`.
- **Message points to a record that does not exist.** The IPQ_ORDER message offers "or record the change of order", but no record exempts a lineage from the rule.
- **Correction and build cannot be told apart in git.** The D8 and D9 corrections say "before any build", but they are in the same commit as the build (f5b2b4f), so git cannot show the order.
- **Analysis file changed without a new version.** The D6 analysis was rewritten in f5b2b4f (the S5 row changed from "Open" to "Open in part") and kept version 1.0.0, with no note of the change.
- **The queue leaves out two recorded gaps.** Gap_PageOntology_ProfilePageFormat and Gap_PageOntology_PageVersion are not taken by any queued lineage (section 4).
- **Base plan for a first box.** Because BP_NOBASEPLAN refuses a first box once a second exists, a Delivery lineage that follows the D9 analysis (no base plan for box 1) will be refused when its box 2 opens.

## Verdict

**NOT CLOSEABLE.** Under IP-R13, D6 and D8 meet their criteria, but D9's criterion as corrected does not hold (defect 1), and false claims stand in the D6 verification, the D9 analysis and design, the D8 analysis and the release check's description (defects 2 to 5). The remedies are:
- for D9, either an IPage rule for the unchecked faults or a correction justified by an Owner ruling;
- the false and undated sentences corrected, or anchored to a commit.

Once those are done, the observations can go to the retrospective.
