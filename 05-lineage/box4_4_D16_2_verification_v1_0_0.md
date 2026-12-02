# Box 4, story D16 (successor) — verification report

IPage, Lineage 4, box 4, verification task of the story "The release gate refuses a task, story or sprint closed without Definition of Done evidence it can re-verify". Version 1.0.0, 2026-12-02. Corrected after the box's first review. Sections 2 and 3 run at commit 5200572; sections 1 and 3a run at commit df089db, after IPage's rule IPD_EVIDENCE was added. Each run is on a fresh clone with the release tags copied in, the manifest written first, and the vendored framework 5.5.52.

**Criterion (AC4_D16_2).** The release check refuses each of these:
- an item Done with no verified evidence;
- an item Done with a criterion no verified evidence attests;
- an item governed by no Definition of Done;
- evidence whose file is missing or changed.

Each refusal comes from the framework's rule, or from IPage's rule only where the framework has none. Each fault has a planted probe that is run at every release and requires the rule's own words. The live register passes. X_Done reads 0 on the release that carries the story.

1. **The release check on the tree.** At df089db all 40 check lines are PASS, these among them (IPD_EVIDENCE's line among them):

```
PASS the framework's rule on Done without evidence refuses the planted probe D16_noevidence
PASS the framework's rule on an unattested criterion refuses the planted probe D16_unattested
PASS the framework's rule on a missing Definition of Done refuses the planted probe D16_nodod
PASS the framework's evidence bridge leaves the planted changed file unverified
PASS IPage's rule IPD_EVIDENCE refuses the planted probe D16_unhashed
RELEASE CHECK: PASS
```

   On the live register, the validator (check 4) and the evidence bridge (check 5) pass.
2. **The probes, run directly.**
   - The validator prints "L2: a Done item must carry at least one Evidence artifact" on D16_noevidence, the L3 words on an unattested criterion on D16_unattested, and "L2: no Definition of Done governs this item" on D16_nodod.
   - The bridge prints `UNVERIF. E1 hash mismatch: recorded 0000000000000000, actual 6169104f6ef34c75` on D16_changedfile.
3. **Planted fault: a probe put right.** In a copy, the no-evidence probe was given verified evidence:

```
FAIL the framework's rule on Done without evidence refuses the planted probe D16_noevidence
RELEASE CHECK: FAIL
```
3a. **Planted fault: a Done story of Lineage 5 whose evidence records no hash, in the live register.** The box's first review found that a changed evidence file of a Done item went unfound when its evidence recorded no hash (defect D1); IPage's rule IPD_EVIDENCE now refuses such evidence. In a copy at df089db, with that story added:

```
FAIL the register holds under IPage's own shapes (its lineage rules) -- ... has no evidence that records its file's hash, so the release gate cannot find a later change ...
RELEASE CHECK: FAIL
```

   (The planted story also breaks framework rules, being a bare story; those lines fail too.)
4. **The objective.** X_Done reads `= 1` now and `= 0` on a copy with the three stories of box 4 set Done. The reading on the release is taken at the box's close.

**Result.** Each part of the criterion holds on these runs. At the box's first verification (2026-12-02, before the reviews' repairs), one IPage rule, IPD_EVIDENCE, covered the part the framework does not check (analysis).

**After the box's second review (defect N1), at 94c3dea.** IPD_EVIDENCE now requires `ArtifactEvidence`, the only kind whose recorded hash the framework's evidence bridge compares with the file the evidence names (a ReleaseEvidence hash is matched against any workspace file, bound to no path; corrected after the sixteenth review, G2).

