# Box 4 of Lineage 4: tenth independent review

**Started:** 2026-12-02T18:29:47Z.
**Reviewer:** Claude Opus 5.5 (claude-opus-5-5). I am a separate agent. I built nothing in this box, and I wrote none of the nine earlier reviews.

**What I reviewed**
- HEAD cca2fee on branch lineage4-work. The working tree was clean at the start and is clean at the end, apart from this file.
- Register 0.76.0 (sha256 f93c625a…), archive 1.3.0, IPage shapes 1.5.0, release check 1.7.0.
- The vendored framework 5.5.52: validator 1.22.0, shapes 1.239.0, vocabulary 1.187.0.

**Scratch:** `/tmp/rv10_903314310`, a new directory.
- `scripts/mk.sh NAME` makes a fresh clone of HEAD with the 8 IPage-v* tags. `scripts/rc.sh NAME` runs item 1's command in it.
- `scripts/ip.sh PLANT…` runs IPage's shapes alone (as check 10 does) on the register + `plants/base.ttl` + the plants.
- `scripts/fw.sh NAME PLANT…` runs the framework's validator on the same merge. It writes `comb/NAME.out`.
- My plants use the names Z10…. `base`: a Done box Z10A of Lineage 5 with a base plan and a package, a Done story with hashed evidence, a typed review Z10Rv that closes Z10A, and a later box Z10B that is Proposed. Under IPage's shapes, `base` alone gives `conforms True []`. Under the framework it gives 33 Violations, all of them lines about records left incomplete on purpose ("bare-record" lines). The control `ctl` is this run.

## 0. Are the earlier defects repaired? Can the rules be defeated?

**The brief's cases, planted in the live register of a copy** (plant `brief`; clone `f_brief`, in which `04-documentation/CHANGELOG_v1_0_0.md` is also changed after its hash was recorded)

`ip.sh brief.ttl` gives `conforms False [('Z10D1','IPD_EVIDENCE'), ('Z10N1','IPD_EVIDENCE'), ('Z10Rv','IPR_CARRY','Z10C2'), ('Z10Rv','IPR_CARRY','Z10C3')]`. The control `briefctl` (the same carried stories, re-planned into the later box Z10B) gives `conforms True []`.

| Case | My plant | Result |
|---|---|---|
| D1 | A Done **defect** Z10D1. Its ArtifactEvidence names CHANGELOG_v1_0_1.md and records no hash. | Refused by IPD_EVIDENCE |
| N1 | A Done story Z10N1. Its only hash is a package hash on ReleaseEvidence, and its TestEvidence names CHANGELOG_v1_10_0.md. | Refused by IPD_EVIDENCE |
| Changed file | Z10CF has hashed ArtifactEvidence on CHANGELOG_v1_0_0.md, and that file is then changed | Check 5: `FAIL … UNVERIF. Z10ECF: hash mismatch: recorded c9c9587073f0c011, actual d5aee99640371da7` |
| D2 | Z10C2 is flagged and re-scored, then re-planned after the review only into Z10E, an earlier box that is still running | Refused by IPR_CARRY |
| N2 | Z10C3 is flagged and re-scored, then re-planned after the review only into Z10F, a later box already closed by its own review | Refused by IPR_CARRY |

**The release check on f_brief** exits 1 with these FAIL lines:
- check 4: `results : 140 Violation`;
- check 5: the hash mismatch above;
- check 10: `the register holds under IPage's own shapes` (IPD_EVIDENCE);
- `RELEASE CHECK: FAIL`.

**Earlier defects**
- D1–D5, N1–N4, M1, M2 (and M's O4), K1, K2, P1, P2, Q1–Q3, U1, U3, U5, V1, V2, W1–W3 (and W's O1): every probe for them PASSes in my run of HEAD (item 1).
- The ninth review:
  - X1 (a story of a local subclass): `PASS IPage's rule IPR_LEFT refuses the planted probe D17_substory` and `PASS IPage's rule IPW_FORM refuses the planted probe D17_substory`. **Repaired.**
  - Its O1 (a defect left): `PASS … IPR_LEFT refuses the planted probe D17_leftdefect`. **Repaired.**
  - Its O2 (a Cancelled member): IPR_LEFT now refuses it. **Repaired.**
  - X2: the D17_2 design now has dated sections "After the eighth review" and "After the ninth review" that describe both closing conditions and IPR_MOVED. **Repaired.** The first bullet is still short (see Y2).
  - Its O3: the D16_2 analysis row 4 now separates test evidence from artifact evidence. I checked this with the bridge: an unhashed ArtifactEvidence prints `VERIFIED … artifact exists (no hash recorded to compare)`, and a TestEvidence prints `UNVERIF. … no --test-command given`. **Repaired.**

