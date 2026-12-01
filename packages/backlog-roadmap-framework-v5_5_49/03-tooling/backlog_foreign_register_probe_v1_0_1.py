#!/usr/bin/env python3
"""backlog_foreign_register_probe v1.0.0 -- re-runnable proof that an urgent lineage can be opened on a register that is not this one
(handover course-materials -> BRSF, 2026-11-27).

  A scratch register binds only backlog, ex, owl, rdfs, xsd and dcterms (no core, no skos) and holds one running lineage with a started item.
  Opening order: template --seed-only (lineage, mission, seed), urgency declare naming the seed, urgency add refusals, template (the chain).
  Expectations: every step exits 0, the register parses, the chain stands on the register's own namespace (not this register's), the lineage ends
  Backlogged with its ordinal next free, the seed exists once and is not started, the running lineage is paused, the metric class and definition
  are full IRIs, and a second run of the template does not rewrite the foundation. Exit 0 when every expectation holds.
"""
import glob, os, re, subprocess, sys, tempfile, json
import rdflib
HERE = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.dirname(HERE)
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
latest = lambda pat: sorted(glob.glob(os.path.join(HERE, pat)), key=sv)[-1]
if sys.argv[1:] == ["--deps"]:
    for pat in ("backlog_lineage_template_v*.py", "backlog_urgency_v*.py", "backlog_pipeline_verify_v*.py"): print(latest(pat))
    print(os.path.abspath(__file__)); sys.exit(0)
tpl, urg = latest("backlog_lineage_template_v*.py"), latest("backlog_urgency_v*.py")
bad = []
def expect(name, ok):
    print(("PASS  " if ok else "FAIL  ") + name)
    if not ok: bad.append(name)
B = rdflib.Namespace("http://example.org/backlog#"); EX = rdflib.Namespace("http://example.org/course#")
REG = """@prefix backlog: <http://example.org/backlog#> .
@prefix ex: <http://example.org/course#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
ex:Register a backlog:Backlog .
ex:L_Old a backlog:Lineage ; backlog:lineageOrdinal 7 ; backlog:hasLineageStatus backlog:LS_InProgress ; backlog:memberOfContainer ex:Register .
ex:Old_A a backlog:Story ; backlog:hasState backlog:InProgress ; backlog:belongsToLineage ex:L_Old .
"""
OBJ = lambda b, t, d: {"metric": "m", "unit": "u", "baseline": b, "target": t, "direction": d, "rationale": "r", "method": "x", "checkpoint": "2026-11-30T00:00:00Z"}
SPEC = {"lineage": "L_Urg", "key": "Urg", "title": "Urgent makeup exam", "prefix": "ex", "date": "2026-11-27T20:00:00Z", "container": "ex:Register",
        "mission": {"statement": "A makeup exam set is issued on time.", "source": "Owner, 2026-11-27", "decided_by": "Owner"}, "depth": "Depth_StoryDirect", "domain": "Domain_ContentTransformation",   # v1.0.1: template 1.3.0 opens a lineage whole or not at all
        "scope": {"text": "t", "area": "a", "area_measure": "m", "area_location": "l", "deliverables": [["d", "c"]], "exclusion": "e", "exclusion_why": "w", "entity_iri": "ex:Entity_Urg"},
        "goals": {"mission": "gm", "area": "ga", "contain": "gc"},
        "objectives": {"mission": OBJ(1, 0, "Decrease"), "area": OBJ(1, 0, "Decrease"), "contain": OBJ(0, 0, "Hold")},
        "seed": {"iri": "ST_Urg_Seed", "id": "URG-S1", "title": "Prepare the makeup exam", "ac": "Given a set When issued Then it is complete", "reach": 3, "impact": 2, "confidence": 0.8, "effort": 3, "deliverable": 0},
        "stories": ["ST_Urg_Seed"], "gaps": {"ActiveUse": "w"}}
def run(tool, *a):
    r = subprocess.run([sys.executable, "-B", tool, *a], capture_output=True, text=True); return r.returncode, r.stdout + r.stderr
def graph(p):
    g = rdflib.Graph(); g.parse(p, format="turtle"); return g
