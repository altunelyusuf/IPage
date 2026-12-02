#!/usr/bin/env python3
"""backlog_lineage_template v1.3.0 -- the chain of a lineage generated from one specification (Lineage 33, urgent; Owner, 2026-11-24).

A lineage is Mission -> Scope -> Goal -> Objective -> Backlog, one commit per stage (ceremony step 2, G18, G148). Written by hand that is some
two hundred lines and five commits. The obligations are the same for the smallest lineage (G99: compressed, not skipped), so this tool writes them
from a short JSON specification, in the order the order check witnesses:

  backlog_lineage_template.py REGISTER SPEC.json [--commit] [--seed-only]

For each stage, in turn: the stage's records and its StageOutput (digest computed from the register as it stands, as backlog_pipeline_verify
computes it), the lineage status that points at it, and, with --commit, one git commit of the register. The commit hash of a stage is
recorded on its output (closedAtCommit) in the next stage's commit, which is how an output can name a commit that already exists; the last
stage's hash is recorded by a final commit. Nothing is edited except the lineage's own status line; everything else is appended.

v1.3.0 (Lineage 36, story CT-S2): the opening is written whole and checked before it is kept. (1) The lineage the tool writes carries the opening block of its
profile (the specification's "profile", or the default one; asked of backlog_open_lineage, which refuses in a clone that is not armed), its depth ("depth", for
example Depth_StoryDirect) and its domain ("domain", for example Domain_Infrastructure), and its mission names who decided it ("mission": {"decided_by": "Owner"});
a specification without them is refused, and so is a chain for a lineage written by hand that lacks any of them. (2) A full story in "stories" is written; it was
refused as missing from the register before the stage that writes it. (3) The run that writes the chain is first rehearsed on the register without a commit and judged by the
step check (the focused check and the check of the lineage); a refusal puts the register back, is recorded as a refused step and nothing is committed. A run that
passes is then written for real and leaves an approval of the lineage. (4) The commits the tool makes carry no author line of another session.
v1.2.0 (2026-11-27, handover course-materials -> BRSF, urgent): the tool now works on any register, not only this one. (1) The lineage's IRI is read from the register's own
prefix map (the specification's "prefix"), not taken from this register's namespace; the digests were computed on the wrong lineage in a foreign register. (2) The Metric class and
the definition property are written as full IRIs, and backlog, rdfs and xsd are declared when the register does not bind them: a register that binds neither core nor skos
used to stop with a KeyError and an unbound-prefix syntax error. (3) The records a chain stands on are written when the register lacks them: the Lineage (next free ordinal),
its Mission, its entity, the builder run and the seed story, from the specification's "mission" and "seed" parts; existing records are never rewritten. (4) --seed-only
writes just those records, which is the seed recorded at an urgent declaration (G218): seed-only, then `backlog_urgency declare` naming the seed, then the chain.
v1.1.0 (box 66, review r1): every record the tool writes carries belongsToLineage (the checkpoints, observations, metrics, criteria and gaps did not, so the lineage-scope check never looked at them), and the specification below is the one the tool reads (the v1.0.0 text listed keys it no longer read).
SPEC (JSON):
 {"lineage": "L_X", "key": "X", "title": "...", "prefix": "fw", "date": "2026-11-24T08:00:00Z",
  "scope": {"text": "...", "area": "...", "area_measure": "...", "area_location": "...",
            "deliverables": [["label", "mission clause"], ...], "exclusion": "...", "exclusion_why": "...", "entity_iri": "fw:Entity_X"},
  "goals": {"mission": "...", "area": "...", "contain": "..."},
  "objectives": {"mission": OBJ, "area": OBJ, "contain": OBJ},   OBJ = {"metric": "...", "unit": "...", "baseline": 1, "target": 0,
                "direction": "Decrease|Increase|Hold", "rationale": "...", "method": "...", "checkpoint": "2026-11-27T00:00:00Z"}
  "stories": ["ST_X_Seed", {"iri": "ST_X_Two", "id": "X-S2", "title": "...", "ac": "...", "reach": 3, "impact": 2, "confidence": 0.8, "effort": 3,
                            "covers": "Creation", "deliverable": 1}],
  "gaps": {"ActiveUse": "why", "SuspensionException": "why", "Termination": "why"}}
The mission record and the seed story may already exist (an urgent seed is recorded at the declaration); the tool adds to them, never rewrites.
Exit 0 when the chain is written, 2 when the specification or the register refuses it.
"""
import glob, json, os, re, subprocess, sys
import rdflib
from rdflib import URIRef, RDF
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
B = "http://example.org/backlog#"
CORE = "http://example.org/core#"
SKOS = "http://www.w3.org/2004/02/skos/core#"
STD = {"backlog": B, "rdfs": "http://www.w3.org/2000/01/rdf-schema#", "xsd": "http://www.w3.org/2001/XMLSchema#"}
STATUS = {"Mission": "LS_Opened", "Scope": "LS_Scoped", "Goal": "LS_Goaled", "Objective": "LS_Objectived", "Backlog": "LS_Backlogged"}
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]