**Ways to defeat the rules, planted.** IPage's shapes first, then the framework's new lines against `ctl`.

| # | Rule attacked | Plant | IPage | Framework (lines beyond bare-record) | Result |
|---|---|---|---|---|---|
| **a** | **IPR_LEFT + IterationNotCleanedShape** | **`h1`**: a story Z10H1, In Progress and not flagged, made a member of the closed box Z10A by `pcl:Z10A backlog:hasMember pcl:Z10H1`. The vocabulary declares hasMember `owl:inverseOf backlog:memberOfContainer`, so Z10H1 is a member of Z10A. | `conforms True []` | **None.** The 13 new lines are all bare-record lines about Z10H1. The control `h1ctl` (the same story joined by `memberOfContainer`) gives `('Z10Rv','IPR_LEFT','Z10H1')` and adds the framework lines `Z10A L1: a container's asserted state disagrees …` and `Z10Rv L1: this review closed its iteration, but …`. | **Gets through (Y1)** |
| b | IPR_MOVED / IPR_LEFT | `h2`: a story planned into Z10A before the review, set Cancelled, and a member of no box | `conforms True []` | `L1: a cancelled item must record a rationale for withdrawal` (and bare-record lines) | Not a fault: a cancellation with a rationale. See O1. |
| c | IPR_LEFT, IPR_NOREVIEW | `h4`: a Done box with no lineage recorded, closed by a review, with a defect left In Progress | `conforms True []` | `Z10G L2: … belongs to no lineage`, `Z10G L1: a container's asserted state disagrees …` | Caught |
| d | IPD_EVIDENCE | `h6`: a Done member story of Z10A with no lineage, and unhashed evidence | `conforms True []` | `Z10H6 L2: … belongs to no lineage`, `L2: a Done item must carry at least one bridge-verified Evidence …` | Caught |
| e | IPR_LEFT | `h7`: an In-Progress member out-scoped by a typed partial-scope declaration, `decidedBy` an arbitrary IRI | `conforms True []` | None | Accepted by design: it is the framework's own path, and IPR_LEFT names it. See O2. |
| f | IPR_NOREVIEW | `h8`: a box set Cancelled, with no review and a member In Progress | `conforms True []` | `Z10K L1: this container asserts Cancelled with no dissolution behind it`, `… asserted state disagrees …` | Caught |
| g | IPR_LEFT | `h9`: a member of `pcl:Z10A2`, untyped, with `pcl:Z10A2 owl:sameAs pcl:Z10A` | `conforms True []` | `Z10S9 L1: memberOfContainer must point to a real container.` | Caught |

**Clone f_h1** holds `base` and `h1` in the live register. Its release check gives:
- `FAIL the register conforms to the framework's shapes -- results : 46 Violation`. This is the control's 33 lines plus the 13 bare-record lines of `h1`. None of them names the review or the box.
- `PASS every recorded verification … 3572 verified …`
- `PASS the register holds under IPage's own shapes (its lineage rules)`

**Does IPW_FORM remove the class of fault?**
- Several values on one record: yes.
- Two boxes on one review: yes.
- Untyped nodes, subclasses, subproperties, equivalents: yes. `FormNoExtensionShape` and the 185 domain shapes cover them, and `h9` is caught.
- Not removed: **an inverse property.** IPW_FORM forbids `rdfs:subPropertyOf` and `owl:equivalentProperty`, but it allows the vocabulary's own `owl:inverseOf` pair hasMember / memberOfContainer. Both IPR_LEFT and the framework read only `memberOfContainer`. The live register uses hasMember 0 times. The vocabulary's other inverse pairs (blocks/dependsOn, partOf/decomposesInto, safeguardedBy/safeguardsAgainst) are read by none of the box's rules.

## 1. The release check on a clean clone of HEAD

`cd /tmp/rv10_903314310/clean && ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_7_0.py --write-manifest`

