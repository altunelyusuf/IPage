# Box 4 of Lineage 4: sixteenth independent review (the verifier of record)

**Started:** 2026-12-02T22:32:11Z.
**Reviewer:** Claude Opus 5.5 (claude-opus-5-5). I am a separate agent. I built nothing in this box and wrote none of the fifteen earlier reviews.

**What I reviewed:** HEAD fa52b4c on branch lineage4-work. The working tree was clean before and after, apart from this file.
- Register 0.76.0 (sha256 f93c625a…), archive 1.3.0.
- IPage shapes 1.5.0, release check 1.7.0.
- Vendored framework 5.5.52: validator 1.22.0, shapes 1.239.0, vocabulary 1.187.0, evidence bridge 1.1.0.

**Scratch:** `/tmp/rv16_96038114`, new and empty at the start.
- Clones `clean`, `G16`, `G17` and `D10`, each with the 8 IPage-v* tags copied in.
- `brsf`: the published framework, with worktree `brsf552` at 5adf478.
- `scripts/ip.py FILES…` merges the files and runs IPage's shapes alone, as check 10 does. It prints (focus, code, value).
- `scripts/fw.sh OUT FILES…` merges the files and runs validator 1.22.0.
- `scripts/dod.py` runs DoD4's stored ASK queries.

**The base plant** (`plants/base.ttl`, names R16…) is added to the live register. Its times are in +03:00, unlike earlier reviews, to test comparisons across zones.
- R16A: a Done box of Lineage 5, started 2026-11-30T09:00+03:00.
- R16PlA: its planning.
- R16Rv: its review, which closes R16A, is held at 18:00+03:00 (15:00Z) and closes story R16S1.
- R16B: a later box, Proposed.
- R16S1: a Done story with hashed ArtifactEvidence R16E1 on `LICENSE`.

**Control.** Under IPage's shapes, register + base gives only `('R16A','IPP_BASEPLAN')` and `('R16A','IPP_PACKAGE')`. Each framework result below is compared with the control `fwout/ctl` (register + base).

## 0. Earlier defects, and attempts to defeat the rules

**Earlier defects.** These are D1–D5, N1–N4, M1, M2 and its O4, K1, K2, P1, P2, Q1–Q3, U1, U3, U5, V1, V2, W1–W3 and its O1, X1, X2 and its O1/O2, Y1, Y2 and its O1/O2, Z1, Z2, A1, A2, B1, E1–E3 and its O2/O3, and F1, F2 and its O1/O2.
- Every probe kept for them passes on HEAD: item 1 gives 92 PASS lines, 71 of them naming a planted probe. That includes the four new probes:
  - `PASS IPage's rule IPW_FORM refuses the planted probe D17_naivetime`
  - `PASS IPage's rule IPR_CARRY refuses the planted probe D17_tie`
  - `PASS IPage's rule IPR_CARRY accepts the planted probe D17_completed_ok`
  - `PASS IPage's rule IPR_MOVED accepts the planted probe D17_movechain_ok`
- **F1, replayed on HEAD** with the fifteenth review's own plants (read-only, from `/tmp/rv15_Kajfvn/plants`):
  - `t_earlier_naive` → `('R15N','IPW_FORM','2026-12-02T08:00:00')`
  - `t_planback_naive` → `('R15Pe2','IPW_FORM',…)`
  - `t_moved_naive` → `('R15PeM2','IPW_FORM',…)`
- **Its O2:** `t_planback_tie` → `('R15Rv','IPR_CARRY','R15C')`.
- **Its O1:** `t_completed` and `t_movechain` give only IPP_* lines, so they are accepted.
- **F2:** at e17d194, IPR_MOVED exempted Done and Cancelled and had no out-scoping (`FILTER (?sv IN (backlog:Done, backlog:Cancelled))`). The repaired sentences now say exactly that, "as at the eighth review", in check 12's description and in the D17_2 design. F2 is repaired.

**Does IPW_FORM remove the class of fault?** For the records the rules read, yes. Every time the rules compare now needs a zone. Values are compared, not text:

