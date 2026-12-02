# Box 4 of Lineage 4: thirteenth independent review

**Started:** 2026-12-02T19:59:51Z.
**Reviewer:** Claude Opus 5.5 (claude-opus-5-5). I am a separate agent. I built nothing in this box and wrote none of the twelve earlier reviews.

**What I reviewed**
- HEAD deb24df on branch lineage4-work. The working tree was clean at the start and is clean at the end, apart from this file.
- Register 0.76.0 (sha256 f93c625a…), archive 1.3.0, IPage shapes 1.5.0, release check 1.7.0.
- Vendored framework 5.5.52: validator 1.22.0, shapes 1.239.0, vocabulary 1.187.0.

**Scratch:** `/tmp/rv13_1FOf`, a new directory.
- `scripts/ip.py FILE…` merges the files and runs IPage's shapes alone, as check 10 does. It prints (focus, code[, value]).
- `scripts/fw.sh NAME FILE…` merges the live register with the plants and runs the framework's validator (`out/NAME.out`).
- My plants use the names Q13…. `plants/base.ttl` holds:
  - a Done box Q13A of Lineage 5, started 2026-12-02T08:00Z;
  - its review Q13Rv (ceremonyFor and closesIteration Q13A, held 12:00Z);
  - a later Proposed box Q13B;
  - a Done story Q13S1 with hashed ArtifactEvidence on `.gitignore`.
- Control (live register + base): IPage `conforms False [('Q13A','IPP_BASEPLAN'), ('Q13A','IPP_PACKAGE')]`; the framework gives 34 lines on Q13 records, all of them bare-record lines. Every result below is read against this control.

## 0. Are the earlier defects repaired? Can the rules be defeated?

**Earlier defects.** D1–D5, N1–N4, M1, M2 (and its O4), K1, K2, P1, P2, Q1–Q3, U1, U3, U5, V1, V2, W1–W3 (and its O1), X1, X2 (and its O1, O2), Y1, Y2 (and its O1, O2), Z1, Z2: every probe for them PASSes on HEAD (item 1: 83 PASS lines, no FAIL).

**The twelfth review**
- **A1: repaired.**
  - `PASS IPage's rule IPW_FORM refuses the planted probe D17_importaxiom`.
  - My variant `imp2`: the register header imports a `file:` IRI, and a box holds a story through a local property. Result: `('http://example.org/rdodi/page-conditions-lineage/register','IPW_FORM')`.
  - My variant `imp3`: a header imports `<http://example.org/backlog#>` (with `#`). Result: `('Q13Hdr','IPW_FORM')`.
- **A2: repaired for the planted case, not for the whole class** (B1 below).
  - `PASS … D17_headeronnode`. My variant `hdr2` (`rdfs:isDefinedBy` on story Q13S1) gives `('Q13S1','IPW_FORM')`.
  - The exemption, however, reads `?this a owl:Ontology`, and nothing limits the register to one such node. A record typed `owl:Ontology` may carry the header properties.
    - `ontrec`: box Q13A is also typed `owl:Ontology`, with `owl:versionInfo "9.9.9"`, a versionIRI and `owl:imports <http://example.org/backlog>`. IPage gives only the control lines. The framework adds no line (still 34 Q13 lines).
    - Control `ontrec_ctl`: the same `versionInfo` without the type. Result: `('Q13A','IPW_FORM')`.
    - `ontrec2`: a second header `pcl:Q13Hdr2 a owl:Ontology ; owl:versionInfo "0.1.0" ; owl:versionIRI <…/0.1.0> ; owl:imports <http://example.org/backlog>`. IPage gives `conforms True []`; the framework validator exits 0.
  - None of these properties gives a framework term any meaning, so no lineage fault gets through this way. But the sentences that say "its one ontology header" are false (B1).

**Does IPW_FORM remove the class of fault?**
- Several values on a record the rules read: yes (state, start, time, lineage, box, path, hash, spec and review record are pinned).
- The wrong type: yes. A Done item that is also typed a box escapes IPD_EVIDENCE's target, but the framework refuses it (`storybox` below).
- Two boxes on one review: yes.
- An axiom stated in the register or brought in through an import: yes.

**The brief's cases, in the live register of a copy** (full release check, item 2). Results on the merged register from `ip.py`:

