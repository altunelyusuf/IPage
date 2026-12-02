# Box 4 of Lineage 4: ninth independent review

**Started:** 2026-12-02T17:52:37Z.
**Reviewer:** Claude Opus 5.5 (claude-opus-5-5). I am a separate agent. I built nothing in this box, and I wrote none of the eight earlier reviews.

**What I reviewed**
- HEAD 291f954 on branch lineage4-work. The working tree was clean at the start and is clean at the end.
- Register 0.76.0, sha256 f93c625a….
- IPage shapes 1.5.0 and release check 1.7.0.
- The vendored framework 5.5.52: validator 1.22.0, shapes 1.239.0, vocabulary 1.187.0.

**Scratch:** `/tmp/rv9_189316523`, a new directory.
- `scripts/mk.sh NAME` makes a fresh clone of HEAD and copies in the 8 IPage-v* tags.
- `scripts/rc.sh NAME` runs the command of item 1 in that clone.
- `scripts/ipshapes.py` runs IPage's shapes alone on the register plus plants, as check 10 does.
- `scripts/fw.sh` runs the framework's validator on the register plus plants. Its output goes to `comb/*.out`.
- Plants are in `plants/`. They use my own names (R9…).
  - `base`: a Done box R9B1 of Lineage 5, with a start, base plan and package; a Done story with hashed evidence; a typed review R9Rv with `ceremonyFor` and `closesIteration` R9B1; and a running later box R9B2.
  - `early`: an earlier running box R9B0, an earlier Done box R9B0d with its closing review, and a later box R9B9 that is already Done.
  - Under IPage's shapes, `base` + `early` gives `conforms True []`.
- How I judge a framework result: I compare its Violation lines against the control `ctl` (`base` + `early`: 50 Violations, all of them lines about incomplete planted records, which I call bare-record lines below).

## 0. Are the earlier defects repaired? Can the rules be defeated?

**The brief's cases, planted in the live register of a copy** (plant `m0`; clone f_m0, where the file `08-default-format/default_page_format_v1_0_0.html` was also changed after its hash was recorded)

`ipshapes base early m0` gives:
`('R9N1','IPD_EVIDENCE')`, `('R9T1','IPD_EVIDENCE')`, `('R9Rv','IPR_CARRY','R9C2')`, `('R9Rv','IPR_CARRY','R9C3')`, and `('R9Rv9','IPR_MOVED','R9C3')`.
The last line appears because R9C3 is planned into the Done box R9B9 before that box's own review. The control `m0ctl`, the same stories re-planned into R9B2, gives `conforms True []`.

| Defect | My plant | Result |
|---|---|---|
| D1 | Done **task** R9T1. Its ArtifactEvidence names VERSION.txt and records no hash. | IPD_EVIDENCE refuses it. |
| N1 | Done story R9N1. Its only hash is a package hash on ReleaseEvidence. Its TestEvidence names README.md. | IPD_EVIDENCE refuses it. |
| D1/N1, changed file | R9CF has hashed ArtifactEvidence on the page-format file, and that file is then changed | Check 5: `FAIL … UNVERIF. R9ECF: hash mismatch: recorded 9c80d58ae7aa44a2, actual a5d43b2b818b0339` |
| D2 | R9C2 is flagged and re-scored, then re-planned after the review only into R9B0, an earlier box that is still running | IPR_CARRY refuses it. |
| N2 | R9C3 is flagged and re-scored, then re-planned after the review into R9B9, a later box already Done | IPR_CARRY refuses it. |
| W1 | `b_cancel`: a member story of R9B1 is set Cancelled under a closing review. Framework: `R9Rv L1: this review closed its iteration, but at least one story still a member of it is neither Done nor named …`. HEAD's probe_D17_noclose is refused (item 1). | Repaired, but not as a class: see X1. |
| W2 | probe_D16_blankevidence is refused by IPW_FORM (item 1). Check 5 still counts 5 replaced files, not 6. | Repaired |
| W3 | Line 295 of the release check now requires the activity to end in `_Changes`, `_Validate` or `_Outside`. The 755 / 86 / 841 counts are correct (185 FormDomain shapes target 755 properties; the vocabulary has 841). | Repaired |
| W1's O1 (silent move) | `c_ctl`: a story planned into R9B1, moved by membership to R9B2 and never flagged | `('R9Rv','IPR_MOVED','R9Sm')`. Repaired. |
| D3–D5, N3, N4, M1, M2, O4, K1, K2, P1, P2, Q1–Q3, U1, U3, U5, V1, V2 | Their probes, in my run of HEAD (item 1) | All PASS |

