# Box 8, defect R1 — design: the stored query of each of Lineage 4's 28 objectives

IPage, Lineage 4 (Governance), box 8, design task of defect R1. Version 1.0.0, 2026-12-01. It builds on the analysis `05-lineage/box4_8_R1_analysis_v1_0_0.md`.

## 1. Two shared rules

**A deliverable is met** when at least one story satisfies it and every story that satisfies it is Done. The repairs R1–R3 are typed as stories, so they count. Epics are not read, because their stories decide. As a SPARQL filter on `?d`:

```sparql
FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d }
      || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } )
```

**Weights.** A figure counts checks, and D12 carries two (the monitoring report and its route to correction), so each deliverable has a weight. The queries sum the weights of the deliverables not met, with `VALUES (?d ?w)`; an empty sum reads 0.

## 2. The 24 queries over register records

Each was run with BRSF's measurement runner (`backlog_run_measures_v1_1_0.py --objective`) on a scratch copy of the register in which the query stood in place of the shell command, together with the archive `interactive_page_lineage_abox_archive_v1_2_0.ttl`. The readings:

| Objective | Reading | Last recorded reading | Note |
|---|---|---|---|
| X_Rules, X_Order, X_Trace, X_Packages, X_Sprints, X_Tasks, X_Done, X_Review, X_TimeBox, X_Deploy | 1 each | 1 each (2026-11-09) | reproduces |
| X_Monitor | 2 | 2 | reproduces |
| A_Phases / A_Planning / A_Artifacts | 3 / 4 / 2 | 3 / 4 / 2 | reproduces |
| Execution | 14 | 14 | reproduces |
| H_Epic, H_Archive, H_ProfileFormat, H_PageVersion, Handovers | 0 each | 0 (box 1 close) | reproduces |
| Lifecycle | 0 | 0 (box 1 close) | reproduces; lineages set down (status Archived in the live register) are not counted, the runner reading the archive too |
| Roadmap | 1 | 1 (2026-11-09) | reproduces |
| Mission | 15 | 14 (box 1 close) | the scope grew to 20 deliverables on 2026-12-01 (Del4_R1); 20 − 5 met (D1–D5) = 15. The earlier figure was the script's sum of its children on 19 deliverables |
| Branches | 0 | 0 (2026-11-09) | reproduces |

Every query begins with the prefixes `PREFIX backlog: <http://example.org/backlog#> PREFIX pcl: <http://example.org/rdodi/page-conditions-lineage#>`; they are left out below.