- It ran for 4 min 23 s and exited 0.
- It printed **76 PASS lines and no FAIL line**, then `RELEASE CHECK: PASS`.
- Among the PASS lines:
  - `PASS every recorded verification … -- 3571 verified, 52 report(s) …, 26 recorded deletion(s), 190 fact(s) of earlier runs moved on since, 5 evidence file(s) replaced by a newer version`
  - `PASS the register holds under IPage's own shapes (its lineage rules)`
  - `PASS the framework's concurrency rule accepts the planted governed pair`
  - `PASS IPage's rule IPR_LEFT refuses the planted probe D17_substory`, the same for `D17_leftdefect`, `PASS IPage's rule IPW_FORM refuses the planted probe D17_substory`, and `PASS IPage's rule IPR_LEFT accepts the planted probe D17_left_ok`

## 2. My own faults (full release check, at most two at once)

| Story | Clone | Fault | Result |
|---|---|---|---|
| D10_3 | f_d10 | The vendored folder `packages/backlog-roadmap-framework-v5_5_52` deleted, so the gate falls back to 5.5.49 | Its only FAIL: `FAIL the framework's concurrency rule accepts the planted governed pair`; `RELEASE CHECK: FAIL`, exit 1. Caught. |
| D16_2 | f_brief (live register) | An unhashed defect, a package hash on ReleaseEvidence, a changed changelog behind hashed evidence | Checks 5 and 10 FAIL (item 0). Caught. |
| D17_2 | f_brief (live register) | Carry-over into an earlier running box and into a closed later box | Check 10 FAIL (IPR_CARRY). Caught. |
| D17_2 | f_h1 (live register) | A story joined to the closed box by `hasMember`, left In Progress and not flagged | Checks 5 and 10 PASS. Check 4 fails only on bare-record lines. **Not caught.** |

## 3. False claims in the nine artifacts and in checks 11 and 12

**Checked and true**
- The vendored copy equals the published `5adf478` ("v5.5.52 public distribution"): `diff -rq -x __pycache__` of 01–03 is empty, and VERSION reads 5.5.52.
- The guard, both hooks, the CI workflow and `.claude/settings.json` name 5_5_52.
- The counts are true. The vocabulary has 841 properties. 185 FormDomain shapes target 755 of them. 86 are not covered: 58 with a union domain or none, 15 left out by name (14 with a single domain, plus hasPackageVersion with two), and 13 with a domain outside the namespace.
- The probe texts match the code (VERSION.txt is 6169104f…, as the D16_2 report says).
- The run accounts in the three verification reports are dated to named commits. Check 5's counts in them (3571 / 52 / 26 / 190 / 5) are the ones I get.

**False today**
1. **Y1's claims** (undated, in the present tense):
   - D17_2 analysis, row 1: IPR_LEFT means "every member of the closed box, of any type, is Done, flagged for carry-over, or out-scoped".
   - D17_2 design, "After the ninth review": IPR_LEFT "reads every member of a box a review closes".
   - D16_2 analysis, box paragraph: IPR_LEFT "allows a member left at the closing review only Done, flagged …, or out-scoped".
   - Release check, description of check 12: "a review closing a governed box leaves no member … that is not Done …".
   - Each is false for a member recorded by hasMember (item 0, row a).
2. **Y2.** D17_2 design, opening line: "**IPage's two rules** sit beside the framework's, and the release check runs both."
   - This is undated.
   - Story D17's gate now runs five IPage rules: IPR_NOREVIEW, IPR_CARRY, IPW_FORM, IPR_MOVED and IPR_LEFT.
   - The first bullet under it still gives IPR_NOREVIEW's condition as only a review "that names it (`ceremonyFor`)". The dated sections lower down correct that, so I count only the "two rules" sentence as false.

## 4. What the framework already refuses (shapes 1.239.0)

- **D16, rows 1–3: true.** EvidenceBoundDoneShape and ItemCompletenessLinkageShape carry the quoted L2/L3 words. The validator prints them on the probes (item 1, check 12).
- **D16, row 4: true** as now worded. I confirmed it with the bridge (item 0, O3).
- **D16, box paragraph: true for the framework part.** R1a derives a box's state from `memberOfContainer` alone (vocabulary: "the single relation the container-state derivation rule traverses"). The IPR_LEFT part is false for hasMember (Y1).
- **D17, row 1:**
  - The framework part is true. IterationNotCleanedShape (lines 5309–5323) reads `?story a backlog:Story ; backlog:memberOfContainer ?it`.
  - "Left for IPage" is incomplete: the hasMember route is left to no one (Y1).