def verify_module():
    return __import__(os.path.basename(sorted(glob.glob(os.path.join(HERE, "backlog_pipeline_verify_v*.py")), key=sv)[-1])[:-3])


def esc(t): return str(t).replace("\\", "\\\\").replace('"', '\\"')


def digest(path, stage, lineage_iri):
    g = rdflib.Graph(); g.parse(path, format="turtle")
    pv = verify_module()
    adopted = {str(o).rsplit("#", 1)[-1] for o in g.objects(URIRef(lineage_iri), URIRef(B + "adoptsRuleSet"))}
    table = next((x for x in ("v5", "v4", "v3", "v2") if "RS_DigestTable_" + x in adopted), "v1")
    tbox = sorted(glob.glob(os.path.join(os.path.dirname(HERE), "01-ontologies", "backlog_tbox_v*.ttl")), key=sv)[-1]
    pv.STAGE_TYPES = pv._load_stage_types(tbox, table=table)
    return pv.state_digest(g, "Stage_" + stage, URIRef(lineage_iri), admitted=True, change_managed=True)


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True)


def story_rec(st, p, ln, K, ent, cont=None):
    cont = cont or f"{p}:Register"
    iri = st["iri"]
    bk = ""
    bk += (f'{p}:AC_{iri[3:]} a backlog:AcceptanceCriterion ; backlog:belongsToLineage {ln} ; backlog:hasGherkinText "{esc(st["ac"])}" .\n'
           f'{p}:{iri} a backlog:Story ;\n    backlog:hasIdentifier "{st["id"]}" ; backlog:hasTitle "{esc(st["title"])}"@en ; backlog:hasState backlog:Proposed ;\n'
           f'    backlog:responsible {p}:Run_{K}_0_Builder ;\n'
           f'    backlog:hasReach {st["reach"]} ; backlog:hasImpact {st["impact"]} ; backlog:hasConfidence {st["confidence"]} ; backlog:hasEffort {st["effort"]} ; backlog:hasPriorityScore {round(st["reach"]*st["impact"]*st["confidence"]/st["effort"], 2)} ;\n'
           f'    backlog:hasExecutionModality backlog:Mode_Automated ; backlog:hasInvestmentCategory backlog:Cat_NewCapability ;\n'
           f'    backlog:coversEntity {ent} ; backlog:coversStage backlog:Stage_{st["covers"]} ;\n'
           f'    backlog:hasAcceptanceCriterion {p}:AC_{iri[3:]} ;\n    backlog:memberOfContainer {cont} ; backlog:belongsToLineage {ln} .\n')
    return bk


def ns_of(g, p):
    n = dict((k, str(v)) for k, v in g.namespaces()).get(p)
    if not n: raise SystemExit(f'the register binds no prefix "{p}:"; give the specification\'s "prefix" a prefix the register declares')
    return n


def header(g, p):
    """@prefix lines for what the records written here use and the register does not bind."""
    bound = dict((k, str(v)) for k, v in g.namespaces())
    return "".join(f"@prefix {k}: <{v}> .\n" for k, v in STD.items() if k not in bound)


