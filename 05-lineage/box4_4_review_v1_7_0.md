# Box 4 of Lineage 4 — eighth independent review

**Started:** 2026-12-02T17:04:53Z.
**Reviewer:** Claude Opus 5.5 (claude-opus-5-5). I am a separate agent. I built nothing in this box, and I wrote none of the seven earlier reviews.

**What I reviewed**
- HEAD 9580631 on branch lineage4-work, with a clean working tree.
- Register 0.76.0, sha256 f93c625a…
- The vendored framework 5.5.52: validator 1.22.0, shapes 1.239.0, vocabulary 1.187.0.

**Where my work is** (scratch only, `/tmp/rv8_2151228504`, a new directory)
- `scripts/mk.sh NAME` makes a fresh clone of HEAD and copies the 8 IPage-v* tags into it. `scripts/rc.sh NAME` runs the command of item 1 in it. Logs: `<clone>.rc.log`.
- `scripts/ipshapes.py REG SHAPES PLANT…` runs IPage's shapes 1.5.0 alone on the register plus the plants, as check 10 does. It prints (focus, code, value).
- `scripts/fw.sh NAME PLANT…` runs the framework's validator on the register plus the plants. Output is in `comb/NAME.out`. I compare Violation lines against a control.
- The plants are in `plants/`. `base` is box R8B1 of Lineage 5 (Done, with a start, a base plan and a package), a Done story with hashed evidence, a typed review R8Rv of R8B1, and a running later box R8B2. Under IPage's shapes, `base` alone gives `conforms True []`.

## 0. Are the earlier defects repaired? Can the rules be defeated?

**The brief's cases, with my own plants in the live register of a copy (clone f_m0: `base` + `m0`, and the file `06-page-measure/measure_page_rules_v1_1_0.py` changed after its hash was recorded)**

`ipshapes` on base+m0 gives `('R8T1','IPD_EVIDENCE')`, `('R8N1','IPD_EVIDENCE')`, `('R8Rv','IPR_CARRY','R8C2')` and `('R8Rv','IPR_CARRY','R8C3')`. The control `m0ctl` (the same carried stories, re-planned into the later running box R8B2) gives none of these four.

Release check on f_m0: `RELEASE CHECK: FAIL`, exit 1, with these lines:
- `FAIL every recorded verification is checked by the framework's evidence bridge -- UNVERIF. R8ECF: hash mismatch: recorded 564544a534dca5f5, actual 52fe8af752702e75`
- `FAIL the register holds under IPage's own shapes`
- check 4 FAIL (153 Violations, from the bare planted records)

| Defect | My plant | Result |
|---|---|---|
| D1 | Done **task** R8T1. Its ArtifactEvidence names `.gitignore` and records no hash. | IPD_EVIDENCE refuses it. Repaired. |
| N1 | Done story R8N1. Its only hash is a package hash on ReleaseEvidence (it matches LICENSE). It also has a ReviewEvidence on LICENSE. | IPD_EVIDENCE refuses it. Repaired. |
| D1/N1, changed file | R8CF has hashed ArtifactEvidence on the measure script. The script is then changed. | Check 5 FAIL (hash mismatch). Repaired. |
| D2 | R8C2 is flagged, re-scored after the review, and re-planned after it only into R8B0, an earlier box that is still running | IPR_CARRY refuses it. Repaired. |
| N2 | R8C3 is flagged, re-scored, and re-planned after the review into R8B9, a later box already Done | IPR_CARRY refuses it. Repaired. |
| M1, M2, O4, K1, K2, P1, Q1–Q3, U1, U3, U5, V1, V2 | Their probes, in my HEAD run (item 1) | All PASS |
| V1, V2 (my own plants) | `v1my`: an untyped node out-scopes an open member of the Done box R8B1. `v2my`: an untyped node dissolves the Cancelled box R8B5, which has an open member. | `('R8Xo','IPW_FORM')` and `('R8Xd','IPW_FORM')`. Repaired. |
| V2, subclass variant | `v2sub`: the dissolving node's class is declared in the data as a subclass of ContainerDissolution | IPW_FORM accepts it. The framework refuses it exactly as it refuses a typed one: `R8Xd L1: this dissolution would hide open work`. Caught. |
| **P2** | See W2 below. | **Not repaired for a blank-node evidence record.** |

**Does IPW_FORM remove the class of fault?**
- For untyped records: yes. No untyped node can close, flag, out-scope or dissolve.
- But two other ways remain to satisfy the rules while the fault stands. Neither depends on a record's type, and neither is a multi-valued record or a two-box review.

**Ways to defeat the rules, planted (live register of a copy, framework Violation lines compared against a control)**

