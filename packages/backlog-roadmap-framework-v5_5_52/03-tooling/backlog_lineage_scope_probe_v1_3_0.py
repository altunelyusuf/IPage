#!/usr/bin/env python3
# register-use: scoped; lineages L_SimplifiedProfile
# (audited 2026-12-01: of the records of the register it judges those of the one lineage it names, on scratch copies)
"""backlog_lineage_scope_probe v1.3.0 (Lineage 36, CT-S29 and CT-S31: the governing link connects two lineages; two rules read the order of an objective's readings derived once per check; they answer as their earlier text did and their cost grows with the readings, not their cube) -- v1.2.0 (Lineage 36, CT-S24 and CT-S25: the rule of external blockers skips a withdrawn member; four rules of the shapes are written so their cost grows with the register and not with its square; each answers as its earlier text did on planted cases, and the one whose cost grew fastest is timed on generated registers of two sizes) -- v1.1.2 (Lineage 36, CT-S7: run with no argument it takes the newest register beside it, so the gate, which gives a probe no argument, can run it; it passed whenever it was given the register) -- v1.1.1 (Lineage 36, CT-S4: one planted fault depended on the state of a live story and is replaced by one that holds in every state) -- v1.1.0 (Lineage 33, box 66; v1.1.0 after review r1: faults on checkpoints, observations and gaps, on the records the box tool writes, and a pyshacl that fails): a step checked against a lineage's own records (the box tool's `--scope lineage`) still refuses what the whole-register check refuses on that lineage, and is fast.
Usage: probe REGISTER [--lineage L_SimplifiedProfile]. Cases, each on a scratch copy of the register: the register as it is holds no violation on the lineage; each planted fault (an objective with no checkpoint, a story with no identifier, a stage output that consumes nothing) is named by the lineage-scope check; a lineage-scope check ends within 180 seconds; the generated chain's fingerprints reproduce; the box tool refuses a scope that is neither `lineage` nor `register`; the box tool reads the validator's lineage output. Exit 0 when every case holds."""
import os, re, sys, glob, time, shutil, subprocess, tempfile, importlib.util, json
HERE = os.path.dirname(os.path.abspath(__file__))
def newest(stem):
    return sorted(glob.glob(os.path.join(HERE, stem + "_v*.py")), key=lambda f: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)", f)[0]])[-1]