def foundation(g, spec, p, lin_iri):
    """The records a chain stands on, written only when the register lacks them (the seed recorded at an urgent declaration, G218)."""
    L, K = spec["lineage"], spec["key"]; ns = ns_of(g, p); ln = f"{p}:{L}"
    has = lambda n: any(True for _ in g.triples((URIRef(ns + n), None, None)))
    cont = spec.get("container", f"{p}:Register")
    if not has(cont.split(":", 1)[1]): raise SystemExit(f"the register has no container {cont}; name it in the specification's \"container\"")
    o = ""
    m = spec.get("mission")
    if not has(L): 
        if not m: raise SystemExit('the register has no lineage ' + L + ' and the specification has no "mission" ({"statement": ..., "source": ...}) to record it with')
        used = [int(x) for x in g.objects(None, URIRef(B + "lineageOrdinal"))]
        o += (f'{ln} a backlog:Lineage ; rdfs:label "{esc(spec["title"])}"@en ;\n    backlog:lineageOrdinal {spec.get("ordinal", max(used or [0]) + 1)} ;\n'
              f'    backlog:lineageForMission {p}:Mission_{L[2:]} ;\n    backlog:lineageArchived false ;\n    backlog:hasLineageStatus backlog:LS_Opened ;\n'
              f'    backlog:memberOfContainer {cont} .\n')
        for k, why in (("depth", 'how deep the lineage goes, for example "Depth_StoryDirect"'), ("domain", 'what kind of artefact it changes, for example "Domain_Infrastructure"')):
            if not spec.get(k): raise SystemExit(f'REFUSED: the specification gives no "{k}" ({why}); a lineage is opened with its profile, its depth and its domain or not at all')
        if not m.get("decided_by"): raise SystemExit('REFUSED: the specification\'s "mission" does not say who decided it ("decided_by": "Owner"); a mission nobody decided opens no lineage')
        o += opening_block(spec, p, L)
        o += f'{ln} backlog:hasLineageDepthLevel backlog:{spec["depth"]} ; backlog:hasLineageArtifactDomain backlog:{spec["domain"]} .\n'

    if not has("Mission_" + L[2:]):
        if not m: raise SystemExit('the specification has no "mission" to record the mission with')
        o += (f'{p}:Mission_{L[2:]} a backlog:Mission ; rdfs:label "Mission: {esc(spec["title"])}"@en ;\n    backlog:hasMissionStatement "{esc(m["statement"])}" ;\n'
              f'    backlog:missionFor {cont} ; backlog:hasMissionOrigin backlog:Origin_OwnerStated ;\n    backlog:missionSource "{esc(m.get("source", "the Owner"))}" .\n')
        if m.get("decided_by"): o += f'{p}:Mission_{L[2:]} backlog:decidedBy backlog:{m["decided_by"]} .\n'
    ent = spec["scope"]["entity_iri"]
    if not has(ent.split(":", 1)[1]):
        o += f'{ent} a backlog:DomainEntity ; rdfs:label "{esc(spec["title"])}"@en ; backlog:belongsToLineage {ln} .\n'
    if not has(f"Exec_Builder"):
        o += f'{p}:Exec_Builder a backlog:Executor_SingleAgent ; rdfs:label "The builder agent: the session that does the work of a box"@en .\n'
    if not has(f"Run_{K}_0_Builder"):
        o += (f'{p}:Run_{K}_0_Builder a backlog:ExecutorInstance , backlog:Executor_SingleAgent ; backlog:instanceOf {p}:Exec_Builder ; backlog:instantiatedFromVersion "template" ;\n'
              f'    backlog:instantiatedAt "{spec["date"]}"^^xsd:dateTime ; rdfs:comment "The run that wrote the seed and the chain of {esc(L)}." .\n')
    sd = spec.get("seed")
    if sd and not has(sd["iri"]):
        o += story_rec(dict(sd, covers=sd.get("covers", "Creation")), p, ln, K, ent, cont)
    return o


def opening_block(spec, p, L):
    """The opening block of the lineage's profile, asked of the opening tool: the template writes it, it does not compose it."""
    tool = sorted(glob.glob(os.path.join(HERE, "backlog_open_lineage_v*.py")), key=sv)
    if not tool: raise SystemExit("REFUSED: backlog_open_lineage is not beside this tool, so the opening block of the lineage cannot be written")
    r = subprocess.run([sys.executable, "-B", tool[-1], "--lineage", L, "--prefix", p] + (["--profile", spec["profile"]] if spec.get("profile") else []), capture_output=True, text=True)
    if r.returncode or "openedWithProfile" not in r.stdout:
        raise SystemExit("REFUSED: the opening block of the lineage could not be written: " + (r.stdout + r.stderr).strip()[-400:])
    return r.stdout