| # | Rule | Planted | Result |
|---|---|---|---|
| a | IPD_EVIDENCE | Done item with no hash; or a hash only on another kind | Refused (D1, N1 above) |
| b | Check 5 | A changed file behind hashed evidence | Refused (above) |
| c | IPD_EVIDENCE | Done story with no `belongsToLineage`, in a Lineage 5 box (g8). Done box with no lineage (g7). | IPage's rules skip both. The framework refuses both: `L2: this work item or container belongs to no lineage`. Caught. |
| d | IPD_EVIDENCE | A new production lineage that no lineage governs, with a Done story whose evidence records no hash (g5) | IPage's rules skip it. The framework refuses it: `R8L7 GOV_NOGOVERNOR`. Caught. |
| **e** | **Check 5 / IPD_EVIDENCE** | **W2.** Done story R8S1. Its only evidence is a **blank node**: an ArtifactEvidence with a hash, naming `03-tooling/release_check_v1_0_9.py`. That file never existed: `git log --all` on the path is empty. | IPD_EVIDENCE is satisfied. Check 5 counts the record as "replaced by a newer version". **Gets through** (clone f_gw). |
| **f** | **Review rules** | **W1.** Box R8B1 is Done. Its typed review records no `closesIteration`. Member story R8Sc was left unfinished and set Cancelled, with `hasRationale` (g1r). | IPage: `conforms True []`. Framework: against the control, the only new line is `R8Sc G113` (no TransitionEvent), a bare-record line. **Gets through** (clone f_gw). The same plant with `closesIteration` added is refused by the framework: `R8Rv L1: this review closed its iteration, but at least one story still a member of it is neither Done nor named in this review's own flagsForCarryOver`. |
| g | Carry-over | Silent move (g4). Story R8Sm was planned into R8B1. R8B1 is Done, with a review that closes it. R8Sm is In Progress and was moved by `memberOfContainer` to the later box R8B2. It was never flagged or re-scored. | IPage: `conforms True []`. Framework: only bare-record lines on R8Sm and R8Pm. **Gets through** (clone f_gw). See O1. |

**Clone f_gw** holds `base`, `g1r`, `g4` and `a_bnode` in the live register. Its release check prints:
- `PASS every recorded verification ... -- 3572 verified, 52 report(s) ..., 26 recorded deletion(s), 190 fact(s) of earlier runs moved on since, 6 evidence file(s) replaced by a newer version`. On HEAD this count is 5. The sixth "replaced" file is the one that never existed.
- `PASS the register holds under IPage's own shapes (its lineage rules)`.
- The only FAIL is check 4: 84 Violations. Each extra line is a bare-record completeness line on R8S1, R8Sm, R8Pm, R8Sc or the blank node (`names no tool`). None names a missing file, a Cancelled member or a moved story.

**Why W2 gets through** (release check 1.7.0)
- Line 279 builds the set of an item's evidence from local names: `str(e).split("#")[-1]`.
- Line 307 gives the "replaced" exemption without a git-history check when `name not in item_ev`.
- A blank node gets a fresh identifier at each parse. My two bridge runs on the same plant printed `n383bee91…` and `nb85dd4c…` for the same node. So the name on the bridge's line is never in `item_ev`, and the history condition of P2 is skipped.

## 1. The release check on a clean clone of HEAD

`cd /tmp/rv8_2151228504/clean && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest`

- It ran for 4 min 31 s and exited 0.
- It printed **68 PASS lines and no FAIL line**, then `RELEASE CHECK: PASS`.
- Among the PASS lines:
  - `PASS every recorded verification ... -- 3571 verified, 52 report(s) ..., 26 recorded deletion(s), 190 fact(s) of earlier runs moved on since, 5 evidence file(s) replaced by a newer version`
  - `PASS IPage's rule IPW_FORM refuses the planted probe D17_untypedoutscope` and the same for `D17_untypeddissolve`

## 2. My own faults (full release check, at most two at once)

| Story | Clone | Fault | Result |
|---|---|---|---|
| D10_3 | f_d10 (live register) | Lineage 4 no longer `governsLineage` Lineage 5 | `FAIL the register conforms to the framework's shapes -- results : 1 Violation` (`Lineage05 GOV_NOGOVERNOR`), then `RELEASE CHECK: FAIL`. Caught. |
| D16_2 | f_m0 (live register) | D1, N1, a changed file | Check 5 and check 10 FAIL (item 0). Caught. |
| D17_2 | f_m0 (live register) | D2, N2 | Check 10 FAIL with IPR_CARRY. Caught. |
| D16_2 | f_gw (live register) | Blank-node evidence on a file that never existed (W2) | Check 5 PASS. **Not caught.** |
| D17_2 | f_gw (live register) | Cancelled member with no closing record (W1); silent move (g) | Checks 5 and 10 PASS. **Not caught.** |

