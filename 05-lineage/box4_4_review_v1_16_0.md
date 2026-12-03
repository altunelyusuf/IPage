# Box 4 of Lineage 4: seventeenth independent review (the verifier of record)

**Started:** 2026-12-02T23:11:18Z.
**Reviewer:** Claude Opus 5.5 (claude-opus-5-5). I am a separate agent. I built nothing in this box and wrote none of the sixteen earlier reviews.

**What I reviewed:** HEAD de527a3 on branch lineage4-work (clean working tree; this file is my only write).
- Register 0.76.0 (sha256 f93c625a…), archive 1.3.0, IPage shapes 1.5.0, release check 1.7.0.
- Vendored framework 5.5.52: validator 1.22.0, shapes 1.239.0, evidence bridge 1.1.0.

**Scratch:** `/tmp/rv17_1696211281`, new and empty at the start.
- `scripts/ip.py FILES…` merges files and runs IPage's shapes alone, as check 10 does; prints (focus, code, value).
- `scripts/fw.sh OUT FILES…` merges files and runs validator 1.22.0. Framework effects are read as a `diff` against a control.
- Clones `clean`, `G16`, `G17`, `G17b`, `D10s` (8 IPage-v* tags copied in each), removed after use.

**My base plant** (`plants/base.ttl`, names R17…, times in −05:00) is added to the live register:
- R17A: a Done box of Lineage 5, started 04:00−05:00, with planning R17Pl;
- R17Rv: its review, held 2026-11-29T13:00−05:00 (18:00Z), closing R17A;
- R17S1: a Done member with start, finish, T_Start, T_Complete and hashed ArtifactEvidence on LICENSE;
- R17B: a later box, Proposed.

Under IPage's shapes, register + base gives only `IPP_BASEPLAN` and `IPP_PACKAGE` on R17A. Framework control: `out/ctl` (31 Violation).

## 0. Earlier defects, and attempts to defeat the rules

**Probes.** Item 1 gives 94 PASS lines, two more than at the sixteenth review. All earlier probes pass, and so do the two new ones:
- `PASS IPage's rule IPR_LEFT refuses the planted probe D17_donelater`
- `PASS IPage's rule IPR_CARRY refuses the planted probe D17_intoended`

**The sixteenth review's defects**
- **G1, replayed with my own plants** (`ip.py register base X`):
  - `m_after` (a member finished at 13:00:01−05:00, one second after the review): `('R17Rv','IPR_LEFT','R17M')` and `('R17Rv','IPR_MOVED','R17M')`.
  - `m_before_ok` (finished at 17:59:59Z) and `m_equal_ok` (finished at the review's instant, 18:00Z) are accepted.
  - So G1 is repaired for a lineage that keeps its status history (but see H1).
- **G2:** the D16_2 analysis, design and verification, check 12's description and IPD_EVIDENCE's message now all say that the bridge compares a hash with the file the evidence names only for ArtifactEvidence, and that a ReleaseEvidence hash is matched against any workspace file. This is true of bridge 1.1.0: `check_release` calls `find_by_hash`, `check_artifact` compares the named file, and `check_test` and `check_review` read no hash. Repaired.
- **G3:** row 4 of the D17_2 analysis now states the rule as it stands after the sixteenth review. Repaired as to IPR_CARRY's conditions (see H2 on the row's framework column).
- **Its O3:** `c_same_tie_ok`, two plans into R17B at the same instant, is accepted. `c_diff_tie`, a tie into R17A, is refused (`IPR_CARRY`).
- **Its O5:** `c_end_before`, R17B ended before the re-plan, is refused (`IPR_CARRY`). `c_end_after_ok` is accepted.
  - A naive end (`c_end_naive`) gives `IPW_FORM` plus `IPR_CARRY`.
  - An `xsd:date` end (`c_end_date`) gives `IPW_FORM` plus `IPR_CARRY`.

