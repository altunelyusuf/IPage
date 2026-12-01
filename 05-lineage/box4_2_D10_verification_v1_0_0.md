# Box 2, story D10 (successor) — verification report

IPage, Lineage 4, box 2, verification task of the story "The release gate runs, for every live lineage, the checks of the rule sets it adopted". Version 1.0.0, 2026-12-01.

**Criterion (AC4_D10_2).** At a release, IPage's release check:
- runs, for every live lineage, the framework's validator on that lineage;
- runs the framework's release item check against the previous release's tag and the changelog;
- fails when either of these fails;
- checks, at every release, a planted probe in which a release moves no item and its changelog cites no dated Owner ruling, and that probe makes it fail.

In addition, the stored query of the objective X_Rules, run by the framework's measurement runner, reads 0 on the release that carries the story, and this report records the checks.

Sections 2 and 3 run at commit aa8c31b; section 3a at commit a1da2ba, after the repair of the first review's defect D1; sections 1 and 3b at commit 6a74583, after the repair of the second review's defect N2. Each run is on a fresh clone with the release tags copied in, `ONTOLOGIES_ROOT` set to the monorepo clone and the manifest written first. The framework is the vendored copy, 5.5.42.

## 1. The release check on the tree

```
PASS Lineage02 holds clean under the current shapes
PASS Lineage03 holds clean under the current shapes
PASS Lineage04 holds clean under the current shapes
PASS the framework's release item check passes from IPage-v1.19.5 -- VERDICT     : PASS -- real item movement found in this span
PASS the release item check refuses the planted span of story D10 as a bare declaration -- VERDICT     : FAIL -- unplanned work must cite the Owner ruling or urgent interruption that authorises it; a bare declaration is development outside the backlog
RELEASE CHECK: PASS
```

The baseline here is IPage-v1.19.5 because VERSION.txt still names 1.19.6. At the release that carries this story, VERSION.txt names the new version, and the baseline will be IPage-v1.19.6.

## 2. Planted fault: the validator finds a fault in a live lineage

In a copy, a second state (Done) was added to this box's story D7:

```
VALIDATE-LINEAGE: Lineage04 against CURRENT, live shapes (not its own day's standard)
counts      : 15 Violation, 198 Warning, 0 Info
FAIL the register conforms to the framework's shapes -- results     : 15 Violation
FAIL Lineage04 holds clean under the current shapes
RELEASE CHECK: FAIL
```

## 3. Planted fault: a real span with no item moved and "None" as its unplanned work

In a copy, the current commit was tagged IPage-v1.19.7. A commit was then added that changes a governed tool file, sets VERSION.txt to 9.9.9, and adds a changelog whose unplanned-work line is "None.":

```
FAIL the framework's release item check passes from IPage-v1.19.7 -- VERDICT     : FAIL -- unplanned work must cite the Owner ruling or urgent interruption that authorises it; a bare declaration is development outside the backlog
RELEASE CHECK: FAIL
```

The planted span of section 1, built in a scratch repository at every run, is the same kind of fault, and it gets the same refusal (section 1).

## 3a. Planted fault: the scratch span without VERSION.txt (the review's defect D1)

Before the repair, the scratch span had no VERSION.txt. The release item check then never read its changelog and refused it only for a missing declaration. The step accepted any refusal, so it would still have passed if the rule against a bare "None" stopped working. The step now requires the refusal of a bare declaration. In a copy at a1da2ba with the line that writes VERSION.txt removed:

```
FAIL the release item check refuses the planted span of story D10 as a bare declaration -- VERDICT     : FAIL -- governed files changed, no item moved, no unplanned-work declared
RELEASE CHECK: FAIL
```

## 3b. Planted fault: a release that changes only the handover inbox (the second review's defect N2)

The release item check counted only IPage's work folders, so a release that changed only the handover inbox, which Lineage 4 governs, passed with no item moved. The step now adds the top folder of every path a live lineage governs by its own record. In a copy at 6a74583, the commit was tagged IPage-v1.19.7, and a commit was added that changes only the inbox's log, sets VERSION.txt to 9.9.9 and adds a changelog whose unplanned-work line is "None.":

```
FAIL the framework's release item check passes from IPage-v1.19.7 -- VERDICT     : FAIL -- unplanned work must cite the Owner ruling or urgent interruption that authorises it; a bare declaration is development outside the backlog
RELEASE CHECK: FAIL
```

## 4. The objective's reading

The framework's measurement runner (`backlog_run_measures` 1.1.0) was run on the stored query of X_Rules:
- on the register as it is, where the story is In Progress: `= 1`;
- on a copy of the register in which this story and story D7 are set Done: `= 0`.

The reading on the release itself is taken at the box's close and recorded there as the closing observation of this objective.

**Result.** Each claim of the criterion holds on these runs. The reading on the release itself is recorded at the close.