with tempfile.TemporaryDirectory() as d:
    reg, spec = os.path.join(d, "r.ttl"), os.path.join(d, "spec.json"); open(reg, "w").write(REG); json.dump(SPEC, open(spec, "w"))
    c, o = run(tpl, reg, spec, "--seed-only")
    expect("the seed and foundation are written on a register that binds neither core nor skos", c == 0)
    g = graph(reg)
    expect("the lineage takes the next free ordinal and is only Opened", (EX.L_Urg, B.lineageOrdinal, rdflib.Literal(8)) in g and (EX.L_Urg, B.hasLineageStatus, B.LS_Opened) in g)
    expect("the seed story is recorded, Proposed and not started", (EX.ST_Urg_Seed, B.hasState, B.Proposed) in g and (EX.ST_Urg_Seed, B.startedAt, None) not in g)
    c, o = run(urg, "declare", reg, "--lineage", str(EX.L_Old), "--reason", "makeup exam due", "--until", "2099-01-01T00:00:00Z", "--urgent", str(EX.ST_Urg_Seed))
    expect("declare names the seed as urgent and pauses the running lineage", c == 0 and "1 item(s) held" in o)
    g = graph(reg); u = next(g.subjects(rdflib.RDF.type, B.UrgentInterruption), None)
    expect("the interruption names the seed and the old item is Suspended", u is not None and (u, B.urgentItem, EX.ST_Urg_Seed) in g and (EX.Old_A, B.hasState, B.Suspended) in g)
    c, o = run(urg, "add", reg, "--interruption", str(u), "--urgent", str(EX.ST_Urg_Seed))
    expect("add refuses an item already named", c != 0 and "already named" in o)
    c, o = run(urg, "add", reg, "--interruption", str(u), "--urgent", str(EX.Nowhere))
    expect("add refuses an item that is not in the register", c != 0 and "not in the register" in o)
    c, o = run(tpl, reg, spec)
    expect("the chain is built, five stages, exit 0", c == 0 and o.count("digest") == 5)
    g = graph(reg)
    expect("the lineage ends Backlogged", (EX.L_Urg, B.hasLineageStatus, B.LS_Backlogged) in g)
    expect("the chain stands on the register's own namespace (stage outputs of the lineage)", sum(1 for _ in g.subjects(B.belongsToLineage, EX.L_Urg)) > 20 and not any("backlog-framework-register" in str(x) for x in g.all_nodes()))
    expect("the seed exists once and the chain links it to the objectives", sum(1 for _ in g.triples((EX.ST_Urg_Seed, rdflib.RDF.type, B.Story))) == 1 and (EX.ST_Urg_Seed, B.pursuesObjective, None) in g)
    expect("the metric class and definition are full IRIs", (None, rdflib.RDF.type, rdflib.URIRef("http://example.org/core#Metric")) in g and (None, rdflib.URIRef("http://www.w3.org/2004/02/skos/core#definition"), None) in g)
    t0 = open(reg).read(); c, o = run(tpl, reg, spec, "--seed-only"); expect("a second seed-only run rewrites nothing", c == 0 and open(reg).read() == t0 and "already present" in o)
    c, o = run(tpl, reg, spec.replace("spec.json", "none.json"))
    expect("a missing specification is refused plainly, not with a traceback", c == 2 and "REFUSED: no such file" in o and "Traceback" not in o)
    t1 = open(reg).read(); c, o = run(tpl, reg, spec)
    expect("a chain already written is not written a second time", c == 2 and "already written" in o and open(reg).read() == t1)
    # the reviewer's cases, kept (box 1 of Lineage 34)
    d2 = os.path.join(d, "two"); os.makedirs(d2)
    r2, s2 = os.path.join(d2, "r.ttl"), os.path.join(d2, "spec.json")
    sp2 = json.loads(json.dumps(SPEC)); sp2["lineage"] = "L_Two"; sp2["key"] = "Two"; sp2["scope"]["entity_iri"] = "ex:Entity_Two"; sp2["seed"]["iri"] = "ST_Two_Seed"; sp2["stories"] = ["ST_Two_Seed"]
    json.dump(sp2, open(s2, "w"))
    _bare = REG.replace("ex:L_Old a backlog:Lineage ;", "ex:L_Two a backlog:Lineage ; backlog:hasLineageStatus backlog:LS_Opened .\nex:L_Later a backlog:Lineage ;") + "\n"
    open(r2, "w").write(_bare)
    c, o = run(tpl, r2, s2, "--seed-only"); _seeded = open(r2).read(); c0, o0 = run(tpl, r2, s2)
    expect("v1.0.1: a chain for a lineage written by hand without its opening is refused, says what it lacks and writes nothing", c0 == 2 and "not opened whole" in o0 and "its depth" in o0 and open(r2).read() == _seeded)
    open(r2, "a").write("ex:L_Two backlog:openedWithProfile backlog:Profile_Template ; backlog:adoptsRuleSet backlog:RS_PlanBeforeStart ; backlog:hasLineageDepthLevel backlog:Depth_StoryDirect ; backlog:hasLineageArtifactDomain backlog:Domain_ContentTransformation .\n")
    c2, o2 = run(tpl, r2, s2); g2 = graph(r2)
    later = next(g2.objects(EX.L_Later, B.hasLineageStatus), None); two = next(g2.objects(EX.L_Two, B.hasLineageStatus), None)
    expect("the status moved is the lineage's own, never a later lineage's", c2 == 0 and two == B.LS_Backlogged and later == B.LS_InProgress)
    d3 = os.path.join(d, "three"); os.makedirs(d3); r3, s3 = os.path.join(d3, "r.ttl"), os.path.join(d3, "spec.json")
    open(r3, "w").write(REG.replace("@prefix backlog: <http://example.org/backlog#> .", "@prefix backlog: <http://other.org/b#> .")); json.dump(SPEC, open(s3, "w"))
    c, o = run(tpl, r3, s3); expect("a register that binds backlog to another namespace is refused", c == 2 and "binds \"backlog:\"" in o)
    d4 = os.path.join(d, "four"); os.makedirs(d4); r4, s4 = os.path.join(d4, "r.ttl"), os.path.join(d4, "spec.json")
    sp4 = json.loads(json.dumps(SPEC)); del sp4["seed"]; open(r4, "w").write(REG); json.dump(sp4, open(s4, "w"))
    c, o = run(tpl, r4, s4); expect("a story that is not in the register is refused, not given dangling links", c == 2 and "not in the register" in o)
    d5 = os.path.join(d, "five"); os.makedirs(d5); r5 = os.path.join(d5, "r.ttl")
    open(r5, "w").write(REG + 'ex:Late a backlog:Story ; backlog:hasState backlog:InProgress ; backlog:startedAt "2026-11-28T08:00:00+03:00"^^xsd:dateTime .\nex:Started a backlog:Story ; backlog:hasState backlog:InProgress ; backlog:startedAt "2026-11-28T08:00:00Z"^^xsd:dateTime .\n')
    c, o = run(urg, "declare", r5, "--lineage", str(EX.L_Old), "--reason", "r", "--until", "2099-01-01T00:00:00Z", "--urgent", str(EX.Started))
    expect("declare refuses an urgent item that started already", c != 0 and "started already" in o)
    r6 = os.path.join(d5, "r6.ttl"); open(r6, "w").write(REG + 'ex:Late a backlog:Story ; backlog:hasState backlog:Proposed ; backlog:startedAt "2026-11-28T08:00:00+03:00"^^xsd:dateTime .\nex:Early a backlog:Story ; backlog:hasState backlog:Proposed .\nex:U1 a backlog:UrgentInterruption ; backlog:interruptsLineage ex:L_Old ; backlog:urgencyDeclaredAt "2026-11-28T06:53:38Z"^^xsd:dateTime ; backlog:urgentItem ex:Early .\n')
    c, o = run(urg, "add", r6, "--interruption", str(EX.U1), "--urgent", str(EX.Late))
    expect("add compares instants, not text: +03:00 08:00 is before 06:53Z", c != 0 and "started before" in o)
print("RESULT:", "PASS" if not bad else "FAIL " + str(bad)); sys.exit(1 if bad else 0)