if sys.argv[1:] == ["--deps"]:
    for s in ("backlog_validate", "backlog_box_step", "backlog_pipeline_verify"): print(newest(s))
    print(sorted(glob.glob(os.path.join(os.path.dirname(HERE), "02-shacl-safeguards", "backlog_shacl_v*.ttl")), key=lambda f: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)", f)[0]])[-1])
    print(os.path.abspath(__file__)); sys.exit(0)
def _newest_register():
    fs = glob.glob(os.path.join(os.path.dirname(HERE), "01-ontologies", "backlog_abox_v*.ttl"))
    return sorted(fs, key=lambda f: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)", f)[0]])[-1]
REG = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else _newest_register(); LIN = sys.argv[sys.argv.index("--lineage") + 1] if "--lineage" in sys.argv else "L_SimplifiedProfile"
VAL, BOX, PV = newest("backlog_validate"), newest("backlog_box_step"), newest("backlog_pipeline_verify")
FAILS = []; N = [0]
def expect(what, ok, extra=""):
    N[0] += 1
    if not ok: FAILS.append(what); print("FAIL ", what, extra)
def lineage_check(path):
    t0 = time.time(); r = subprocess.run([sys.executable, "-B", VAL, path, "--validate-lineage", LIN], capture_output=True, text=True)
    return r.stdout, time.time() - t0
text = open(REG, encoding="utf-8").read()
def planted(old, new):
    assert text.count(old) >= 1, old
    d = tempfile.mkdtemp(); p = os.path.join(d, "register.ttl"); open(p, "w", encoding="utf-8").write(text.replace(old, new, 1)); return p
out, secs = lineage_check(REG)
expect("the register as it is holds no violation on the lineage", "0 Violation" in out, out[-300:])
expect("a lineage-scope check ends within 180 seconds", secs < 180, "%.0f s" % secs)
faults = [("an objective with no checkpoint is named", "backlog:hasCheckpoint fw:CP_SPR_Mission ;", "", "Obj_SPR_Mission"),
          # v1.1.1: was "a story with no responsible executor"; that rule does not hold a Done story, and the story was finished in box 66, so the planted fault stopped
          # being one (found on 2026-11-29 when the validator changed and the probe ran again). The identifier is owed in every state.
          ("a story with no identifier is named", "    backlog:hasIdentifier \"SPR-S1\" ; backlog:hasTitle", "    backlog:hasTitle", "ST_SPR_Seed"),
          ("a stage output that consumes nothing is named", "backlog:consumesOutput fw:Out_Mission_SimplifiedProfile ;", "", "Out_Scope_SimplifiedProfile")]
for what, old, new, focus in faults:
    p = planted(old, new); o, _ = lineage_check(p); shutil.rmtree(os.path.dirname(p))
    expect(what, "1 Violation" in o and focus in o, o[-300:])
more = [("a checkpoint with no date is named", "backlog:checkpointDate \"2026-11-27T00:00:00Z\"^^xsd:dateTime .", ".", "CP_SPR_Mission"),
        ("an observation with no value is named", "backlog:hasObservedValue 250.0 ;", "", "Obs_SPR_Mission"),
        ("a plan baseline written by the box tool with no time is named", "backlog:baselinedAt \"2026-11-24T16:16:46Z\"^^xsd:dateTime ;", "", "PB_SPR_66"),
        ("a gap with no reason is named", "backlog:hasGapReason \"Not yet in use: the template tool is built in this lineage and used live only after its proof.\" .", ".", "Gap_SPR_ActiveUse")]
for what, old2, new2, focus in more:
    p = planted(old2, new2) if text.count(old2) else None
    if p is None:
        expect(what + " (the planted text exists)", False, old2[:60]); continue
    o, _ = lineage_check(p); shutil.rmtree(os.path.dirname(p))
    expect(what, "1 Violation" in o and focus in o, o[-300:])
d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "pyshacl")); open(os.path.join(d, "pyshacl", "__init__.py"), "w").write("")
open(os.path.join(d, "pyshacl", "__main__.py"), "w").write("import sys; sys.exit(1)\n")
env = dict(os.environ, PYTHONPATH=d + os.pathsep + os.environ.get("PYTHONPATH", ""))
r = subprocess.run([sys.executable, "-B", VAL, REG, "--validate-lineage", LIN], capture_output=True, text=True, env=env); shutil.rmtree(d)
expect("a pyshacl that fails is not read as a clean report", r.returncode == 2 and "safe profile source" not in r.stdout, r.stdout[-200:])
r = subprocess.run([sys.executable, "-B", PV, REG, "--lineage", LIN], capture_output=True, text=True)
expect("the fingerprints of the generated chain reproduce", "VERDICT     : PASS" in r.stdout, r.stdout[-300:])
sp = importlib.util.spec_from_file_location("boxstep", BOX); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
sample = "VALIDATE-LINEAGE: X\ncounts      : 1 Violation, 0 Warning, 0 Info\n  - Violation http://example.org/x#A: L1: a thing.\nVERDICT     : NOT a safe profile source\n"
expect("the box tool reads the validator's lineage output", m.parse_lineage_violations(sample) == {("http://example.org/x#A", "L1: a thing.")}, str(m.parse_lineage_violations(sample)))
r = subprocess.run([sys.executable, "-B", BOX, REG, "--scope", "everything", "owes", "LS_InProgress"], capture_output=True, text=True)
expect("the box tool refuses a scope that is neither lineage nor register", "REFUSED" in r.stdout, r.stdout[-200:])
# ---- v1.2.0 (CT-S24, handover of the SEN0401 slides lineage session): four rules whose cost grew with the square of the register ----
import time as _time, rdflib as _rdf, pyshacl as _psh
SHAPES_FILE = sorted(glob.glob(os.path.join(os.path.dirname(HERE), "02-shacl-safeguards", "backlog_shacl_v*.ttl")), key=lambda f: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)", f)[0]])[-1]
_SHT = open(SHAPES_FILE, encoding="utf-8").read()
_PRE = "@prefix sh: <http://www.w3.org/ns/shacl#> .\n@prefix backlog: <http://example.org/backlog#> .\n@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .\n"
OLD = json.loads('{"IterationOnePackageShape": "backlog:IterationOnePackageShape a sh:NodeShape ;\\n    sh:targetClass backlog:Iteration ;\\n    sh:severity sh:Violation ;\\n    rdfs:label \\"An iteration plans items of one package only, so that finishing a package\'s sprints leaves the package ready (G220)\\"@en ;\\n    backlog:provenByFixture \\"03-tooling/fixtures/fixture_negative\\" ;\\n    backlog:fixtureCaseName \\"RNP_SPRINT_MIXED\\" ;\\n    sh:sparql [ a sh:SPARQLConstraint ;\\n        sh:message \\"RNP_SPRINT_MIXED: this iteration plans items of two different packages in a lineage that adopts RS_PackagesRequired. A sprint takes its items from one package; plan the other package\'s items in a sprint of their own.\\" ;\\n        sh:prefixes [ sh:declare [ sh:prefix \\"backlog\\" ; sh:namespace \\"http://example.org/backlog#\\"^^xsd:anyURI ] ] ;\\n        sh:select \\"\\"\\"SELECT $this WHERE {\\n            ?pe1 backlog:plannedInto $this ; backlog:plansItem ?i1 . ?pe2 backlog:plannedInto $this ; backlog:plansItem ?i2 .\\n            ?i1 backlog:belongsToLineage ?lin . ?lin backlog:adoptsRuleSet backlog:RS_PackagesRequired .\\n            ?i1 backlog:memberOfContainer ?p1 . ?p1 a backlog:Package . ?i2 backlog:memberOfContainer ?p2 . ?p2 a backlog:Package .\\n            FILTER (?p1 != ?p2)\\n        }\\"\\"\\" ] .\\n\\n", "TransitionNamesWhoShape": "backlog:TransitionNamesWhoShape a sh:NodeShape ;\\n    sh:targetClass backlog:TransitionEvent ;\\n    sh:severity sh:Violation ;\\n    rdfs:label \\"A status move names who made it (G118)\\"@en ;\\n    backlog:provenByFixture \\"03-tooling/fixtures/fixture_negative\\" ;\\n    backlog:fixtureCaseName \\"ACC_MOVE_ANON\\" ;\\n    sh:sparql [ a sh:SPARQLConstraint ;\\n        sh:message \\"G118: this recorded move of a work item names no transitionedByExecutor, in the scope of an adoption of RS_AgentAccountability. A status change whose maker is not recorded cannot be audited: name the person, or for an agent the run.\\" ;\\n        sh:prefixes [ sh:declare [ sh:prefix \\"backlog\\" ; sh:namespace \\"http://example.org/backlog#\\"^^xsd:anyURI ] , [ sh:prefix \\"rdfs\\" ; sh:namespace \\"http://www.w3.org/2000/01/rdf-schema#\\"^^xsd:anyURI ] ] ;\\n        sh:select \\"\\"\\"SELECT $this WHERE {\\n            { $this backlog:transitionedItem ?item .\\n              FILTER NOT EXISTS { $this backlog:transitionedByExecutor ?e } }\\n            { ?reg backlog:adoptsRuleSet backlog:RS_AgentAccountability .\\n              FILTER NOT EXISTS { ?reg a backlog:Lineage }\\n              OPTIONAL { ?reg backlog:ruleSetAdoptedAt ?at }\\n              FILTER ( !BOUND(?at) || NOT EXISTS { ?item backlog:finishedAt ?fin . FILTER ( ?fin < ?at ) } ) }\\n            UNION\\n            { ?reg a backlog:Lineage ; backlog:adoptsRuleSet backlog:RS_AgentAccountability .\\n              { ?item backlog:belongsToLineage ?reg } UNION { ?item backlog:admittedByOutput ?o . ?o backlog:belongsToLineage ?reg } }\\n        }\\"\\"\\" ] .\\n\\n", "GovernedDoneShape": "backlog:GovernedDoneShape a sh:NodeShape ;\\n    sh:targetClass backlog:WorkItem ;\\n    sh:severity sh:Violation ;\\n    rdfs:label \\"Governed completion (L3)\\"@en ;\\n    sh:sparql [ a sh:SPARQLConstraint ;\\n        sh:message \\"L3: a Done item must be anchored by verified test or release evidence; review evidence alone is insufficient. An ExecutionTask inherits this from the item it was planned from -- measured on the loan-desk test drive, 2026-09-11: removing the story\'s own value made this rule fire on all fourteen process tasks, while removing the planning event did not. The wording said \'a compliant PlanningEvent-linked parent\', which described the link rather than the bearer. It may never be waived unconditionally.\\" ;\\n        sh:prefixes [ sh:declare [ sh:prefix \\"backlog\\" ; sh:namespace \\"http://example.org/backlog#\\"^^xsd:anyURI ] ] ;\\n        sh:select \\"\\"\\"SELECT $this WHERE {\\n            $this backlog:hasState backlog:Done .\\n            FILTER NOT EXISTS {\\n                $this backlog:hasEvidence ?e .\\n                ?e backlog:evidenceVerified true .\\n                { ?e a backlog:TestEvidence } UNION { ?e a backlog:ReleaseEvidence }\\n            }\\n            FILTER NOT EXISTS {\\n                $this a backlog:ExecutionTask .\\n                ?pe backlog:producesTask $this ; backlog:plansItem ?parent .\\n                ?parent backlog:hasEvidence ?e2 . ?e2 backlog:evidenceVerified true .\\n                { ?e2 a backlog:TestEvidence } UNION { ?e2 a backlog:ReleaseEvidence }\\n            }\\n        }\\"\\"\\" ] ;\\n    sh:sparql [ a sh:SPARQLConstraint ;\\n        sh:message \\"L3: a Done item must record when it was last individually re-verified (lastAuditedAt); absence means unchecked, not fine. An ExecutionTask inherits this from the item it was planned from -- measured on the loan-desk test drive, 2026-09-11: removing the story\'s own value made this rule fire on all fourteen process tasks, while removing the planning event did not. The wording said \'a compliant PlanningEvent-linked parent\', which described the link rather than the bearer. It may never be waived unconditionally.\\" ;\\n        sh:prefixes [ sh:declare [ sh:prefix \\"backlog\\" ; sh:namespace \\"http://example.org/backlog#\\"^^xsd:anyURI ] ] ;\\n        sh:select \\"\\"\\"SELECT $this WHERE {\\n            $this backlog:hasState backlog:Done .\\n            FILTER NOT EXISTS { $this backlog:lastAuditedAt ?t }\\n            FILTER NOT EXISTS {\\n                $this a backlog:ExecutionTask .\\n                ?pe backlog:producesTask $this ; backlog:plansItem ?parent .\\n                ?parent backlog:lastAuditedAt ?t2 .\\n            }\\n        }\\"\\"\\" ] .\\n\\n", "VerifierGrantorShape": "backlog:VerifierGrantorShape a sh:NodeShape ;\\n    sh:targetObjectsOf backlog:verifiedBy ;\\n    sh:severity sh:Violation ;\\n    rdfs:label \\"At or above the approval level a person grants the verifier its access (G184)\\"@en ;\\n    backlog:provenByFixture \\"03-tooling/fixtures/fixture_negative\\" ;\\n    backlog:fixtureCaseName \\"VS_GRANTOR\\" ;\\n    sh:sparql [ a sh:SPARQLConstraint ;\\n        sh:message \\"VS_GRANTOR: this verifier run checked work at or above the humanApprovalLevel of its lineage and its grant was not given by a person or a human team.\\" ;\\n        sh:prefixes [ sh:declare [ sh:prefix \\"backlog\\" ; sh:namespace \\"http://example.org/backlog#\\"^^xsd:anyURI ] , [ sh:prefix \\"agsys\\" ; sh:namespace \\"http://example.org/agentic-systems#\\"^^xsd:anyURI ] ] ;\\n        sh:select \\"\\"\\"SELECT $this WHERE {\\n            ?item backlog:verifiedBy $this .\\n            ?lin a backlog:Lineage ; backlog:adoptsRuleSet backlog:RS_VerifierSession .\\n            { ?item backlog:belongsToLineage ?lin } UNION { ?item backlog:admittedByOutput ?o . ?o backlog:belongsToLineage ?lin }\\n            ?lin backlog:humanApprovalLevel ?lv . ?item backlog:integrityLevel ?il . FILTER (?il >= ?lv)\\n            $this agsys:startedUnderGrant ?g . ?g agsys:grantedBy ?by .\\n            FILTER ( NOT EXISTS { ?by a ?k . FILTER (?k IN (backlog:Executor_IndividualHuman, backlog:Executor_HumanTeam)) }\\n                     || EXISTS { ?by a ?k2 . FILTER (?k2 IN (backlog:Executor_SingleAgent, backlog:Executor_AgentTeam, backlog:Executor_AgentFederation, backlog:ExecutorInstance)) } )\\n        }\\"\\"\\" ] .\\n\\n"}')   # the texts of shapes 1.237.0, kept to show that each rewritten rule answers as it did
_SHNS = "http://www.w3.org/ns/shacl#"
def shape_now(name):
    m = re.search(r"^backlog:%s a sh:NodeShape ;.*?\n\n" % name, _SHT, re.M | re.S); return m.group(0) if m else ""
