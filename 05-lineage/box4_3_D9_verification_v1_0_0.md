# Box 3, story D9 (successor) — verification report

IPage, Lineage 4, box 3, verification task of the story "The release gate refuses a Delivery lineage that opens a box before its packages are chosen and its forecast discussed". Version 1.0.0, 2026-12-02. All runs are at commit f5b2b4f, each on a fresh clone with the release tags copied in, the manifest written first, and the vendored framework 5.5.49.

**Criterion (AC4_D9_2, as corrected at analysis).** The release check refuses three faults of a Delivery lineage, each by the framework's own rule run by the release check's validator:
- a box plans an item no package targeting it delivers;
- a forecast has no record of its discussion;
- a box has no base plan.

Each fault has a planted probe that is run at every release and requires the rule's own words. The live register passes. A_Planning reads one less on the release that carries the story.

## 1. The release check on the tree

```
PASS the register conforms to the framework's shapes
PASS the framework's rule RNP_SPRINT_NOPKG refuses the planted probe D9_packages
PASS the framework's rule FD_UNDISCUSSED refuses the planted probe D9_forecast
PASS the framework's rule BP_NOBASEPLAN refuses the planted probe D9_baseplan
RELEASE CHECK: PASS
```

## 2. Planted fault: one probe put right and one removed

In a copy, the forecast probe was given its discussion record (when and by the Owner), and the base-plan probe was deleted:

```
FAIL the framework's rule FD_UNDISCUSSED refuses the planted probe D9_forecast
FAIL the framework's rule BP_NOBASEPLAN refuses the planted probe D9_baseplan -- probe missing
RELEASE CHECK: FAIL
```

## 3. The probes, run directly with the framework's validator

Each probe is non-conformant, and its code appears in the output:
- D9_packages: RNP_SPRINT_NOPKG, once;
- D9_forecast: FD_UNDISCUSSED, once;
- D9_baseplan: BP_NOBASEPLAN, twice (on both of its boxes).

The probes hold other violations too, because they are small registers rather than whole lineages. The step therefore requires the code itself, not only a failure.

## 4. The objective's reading

The framework's runner reads the stored query of A_Planning as `= 4` on the register as it is, and `= 3` on a copy in which the three stories of box 3 are set Done. The reading on the release is taken at the box's close.

**Result.** Each part of the criterion holds on these runs. The reading on the release is taken at the close.
