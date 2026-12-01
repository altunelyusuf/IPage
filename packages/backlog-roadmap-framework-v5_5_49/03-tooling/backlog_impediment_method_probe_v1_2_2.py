#!/usr/bin/env python3
# register-use: scoped; rulings G190
# (audited, Lineage 36, story CT-S13: of the records of the framework register the probe reads the ruling record G190; the rest of what it reads are definitions)
"""Probe v1.2.0 of the ways to clear an obstacle (G190, G199): the real validator on a scratch register in which each impediment or kind lacks or breaks exactly one thing,
and the real register read: every kind lists at least one way, every way is labelled, defined and used by a kind, and none is worded as a way round a rule."""
if __import__("sys").argv[1:] == ["--deps"]:   # (Lineage 36, CT-S7) the gate asks what the probe reads and the probe runs nothing: its own file, the validator, the vocabulary, the shapes, and every shipped tool or fixture its text names
    import glob as _g, os as _o, re as _r
    _h = _o.path.dirname(_o.path.abspath(__file__)); _p = _o.path.dirname(_h); _sv = lambda p: [int(x) for x in _r.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
    _out = [_o.path.abspath(__file__)]
    for _pat in ("03-tooling/backlog_validate_v*.py", "01-ontologies/backlog_tbox_v*.ttl", "02-shacl-safeguards/backlog_shacl_v*.ttl"):
        _out += sorted(_g.glob(_o.path.join(_p, _pat)), key=_sv)[-1:]
    for _st in sorted(set(_r.findall(r"\b((?:backlog|fixture)_[a-z0-9_]*?[a-z0-9])_v(?:\*|\d+_\d+_\d+)", open(__file__, encoding="utf-8").read()))):
        for _d in ("03-tooling", "03-tooling/fixtures"):
            _out += sorted((f for f in _g.glob(_o.path.join(_p, _d, _st + "_v*.*")) if _r.search(r"_v\d+_\d+_\d+\.", f)), key=_sv)[-1:]
    print("\n".join(dict.fromkeys(_out))); raise SystemExit(0)
import glob, re, subprocess, sys, tempfile, os
PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)", p)[0]]
VAL = sorted(glob.glob(PKG + "/03-tooling/backlog_validate_v*.py"), key=sv)[-1]
REGF = sorted(glob.glob(PKG + "/01-ontologies/backlog_abox_v*.ttl"), key=sv)[-1]
TBOX = sorted(glob.glob(PKG + "/01-ontologies/backlog_tbox_v*.ttl"), key=sv)[-1]
fails = 0
def expect(label, ok):
    global fails
    print(("PASS  " if ok else "FAIL  ") + label); fails += (not ok)
PRE = """@prefix backlog: <http://example.org/backlog#> . @prefix xsd: <http://www.w3.org/2001/XMLSchema#> . @prefix ex: <http://example.org/icprobe#> .
ex:LinOn a backlog:Lineage ; backlog:adoptsRuleSet backlog:RS_ImpedimentsKnown ; backlog:humanApprovalLevel 3 .
ex:LinOff a backlog:Lineage ; backlog:humanApprovalLevel 3 .
ex:Work a backlog:Story .
ex:KindBare a backlog:ImpedimentKind .
"""
def imp(name, lin="LinOn", resolved=True, methods=("backlog:Mth_ReproduceAndRepairTool",)):
    s = f"ex:I_{name} a backlog:Impediment ; backlog:belongsToLineage ex:{lin} ; backlog:impedes ex:Work ; backlog:hasImpedimentStatement \"Blocked.\" ; backlog:raisedAt \"2026-11-02T11:00:00Z\"^^xsd:dateTime ; backlog:hasImpedimentOwner backlog:Builder ; backlog:hasImpedimentKind backlog:Imp_ToolFault"
    if resolved: s += " ; backlog:resolvedAt \"2026-11-02T12:00:00Z\"^^xsd:dateTime"
    for m in methods: s += f" ; backlog:clearedBy {m}"
    return s + " .\n"
CASES = [("Ok", {}, set()), ("NoMethod", {"methods": ()}, {"IC_NOMETHOD"}), ("WrongMethod", {"methods": ("backlog:Mth_BoundedRetry",)}, {"IC_WRONGMETHOD"}),
         ("TwoMethods", {"methods": ("backlog:Mth_ReproduceAndRepairTool", "backlog:Mth_StateTheLimit")}, {"IC_BADMETHOD", "IC_WRONGMETHOD"}),
         ("NotAMethod", {"methods": ("backlog:Builder",)}, {"IC_BADMETHOD", "IC_WRONGMETHOD"}),
         ("StillOpen", {"resolved": False, "methods": ()}, set()), ("MethodNoResolvedTime", {"resolved": False}, {"IC_NOTCLEARED"}), ("NotBound", {"lin": "LinOff", "methods": ()}, set())]
