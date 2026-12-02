# Box 4 of Lineage 4: eleventh independent review

**Started:** 2026-12-02T18:59:58Z.
**Reviewer:** Claude Opus 5.5 (claude-opus-5-5). I am a separate agent. I built nothing in this box and wrote none of the ten earlier reviews.

**What I reviewed**
- HEAD 283d0f9 on branch lineage4-work. The working tree was clean at the start and is clean at the end, apart from this file.
- Register 0.76.0 (sha256 f93c625a…), archive 1.3.0, IPage shapes 1.5.0, release check 1.7.0.
- The vendored framework 5.5.52: validator 1.22.0, shapes 1.239.0, vocabulary 1.187.0.

**Scratch:** `/tmp/rv11_AqYExP`, a new directory.
- `scripts/ip.sh PLANT…` runs IPage's shapes alone (as check 10 does) on the live register + `plants/base.ttl` + the plants.
- `scripts/fw.sh NAME PLANT…` runs the framework's validator on the same merge, writing `comb/NAME.out`.
- My plants use the names Z11…. `base` holds:
  - a Done box Z11A of Lineage 5, with a base plan and a package;
  - a Done story with hashed evidence;
  - a typed review Z11Rv that closes Z11A;
  - a later Proposed box Z11B.
- Under IPage's shapes, `base` alone gives `conforms True []`. Under the framework it gives 34 Violations, all on records left incomplete on purpose ("bare-record" lines). This control is called `empty`.

## 0. Are the earlier defects repaired? Can the rules be defeated?

**The brief's cases, planted in the live register of a copy.** These are my own variants: a Task, a Spike, ReviewEvidence, and LICENSE. The plant is `brief`, run in clone `f_brief`, where LICENSE is also changed after its hash was recorded.

`ip.sh brief.ttl` gives `conforms False [('Z11D1','IPD_EVIDENCE'), ('Z11N1','IPD_EVIDENCE'), ('Z11Rv','IPR_CARRY','Z11C2'), ('Z11Rv','IPR_CARRY','Z11C3'), ('Z11RvF','IPR_MOVED','Z11C3')]`. The control `briefctl` (the same carried stories re-planned into Z11B, without D1 and N1) gives `conforms True []`.

| Case | My plant | Result |
|---|---|---|
| D1 | A Done **task** Z11D1 whose only evidence is ArtifactEvidence on README.md with no hash | Refused by IPD_EVIDENCE |
| N1 | A Done **spike** Z11N1. Its only hash is a package hash on ReleaseEvidence, and its ReviewEvidence names `README.md#top`. | Refused by IPD_EVIDENCE |
| Changed file | Z11CF has hashed ArtifactEvidence on LICENSE, and LICENSE is then changed | Check 5: `UNVERIF. Z11ECF: hash mismatch: recorded c71d239df91726fc, actual f1b3aca9017ba6ab` |
| D2 | Z11C2 is flagged and re-scored, then re-planned after the review only into Z11E, an earlier box (started before Z11A) still In Progress | Refused by IPR_CARRY |
| N2 | Z11C3 is flagged and re-scored, then re-planned only into Z11F, a later box already Done and closed by its own review | Refused by IPR_CARRY, and also by IPR_MOVED on Z11F's review |

The release check on f_brief exits 1 with these FAIL lines:
- check 4: `results : 138 Violation`;
- check 5: the hash mismatch above, and the package hash that is now unmatched;
- check 10: `the register holds under IPage's own shapes` (IPD_EVIDENCE, IPR_CARRY, IPR_MOVED);
- `RELEASE CHECK: FAIL`.