**Release check on f_m0:** `exit=1`, with these lines:
- check 4: `FAIL … 148 Violation`;
- check 5: the hash mismatch above;
- check 10: `FAIL the register holds under IPage's own shapes …`;
- `RELEASE CHECK: FAIL`.

**Ways to defeat the rules, planted. IPage's shapes first, then the framework's lines against the control.**

| # | Rule attacked | Plant | IPage | Framework (new lines, not bare-record) | Result |
|---|---|---|---|---|---|
| a | IPR_NOREVIEW | `a_sub2`, `a2_sub2`: a Done box typed with a register-declared subclass of Iteration (the IPR_NOREVIEW target reads the exact class), with no review and a Cancelled or In-Progress member. To pass IPD_EVIDENCE it needs `hasEvidence`, so its class must also be a WorkItem. | `conforms True []` | `L1: this work item carries a property whose rdfs:domain is WorkItemContainer, and the two classes are declared disjoint` (and, for the In-Progress member, `L1: a container's asserted state disagrees …`) | Caught |
| b | IPR_MOVED | `c2_notime`: the plan into R9B1 records no time | `conforms True []` | `L1: a planning event must record when it happened.` | Caught |
| c | IPR_MOVED | `c_move`: re-planned before the review into the earlier **Done** box R9B0d, then moved by membership to R9B2 | `conforms True []` | `R9Sm L4: this story is planned into more than one iteration` | Caught |
| d | IPR_CARRY | `d3_back`: re-planned into R9B2 after the review, then planned again into the Done box R9B0d | `conforms True []` | `R9Cb L4: … planned into more than one iteration` | Caught |
| e | IPR_MOVED / framework | `g_twostate`: a member story recorded as both In Progress and Done | `conforms True []` | `L1: a work item must have exactly one lifecycle state` and `R9B1 L1: a container's asserted state disagrees …` | Caught |
| **f** | **IPR_NOREVIEW + IterationNotCleanedShape** | **`e_substory` (X1)**: a member of R9B1 typed `pcl:R9StoryKind`, declared in the register as `rdfs:subClassOf backlog:Story`. It is set Cancelled at the closing review R9Rv, with a planning event into R9B1, and is neither Done nor flagged. | **`conforms True []`** | **None.** The only new lines are bare-record ones (`R9PSk L1 execution task`, `R9PSk RNP_SPRINT_NOPKG`, `R9Sk G113`). The control `e_ctl`, typed `backlog:Story`, gives `R9Rv L1: this review closed its iteration, but …`. | **Gets through** |
| g | Same as f, with a framework sibling class | `e_defect`: the member typed `backlog:Defect` | `conforms True []` | Not run. By reading, IterationNotCleanedShape selects `?story a backlog:Story` only. | See O1 |

**Why f gets through**
- IterationNotCleanedShape (shapes 1.239.0, lines 5318–5323) selects `?story a backlog:Story` with no subclass path. The validator runs pyshacl without inference.
- IPW_FORM's generated shapes use `sh:class`, which accepts a register-declared subclass.
- R1a derives Done for a box whose members are all Done or Cancelled.
- IPR_MOVED accepts Cancelled.

So W1's fault (a member story left Cancelled, neither Done nor flagged, at the review that closes the box) stands whenever the story is typed with a subclass of Story.

**Clone f_x1** holds `base`, `early` and `e_substory` in the live register. Its release check gives:
- `FAIL the register conforms to the framework's shapes -- results : 53 Violation`. This is exactly the control's 50 bare-record lines plus the 3 above. None of them names the Cancelled member.
- `PASS every recorded verification … 3572 verified, …, 5 evidence file(s) replaced by a newer version`
- `PASS the register holds under IPage's own shapes (its lineage rules)`

**Does IPW_FORM remove the class of fault?**
- Several values on one record: yes. `g_twostate` is caught (by the framework).
- Two boxes on one review: yes. No new escape found.
- Untyped nodes: yes.
- The wrong type: not fully. A **subclass** declared in the register satisfies IPW_FORM's `sh:class`, while the framework's rule and IPage's IPR_NOREVIEW and IPD_EVIDENCE read exact classes. For boxes and evidence this happens to be caught by other rules (row a; the bridge and IPD_EVIDENCE both require exact ArtifactEvidence). For a story under a closing review it is not caught (row f). The live register declares no `rdfs:subClassOf`, so a shape refusing register-declared subclasses of framework classes would hold on it.

## 1. The release check on a clean clone of HEAD

`cd /tmp/rv9_189316523/clean && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest`