**Correct histories under IPage's rules:**
- `c_ok` (re-ranked, re-planned into R17B): accepted.
- `c_hist_ok` (R17B later starts, is closed by its own review and carries the work on to R17B2): accepted.
- `c_ok_noorig`: accepted.

The whole gate does not accept these histories (H2).

**Does IPW_FORM remove the class of fault?** Not for the new reading of "Done at the review". It pins `finishedAt` and each `transitionedAt` to one zoned value. But an item may still have several moves into Done, and the rules take any one of them at or before the review (H1).

**IPR_CARRY: ways to defeat it (live register + base)**

| Plant | IPage | Gate |
|---|---|---|
| D2 (brief): R17C re-planned after the review only into R17Z, which started a day earlier and is still in progress | `IPR_CARRY` | refused (item 2, G17) |
| N2 (brief): R17Q re-planned only into R17Y, which its review closed at 20:00Z, before the 21:00Z re-plan | `IPR_CARRY` | refused (G17) |
| `c_undated_later`: a later planning event, with no time, back into R17A | accepted | framework `R17PeC3 L1: a planning event must record when it happened` (not in `c_ok`). The analysis's reliance paragraph holds |
| `c_diff_tie`, `c_end_before`, `c_end_naive`, `c_end_date` | `IPR_CARRY` (and `IPW_FORM`) | refused |

No plant got past IPR_CARRY.

**IPD_EVIDENCE and check 5 (brief cases, live register)**
- **D1:** Done task R17T1 whose only evidence is ArtifactEvidence on VERSION.txt with no hash: `IPD_EVIDENCE`.
- **N1:** Done story R17N1 whose only hash sits on a ReviewEvidence naming README.md: `IPD_EVIDENCE` and `IPW_FORM`.
- **Changed file:** R17E3, hashed ArtifactEvidence on README.md, with README.md changed in the clone: check 5 `UNVERIF. R17E3: hash mismatch`.
- **`e_nolin_task`:** a Done task with no lineage and unhashed evidence escapes IPD_EVIDENCE. The framework refuses it: `R17T9 L2: this work item or container belongs to no lineage` (not in `ctl`).

I found no record that meets IPD_EVIDENCE and check 5 while a changed evidence file goes unfound.

**IPR_LEFT and IPR_MOVED: a member finished after the review**
- **In Lineage 5:** `m_contra` sets `finishedAt` before the review and the T_Complete move after it. IPage accepts it. The framework refuses it with `R17M G113: … its finishedAt … differs from the instant of its last recorded move into Done` (not in `ctl`), because Lineage 5 adopts RS_StatusHistoryRecorded.
- **In a governed Delivery lineage that does not adopt that rule set** (plant R17L7, Opened, `pcl:Lineage04 backlog:governsLineage pcl:R17L7`; box R17G, review R17RvG at 13:00−05:00), two plants get through (H1):
  - `l7_contra`: `finishedAt` 12:30−05:00, the only T_Complete move on 2026-11-30.
  - `l7_twodone`: no `finishedAt`, and T_Complete moves at 12:30−05:00 and on 2026-11-30.
  - IPage reports nothing on either. The framework `diff` of each against its control (the move into Done before the review) is empty.

## 1. The release check on a clean clone of HEAD

`cd /tmp/rv17_1696211281/clean && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest`
- **Result:** exit 0, 3 min 33 s, **94 PASS lines, no FAIL line**, `RELEASE CHECK: PASS`.
- **Among the lines:**
  - `PASS the register conforms to the framework's shapes -- results : 0 Violation`
  - `PASS every recorded verification … -- 3571 verified, 52 report(s) …, 26 recorded deletion(s), 190 fact(s) …, 5 evidence file(s) replace…`
  - `PASS the framework's concurrency rule accepts the planted governed pair`
- **Afterwards** `git status` shows ` M MANIFEST_SHA256.txt` (O1).

## 2. My own faults (full release check, at most two at a time)

