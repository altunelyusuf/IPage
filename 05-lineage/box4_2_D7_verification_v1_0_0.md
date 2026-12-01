# Box 2, story D7 (successor) — verification report

IPage, Lineage 4, box 2, verification task of the story "The release gate refuses a Delivery lineage whose stage or ceremony is missing or out of order". Version 1.0.0, 2026-12-01.

**Criterion (AC4_D7_2).** At a release, IPage's release check:
- runs the framework's order check on the register and fails when a live lineage's stage or ceremony is missing or out of order;
- reads Lineage 4's own chain as ordered, or as answered by a recorded owner-decided change;
- checks, at every release, a planted probe register holding a Delivery lineage whose Backlog stage output precedes its Objective stage output, and that probe makes it fail.

In addition, the stored query of the objective A_Phases, run by the framework's measurement runner, reads one less on the release that carries the story than before it, and this report records the checks.

All runs are at commit aa8c31b, each on a fresh clone with the release tags copied in, `ONTOLOGIES_ROOT` set to the monorepo clone and the manifest written first (`--write-manifest`). The framework is the vendored copy, 5.5.42.

## 1. The release check on the tree

```
PASS every live lineage reads in order under the framework's order check -- VERDICT     : PASS — every live lineage's chain is witnessed in order, or its order is unwitnessed and disclosed
PASS the order check refuses the planted probe of story D7 -- exit 2
RELEASE CHECK: PASS
```

Every other check line of the run also printed PASS (19 check lines in all). The order check on the register, run directly, names Lineage 4:

```
  Lineage04                ORDERED      outputs=5 items=73 backlog_output=9e40dd9 restart=e25c8cb
```

So Lineage 4 reads as ordered, and the reading rests on the restart of ruling IP-R16, which the Owner decided.

## 2. The probe, run directly

```
  L5                       BYPASS       outputs=5 items=1 backlog_output=c4
VERDICT     : FAIL — a live lineage is bypassed without a restart, ...
exit 2
```

## 3. Planted fault: Lineage 4's Backlog output loses its commit witness

In a copy, the closing commit of Lineage 4's Backlog stage output was replaced by the words "release 9".

```
  Lineage04                WITNESS_BROKEN outputs=5 items=73 backlog_output=9e40dd9 restart=e25c8cb
exit 2
FAIL every live lineage reads in order under the framework's order check -- VERDICT     : FAIL — a live lineage is bypassed without a restart, ...
RELEASE CHECK: FAIL
```

## 4. Planted fault: the probe put in order

In a copy, the probe's witness was changed so that the Objective output comes before the Backlog output. The order check then passes the probe, and the release check fails, because it expects a refusal:

```
  L5                       ORDERED      outputs=5 items=1 backlog_output=c5
exit 0
FAIL the order check refuses the planted probe of story D7 -- exit 0
RELEASE CHECK: FAIL
```

## 5. The objective's reading

The framework's measurement runner (`backlog_run_measures` 1.1.0) was run on the stored query of A_Phases:
- on the register as it is, where the story is In Progress: `= 3`;
- on a copy of the register in which this story and story D10 are set Done: `= 2`.

The reading on the release itself is taken at the box's close and recorded there as the closing observation of this objective.

**Result.** Each claim of the criterion holds on these runs. The reading on the release itself is recorded at the close.
