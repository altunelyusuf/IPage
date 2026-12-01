#!/usr/bin/env python3
# register-use: reference-only
# (audited: the probe reads no record of the framework register; it plants its own small registers)
"""backlog_score_history_probe v2.0.0 -- a score is not re-run because other work finished; a re-score is decided by a retrospective (ruling G257, 2026-11-30).

v1.0.0 proved the stale-score constraint of ScoreAccountabilityShape (G234). The Owner removed that rule on 2026-11-30: a finished story is not evaluated
again, the scores of a sprint that is set are not changed, and only a retrospective decides a re-score, which the next planning makes. This version runs
the two shapes themselves, copied from the newest shapes file, with pyshacl as the validator runs them (advanced, no inference), over small planted registers:
  1 a live score older than a completion elsewhere is NOT refused any more (the removed rule stays removed);
  2 a score that replaces another after the ruling, with no finding that decided it, is refused (RESCORE_ADHOC);
  3 the same re-score naming a retrospective finding is accepted;
  4 a re-score that names something that is not a retrospective finding is refused;
  5 a re-score made before the ruling is history and is not judged;
  6 a re-score whose time carries no zone is read as UTC and judged the same way;
  7 a first score (it replaces nothing) is not judged.
Two mutants of the constraint (the finding clause dropped, the date of the ruling dropped) must each change a verdict above.
Usage: probe [--deps].  Exit 0 when all hold.
"""
import glob, os, re, sys
from rdflib import Graph, Namespace, BNode, URIRef, Literal
from rdflib.namespace import RDF
import pyshacl

HERE = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.join(HERE, "..")
SH = Namespace("http://www.w3.org/ns/shacl#"); BL = Namespace("http://example.org/backlog#")
def newest(folder, stem):
    fs = glob.glob(os.path.join(PKG, folder, stem + "_v*.ttl"))
    return sorted(fs, key=lambda f: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)", f)[0]])[-1]
SHAPES_F = newest("02-shacl-safeguards", "backlog_shacl"); TBOX = newest("01-ontologies", "backlog_tbox")
if sys.argv[1:] == ["--deps"]:
    print("\n".join(os.path.abspath(x) for x in (__file__, SHAPES_F, TBOX))); sys.exit(0)
SHAPES = Graph(); SHAPES.parse(SHAPES_F, format="turtle")
def reduced(mutate=None):
    red = Graph(); seen = set()
    def walk(n):
        if n in seen: return
        seen.add(n)
        for p, o in SHAPES.predicate_objects(n):
            if mutate and p == SH.select: o = Literal(mutate(str(o)))
            red.add((n, p, o))
            if isinstance(o, BNode) or (isinstance(o, URIRef) and (o, RDF.type, None) in SHAPES and p in (SH.sparql, SH.prefixes, SH.declare)): walk(o)
    walk(BL["ScoreAccountabilityShape"]); walk(BL["RescoreDecidedShape"]); return red
PRE = ("@prefix backlog: <http://example.org/backlog#> . @prefix ex: <http://example.org/probe#> . @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n")
def score(name, at, extra=""):
    return 'ex:%s a backlog:RICEScore ; backlog:hasEffort 1 ; backlog:scoredAt "%s"^^xsd:dateTime %s .\n' % (name, at, extra)
ITEM = "ex:S a backlog:Story ; backlog:hasState backlog:Proposed ; backlog:hasPriorityScore ex:A , ex:B .\n"
DONE = 'ex:D a backlog:Story ; backlog:hasState backlog:Done ; backlog:finishedAt "2026-12-05T12:00:00Z"^^xsd:dateTime .\n'
FIND = "ex:F a backlog:RetrospectiveFinding .\n"
def fired(ttl, red):
    dg = Graph(); dg.parse(TBOX, format="turtle"); dg.parse(data=PRE + ttl, format="turtle")
    _, rg, _ = pyshacl.validate(dg, shacl_graph=red, advanced=True, inference="none")
    return {(str(rg.value(r, SH.focusNode)).split("#")[-1], "RESCORE" if "RESCORE_ADHOC" in str(rg.value(r, SH.resultMessage)) else "STALE" if "predates the most recent completion" in str(rg.value(r, SH.resultMessage)) else "other")
            for r in rg.subjects(RDF.type, SH.ValidationResult)}
OLD, AFTER, BEFORE = "2026-11-01T10:00:00Z", "2026-12-01T10:00:00Z", "2026-11-20T10:00:00Z"
CASES = {
 "1 a live score older than a completion elsewhere is not refused": ("ex:S a backlog:Story ; backlog:hasState backlog:Proposed ; backlog:hasPriorityScore ex:A .\n" + score("A", OLD) + DONE, set()),
 "2 a re-score after the ruling with no deciding finding is refused": (ITEM + score("A", OLD) + score("B", AFTER, "; backlog:replacesScore ex:A"), {("B", "RESCORE")}),
 "3 the same re-score naming a retrospective finding is accepted": (ITEM + score("A", OLD) + score("B", AFTER, "; backlog:replacesScore ex:A ; backlog:rescoreDecidedBy ex:F") + FIND, set()),
 "4 a re-score naming something that is not a retrospective finding is refused": (ITEM + score("A", OLD) + score("B", AFTER, "; backlog:replacesScore ex:A ; backlog:rescoreDecidedBy ex:D") + DONE, {("B", "RESCORE")}),
 "5 a re-score made before the ruling is not judged": (ITEM + score("A", OLD) + score("B", BEFORE, "; backlog:replacesScore ex:A"), set()),
 "6 a re-score whose time carries no zone is read as UTC": (ITEM + score("A", OLD) + score("B", "2026-12-01T10:00:00", "; backlog:replacesScore ex:A"), {("B", "RESCORE")}),
 "7 a first score is not judged": ("ex:S a backlog:Story ; backlog:hasState backlog:Proposed ; backlog:hasPriorityScore ex:A .\n" + score("A", AFTER), set()),
}
bad = []
def expect(what, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + what + ("" if ok else "   <- " + str(detail)))
    if not ok: bad.append(what)
keep = lambda s: {x for x in s if x[1] != "other"}
RED = reduced()
for name, (ttl, want) in CASES.items():
    got = keep(fired(ttl, RED)); expect("case " + name, got == want, got)
MUT = [("the finding clause dropped", lambda q: q.replace("FILTER NOT EXISTS { $this backlog:rescoreDecidedBy ?f . ?f a backlog:RetrospectiveFinding }", "FILTER NOT EXISTS { $this backlog:rescoreDecidedBy ?f }")),
       ("the date of the ruling dropped", lambda q: re.sub(r'FILTER \(\?sa > "2026-11-30T04:58:00Z"\^\^xsd:dateTime\)', "", q))]
for name, fn in MUT:
    red = reduced(fn)
    changed = any(keep(fired(ttl, red)) != want for ttl, want in CASES.values())
    expect("mutant changes a verdict: " + name, changed)
print("VERDICT: " + ("PASS -- %d expectations hold" % (len(CASES) + len(MUT)) if not bad else "FAIL -- " + "; ".join(bad)))
sys.exit(1 if bad else 0)