5. **Clean clone of 94c3dea**, `release_check_v1_7_0.py --write-manifest`: 43 PASS lines, no FAIL, among them `PASS IPage's rule IPD_EVIDENCE refuses the planted probe D16_testhashed`.
6. **Planted fault in the live register.** A Done story of Lineage 5 whose only evidence is a `TestEvidence` with a path and a hash (the second review's case C3): IPage's shapes refuse it with `IPD_EVIDENCE:`. The live register alone holds.
7. **Planted fault: IPD_EVIDENCE back to any kind of evidence.** In a copy, with the `ArtifactEvidence` condition removed:

```
FAIL IPage's rule IPD_EVIDENCE refuses the planted probe D16_testhashed
RELEASE CHECK: FAIL
```

**After the box's third review (defect M2, observation O4).** IPD_EVIDENCE now requires a hashed `ArtifactEvidence` for every file the item's evidence names, including evidence attesting its criteria; check 5 keeps the unverified line of evidence typed with two kinds.

8. **Release check on a copy of the repaired tree** (`--write-manifest`): 52 PASS lines, no FAIL, among them the refusals of `D16_unrelatedhash` and `D16_attestingonly`, `D16_hashed_ok` accepted, and `check 5 keeps the unverified line of evidence of two kinds (probe D16_dualkind)`.
9. **Planted fault in the live register.** A Done story of Lineage 5 whose TestEvidence names README.md, beside a hashed ArtifactEvidence for VERSION.txt (the third review's case R2): refused with `IPD_EVIDENCE:`. The third review's plants D1 and N1 in the live register: refused.
10. **Planted faults in the gate.** With the attesting-evidence branch removed: `FAIL IPage's rule IPD_EVIDENCE refuses the planted probe D16_attestingonly`, `RELEASE CHECK: FAIL`. With check 5 back to keeping the last line: `FAIL check 5 keeps the unverified line of evidence of two kinds (probe D16_dualkind)`, `RELEASE CHECK: FAIL`.

**After the box's fourth review (defects K1, K2).** Check 5 ranks a record's bridge lines and keeps its exemptions for the release check's own facts.

11. **Release check on a copy of the repaired tree** (`--write-manifest`): 56 PASS lines, no FAIL, among them `check 5 counts the planted probe D16_testartifact as a failure`, the same for `D16_borrowrun` and `D16_borrowname`, and `D16_history_ok` counted as history. Check 5's counts on the register are unchanged (3571 verified, 52 reports, 26 recorded deletions, 190 facts of earlier runs, 5 replaced files).
12. **The fourth review's own copies replayed on the repaired tree.** Its register changes and changed files, applied to copies: C (a Test+Artifact record, file changed), D (an item's evidence claiming an earlier run), E (an item's evidence sharing an earlier fact's name), H and I (the same on a Done Lineage 5 story) each give `FAIL every recorded verification is checked by the framework's evidence bridge -- UNVERIF. ... hash mismatch`.
13. **Planted faults in the gate.** With the old line choice: `FAIL check 5 counts the planted probe D16_testartifact as a failure`. With the exemption open to item evidence again: `FAIL ... D16_borrowrun ...` and `FAIL ... D16_borrowname ...`; `RELEASE CHECK: FAIL` each time.

**After the box's fifth review (defects P1, P2).**

14. **Release check on a copy of the repaired tree** (`--write-manifest`): 62 PASS lines, no FAIL, among them `IPage's rule IPW_FORM refuses the planted probe D16_twopaths` and `check 5 counts the planted probe D16_replaced as a failure`. Check 5's counts on the register are unchanged (5 files replaced by a newer version, each in git history).
15. **The fifth review's copies replayed on the repaired tree.** p1d (one record naming two files, the second changed): `FAIL the register holds under IPage's own shapes` (IPW_FORM). p2d (a record naming a versioned file that never existed): `FAIL every recorded verification is checked by the framework's evidence bridge -- UNVERIF. RV5_P2: artifact not found`. Its plant a_p1 in the live register: refused with `IPW_FORM:`.
16. **Planted faults in the gate.** Without the one-path limit: `FAIL IPage's rule IPW_FORM refuses the planted probe D16_twopaths`. With the git-history condition removed: `FAIL check 5 counts the planted probe D16_replaced as a failure`; `RELEASE CHECK: FAIL` each time.

**After the box's eighth review (W2, W3).**

17. **Release check on a copy of the repaired tree** (`--write-manifest`): 72 PASS lines, no FAIL, among them `IPage's rule IPW_FORM refuses the planted probe D16_blankevidence`. Check 5's counts on the register are unchanged.
18. **Planted fault in the gate.** Without the IRI requirement: `FAIL IPage's rule IPW_FORM refuses the planted probe D16_blankevidence`, `RELEASE CHECK: FAIL`.