## 3. False claims in the nine artifacts and in checks 11 and 12

**Checked and true**
- The vendored copy equals the published `5adf478` ("v5.5.52 public distribution"): `diff -rq` of 01–03 is empty, and VERSION.txt reads 5.5.52.
- The D10_3 analysis's list of what changed matches a diff of the 5.5.49 and 5.5.52 copies: four probes, the story step 1.4.0, urgency 1.5.0, shapes 1.239.0, vocabulary 1.187.0, reference register 1.240.0.
- `.backlog-guard.json`, both hooks, the CI workflow and `.claude/settings.json` name 5_5_52. The governed-pair probe adopts RS_ConcurrentLineages on both lineages.
- Every D16 probe holds a governance link and a production role.
- The D17 verification §16 says "68 PASS … 185 generated domain shapes". This matches my run, and the shapes file has 185 FormDomain shapes.
- The dated run accounts in the three verification reports are dated accounts of past runs.

**False today**
1. **D16_2 analysis, box paragraph**: "so a box is Done only when every member not carried over by its review is Done".
   - Why it is false: shapes 1.239.0, rule R1a, derives Done with `FILTER (?s NOT IN (backlog:Done, backlog:Cancelled))`. A Cancelled member does not stop a box being Done (W1).
2. **D17_2 analysis, row 1** (a review leaving a member neither Done nor flagged; "Left for IPage: none").
   - Why it is false: a typed review that records no `closesIteration` lets the box be Done with a Cancelled member. No rule refuses it (W1).
3. **The P2 repair, as stated in three places**: the D16_2 analysis row 4 ("… given to an item's evidence only when the named file is in git history with its recorded hash"), the D16_2 design ("After the fifth review": "Check 5 gives an item's evidence the 'replaced by a newer version' exemption only when the named file is in git history"), and the release check's description of check 12 ("After the fifth review: …").
   - Why it is false: it does not hold for an item's evidence that is a blank node (W2).
4. **D17_2 analysis, "After the seventh review"**, and the release check's description of check 12, "After the seventh review": "IPW_FORM now requires every node that uses a framework property to be typed with that property's declared domain (… 755 properties; 15 left out …)".
   - Why it is false: the vocabulary has 841 properties. The generated shapes target 755.
   - 28 properties have one named domain and are not targeted: the 15 named, plus 13 whose domain is rdfs:Resource, owl:Thing, rdf:Property, owl:Class or risk:Risk.
   - 58 properties have a union domain or none, and are not targeted. Among them are `hasState`, `hasPriorityScore`, `decidedBy`, `appliesDefinitionOfDone` and `rankedOnRoadmap`.
   - The part that follows, "so no untyped node can close, out-scope, flag or dissolve", is true. I found no exploit through the uncovered properties.
5. **D16_2 design**: "Its history and deletion exemptions are only for facts generated by a recorded ControlRun **of the release check** …".
   - Why it is false: line 282 accepts any `backlog:ControlRun`. Line 292 maps any activity that does not end in `_Changes` or `_Validate` to "outside", which gets the history exemption.
   - This is minor. An item's evidence never gets the exemption.

## 4. What the framework already refuses (shapes 1.239.0)

**D16**
- Rows 1–3 are true.
  - EvidenceBoundDoneShape targets `backlog:WorkItem` (Task included). It carries both L2 messages.
  - ItemCompletenessLinkageShape carries both quoted messages.
  - My plants in item 0 show the L2 lines.
- Row 4, framework part: true. Per `backlog_evidence_bridge_v1_1_0.py`, `check_artifact` is the only check that compares a recorded hash, and `check_test` without `--test-command` gives the report line.
- Row 4, IPage part: true for URI-named records. Not true for blank nodes (W2).
- The box paragraph is false (item 3.1).

**D17**
- Row 1: the framework part is true for a review that records `closesIteration` (IterationNotCleanedShape, lines 5309–5323). "None left" is false (W1).
- Row 2: true. SprintReviewCeremonyShape has four L1 messages (exactly one iteration, when, plan reviewed, closes or flags).
- Row 3: the framework has no rule. IPR_NOREVIEW holds on my plants.
- Row 4: true. IterationEndedIncompleteShape (line 2965) is a Warning, and it needs `iterationEnd`. IPR_CARRY covers flagged work only (see O1).

## 5. The criteria, from my own runs

