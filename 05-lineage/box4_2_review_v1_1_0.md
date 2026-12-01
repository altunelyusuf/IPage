# Second independent review of box 2 of Lineage 4 (pcl:It4_2): stories D7 and D10

Started: 2026-12-01T13:56:19Z (UTC, `date -u +%FT%TZ`). Reviewer: Claude Opus 5.5 (claude-opus-5-5). I did not build this box, and I did not write the first review.
I reviewed HEAD ef437ee on branch lineage4-work, using the vendored framework 5.5.42 and the archive `interactive_page_lineage_abox_archive_v1_2_0.ttl`.
All runs were in clean clones under /tmp/rv2. Into each clone I copied the five `IPage-v*` tags with `git tag -f NAME HASH`. The tags are 1.4.0 and 1.19.3 to 1.19.6.
I changed no file other than this one.

## 0. Are the first review's defects repaired?

- **D1 (the planted span of D10 did not test the bare "None") is repaired.** Step 9 now writes `VERSION.txt` = 0.0.2 in the scratch span, at line 308 of `release_check_v1_5_0.py`. The step now passes only when the verdict contains "bare declaration".
  - On HEAD the verdict is `PASS ... as a bare declaration -- VERDICT : FAIL -- unplanned work must cite the Owner ruling ...; a bare declaration is development outside the backlog`.
  - **Fault planted back.** In /tmp/rv2/d1 I deleted the VERSION.txt line with `sed`. The release check then printed:
    ```
    FAIL the release item check refuses the planted span of story D10 as a bare declaration -- VERDICT : FAIL -- governed files changed, no item moved, no unplanned-work declared
    RELEASE CHECK: FAIL      (exit 1)
    ```
  - The D10 design (step 9.2), the D10 verification (§1, §3, §3a) and the description of step 9 now match the code.
- **D2 is repaired.** The D10 analysis now reads "Lineage 2 and 3, both archived, and Lineage 4, the only live one". The register agrees: lines 1575 and 1582 give `LS_Archived`, and line 4336 gives Lineage04 as `LS_InProgress`.
- **D3 is repaired.** The D10 analysis now says the release item check ran at 1.19.4 and 1.19.5 outside the release check, and that release check 1.4.0 (in 1.19.6) does not call it.
  - The changelogs confirm the first part: CHANGELOG_v1_19_4.md line 19 and CHANGELOG_v1_19_5.md line 13.
  - The tagged code confirms the second: `git show IPage-v1.19.6:03-tooling/release_check_v1_4_0.py | grep -c release_item_check` gives 0.
  - The unrecorded lesson reference that observation O4 named has been removed.

## 1. The release check on a clean clone of HEAD

```
git clone -b lineage4-work /home/claude/ipage /tmp/rv2/c ; git tag -f ... (5 tags)
ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_5_0.py --write-manifest     (2m12s, exit 0)
PASS every live lineage reads in order under the framework's order check -- VERDICT : PASS — every live lineage's chain is witnessed in order, ...
PASS the order check refuses the planted probe of story D7 -- exit 2
PASS the framework's release item check passes from IPage-v1.19.5 -- VERDICT : PASS -- real item movement found in this span
PASS the release item check refuses the planted span of story D10 as a bare declaration -- VERDICT : FAIL -- unplanned work must cite ... a bare declaration ...
RELEASE CHECK: PASS
```
All 19 check lines print PASS, so **there is no FAIL line**. The only "FAIL" in the output is the quoted refusal inside the PASS line of the probe.

## 2. My own planted faults

| Copy | What I planted | Result |
|---|---|---|
| /tmp/rv2/ford: order fault in a live lineage | I added a new live lineage `pcl:RvL8` in five commits, with its **Scope output committed before its Mission output**. Goal, Objective and Backlog follow in order. A sixth commit records each output's real hash as its `closedAtCommit`. The first review planted an item before the outputs; this fault is a disorder among the stages themselves. | Order check: `RvL8 BYPASS outputs=5 items=0`, with `Stage_Scope output first appears (81a6414) before Stage_Mission's (36a9b54)`, exit 2. Release check: `FAIL every live lineage reads in order under the framework's order check -- VERDICT : FAIL — a live lineage is bypassed ...`. Steps 4 and 5 also fail on RvL8. Result: `RELEASE CHECK: FAIL`, exit 1. |
| /tmp/rv2/pr: order fault in the probe | I put the probe's witness in order (Objective at c4, Backlog at c5). This is the same fault as D7 verification §4; I repeated it only to confirm. | `L5 ORDERED`, exit 0. The step requires exit 2, so it would fail. |
| /tmp/rv2/fric: release item fault | HEAD tagged `IPage-v1.19.7`. Then one commit that appends a line to `02-shacl-safeguards/interactive_page_ontology_shacl_v1_3_0.ttl`, appends a **comment only** to the register (a register edit with no item moved), sets VERSION.txt to 1.19.8 and adds `CHANGELOG_v1_19_8.md` with `**Unplanned work:** None`. The reports changed a tool file or 06-page-measure; this fault changes the shapes folder and touches the register without moving an item. | `FAIL the framework's release item check passes from IPage-v1.19.7 -- VERDICT : FAIL -- unplanned work must cite the Owner ruling ...; a bare declaration is development outside the backlog`, then `RELEASE CHECK: FAIL`, exit 1. |
| /tmp/rv2/hb: release item gap | The same kind of span, but the governed change is in `07-handover-inbox/HANDOVER_LOG.md` only, with an unplanned-work line of "None". I ran the release item check directly, with the release check's exact arguments. | `governed files changed: 0` and `VERDICT : PASS -- no governed file changed since baseline`, exit 0. When `07-handover-inbox` is added to `--governed`: `VERDICT : FAIL -- ... bare declaration ... (G194)`. See defect N2. |