def judged(shape_text, data):
    sg = _rdf.Graph(); sg.parse(data=_PRE + shape_text, format="turtle"); dg = _rdf.Graph(); dg.parse(data=data, format="turtle")
    t0 = _time.time(); _c, rg, _x = _psh.validate(dg, shacl_graph=sg, advanced=True, inference="none")
    return {str(rg.value(r, _rdf.URIRef(_SHNS + "focusNode"))).split("#")[-1] for r in rg.subjects(_rdf.RDF.type, _rdf.URIRef(_SHNS + "ValidationResult"))}, _time.time() - t0
P = "@prefix backlog: <http://example.org/backlog#> .\n@prefix s: <http://example.org/s#> .\n@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n@prefix agsys: <http://example.org/agentic-systems#> .\n"
CASES = {
 "TransitionNamesWhoShape": [(P + """s:Reg a backlog:Backlog ; backlog:adoptsRuleSet backlog:RS_AgentAccountability ; backlog:ruleSetAdoptedAt "2026-01-10T00:00:00Z"^^xsd:dateTime .
s:A1 backlog:finishedAt "2026-01-05T00:00:00Z"^^xsd:dateTime . s:MA1 a backlog:TransitionEvent ; backlog:transitionedItem s:A1 .
s:A2 backlog:finishedAt "2026-01-20T00:00:00Z"^^xsd:dateTime . s:MA2 a backlog:TransitionEvent ; backlog:transitionedItem s:A2 .
s:MA3 a backlog:TransitionEvent ; backlog:transitionedItem s:A3 .
s:MA4 a backlog:TransitionEvent ; backlog:transitionedItem s:A4 ; backlog:transitionedByExecutor s:Run .
""", {"MA2", "MA3"}, "adopted by the register, with a date: a move of an item finished before the adoption is not judged"),
   (P + """s:L a backlog:Lineage ; backlog:adoptsRuleSet backlog:RS_AgentAccountability . s:L2 a backlog:Lineage .
s:B1 backlog:belongsToLineage s:L . s:MB1 a backlog:TransitionEvent ; backlog:transitionedItem s:B1 .
s:B2 backlog:admittedByOutput s:O . s:O backlog:belongsToLineage s:L . s:MB2 a backlog:TransitionEvent ; backlog:transitionedItem s:B2 .
s:B3 backlog:belongsToLineage s:L2 . s:MB3 a backlog:TransitionEvent ; backlog:transitionedItem s:B3 .
""", {"MB1", "MB2"}, "adopted by a lineage: its own items and the items its outputs admitted")],
 "IterationOnePackageShape": [(P + """s:LP a backlog:Lineage ; backlog:adoptsRuleSet backlog:RS_PackagesRequired . s:LN a backlog:Lineage .
s:P1 a backlog:Package . s:P2 a backlog:Package . s:It1 a backlog:Iteration . s:It2 a backlog:Iteration . s:It3 a backlog:Iteration . s:It4 a backlog:Iteration .
s:a backlog:belongsToLineage s:LP ; backlog:memberOfContainer s:P1 . s:b backlog:belongsToLineage s:LP ; backlog:memberOfContainer s:P2 .
s:c backlog:belongsToLineage s:LP ; backlog:memberOfContainer s:P1 . s:d backlog:belongsToLineage s:LN ; backlog:memberOfContainer s:P1 . s:e backlog:belongsToLineage s:LN ; backlog:memberOfContainer s:P2 .
s:f backlog:belongsToLineage s:LN ; backlog:memberOfContainer s:P1 . s:g backlog:belongsToLineage s:LP ; backlog:memberOfContainer s:P2 .
s:e1 backlog:plannedInto s:It1 ; backlog:plansItem s:a . s:e2 backlog:plannedInto s:It1 ; backlog:plansItem s:b .
s:e3 backlog:plannedInto s:It2 ; backlog:plansItem s:a . s:e4 backlog:plannedInto s:It2 ; backlog:plansItem s:c .
s:e5 backlog:plannedInto s:It3 ; backlog:plansItem s:d . s:e6 backlog:plannedInto s:It3 ; backlog:plansItem s:e .
s:e7 backlog:plannedInto s:It4 ; backlog:plansItem s:f . s:e8 backlog:plannedInto s:It4 ; backlog:plansItem s:g .
""", {"It1", "It4"}, "two packages in one sprint of an adopting lineage, whichever of the two items belongs to it; one package, or a lineage that does not adopt, is not judged")],
 "GovernedDoneShape": [(P + """s:G1 a backlog:WorkItem ; backlog:hasState backlog:Done ; backlog:lastAuditedAt "2026-01-01T00:00:00Z"^^xsd:dateTime .
s:G2 a backlog:WorkItem ; backlog:hasState backlog:Done ; backlog:lastAuditedAt "2026-01-01T00:00:00Z"^^xsd:dateTime ; backlog:hasEvidence s:EG2 . s:EG2 a backlog:TestEvidence ; backlog:evidenceVerified true .
s:G3 a backlog:WorkItem ; backlog:hasState backlog:Done ; backlog:lastAuditedAt "2026-01-01T00:00:00Z"^^xsd:dateTime ; backlog:hasEvidence s:EG3 . s:EG3 a backlog:ReleaseEvidence ; backlog:evidenceVerified true .
s:G4 a backlog:WorkItem ; backlog:hasState backlog:Done ; backlog:lastAuditedAt "2026-01-01T00:00:00Z"^^xsd:dateTime ; backlog:hasEvidence s:EG4 . s:EG4 a backlog:DemoRun ; backlog:evidenceVerified true .
s:G5 a backlog:WorkItem ; backlog:hasState backlog:Done ; backlog:lastAuditedAt "2026-01-01T00:00:00Z"^^xsd:dateTime ; backlog:hasEvidence s:EG5 . s:EG5 a backlog:TestEvidence .
s:G6 a backlog:WorkItem , backlog:ExecutionTask ; backlog:hasState backlog:Done . s:PG6 backlog:producesTask s:G6 ; backlog:plansItem s:G2 .
s:G7 a backlog:WorkItem ; backlog:hasState backlog:Done ; backlog:hasEvidence s:EG7 . s:EG7 a backlog:TestEvidence ; backlog:evidenceVerified true .
""", {"G1", "G4", "G5", "G7"}, "evidence of a kind that counts, verified, on the item or on the item that planned a task; and a time of the last audit")],
 "VerifierGrantorShape": [(P + """s:LV a backlog:Lineage ; backlog:adoptsRuleSet backlog:RS_VerifierSession ; backlog:humanApprovalLevel 2 .
s:ag a backlog:Executor_SingleAgent . s:hu a backlog:Executor_IndividualHuman .
s:V1 backlog:belongsToLineage s:LV ; backlog:integrityLevel 3 ; backlog:verifiedBy s:X1 . s:X1 agsys:startedUnderGrant s:g1 . s:g1 agsys:grantedBy s:ag .
s:V2 backlog:belongsToLineage s:LV ; backlog:integrityLevel 3 ; backlog:verifiedBy s:X2 . s:X2 agsys:startedUnderGrant s:g2 . s:g2 agsys:grantedBy s:hu .
s:V3 backlog:belongsToLineage s:LV ; backlog:integrityLevel 1 ; backlog:verifiedBy s:X3 . s:X3 agsys:startedUnderGrant s:g3 . s:g3 agsys:grantedBy s:ag .
s:V4 backlog:admittedByOutput s:O ; backlog:integrityLevel 2 ; backlog:verifiedBy s:X4 . s:O backlog:belongsToLineage s:LV . s:X4 agsys:startedUnderGrant s:g4 . s:g4 agsys:grantedBy s:ag .
""", {"X1", "X4"}, "a verifier started under an agent's grant, at or above the level that needs a person, through the lineage or an output it admitted")]}
for name, cases in CASES.items():
    now = shape_now(name)
    expect("S: the shapes file holds %s" % name, bool(now))
    for data, want, why in cases:
        got_new, _ = judged(now, data); got_old, _ = judged(OLD[name], data)
        if name == "TransitionNamesWhoShape" and "adopted by the register" in why:
            # the earlier text judged the date of the adoption against any item of the register, not the moved one: one item finished before the adoption
            # silenced the rule for every move (found by this case, 2026-12-01). The rewritten rule judges the moved item, as the rule's own message says.
            expect("S: %s judges the moved item against the date of the adoption (%s); the earlier text found none of them" % (name, why), got_new == want and got_old == set(), "new %s old %s want %s" % (sorted(got_new), sorted(got_old), sorted(want)))
            continue
        expect("S: %s answers as its earlier text did, and as planted (%s)" % (name, why), got_new == got_old == want, "new %s old %s want %s" % (sorted(got_new), sorted(got_old), sorted(want)))