| Plant (own) | Result |
|---|---|
| `c_zone_equal`: re-ranked and re-planned at 15:00Z, the review's instant written in +03:00 | accepted |
| `c_zone_before`: the re-plan at 14:59Z, a minute before the review, though "14:59" sorts after "18:00" as text | `('R16Rv','IPR_CARRY','R16C')` |
| `m_zone_after`: moved out at 15:30Z (after the review) | `('R16Rv','IPR_MOVED','R16M')` |
| `m_zone_before_ok`: moved out at 14:30Z (before the review) | accepted |
| `c_illtyped`: a plan back into R16A at `T26:00:00Z` | `('R16PeC2','IPW_FORM',…)` and IPR_CARRY |

The class stays closed only for what the rules read. They do not read when an item finished (G1).

**IPR_CARRY: ways to defeat it, all planted in the live register + base.**

| Plant | IPage | Result |
|---|---|---|
| `c_ok`: re-ranked, re-planned into R16B | nothing | accepted (correct) |
| `c_hist_ok`: re-planned into R16L, which later starts, finishes the story and is closed by its own review (a correct history) | nothing | accepted (correct) |
| `c_earlier_closedlater`: into an earlier box, still open at the re-plan (its review comes a day later) | IPR_CARRY | refused |
| `c_nostart_plannedbefore`: into a Ready box with no start, planned before R16A started | IPR_CARRY | refused |
| `c_closed_tie`: into a box whose closing review is held at the same instant as the re-plan | IPR_CARRY | refused |
| `c_otherlineage` (Lineage 6), `c_cancelled`, `c_oldscore` (score one second before the review) | IPR_CARRY | refused |
| `z_nolin`: the reviewed box has no lineage, so IPR_CARRY does not bind it | nothing | the framework refuses it: `R16Z L2: this work item or container belongs to no lineage` (not in `z_lin`). The analysis's reliance paragraph holds |
| `c_ended`: into a box that started later but ended (iterationEnd) before the re-plan | nothing | the framework refuses it while the story is open: `R16C L4: this story was committed to an iteration that has since closed, and it is still open` (not in `c_ok`) |
| `c_dup`: two identical re-plans into R16B at the same instant | IPR_CARRY | refused. A correct history is refused (O3) |

**IPR_MOVED and IPR_LEFT: a member finished after the review.** One case gets through (G1).
- **`m_dl`:** story R16M is a member of R16A, planned into it, and not flagged by R16Rv.
  - Its own records date its finish after the review: `finishedAt` and its T_Complete move are at 2026-12-01T15:00+03:00, while the review was at 2026-11-30T18:00+03:00.
  - IPage reports nothing.
- **Control `m_dl_ctl`:** the same story finished at 17:00+03:00, before the review.
- **The framework:** `diff` of the two outputs is empty ("FRAMEWORK IDENTICAL"), with 52 violations in both, all from the bare records.
- **`m_done_later`:** the same story, moved after the review into a later box and finished there. IPage reports nothing.

**IPD_EVIDENCE and check 5.**
- The brief's cases (item 2, clone G16) are refused.
- **Own variants:**
  - `e_hash_on_test` (hash on a TestEvidence): `IPD_EVIDENCE` and `IPW_FORM`.
  - `e_hash_other_file` (hash on LICENSE, test spec README.md): `IPD_EVIDENCE`.
  - `e_epic_nohash` (a Done epic with ReviewEvidence only): `IPD_EVIDENCE`.
  - `e_ok`: accepted.
  - `e_twotyped` (Artifact+Test, wrong hash): accepted by the shapes, but the bridge prints a mismatch, and check 5 keeps the worst line (the D16_dualkind and D16_testartifact probes PASS).
- **The bridge on ReleaseEvidence**, `brtest/r.ttl`, bridge 1.1.0:
  - `R16RL9` is a ReleaseEvidence with LICENSE's hash.
  - On `clean` it prints `VERIFIED R16RL9 package hash matched LICENSE`.
  - On `G16`, where LICENSE is changed, it prints `UNVERIF. R16RL9 no file under the workspace matches the recorded package hash`.
  - So the bridge does compare a ReleaseEvidence hash (G2).
- I found no record that meets IPD_EVIDENCE while a changed evidence file goes unfound.

## 1. The release check on a clean clone of HEAD

`cd /tmp/rv16_96038114/clean && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest`, with the 8 tags copied in.
- **Result:** exit 0, 3 min 21 s, **92 PASS lines, no FAIL line**, `RELEASE CHECK: PASS`.
- **Among the lines:**
  - `PASS the register conforms to the framework's shapes -- results : 0 Violation`
  - `PASS every recorded verification … -- 3571 verified, 52 report(s) …, 26 recorded deletion(s), 190 fact(s) of earlier runs moved on since, 5 evidence file(s) replaced by a newer version`
  - `PASS the framework's concurrency rule accepts the planted governed pair`