| Case | My plant (clone) | Result |
|---|---|---|
| D1 | Done **task** Q13D1 whose only evidence is a TestEvidence naming `README.md`, with no hash (L16) | Refused, `('Q13D1','IPD_EVIDENCE')` |
| N1 | Done story Q13N1. Its only hash sits on a ReviewEvidence (`VERSION.txt`). Beside it is a ReleaseEvidence whose package hash is that of `.gitignore` (L16) | Refused, `('Q13N1','IPD_EVIDENCE')`, and `('Q13EN1a','IPW_FORM')`, since a hash is ArtifactEvidence's alone |
| Changed file | Q13CF with hashed ArtifactEvidence on `README.md`; `README.md` then changed (L16) | Check 5: `UNVERIF. Q13ECF: hash mismatch: recorded f07f4f6847304fdd, actual a7dafe638c33daac` |
| D2 | Q13C2 flagged, re-scored at 12:10Z, re-planned at 12:20Z only into Q13E. Q13E is Ready with no start, but its planning ceremony was held at 06:00Z, before Q13A started (L17) | Refused, `('Q13Rv','IPR_CARRY','Q13C2')` |
| N2 | Q13C3 flagged, re-scored, re-planned at 13:30Z only into Q13F. Q13F started after Q13A but is already Done, closed by its review at 13:00Z (L17) | Refused, `('Q13Rv','IPR_CARRY','Q13C3')` |
| own | Q13G, a Done box whose review is `ceremonyFor` it but records no `closesIteration` (L17) | Refused, `('Q13G','IPR_NOREVIEW','Q13G')` |

Control `d17ctl` (Q13C2 re-scored and re-planned into Q13B) gives only the control lines.