def opening_missing(g, lin_iri, mission_iri):
    """What a lineage lacks of its opening, as words; empty when it is opened whole."""
    L, M = URIRef(lin_iri), URIRef(mission_iri); P = lambda x: URIRef(B + x)
    need = (("the profile it was opened with", (L, P("openedWithProfile"), None)), ("the rule sets it adopts", (L, P("adoptsRuleSet"), None)), ("its depth", (L, P("hasLineageDepthLevel"), None)),
            ("its domain", (L, P("hasLineageArtifactDomain"), None)), ("who decided its mission", (M, P("decidedBy"), None)))
    return [w for w, t in need if t not in g]


def step_check():
    f = sorted(glob.glob(os.path.join(HERE, "backlog_step_check_v*.py")), key=sv)
    return __import__(os.path.basename(f[-1])[:-3]) if f else None


def blocks(s, p, have=()):
    L, K = s["lineage"], s["key"]; sc = s["scope"]; d = s["date"]
    q = lambda n: f"{p}:{n}"
    out = lambda st: f"{p}:Out_{st}_{L[2:]}"
    ln = f"{p}:{L}"
    b = {}
    b["Mission"] = (f'{q("Mission_" + L[2:])} backlog:producedByStage {out("Mission")} .\n'
                    f'{q("Mission_" + L[2:])} backlog:hasMissionOutcome backlog:Out_InFlight .\n')
    b["Scope"] = (f'{q("Scope_" + K)} a backlog:ScopeStatement ; rdfs:label "Scope: {esc(s["title"])}"@en ;\n'
                  f'    backlog:hasScopeStatementText "{esc(sc["text"])}" ;\n    backlog:scopeForMission {q("Mission_" + L[2:])} ;\n'
                  f'    backlog:producedByStage {out("Scope")} ; backlog:hasIntentOrigin backlog:IOrigin_Derived ;\n'
                  f'    backlog:requiresDeliverable {" , ".join(q("Del_" + K + str(i)) for i in range(len(sc["deliverables"])))} ; backlog:coversArea {q("Area_" + K)} ; backlog:hasScopeExclusion {q("Ex_" + K)} ;\n'
                  f'    backlog:belongsToLineage {ln} .\n'
                  f'{q("Area_" + K)} a backlog:ScopeArea ; rdfs:label "Area: {esc(sc["area"])}"@en ;\n'
                  f'    backlog:areaMeasure "{esc(sc["area_measure"])}" ; backlog:hasScopeLayer backlog:Layer_Work ; backlog:areaLocation "{esc(sc["area_location"])}" ; backlog:belongsToLineage {ln} .\n'
                  + "".join(f'{q("Del_" + K + str(i))} a backlog:ScopeDeliverable ; rdfs:label "{esc(dl[0])}"@en ;\n    backlog:deliverableForArea {q("Area_" + K)} ; backlog:hasScopeLayer backlog:Layer_Work ;\n    backlog:derivesFromMissionClause "{esc(dl[1])}" ; backlog:belongsToLineage {ln} .\n' for i, dl in enumerate(sc["deliverables"]))
                  + (
                  f'{q("Ex_" + K)} a backlog:ScopeExclusion ; rdfs:label "Exclusion: {esc(sc["exclusion"])}"@en ;\n'
                  f'    backlog:excludesConcern "{esc(sc["exclusion"])}" ; backlog:hasExclusionRationale "{esc(sc["exclusion_why"])}" ;\n'
                  f'    backlog:decidedBy backlog:Owner ; backlog:hasScopeLayer backlog:Layer_Work ; backlog:belongsToLineage {ln} .\n'))
    gl = lambda n, label, facing, extra: (f'{q("Goal_" + K + n)} a backlog:Goal ; rdfs:label "{esc(label)}"@en ;\n'
                 f'    backlog:contributesToMission {q("Mission_" + L[2:])} ; backlog:derivesFromScope {q("Scope_" + K)} ; backlog:hasGoalFacing backlog:Facing_{facing} ;{extra}\n'
                 f'    backlog:hasIntentOrigin backlog:IOrigin_Derived ; backlog:producedByStage {out("Goal")} ; backlog:belongsToLineage {ln} ; backlog:decidedBy backlog:Owner .\n')
    g = s["goals"]
    b["Goal"] = (gl("_Mission", g["mission"], "Mission", "") + gl("_Area", g["area"], "Scope", f' backlog:goalCoversArea {q("Area_" + K)} ;')
                 + gl("_Contain", g["contain"], "Containment", ""))
    obs = {"Mission": ("_Mission", "Mission"), "Area": ("_Area", "Area"), "Contain": ("_Contain", "Contain")}
    o = ""
    for key in ("mission", "area", "contain"):
        ob = s["objectives"][key]; n = "_" + key.capitalize()
        dr = {"Decrease": "Dir_Decrease", "Increase": "Dir_Increase", "Hold": "Dir_Hold"}[ob["direction"]]
        o += (f'{q("Metric_" + K + n)} a <http://example.org/core#Metric> ; backlog:belongsToLineage {ln} ; rdfs:label "{esc(ob["metric"])}"@en ; <http://www.w3.org/2004/02/skos/core#definition> "Counted in units of: {esc(ob["unit"])}."@en .\n'
              f'{q("CP_" + K + n)} a backlog:ObjectiveCheckpoint ; backlog:belongsToLineage {ln} ; backlog:checkpointDate "{ob["checkpoint"]}"^^xsd:dateTime .\n'
              f'{q("Obj_" + K + n)} a backlog:Objective ; backlog:hasIntentOrigin backlog:IOrigin_Derived ; rdfs:label "Objective: {esc(ob["metric"])}"@en ;\n'
              f'    backlog:contributesToGoal {q("Goal_" + K + n)} ; backlog:fillsScope {q("Scope_" + K)} ;\n'
              f'    backlog:hasSuccessMetric {q("Metric_" + K + n)} ; backlog:hasMeasurementKind backlog:Meas_Counted ;\n'
              f'    backlog:hasBaselineValue "{ob["baseline"]}"^^xsd:decimal ; backlog:hasTargetValue "{ob["target"]}"^^xsd:decimal ; backlog:hasTargetDirection backlog:{dr} ;\n'
              f'    backlog:hasCheckpoint {q("CP_" + K + n)} ; backlog:hasRationale "{esc(ob["rationale"])}" ;\n'
              f'    backlog:producedByStage {out("Objective")} ; backlog:belongsToLineage {ln} .\n'
              f'{q("Obs_" + K + n)} a backlog:MetricObservation ; backlog:belongsToLineage {ln} ; rdfs:label "Baseline: {esc(ob["metric"])}"@en ;\n'
              f'    backlog:observesMetric {q("Metric_" + K + n)} ; backlog:observationFor {q("Obj_" + K + n)} ;\n'
              f'    backlog:hasObservedValue {float(ob["baseline"])} ; backlog:observedAt "{d}"^^xsd:dateTime ; backlog:hasObservationMethod "{esc(ob["method"])}" .\n')
    b["Objective"] = o
    bk = ""
    ent = sc["entity_iri"]
    for i, st in enumerate(s["stories"]):
        if isinstance(st, str):
            st = {"iri": st, "deliverable": 0}
        iri = st["iri"]
        if "title" in st and iri not in have:
            bk += story_rec(st, p, ln, K, ent)
        bk += (f'{p}:{iri} backlog:pursuesObjective {q("Obj_" + K + "_Mission")} , {q("Obj_" + K + "_Area")} ; backlog:satisfiesDeliverable {q("Del_" + K + str(st["deliverable"]))} ;\n'
               f'    backlog:admittedByOutput {out("Backlog")} ; backlog:producedByStage {out("Backlog")} .\n'
               f'{q("Obj_" + K + "_Area")} backlog:metricMovableBy {p}:{iri} .\n{q("Obj_" + K + "_Mission")} backlog:metricMovableBy {p}:{iri} .\n')
    for stage, why in s["gaps"].items():
        bk += (f'{q("Gap_" + K + "_" + stage)} a backlog:BlueprintGap ; backlog:belongsToLineage {ln} ; backlog:gapForEntity {ent} ; backlog:gapForStage backlog:Stage_{stage} ;\n'
               f'    backlog:hasGapReason "{esc(why)}" .\n')
    b["Backlog"] = bk
    return b


