# Box 4 of Lineage 4: twelfth independent review

**Started:** 2026-12-02T19:31:15Z.
**Reviewer:** Claude Opus 5.5 (claude-opus-5-5). I am a separate agent. I built nothing in this box and wrote none of the eleven earlier reviews.

**What I reviewed**
- HEAD 8658e5b on branch lineage4-work. The working tree was clean at the start and is clean at the end, apart from this file.
- Register 0.76.0 (sha256 f93c625a…, unchanged since the eleventh review), archive 1.3.0, IPage shapes 1.5.0, release check 1.7.0.
- Vendored framework 5.5.52: validator 1.22.0, shapes 1.239.0, vocabulary 1.187.0.

**Scratch:** `/tmp/rv12_152708930`, a new directory.
- `scripts/ip.sh PLANT…` runs IPage's shapes alone (as check 10 does) on the live register + `plants/base.ttl` + the plants.
- `scripts/fw.sh NAME PLANT…` runs the framework's validator on the same merge (`comb/NAME.out`).
- My plants use the names Q12…. `base` holds a Done box Q12A of Lineage 5 (base plan, package), a Done story with hashed evidence, a typed review Q12Rv closing Q12A, and a later Proposed box Q12B.
- Control `empty` (base alone): IPage `conforms True []`; framework 34 Violations, all bare-record lines on the planted records.

## 0. Are the earlier defects repaired? Can the rules be defeated?

**Earlier defects.** D1–D5, N1–N4, M1, M2 (and its O4), K1, K2, P1, P2, Q1–Q3, U1, U3, U5, V1, V2, W1–W3 (and its O1), X1, X2 (and its O1, O2), Y1, Y2 (and its O1, O2): every probe for them PASSes on HEAD (item 1: 60 probe lines, no FAIL).

**The eleventh review**
- **Z1, the planted cases: repaired.** `PASS IPage's rule IPW_FORM refuses the planted probe D17_localinverse`, `… D17_sameas`. My own variant `inv` (`pcl:Q12in owl:inverseOf backlog:hasMember`, an In-Progress story linked by it) gives `('Q12in','IPW_FORM')`.
- **Z1, the class of fault: not removed** (A1 below). `ipo:FormNoExtensionShape` exempts `owl:imports` (and `rdfs:isDefinedBy`, `owl:versionInfo`, `owl:versionIRI`, `owl:priorVersion`) on any node, so the same local inverse placed in a file the register imports is accepted.
- **Z2: repaired.** The D17_2 analysis now says IPR_MOVED exempts only Done ("cancelled work included"); the D16_2 design and analysis now say "at first one rule … after the box's reviews also IPW_FORM"; the D17_2 analysis says IPW_FORM binds the whole register.
- **Its O1 (stale comments): repaired** (IPR_LEFT header names the Owner; FormDirectionShape comment says four pairs). **Its O2:** `ipo:FormStateShape` now pins one state on anything with a state.

**The brief's cases, planted in the live register of a copy (clone f_live), my own variants**

`ip.sh live.ttl` → `conforms False [('Q12D1','IPD_EVIDENCE'), ('Q12G','IPR_NOREVIEW'), ('Q12N1','IPD_EVIDENCE'), ('Q12Rv','IPR_CARRY','Q12C2'), ('Q12Rv','IPR_CARRY','Q12C3'), ('Q12RvF','IPR_MOVED','Q12C3')]`. Control `livectl` (carried work re-planned into Q12B, Q12G reviewed, no D1/N1 records) → `conforms True []`.

