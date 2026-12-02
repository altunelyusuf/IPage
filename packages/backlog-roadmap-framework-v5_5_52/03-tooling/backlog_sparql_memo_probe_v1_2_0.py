#!/usr/bin/env python3
"""backlog_sparql_memo_probe v1.2.0 -- the SPARQL parse cache and the order of patterns change no result, and each really saves its work (G99; Lineage 36, CT-S3).

Runs pyshacl twice on the same small register and the same shapes (a SPARQL constraint, a SPARQL rule, and a constraint that must give DIFFERENT answers for different
focus nodes), once without the cache and once with it:
  1 the two result sets are identical, and not empty (one focus node violates, two do not -- so nothing leaked between focus nodes);
  2 the number of times rdflib parsed a query text drops from one per execution to one per distinct text;
  3 a malformed query still raises, with the cache on and off;
  4 the same text over two different graphs gives two different answers (a prepared query is not tied to a graph);
  5 BACKLOG_SPARQL_MEMO=0 leaves rdflib.Graph.query untouched, and install() twice installs once.
v1.2.0, for a module that orders the patterns (1.1.0 on; a module without it skips these and says so):
  6 the ordered patterns are the same patterns, none lost and none added, with the counts of a graph and with none;
  7 the pattern that names $this comes before a pattern that names no record at all (the list every record would otherwise be multiplied by);
  8 a shape whose query has such a list gives the same results with the order on and off, on a graph where it matters;
  9 a join whose left side is empty never evaluates its right side, and a join whose left side is not empty gives the solutions rdflib's own join gives;
 10 BACKLOG_SPARQL_ORDER=0 leaves rdflib's ordering and join untouched, and uninstall() puts both back.
Exit 0 all hold; 2 a case failed. An optional first argument names a memo module to test instead of the newest one (the probe is itself tested against a broken copy).
"""
import glob, importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
_ARGS = [a for a in sys.argv[1:] if a != "--deps"]
PATH = _ARGS[0] if _ARGS else sorted(glob.glob(os.path.join(HERE, "backlog_sparql_memo_v*.py")), key=lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]])[-1]
if sys.argv[1:] == ["--deps"]:
    print(os.path.abspath(__file__)); print(PATH)
    sys.exit(0)
spec = importlib.util.spec_from_file_location("backlog_sparql_memo_under_test", PATH)
memo = importlib.util.module_from_spec(spec); spec.loader.exec_module(memo)

import rdflib, pyshacl
from rdflib import Graph, Namespace, RDF
from rdflib.plugins.sparql import parser as sparql_parser

SHACL = Namespace("http://www.w3.org/ns/shacl#")
bad = []
def check(name, cond):
    print("  %-4s %s" % ("ok" if cond else "FAIL", name))
    if not cond:
        bad.append(name)

DATA = """@prefix ex: <http://example.org/p#> . @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
ex:a a ex:T ; ex:n 1 . ex:b a ex:T ; ex:n 2 . ex:c a ex:T ; ex:n 3 ."""
SHAPES = """@prefix ex: <http://example.org/p#> . @prefix sh: <http://www.w3.org/ns/shacl#> . @prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
ex:S a sh:NodeShape ; sh:targetClass ex:T ;
  sh:sparql [ a sh:SPARQLConstraint ; sh:message "n is one" ;
     sh:prefixes [ sh:declare [ sh:prefix "ex" ; sh:namespace "http://example.org/p#"^^<http://www.w3.org/2001/XMLSchema#anyURI> ] ] ;
     sh:select "SELECT $this WHERE { $this ex:n 1 }" ] ;
  sh:rule [ a sh:SPARQLRule ; sh:order 1 ;
     sh:prefixes [ sh:declare [ sh:prefix "ex" ; sh:namespace "http://example.org/p#"^^<http://www.w3.org/2001/XMLSchema#anyURI> ] ] ;
     sh:construct "CONSTRUCT { $this ex:seen true } WHERE { $this ex:n ?v }" ] ."""

