# Box 4 of Lineage 4: fifteenth independent review (the verifier of record)

**Started:** 2026-12-02T21:50:11Z.
**Reviewer:** Claude Opus 5.5 (claude-opus-5-5). I am a separate agent. I built nothing in this box and wrote none of the fourteen earlier reviews.

**What I reviewed:** HEAD 33f7ca6 on branch lineage4-work. The working tree was clean before and after, apart from this file. Versions:
- register 0.76.0 (sha256 f93c625a…) and archive 1.3.0;
- IPage shapes 1.5.0 and release check 1.7.0;
- vendored framework 5.5.52 (validator 1.22.0, shapes 1.239.0, vocabulary 1.187.0, evidence bridge 1.1.0).

**Scratch:** `/tmp/rv15_Kajfvn` (new and empty at start).
- Clones `clean`, `G16`, `G17`, `GTZ` and `D10`, each with the 8 IPage-v* tags copied in.
- `brsf`: the published framework, with worktree `brsf552` at 5adf478.
- `scripts/ip.py FILE…` merges the files and runs IPage's shapes alone, as check 10 does. It prints (focus, code, value).
- `scripts/ipp.sh PLANT…` runs ip.py on the live register + `plants/base.ttl` + the plants.
- `scripts/fw.sh NAME PLANT…` merges the same files and runs the framework's validator 1.22.0.

**The base plant** (`plants/base.ttl`, names R15…), added to the live register:
- R15A: a Done box of Lineage 5, started 08:00Z;
- R15PlA: its planning;
- R15Rv: its review (ceremonyFor and closesIteration R15A, held 12:00Z, closesStory R15S1);
- R15B: a later, Proposed box;
- R15S1: a Done story, a member of R15A, with hashed ArtifactEvidence R15E1 on `.gitignore`.

**Controls:**
- Under IPage's shapes, the register + base gives only `('R15A','IPP_BASEPLAN')` and `('R15A','IPP_PACKAGE')`.
- Every framework result below is compared with a control of the same shape. Lines that differ only by a planted record being bare are ignored.

## 0. Earlier defects, and attempts to defeat the rules

**Earlier defects** (D1–D5, N1–N4, M1, M2 and its O4, K1, K2, P1, P2, Q1–Q3, U1, U3, U5, V1, V2, W1–W3 and its O1, X1, X2 and its O1 and O2, Y1, Y2 and its O1 and O2, Z1, Z2, A1, A2, B1, E1–E3 and its O2 and O3).
- Every probe kept for them passes on HEAD (item 1: 88 PASS lines).
- That includes the four new probes:
  - `PASS IPage's rule IPW_FORM refuses the planted probe D17_closedopen` (E2);
  - `… IPR_CARRY refuses … D17_planback` (its O2);
  - `… IPR_MOVED refuses … D17_moveother` (its O3);
  - `PASS check 5 counts the planted probe D16_emptyname as a failure` (E1).
- My own plants of the brief's cases in the live register are refused (item 2).

