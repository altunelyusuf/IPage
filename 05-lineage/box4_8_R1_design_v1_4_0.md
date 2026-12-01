# Box 8, defect R1 — design: the stored query of each of Lineage 4's 28 objectives

IPage, Lineage 4 (Governance), box 8, design task of defect R1. Version 1.4.0, 2026-12-01 (earlier versions in git history). 1.4.0 corrects which first-run facts carry hashes (box 8's eighth review); 1.3.0 followed the seventh review: the rule for a met deliverable and its filter block now leave Cancelled stories out, as the stored queries do. It builds on the analysis `05-lineage/box4_8_R1_analysis_v1_3_0.md`. 1.1.0 follows box 8's fifth independent review: sections 3 and 4 describe what was built, and section 2's queries are those the rebuilt objectives carry (a cancelled story no longer counts).

## 1. Two shared rules

**A deliverable is met** when at least one story that is not Cancelled satisfies it and every such story is Done; a Cancelled story is not counted. The repairs R1–R3 are typed as stories, so R1 and R2 count; R3, Cancelled, does not. Epics are not read, because their stories decide. As a SPARQL filter on `?d`:

```sparql
FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } }
      || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } )
```

**Weights.** A figure counts checks, and D12 carries two (the monitoring report and its route to correction), so each deliverable has a weight. The queries of the gate and hand-over objectives sum the weights of the deliverables not met, with `VALUES (?d ?w)`; an empty sum reads 0. Lifecycle, Roadmap, Mission, Branches and the four objectives of section 3 count in other ways, shown in their queries.

## 2. The queries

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

Every query begins with the prefixes `PREFIX backlog: <http://example.org/backlog#> PREFIX pcl: <http://example.org/rdodi/page-conditions-lineage#> PREFIX prov: <http://www.w3.org/ns/prov#> PREFIX dcterms: <http://purl.org/dc/terms/>`; they are left out below. Each is copied from the objective's stored `hasMeasurementQuery`.

**Obj4v2_X_Rules**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D10 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_X_Order**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D8 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_X_Trace**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D11 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_X_Monitor**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D12 2) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_X_Packages**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D13 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_X_Sprints**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D14 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_X_Tasks**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D15 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_X_Done**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D16 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_X_Review**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D17 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_X_TimeBox**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D18 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_X_Deploy**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D19 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_A_Phases**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D7 1) (pcl:Del4_D16 1) (pcl:Del4_D17 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_A_Planning**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D9 1) (pcl:Del4_D13 1) (pcl:Del4_D14 1) (pcl:Del4_D18 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_A_Artifacts**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D15 1) (pcl:Del4_D11 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_Execution**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D7 1) (pcl:Del4_D8 1) (pcl:Del4_D9 1) (pcl:Del4_D10 1) (pcl:Del4_D11 1) (pcl:Del4_D12 2) (pcl:Del4_D13 1) (pcl:Del4_D14 1) (pcl:Del4_D15 1) (pcl:Del4_D16 1) (pcl:Del4_D17 1) (pcl:Del4_D18 1) (pcl:Del4_D19 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_H_Epic**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D1 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_H_Archive**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D2 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_H_ProfileFormat**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D3 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_H_PageVersion**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D4 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_Handovers**

```sparql
SELECT (COALESCE(SUM(?w), 0) AS ?n) WHERE { VALUES (?d ?w) { (pcl:Del4_D1 1) (pcl:Del4_D2 1) (pcl:Del4_D3 1) (pcl:Del4_D4 1) } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_Lifecycle**

```sparql
SELECT ((?a + ?b) AS ?n) WHERE { { SELECT (COUNT(?d) AS ?a) WHERE { VALUES ?d { pcl:Del4_D5 } FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) } } { SELECT (COUNT(DISTINCT ?L) AS ?b) WHERE { OPTIONAL { ?L a backlog:Lineage ; backlog:hasLineageStatus ?st . FILTER (?st IN (backlog:LS_Achieved, backlog:LS_Abandoned)) FILTER NOT EXISTS { ?L backlog:hasLineageStatus backlog:LS_Archived } } } } }
```

**Obj4v2_Roadmap**

```sparql
SELECT (IF(?c > 0, 0, 1) AS ?n) WHERE { { SELECT (COUNT(DISTINCT ?L) AS ?c) WHERE { OPTIONAL { ?L a backlog:Lineage ; backlog:hasLineageStatus backlog:LS_Opened ; backlog:lineageOrdinal ?o ; backlog:lineageForMission ?m . FILTER (?o > 4) } } } }
```

**Obj4v2_Mission**

```sparql
SELECT (COUNT(DISTINCT ?d) AS ?n) WHERE { pcl:Scope4 backlog:requiresDeliverable ?d . FILTER ( NOT EXISTS { ?s0 a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s0 backlog:hasState backlog:Cancelled } } || EXISTS { ?s a backlog:Story ; backlog:satisfiesDeliverable ?d . FILTER NOT EXISTS { ?s backlog:hasState backlog:Done } FILTER NOT EXISTS { ?s backlog:hasState backlog:Cancelled } } ) }
```

**Obj4v2_Branches**

```sparql
SELECT (COUNT(DISTINCT ?i) AS ?n) WHERE { ?i backlog:belongsToLineage pcl:Lineage04 ; a ?t . VALUES ?t { backlog:Epic backlog:Story backlog:Feature backlog:Task backlog:ExecutionTask backlog:Bug backlog:Spike } FILTER NOT EXISTS { ?i (backlog:hasParentItem|^backlog:decomposesInto)*/backlog:satisfiesDeliverable ?d1 . ?d1 backlog:deliverableForArea ?a1 } FILTER NOT EXISTS { ?i backlog:decomposesInto+/backlog:satisfiesDeliverable ?d2 . ?d2 backlog:deliverableForArea ?a2 } }
```

**Obj4v2_Conf**

```sparql
SELECT (COUNT(DISTINCT ?e) AS ?n) WHERE { { SELECT ?run WHERE { ?run a backlog:ControlRun ; dcterms:subject pcl:Obj4v2_Conf ; backlog:ranAt ?t } ORDER BY DESC(?t) LIMIT 1 } OPTIONAL { ?e prov:wasGeneratedBy ?run ; backlog:hasArtifactPath ?p .  } } GROUP BY ?run
```

**Obj4v2_Contained**

```sparql
SELECT (COUNT(DISTINCT ?e) AS ?n) WHERE { { SELECT ?run WHERE { ?run a backlog:ControlRun ; dcterms:subject pcl:Obj4v2_Contained ; backlog:ranAt ?t } ORDER BY DESC(?t) LIMIT 1 } OPTIONAL { ?e prov:wasGeneratedBy ?run ; backlog:hasArtifactPath ?p . FILTER ( !( STRSTARTS(?p, "03-tooling/") || STRSTARTS(?p, "04-documentation/") || STRSTARTS(?p, "05-lineage/") || STRSTARTS(?p, "07-handover-inbox/") || ?p = "README.md" || ?p = "VERSION.txt" || ?p = "MANIFEST_SHA256.txt" || STRSTARTS(?p, "packages/backlog-roadmap-framework-v") || ?p = ".backlog-guard.json" || STRSTARTS(?p, ".githooks/") || ?p = ".github/workflows/backlog-work-guard.yml" || ?p = ".claude/settings.json" ) ) } } GROUP BY ?run
```

**Obj4v2_Product**

```sparql
SELECT (COUNT(DISTINCT ?e) AS ?n) WHERE { { SELECT ?run WHERE { ?run a backlog:ControlRun ; dcterms:subject pcl:Obj4v2_Product ; backlog:ranAt ?t } ORDER BY DESC(?t) LIMIT 1 } OPTIONAL { ?e prov:wasGeneratedBy ?run ; backlog:hasArtifactPath ?p . FILTER ( STRSTARTS(?p, "01-ontologies/") || STRSTARTS(?p, "02-shacl-safeguards/") || STRSTARTS(?p, "06-page-measure/") || STRSTARTS(?p, "08-default-format/") || STRSTARTS(?p, "05-lineage/measure_page_ontology_") || STRSTARTS(?p, "05-lineage/measure_ipage_home_") ) } } GROUP BY ?run
```

**Obj4v2_Outside**

```sparql
SELECT (COUNT(DISTINCT ?e) AS ?n) WHERE { { SELECT ?run WHERE { ?run a backlog:ControlRun ; dcterms:subject pcl:Obj4v2_Outside ; backlog:ranAt ?t } ORDER BY DESC(?t) LIMIT 1 } OPTIONAL { ?e prov:wasGeneratedBy ?run ; backlog:hasArtifactPath ?p . FILTER ( !CONTAINS(?p, "/07-handover-inbox/") ) } } GROUP BY ?run
```

## 3. The four objectives whose facts live outside the register (as built)

Each release records the facts first; the objective's query counts the records. This is BRSF's pattern: a fact held in a file is recorded as completion evidence, checked by the evidence bridge, and counted by a query. `03-tooling/release_check_v1_4_0.py --record-facts` writes the records. It lists facts and judges none.

- **Controls.** Three `backlog:ControlActivity` individuals are planned in box 8 (`plannedInBox`, kind of work monitoring): validate, changes and outside. Each recording appends one `backlog:ControlRun` per control: its activity, when it ran, its result in words, and `dcterms:subject` for each objective it serves (validate: Conf; changes: Contained and Product; outside: Outside).
- **Facts.** One `backlog:ArtifactEvidence` per fact, `prov:wasGeneratedBy` its run, with `backlog:hasArtifactPath`.
  - Validate facts (one per validator violation and per live lineage not holding clean) point at the validator output saved in `05-lineage/release_facts/` and carry its SHA-256. The output is saved only when there are findings.
  - Changes facts: one per path changed since Lineage 4 opened (`git diff dcb3e70` and untracked files).
  - Outside facts: one per Ontologies monorepo path changed since 2026-11-08T13:05Z by a commit IPage's session authored. Such a commit's subject opens as IPage's hand-over, reply or withdrawal commits do; the commit is kept on the fact.
  - Changes and outside facts carry no hash. A changed path is a fact of a change, not a delivered file. The first recordings, before this was settled, hashed some of them: the changes facts of the 08:18 and 08:23 runs whose file existed then (3 deleted paths in each run carry no hash), and the outside facts of the 08:18 run whose file existed.
- **Queries.** Each counts `COUNT(DISTINCT ?e)` over the evidence of the latest run serving the objective, grouped by that run. With no run there is no row, and the runner refuses rather than print 0.
  - Contained filters with `STRSTARTS` on the places Lineage 4's work lives in.
  - Product filters on the product places.
  - Outside leaves out paths in a hand-over inbox.
- **Places of Contained.** The places are 03-tooling/, 04-documentation/, 05-lineage/, 07-handover-inbox/, README.md, VERSION.txt and MANIFEST_SHA256.txt. To these the query adds the vendored framework (paths starting `packages/backlog-roadmap-framework-v`) and the work guard's five files. Both were made under the Owner's ruling IP-R11. The rise of this figure to 308, unread in two releases, was raised as an obstacle and cleared when the rebuilt objective took these places.

## 4. How the queries entered the register (as built)

A released objective cannot take a new measurement query by editing (the analysis, section 3). The Owner's ruling IP-R15 decided the fourth stage revision of Lineage 4:
- The Scope, Goal, Objective and Backlog outputs are retracted.
- The Objective stage is rebuilt with 28 new objectives. Each keeps the goal, metric, target, direction, baseline and checkpoint of the one it replaces (`prov:wasRevisionOf`), and carries the query of section 2.
- The 28 old objectives are withdrawn and stay in the record.
- The first readings were taken with `backlog_run_measures_v1_1_0.py --record` and appended to the register.

## 5. Models

No UML model is produced. The design's subject is the queries and the record kinds, all of them BRSF's own classes; it adds no class of its own.