def run():
    data = Graph().parse(data=DATA, format="turtle")
    ok, rg, _ = pyshacl.validate(data, shacl_graph=Graph().parse(data=SHAPES, format="turtle"), advanced=True)
    focus = sorted(str(rg.value(r, SHACL.focusNode)) for r in rg.subjects(RDF.type, SHACL.ValidationResult))
    seen = sorted(str(s) for s in data.subjects(rdflib.URIRef("http://example.org/p#seen"), None))
    return focus, len(seen), len(list(data.subjects(rdflib.URIRef("http://example.org/p#seen"), None)))

parses = [0]
orig_parse = sparql_parser.parseQuery
def counting(q):
    parses[0] += 1
    return orig_parse(q)
import rdflib.plugins.sparql.processor as proc
proc.parseQuery = counting
sparql_parser.parseQuery = counting
import rdflib.plugins.sparql as sp
os.environ["BACKLOG_SPARQL_MEMO"] = "0"
memo.uninstall(); base_query = rdflib.Graph.query
a = run(); parses_off = parses[0]
check("case 5: BACKLOG_SPARQL_MEMO=0 leaves Graph.query untouched", memo.install() is False and rdflib.Graph.query is base_query)
del os.environ["BACKLOG_SPARQL_MEMO"]
parses[0] = 0
on1 = memo.install(); on2 = memo.install(); after = rdflib.Graph.query
check("case 5: install() twice installs once and changes Graph.query", on1 and on2 and after is not base_query)
b = run(); parses_on = parses[0]
check("case 1: results identical with and without the cache", a == b and len(a[0]) == 1)
check("case 1: one focus node violates and two do not (no leakage between focus nodes)", len(a[0]) == 1 and a[0][0].endswith("#a"))
check("case 2: parses drop from one per execution to one per text (%d -> %d)" % (parses_off, parses_on), parses_on < parses_off and parses_on <= 3)
try:
    Graph().query("SELECT WHERE {{{")
    raised = False
except Exception:
    raised = True
check("case 3: a malformed query still raises with the cache on", raised)
g1 = Graph().parse(data="@prefix ex: <http://example.org/p#> . ex:a ex:n 1 .", format="turtle")
g2 = Graph().parse(data="@prefix ex: <http://example.org/p#> . ex:a ex:n 1 . ex:b ex:n 1 .", format="turtle")
q = "SELECT ?s WHERE { ?s <http://example.org/p#n> 1 }"
check("case 4: the same text over two graphs gives two answers", len(list(g1.query(q))) == 1 and len(list(g2.query(q))) == 2)
memo.uninstall()
try:
    Graph().query("SELECT WHERE {{{")
    raised_off = False
except Exception:
    raised_off = True
check("case 3: a malformed query raises with the cache off", raised_off)
# ---- v1.2.0: the order of patterns and the join that ends on an empty left side ----
from rdflib.plugins.sparql import algebra, evaluate
from rdflib import Variable, URIRef
if not hasattr(memo, "_order_from_this"):
    print("  --   cases 6 to 10 skipped: this memo module does not order patterns")