- **D17, rows 2–4: true.** SprintReviewCeremonyShape's L1 lines appear on my review records. No framework rule refuses a closed box with no review. The carry-over rule is Advisory only.
- **D10:** the concurrency rule now follows the governing link. The 5.5.52 validator accepts the governed pair, and with 5.5.49 the gate fails (f_d10).

## 5. The criteria, from my own runs

**The framework's tools**
- Validator on the register: `results : 0 Violation, 275 Warning, 0 Info`, `VERDICT : CONFORMANT`, exit 0.
- `--validate-lineage Lineage04` on the register and archive merged: `counts : 0 Violation, 217 Warning`, `holds clean under CURRENT, live shapes`, exit 0.
- Order check: `VERDICT : PASS`, exit 0. The three stories are disclosed as `PLANNED_LATE … 7f284bc < … 6baf2fc`.

**The acceptance criteria**
- **AC4_D10_3: holds.** Items 1, 2 (f_d10) and 3, and X_Rules = 0 on the Done copy.
- **AC4_D16_2: holds.** Every fault I planted is refused, and the register passes. X_Done = 0 on the Done copy.
- **AC4_D17_2: does not hold in full.**
  - "A review leaves a member story neither Done nor flagged for carry-over", and the gate passes (Y1, clone f_h1).
  - Every other case I planted is refused, or is the framework's own accepted path.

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

- **Y1** (against AC4_D17_2; makes the claims in item 3.1 false)
  - What is wrong: a story recorded as a member of a closed box of a governed Delivery lineage by `?box backlog:hasMember ?story` is left In Progress at the review that closes the box, neither Done nor flagged. Nothing refuses it.
  - Why: the vocabulary declares hasMember `owl:inverseOf memberOfContainer`. IPR_LEFT, IterationNotCleanedShape and R1a read only `memberOfContainer`. IPW_FORM forbids subproperties and equivalents, but not the use of the inverse.
  - Evidence: `h1` against `h1ctl` (IPage and framework), and clone f_h1 (checks 5 and 10 PASS; check 4 shows only bare-record lines).
  - Possible remedy: IPR_LEFT reads `backlog:memberOfContainer|^backlog:hasMember`, or IPW_FORM refuses any use of hasMember (the live register has none). Add a probe.
- **Y2** (false claim, item 3.2): the D17_2 design's opening line says IPage has "two rules" beside the framework's, undated. The story's gate runs five.

## Observations

- **O1. A Cancelled story that leaves a box by membership.**
  - A story planned into a box before its review, set Cancelled, and a member of no box passes IPR_MOVED (which accepts Cancelled) and IPR_LEFT (which reads members only). The framework asks only for a withdrawal rationale (`h2`).
  - IPR_LEFT refuses the same story while it is still a member. A ruling on cancellation at a review would make the two agree.
- **O2. "Owner-decided" partial-scope declarations.**
  - The artifacts call the out-scoping path "owner-decided". The framework requires only some `decidedBy` (`h7`: an arbitrary IRI is accepted).
  - IPage could require the Owner here, as IPP_FORECAST_OWNER does for forecasts. The seventh review's O1 already sent this path to the retrospective.
- **O3. The committed manifest is stale.**
  - At HEAD, `--write-manifest` rewrites MANIFEST_SHA256.txt (`376 ++++…--`, starting at `.backlog-guard.json`).
  - Check 7 passes only because the gate writes the manifest first. A run without the flag would fail check 7 on the tree as committed.
- **O4. The published framework has moved on.** It is at 5.5.53 (VERSION at df4facb, with a changelog entry for 5.5.54), while AC4_D10_3 names 5.5.52.
- **O5. Earlier observations, not re-tested and still open:**
  - check 5 and check 10 read only the live register;
  - the gate does not itself confirm that the guard, the hooks and CI read 5.5.52.

## Verdict

**NOT CLOSEABLE.** Under IP-R13:

- AC4_D17_2 does not hold in full (Y1).
- The false claims of Y1 and Y2 stand.
- AC4_D10_3 and AC4_D16_2 hold.

Finished 2026-12-02T18:53:11Z