## 3. Claims in the six artifacts and in the description of steps 8 and 9

**Checked and true today:**
- **Description of steps 8 and 9.** Exit codes, newest probe and witness files, a missing probe fails, the baseline is `tag --merged HEAD` excluding the version being released, a missing tag fails, VERSION.txt is in the scratch span, and the bare-declaration verdict is required. The tool itself prints "(G194)".
- **The v1.5.0 paragraph.** The "(1.5.0)" mark in the 1.4.0 paragraph is present. O3's ordering of the paragraphs is fixed.
- **D7 analysis, causes and route.** The causes match the root cause recorded on `pcl:Byp4_1` (1.16.0/1.17.0 against 1.18.0; commits named in words). The order check's tag and hash rule matches its v1.20.0 note. The restart runs one stage per commit, each followed by a hash commit (6983ec4 to 3767841). The earlier items are kept with `preLineageItem true`.
- **D7 analysis, readings.** The order check still reads `Lineage04 ORDERED outputs=5 items=73 backlog_output=9e40dd9 restart=e25c8cb` at HEAD. The nine PLANNED_LATE lines do not change the verdict.
- **D7 design.** Every claim holds:
  - Probe c4/c5 and `--witness`.
  - Box 8's finding: box4_8_R1_analysis_v1_3_0.md line 99.
  - A_Phases is the three deliverables D7, D16 and D17, and it falls by one.
- **D7 verification.** §1 and §2 reproduce at HEAD. I reran §3 at HEAD: setting `closedAtCommit` to "release 9" gives `Lineage04 WITNESS_BROKEN`, exit 2. §4 reproduces (table above). §5 matches item 5.
- **D10 analysis.** These claims hold: the call form, against LINEAGE_PRACTICE_GUIDE_v1_2_0.md line 23; the local tags, against CHANGELOG 1.19.5; and the validator part and "what the gate lacked", as repaired.
- **D10 design, step 9.** It matches the code. Its X_Rules claim (deliverable D10 only, reads 0 when Done) matches the query and my readings.
- **D10 verification.** §1 matches my run. I reran §2 at HEAD: adding a second state, Done, to Story4_D7_2 gives `15 Violation, 198 Warning`. §3 and §3a are dated runs consistent with my own faults. Line 26 is true: IPage-v1.19.6 is an ancestor of HEAD.

**False today:**
- **N1. D7 analysis, the final paragraph, "What the gate still lacks.** Nothing in IPage's release check ran this check, so a later fault in the order would pass a release. Nor did any test show ..."
  - The heading states a present lack.
  - The paragraph is not dated as a past state. It is false at HEAD, and false even at aa8c31b, the commit the same document cites for its run: step 8 entered in 42bce0e, before aa8c31b.
  - The D10 analysis had the same kind of sentence repaired ("What the gate lacked ... release check 1.4.0 ... does not call it"); the D7 analysis was not repaired the same way.
- **N2. D10 analysis, "What IPage supplies": "`--governed 01-ontologies,02-shacl-safeguards,03-tooling,05-lineage,06-page-measure,08-default-format`: every folder whose files a story changes".**
  - `07-handover-inbox` is missing from the list. Lineage 4 governs that folder: register line 4627, `governsWorkPath "07-handover-inbox/accepted/**", ... "07-handover-inbox/HANDOVER_LOG.md"`.
  - Lineage 4's stories change it: box 1, Story4_D1, commit c3c8c07 "Box 1, D1: design and retirement of IPage's copy of its epic-closure hand-over", and e0eeed1 for D3 and D4.
  - The D10 design step 9.1 ("with the globs and folders of the analysis") and the code inherit the gap. The planted span in /tmp/rv2/hb passes the release item check (`governed files changed: 0`, PASS).

## 4. The criteria, with my own runs

```
backlog_validate_v1_22_0.py R                              -> results : 0 Violation, 252 Warning, 0 Info ; VERDICT : CONFORMANT ; exit 0
backlog_validate_v1_22_0.py --validate-lineage Lineage04 R -> counts : 0 Violation, 197 Warning, 0 Info ; holds clean under CURRENT, live shapes ; exit 0
backlog_lineage_order_check_v1_25_0.py R                   -> Lineage04 ORDERED outputs=5 items=73 ... ; VERDICT : PASS ; exit 0
backlog_run_measures_v1_1_0.py R --archive archive/..._v1_2_0.ttl --objective ...   (item 5)
```
R = `05-lineage/interactive_page_lineage_abox_v0_75_0.ttl`, sha256 61b3f4b3…

