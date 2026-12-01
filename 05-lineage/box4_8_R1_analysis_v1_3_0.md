# Box 8, defect R1 — analysis: what each of Lineage 4's 28 objectives counts, and which records show it

IPage, Lineage 4 (Governance), box 8, analysis task of defect R1. Version 1.3.0, 2026-12-01 (earlier versions in git history). This whole analysis is a dated account of the state at 07:35 UTC, before the stage revision of ruling IP-R15: its present tense, from section 1's "What is measured today" on, is that moment's present. Sections 3 and 4 add dated notes where the state has changed since; section 5 carries the corrections of the box's reviews.
Read on the register `05-lineage/interactive_page_lineage_abox_v0_75_0.ttl` (branch lineage4-work), with BRSF 5.5.42 vendored in `packages/backlog-roadmap-framework-v5_5_42/`.

## 1. What is measured today, and why it must change

Each of the 28 objectives stores a shell command in `backlog:hasMeasurementQuery`: `python3 05-lineage/measure_governance_v1_1_0.py --metric KEY`. That script is IPage's own. It reads files, git history, the BRSF clone and the release gate's probe runs. The lineage's Definition of Done forbids measuring with a package's own script, and BRSF's measurement runner (`backlog_run_measures_v1_1_0.py`) refuses every one of the 28 stored queries because none is a SPARQL SELECT. BRSF's answer of release 5.5.23 says a fact held in a file is first recorded as completion evidence (path and content hash, checked by the evidence bridge) and then counted by a query over those records.

Every objective counts what is still missing; every target is 0 (direction: decrease). The tree, from the script's own header and the objectives' `prov:wasDerivedFrom` links: Mission = Execution + Handovers + Lifecycle + Roadmap; Execution = A_Phases + A_Planning + A_Artifacts + X_Order + X_Rules + X_Monitor + X_Deploy.

## 2. The 28 objectives, grouped by where their facts live

### 2.1 Release-gate deliverables (14 objectives): facts in the register

| Objective | Unit | What the script counts | Register facts that show the same condition |
|---|---|---|---|
| X_Rules | check | D10 not met | deliverable D10; its story D10 |
| X_Order | check | D8 not met | D8; story D8 |
| X_Trace | check | D11 not met | D11; story D11 |
| X_Monitor | check | D12 not met, plus its route to correction not met (2 units, both D12) | D12; story D12 (its criterion holds both checks) |
| X_Packages | check | D13 not met | D13; story D13 |
| X_Sprints | check | D14 not met | D14; story D14 |
| X_Tasks | check | D15 not met | D15; story D15 |
| X_Done | check | D16 not met | D16; story D16 |
| X_Review | check | D17 not met | D17; story D17 |
| X_TimeBox | check | D18 not met | D18; story D18 |
| X_Deploy | check | D19 not met | D19; story D19 |
| A_Phases | check | D7 + X_Done + X_Review | D7, D16, D17 |
| A_Planning | check | D9 + X_Packages + X_Sprints + X_TimeBox | D9, D13, D14, D18 |
| A_Artifacts | check | X_Tasks + X_Trace | D15, D11 |
| Execution | check | the seven above | D7–D19 with D12 counted twice |

