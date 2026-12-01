# Independent review of box 2 of Lineage 4 (pcl:It4_2): stories D7 and D10

Started: 2026-12-01T13:33:25Z (UTC, `date -u +%FT%TZ`). Reviewer: Claude Opus 5.5 (claude-opus-5-5). I did not build any of this box.
Reviewed at HEAD 1e5adc3 on branch lineage4-work. Framework: the vendored copy 5.5.42. All runs are in clean clones under /tmp/rv. The five `IPage-v*` tags (1.4.0, 1.19.3 to 1.19.6) were copied from /home/claude/ipage. I changed no file other than this one.

## 1. The release check on a clean clone of HEAD

```
git clone -b lineage4-work /home/claude/ipage /tmp/rv/c   (then: git tag -f NAME HASH for each IPage-v* tag)
ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_5_0.py --write-manifest     (2m10s, exit 0)
PASS every live lineage reads in order under the framework's order check -- VERDICT : PASS — every live lineage's chain is witnessed in order, ...
PASS the order check refuses the planted probe of story D7 -- exit 2
PASS the framework's release item check passes from IPage-v1.19.5 -- VERDICT : PASS -- real item movement found in this span
PASS the release item check refuses the planted span of story D10 -- VERDICT : FAIL -- governed files changed, no item moved, no unplanned-work declared
RELEASE CHECK: PASS
```
There are 19 checks. All 19 print PASS, and **there is no FAIL line**. The committed MANIFEST_SHA256.txt does not list the box's new files, so the run needs `--write-manifest` (observation O5).

## 2. My own planted faults (none of them is the one the reports used)