| Story | Clone | Fault | Result |
|---|---|---|---|
| D16_2 | G16 | Live register: base + D1 (R17T1), N1 (R17N1, hash on ReviewEvidence), R17S3/R17E3 with README.md changed | exit 1, 91 PASS.<br>`FAIL the register conforms … 96 Violation`<br>`FAIL every recorded verification … UNVERIF. R17E3: hash mismatch: recorded f07f4f6847304fdd, actual 1415aecc8c5403fb`<br>`FAIL the register holds under IPage's own shapes …` (IPD_EVIDENCE on R17T1 and R17N1; IPW_FORM on R17E4)<br>`RELEASE CHECK: FAIL` |
| D17_2 | G17 | Live register: base + D2 (R17C into the earlier, running R17Z) and N2 (R17Q into the closed R17Y) | exit 1, 92 PASS.<br>`FAIL the register conforms … 77 Violation`<br>`FAIL the register holds under IPage's own shapes …` (IPR_CARRY on R17C and R17Q)<br>`RELEASE CHECK: FAIL` |
| D17_2 | G17b | Live register: base + `m_after` + `c_end_before` | 92 PASS.<br>`FAIL the register conforms … 71 Violation`<br>`FAIL … IPage's own shapes … was not Done when the review was held …`<br>`RELEASE CHECK: FAIL` |
| D10_3 | D10s | A partial copy: shapes 1.238.0 put in place of 1.239.0 in the 5.5.52 folder, beside validator 1.22.0 (not the folder removal the verification used) | exit 1, 93 PASS.<br>`FAIL the framework's concurrency rule accepts the planted governed pair`<br>`RELEASE CHECK: FAIL` |

## 3. False claims in the nine artifacts and in checks 11 and 12

**Checked and true**
- **D10_3 analysis:**
  - Only finding-kind, lineage-scope, story-step and urgency changed between 5.5.49 and 5.5.52 (`diff` of the two 03-tooling listings).
  - The bridge, pipeline verifier, archived digest check, validator, order check, release item check and measurement runner are byte-identical (`cmp`).
- **D10_3 design:** the guard, both hooks, CI and the Claude hook name `v5_5_52` (grep).
- **D16_2 artifacts:**
  - The framework rules' words occur in shapes 1.239.0.
  - The bridge sentences are true (item 0, G2).
  - Every D16/D17 probe holds a governed production lineage.
  - `probe_D16_changedfile` names VERSION.txt with a zero hash.
- **D17_2 verification §36–37 and check 12's description:** match my run (94 PASS).
- **The dated sections and dated parentheticals,** read as dated accounts.

**False today**
1. **That a member is Done at a review "only when its finish … is at or before the review", so that work finished later is refused.** The sentence: "a member counts as Done at a review only when its finish (finishedAt, or its move into Done) is at or before the review, so … work finished only after the review" is refused.
   - **Where it stands:** the D17_2 analysis (dated sixteenth-review paragraph), the D17_2 design ("from its finish time or its move into Done"), and check 12's description.
   - **Why it is false:** `l7_twodone`'s last move into Done (the framework's own definition of the finish, G113) is after the review, and it is accepted (H1).
