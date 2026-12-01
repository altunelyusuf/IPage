# Third independent review of box 2 of Lineage 4 (pcl:It4_2): stories D7 and D10

Started: 2026-12-01T14:15:37Z (UTC, `date -u +%FT%TZ`). Reviewer: Claude Opus 5.5 (claude-opus-5-5). I did not build this box. I wrote neither of the first two reviews.

I reviewed HEAD 0ee9544 on branch lineage4-work. The framework is the vendored copy 5.5.42, and the archive is `interactive_page_lineage_abox_archive_v1_2_0.ttl`.
- Every run was on a clean clone in /tmp/rv3x_1796134548, made with `git clone -b lineage4-work /home/claude/ipage`.
- The five `IPage-v*` tags were copied into each clone with `git tag -f NAME HASH`. They are 1.4.0 and 1.19.3 to 1.19.6.
- The register R is `05-lineage/interactive_page_lineage_abox_v0_75_0.ttl`, sha256 61b3f4b3…. This is the same file the second review read.
- I changed no file other than this one.

## 0. Are N1 and N2 repaired?

**N1 is repaired.** The D7 analysis's last paragraph is now "What the gate lacked before this box". It reads: "Release check 1.4.0, released in 1.19.6, did not run this check … step 8 of release check 1.5.0 carries it (commit 42bce0e)." Git confirms every part:
- `git show IPage-v1.19.6:03-tooling/release_check_v1_4_0.py | grep -c -E "order_check|release_item"` gives `0`.
- Commit 42bce0e renames release_check_v1_4_0.py to release_check_v1_5_0.py and adds the probe.
- IPage-v1.19.6 is an ancestor of HEAD.

**N2 is repaired.** Step 9 now adds a folder for each path that a live lineage governs, read from its `backlog:governsWorkPath` records. A lineage is live here when its status is neither Archived nor Closed, and the folder added is the path's top folder. Lineage 4 governs four paths in `07-handover-inbox` (register line 4627).

I planted a release that changes only a governed path of the inbox. The verification used `HANDOVER_LOG.md`; I used a different path. In copy `ric1`:
- I tagged HEAD as `IPage-v1.19.7`.
- I added one commit holding a new file `07-handover-inbox/accepted/RV3_note_v1_0_0.md`, VERSION.txt set to 1.19.8, and `CHANGELOG_v1_19_8.md` whose line is `**Unplanned work:** None`.

The release check refused the release:
```
FAIL the framework's release item check passes from IPage-v1.19.7 -- VERDICT : FAIL -- unplanned work must cite the Owner ruling ...; a bare declaration is development outside the backlog
RELEASE CHECK: FAIL      (exit 1)
```
For comparison, I ran the framework's release item check directly on the same span with the old folder list (without the inbox). It passes, with `governed files changed: 0` and `VERDICT : PASS -- no governed file changed since baseline`. With the inbox in the list it gives `governed files changed: 1` and `VERDICT : FAIL ... (G194)`. So the repair is what turns this release into a FAIL.

## 1. The release check on a clean clone of HEAD

```
ONTOLOGIES_ROOT=/home/claude/ontologies python3 03-tooling/release_check_v1_5_0.py --write-manifest     (2m43s, exit 0)
PASS every live lineage reads in order under the framework's order check -- VERDICT : PASS — every live lineage's chain is witnessed in order, ...
PASS the order check refuses the planted probe of story D7 -- exit 2
PASS the framework's release item check passes from IPage-v1.19.5 -- VERDICT : PASS -- real item movement found in this span
PASS the release item check refuses the planted span of story D10 as a bare declaration -- VERDICT : FAIL -- unplanned work must cite ... a bare declaration ...
RELEASE CHECK: PASS
```
The run printed 19 check lines, and all of them are PASS. **There is no FAIL line.** The only "FAIL" in the output is the quoted refusal inside the PASS line for the D10 probe.

## 2. My own planted faults