- **Afterwards** `git status` shows ` M MANIFEST_SHA256.txt` (O1).

## 2. My own faults (full release check, at most two at a time)

| Story | Clone | Fault (in the live register unless said) | Result |
|---|---|---|---|
| D16_2 | G16 | base +<br>**D1:** Done task R16T1 of Lineage 5 whose only evidence is a TestEvidence on the release check, with no hash.<br>**N1:** Done story R16N1 whose only hash is a ReleaseEvidence attesting its criterion, beside a ReviewEvidence naming `CHANGELOG_v1_19_8.md#top`.<br>**Changed file:** `LICENSE` changed behind R16E1's hash | exit 1, 89 PASS.<br>`FAIL the register conforms … 76 Violation`<br>`FAIL every recorded verification … UNVERIF. R16E1: hash mismatch: recorded c71d239df91726fc, actual c5cecd277ee33e8c`<br>`FAIL the register holds under IPage's own shapes …` (ip.py: `('R16T1','IPD_EVIDENCE')`, `('R16N1','IPD_EVIDENCE')`)<br>`RELEASE CHECK: FAIL` |
| D17_2 | G17 | base +<br>**D2:** R16D re-ranked, then re-planned after the review only into R16E, which started a day earlier and is still In Progress.<br>**N2:** R16Q re-planned only into R16G, whose closing review is held at the very instant of the re-plan (19:00+03:00 = 16:00Z) | exit 1, 90 PASS.<br>`FAIL the register conforms … 78 Violation`<br>`FAIL the register holds under IPage's own shapes …` (ip.py: `('R16Rv','IPR_CARRY','R16D')`, `('R16Rv','IPR_CARRY','R16Q')`)<br>`RELEASE CHECK: FAIL` |
| D10_3 | D10 | Lineage 4 no longer governs Lineage 5 (`governsLineage pcl:Lineage06` only), and Lineage 5 is set `LS_Scoped` | exit 1, 91 PASS.<br>`FAIL the register conforms … 2 Violation`, the validator giving `[Violation] Lineage05 L1: this lineage and another are both active … and nothing connects them`<br>`RELEASE CHECK: FAIL` |

## 3. False claims in the nine artifacts and in checks 11 and 12

**Checked and true**
- **The vendored copy is the published 5.5.52.** `diff -rq -x __pycache__` of 01–03 against `brsf552` (5adf478) is empty, and so is the VERSION diff.
- **D10_3 analysis:**
  - The tool differences 5.5.49→5.5.52 are only finding-kind, lineage-scope, story-step (1.2.0→1.4.0) and urgency (1.4.0→1.5.0) with their probes (`diff` of the two 03-tooling listings).
  - The governed-pair probe gets 1 concurrency refusal under 5.5.49 and 0 under 5.5.52.
  - The register is conformant (item 5).
- **D10_3 design:** `.backlog-guard.json`, `.githooks/*`, the CI workflow and `.claude/settings.json` name `v5_5_52`, and 5.5.42 and 5.5.49 stay.
- **The verifications** are dated by commit. D17 §33's 92 PASS lines and D16 §11's counts (3571/52/26/190/5) match my run.
- **D17_2 analysis:** the reliance paragraph holds (`z_nolin`).
- **Check 12's chronological passages,** read as dated accounts.

**False today**
1. **"The bridge compares a hash only on ArtifactEvidence."** Bridge 1.1.0 also compares a ReleaseEvidence's `hasPackageSHA256` with every file of the workspace (`check_release` → `find_by_hash`). A changed file is found that way (item 0, R16RL9). The claim stands in four places:
   - **D16_2 analysis, row 4:** "the bridge compares a hash only on that kind";
   - **D16_2 design:** "The framework's evidence bridge compares a recorded hash only for `ArtifactEvidence`". The same design later says that the bridge "also reads hasPackageSHA256";
   - **D16_2 verification:** "`ArtifactEvidence`, the only kind whose recorded hash the framework's evidence bridge compares". This sits under the dated heading "at 94c3dea", but bridge 1.1.0 was the same then;
   - **release check 1.7.0, check 12's description:** "The bridge compares a recorded hash only for ArtifactEvidence".

   This is G2.