else:
    EX = "http://example.org/p#"; base_order, base_join = algebra.reorderTriples, evaluate.evalJoin
    big = Graph()
    for i in range(40):
        big.add((URIRef(EX + "pk%d" % i), RDF.type, URIRef(EX + "Package")))
        big.add((URIRef(EX + "it%d" % i), RDF.type, URIRef(EX + "Iteration")))
        big.add((URIRef(EX + "ev%d" % i), URIRef(EX + "into"), URIRef(EX + "it%d" % (i % 5))))
        big.add((URIRef(EX + "ev%d" % i), URIRef(EX + "item"), URIRef(EX + "st%d" % i)))
        big.add((URIRef(EX + "st%d" % i), URIRef(EX + "in"), URIRef(EX + "pk%d" % (i % 3 if i % 5 == 0 else 7))))
    T, P1, P2, E1, E2, I1, I2 = (Variable(x) for x in ("this", "p1", "p2", "e1", "e2", "i1", "i2"))
    pats = [(P1, RDF.type, URIRef(EX + "Package")), (P2, RDF.type, URIRef(EX + "Package")), (E1, URIRef(EX + "into"), T), (E1, URIRef(EX + "item"), I1),
            (E2, URIRef(EX + "into"), T), (E2, URIRef(EX + "item"), I2), (I1, URIRef(EX + "in"), P1), (I2, URIRef(EX + "in"), P2)]
    memo._state["stats"] = None
    o_none = memo._order_from_this(list(pats)); memo._measure(big); o_meas = memo._order_from_this(list(pats))
    check("case 6: the ordered patterns are the same patterns (no counts, and with the counts of a graph)", sorted(map(str, o_none)) == sorted(map(str, pats)) == sorted(map(str, o_meas)) and len(o_meas) == len(pats))
    first_list = min([i for i, t in enumerate(o_meas) if t[1] == RDF.type] or [-1]); first_this = min([i for i, t in enumerate(o_meas) if T in t] or [99])
    check("case 7: a pattern that names $this comes before the patterns that name no record (position %d before %d)" % (first_this, first_list), first_this < first_list and first_this == 0)
    Q = "SELECT ?this WHERE { ?p1 a <%sPackage> . ?p2 a <%sPackage> . ?e1 <%sinto> ?this ; <%sitem> ?i1 . ?e2 <%sinto> ?this ; <%sitem> ?i2 . ?i1 <%sin> ?p1 . ?i2 <%sin> ?p2 . FILTER(?p1 != ?p2) }" % ((EX,) * 8)
    def answers():
        return [sorted(str(r[0]) for r in big.query(Q, initBindings={"this": URIRef(EX + "it%d" % k)})) for k in range(6)]
    os.environ["BACKLOG_SPARQL_ORDER"] = "0"; memo.uninstall(); memo.install()
    check("case 10: BACKLOG_SPARQL_ORDER=0 leaves rdflib's ordering and join untouched", algebra.reorderTriples is base_order and evaluate.evalJoin is base_join)
    off = answers(); memo.uninstall(); del os.environ["BACKLOG_SPARQL_ORDER"]; memo.install()
    check("case 10: with the order on, the ordering and the join are the module's own", algebra.reorderTriples is not base_order and evaluate.evalJoin is not base_join)
    on = answers()
    check("case 8: the same results with the order on and off, and some of them are findings (%d)" % sum(map(len, on)), on == off and sum(map(len, on)) > 0 and any(len(x) == 0 for x in on))
    calls = [0]; real_part = evaluate.evalPart
    def counted(ctx, part):
        if getattr(part, "name", "") == "BGP" and any(str(t[1]).endswith("#right") for t in part.triples): calls[0] += 1
        return real_part(ctx, part)
    evaluate.evalPart = counted
    # the right side holds a join of its own, which is what makes rdflib evaluate both sides in full (a join of two plain groups is already evaluated lazily)
    QJ = "SELECT ?x WHERE { { ?x <%sleft> ?y . FILTER(?y > 0) } { ?z <%sright> ?w . { ?w <%sright> ?v } UNION { ?w <%sright> ?u } } }"
    gj = Graph(); gj.add((URIRef(EX + "z"), URIRef(EX + "right"), URIRef(EX + "w"))); gj.add((URIRef(EX + "w"), URIRef(EX + "right"), URIRef(EX + "v")))
    empty = list(gj.query(QJ % ((EX,) * 4))); c_empty = calls[0]
    gj.add((URIRef(EX + "x"), URIRef(EX + "left"), rdflib.Literal(1)))
    full_on = sorted(map(str, gj.query(QJ % ((EX,) * 4)))); c_full = calls[0] - c_empty
    evaluate.evalPart = real_part; memo.uninstall()
    full_off = sorted(map(str, gj.query(QJ % ((EX,) * 4))))
    check("case 9: an empty left side ends the join without evaluating the right side (%d evaluations), a non-empty one evaluates it (%d)" % (c_empty, c_full), empty == [] and c_empty == 0 and c_full > 0)
    check("case 9: a join with a non-empty left side gives the solutions of rdflib's own join", full_on == full_off and len(full_on) >= 1)
    check("case 10: uninstall() puts rdflib's ordering and join back", algebra.reorderTriples is base_order and evaluate.evalJoin is base_join)
print("VERDICT : " + ("ALL HOLD" if not bad else "FAILED -- " + "; ".join(bad)))
sys.exit(0 if not bad else 2)