- It ran for 4 min 2 s and exited 0.
- It printed **72 PASS lines and no FAIL line**, then `RELEASE CHECK: PASS`.
- Among the PASS lines:
  - `PASS every recorded verification … -- 3571 verified, 52 report(s) …, 26 recorded deletion(s), 190 fact(s) of earlier runs moved on since, 5 evidence file(s) replaced by a newer version`
  - `PASS IPage's rule IPR_NOREVIEW refuses the planted probe D17_noclose`
  - `PASS IPage's rule IPW_FORM refuses the planted probe D16_blankevidence`
  - `PASS IPage's rule IPR_MOVED refuses the planted probe D17_silentmove`
  - `PASS IPage's rule IPR_MOVED accepts the planted probe D17_replannedbefore_ok`

## 2. My own faults (full release check, at most two at once)

| Story | Clone | Fault | Result |
|---|---|---|---|
| D10_3 | f_d10 | The gate pointed at the old framework: `BRSF_ROOT=packages/backlog-roadmap-framework-v5_5_49` | `FAIL the framework's concurrency rule accepts the planted governed pair`, `RELEASE CHECK: FAIL`, exit 1. Caught. |
| D16_2 | f_m0 (live register) | D1, N1, a changed file | Check 5 and check 10 FAIL (item 0). Caught. |
| D17_2 | f_m0 (live register) | D2, N2 | Check 10 FAIL (IPR_CARRY). Caught. |
| D17_2 | f_x1 (live register) | A sub-kind story left Cancelled at the closing review (X1) | Checks 5 and 10 PASS. Check 4 fails only on bare-record lines. **Not caught.** |

## 3. False claims in the nine artifacts and in checks 11 and 12

**Checked and true**
- The vendored copy equals the published `5adf478` ("v5.5.52 public distribution"): `diff -rq -x __pycache__` of 01–03 is empty, and VERSION reads 5.5.52.
- The D10_3 analysis's list of changes matches the 5.5.49 and 5.5.52 copies:
  - tooling differs only in the four probes, story step 1.4.0 and urgency 1.5.0;
  - shapes are 1.239.0, vocabulary 1.187.0, reference register 1.240.0.
- The guard, both hooks, the CI workflow and `.claude/settings.json` name 5_5_52.
- The archive folder holds shapes 1.4.0.
- The counts in check 12's description and in the D17_2 analysis are true: 755 targeted properties, 841 in the vocabulary, 86 not covered.
- The release check's description of the eighth-review repairs matches the code (lines 295, 479–486).
- The run accounts in the three verification reports are dated to named commits.

**False today**
1. **D17_2 design, first bullet under IPage's shapes**: "`IPR_NOREVIEW:`. A Done box of a governed production lineage must have a sprint review that names it (`ceremonyFor`)."
   - This sentence is undated and in the present tense.
   - Since the eighth review, the rule also requires `closesIteration`, and a box whose review only names it is refused (probe_D17_noclose).
   - The design has no "After the eighth review" section, and it does not mention IPR_MOVED at all, though its own story's gate now runs that rule.
2. **D17_2 analysis, row 1, "Left for IPage"**: IPR_NOREVIEW "so this framework rule reads it", with no other gap named.
   - The framework rule reads only members typed exactly `backlog:Story`.
   - A member story of a register-declared subclass of Story, left Cancelled, is read by neither rule (X1).
   - So the row's account of what is left is false for that case.

## 4. What the framework already refuses (shapes 1.239.0)

**D16, rows 1–3: true**
- EvidenceBoundDoneShape (line 567) carries both L2 messages (lines 572, 579).
- ItemCompletenessLinkageShape (line 1210) carries the L2 message on a missing Definition of Done (line 1224) and the L3 message (line 1246).

**D16, row 4: true for the bridge**
- `check_artifact` is the only check that compares a hash.
- Its wording "evidence that records no hash … is left as a report" holds for TestEvidence. ArtifactEvidence without a hash is printed VERIFIED ("artifact exists (no hash recorded to compare)"). See O3.

**D16, box paragraph: true**
- R1a (line 7385 on) derives Done when every in-scope, unflagged member is Done or Cancelled and one is Done.

**D17**
- Row 1: framework part true for a review with `closesIteration`. As shown in item 3.2, it is incomplete for subclass-typed stories.
- Row 2: true. SprintReviewCeremonyShape has the four L1 messages (one iteration, when, plan reviewed, closes or flags).
- Row 3: true. No framework rule refuses a closed box with no review.
- Row 4: true. IterationEndedIncompleteShape (line 2965) is an Advisory.

## 5. The criteria, from my own runs

**The framework's tools**
- Validator on the register: `results : 0 Violation, 275 Warning, 0 Info`, `VERDICT : CONFORMANT`, exit 0.
- `--validate-lineage Lineage04` on the register and archive merged: `counts : 0 Violation, 217 Warning`, `holds clean under CURRENT, live shapes`, exit 0.
- Order check: `VERDICT : PASS`, exit 0. The three stories are disclosed as `PLANNED_LATE … 7f284bc < … 6baf2fc`.