**Earlier defects**
- D1–D5, N1–N4, M1, M2 (and M's O4), K1, K2, P1, P2, Q1–Q3, U1, U3, U5, V1, V2, W1–W3 (and W's O1), and X1, X2 (and X's O1, O2): every probe for them PASSes in my run of HEAD (item 1).
- The tenth review:
  - **Y1, the hasMember case: repaired.** `PASS IPage's rule IPW_FORM refuses the planted probe D17_hasmember`. My plant `y1` (`pcl:Z11A backlog:hasMember pcl:Z11H1`) gives `('Z11A','IPW_FORM')`.
  - **Y1, the class of fault: not removed** (Z1 below).
  - **Y2: repaired.** The D17_2 design's opening now reads "At first there were two …; after the box's reviews there are five".
  - **Its O1: repaired.** `PASS … IPR_MOVED refuses the planted probe D17_cancelledaway`. My `o1` (a story planned into Z11A before the review, then Cancelled, and a member of no box) gives `('Z11Rv','IPR_MOVED','Z11H1')`.
  - **Its O2: repaired.** `PASS … IPR_LEFT refuses the planted probe D17_outscope_notowner`. My `o2` (an out-scoping `decidedBy pcl:Exec_Builder4`) gives `('Z11Rv','IPR_LEFT','Z11H1')`.

**Ways to defeat the rules, planted.** The IPage column is IPage's shapes. The framework column lists the lines beyond `empty`, leaving out the planted item's own bare-record lines.

| # | Rule attacked | Plant | IPage | Framework | Result |
|---|---|---|---|---|---|
| **a1** | IPR_LEFT, IPW_FORM | `pcl:holdsWork owl:inverseOf backlog:memberOfContainer . pcl:Z11A pcl:holdsWork pcl:Z11H1 .` with Z11H1 an In-Progress story of Lineage 5 that is not flagged | `conforms True []` | **none** | **Gets through (Z1)**. The control `a1ctl` (the same story with `memberOfContainer`) gives `('Z11Rv','IPR_LEFT','Z11H1')`, plus the framework lines `Z11A L1: a container's asserted state disagrees …` and `Z11Rv L1: this review closed its iteration, but …`. |
| **a2** | IPR_LEFT, IPW_FORM | `pcl:inBox owl:inverseOf backlog:hasMember . pcl:Z11H1 pcl:inBox pcl:Z11A .` (the inverse of the inverse) | `conforms True []` | **none** | **Gets through (Z1)** |
| b | IPR_LEFT | `pcl:Z11A2 a backlog:Iteration ; owl:sameAs pcl:Z11A`, typed, with a base plan and a package. The In-Progress Z11H2 is a member of Z11A2. | `conforms True []` | only bare-record lines | Gets through. This is the same root as Z1 (an OWL axiom no rule reads). |
| c | IPR_CARRY | A flagged story, re-scored and re-planned into Z11B, then re-planned back into the closed Z11A an hour later | `conforms True []` | `Z11C4 L4: this story is planned into more than one iteration` (not in the control `cctl`) | Caught by the framework |
| e | IPR_LEFT | A member with two states, Done and In Progress | `conforms True []` | `Z11H3 L1: a work item must have exactly one lifecycle state …`, `Z11A L1: … asserted state disagrees …` | Caught by the framework |
| f | IPD_EVIDENCE / check 5 | The hash spelled differently (an empty string, an IRI, upper case), or a path spelled differently | n/a | n/a | Fails closed. The bridge compares `actual == str(digest)` exactly (bridge 1.1.0, line 114), and IPD_EVIDENCE compares paths as exact strings. Nothing gets through. |

**Clone f_a1** holds `base` and `a1` in the live register. Its release check exits 1 with one FAIL line only: `FAIL the register conforms to the framework's shapes -- results : 47 Violation`. These are the control's 34 bare-record lines plus the 13 bare-record lines of Z11H1; none names the review or the box. Among its lines:
- `PASS every recorded verification … 3572 verified …`
- `PASS the register holds under IPage's own shapes (its lineage rules)`

**Does IPW_FORM remove the class of fault?**
- Several values on one record: yes.
- Two boxes on one review: yes.
- Untyped nodes, subclasses, subproperties, equivalents, and the vocabulary's own inverse links: yes.
- Not removed: **a membership fact made by an OWL axiom the register declares itself.** `ipo:FormNoExtensionShape` reads only `rdfs:subClassOf`, `owl:equivalentClass`, `rdfs:subPropertyOf` and `owl:equivalentProperty`. `ipo:FormDirectionShape` reads only the three framework properties hasMember, partOf and blocks. Neither shape reads `owl:inverseOf` on a local property, or `owl:sameAs`. IPR_LEFT, IterationNotCleanedShape and R1a all read `memberOfContainer` alone, and no reasoner runs: `pyshacl.validate(dg, shacl_graph=sg, advanced=True)`, with no inference.

## 1. The release check on a clean clone of HEAD

`cd /tmp/rv11_AqYExP/clean && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest` (the 8 IPage-v* tags present)

- It ran for 4 min 9 s and exited 0.
- It printed **79 PASS lines and no FAIL line**, then `RELEASE CHECK: PASS`.
- Among the PASS lines:
  - `PASS the register conforms to the framework's shapes -- results : 0 Violation`
  - `PASS every recorded verification … -- 3571 verified, 52 report(s) …, 26 recorded deletion(s), 190 fact(s) of earlier runs moved on since, 5 evidence file(s) replaced by a newer version`
  - `PASS the register holds under IPage's own shapes (its lineage rules)`
  - `PASS the framework's concurrency rule accepts the planted governed pair`
  - `PASS IPage's rule IPW_FORM refuses the planted probe D17_hasmember`, `… IPR_MOVED refuses … D17_cancelledaway`, `… IPR_LEFT refuses … D17_outscope_notowner`
- After the run, `git status` shows ` M MANIFEST_SHA256.txt` (O3).

## 2. My own faults (full release check, at most two at once)

| Story | Clone | Fault | Result |
|---|---|---|---|
| D10_3 | f_d10 | A half take-up: in the 5.5.52 copy, shapes 1.239.0 replaced by 5.5.49's 1.238.0, with the validator kept | The only FAIL is `FAIL the framework's concurrency rule accepts the planted governed pair`; `RELEASE CHECK: FAIL`, exit 1. Caught. |
| D16_2 | f_brief (live register) | An unhashed task, a spike with only a package hash, a changed LICENSE behind hashed evidence | Checks 5 and 10 FAIL (item 0). Caught. |
| D17_2 | f_brief (live register) | Carry-over into an earlier running box, and into a later closed box | Check 10 FAIL (IPR_CARRY, IPR_MOVED). Caught. |
| D17_2 | f_a1 (live register) | A story joined to the closed box by a local inverse of memberOfContainer, left In Progress and not flagged | Checks 5 and 10 PASS. Check 4 fails only on bare-record lines. **Not caught (Z1).** |

## 3. False claims in the nine artifacts and in checks 11 and 12

**Checked and true**
- The vendored copy equals the published `5adf478` ("v5.5.52"): `diff -rq -x __pycache__` of 01–03 against `git archive 5adf478` is empty, and VERSION reads 5.5.52.
- The D10 analysis's list of what changed is true. Only finding-kind, lineage-scope, story-step and urgency changed in tooling, and the ontology versions are 1.237.0→1.240.0, 1.186.0→1.187.0 and 1.238.0→1.239.0.
- `.backlog-guard.json`, both hooks, the CI workflow and `.claude/settings.json` name 5_5_52, and every tool they name exists there.
- The counts are true: 841 properties; 185 FormDomain shapes over 755 of them.
- The run accounts in the three verification reports are dated to named commits. D17 §24's "79 PASS lines, no FAIL" is what I get. Check 5's counts (3571 / 52 / 26 / 190 / 5) are what I get.
- The dated sections of the D17_2 design and of check 12's description correct their earlier dated sections (Cancelled, typed out-scoping), so I do not count those earlier sections.

**False today**
1. **Z1's claims** (undated or present tense). Each is false for a membership written with a local inverse property (item 0, a1/a2):
   - D16_2 analysis, box paragraph: "membership read through memberOfContainer, the only direction IPW_FORM allows".
   - D17_2 analysis, row 1: "membership written as memberOfContainer, never its inverse hasMember (IPW_FORM …)".
   - Release check, description of check 12: "the register writes each framework link in the direction the framework's rules read".
2. **D17_2 analysis, row 1, on IPR_MOVED**: "a story still planned into the box when the review is held, **not Done or Cancelled**, is a member flagged for carry-over".
   - This row was edited after the tenth review, but this part was not.
   - Since 9db73e5, IPR_MOVED exempts only Done: `FILTER NOT EXISTS { ?value backlog:hasState backlog:Done }`. Cancelled work is refused (`probe_D17_cancelledaway`; my `o1`).
3. **D16_2 design, opening** (undated): "The gate runs the framework's rules and its evidence bridge on planted probes, and **one rule of IPage** for the part they do not check."
   - Story D16's gate now also refuses with IPW_FORM: `IPage's rule IPW_FORM refuses the planted probe D16_twopaths` and `… D16_blankevidence`.
   - This is the same kind of fault as Y2.
   - The D16_2 analysis's "**One IPage shape is needed, IPD_EVIDENCE.**" is false in the same way: its own row 4 relies on IPW_FORM.
4. **D17_2 analysis**: "**IPage's rules** bind only a box of a Delivery lineage that a governance lineage governs."
   - IPW_FORM, which the same analysis lists among the rules (rows 1 and 4), binds every record of the register. Its shapes say: "They hold on the whole register".

## 4. What the framework already refuses (shapes 1.239.0)

- **D16, rows 1–3: true.** The validator prints the quoted L2/L3 words on the probes (item 1).
- **D16, row 4: true.** The bridge's `check_artifact` returns "artifact exists (no hash recorded to compare)" without a hash. `check_test` returns "no --test-command given" and never reads a hash.
- **D16, box paragraph, framework part: true.** R1a (shapes line 7385) derives Done from `memberOfContainer` members that are Done or Cancelled, not out-scoped and not carried. The IPW_FORM part is false (3.1).
- **D17, row 1, framework part: true.** IterationNotCleanedShape reads `?story a backlog:Story ; backlog:memberOfContainer ?it` (line 5320). "Left for IPage" misses the local-inverse route (Z1).
- **D17, rows 2–4: true.**
  - SprintReviewCeremonyShape has its L1 lines; my reviews draw two of them.
  - No framework rule refuses a closed box with no review.
  - The carry-over message ("has already ended, and the story is not Done", line 2972) is Advisory.
- **D10: true.** With shapes 1.238.0 the governed pair is refused (f_d10); with 1.239.0 it is accepted.

## 5. The criteria, from my own runs

**The framework's tools**
- Validator on the register: `results : 0 Violation, 275 Warning, 0 Info`, `VERDICT : CONFORMANT`, exit 0.
- `--validate-lineage Lineage04` (register + archive 1.3.0): `counts : 0 Violation, 217 Warning`, `holds clean under CURRENT, live shapes`, exit 0.
- Order check: `VERDICT : PASS`, exit 0. The three stories are disclosed as `PLANNED_LATE … 7f284bc < … 6baf2fc`.

**The acceptance criteria**
- **AC4_D10_3: holds** (items 1, 2 and 3; X_Rules = 0 on the Done copy).
- **AC4_D16_2: holds.** Every fault I planted is refused, the register passes, and X_Done = 0 on the Done copy.
- **AC4_D17_2: does not hold in full.**
  - A review leaves a member story neither Done nor flagged for carry-over, and the gate passes (Z1, clone f_a1).
  - Every other case I planted is refused.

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

- **Z1** (against AC4_D17_2; makes the claims in 3.1 false)
  - What is wrong: a story is made a member of a closed box of a governed Delivery lineage through a property the register declares `owl:inverseOf backlog:memberOfContainer` (or `owl:inverseOf backlog:hasMember`). It is left In Progress at the review that closes the box, neither Done nor flagged. Nothing refuses it.
  - Why: the Y1 repair forbade the vocabulary's three inverse properties by name, not the axiom. IPW_FORM still lets the register declare `owl:inverseOf` (and `owl:sameAs`) on framework terms, and every rule reads `memberOfContainer` without inference.
  - Evidence:
    - `a1` and `a2` against `a1ctl`, under IPage's shapes and the framework's;
    - clone f_a1, where checks 5 and 10 PASS and check 4 shows only bare-record lines;
    - `b` (owl:sameAs) gets through the same way.
  - Possible remedy: IPW_FORM refuses any `owl:inverseOf`, `owl:sameAs` or `owl:propertyChainAxiom` whose subject or object is a framework term or a framework record, as FormNoExtensionShape does for subclasses. Add a probe.
- **Z2** (false claims, items 3.2–3.4):
  - the D17_2 analysis says IPR_MOVED exempts Cancelled work;
  - the D16_2 design says "one rule of IPage", and the D16_2 analysis says "One IPage shape is needed", both undated, while story D16's gate also refuses with IPW_FORM;
  - the D17_2 analysis says IPage's rules bind only governed boxes, while IPW_FORM binds the whole register.

## Observations

- **O1. Stale comments in IPage's shapes 1.5.0** (no rule reads them, and they are not among the nine artifacts):
  - the IPR_LEFT header still says "or a typed partial-scope declaration out-scopes it", while the rule now requires the Owner;
  - the FormDirectionShape comment says "The vocabulary declares three pairs of inverse properties". It declares four: safeguardedBy / safeguardsAgainst too. The register uses that pair 0 times, and no rule of the box reads it.
- **O2. Work-item state is pinned by the framework, not by IPW_FORM.** Check 12's description says the 58 properties with a union domain or none, "such as hasState", are targeted by property "where the rules read them". IPR_LEFT and IPR_MOVED read a work item's hasState, but only boxes are pinned by IPage. A two-state member (`e`) passes IPR_LEFT and is refused by the framework's L1. The words could say so.
- **O3. The committed manifest is stale.** After `--write-manifest` at HEAD, `MANIFEST_SHA256.txt` is modified. Check 7 passes only because the gate writes the manifest first.
- **O4. The published framework has moved on.** VERSION reads 5.5.53 at df4facb, with a changelog entry for 5.5.54, while AC4_D10_3 names 5.5.52.
- **O5. Earlier observations, still open:**
  - check 5 and check 10 read only the live register;
  - the gate does not itself confirm that the guard, the hooks and CI read 5.5.52. I confirmed it by hand: f_d10 shows that a half take-up is caught only through check 11.

## Verdict

**NOT CLOSEABLE.** Under IP-R13:

- AC4_D17_2 does not hold in full (Z1).
- The false claims of Z1 and Z2 stand.
- AC4_D10_3 and AC4_D16_2 hold.

Finished 2026-12-02T19:24:26Z
