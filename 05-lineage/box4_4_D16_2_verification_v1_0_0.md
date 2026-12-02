# Box 4, story D16 (successor) — verification report

IPage, Lineage 4, box 4, verification task of the story "The release gate refuses a task, story or sprint closed without Definition of Done evidence it can re-verify". Version 1.0.0, 2026-12-02. All runs are at commit 5200572, each on a fresh clone with the release tags copied in, the manifest written first, and the vendored framework 5.5.52.

**Criterion (AC4_D16_2).** The release check refuses each of these:
- an item Done with no verified evidence;
- an item Done with a criterion no verified evidence attests;
- an item governed by no Definition of Done;
- evidence whose file is missing or changed.

Each refusal comes from the framework's rule, or from IPage's rule only where the framework has none. Each fault has a planted probe that is run at every release and requires the rule's own words. The live register passes. X_Done reads 0 on the release that carries the story.

1. **The release check on the tree.** All 36 check lines are PASS, these among them:

```
PASS the framework's rule on Done without evidence refuses the planted probe D16_noevidence
PASS the framework's rule on an unattested criterion refuses the planted probe D16_unattested
PASS the framework's rule on a missing Definition of Done refuses the planted probe D16_nodod
PASS the framework's evidence bridge leaves the planted changed file unverified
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
4. **The objective.** X_Done reads `= 1` now and `= 0` on a copy with the three stories of box 4 set Done. The reading on the release is taken at the box's close.

**Result.** Each part of the criterion holds on these runs. No IPage rule was needed (analysis).