2. **D17_2 analysis, row 4 (undated, present tense).** It says IPR_CARRY's later box is "Proposed, Ready or In Progress (not Done, not dissolved) … or has not started (Proposed or Ready, …)". Since 84ad8d2 the rule has no condition on the later box's state. It requires only that no review had closed the box at the re-plan and that it is not Cancelled. So a box Done today is accepted: `probe_D17_completed_ok`, whose Box2 is Done, PASSes as accepted, and so does my `c_hist_ok`. The row also leaves out the latest-event and tie conditions. This is G3.
3. **IPR_MOVED's words against its query.** Its message says the story is "not Done" "when the review was held". The query reads the item's state today (`FILTER NOT EXISTS { ?value backlog:hasState backlog:Done }`). The D17_2 analysis's row 1 says the same: "a story still planned into the box when the review is held, not Done". This is part of G1, and `m_dl` shows the gap.

## 4. What the analyses say the framework (shapes 1.239.0) refuses

Read in the shapes:
- **IterationNotCleanedShape** (`backlog_shacl_v1_239_0.ttl` around line 5309) reads `?story backlog:memberOfContainer ?it . FILTER NOT EXISTS { ?story backlog:hasState backlog:Done }`. That is the state today. No framework shape compares a member's `finishedAt` or its move into Done with the closing review's `heldAt`: grep `closesStory|heldAt` finds only advisories on metric readings.
- **The D17_2 analysis, row 1, says IPage has nothing left for this fault** beyond closesIteration, IPR_MOVED and IPR_LEFT. But all three read the state today, so a story finished after the review passes the framework and IPage alike (`m_dl` vs `m_dl_ctl`: framework output identical). The data needed is there. Lineage 5 adopts `RS_FlowPointsRecorded` and `RS_StatusHistoryRecorded`, so its Done items must record `finishedAt` equal to their last move into Done (G112/G113 fire on my bare plant).
- **The other claims hold.** EvidenceBoundDoneShape (L2), ItemCompletenessLinkageShape (L2 for no DoD, L3 for an unattested criterion), SprintReviewCeremonyShape and the advisory IterationEndedIncompleteShape are as the analyses say. The concurrency rule follows the governing link (D10).
- **The bridge claim** is the exception (item 3.1).

## 5. The criteria, from my own runs

- **Validator 1.22.0, whole register** (clean clone): `results : 0 Violation, 275 Warning, 0 Info`, `VERDICT : CONFORMANT`, exit 0.
- **`--validate-lineage Lineage04`** (register + archive 1.3.0): `counts : 0 Violation, 217 Warning`, `holds clean under CURRENT, live shapes`, exit 0.
- **Order check 1.25.0:** `VERDICT : PASS …`, exit 0. Box 4's stories are disclosed as `PLANNED_LATE … 7f284bc < … 6baf2fc`.
- **AC4_D10_3: holds.**
  - The guard, hooks, CI and release check read 5.5.52, copied whole.
  - The register and archive are conformant.
  - Step 11 passes.
  - My D10 fault fails the gate.
  - X_Rules reads 0 on the Done copy.
- **AC4_D16_2: holds.**
  - Every D16 fault I planted fails the gate (G16).
  - I found no way past IPD_EVIDENCE or check 5.
  - The live register passes.
  - X_Done reads 0 on the Done copy.
  - (Its analysis carries the false claim G2.)
- **AC4_D17_2: does not hold in full.** It requires the gate to refuse a Delivery lineage in which "a review leaves a member story neither Done nor flagged for carry-over".
  - `m_dl` is such a review: by the register's own `finishedAt` and move into Done, the story was unfinished when the review closed its box. The gate does not refuse it: IPage gives nothing, and the framework's output is identical to the control in which the story finished before the review (G1).
  - The other D17 faults are refused (G17 and item 0), the live register passes, and X_Review reads 0 on the Done copy.
- **DoD4 (stored ASK queries, `scripts/dod.py`):**
  - **On the register:** DoD4_1–7 are all False, so they hold.
  - **On the Done copy (sha 2ee8fd84…):** DoD4_3–7 are False. DoD4_1 (evidence) and DoD4_2 (verifier) are True, so the close owes both.
  - **DoD4_8** holds (0 Violation). **DoD4_9** holds on HEAD (item 1).