**Ways to defeat the rules, planted** (IPage columns compare against the control; Framework: lines beyond the control other than the planted records' bare-record lines)

| Plant | Rule attacked | IPage | Framework | Result |
|---|---|---|---|---|
| `cancelbox` | IPR_NOREVIEW, IPR_LEFT: box set Cancelled (not Done) holding an In-Progress story, no review | nothing | `L1: this container asserts Cancelled with no dissolution behind it` and `L1: a container's asserted state disagrees with the state derived from its members` | Caught by the framework |
| `suspendbox` | The same with Suspended | nothing | `L1: a container's asserted state disagrees …` | Caught by the framework |
| `storybox` | IPD_EVIDENCE (its target leaves out boxes): a Done node typed Story and Iteration, with no evidence, closed by a review | nothing | `L2: a Done item must carry at least one Evidence artifact.` | Caught by the framework |
| `norole` | All rules (they read LR_Production): Lineage 4 governs a lineage with no role, which has a Done box with no review | nothing | `Lineage04 GOV_ROLES: …` | Caught by the framework |
| `ungoverned` | All rules (they read a governor): a production lineage with no governor, which has a Done box with no review | nothing | `Q13L8 GOV_NOGOVERNOR: …` | Caught by the framework |
| `superseded` | Check 5: Done story whose hashed ArtifactEvidence names `05-lineage/box4_4_brief_v1_11_0.txt` (gone; its newer version is present), with the old blob's hash | nothing | bare lines only | Accepted by design: the "replaced by a newer version" exemption with the hash in git history (fifth review, P2). See O3. |
| `dualreview` | Check 5: one record typed ArtifactEvidence (wrong hash) and ReviewEvidence (a reference that resolves) | nothing | `Review evidence must name who judged.` | Check 5's worst-line rule applies (probe D16_testartifact) |
| `fut_carry` | IPR_CARRY: score and planning event of the carried story dated 2099-01-01 | nothing | bare lines only (method, task, package) | **Gets through.** See O2. |
| `fut_review` | IPR_NOREVIEW: the review closing a Done box is dated 2099-01-01 | nothing | bare lines only | **Gets through.** See O2. |
| `movedflag` | IPR_MOVED: a story planned into Q13A whose membership moved to Q13B, flagged by Q13Rv, re-scored and re-planned | nothing (control `moved_ctl`, not flagged: `('Q13Rv','IPR_MOVED','Q13M1')`) | n/a | Accepted. No fault stands, since the story is carried over, but the wording says "member" (O4). |
| `ontrec`, `ontrec2` | IPW_FORM's facts-only rule | nothing | nothing | Accepted (B1) |

## 1. The release check on a clean clone of HEAD

`cd /tmp/rv13_1FOf/clean && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest` (8 IPage-v* tags copied in)
- 4 min 21 s, exit 0; **83 PASS lines, no FAIL line**; `RELEASE CHECK: PASS`.
- Among them:
  - `PASS the register conforms to the framework's shapes -- results : 0 Violation`
  - `PASS every recorded verification … -- 3571 verified, 52 report(s) …, 26 recorded deletion(s), 190 fact(s) of earlier runs moved on since, 5 evidence file(s) replaced by a newer version`
  - `PASS the register holds under IPage's own shapes`
  - `PASS IPage's rule IPW_FORM refuses the planted probe D17_importaxiom` and `… D17_headeronnode`
- Afterwards `git status`: ` M MANIFEST_SHA256.txt` (O1).

## 2. My own faults (full release check, at most two at once)

| Story | Clone | Fault | Result |
|---|---|---|---|
| D16_2 | L16 (live register) | base, D1, N1 and the changed `README.md` above. Also `.backlog-guard.json` repointed to `5_5_49` | Exit 1. `FAIL the register conforms … 96 Violation`; `FAIL every recorded verification … UNVERIF. Q13ECF: hash mismatch …`; `FAIL the register holds under IPage's own shapes … IPD_EVIDENCE`; `RELEASE CHECK: FAIL`. No line names the guard (O5). |
| D17_2 | L17 (live register) | base, D2, N2 and Q13G above | Exit 1. `FAIL the register conforms … 79 Violation`; `FAIL the register holds under IPage's own shapes … IPR_CARRY …`; `RELEASE CHECK: FAIL` |
| D10_3 | D10 | `packages/backlog-roadmap-framework-v5_5_52` deleted (the verification's own fault, rerun) | Exit 1. Only `FAIL the framework's concurrency rule accepts the planted governed pair` |
| D10_3 | D10b (my own) | A partial take-up: in the 5.5.52 copy, shapes 1.239.0 replaced by 5.5.49's 1.238.0 | Exit 1. Only `FAIL the framework's concurrency rule accepts the planted governed pair` (82 PASS) |

## 3. False claims in the nine artifacts and in checks 11 and 12

**Checked and true**
- **The vendored copy equals the published release.** It equals `5adf478` (the published "v5.5.52"): `diff -rq -x __pycache__` of 01–03 is empty, and VERSION reads 5.5.52. The published repository is now at 5.5.53 (df4facb).
- **D10_3 analysis:**
  - versions shapes 1.238→1.239, vocabulary 1.186→1.187, reference register 1.237→1.240;
  - exactly four probes and two tools changed between 5.5.49 and 5.5.52 (story step 1.4.0, urgency 1.5.0);
  - the guard (work guard 1.6.0, its Claude hook 1.1.0) is the same version in both.
- **D10_3 design:** the guard, both hooks, the CI workflow and `.claude/settings.json` name 5_5_52 only, and the probe adopts RS_ConcurrentLineages on both lineages.
- **D10_3 and D16_2 verifications:** their numbered sections are dated by commit. D16's "Result" now carries its date (the twelfth review's O4).
- **D17_2 verification §28** ("83 PASS lines, no FAIL") is what I get.
- **Check descriptions:** check 11's description matches the code. In check 12, the counts 755 / 841 / 86 are consistent (58 + 15 + 13).
- **D16_2 analysis, "any local axiom, imported files included":** true (imp2, imp3).
- **D17_2 analysis, its O5 paragraph:** true (`norole`, `ungoverned`, and the twelfth review's plants).

**False today**
1. **Release check, check 12 description, "After the eleventh review"** (lines 89–92): "beside labels, comments and see-also, only its one ontology header carries its version and an import … probe_D17_headeronnode, header properties on a record, refused".
   - Any node typed `owl:Ontology` may carry them, a box record included (`ontrec`).
   - The register may hold a second header with another version (`ontrec2`).
2. **D17_2 design, "After the eleventh review"**: "with version properties and one import, of the framework's vocabulary only, on its one ontology header". This is false for the same reason (`ontrec2`).
3. The rule's own message (`ipo:FormNoExtensionShape`, "its one ontology header carries its version …") makes the same claim. It is not one of the nine artifacts, but it shares the cause.

## 4. What the framework already refuses (shapes 1.239.0)
- **D16, rows 1–3: true.**
  - My `storybox` plant draws "L2: a Done item must carry at least one Evidence artifact".
  - Every bare story draws "L2: no Definition of Done governs this item".
  - Check 12 passes D16_unattested on the L3 words.
- **D16, row 4: true.** In `backlog_evidence_bridge_v1_1_0.py`, `check_artifact` compares a hash only when one is recorded, and `check_test` and `check_review` never read one. My N1 plant shows a ReleaseEvidence verified by any matching file in the workspace.
- **D16, box paragraph: true.** My `cancelbox` and `suspendbox` plants draw ContainerShape's "asserted state disagrees" line.
- **D17, rows 1–2: true.**
  - IterationNotCleanedShape (line 5309) selects `closesIteration` and members typed `backlog:Story`.
  - SprintReviewCeremonyShape (line 5273) has four L1 messages: one iteration, a time, the plan reviewed, and a decision.
- **D17, row 3: true.** No framework line names a Done box for lacking a review (Q13G draws only bare-record lines).
- **D17, row 4: true.** The carry-over message at line 2972 is a Warning.
- **D10: true.** The validator of 5.5.49 (or shapes 1.238.0 in the 5.5.52 copy) refuses the governed pair; 5.5.52 accepts it (item 2).

## 5. The criteria, from my own runs
- **Validator, whole register:** `results : 0 Violation, 275 Warning, 0 Info`, `VERDICT : CONFORMANT`, exit 0.
- **`--validate-lineage Lineage04`** (register + archive 1.3.0): `counts : 0 Violation, 217 Warning`, `holds clean under CURRENT, live shapes`, exit 0.
- **Order check 1.25.0:** `VERDICT : PASS`, exit 0. Box 4's stories are disclosed as `PLANNED_LATE … 7f284bc < … 6baf2fc`.
- **AC4_D10_3: holds.**
  - The guard, hooks, CI and release check read 5.5.52.
  - The register and archive are conformant.
  - Check 11 PASSes and fails on both D10 faults.
  - X_Rules reads 0 on the Done copy.
- **AC4_D16_2: holds.**
  - Every D16 fault I planted is refused: by the framework where it has a rule, by IPD_EVIDENCE or check 5 otherwise.
  - The live register passes, and X_Done reads 0 on the Done copy.
- **AC4_D17_2: holds.**
  - Every D17 fault I planted is refused. The only exception is a review dated in the future (O2), which no rule reads as a time fault.
  - The live register passes, and X_Review reads 0 on the Done copy.
- **DoD4**, its stored ASK queries (`scripts/dod.py`):
  - **On the register:** DoD4_1–7 are all false, so they hold.
  - **On the Done copy** (2ee8fd84…): DoD4_3–7 hold. DoD4_1 (evidence) and DoD4_2 (verifier) answer true. The close still owes both.
  - **DoD4_8 and DoD4_9:** DoD4_8 holds (0 Violation). DoD4_9 holds on HEAD (item 1).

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
- **B1** (false claims 3.1 and 3.2; the class behind the twelfth review's A2)
  - **What is wrong:** the facts-only sentences say that only the register's one ontology header carries version properties and an import, and that header properties on a record are refused. IPW_FORM exempts every node typed `owl:Ontology`, and nothing holds the register to one header. A box typed `owl:Ontology` may carry `owl:versionInfo`, `owl:versionIRI` and `owl:imports <http://example.org/backlog>`. A second header with another version is accepted by IPage's shapes and by the framework's validator.
  - **What it does not do:** none of these properties gives a framework term any meaning, so no lineage fault gets through by it.
  - **Evidence:** plants `ontrec` and `ontrec2` (IPage no IPW_FORM line; `fw.sh ontrec2` exit 0); control `ontrec_ctl` gives `('Q13A','IPW_FORM')`.
  - **Possible remedy:** IPW_FORM allows exactly one `owl:Ontology` node, typed with nothing else, or the sentences say "a node typed owl:Ontology". Add a probe either way.

## Observations
- **O1.** The committed `MANIFEST_SHA256.txt` is stale. After `--write-manifest` at HEAD it is modified, and check 7 passes only because the gate writes it first.
- **O2.** Times in the future are accepted.
  - A carried story's score and planning event dated 2099 satisfy IPR_CARRY (`fut_carry`).
  - A review dated 2099 satisfies IPR_NOREVIEW (`fut_review`).
  - The framework draws no time line for either.
  - Such a record claims an event that has not happened. A gate could refuse any time later than the run. A present-dated fabrication would get through equally, so this is not a gap the rules can close alone.
- **O3.** Check 5's "replaced by a newer version" exemption covers an item's evidence when the named file is gone and its recorded hash is in git history (`superseded`). This works as designed (fifth review, P2), but it means the gate proves only what the file was, not that the item's current file is unchanged. The D16_2 analysis states the rule; it could say that consequence.
- **O4.** IPR_MOVED's message and the D17_2 analysis say a story still planned into a closing box must be "a member flagged for carry-over". The query requires only the flag, not membership (`movedflag` accepted). No fault stands, since flagged work is then held by IPR_CARRY, but the wording claims more than the rule checks.
- **O5.** The gate does not check that the guard, hooks and CI read 5.5.52. With `.backlog-guard.json` repointed to 5_5_49 (clone L16), no line names it. AC4_D10_3 holds today, which I confirmed by hand (item 3). The twelfth review's O3 still applies.

## Verdict

**NOT CLOSEABLE.** Under IP-R13 every story's criterion holds (AC4_D10_3, AC4_D16_2, AC4_D17_2), but the false claims of B1 stand: the check 12 description and the D17_2 design.

Finished 2026-12-02T20:28:27Z

## Re-check at 49d809f

**Started:** 2026-12-02T20:36:31Z. **Reviewer:** the same, Claude Opus 5.5 (claude-opus-5-5). **Scope:** only the repair of B1, O3 and O4 in `git diff deb24df..49d809f`. **Scratch:** `/tmp/rv13_1FOf`. My script `ip.py` now reads IPage's shapes from the clean clone of 49d809f.

**1. Is B1 repaired as a class?** Yes. I ran IPage's shapes on the live register (49d809f) + `base.ttl` + each plant:

| Plant | Result |
|---|---|
| live register alone | `conforms True []` |
| `ontrec` (box Q13A also typed owl:Ontology, carrying the version and an import) | `('Q13A','IPW_FORM')` and the real header `IPW_FORM` |
| `ontrec2` (a second header with version 0.1.0) | `('Q13Hdr2','IPW_FORM')` and the real header `IPW_FORM` |
| `oh_only` (a node typed only owl:Ontology, with a state and a lineage) | `('Q13S9','IPW_FORM')` (and `IPD_EVIDENCE`) |
| `oh_bnode` (a blank-node header importing the vocabulary) | the blank node `IPW_FORM` |
| `oh_headerextra` (the real header also typed prov:Entity) | the real header `IPW_FORM` |
| probe `probe_D17_secondheader` alone | `('Box1','IPW_FORM')` and its header `IPW_FORM` |

The shape `ipo:FormOneHeaderShape` refuses every node typed owl:Ontology when another one exists or when it has any other type. The plant that got through at deb24df now fails.

**2. Are the sentences the repair touched true?** All true today:
- **The IPR_MOVED message and the D17_2 analysis row** ("flagged by this review / by the closing review for carry-over (IPR_CARRY then holds it)") match the query, which reads `$this backlog:flagsForCarryOver ?value`.
- **The D16_2 analysis sentence on a replaced file** ("the gate proves what the named file was, not that the newer file is unchanged") matches `in_history` in check 5.
- **The D17_2 design and check 12's description** ("the only node typed owl:Ontology and typed nothing else") match the shape. The shape's target is limited to graphs that hold a `backlog:Lineage`.
- **D17_2 verification §30** ("84 PASS lines, no FAIL"; "the page ontology … is not held to it") is true.
  - My run gives 84 PASS.
  - `01-ontologies/*.ttl` holds no `backlog:Lineage`, and its T-box and A-box carry one owl:Ontology header each.
  - `PASS the ontology conforms to its shapes`.

**3. Release check on a clean clone of 49d809f** (`/tmp/rv13_1FOf/clean2`, 8 IPage-v* tags copied in):
- Command: `ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest`.
- 3 min 45 s, exit 0; **84 PASS lines, no FAIL**; `RELEASE CHECK: PASS`.
- Among them: `PASS IPage's rule IPW_FORM refuses the planted probe D17_secondheader` and `PASS the register holds under IPage's own shapes`. Check 5's counts are unchanged (3571 / 52 / 26 / 190 / 5).
- Afterwards `git status` shows ` M MANIFEST_SHA256.txt`, as in O1.

**New observation**
- **O6.** The shape's label says "exactly one ontology header", but it refuses only a second header or an extra type, never a missing one.
  - Evidence: on a copy of the register with its header removed, IPage's shapes give `conforms True []`.
  - No sentence in the nine artifacts or in check 12's description claims that a header must exist ("its one ontology header … the only such node"), so this is not a false claim of the artifacts. A `sh:minCount`-style check, or a label that reads "at most one", would make the label exact.

**Verdict after the re-check:** B1 is repaired, and so are O3 and O4. Every story's criterion holds (unchanged since my review), and no false claim stands in the artifacts I judged.

**CLOSEABLE.**

Finished 2026-12-02T20:42:46Z