2. **D17_2 analysis, row 4, framework column: "Advisory only … Nothing refuses it."** Shapes 1.239.0 has `backlog:StoryIterationFitShape` (L4, Violation).
   - It refuses a story "committed to an iteration that has since closed, and it is still open". `c_noplan_end` (carried, never re-planned, the box's end recorded as the box tool writes it) gives `R17C L4: this story was committed to an iteration that has since closed, and it is still open` (H2).
   - The same shape refuses a story "planned into more than one iteration". That is the only way to satisfy IPR_CARRY for a story the box tool planned into its box (H2).
   - The D17_2 analysis's claim of what the framework refuses, and of what is left for IPage, is therefore false for this fault (also item 4).

## 4. What the analyses say the framework (shapes 1.239.0) refuses

- **True as stated:**
  - EvidenceBoundDoneShape (L2) and ItemCompletenessLinkageShape (L2 for no DoD, L3 for an unattested criterion).
  - IterationNotCleanedShape: it reads members typed exactly Story, by state today, and only for a review with closesIteration.
  - SprintReviewCeremonyShape.
  - The advisory IterationEndedIncompleteShape.
  - The concurrency rule following the governing link (D10s: under shapes 1.238.0 the governed pair is refused).
- **Not true:** row 4 of the D17_2 analysis. StoryIterationFitShape (around line 3150) is a Violation rule bearing on carry-over, and the analysis does not name it (item 3.2, H2).
- **The D16_2 analysis's claims hold.**

## 5. The criteria, from my own runs

- **Validator 1.22.0, whole register:** `results : 0 Violation, 275 Warning, 0 Info`, `CONFORMANT`, exit 0.
- **`--validate-lineage Lineage04`** (register + archive 1.3.0): `counts : 0 Violation, 217 Warning`, `holds clean under CURRENT, live shapes`, exit 0.
- **Order check 1.25.0:** `VERDICT : PASS …`, exit 0. Box 4's three stories are disclosed `PLANNED_LATE … 7f284bc < … 6baf2fc`.
- **AC4_D10_3: holds.**
  - The guard, hooks, CI and release check read 5.5.52.
  - The register and archive are conformant.
  - Step 11 passes, and my D10s fault fails it.
  - X_Rules reads 0 on the Done copy.
- **AC4_D16_2: holds.**
  - Every D16 fault I planted fails the gate (G16).
  - The live register passes.
  - X_Done reads 0 on the Done copy.
- **AC4_D17_2: does not hold in full.**
  - "A review leaves a member story neither Done nor flagged": `l7_contra` and `l7_twodone` get through in a governed Delivery lineage that does not keep status history (H1).
  - Carry-over: the gate refuses every carry-over of a box-tool-planned story, correct or not (H2). So the IPage rule IPR_CARRY covers a part the framework does check, against the criterion's "only for a part the analysis shows the framework does not check", and the analysis's ground for it is false.
  - The faults planted in G17 and G17b are refused. The live register passes. X_Review reads 0 on the Done copy.
- **DoD4,** stored ASK queries run with rdflib:
  - On the register, DoD4_1–7 are all False, so they hold.
  - On the Done copy (sha ad0b308a…), DoD4_3–7 are False. DoD4_1 (evidence) and DoD4_2 (verifier) are True, so the close owes both.
  - DoD4_8 holds (0 Violation). DoD4_9 holds on HEAD (item 1).

## 6. The readings

`python3 -I backlog_run_measures_v1_1_0.py <register> --archive 05-lineage/archive/interactive_page_lineage_abox_archive_v1_3_0.ttl --objective <O>`

| Objective | Register (f93c625a…) | Three stories Done (ad0b308a…) |
|---|---|---|
| Obj4v2_X_Rules | 1 | 0 |
| Obj4v2_X_Done | 1 | 0 |
| Obj4v2_X_Review | 1 | 0 |
| Obj4v2_A_Phases | 2 | 0 |
| Obj4v2_Execution | 11 | 8 |
| Obj4v2_Mission | 10 | 7 |

## Defects

**H1. "Done at the review" takes the earliest move into Done, so work finished after the review gets through where the framework does not pin the finish.** This is against criterion AC4_D17_2 and claim 3.1.

- **What is wrong.** IPR_LEFT and IPR_MOVED count a member Done at the review when its `finishedAt` is at or before the review, or when any T_Complete move is at or before it. They exclude only a `finishedAt` after the review, not a move into Done after it. IPW_FORM pins each time but not one move into Done per item.
- **Where the gap is closed and where it is not.**
  - In Lineage 5 the framework's G113 (RS_StatusHistoryRecorded) holds `finishedAt` to the last move into Done, so the gate refuses the case there (`m_contra`).
  - The rules bind every governed Delivery lineage. In one that does not adopt that rule set, the case gets through.
- **Evidence:**
  - `l7_contra` (finish written before, the only move into Done a day after) gives nothing from IPage. The framework `diff` against `l7_ctl` is empty.
  - `l7_twodone` (moves into Done before and after, no `finishedAt`) gives nothing from IPage. The framework `diff` against `l7_twodone_ctl` is empty.
- **Possible remedy:** also exclude any move into Done (any transition whose `toState` is Done) after the review. Or let IPW_FORM allow one move into Done per item, equal to `finishedAt` when both exist. Add a probe of each case.

**H2. IPR_CARRY demands what the framework refuses, and the analysis says the framework refuses nothing here.** This is against AC4_D17_2 ("by a rule in IPage's shapes only for a part the analysis shows the framework does not check") and claims 3.2 and 4. It also means a correct carried history is refused by the gate.

- **What the framework refuses.** The framework's box tool writes a PlanningEvent of each story into its box (`backlog_box_step_v3_13_0.py`, line 882) and records the box's end at the close (line 1296). StoryIterationFitShape, a Violation in shapes 1.239.0, then refuses:
  - (a) a story planned into more than one iteration: "do not … carry it forward whole";
  - (b) a story still open that was committed to an iteration that has since closed.
- **Evidence, on the live register + base:**

  | Plant | IPage | Framework |
  |---|---|---|
  | `c_noplan_end`: carried, never re-planned | `IPR_CARRY` | (b) |
  | `c_ok_end`: carried, re-ranked and re-planned into R17B, the reviewed box ended | accepted | (a) and (b) |
  | `c_ok_end_done`: the same story later finished: the "carried story finished in a later box" history | accepted | (a), permanently |
  | `c_split`: the framework's own remedy: the carried story Cancelled, its remainder as a successor story re-ranked and planned into R17B | `IPR_CARRY` (R17C) | the L4 refusal is gone |

  `c_ok` against `c_ok_noorig` shows that the original planning event, always present in a box-tool-planned box, is what gives (a).
- **What follows:**
  - In a governed Delivery lineage run with the box tool, no carry-over can pass the gate.
  - IPR_CARRY's passing probes (`D17_carry_ok`, `D17_completed_ok`) avoid the conflict only because they have no planning event into the reviewed box.
- **Possible remedy:**
  - Restate row 4 with StoryIterationFitShape.
  - Make IPR_CARRY accept the framework's route: a successor that is re-ranked and planned into a later box, linked to the flagged story by a recorded link, with the flagged story closed.
  - Or obtain a framework ruling on carrying a story forward whole.
  - Add probes with the original planning event and the box's end as the box tool writes them.

## Observations

- **O1. `MANIFEST_SHA256.txt` is still stale.** `--write-manifest` at HEAD modifies it.
- **O2. IPR_CARRY's message lags its query.** It still says "(a tie counts against it)" and "(Proposed or Ready, no start …)". Since 4ac3923 a tie into the same box does not count, and an ended box is refused, which the message does not mention.
- **O3. The D17_2 design's base bullet on `ipo:DeliveryCarryOverShape`** still reads "Proposed, Ready or In Progress (so not Done and not dissolved)". It is dated only by its parenthetical "completed after the third". A reader can take it as the rule today, as the sixteenth review did with analysis row 4.
- **O4. Check 12's description attributes `probe_D17_donelater` to "IPR_LEFT, IPR_MOVED".** The probe has no planning event, so only IPR_LEFT refuses it (`ip.py` on the probe), which is also what the step checks.
- **O5. Earlier observations stand.**
  - The gate does not check that the guard, hooks and CI read the newest copy.
  - The published framework reads 5.5.53 (`VERSION.txt`, clone at 54daab7). AC4_D10_3 is scoped to 5.5.52.

## Verdict

Under IP-R13 a box is closeable when every story's criterion holds and no false claim stands. Here:
- AC4_D10_3 and AC4_D16_2 hold.
- AC4_D17_2 does not hold in full (H1, H2).
- The false claims 3.1 and 3.2 stand.

**NOT CLOSEABLE.**

Finished 2026-12-02T23:38:56Z