- **AC4_D7_2 holds.**
  - The release check runs the order check and fails on a live lineage out of order (ford).
  - Lineage 4 reads ORDERED, resting on the IP-R16 restart.
  - The probe runs at every release and is refused. A broken probe makes the step fail (pr).
  - A_Phases reads 3, and 2 with both stories Done (item 5).
  - The verification report exists.
- **AC4_D10_2 holds on its wording.**
  - Step 4 validates Lineage 4, the only live lineage. It also validates the archived Lineages 2 and 3.
  - The release item check runs from IPage-v1.19.5 against the changelog.
  - The release check fails when either check fails (fric; D10 verification §2 reproduced).
  - The planted span is refused for its bare "None" (item 0).
  - X_Rules reads 1, and 0 with both stories Done.
  - The report exists.
  - However, the release item check does not cover the handover inbox (N2).
- **DoD4, for each story.** I ran each stored ASK of DoD4_1 to DoD4_7 on a copy with both stories set Done:
  - DoD4_3 to DoD4_7 answer false, as they should. The refinements `Refine4_D7_2` and `Refine4_D10_2` are dated 12:45:15, before the box start of 12:49:07. Each `Plan_4_2_*` produces Verification and Validation tasks. Both acceptance criteria carry `satisfiedByArtifact`. Neither is measured with Tool_MeasureGovernance.
  - DoD4_1 (evidence) and DoD4_2 (verifier) answer **true**: the stories have no `hasEvidence` and no `verifiedBy` yet. On the register as it is, both answer false. These records are owed at the close.
  - DoD4_8 holds now (0 Violation). On the Done copy the validator gives `28 Violation, 255 Warning`, the same records the first review's O6 listed.
  - DoD4_9 holds (item 1).
  - All of these can hold at the close if the close writes its Done records.

## 5. The readings (framework runner, `--archive 05-lineage/archive/interactive_page_lineage_abox_archive_v1_2_0.ttl`)

| Objective | Register as it is (sha256 61b3f4b3…) | Copy with both stories Done (sha256 1037d227…) |
|---|---|---|
| pcl:Obj4v2_A_Phases | 3 | 2 |
| pcl:Obj4v2_X_Rules | 1 | 0 |
| pcl:Obj4v2_Execution | 14 | 12 |
| pcl:Obj4v2_Mission | 14 | 12 |

## Defects

- **N1: the D7 analysis states a present lack that is false.** Evidence:
  - `git log --oneline` puts 42bce0e ("release check 1.5.0 with the framework's order check ...") before aa8c31b.
  - The step 8 code is at lines 273 to 285 of `release_check_v1_5_0.py`.

  Remedy: date the paragraph as the state before release check 1.5.0, as the D10 analysis now does.
- **N2: the D10 analysis says the governed folders are "every folder whose files a story changes", but `07-handover-inbox` is missing.** Evidence:
  - The register's `governsWorkPath` for Lineage04 (line 4627).
  - Box 1's commit c3c8c07 for Story4_D1.
  - The planted inbox-only span with "None" passes the release item check with the release check's arguments (`governed files changed: 0`, `VERDICT : PASS`). It is refused (G194) once `07-handover-inbox` is in `--governed`.

  Remedy: either add `07-handover-inbox` to `--governed` in step 9 (and in the analysis and design), or correct the sentence and say why the inbox is left out.

## Observations

- **O1. The order check does not detect a missing stage.** This is the first review's O1 and it still stands. The criterion's "missing" stage is caught by steps 4 and 5, not by step 8.
- **O2. The probe lineage `ex:L5` is a "Delivery lineage" by label only.** It has no `backlog:hasLineageRole`. The first review's O2 still stands.
- **O3. "19 steps in all" in D7 verification §1 counts check lines.** The release check's description numbers nine checks. "19 check lines" would be exact.
- **O4. The committed MANIFEST_SHA256.txt is stale at HEAD.** It differs in 14 lines from the one `--write-manifest` writes. This is expected before a release.
- **O5. The close owes its Done records.** These are `hasEvidence`, `verifiedBy`, overseen and approved records, the transition, `finishedAt` and the closing of the tasks. On a copy with only the state set, there are 28 violations, and DoD4_1 and DoD4_2 answer true.
- **O6. The step 9 probe is a fixed scratch span.** It does not exercise IPage's real governed-folder list, so a folder missing from `--governed` (N2) is invisible to it. A probe whose change sits in each governed work path of the live lineage would catch this.

## Verdict

**NOT CLOSEABLE.** D1, D2 and D3 are repaired, both acceptance criteria hold on my runs, and every DoD4 criterion that can be checked before Done holds. But under IP-R13 no false claim may stand, and two do:
- N1: the D7 analysis's undated "still lacks".
- N2: the D10 analysis's "every folder whose files a story changes". This claim hides a real gap: an inbox-only change with an unplanned-work line of "None" passes the release item check.

Repairing N2 (the folder list, or the sentence) and N1 (one dated sentence) would make the box closeable. O1 to O6 go to the retrospective.