## 6. The readings

`python3 -I backlog_run_measures_v1_1_0.py <register> --archive 05-lineage/archive/interactive_page_lineage_abox_archive_v1_3_0.ttl --objective <O>`

| Objective | Register (f93c625a…) | Three stories Done (2ee8fd84…) |
|---|---|---|
| Obj4v2_X_Rules | 1 | 0 |
| Obj4v2_X_Done | 1 | 0 |
| Obj4v2_X_Review | 1 | 0 |
| Obj4v2_A_Phases | 2 | 0 |
| Obj4v2_Execution | 11 | 8 |
| Obj4v2_Mission | 10 | 7 |

## Defects

- **G1: a member left unfinished at the closing review and finished later gets through.** This is against criterion AC4_D17_2 and the false claim in 3.3.
  - **What is wrong:** IPR_MOVED, IPR_LEFT and the framework's IterationNotCleanedShape judge "Done" by the item's state today. A story planned into and member of a box, not flagged by the review that closes the box, and finished a day later (its `finishedAt` and T_Complete move after the review's `heldAt`) is accepted. So is the same story moved after the review into another box and finished there.
  - **Why it is a defect:** this is the fault the criterion names. IPR_MOVED's own message promises "not Done … when the review was held".
  - **Evidence:**
    - `m_dl`, `m_done_later`, `m_done_later_member`: IPage reports nothing;
    - framework `diff` of `m_dl` against `m_dl_ctl` is empty.
  - **Possible remedy:** IPR_MOVED and IPR_LEFT count a story as Done only when its `finishedAt` (or its last move into Done) is at or before the review's `heldAt`. IPW_FORM pins those times, single and zoned. Add a probe of each case.
- **G2: "the bridge compares a hash only for ArtifactEvidence" is false.** It appears in the D16_2 analysis, design and verification and in check 12's description.
  - **What is wrong:** bridge 1.1.0 also matches a ReleaseEvidence package hash against the workspace, and finds a changed file that way (R16RL9: VERIFIED on clean, UNVERIF. on G16).
  - **What still holds:** IPD_EVIDENCE's design does not depend on the claim. It needs a hash bound to the named path, which only ArtifactEvidence gives.
  - **Remedy:** say "compares a hash with the file the evidence names only for ArtifactEvidence; a ReleaseEvidence hash is matched against any file of the workspace, bound to no path".
- **G3: the D17_2 analysis's row 4 describes IPR_CARRY as it was before 84ad8d2.**
  - **What is wrong:** it says the later box is Proposed, Ready or In Progress, not Done. The rule now accepts a later box Done today when no review had closed it at the re-plan (`probe_D17_completed_ok`, `c_hist_ok`).
  - **Remedy:** state the rule as it is, or date the row and add the fourteenth- and fifteenth-review changes.

## Observations

- **O1. `MANIFEST_SHA256.txt` is still stale.** `--write-manifest` at HEAD modifies it. This is the earlier reviews' O1/O3.
- **O2. The framework has moved on.** The published `VERSION.txt` reads 5.5.53, and `d2861e1` is the 5.5.54 changelog. AC4_D10_3 is scoped to 5.5.52 and holds. The next take-up is a backlog matter.
- **O3. Identical duplicate re-plans are refused.** Two planning events of the same item into the same valid box at the same instant are refused by IPR_CARRY, because a tie counts against the work even when both events agree (`c_dup`). The tie rule could count only a tied event into a different box.
- **O4. Earlier observations stand.** The gate does not check that the guard, hooks and CI read the newest copy (I checked them by hand). Times in the future are accepted (not re-planted).
- **O5. A later box that had already ended at the re-plan passes IPR_CARRY** (`c_ended`). The framework refuses it only while the story is open (L4 "committed to an iteration that has since closed"). Once the story is Done, nothing records that it was carried into an ended box. This is the same root as G1 and could be handled with it.

## Verdict

Under IP-R13 a box is closeable when every story's criterion holds and no false claim stands. Here:
- AC4_D10_3 and AC4_D16_2 hold.
- AC4_D17_2 does not hold in full (G1).
- The false claims G1 (3.3), G2 and G3 stand.

**NOT CLOSEABLE.**

Finished 2026-12-02T22:59:22Z