**E1 (check 5's name matching).** Read in the code:
- The bridge prints `str(ev).rsplit("#",1)[-1]`. Check 5 keys `by_name` by `re.split("[#/]")[-1]`.
- A line whose key is empty, not a plain token, or shared is counted bad, and so is any key not in `by_name` unless it is VERIFIED.
- Item evidence is left out of `fact` before any exemption.
- So an item's mismatch or missing-file line can end only as bad, or as "superseded" under the git-history condition.

I found no name that reaches an exemption. E1 is repaired.

**E2:** `ipo:FormClosedBoxShape` is present and refuses its probe. **E3:** the D17_2 design now says "not Done, that the closing review does not flag". The release check sentence is changed, but see F2.

**Does IPW_FORM remove the class of fault?** It does for several values, for two boxes and for wrong datatypes. It does not pin what a time comparison needs: **a time zone**.

rdflib (7.6.0, which pyshacl uses) puts every `xsd:dateTime` with no time zone before every one with a zone, whatever the value:

```
2026-12-03T14:00:00 (no zone) vs 2026-12-02T13:00:00Z:  a>b False  a<b True
```

The framework's own evidence bridge writes `verifiedAt` with no zone (`datetime.now().isoformat()`), and the register already holds one such time (line 527, `hasLevelReviewDate`). So these values are realistic. IPW_FORM accepts them (`sh:datatype xsd:dateTime` only).

**Ways to defeat the rules, planted.** "Framework" means the validator's lines against the stated control.

| Plant | Rule attacked | IPage | Framework | Result |
|---|---|---|---|---|
| `t_earlier_naive`: reviewed box R15N starts `2026-12-02T08:00:00` (no zone). Carried story R15D is re-ranked at 13:00Z and re-planned at 13:00Z only into R15Y, which is In Progress and **started 2026-12-01T08:00Z (earlier)** | IPR_CARRY (the brief's D2 case) | only IPP_* lines | identical to the control `t_earlier_aware` (diff empty) | **Gets through** (F1). Control `t_earlier_aware`: `('R15RvN','IPR_CARRY','R15D')` |
| `t_planback_naive`: carried R15C is re-ranked and re-planned into R15B at 13:00Z, then planned back into the closed R15A at `14:00:00` (no zone) | IPR_CARRY's latest-event test (the fourteenth review's O2 repair) | nothing | same as the aware control (bare lines of the extra planning event only) | **Gets through** (F1). Control `t_planback_aware`: `('R15Rv','IPR_CARRY','R15C')` |
| `t_moved_naive`: unfinished R15M is planned into R15A at 08:00Z, moved to R15B at 10:00Z, then planned back into R15A at `11:30:00` (no zone), before the review. It is not flagged | IPR_MOVED | nothing | identical to the control (diff empty) | **Gets through** (F1). Control `t_moved_aware`: `('R15Rv','IPR_MOVED','R15M')` |
| `t_planback_tie`: as above, but the plan back into R15A is at 13:00:00Z, the same instant as the re-plan into R15B | IPR_CARRY's latest event | nothing | same as the aware control | Gets through (O2) |
| `t_dissolved2`: the carried story re-planned only into R15Dz, Proposed but dissolved by an Owner's dissolution | IPR_CARRY "not dissolved" | nothing | `R15Dz L1: a container's asserted state disagrees with the state derived from its members` (not in the empty-box control) | Caught by the framework |
| `t_notime`: a planning event into R15A with no time (the D17_2 analysis's reliance paragraph) | IPR_MOVED | nothing (control with a time: `IPR_MOVED`) | `R15PeM0 L1: a planning event must record when it happened` | Caught by the framework; the reliance claim is true |
| `t_completed`: carried R15C is re-ranked and re-planned into R15K, finished there, and R15K is closed by its own review | IPR_CARRY, over-refusal | `('R15Rv','IPR_CARRY','R15C')` | | **Correct history refused** (O1); also at 4f7b4c3 |
| `t_movechain`: R15M is moved before the review into R15K, which is open then. R15K later closes and its review carries R15M on, re-ranked and re-planned | IPR_MOVED, over-refusal | `('R15Rv','IPR_MOVED','R15M')` | | **Correct history refused** (O1); new since the O3 repair (accepted at 4f7b4c3) |

**IPD_EVIDENCE.** The plants of item 2 cover the brief's cases, and all are refused:
- evidence of the ReviewEvidence kind only;
- a hash on ReleaseEvidence only;
- a changed file.

The bridge compares `actual == str(digest)`, so an empty, upper-case or short hash fails. A path outside the workspace is UNVERIF. A task with no lineage is refused by the framework (fourteenth review a1; the reliance paragraph). I found no record that meets IPD_EVIDENCE while its fault stands.

## 1. The release check on a clean clone of HEAD

`cd /tmp/rv15_Kajfvn/clean && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest` (8 tags copied in). Result: exit 0, 3 min 17 s, **88 PASS lines, no FAIL line**, `RELEASE CHECK: PASS`. Among the lines:
- `PASS the register conforms to the framework's shapes -- results : 0 Violation`
- `PASS every recorded verification … -- 3571 verified, 52 report(s) …, 26 recorded deletion(s), 190 fact(s) of earlier runs moved on since, 5 evidence file(s) replaced by a newer version`
- `PASS the framework's concurrency rule accepts the planted governed pair`

Afterwards `git status` shows ` M MANIFEST_SHA256.txt` (O3).

## 2. My own faults (full release check, two at a time at most)

| Story | Clone | Fault (in the live register unless said) | Result |
|---|---|---|---|
| D16_2 | G16 | base + **D1:** Done task R15T1 of Lineage 5 whose only evidence is a ReviewEvidence on README.md. **N1:** Done story R15N1 whose only hash is a ReleaseEvidence package hash (README.md's), beside a TestEvidence naming README.md. **Changed file:** `.gitignore` changed behind R15E1's hash | exit 1, 85 PASS. `FAIL the register conforms … 74 Violation`; `FAIL every recorded verification … UNVERIF. R15E1: hash mismatch: recorded 862263fa1f46c20f, actual f0dba0a7076c0020`; `FAIL the register holds under IPage's own shapes …` (ip.py: `('R15T1','IPD_EVIDENCE')`, `('R15N1','IPD_EVIDENCE')`); `RELEASE CHECK: FAIL` |
| D17_2 | G17 | base + **D2:** R15C1 re-ranked and re-planned after the review only into R15Y, In Progress, started a day earlier. **N2:** R15C2 re-planned only into R15G, a later box already closed by its own review and Done | exit 1, 86 PASS. `FAIL the register conforms … 78 Violation`; `FAIL the register holds under IPage's own shapes … IPR_CARRY …` (ip.py: `('R15Rv','IPR_CARRY','R15C1')`, `('R15Rv','IPR_CARRY','R15C2')`); `RELEASE CHECK: FAIL` |
| D17_2 | GTZ | base + `t_earlier_naive` + `t_planback_naive` + `t_moved_naive` | exit 1, but only from the plants' bare records: `FAIL the register conforms … 99 Violation` (bare lines, as in the per-plant diffs) and IPage's IPP_BASEPLAN and IPP_PACKAGE. ip.py on the same content shows no IPR_* line. **The three faults get through** (F1) |
| D10_3 | D10 | (own) An incomplete take-up: in `packages/backlog-roadmap-framework-v5_5_52/02-shacl-safeguards`, shapes 1.239.0 replaced by 5.5.49's 1.238.0. The other three parts stay new. In the live register, Lineage05 set `LS_Scoped` beside Lineage04 | exit 1, 86 PASS. `FAIL the register conforms … 1 Violation`, the validator there giving `[Violation] Lineage05 L1: this lineage and another are both active … and nothing connects them`; `FAIL the framework's concurrency rule accepts the planted governed pair`; `RELEASE CHECK: FAIL` |

## 3. False claims in the nine artifacts and in checks 11 and 12

**Checked and true**
- **The vendored copy is the published 5.5.52.** `diff -rq -x __pycache__` of 01–03 and VERSION.txt against 5adf478 ("v5.5.52 public distribution") is empty.
- **D10_3 design:**
  - `.backlog-guard.json` (`tooling_dir`, protected paths), `.githooks/pre-push`, `.githooks/commit-msg`, the CI workflow and `.claude/settings.json` name `v5_5_52`;
  - 5.5.42 and 5.5.49 stay;
  - step 11's code matches its description.
- **D10_3 analysis:** "The register 0.76.0 holds conformant under 5.5.52" holds (item 5).
- **D16_2 analysis and design:**
  - row 4 and the E1 paragraph ("history exemption … never to an item's evidence"): true by the code (item 0);
  - every D16/D17 probe holds a governed production lineage.
- **D17_2 analysis:**
  - the reliance paragraph (`t_notime`, and the fourteenth review's a1);
  - "not dissolved" (`t_dissolved2`, the framework refuses);
  - the IPR_MOVED row.
- **D16_2 and D17_2 verifications** are dated by commit. Their counts today match my run: 88 PASS (D17 §31); check 5's 3571 / 52 / 26 / 190 / 5 (D16 §11).
- **Check 12's IPW_FORM counts** (841, 755, 58, 15, and the rest) were confirmed by the fourteenth review. I found no change to the shapes' generated block since then.

**False today**
1. **IPR_CARRY "reads the item's latest planning event".** The release check's check 12 description says this ("After the fourteenth review"), and so does the D17_2 design's fourteenth-review paragraph. Both are present-tense claims. For a planning event recorded without a time zone, which IPW_FORM accepts, the rule does not find the latest event (`t_planback_naive`). This is part of F1.
2. **Release check 1.7.0, check 12 description, eighth-review sentence** (lines 78–80): "a story still planned into a box when the review closing it is held, neither Done nor Cancelled, must be flagged by the closing review for carry-over (or out-scoped by the Owner)". It sits in the "After the eighth review" passage, but it fits no single state:
   - at e17d194 the rule had no out-scoping exemption at all;
   - since the tenth review a Cancelled story is not exempt.

   So it is neither a true dated account nor true today (F2). The E3 repair produced this sentence.
3. **D17_2 design, "After the eighth review"**: IPR_MOVED "refuses a story … not Done, that the closing review does not flag for carry-over". At e17d194 the rule exempted Cancelled work (`FILTER NOT EXISTS { ?value backlog:hasState ?sv . FILTER (?sv IN (backlog:Done, backlog:Cancelled)) }`). So the sentence is false as a dated account. The tenth-review paragraph below it ("IPR_MOVED no longer lets cancelled work leave") contradicts it (F2).

## 4. What the analyses say the framework (shapes 1.239.0) refuses

Read in the shapes, with lines found:
- EvidenceBoundDoneShape (567; message at 572, "L2: a Done item must carry at least one Evidence artifact");
- ItemCompletenessLinkageShape (1210; 1224 "L2: no Definition of Done governs this item", 1246 "L3: … attested by no bridge-verified evidence");
- SprintReviewCeremonyShape (5273);
- IterationNotCleanedShape (5309; 5316 "L1: this review closed its iteration, but …");
- IterationEndedIncompleteShape (2965, `sh:Warning`, "Advisory: … has already ended, and the story is not Done").

The bridge compares a hash only in `check_artifact` and only when one is recorded (lines 101–116).

The claims of what is left for IPage hold, with two notes:
- The framework does not check a time's zone. The per-plant diffs show the framework identical with and without zones.
- No analysis claims that it does. The gap is IPage's (F1).

## 5. The criteria, from my own runs

- **Validator 1.22.0, whole register** (clean clone): `results : 0 Violation, 275 Warning, 0 Info`, `VERDICT : CONFORMANT`, exit 0.
- **`--validate-lineage Lineage04`** (register + archive 1.3.0): `counts : 0 Violation, 217 Warning`, `holds clean under CURRENT, live shapes`, exit 0.
- **Order check 1.25.0:** `VERDICT : PASS …`, exit 0. Box 4's stories are disclosed `PLANNED_LATE … 7f284bc < … 6baf2fc`.
- **AC4_D10_3: holds.**
  - The guard, hooks, CI and release check read 5.5.52, and its parts are copied together.
  - The register and archive are conformant.
  - Step 11 passes, and fails on my incomplete take-up (D10).
  - X_Rules reads 0 on the Done copy.
- **AC4_D16_2: holds.**
  - Every D16 fault I planted fails the gate (G16).
  - I found no way past IPD_EVIDENCE or check 5 (item 0).
  - The live register passes, and X_Done reads 0 on the Done copy.
- **AC4_D17_2: does not hold in full.** It requires the gate to refuse work flagged for carry-over that "is not re-ranked and planned into a later box".
  - `t_earlier_naive` re-plans carried work only into a box that started a day before the reviewed box. The gate accepts it because the reviewed box's start has no time zone (F1, clone GTZ).
  - The same aware case is refused (G17, `t_earlier_aware`).
  - The other D17 faults are refused, the live register passes, and X_Review reads 0 on the Done copy.
- **DoD4**, its stored ASK queries:
  - **On the register:** DoD4_1–7 are all false, so they hold.
  - **On the Done copy:** DoD4_3–7 hold. DoD4_1 (evidence) and DoD4_2 (verifier) answer true: the close owes both.
  - **DoD4_8 and DoD4_9:** DoD4_8 holds (0 Violation). DoD4_9 holds on HEAD (item 1).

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

- **F1: a time without a time zone defeats IPR_CARRY and IPR_MOVED** (criterion AC4_D17_2; false claim 3.1).
  - **What is wrong:** IPW_FORM pins times to `xsd:dateTime` but not to a zone. rdflib orders every zoneless time before every zoned one. So:
    - a reviewed box with a zoneless start lets carried work be "re-planned" into an earlier box (the brief's D2 case);
    - a zoneless plan back into the closed box is not seen as the latest event (undoing the fourteenth review's O2 repair);
    - a zoneless plan back into the closing box before the review escapes IPR_MOVED.
  - **The class:** "the wrong type" of the fifth review's Q3 (a string time), reached through a valid datatype. The framework does not catch it (its results are identical to the zoned controls).
  - **Evidence:** `t_earlier_naive`, `t_planback_naive` and `t_moved_naive` give no IPR_* line, while their zoned controls give `IPR_CARRY` / `IPR_MOVED`. In the full gate, clone GTZ fails only on the plants' bare records.
  - **Possible remedy:**
    - IPW_FORM requires every time the rules compare (iterationStart, heldAt, plannedAt, scoredAt) to carry a zone, for example `sh:pattern "(Z|[+-]\\d\\d:\\d\\d)$"`;
    - add probes for the three cases.
- **F2: two dated sentences about IPR_MOVED fit no state** (false claims 3.2 and 3.3).
  - **What is wrong:** check 12's eighth-review sentence and the D17_2 design's eighth-review sentence mix the rule as it was at e17d194 (Cancelled exempt, no out-scoping) with its later form.
  - **What it does not do:** no fault stands.
  - **Remedy:** state the eighth-review rule as it was ("neither Done nor Cancelled, flagged by the closing review"), and leave the out-scoping and the Cancelled change to the tenth-review sentences.

## Observations

- **O1. IPR_CARRY and IPR_MOVED judge an old review by the present state of later boxes, so they refuse correct histories.**
  - **`t_completed`:** carried work is re-ranked, re-planned into the next box, finished there, and that box is closed by its review. IPR_CARRY now refuses the first review. It did so already at 4f7b4c3, through its state condition.
  - **`t_movechain`:** work is moved before the review into the next open box, which later closes and carries it on properly. IPR_MOVED refuses the first review. This is new with the O3 repair; 4f7b4c3 accepted it.
  - **Why it is an observation:** no fault gets through, and the live register passes today, since Lineage 5 has no boxes.
  - **Why it matters:** the gate will fail on Lineage 5's second closed box with carry-over. The rules could read the later box's state at the re-plan, for example "no review closing it held before the re-plan". For the retrospective, before Lineage 5 runs.
- **O2. A tie defeats "the latest planning event".** A plan back into the closed box at the same instant as the re-plan into the later box passes (`t_planback_tie`). The rule could refuse when any latest event goes into a box that does not qualify. This is the fourteenth review's O2, reached another way.
- **O3. `MANIFEST_SHA256.txt` is still stale.** `--write-manifest` at HEAD modifies it. This is the thirteenth and fourteenth reviews' O1.
- **O4. The framework has moved on.** It published 5.5.53 and the 5.5.54 changelog on 2026-12-02, after 5.5.52 (`df4facb`, `d2861e1` in the published repository). The story is scoped to 5.5.52, so AC4_D10_3 holds. The next take-up is a backlog matter.
- **O5. IPR_MOVED's shape label is stale.** The shape's `rdfs:label` still says "is a member flagged for carry-over". It is not one of the judged artifacts.
- **O6. Earlier observations still stand.**
  - The gate does not check that the guard, hooks and CI read the newest copy (the thirteenth and fourteenth reviews' O5). I checked them by hand.
  - Times in the future are accepted (their O6). I did not re-plant this.

## Verdict

Under IP-R13 a box is closeable when every story's criterion holds and no false claim stands. Here:
- AC4_D10_3 and AC4_D16_2 hold.
- AC4_D17_2 does not hold in full (F1).
- False claims 3.1–3.3 stand (F1, F2).

**NOT CLOSEABLE.**

Finished 2026-12-02T22:22:41Z