| Copy | What I planted | Result |
|---|---|---|
| `ford`: order fault in a live lineage | I added a live lineage `pcl:RvL9` in five commits: Mission, Scope, Goal, then **Backlog before Objective**. A sixth commit records each output's real hash and the Backlog output's link to the Objective output it consumes. This is the probe's own kind of fault, but placed in the real register and witnessed by git. The reports used other faults: an item placed before the outputs, Scope before Mission, and a closing commit written in words. | The order check gives `RvL9 BYPASS ... Stage_Backlog output first appears (93c54b2) before Stage_Objective's (1d514c8)`, exit 2. The release check prints `FAIL every live lineage reads in order under the framework's order check -- VERDICT : FAIL — a live lineage is bypassed ...`, then `RELEASE CHECK: FAIL`, exit 1. Steps 4 and 5 also fail on RvL9, because my lineage lacks records the shapes require. |
| `pr`: order fault in the probe | I set the probe lineage to `backlog:lineageArchived true` and left everything else as it was. The reports used a different fault: they put the probe in order. | The order check on the probe gives `VERDICT : NOT VERIFIABLE — no non-archived lineage carries stage outputs`, exit 0. The release check prints `FAIL the order check refuses the planted probe of story D7 -- exit 0`, then `RELEASE CHECK: FAIL`, exit 1. |
| `ric2`: release item fault | I tagged HEAD as `IPage-v1.19.7`. Then I made one commit that appends a comment to `08-default-format/default_page_format_v1_0_0.html`, sets VERSION.txt to 1.19.8 and adds a changelog with `**Unplanned work:** None`. No item moved. The reports changed a tool file, the shapes, 06-page-measure and the inbox log, but never 08-default-format. | `FAIL the framework's release item check passes from IPage-v1.19.7 -- VERDICT : FAIL -- unplanned work must cite the Owner ruling ...; a bare declaration ...`, then `RELEASE CHECK: FAIL`, exit 1. |
| `ric1`: release item fault in the inbox | Described in item 0. | FAIL, exit 1. |
| `ford_unw`: a variant of `ford` | The same five commits, except that the Backlog output names its Objective output (`consumesOutput`) in its own commit, before that output is written. | The order check gives `RvL9 UNWITNESSED`, exit 0, so step 8 prints PASS. The release check still fails, but only through steps 4 and 5. See observation P1. |

## 3. Claims in the six artifacts and in the description of steps 8 and 9

I read every sentence against the code, the register and git at HEAD.

**The description of steps 8 and 9 is true.**
- The exit codes are right: 0 for the register, 2 for the probe.
- The newest probe file and the newest witness file are used, and a missing probe fails.
- The baseline is found with `tag --merged HEAD`, leaving out the version being released, and a missing tag fails.
- VERSION.txt is written in the scratch span.
- The step requires the bare-declaration verdict; the tool itself prints "(G194)".
- The new sentence, "the top folder of every path a live lineage governs … so the handover inbox Lineage 4 governs is counted", matches the code. "Live" means no status of LS_Archived or LS_Closed. Lineages 2 and 3 carry LS_Archived in the live register, and Lineage 4 is LS_InProgress.

**The D7 analysis is true.**
- **The causes.** The register's root-cause text on `pcl:Byp4_1` gives 1.16.0 and 1.17.0 against 1.18.0, and says the commits were named in words.
- **The route.** The answer "Restart from Mission (Recommended)" is in the `rulingSource` of `pcl:Ruling_IP16`. The rebuilt outputs are in commits 6983ec4 to 3767841. The register has 73 `preLineageItem true` records.
- **The reading.** The order check prints `Lineage04 ORDERED outputs=5 items=73 backlog_output=9e40dd9 restart=e25c8cb` at HEAD.
- **The repaired last paragraph** is true (item 0).

**The D7 design is true.**
- The step 8 code matches. So do the probe's commits c4 and c5, and its use of `--witness`.
- Box 8's finding is on line 99 of `box4_8_R1_analysis_v1_3_0.md`.
- The stored query of A_Phases sums deliverables D7, D16 and D17. Their labels are the order check, closing by the Definition of Done, and the review with carry-over. The query reads 3 now and 2 with both stories Done.

**The D7 verification is true as a dated account.** It says "All runs are at commit aa8c31b". My runs at HEAD reproduce §1, §2 and §5. I count 19 check lines, which matches §1. My `pr` and `ford` faults are consistent with §3 and §4.

**The D10 analysis is true.**
- The tool versions are right: release item check 1.9.0, framework 5.5.42.
- The call form matches line 23 of `LINEAGE_PRACTICE_GUIDE_v1_2_0.md` in the Ontologies clone.
- The baseline rule matches the code.
- The folder list matches the code and register line 4627.
- The lineage census is right. Lineages 2 and 3 are both Archived (and Abandoned), and Lineage 4 is the only live one. These are the three lineages that step 4 audits.
- "What the gate lacked" is dated as a past state. The changelogs of 1.19.4 (line 19) and 1.19.5 (line 13) back it.

**The D10 design is true.**
- In step 9.1, the folders are read from the register at each run.
- Step 9.2 is right on every point:
  - the scratch repository holds a copy of the register and one tool file;
  - the base is tagged `IPage-v0.0.1`;
  - VERSION.txt names 0.0.2;
  - the changelog line is "None.";
  - the step requires a bare-declaration verdict;
  - the scratch repository is removed afterwards.
- The X_Rules claim is right. The query sums deliverable D10 only, and it reads 1 now and 0 with both stories Done.

**The D10 verification is true as a dated account.**
- My HEAD run gives the same lines as its §1.
- Line 26 is true today: VERSION.txt is still 1.19.6, so the baseline is IPage-v1.19.5.
- §3b agrees with my `ric1` plant.

**False today: none found.**

## 4. The criteria, with my own runs