def main(argv):
    """v1.3.0: the run is rehearsed without a commit and judged by the step check; only a run that passes is written for real."""
    if len(argv) < 3: print(__doc__); return 2
    for pth in argv[1:3]:
        if not os.path.isfile(pth): print(f"REFUSED: no such file: {pth}"); return 2
    sc = step_check(); reg = argv[1]; before = open(reg, encoding="utf-8").read()
    spec = json.load(open(argv[2])); L, p = spec["lineage"], spec.get("prefix", "fw")
    if "--seed-only" in argv:
        return run(argv)   # the seed alone is not yet a lineage to judge (it has no scope, no goal, no backlog): it is judged with the chain that follows
    if sc is None:
        print("NOT CHECKED: backlog_step_check is not beside this tool, so the opening is written unchecked"); return run(argv)
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()) as said:
        try: rc = run([a for a in argv if a != "--commit"])
        except SystemExit as e: rc = e
    if rc != 0:
        open(reg, "w", encoding="utf-8").write(before)
        if isinstance(rc, SystemExit): raise rc
        print(said.getvalue(), end=""); return rc
    g = rdflib.Graph(); g.parse(reg, format="turtle"); lin = ns_of(g, p) + L
    if open(reg, encoding="utf-8").read() == before:
        print(said.getvalue(), end=""); return 0
    bad = sc.check(reg, URIRef(lin))
    open(reg, "w", encoding="utf-8").write(before)
    if bad:
        for n, m in bad: print("  %s: %s" % (n, m))
        name = sc.record_refusal(reg, URIRef(lin), "CL_Lineage", ["%s: %s" % b for b in bad], "backlog_lineage_template", None)
        if name: print("  recorded as %s" % name)
        print("REFUSED: the opening of %s breaks %d rule(s); the register is as it was and nothing was committed" % (L, len(bad))); return 2
    rc = run(argv)
    if rc == 0 and bad is not None:
        made = sc.approve(reg, [URIRef(lin)], "CL_Lineage", "backlog_lineage_template 1.3.0: the focused check of the opening records and the check of the lineage, on a rehearsal of the run")
        if "--commit" in argv:
            root = subprocess.run(["git", "-C", os.path.dirname(os.path.abspath(reg)), "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
            git(root, "add", "-A", "."); git(root, "commit", "-q", "-m", f"{L}: opening approved\n\nGenerated by backlog_lineage_template 1.3.0.")
        print("approved: %s" % ", ".join(made))
    elif rc == 0:
        print("NOT CHECKED: the register is in no git repository, so there is no last commit to compare the opening with; no approval is recorded")
    return rc


def run(argv):
    if len(argv) < 3: print(__doc__); return 2
    for pth in argv[1:3]:
        if not os.path.isfile(pth): print(f"REFUSED: no such file: {pth}"); return 2
    reg, spec, commit = argv[1], json.load(open(argv[2])), "--commit" in argv
    L, p = spec["lineage"], spec.get("prefix", "fw")
    root = subprocess.run(["git", "-C", os.path.dirname(os.path.abspath(reg)), "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
    g0 = rdflib.Graph(); g0.parse(reg, format="turtle")
    bound = dict((k, str(v)) for k, v in g0.namespaces())
    for k, v in STD.items():
        if k in bound and bound[k] != v: print(f'REFUSED: the register binds "{k}:" to {bound[k]}, not {v}; the records written here use the framework\'s own'); return 2
    lin_iri = ns_of(g0, p) + L
    seed_only = "--seed-only" in argv
    existing = {st["iri"] if isinstance(st, dict) else st for st in spec["stories"]}
    have = {i for i in existing if any(True for _ in g0.triples((URIRef(ns_of(g0, p) + i), None, None)))}
    fnd = foundation(g0, spec, p, lin_iri)
    if fnd:
        t = open(reg).read()
        if not t.endswith("\n"): t += "\n"
        t += f"\n# ---- {L}: the records its chain stands on (generated by backlog_lineage_template 1.3.0) ----\n" + header(g0, p) + fnd
        open(reg, "w").write(t)
        if commit:
            git(root, "add", "-A", "."); r = git(root, "commit", "-q", "-m", f"{L}: seed and foundation records\n\nGenerated by backlog_lineage_template 1.3.0.")
            if r.returncode: print(r.stdout + r.stderr); return 2
        print("seed and foundation records written")
        g0 = rdflib.Graph(); g0.parse(reg, format="turtle")
        have = {i for i in existing if any(True for _ in g0.triples((URIRef(ns_of(g0, p) + i), None, None)))}
    if not seed_only and any(True for _ in g0.triples((URIRef(ns_of(g0, p) + "Out_Mission_" + L[2:]), None, None))):
        print(f"REFUSED: the chain of {L} is already written (Out_Mission_{L[2:]} exists); a second run would append a second chain"); return 2
    full = {st["iri"] for st in spec["stories"] if isinstance(st, dict) and "title" in st}   # v1.3.0: a full story is written by the Backlog stage; it need not be in the register yet
    for i in existing:
        sub = URIRef(ns_of(g0, p) + i)
        if i in full and i not in have: continue
        if (sub, rdflib.RDF.type, URIRef(B + "Story")) not in g0:
            print(f"REFUSED: story {i} is not in the register; give it as a full story (title, ac, ...) or as the specification's \"seed\""); return 2
        if (sub, URIRef(B + "startedAt"), None) in g0 or (sub, URIRef(B + "hasState"), URIRef(B + "Proposed")) not in g0:
            print(f"REFUSED: story {i} is started or not Proposed; the seed of an urgent lineage is recorded before any work and stays unstarted until the box opens"); return 2
    if seed_only:
        if not fnd: print("foundation records already present")
        return 0
    lacks = opening_missing(g0, lin_iri, ns_of(g0, p) + "Mission_" + L[2:])
    if lacks:
        print(f"REFUSED: the lineage {L} is not opened whole; its record lacks " + ", ".join(lacks) + ". The template writes them for a lineage it records itself (profile, depth, domain, mission.decided_by)"); return 2
    bl = blocks(spec, p, have)
    prev_out = prev_commit = None
    for st in ("Mission", "Scope", "Goal", "Objective", "Backlog"):
        t = open(reg).read()
        if not t.endswith("\n"): t += "\n"
        t += f"\n# ---- {L}: {st} stage (generated by backlog_lineage_template 1.3.0) ----\n" + header(g0, p)
        if prev_out and prev_commit:
            t += f"{prev_out} backlog:closedAtCommit \"{prev_commit}\" .\n"
        t += bl[st]
        open(reg, "w").write(t)
        d = digest(reg, st, lin_iri)
        o = f"{p}:Out_{st}_{L[2:]}"
        t = open(reg).read()
        t += (f"{o} a backlog:StageOutput ; backlog:outputOfStage backlog:Stage_{st} ; backlog:belongsToLineage {p}:{L} ;\n"
              + (f"    backlog:consumesOutput {prev_out} ;\n" if prev_out else "")
              + f"    backlog:hasStateDigest \"{d}\" ;\n    backlog:hasRationale \"{st} stage of {L}, generated from the lineage specification. One commit per stage.\" .\n")
        m0 = re.search(rf"^{re.escape(p + ':' + L)} a backlog:Lineage[^\n]*\n(?:[ \t][^\n]*\n)*", t, re.M)
        blk, nsub = re.subn(r"(backlog:hasLineageStatus )backlog:LS_\w+", rf"\1backlog:{STATUS[st]}", m0.group(0), count=1) if m0 else ("", 0)
        if nsub != 1: print(f"REFUSED: the record of {L} has no lineage status of its own to move"); return 2
        t = t[:m0.start()] + blk + t[m0.end():]
        open(reg, "w").write(t)
        if commit:
            git(root, "add", "-A", "."); r = git(root, "commit", "-q", "-m", f"{L}: {st} stage\n\nGenerated by backlog_lineage_template 1.3.0.")
            if r.returncode: print(r.stdout + r.stderr); return 2
            prev_commit = git(root, "rev-parse", "HEAD").stdout.strip()
        else:
            prev_commit = "0" * 40
        prev_out = o
        print(f"{st}: digest {d[:12]} commit {prev_commit[:8]}")
    t = open(reg).read() + f"{prev_out} backlog:closedAtCommit \"{prev_commit}\" .\n"
    open(reg, "w").write(t)
    if commit:
        git(root, "add", "-A", "."); git(root, "commit", "-q", "-m", f"{L}: Backlog stage commit recorded")
    return 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--deps"]:
        print(os.path.abspath(__file__)); sys.exit(0)
    sys.exit(main(sys.argv))