**The acceptance criteria**
- **AC4_D10_3: holds.** Evidence: item 1, item 2 (f_d10), item 3's checks of the copy and the guard, and X_Rules = 0 on the Done copy.
- **AC4_D16_2: holds.**
  - Every fault I planted is refused: the brief's D1, N1 and changed file, and the W2 class.
  - The register passes.
  - X_Done = 0 on the Done copy.
- **AC4_D17_2: does not hold in full.** A review leaves a member story neither Done nor flagged for carry-over, and the gate passes (X1, clone f_x1). Every other case I planted is refused, by IPage's rules or by the framework.

**The Definition of Done (DoD4)**
- DoD4_1–7, run as their ASK queries:
  - On the register: all false, so they hold.
  - On the Done copy (ad0b308a…): DoD4_3–7 are false and hold. DoD4_1 (evidence) and DoD4_2 (verifier) are true, because the stories have no evidence or verifier yet. These are owed by the close.
- DoD4_8 holds (0 Violation).
- DoD4_9 holds on HEAD (item 1).

## 6. The readings

`python3 -I backlog_run_measures_v1_1_0.py <register> --archive 05-lineage/archive/interactive_page_lineage_abox_archive_v1_3_0.ttl --objective <O>`

| Objective | Register (f93c625a…) | Copy with the three stories Done (ad0b308a…) |
|---|---|---|
| Obj4v2_X_Rules | 1 | 0 |
| Obj4v2_X_Done | 1 | 0 |
| Obj4v2_X_Review | 1 | 0 |
| Obj4v2_A_Phases | 2 | 0 |
| Obj4v2_Execution | 11 | 8 |
| Obj4v2_Mission | 10 | 7 |

## Defects

- **X1** (against AC4_D17_2; makes item 3.2 false)
  - What is wrong: a member story of a closed box of a governed Delivery lineage, typed with a subclass of `backlog:Story` declared in the register, is set Cancelled at the review that closes the box, neither Done nor flagged. Nothing refuses it.
  - Why: IterationNotCleanedShape selects `?story a backlog:Story` exactly. IPW_FORM's `sh:class` accepts the subclass. IPR_MOVED accepts Cancelled.
  - Evidence: `e_substory` against `e_ctl` (framework), and clone f_x1 (checks 5 and 10 PASS).
  - This is W1's fault through the "wrong type" route that IPW_FORM was meant to close.
  - Possible remedy: IPW_FORM refuses a register-declared `rdfs:subClassOf` of any framework class (the live register has none), or IPR_MOVED / an IPage rule reads every member by `rdf:type/rdfs:subClassOf*`. Add a probe.
- **X2** (false claim, item 3.1)
  - The D17_2 design still describes IPR_NOREVIEW as requiring only a review that names the box (`ceremonyFor`), undated.
  - It has no account of the eighth-review repair or of IPR_MOVED.

## Observations

- **O1. Non-story members.** IterationNotCleanedShape reads only Stories. A Task, Defect, Spike or other work item left Cancelled in a box at its closing review, neither Done nor flagged, is refused by no rule (`e_defect`: IPage `conforms True []`). The AC names stories, so this is not a broken criterion. A Defect is a backlog item like a story, though, so a ruling is worth having.
- **O2. IPR_MOVED and the framework disagree on Cancelled.** IPR_MOVED accepts a Cancelled story, while the framework's rule refuses a Cancelled member under a closing review (`b_cancel`). This is the eighth review's O2, still open.
- **O3. Wording in the D16_2 analysis, row 4.** "Evidence that records no hash … is left as a report" is true only for TestEvidence. Unhashed ArtifactEvidence is VERIFIED by the bridge. The parenthetical narrows the sentence, so I do not count it as false.
- **O4. Some cases are caught only by framework rules that are not about review or carry-over.** Re-planning into a closed box before the review (`c_move`), and re-planning back after a carry-over (`d3_back`), are refused only by L4 "planned into more than one iteration". The gate holds today, but it rests on that rule.
- **O5. Earlier observations, not re-tested and still open:**
  - check 5 and check 10 read only the live register, not the archive;
  - the gate does not itself confirm that the guard, the hooks and CI read 5.5.52;
  - the shapes file's comment groups the 86 uncovered properties under "a union domain or none", though 28 of them have a single domain;
  - the published framework is at 5.5.53, while AC4_D10_3 names 5.5.52.

## Verdict

**NOT CLOSEABLE.** Under IP-R13:

- AC4_D17_2 does not hold in full (X1).
- The false claims X2 and item 3.2 stand.
- AC4_D10_3 and AC4_D16_2 hold.

Finished 2026-12-02T18:18:51Z
