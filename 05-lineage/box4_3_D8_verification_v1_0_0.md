# Box 3, story D8 (successor) — verification report

IPage, Lineage 4, box 3, verification task of the story "The release gate refuses a queue whose order is broken or that runs two unconnected Delivery lineages at once". Version 1.0.0, 2026-12-02. All runs are at commit f5b2b4f, each on a fresh clone with the release tags copied in, the manifest written first, and the vendored framework 5.5.49.

**Criterion (AC4_D8_2, as corrected at analysis).** The release check refuses a queue of Delivery lineages:
- two running at once with no link, by the framework's rule on concurrent lineages;
- one whose order is broken, by IPage's rule.

Each fault has a planted probe that is run at every release and requires the rule's own words. The live register passes. X_Order reads 0 on the release that carries the story.

## 1. The release check on the tree

```
PASS the register holds under IPage's own shapes (queue order)
PASS IPage's rule IPQ_ORDER refuses the planted probe D8_order
PASS the framework's rule on concurrent lineages refuses the planted probe D8_two
RELEASE CHECK: PASS
```

All 25 check lines printed PASS at that commit. At commit b03731b, after IPage's planning rules for story D9 were added, all 28 printed PASS, these three included.

## 2. Planted fault: the live queue run out of order

In a copy, Lineage 6 was set In progress while Lineage 5 still waits at Opened:

```
FAIL the register conforms to the framework's shapes -- results     : 4 Violation
FAIL the register holds under IPage's own shapes (queue order) --  earlier Delivery lineage of the same governance lineage's queue still waits at Opened. ...
RELEASE CHECK: FAIL
```

The framework's four violations on that copy include "L1: this lineage and another are both active … and nothing connects them" on Lineage 6. Lineage 6 and Lineage 4 are both active, and the framework does not count the governance link as a connection (analysis). So both rules fire on a real fault.

## 3. Planted fault: the order probe put right

In a copy, the earlier lineage of the probe was set Achieved, so the probe holds no fault:

```
FAIL IPage's rule IPQ_ORDER refuses the planted probe D8_order
RELEASE CHECK: FAIL
```

## 4. The objective's reading

The framework's runner reads the stored query of X_Order as `= 1` on the register as it is, and `= 0` on a copy in which the three stories of box 3 are set Done. The reading on the release is taken at the box's close.

**Result.** Each part of the criterion holds on these runs. The reading on the release is taken at the close.