data = PRE + "".join(imp(n, **k) for n, k, _ in CASES)
with tempfile.NamedTemporaryFile("w", suffix=".ttl", delete=False) as f:
    f.write(data); tmp = f.name
out = subprocess.run([sys.executable, VAL, tmp], capture_output=True, text=True).stdout
os.unlink(tmp)
got = {}
for m in re.finditer(r"\[Violation\]\s+(\S+)\s+(IC_[A-Z]+):", out):
    got.setdefault(m.group(1), set()).add(m.group(2))
for n, k, want in CASES:
    expect(f"{n}: " + (f"refused as {','.join(sorted(want))}" if want else "raises no IC_ message"), got.get("I_" + n, set()) == want)
expect("a kind that lists no way is refused as IC_KINDNOMETHOD", got.get("KindBare", set()) == {"IC_KINDNOMETHOD"})
from rdflib import Graph, RDF, Namespace
B = Namespace("http://example.org/backlog#"); RDFS = Namespace("http://www.w3.org/2000/01/rdf-schema#"); SKOS = Namespace("http://www.w3.org/2004/02/skos/core#")
g = Graph(); g.parse(REGF, format="turtle"); g.parse(TBOX, format="turtle")
kinds = list(g.subjects(RDF.type, B.ImpedimentKind)); methods = list(g.subjects(RDF.type, B.ClearingMethod))
expect("each of the %d kinds lists at least one way" % len(kinds), len(kinds) == 7 and all(list(g.objects(k, B.clearableBy)) for k in kinds))
expect("each of the %d ways is labelled, defined, marked framework-original and listed by at least one kind" % len(methods), len(methods) == 15 and all(g.value(m, RDFS.label) and g.value(m, SKOS.definition) and g.value(m, B.isFrameworkOriginal) is not None and (None, B.clearableBy, m) in g for m in methods))
bad = [str(m).split("#")[-1] for m in methods if re.search(r"\b(skip|waive|bypass|defer|ignore|override)\w*", str(g.value(m, SKOS.definition)), re.I) and not re.search(r"\b(never|not|no)\b", str(g.value(m, SKOS.definition)), re.I)]
expect("no way is worded as a way round a rule (a definition that names skipping, waiving, bypassing or deferring also says never or not)" + (": " + ",".join(bad) if bad else ""), not bad)
expect("no way describes itself as not clearing the obstacle", not any(re.search(r"does not clear|not clear the", str(g.value(m, SKOS.definition))) for m in methods))
expect("every definition says when the obstacle is gone ('Gone when')", all("Gone when" in str(g.value(m, SKOS.definition)) for m in methods))
ways_of = lambda k: {str(m).split("#")[-1] for m in g.objects(B[k], B.clearableBy)}
expect("an evidence gap has a way that produces the missing evidence, not only ways that keep or state it", "Mth_MeasureAndRecord" in ways_of("Imp_EvidenceGap") and "Measure" in str(g.value(B.Mth_MeasureAndRecord, RDFS.label)) and re.search(r"produce.*(figure|measurement|test drive)", str(g.value(B.Mth_MeasureAndRecord, SKOS.definition)), re.S) is not None)
expect("a failed outside service has a way beyond the bounded retry", len(ways_of("Imp_ServiceFailure") - {"Mth_BoundedRetry"}) >= 1)
wo = [m for m in ways_of("Imp_WrongOrder") | ways_of("Imp_RuleRefusal") if re.search(r"files already changed|undo or redo", str(g.value(B[m], SKOS.definition)))]
expect("every way that undoes or redoes steps in changed files says it applies only to work not yet released, so the ways for wrong order agree about recorded files", wo and all(re.search(r"not yet released.*never edited", str(g.value(B[m], SKOS.scopeNote)), re.S) for m in wo))
expect("the way that restarts the chain still says a bypassed stage is never backfilled", "never backfill" in str(g.value(B.Mth_RestartTheChain, SKOS.definition)).lower())
r190 = [s for s in g.subjects(B.hasRulingIdentifier, None) if str(g.value(s, B.hasRulingIdentifier)) == "G190"]
expect("the ruling names both shapes", len(r190) == 1 and {str(o).split("#")[-1] for o in g.objects(r190[0], B.enforcedByShape)} == {"ClearedImpedimentNamesMethodShape", "KindHasMethodShape"})
print("VERDICT   :", "PASS" if not fails else "FAIL"); sys.exit(1 if fails else 0)