| Copy | What I planted | Result |
|---|---|---|
| /tmp/rv/f3 (order, live lineage) | A new live lineage `pcl:RvL9` with one story committed **before** its five stage outputs (three commits; the outputs' `closedAtCommit` set to real hashes) | Order check: `RvL9 BYPASS outputs=5 items=1`, exit 2. Release check: `FAIL every live lineage reads in order ...`, plus steps 4 and 5 failing on RvL9, `RELEASE CHECK: FAIL`, exit 1 |
| probe witness copy (order, probe) | In the witness, Mission moved to c3 and Scope to c1, with Objective (c4) put back before Backlog (c5) | `L5 BYPASS ... Stage_Scope output first appears (c1) before Stage_Mission's (c3)`, exit 2. The order check refuses a different disorder too |
| /tmp/rv/f1 (missing stage) | The record of Lineage 4's Objective output (`Out4_Objective3`) deleted and committed | Order check: `Lineage04 ORDERED outputs=4`, exit 0 (see O1). Release check still FAILs, on step 4 (1 Violation; Lineage04 not clean) and step 5 (pipeline verifier: "a stage claims a state that does not exist") |
| /tmp/rv/f2 (release item check) | HEAD tagged `IPage-v1.20.0`. Then one commit that changes a file in `06-page-measure`, sets VERSION.txt to 1.20.1 and adds `CHANGELOG_v1_20_1.md` with `**Unplanned work:** None` | `FAIL the framework's release item check passes from IPage-v1.20.0 -- VERDICT : FAIL -- unplanned work must cite the Owner ruling ...; a bare declaration is development outside the backlog`, `RELEASE CHECK: FAIL`, exit 1 |

## 3. Claims in the six artifacts and in the description of steps 8 and 9, checked against code, register and git

These claims hold: the step 8 and 9 code matches its description (exit codes, newest probe files, `--merged HEAD` tags excluding the version being released, a missing tag fails); the probe is one lineage with a mission, five outputs and one story, and Backlog (c4) consumes Objective (c5); `--witness` exists; Lineage 4 reads `ORDERED outputs=5 items=73 backlog_output=9e40dd9 restart=e25c8cb`; the root cause recorded on `pcl:Byp4_1` matches; the restart commits run one stage per commit, each followed by a hash commit (6983ec4 to 3767841); there are nine PLANNED_LATE notes and all name stories (`Defect4_R1` and `Defect4_R2` are also `backlog:Story`); the practice guide 1.2.0 call form matches the analysis; the readings 3→2 and 1→0 match; the verification outputs match my reruns. Section headings that say "at commit aa8c31b" are dated accounts. The register changed only by 8 lines since then.

The following claims are false today:

- **F1. D10 verification §3:** "The planted span of section 1 ... is the same kind of fault." It is not. The scratch repository has no VERSION.txt, so the release item check never reads its changelog (`declared_unplanned_reason` returns None when the version file is missing). It refuses with "no unplanned-work declared", not with the bare-"None" refusal (G194) that §3 shows.
- **F2. D10 design, step 9.2, and the release check's description of step 9.** Both name "a changelog whose unplanned-work line is 'None'" as the planted fault that is refused. The tool never reads that line (same proof as F1).
- **F3. D10 analysis, "What the validator part needs":** "runs `--validate-lineage` for each live lineage with a stage output (Lineage 2, 3 and 4)". Lineages 2 and 3 are `backlog:LS_Archived` (register lines 1575 and 1582). Step 4 runs this for every lineage that has a stage output, archived ones included. Only Lineage 4 is live.
- **F4. D10 analysis, "What the gate lacked":** "IPage's releases had never run the release item check". CHANGELOG_v1_19_4.md says "The release item check now runs in IPage's release, from the baseline tag `IPage-v1.19.3`". 1.19.5 says the same. The handover log records that it refused 1.19.3's line. The sentence holds only for the release check script. The cited "lesson of 2026-11-17, point 2" is not recorded anywhere in the repository (O4).

## 4. Criteria, with my own runs

```
backlog_validate_v1_22_0.py REGISTER                         -> results : 0 Violation, 252 Warning ; VERDICT : CONFORMANT
backlog_validate_v1_22_0.py --validate-lineage Lineage04 R   -> counts : 0 Violation, 197 Warning ; holds clean under CURRENT, live shapes
backlog_lineage_order_check_v1_25_0.py REGISTER              -> Lineage04 ORDERED ... ; VERDICT : PASS ; exit 0
backlog_run_measures_v1_1_0.py R --archive archive_v1_2_0 --objective ...   (see item 5)
```
- **AC4_D7_2 holds.** The release check runs the order check and fails on a live lineage out of order (f3). A missing stage also makes the release check fail, through steps 4 and 5 (f1). Lineage 4 reads ORDERED, and that rests on the restart of IP-R16, which the Owner decided. The probe runs at every release and the check refuses it. A_Phases reads 3, and 2 with the story Done. The verification report exists.
- **AC4_D10_2 holds on its wording.** The validator runs on the live lineage (Lineage 4). The release item check runs from IPage-v1.19.5 against the changelog. The release check fails when either one fails (f1, f2). The probe "moves no item and cites no dated Owner ruling" and is refused. X_Rules reads 1, and 0 with the story Done. However, the probe is refused for a missing declaration and would still be refused if the bare-"None" rule stopped working (F1, F2). The report carries the false sentence F1.
- **DoD4** (criteria 1 to 7 apply once a story is Done):
  - 1: the evidence files exist.
  - 2 and 3: I am the verifier, and I am not `Run_4_2_Builder`.
  - 4: `Refine4_D7_2` and `Refine4_D10_2` are dated 12:45:15, before `It4_2` starts at 12:49:07.
  - 5: each story's planning event (`Plan_4_2_*`) produces Verification and Validation tasks.
  - 6: both criteria carry `satisfiedByArtifact`.
  - 7: neither criterion is measured with Tool_MeasureGovernance.
  - 8: 0 Violation now.
  - 9: RELEASE CHECK PASS.

  All of these can hold at the close. On a copy where only the state is set to Done, the validator finds 28 violations (verifiedBy, overseenBy/approvedBy, a TransitionEvent, finishedAt, bridge-verified evidence, lastAuditedAt, open tasks). The close must record these (O6).

## 5. Readings (framework runner, with `--archive interactive_page_lineage_abox_archive_v1_2_0.ttl`)

| Objective | Register as it is (0.75.0, sha256 61b3f4b3…) | Copy with both stories Done |
|---|---|---|
| pcl:Obj4v2_A_Phases | 3 | 2 |
| pcl:Obj4v2_X_Rules | 1 | 0 |
| pcl:Obj4v2_Execution | 14 | 12 |
| pcl:Obj4v2_Mission | 14 | 12 |

## Defects

- **D1 (F1 and F2): the planted span of story D10 does not test the unplanned-work line it is said to test.** I rebuilt the scratch span by hand twice. Without VERSION.txt: `declared : no unplanned-work marker found ...`, `VERDICT : FAIL -- ... no unplanned-work declared`. With `VERSION.txt = 0.0.2`: `declared : unplanned work -- "None."`, `VERDICT : FAIL -- ... a bare declaration is development outside the backlog (G194)`. Remedy: write VERSION.txt in the scratch repository, and require the G194 verdict rather than "not PASS". Then correct the D10 design, the D10 verification §3 and the description of step 9.
- **D2 (F3): D10 analysis names Lineages 2 and 3 as live.** Evidence: `hasLineageStatus backlog:LS_Archived` on both. Step 4's lineage list comes from stage outputs, not from status.
- **D3 (F4): D10 analysis says IPage's releases had never run the release item check.** Evidence: CHANGELOG_v1_19_4.md line 19, CHANGELOG_v1_19_5.md line 13, and 07-handover-inbox/HANDOVER_LOG.md line 18.

## Observations

- **O1. The framework's order check reads only order of first appearance and whether a recorded commit holds its output.** On a copy (f1), setting `Out4_Objective3`'s `closedAtCommit` to 3767841, which comes after the Backlog output's 9e40dd9, still reads `ORDERED`, exit 0. Deleting the Objective output reads `ORDERED outputs=4`. IPage's gate still catches the missing stage through steps 4 and 5. This is a candidate for a handover to the framework, not an IPage defect.
- **O2. The probe's lineage `ex:L5` is a "Delivery lineage" only by its label.** It does not carry the framework's `backlog:hasLineageRole backlog:LR_Production`.
- **O3. Release-check housekeeping.** `release_check_v1_5_0.py` was changed again in aa8c31b under the same version name. It was unreleased, so OE BP-D7 is not broken, but this is worth noting. Its description lists v1.5.0 before v1.4.0, and a "(1.5.0)" note sits inside the v1.4.0 paragraph.
- **O4. The reference "lesson of 2026-11-17, point 2" cannot be followed from the repository.** No file there records the lesson.
- **O5. The committed MANIFEST_SHA256.txt is stale at HEAD** (12 lines differ). This is expected before a release, and the run passes with `--write-manifest`.
- **O6. The close owes the Done records the validator asks for (28 violations on a copy with only the state set).** These are verifiedBy, overseenBy and approvedBy, a recorded transition, finishedAt, bridge-verified evidence, lastAuditedAt, and the closing of every planned task.

## Verdict

**NOT CLOSEABLE.** Both acceptance criteria hold on these runs, and every DoD4 criterion that can be checked before Done holds. But ruling IP-R13 also requires that no false claim stands, and three defects with false claims stand (D1 to D3). The most important is D1: the D10 probe passes for a reason other than the one its design, its verification report and the gate's own description give. Repairing D1 (a VERSION.txt in the scratch span and a check for the G194 verdict) and correcting the three sentences would make the box closeable. O1 to O6 go to the retrospective.