**Obj4_X_Rules**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D10 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_X_Order**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D8 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_X_Trace**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D11 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_X_Monitor**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D12 2) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_X_Packages**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D13 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_X_Sprints**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D14 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_X_Tasks**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D15 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_X_Done**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D16 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_X_Review**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D17 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_X_TimeBox**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D18 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_X_Deploy**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D19 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_A_Phases**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D7 1) (pcl:Del4_D16 1) (pcl:Del4_D17 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_A_Planning**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D9 1) (pcl:Del4_D13 1) (pcl:Del4_D14 1) (pcl:Del4_D18 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_A_Artifacts**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D15 1) (pcl:Del4_D11 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_Execution**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D7 1) (pcl:Del4_D8 1) (pcl:Del4_D9 1) (pcl:Del4_D10 1) (pcl:Del4_D11 1) (pcl:Del4_D12 2) (pcl:Del4_D13 1) (pcl:Del4_D14 1) (pcl:Del4_D15 1) (pcl:Del4_D16 1) (pcl:Del4_D17 1) (pcl:Del4_D18 1) (pcl:Del4_D19 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_H_Epic**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D1 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_H_Archive**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D2 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_H_ProfileFormat**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D3 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_H_PageVersion**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D4 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_Handovers**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D1 1) (pcl:Del4_D2 1) (pcl:Del4_D3 1) (pcl:Del4_D4 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_Lifecycle**

```sparql
SELECT ((?a + ?b) AS ?n) WHERE { { SELECT (COUNT(?d) AS ?a) WHERE { VALUES ?d { pcl:Del4_D5 } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) } } { SELECT (COUNT(DISTINCT ?L) AS ?b) WHERE { OPTIONAL { ?L a backlog:Lineage ; backlog:hasLineageStatus ?st . FILTER (?st IN (backlog:LS_Achieved, backlog:LS_Abandoned)) FILTER NOT EXISTS { ?L backlog:hasLineageStatus backlog:LS_Archived } } } } }
```

**Obj4_Roadmap**

```sparql
SELECT (IF(?c > 0, 0, 1) AS ?n) WHERE { { SELECT (COUNT(DISTINCT ?L) AS ?c) WHERE { OPTIONAL { ?L a backlog:Lineage ; backlog:hasLineageStatus backlog:LS_Opened ; backlog:lineageOrdinal ?o ; backlog:lineageForMission ?m . FILTER (?o > 4) } } } }
```

**Obj4_Mission**

```sparql
SELECT (COUNT(DISTINCT ?d) AS ?n) WHERE { pcl:Scope4 backlog:requiresDeliverable ?d . FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } } ) }
```

**Obj4_Branches**

```sparql
SELECT (COUNT(DISTINCT ?i) AS ?n) WHERE { ?i backlog:belongsToLineage pcl:Lineage04 ; a ?t . VALUES ?t { backlog:Epic backlog:Story backlog:Feature backlog:Task backlog:ExecutionTask backlog:Bug backlog:Spike } FILTER NOT EXISTS { ?i (backlog:hasParentItem|^backlog:decomposesInto)*/backlog:satisfiesDeliverable ?d1 . ?d1 backlog:deliverableForArea ?a1 } FILTER NOT EXISTS { ?i backlog:decomposesInto+/backlog:satisfiesDeliverable ?d2 . ?d2 backlog:deliverableForArea ?a2 } }
```

## 3. The four objectives whose facts live outside the register

Each release records the facts first, and the query counts records. This is BRSF's pattern: a fact held in a file is recorded as completion evidence, with its path and content hash checked by the evidence bridge, and then counted by a query over those records. The release check (defect R2's integration) writes the records. It decides nothing itself: it lists, and the query counts.

- **The run.** At each release the release check records one `backlog:ControlRun` per control: `runOfActivity` one of four planned `backlog:ControlActivity` individuals (validate, containment, product, outside), `ranAt` the release time, and `hasRunResult` in words.
- **Conf.** The run saves the validator's full output as a file under `05-lineage/release_facts/` and records it as `backlog:ArtifactEvidence` with path and SHA-256, linked from the run by `backlog:hasEvidence`. The finding becomes one record per violation and one per live lineage not holding clean, each an `ArtifactEvidence` of the saved output with `rdfs:label` naming the violation or the lineage. The query counts the records of the latest validate run.
- **Contained, Product, Outside.** The run records one `ArtifactEvidence` per path changed since Lineage 4 opened (for Outside: per monorepo path changed by an IPage commit since 2026-11-08T13:05Z). Each record carries `hasArtifactPath` and, for a file that exists, `hasArtifactSHA256`. A deleted path carries no hash; the bridge reports it unverified, and it is still counted as a change. The query filters the paths by the places as data written into the query (`STRSTARTS`), so the places are visible and re-checkable rather than buried in a script.
- **Places of Contained (finding of this design).** The places the script allows are 03-tooling/, 04-documentation/, 05-lineage/, 07-handover-inbox/, README.md, VERSION.txt and MANIFEST_SHA256.txt. They leave out the vendored framework (packages/backlog-roadmap-framework-v5_5_42/, 303 files, IPage 1.19.4) and the work guard's five files (IPage 1.19.5). Both were made under the Owner's ruling IP-R11, so today the figure reads 308. It went out unread in two releases. The obstacle is recorded in the register (refusal by a rule, box 8). The query's places add `packages/backlog-roadmap-framework-v` and the five guard files, on the ground of IP-R11, through change management when R1's queries are appended.

## 4. How the queries enter the register

Not yet possible: a released objective cannot take a new measurement query (analysis, section 3; obstacle raised; proposal to BRSF filed). When BRSF provides the route, the build appends, per objective, the query above in the form that route defines. Nothing committed is edited.

## 5. Models

No UML model is produced. The design's subject is the queries and the record kinds, all of them BRSF's own classes; it adds no class of its own.