```
backlog_validate_v1_22_0.py R                              -> results : 0 Violation, 252 Warning, 0 Info ; VERDICT : CONFORMANT ; exit 0
backlog_validate_v1_22_0.py --validate-lineage Lineage04 R -> counts : 0 Violation, 197 Warning, 0 Info ; holds clean under CURRENT, live shapes ; exit 0
backlog_lineage_order_check_v1_25_0.py R                   -> Lineage04 ORDERED outputs=5 items=73 ... ; VERDICT : PASS ; exit 0
backlog_run_measures_v1_1_0.py R --archive 05-lineage/archive/interactive_page_lineage_abox_archive_v1_2_0.ttl --objective ...   (item 5)
```

**AC4_D7_2 holds.**
- The release check runs the order check, and it fails when a live lineage is out of order (`ford`).
- Lineage 4 reads ORDERED. That reading rests on the IP-R16 restart.
- The probe runs at every release and is refused. A broken probe fails the step (`pr`).
- A_Phases falls from 3 to 2 when the story is Done.
- The verification report exists and is named by `satisfiedByArtifact`.

**AC4_D10_2 holds.**
- Step 4 validates Lineage 4, the only live lineage, and it validates the planted RvL9 too (`ford`: `FAIL RvL9 holds clean`).
- The release item check runs from the newest earlier tag against the changelog.
- The release check fails when either check fails (`ric1`, `ric2`).
- The planted span is refused for its bare "None".
- X_Rules reads 1 now and 0 when the story is Done.
- The report exists.

**DoD4 holds for each story, except for the records the close still owes.**

I ran the stored ASK queries of DoD4_1 to DoD4_7 with rdflib on R and on a copy with both stories set Done (sha256 07616fa3…):
```
base DoD4_1=False DoD4_2=False DoD4_3=False DoD4_4=False DoD4_5=False DoD4_6=False DoD4_7=False
done DoD4_1=True  DoD4_2=True  DoD4_3=False DoD4_4=False DoD4_5=False DoD4_6=False DoD4_7=False
```
- On the Done copy, DoD4_1 and DoD4_2 answer true only because Story4_D7_2 and Story4_D10_2 have no `hasEvidence` and no `verifiedBy` yet. I listed the subjects to confirm this. These records are written at the close.
- DoD4_3 to DoD4_7 hold:
  - the refinements are dated 12:45:15, before the box opened;
  - each story's plan has a verification task and a validation task;
  - both acceptance criteria name their artifact;
  - neither criterion is measured by IPage's own script.
- DoD4_8 holds now: 0 Violation. On the Done copy the validator reports `28 Violation, 255 Warning`. These are the missing Done records, the same set the earlier reviews found.
- DoD4_9 holds: `RELEASE CHECK: PASS` (item 1).

## 5. The readings (framework runner, `--archive 05-lineage/archive/interactive_page_lineage_abox_archive_v1_2_0.ttl`)

| Objective | Register as it is (sha256 61b3f4b3…) | Copy with both stories Done (sha256 07616fa3…) |
|---|---|---|
| pcl:Obj4v2_A_Phases | 3 | 2 |
| pcl:Obj4v2_X_Rules | 1 | 0 |
| pcl:Obj4v2_Execution | 14 | 12 |
| pcl:Obj4v2_Mission | 14 | 12 |

## Defects

None. Both acceptance criteria hold on my runs, and every DoD4 criterion that can be checked before Done holds. I found no false claim.

## Observations

- **P1. Step 8 does not catch one kind of disorder: a Backlog output that names its Objective output before that output exists.**
  - In `ford_unw`, the Backlog output, written before the Objective output, names it in its own commit. The order check's first-appearance witness then puts both outputs in one commit and reads `UNWITNESSED`, exit 0. Step 8 prints PASS.
  - This is the framework's documented advisory (G18): one commit cannot be ordered. It is not a fault in IPage's gate.
  - In my plant the release still failed, but only through steps 4 and 5, because my lineage was incomplete. For the retrospective: a complete lineage with this disorder could pass. This is worth raising with the framework if its order check should compare the closing commits recorded in `closedAtCommit`, not only first appearances.
- **P2. The second review's O6 still stands.** The step 9 probe is a fixed scratch span that changes `03-tooling`. It does not exercise the governed-folder list read from the register, so a lineage path that the folder reading misses would go unnoticed. One example is a path whose top folder holds a wildcard, which the code skips.
- **P3. Earlier observations that still stand.**
  - The order check does not detect a missing stage (first review O1).
  - The probe lineage is a "Delivery lineage" by its label only (O2).
  - The committed MANIFEST_SHA256.txt is out of date before a release (O4).
  - The close owes the Done records named in item 4 (O5).

## Verdict

**CLOSEABLE.** N1 and N2 are repaired, and I confirmed each with evidence. The release check passes on a clean clone of HEAD with no FAIL line. Each of my planted faults makes it fail: a live lineage out of order, an archived probe, an inbox-only release and a default-format release. Both acceptance criteria hold, DoD4 holds except for the Done records owed at the close, and no false claim stands. P1 to P3 go to the retrospective under IP-R13.