**The framework's tools**
- Validator on the register: `results : 0 Violation, 275 Warning`, `VERDICT : CONFORMANT`, exit 0.
- `--validate-lineage Lineage04`: `counts : 0 Violation, 217 Warning`, `holds clean under CURRENT, live shapes`, exit 0.
- Order check: `VERDICT : PASS`, exit 0. The three stories are disclosed as `PLANNED_LATE … 7f284bc < … 6baf2fc`.
- Archive: item 1's archived-digest and pipeline lines PASS.

**The acceptance criteria**
- **AC4_D10_3: holds.** Evidence: items 1, 2 (f_d10) and 3, and X_Rules reads 0 on the Done copy.
- **AC4_D16_2: does not hold in full.** Evidence whose file is missing gets through when the record is a blank node (W2). Every other fault I planted is refused, and the register passes.
- **AC4_D17_2: does not hold in full.** A review leaves a member story neither Done nor flagged, and the gate passes (W1). IPR_NOREVIEW, IPR_CARRY and IPW_FORM refuse every other case I planted.

**The Definition of Done (DoD4)**
- DoD4_1–7, run as their ASK queries:
  - On the register: all false, so they hold.
  - On the Done copy (2ee8fd84…): DoD4_3–7 are false and hold. DoD4_1 and DoD4_2 are true: the stories have no evidence and no verifier yet. These are owed by the close.
- DoD4_8 holds (0 Violation).
- DoD4_9 holds on HEAD (item 1).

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

- **W1** (against AC4_D17_2; makes item 3.1 and 3.2 false)
  - What is wrong: a typed review of a Done box of a governed Delivery lineage can omit `closesIteration` while a member story is Cancelled, neither Done nor flagged. Nothing refuses it.
  - Why the framework does not refuse it: R1a derives Done with Cancelled members, and IterationNotCleanedShape reads only a review that records `closesIteration`.
  - Evidence: `g1r` against `base` (only G113 is new), against `g1rclose` (refused), and clone f_gw.
  - This is the part of the seventh review's V1 remedy that was not taken: "a review of a Done box … records closesIteration, or an IPage rule reads every member".
  - Possible remedy: an IPage rule requires the review of a Done box of a governed Delivery lineage to record `closesIteration`, so the framework's rule applies. Add a probe.
- **W2** (against AC4_D16_2; makes item 3.3 false; P2 not repaired as a class)
  - What is wrong: a Done item whose evidence is a blank node naming a versioned file that never existed, under a name with a newer sibling, is counted by check 5 as "replaced by a newer version".
  - Why: `item_ev` and the bridge's lines are keyed by local name, and a blank node's name differs between parses.
  - Evidence: clone f_gw (6 replaced against 5 on HEAD), and two bridge runs with different identifiers.
  - Possible remedy: IPW_FORM requires an evidence record to be an IRI (`sh:nodeKind sh:IRI` on FormEvidenceShape), or check 5 matches item evidence by node. Add a probe.
- **W3** (false claims, items 3.4 and 3.5)
  - The "every node … 755 properties; 15 left out" sentence in the D17_2 analysis and the release check's description.
  - "ControlRun of the release check" in the D16_2 design.
  - Both are minor in effect, but both are false today.

## Observations

- **O1. Silent move (g4).** Unfinished work planned into a reviewed, closed box can be moved by membership into the next box with no flag and no re-rank. The gate passes.
  - The literal AC4_D17_2 is not broken: the review saw no member left, and nothing was flagged.
  - It is the fault the story's title names ("unfinished work not carried, re-ranked, into the next sprint"), and the one D17's row 4 cites through the framework's advisory.
  - An IPage rule could read a not-Done story planned into a Done box that is neither a member of it nor flagged by its review.
- **O2.** The framework's own dissolution message says "Out-scope or cancel it first", while IterationNotCleanedShape does not accept Cancelled. Whether Cancelled is a disposition at a review is worth a ruling, together with the seventh review's O1 (an owner-decided partial-scope declaration or dissolution).
- **O3.** Earlier observations, not re-tested and still open:
  - future-dated scores and plans;
  - a plan into a box that the story never joins;
  - check 5 bridges only the live register;
  - the gate does not itself confirm that the guard, the hooks and CI read 5.5.52;
  - the register and the archive validated together.
- **O4.** The published framework is now at 5.5.53 (`4a87477`; shapes 1.240.0, vocabulary 1.188.0). AC4_D10_3 names 5.5.52.

## Verdict

**NOT CLOSEABLE.** Under IP-R13:

- AC4_D16_2 does not hold in full (W2).
- AC4_D17_2 does not hold in full (W1).
- The false claims of item 3 stand.
- AC4_D10_3 holds.

Finished 2026-12-02T17:39:01Z