The script calls a gate deliverable "met" when a probe register `05-lineage/probes/probe_<Dn>_*.ttl` exists and the release gate exits 2 on it. In the register the same condition is the story that satisfies the deliverable being Done. A story of Lineage 4 is Done only when its acceptance criterion holds on the release that carries it (each gate story's criterion asks for the planted-fault probe) and every criterion of the Definition of Done holds (evidence exists, a verifier who did not build it reproduced it). Read this way, a deliverable is met when at least one story that is not Cancelled satisfies it and every such story is Done (a Cancelled story is not counted). Epics also carry `satisfiesDeliverable` (for example Epic4_X_Enforcement on D10); an epic is Done only when its stories are, so stories alone decide. The repairs R1–R3 are typed as stories too, so D10 is met only when D10 and R2 are Done; R3, withdrawn (Cancelled) later the same day, is not counted.

Difference from the script: the script re-runs the probe at every reading, so a gate that later stops refusing would read again as not met. A Done story does not move back by itself. No re-check of a met gate deliverable exists today (corrected in 1.1.0, see section 5).

### 2.2 Hand-overs (5 objectives): facts in the register, settled in box 1

| Objective | Unit | What the script counts | Register facts |
|---|---|---|---|
| H_Epic | hand-over | D1 not met: the epic-closure hand-over is not in BRSF's inbox, or a copy is left in IPage's pending folder | D1; story D1 (Done in box 1) |
| H_Archive | hand-over | D2 not met: the archive-tool hand-over is not in BRSF's inbox | D2; story D2 (Done) |
| H_ProfileFormat | hand-over | D3 not met: still in IPage's pending, or not settled | D3; story D3 (Done) |
| H_PageVersion | hand-over | D4 not met: as D3 | D4; story D4 (Done) |
| Handovers | hand-over | the four above | D1–D4 |

The script lists folder names. The register holds the same fact as the Done stories D1–D4, each verified in box 1 by an independent reviewer who read the folders. A later change to the folders would be a new event. It is governed by the lineage's work paths, which cover the accepted, deferred and rejected folders and the log; the pending folder is left ungoverned on purpose.

### 2.3 Lifecycle, Roadmap, Mission (3 objectives): facts in the register

| Objective | Unit | Script | Register facts |
|---|---|---|---|
| Lifecycle | lineage | D5 not met (Lineage 2 not archived in the live register and the archive) + every lineage of the live register whose status is Achieved or Abandoned | D5, story D5 (Done); `hasLineageStatus` of every Lineage |
| Roadmap | deliverable | 1 when no lineage is at Opened with an ordinal above 4 and a mission | `hasLineageStatus`, `lineageOrdinal`, `lineageForMission` |
| Mission | deliverable | Handovers + Lifecycle + Roadmap + Execution | its metric's label: deliverables of the Governance lineage's scope not met; `Scope4 requiresDeliverable` |

Mission's label says "deliverables of the scope not met", while the script sums its children's figures. The sum counts D12 twice (through X_Monitor) and adds the count of held lineages, so the two readings differ. A query over `requiresDeliverable` reads what the label says. Since 2026-12-01 the scope holds 20 deliverables (Del4_R1 added through the scope change of the replanning). So the first native reading is not comparable with the last recorded one, 14, taken on 19 deliverables by the script's sum. The design's table states both readings (design, section 2).

### 2.4 Branches (1 objective): facts in the register

The script counts the lineage's work items (epic, story, feature, task, execution task, bug, spike) that serve no deliverable of the scope, neither through a parent (`hasParentItem`, or an item that `decomposesInto` it) nor through anything they decompose into. Every fact is in the register; SPARQL property paths read both directions. One difference: the script's item types leave out Defect. The repairs are typed as stories too, so they are counted.

### 2.5 Conformance and containment (4 objectives): facts in files and in git

| Objective | Unit | Script | Where the fact lives |
|---|---|---|---|
| Conf | violation | violations of BRSF's validator on the register, plus live lineages not holding clean under `--validate-lineage` | the validator's output: not in the register |
| Contained | file | files changed since Lineage 4 opened (`git diff dcb3e70`) outside 03-tooling/, 04-documentation/, 05-lineage/, 07-handover-inbox/, README.md, VERSION.txt, MANIFEST_SHA256.txt | git: not in the register |
| Product | file | files changed since it opened under the ontology, shapes, page measure, default format, or the page-measurement scripts | git: not in the register |
| Outside | file | files of the Ontologies monorepo changed since 2026-11-08T13:05Z by commits whose message names IPage, other than inbox files | the monorepo's git history: not in the register |

These four need a record first. BRSF offers three:
- `ControlRun` (`runOfActivity`, `ranAt`, `hasRunResult`) for one run of a planned control, such as the validator at a release.
- `ArtifactEvidence` (`hasArtifactPath`, `hasArtifactSHA`), the completion evidence the evidence bridge checks.
- `RemoteCommit` (`touchesPath`), a commit and the paths it touched; its definition binds it to a fetch-time loader, so it does not fit here.

The design task chooses among them.

## 3. How a released objective takes a new query

At the time of this analysis it could not. Each objective's `hasMeasurementQuery` is in the published register (main, IPage 1.19.5).
- Rewriting it is refused at the box close: `committed_lost` in `backlog_box_step_v3_11_0.py`, and `hasMeasurementQuery` is not exempt.
- Appending a second query makes `backlog_run_measures` refuse the objective, since it runs none of two.
- BRSF has no record that supersedes a query or an objective.

The obstacle is raised in the register (refusal by a rule, blocking R1). The route is asked of BRSF in the hand-over `HANDOVER_ipage_to_backlog-roadmap-framework_a-released-objective-cannot-take-a-new-measurement-query_v1_0_0.md` (Ontologies commit 4be4a43a). The design proceeds so the queries are ready to append once the route exists. (Dated note: the hand-over was withdrawn at 08:14 UTC the same day, Ontologies commit d604f795. The route taken was Lineage 4's own: the fourth stage revision of ruling IP-R15, which gave the rebuilt objectives these queries; see the design, section 4.)

## 4. Summary
- 24 of the 28 objectives can be read from records the register already holds: the 14 gate objectives, the 5 hand-over objectives, Lifecycle, Roadmap, Mission and Branches, with D12 weighted twice for X_Monitor and Execution.
- 4 (Conf, Contained, Product, Outside) need run or file records first.
- Two readings change meaning and are stated, not hidden: Mission counts the scope's deliverables as its label says, and a gate deliverable is read from its Done story, not a fresh probe run.
- At the time of this analysis, the build was blocked until a way existed to give a released objective a new query; it was then done by the stage revision of ruling IP-R15.

## 5. Correction (1.1.0, after the box's independent review)

Version 1.0.0 said, in section 2.1, that "the release check runs the probes at every release". That is false. No version of IPage's release check runs probes, and the folder `05-lineage/probes/` does not exist. The probes are what the gate stories D7–D19 are to build.

So a gate objective read from its Done story has no later re-check: a gate that stopped refusing its fault would still read as met. This limit holds until the gate stories put their probes in the release check. It goes to the box's retrospective as a finding, so that each gate story's criterion asks for its probe to run at every release.