| Case | My plant | Result |
|---|---|---|
| D1 | Done **defect** Q12D1, only evidence a ReviewEvidence naming `.gitignore#top`, no hash | Refused, IPD_EVIDENCE |
| N1 | Done story Q12N1: a ReleaseEvidence whose package hash is the hash of `.gitignore`, and a TestEvidence on VERSION.txt | Refused, IPD_EVIDENCE; check 5 also `UNVERIF. Q12EN1: no file under the workspace matches the recorded package hash` |
| Changed file | Q12CF with hashed ArtifactEvidence on `.gitignore`; `.gitignore` then changed | Check 5: `UNVERIF. Q12ECF: hash mismatch: recorded 862263fa1f46c20f, actual 2a52bd212f12891b` |
| D2 | Q12C2 flagged, re-scored, re-planned after the review only into Q12E, a running box started before Q12A | Refused, IPR_CARRY |
| N2 | Q12C3 flagged, re-scored, re-planned only into Q12F, a later box already Done and closed by its review | Refused, IPR_CARRY (and IPR_MOVED on Q12F's review) |
| own | Q12G, a Done box of Lineage 5 that no review closes | Refused, IPR_NOREVIEW |

Release check on f_live: exit 1; `FAIL the register conforms to the framework's shapes -- results : 143 Violation`; `FAIL every recorded verification … -- UNVERIF. Q12EN1 …; UNVERIF. Q12ECF: hash mismatch …`; `FAIL the register holds under IPage's own shapes`; `RELEASE CHECK: FAIL`.

**Ways to defeat the rules, planted** (IPage column: IPage's shapes; framework column: lines beyond `empty`, other than the planted record's own bare-record lines)

| # | Rule attacked | Plant | IPage | Framework | Result |
|---|---|---|---|---|---|
| **imp** | IPR_LEFT, IPW_FORM | Register header gains `owl:imports <file:…/q12_axioms.ttl>`; that file says `pcl:Q12holds owl:inverseOf backlog:memberOfContainer`; register says `pcl:Q12A pcl:Q12holds pcl:Q12H1`, Q12H1 an In-Progress story of Lineage 5, not flagged | `conforms True []` | none | **Gets through (A1)** |
| hdr | IPW_FORM | `pcl:Q12A rdfs:isDefinedBy …; owl:versionInfo "x"; owl:imports <…>` on a box, not the header | `conforms True []` | n/a | Accepted; harmless in itself, but makes the "facts only" sentences false (A2) |
| nolinbox | IPR_CARRY, IPR_NOREVIEW, IPR_LEFT | A Done box with no `belongsToLineage`, closed by a review that flags a story never re-planned (control with the lineage: `IPR_CARRY`) | `conforms True []` | `Q12C L2: this work item or container belongs to no lineage …` | Caught by the framework |
| nolinitem | IPD_EVIDENCE | A Done task of box Q12A with no `belongsToLineage`, unhashed evidence (control: `IPD_EVIDENCE`) | `conforms True []` | `Q12T1 L2: … belongs to no lineage …` | Caught by the framework |
| notime | IPR_MOVED | A planning event into Q12A with no `plannedAt`; the story is no member, In Progress, not flagged (control with a time: `IPR_MOVED`) | `conforms True []` | `Q12Pe4 L1: a planning event must record when it happened.` | Caught by the framework |
| tz | IPR_MOVED | The same with a time-zone-less `plannedAt` | `('Q12Rv','IPR_MOVED','Q12H2')` | n/a | Refused |

Clone **f_imp** (base + imp in the live register, the axiom file in `05-lineage/`): exit 1 with one FAIL line only, `FAIL the register conforms to the framework's shapes -- results : 47 Violation` (the 34 control lines + 13 bare-record lines of Q12H1; none names Q12A or Q12Rv). `PASS every recorded verification …`, `PASS the register holds under IPage's own shapes`, 80 PASS lines.

**Does IPW_FORM remove the class of fault?** Several values on a record the rules read: yes (FormStateShape closes the last one, a work item's state). Wrong type: yes. Two boxes on one review: yes. An axiom in the register: yes. An axiom brought in through `owl:imports`: **no** (A1).

## 1. The release check on a clean clone of HEAD

`cd /tmp/rv12_152708930/clean && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest` (8 IPage-v* tags copied in)
- 4 min 13 s, exit 0; **81 PASS lines, no FAIL line**; `RELEASE CHECK: PASS`.
- Among them: `PASS the register conforms to the framework's shapes -- results : 0 Violation`; `PASS every recorded verification … -- 3571 verified, 52 report(s) …, 26 recorded deletion(s), 190 fact(s) of earlier runs moved on since, 5 evidence file(s) replaced by a newer version`; `PASS the register holds under IPage's own shapes`; `PASS IPage's rule IPW_FORM refuses the planted probe D17_localinverse`, `… D17_sameas`.
- Afterwards `git status`: ` M MANIFEST_SHA256.txt` (O1).

## 2. My own faults (full release check, at most two at once)

| Story | Clone | Fault | Result |
|---|---|---|---|
| D10_3 | f_d10 (live register) | `pcl:Lineage04 backlog:governsLineage pcl:Lineage05, pcl:Lineage06` removed | `FAIL the register conforms to the framework's shapes -- results : 1 Violation` (`Lineage05 GOV_NOGOVERNOR: this production lineage names no governing lineage`); `RELEASE CHECK: FAIL`. Caught. |
| D16_2 | f_live (live register) | Unhashed defect, package-hash-only story, changed `.gitignore` behind hashed evidence | Checks 4, 5, 10 FAIL. Caught. |
| D17_2 | f_live (live register) | Closed box with no review; carry-over into an earlier running box and into a later closed box | Check 10 FAIL (IPR_NOREVIEW, IPR_CARRY, IPR_MOVED). Caught. |
| D17_2 | f_imp (live register) | Membership by an imported local inverse, story left In Progress and not flagged | Checks 5 and 10 PASS; check 4 fails only on bare-record lines. **Not caught (A1).** |

## 3. False claims in the nine artifacts and in checks 11 and 12

**Checked and true**
- The vendored copy equals the published `5adf478` ("v5.5.52 public distribution"): `diff -rq -x __pycache__` of 01–03 is empty; VERSION reads 5.5.52.
- `.backlog-guard.json`, both hooks, the CI workflow and `.claude/settings.json` name only `backlog-roadmap-framework-v5_5_52`.
- IPage shapes 1.4.0 is in `02-shacl-safeguards/archive`.
- The framework's words the analyses quote are in shapes 1.239.0 (lines 257, 572, 1224, 1246, 2972 Advisory, 5309).
- Check 5's counts (3571/52/26/190/5) and D17 verification §26 ("81 PASS lines, no FAIL") are what I get. §27 replayed: with `ipo:FormNoExtensionShape` removed, the probes substory, localinverse and sameas no longer carry `IPW_FORM:`.
- The Z2 corrections (item 0) are true.

**False today**
1. **D17_2 design, "After the eleventh review"** (present effect): "no RDFS or OWL statement beyond labels, comments, see-also and the ontology header, so no local inverse, sameAs, property chain, subclass or domain can make a framework term mean more than the rules read without inference".
   - A local inverse imported through the header's `owl:imports` does (imp).
   - `rdfs:isDefinedBy`, `owl:versionInfo`, `owl:versionIRI`, `owl:priorVersion` and `owl:imports` are accepted on any node, not only the header (hdr).
2. **D16_2 analysis, box paragraph**: "membership read through memberOfContainer, the only direction IPW_FORM allows". IPW_FORM allows membership through a local property whose inverse axiom is imported (imp).
3. **Release check, check 12 description, "After the eleventh review"**: "no RDFS or OWL axiom beyond labels, comments and its ontology header". The shape also accepts `rdfs:seeAlso`, `rdfs:isDefinedBy` and the header properties on any node (hdr). That part is a wording fault rather than a gap: none of these properties is an axiom with meaning for the rules.

## 4. What the framework already refuses (shapes 1.239.0)
- **D16, rows 1–4: true.** The validator prints the quoted L2/L3 words on the probes (item 1). The bridge leaves unhashed artifact evidence verified by path. It compares a hash only on ArtifactEvidence and a package hash against the workspace (`Q12EN1` line).
- **D16, box paragraph, framework part: true** (ContainerShape L1, R1a). Its IPW_FORM part is false (3.2).
- **D17, rows 1–4: true.** IterationNotCleanedShape reads `memberOfContainer` of exact Story. SprintReviewCeremonyShape has its L1 lines (my Q12RvF draws two). No framework rule refuses a closed box with no review. The carry-over message is Advisory (line 2972).
- **New cases I checked:** a box or item with no lineage is refused by the framework's `L2: … belongs to no lineage`, and a planning event with no time by its `L1: a planning event must record when it happened`. So IPage's rules may rely on those records.
- **D10: true.** Removing the governing link makes the framework refuse Lineage 5 (GOV_NOGOVERNOR). The eleventh review showed that 1.238.0 refuses the probe pair.

## 5. The criteria, from my own runs
- Validator, register: `results : 0 Violation, 275 Warning, 0 Info`, `VERDICT : CONFORMANT`, exit 0.
- `--validate-lineage Lineage04` (register + archive 1.3.0): `counts : 0 Violation, 217 Warning`, `holds clean under CURRENT, live shapes`, exit 0.
- Order check 1.25.0: `VERDICT : PASS`, exit 0. Box 4's stories are disclosed `PLANNED_LATE … 7f284bc < … 6baf2fc`.
- **AC4_D10_3: holds** (items 1–3; X_Rules 0 on the Done copy).
- **AC4_D16_2: holds** (every D16 fault I planted is refused; register passes; X_Done 0 on the Done copy).
- **AC4_D17_2: does not hold in full.** A review leaves a member story neither Done nor flagged, and the gate passes, when membership comes from an imported local inverse (A1, f_imp). Every other case I planted is refused.
- **DoD4**, its stored ASK queries:
  - On the register: DoD4_1–7 all false, so they hold.
  - On the Done copy (ad0b308a…): DoD4_3–7 hold. DoD4_1 (evidence) and DoD4_2 (verifier) answer true, which the close still owes.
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
- **A1** (against AC4_D17_2; makes 3.1 and 3.2 false)
  - What is wrong: the Z1 fault still gets through when the axiom sits in a file the register imports. IPW_FORM accepts any `owl:imports` and does not restrict its target. A story made a member of a closed governed box through a local property, whose `owl:inverseOf backlog:memberOfContainer` is in an imported file, is left In Progress and not flagged, and nothing refuses it.
  - Evidence: plant `imp` (IPage `conforms True []`, framework only bare-record lines); clone f_imp, where checks 5 and 10 PASS and check 4 fails only on the planted story's bare-record lines.
  - Possible remedy: IPW_FORM allows `owl:imports` only on the ontology header, and only of the framework's vocabulary IRI, plus a probe.
- **A2** (false claims 3.1–3.3): the "facts only" sentences say no RDFS/OWL statement is allowed beyond labels, comments (see-also) and the header. The shape also accepts `rdfs:isDefinedBy` and the header properties (`owl:imports` among them) on any node (`hdr`).

## Observations
- **O1.** The committed `MANIFEST_SHA256.txt` is stale: modified after `--write-manifest` at HEAD; check 7 passes only because the gate writes it first.
- **O2.** The published framework has moved on: `VERSION` 5.5.53 at df4facb, a changelog entry for 5.5.54. AC4_D10_3 names 5.5.52, which is still the vendored copy and equals 5adf478.
- **O3.** Checks 5 and 10 read only the live register. The gate does not itself confirm that the guard, hooks and CI read 5.5.52; I confirmed it by hand (item 3).
- **O4.** The D16_2 verification's first "Result" ("One IPage rule, IPD_EVIDENCE, covers the part the framework does not check") is true of the commit-dated runs it follows, but reads like a present claim; the design and analysis were corrected for the same sentence (Z2). A dated tag on it would remove the doubt.
- **O5.** IPage's lineage rules rely on the framework for a box or item with no lineage and for a planning event with no time (item 4). That holds today, but the analyses do not say so.

## Verdict

**NOT CLOSEABLE.** Under IP-R13: AC4_D17_2 does not hold in full (A1), and the false claims of A1 and A2 stand. AC4_D10_3 and AC4_D16_2 hold.

Finished 2026-12-02T19:53:35Z