# a rewrite that drops a branch is caught by the cases
_bad = shape_now("TransitionNamesWhoShape").replace("|| EXISTS { ?item backlog:admittedByOutput ?o", "|| EXISTS { ?item backlog:admittedByOutputNever ?o")
got, _ = judged(_bad, CASES["TransitionNamesWhoShape"][1][0])
expect("S: a rewrite that loses the branch of the items an output admitted is caught by the cases", _bad != shape_now("TransitionNamesWhoShape") and got != CASES["TransitionNamesWhoShape"][1][1], sorted(got))
def synth(n):
    """N items of one lineage that adopts the rule set, planned two to a sprint, a few sprints taking two packages."""
    L = [P, "s:Lin a backlog:Lineage ; backlog:adoptsRuleSet backlog:RS_PackagesRequired ."]
    for i in range(n):
        L.append("s:I%d backlog:belongsToLineage s:Lin ; backlog:memberOfContainer s:P%d . s:PE%d backlog:plannedInto s:It%d ; backlog:plansItem s:I%d ." % (i, i // 2 + (i % 2 if i % 7 == 0 else 0), i, i // 2, i))
    for j in range(n // 2 + 2): L.append("s:It%d a backlog:Iteration . s:P%d a backlog:Package ." % (j, j))
    return "\n".join(L) + "\n"
def growth(text, n):
    a, ta = judged(text, synth(n)); b, tb = judged(text, synth(2 * n)); return tb / max(ta, 1e-3), ta, tb, a, b
g_new = growth(shape_now("IterationOnePackageShape"), 30)
expect("S: the sprint-and-package rule takes less than four times as long on a register twice as large (%.2f s -> %.2f s)" % (g_new[1], g_new[2]), g_new[0] < 4.0, "ratio %.1f" % g_new[0])
g_old = growth(OLD["IterationOnePackageShape"], 15)
expect("S: its earlier text takes more than six times as long on a register twice as large (%.2f s -> %.2f s), so the case can fail" % (g_old[1], g_old[2]), g_old[0] > 6.0, "ratio %.1f" % g_old[0])
expect("S: on the generated registers the rule finds the sprints that take two packages", len(g_new[3]) > 0 and len(g_new[4]) > len(g_new[3]), "%d, %d" % (len(g_new[3]), len(g_new[4])))
# ---- v1.2.0 (CT-S25, IPage handover of 2026-12-01): the rule of external blockers skips a withdrawn member, and keeps a cancelled dependency of a live one ----
def blockers(data):
    m = re.search(r"^backlog:ExternalBlockerRule a sh:NodeShape ;.*?sh:construct \"\"\"(.*?)\"\"\"", _SHT, re.M | re.S)
    if not m: return None
    g = _rdf.Graph(); g.parse(data=data, format="turtle"); q = "PREFIX backlog: <http://example.org/backlog#>\n" + m.group(1)
    out = set()
    for box in g.subjects(_rdf.RDF.type, _rdf.URIRef("http://example.org/backlog#Iteration")):
        for t in g.query(q.replace("$this", "<%s>" % box)): out.add((str(t[0]).split("#")[-1], str(t[2]).split("#")[-1]))
    return out
_R4 = P + """s:Box a backlog:Iteration . s:Box2 a backlog:Iteration . s:Box3 a backlog:Iteration .
s:Withdrawn a backlog:Story ; backlog:hasState backlog:Cancelled ; backlog:memberOfContainer s:Box ; backlog:dependsOn s:CancelledRepair .
s:Successor a backlog:Story ; backlog:hasState backlog:Done ; backlog:memberOfContainer s:Box .
s:CancelledRepair a backlog:Story ; backlog:hasState backlog:Cancelled .
s:Live a backlog:Story ; backlog:hasState backlog:InProgress ; backlog:memberOfContainer s:Box2 ; backlog:dependsOn s:CancelledRepair .
s:Withdrawn3 a backlog:Story ; backlog:hasState backlog:Cancelled ; backlog:memberOfContainer s:Box3 ; backlog:dependsOn s:Open .
s:Live3 a backlog:Story ; backlog:hasState backlog:Done ; backlog:memberOfContainer s:Box3 ; backlog:dependsOn s:Open .
s:Open a backlog:Story ; backlog:hasState backlog:InProgress .
"""
got = blockers(_R4)
expect("R4: the handover's case: a withdrawn member's cancelled dependency does not block its box; a live member's cancelled dependency still blocks; a live member's open dependency blocks once, the withdrawn one adds nothing",
       got == {("Box2", "CancelledRepair"), ("Box3", "Open")}, sorted(got or []))
_SHT_KEEP = _SHT; _SHT = _SHT.replace("                FILTER NOT EXISTS { ?m backlog:hasState backlog:Cancelled }   # v1.238.0 (CT-S25): a withdrawn member needs nothing\n", "")
got_old = blockers(_R4); _SHT = _SHT_KEEP
expect("R4: the earlier text of the rule blocks the box of the handover's case, so the case can fail", _SHT_KEEP.count("a withdrawn member needs nothing") == 1 and ("Box", "CancelledRepair") in (got_old or set()), sorted(got_old or []))
# ---- v1.3.0 (CT-S29, SEN0401 handover of 2026-12-02): the reading before an item and the latest reading, from the order derived once per check ----
OLD2 = json.loads('{"IneffectiveCorrectiveAttemptAdvisoryShape": "backlog:IneffectiveCorrectiveAttemptAdvisoryShape a sh:NodeShape ;\\n    sh:targetClass backlog:WorkItem ;\\n    sh:severity sh:Warning ;\\n    rdfs:label \\"Advisory: a real corrective attempt closed without moving its objective (FM_IneffectiveCorrectiveAction)\\"@en ;\\n    sh:sparql [ a sh:SPARQLConstraint ;\\n        sh:message \\"Advisory (FM_IneffectiveCorrectiveAction): this work item was asserted via metricMovableBy, reached Done or Cancelled, and its objective\'s own observation at or after this item\'s finishedAt was no better than its observation at or before this item\'s startedAt. Replaces a fixed attempt-count (G61\'s own original 2-or-more threshold, which had no objective grounding) with a real, single-instance comparison: whether THIS attempt actually moved the metric is checkable from the data itself, and one confirmed instance is real evidence regardless of how many attempts are still open. Deliberately Warning, not Violation, for the identical reason G61 already gave -- this framework will not force the conclusion, only surface the pattern.\\" ;\\n        sh:prefixes [ sh:declare [ sh:prefix \\"backlog\\" ; sh:namespace \\"http://example.org/backlog#\\"^^xsd:anyURI ] ] ;\\n        sh:select \\"\\"\\"SELECT $this WHERE {\\n            $this backlog:hasState ?ws . FILTER (?ws IN (backlog:Done, backlog:Cancelled))\\n            $this backlog:startedAt ?started ; backlog:finishedAt ?finished .\\n            ?obj backlog:metricMovableBy $this ; backlog:hasTargetValue ?t ; backlog:hasTargetDirection ?d .\\n            ?before backlog:observationFor ?obj ; backlog:hasObservedValue ?vb ; backlog:observedAt ?atb .\\n            FILTER (?atb <= ?started)\\n            FILTER NOT EXISTS {\\n                ?laterb backlog:observationFor ?obj ; backlog:observedAt ?latb .\\n                FILTER (?latb > ?atb && ?latb <= ?started)\\n            }\\n            ?after backlog:observationFor ?obj ; backlog:hasObservedValue ?va ; backlog:observedAt ?ata .\\n            FILTER (?ata >= ?finished)\\n            FILTER NOT EXISTS {\\n                ?latera backlog:observationFor ?obj ; backlog:observedAt ?lata .\\n                FILTER (?lata > ?ata)\\n            }\\n            FILTER ((?d = backlog:Dir_Decrease && ?va >= ?vb) ||\\n                    (?d = backlog:Dir_Increase && ?va <= ?vb) ||\\n                    (?d = backlog:Dir_Hold && ?va != ?vb))\\n        }\\"\\"\\" ] .\\n\\n", "MeasurementAnalysisRequiredShape": "backlog:MeasurementAnalysisRequiredShape a sh:NodeShape ;\\n    sh:targetClass backlog:WorkItem ;\\n    sh:severity sh:Violation ;\\n    rdfs:label \\"A confirmed pattern is recorded as a real finding, not left as an unread signal (L3)\\"@en ;\\n    sh:sparql [ a sh:SPARQLConstraint ;\\n        sh:message \\"L3: this work item\'s own bracketing observations confirm FM_IneffectiveCorrectiveAction (the identical condition IneffectiveCorrectiveAttemptAdvisoryShape reports), and no RetrospectiveFinding relatesToWorkItem it. Detecting the pattern is not the same as interpreting it -- a measurement nobody analysed is a number, not a conclusion, and this framework\'s own real corrective-action work (G60-G62) exists precisely so that a confirmed signal cannot sit unread. Distinct from the advisory: this does not require a decision about WHAT the finding says, only that one exists. Violation, not Warning -- unlike choosing between continuing, redefining, or abandoning (a real judgement this framework will not force), recording that the pattern was seen and considered is not a judgement, it is bookkeeping this register already requires everywhere else.\\" ;\\n        sh:prefixes [ sh:declare [ sh:prefix \\"backlog\\" ; sh:namespace \\"http://example.org/backlog#\\"^^xsd:anyURI ] ] ;\\n        sh:select \\"\\"\\"SELECT $this WHERE {\\n            $this backlog:hasState ?ws . FILTER (?ws IN (backlog:Done, backlog:Cancelled))\\n            $this backlog:startedAt ?started ; backlog:finishedAt ?finished .\\n            ?obj backlog:metricMovableBy $this ; backlog:hasTargetValue ?t ; backlog:hasTargetDirection ?d .\\n            ?before backlog:observationFor ?obj ; backlog:hasObservedValue ?vb ; backlog:observedAt ?atb .\\n            FILTER (?atb <= ?started)\\n            FILTER NOT EXISTS {\\n                ?laterb backlog:observationFor ?obj ; backlog:observedAt ?latb .\\n                FILTER (?latb > ?atb && ?latb <= ?started)\\n            }\\n            ?after backlog:observationFor ?obj ; backlog:hasObservedValue ?va ; backlog:observedAt ?ata .\\n            FILTER (?ata >= ?finished)\\n            FILTER NOT EXISTS {\\n                ?latera backlog:observationFor ?obj ; backlog:observedAt ?lata .\\n                FILTER (?lata > ?ata)\\n            }\\n            FILTER ((?d = backlog:Dir_Decrease && ?va >= ?vb) ||\\n                    (?d = backlog:Dir_Increase && ?va <= ?vb) ||\\n                    (?d = backlog:Dir_Hold && ?va != ?vb))\\n            FILTER NOT EXISTS { ?f backlog:relatesToWorkItem $this ; a backlog:RetrospectiveFinding }\\n        }\\"\\"\\" ] .\\n\\n"}')
def with_order(name): return shape_now("ObservationOrderRule") + shape_now(name)
OBS = P + """s:O a backlog:Objective ; backlog:hasTargetValue 0 ; backlog:hasTargetDirection backlog:Dir_Decrease .
s:Oi a backlog:Objective ; backlog:hasTargetValue 9 ; backlog:hasTargetDirection backlog:Dir_Increase .
s:Oh a backlog:Objective ; backlog:hasTargetValue 3 ; backlog:hasTargetDirection backlog:Dir_Hold .
s:r1 backlog:observationFor s:O ; backlog:hasObservedValue 5 ; backlog:observedAt "2026-01-01T01:00:00Z"^^xsd:dateTime .
s:r2 backlog:observationFor s:O ; backlog:hasObservedValue 4 ; backlog:observedAt "2026-01-01T02:00:00Z"^^xsd:dateTime .
s:r3 backlog:observationFor s:O ; backlog:hasObservedValue 6 ; backlog:observedAt "2026-01-01T03:00:00Z"^^xsd:dateTime .
s:r3b backlog:observationFor s:O ; backlog:hasObservedValue 6 ; backlog:observedAt "2026-01-01T03:00:00Z"^^xsd:dateTime .
s:i1 backlog:observationFor s:Oi ; backlog:hasObservedValue 2 ; backlog:observedAt "2026-01-01T01:00:00Z"^^xsd:dateTime .
s:i2 backlog:observationFor s:Oi ; backlog:hasObservedValue 7 ; backlog:observedAt "2026-01-01T03:00:00Z"^^xsd:dateTime .
s:h1 backlog:observationFor s:Oh ; backlog:hasObservedValue 3 ; backlog:observedAt "2026-01-01T01:00:00Z"^^xsd:dateTime .
s:h2 backlog:observationFor s:Oh ; backlog:hasObservedValue 3 ; backlog:observedAt "2026-01-01T03:00:00Z"^^xsd:dateTime .
s:W1 a backlog:WorkItem ; backlog:hasState backlog:Done ; backlog:startedAt "2026-01-01T01:30:00Z"^^xsd:dateTime ; backlog:finishedAt "2026-01-01T02:30:00Z"^^xsd:dateTime .
s:W2 a backlog:WorkItem ; backlog:hasState backlog:Done ; backlog:startedAt "2026-01-01T02:30:00Z"^^xsd:dateTime ; backlog:finishedAt "2026-01-01T02:45:00Z"^^xsd:dateTime .
s:W3 a backlog:WorkItem ; backlog:hasState backlog:Done ; backlog:startedAt "2026-01-01T00:30:00Z"^^xsd:dateTime ; backlog:finishedAt "2026-01-01T02:45:00Z"^^xsd:dateTime .
s:W4 a backlog:WorkItem ; backlog:hasState backlog:Done ; backlog:startedAt "2026-01-01T01:30:00Z"^^xsd:dateTime ; backlog:finishedAt "2026-01-01T03:30:00Z"^^xsd:dateTime .
s:W5 a backlog:WorkItem ; backlog:hasState backlog:Cancelled ; backlog:startedAt "2026-01-01T01:30:00Z"^^xsd:dateTime ; backlog:finishedAt "2026-01-01T02:30:00Z"^^xsd:dateTime .
s:W6 a backlog:WorkItem ; backlog:hasState backlog:Done ; backlog:startedAt "2026-01-01T01:30:00Z"^^xsd:dateTime ; backlog:finishedAt "2026-01-01T02:30:00Z"^^xsd:dateTime .
s:W7 a backlog:WorkItem ; backlog:hasState backlog:Done ; backlog:startedAt "2026-01-01T01:30:00Z"^^xsd:dateTime ; backlog:finishedAt "2026-01-01T02:30:00Z"^^xsd:dateTime .
s:W8 a backlog:WorkItem ; backlog:hasState backlog:InProgress ; backlog:startedAt "2026-01-01T01:30:00Z"^^xsd:dateTime ; backlog:finishedAt "2026-01-01T02:30:00Z"^^xsd:dateTime .
s:O backlog:metricMovableBy s:W1 , s:W2 , s:W3 , s:W4 , s:W5 , s:W8 . s:Oi backlog:metricMovableBy s:W6 . s:Oh backlog:metricMovableBy s:W7 .
s:F5 a backlog:RetrospectiveFinding ; backlog:relatesToWorkItem s:W5 .
"""
# W4 finished after the latest reading, so no reading after it exists and neither text judges it; W3 started before any reading; W6 and W7 moved as asked
for name, want in (("IneffectiveCorrectiveAttemptAdvisoryShape", {"W1", "W2", "W5"}), ("MeasurementAnalysisRequiredShape", {"W1", "W2"})):
    expect("O: the shapes file holds %s and the rule that orders the readings" % name, bool(shape_now(name)) and bool(shape_now("ObservationOrderRule")))
    got_new, _ = judged(with_order(name), OBS); got_old, _ = judged(OLD2[name], OBS)
    expect("O: %s answers as its earlier text did, and as planted (the reading before the start and the latest one, equal times, three directions, a finding)" % name,
           got_new == got_old == want, "new %s old %s want %s" % (sorted(got_new), sorted(got_old), sorted(want)))
def synth_obs(n_obs, n_items):
    L = [P, "s:O a backlog:Objective ; backlog:hasTargetValue 0 ; backlog:hasTargetDirection backlog:Dir_Decrease ."]
    for k in range(n_obs):
        L.append('s:Ob%d backlog:observationFor s:O ; backlog:hasObservedValue %d ; backlog:observedAt "2026-01-01T%02d:%02d:00Z"^^xsd:dateTime .' % (k, (k * 7) % 5, k // 60, k % 60))
    for j in range(n_items):
        st = (j * n_obs) // max(n_items, 1)
        L.append('s:W%d a backlog:WorkItem ; backlog:hasState backlog:Done ; backlog:startedAt "2026-01-01T%02d:%02d:30Z"^^xsd:dateTime ; backlog:finishedAt "2026-01-01T%02d:%02d:30Z"^^xsd:dateTime . s:O backlog:metricMovableBy s:W%d .' % (j, st // 60, st % 60, (st + 1) // 60, (st + 1) % 60, j))
    return "\n".join(L) + "\n"
def growth2(text, n, items):
    a, ta = judged(text, synth_obs(n, items)); b, tb = judged(text, synth_obs(2 * n, items)); return tb / max(ta, 1e-3), ta, tb, a, b
g_new = growth2(with_order("IneffectiveCorrectiveAttemptAdvisoryShape"), 25, 6)
expect("O: the rule on corrective attempts takes less than four times as long when an objective's readings double (%.2f s -> %.2f s)" % (g_new[1], g_new[2]), g_new[0] < 4.0, "ratio %.1f" % g_new[0])
g_old = growth2(OLD2["IneffectiveCorrectiveAttemptAdvisoryShape"], 12, 3)
expect("O: its earlier text takes more than five times as long when the readings double (%.2f s -> %.2f s), so the case can fail" % (g_old[1], g_old[2]), g_old[0] > 5.0, "ratio %.1f" % g_old[0])
# ---- v1.3.0 (CT-S31, IPage handover of 2026-12-02): a governance lineage and the production lineage it governs are connected ----
_GPB = P + """backlog:LS_InProgress backlog:statusRank 4 . backlog:LS_Scoped backlog:statusRank 2 .
s:Gov a backlog:Lineage ; backlog:hasLineageStatus backlog:LS_InProgress ; backlog:adoptsRuleSet backlog:RS_ConcurrentLineages .
"""
_PAIR = _GPB + """s:Gov backlog:governsLineage s:Prod .
s:Prod a backlog:Lineage ; backlog:hasLineageStatus backlog:LS_Scoped ; backlog:adoptsRuleSet backlog:RS_ConcurrentLineages .
"""
_LONE = _GPB + """s:Lone a backlog:Lineage ; backlog:hasLineageStatus backlog:LS_Scoped ; backlog:adoptsRuleSet backlog:RS_ConcurrentLineages .
"""
_un = shape_now("UnconnectedActiveLineagesShape")
_un_old = _un.replace("                      | backlog:governsLineage | ^backlog:governsLineage\n", "")
got_pair, _ = judged(_un, _PAIR); got_lone, _ = judged(_un, _LONE)
expect("GP: a governance lineage in progress and the production lineage it governs, scoped, are not refused (the handover's case)", got_pair == set(), sorted(got_pair))
expect("GP: two active lineages with no link are refused as before", got_lone == {"Lone"}, sorted(got_lone))
got_old, _ = judged(_un_old, _PAIR)
expect("GP: the earlier text of the rule refuses the handover's case, so the case can fail", _un_old != _un and got_old == {"Prod"}, sorted(got_old))
print("VERDICT: %s -- %d expectations %s" % ("PASS" if not FAILS else "FAIL", N[0], "hold" if not FAILS else "(%d failed)" % len(FAILS)))
sys.exit(1 if FAILS else 0)
