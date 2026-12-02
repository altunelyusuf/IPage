# Box 3, story D9 (successor) — verification report

IPage, Lineage 4, box 3, verification task of the story "The release gate refuses a Delivery lineage that opens a box before its packages are chosen and its forecast discussed". Version 1.0.0, 2026-12-02. Corrected after the box's first review. Sections 2 and 3 run at commit f5b2b4f; sections 1 and 2a run at commit b03731b, after IPage's planning rules were added. Each run is on a fresh clone with the release tags copied in, the manifest written first, and the vendored framework 5.5.49.

**Criterion (AC4_D9_2, as corrected).** The release check refuses three faults of a Delivery lineage, each by the framework's own rule run by the release check's validator, with a rule in IPage's shapes for any part the framework does not check:
- a box plans an item no package targeting it delivers, or a box opens that no package targets (IPage's IPP_PACKAGE);
- a forecast has no record that it was discussed, or was not discussed with the Owner (IPage's IPP_FORECAST_OWNER);
- a box has no base plan, the lineage's only box included (IPage's IPP_BASEPLAN).

Each fault has a planted probe that is run at every release and requires the rule's own words. The live register passes. A_Planning reads one less on the release that carries the story.

## 1. The release check on the tree

```
PASS the register conforms to the framework's shapes
PASS the register holds under IPage's own shapes (queue order)
PASS IPage's rule IPP_FORECAST_OWNER refuses the planted probe D9_owner
PASS IPage's rule IPP_BASEPLAN refuses the planted probe D9_solebox
PASS IPage's rule IPP_PACKAGE refuses the planted probe D9_nopackage
PASS the framework's rule RNP_SPRINT_NOPKG refuses the planted probe D9_packages
PASS the framework's rule FD_UNDISCUSSED refuses the planted probe D9_forecast
PASS the framework's rule BP_NOBASEPLAN refuses the planted probe D9_baseplan
RELEASE CHECK: PASS
```

All 28 check lines printed PASS. (At that commit the step's label read "queue order", but the step ran all of IPage's lineage rules on the register. The commit after it relabels the step "its lineage rules".)

## 2. Planted fault: one probe put right and one removed

In a copy, the forecast probe was given its discussion record (when and by the Owner), and the base-plan probe was deleted:

```
FAIL the framework's rule FD_UNDISCUSSED refuses the planted probe D9_forecast
FAIL the framework's rule BP_NOBASEPLAN refuses the planted probe D9_baseplan -- probe missing
RELEASE CHECK: FAIL
```

## 2a. Planted fault: one of IPage's rules removed and one probe put right

In a copy at b03731b, the base-plan rule (IPP_BASEPLAN) was removed from IPage's shapes, and the forecast probe of IPage's rule was given the Owner as its discusser:

```
FAIL IPage's rule IPP_FORECAST_OWNER refuses the planted probe D9_owner
FAIL IPage's rule IPP_BASEPLAN refuses the planted probe D9_solebox
RELEASE CHECK: FAIL
```

## 3. The framework's probes, run directly with the framework's validator

Each probe is non-conformant, and its code appears in the output:
- D9_packages: RNP_SPRINT_NOPKG, once;
- D9_forecast: FD_UNDISCUSSED, once;
- D9_baseplan: BP_NOBASEPLAN, twice (on both of its boxes: once a lineage has two boxes, the framework refuses its first box too).

The probes hold other violations too, because they are small registers rather than whole lineages. The step therefore requires the code itself, not only a failure.

## 4. The objective's reading

The framework's runner reads the stored query of A_Planning as `= 4` on the register as it is, and `= 3` on a copy in which the three stories of box 3 are set Done. The reading on the release is taken at the box's close.

**Result.** Each part of the criterion holds on these runs. The reading on the release is taken at the close.
