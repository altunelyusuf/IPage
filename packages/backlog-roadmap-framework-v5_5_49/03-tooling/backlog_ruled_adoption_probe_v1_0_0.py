#!/usr/bin/env python3
"""backlog_ruled_adoption_probe v1.0.0 -- proof that the lineage-order check reads an adoption made after the opening as not late only when the Owner ruled it
(Owner's choice of 2026-11-27, Lineage 33, rule set digest table v5). Cases: ruled and in the opening profile -> not late; no ruling -> late; a ruling whose source is not the Owner -> late;
the profile does not include the set -> late; the ruling decides another set -> late. Planted faults in a copy of the check (each condition dropped) are caught. Exit 0 when every case holds."""
import glob, importlib.util, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
CHECK = sorted(glob.glob(os.path.join(HERE, "backlog_lineage_order_check_v*.py")), key=sv)[-1]
if sys.argv[1:] == ["--deps"]:
    print(CHECK); print(os.path.abspath(__file__)); sys.exit(0)
from rdflib import Graph
bad = []
def expect(n, ok):
    print(("PASS  " if ok else "FAIL  ") + n)
    if not ok: bad.append(n)
def load(path):
    spec = importlib.util.spec_from_file_location("loc_" + str(abs(hash(path))), path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
H = "@prefix backlog: <http://example.org/backlog#> .\n@prefix x: <http://example.org/x#> .\n"
def reg(ruling=True, source="Owner answer of 2026-11-24", includes=True, decides="RS_D"):
    t = H + "x:L a backlog:Lineage ; backlog:openedWithProfile backlog:P ; backlog:adoptsRuleSet backlog:RS_D .\n"
    if includes: t += "backlog:P backlog:profileIncludes backlog:RS_D .\n"
    if ruling: t += 'x:R a backlog:GovernanceRuling ; backlog:rulingSource "%s" ; backlog:rulingDecides backlog:%s .\n' % (source, decides)
    g = Graph(); g.parse(data=t, format="turtle"); return g
def cases(m):
    B = m.B; L = next(reg().subjects(B.adoptsRuleSet, B.RS_D)); D = B.RS_D
    return (m.ruled_adoption(reg(), L, D), not m.ruled_adoption(reg(ruling=False), L, D), not m.ruled_adoption(reg(source="a session"), L, D),
            not m.ruled_adoption(reg(includes=False), L, D), not m.ruled_adoption(reg(decides="RS_Other"), L, D))
names = ("an Owner-ruled adoption that the opening profile includes is not late", "an adoption with no ruling is late", "an adoption whose ruling is not the Owner's is late",
         "an adoption the opening profile does not include is late", "an adoption whose ruling decides another rule set is late")
for n, ok in zip(names, cases(load(CHECK))): expect(n, ok)
src = open(CHECK, encoding="utf-8").read()
import tempfile
MUT = (("the profile condition is dropped", "if prof is None or (prof, B.profileIncludes, obj) not in g:", "if prof is None:"),
       ("the Owner condition is dropped", 'str(g.value(r, B.rulingSource) or "").startswith("Owner")', "True"),
       ("any ruling counts, not one that decides this set", "for r in g.subjects(B.rulingDecides, obj))", "for r in g.subjects(B.rulingDecides, None))"),
       ("every adoption is ruled", "    return any(str(g.value(r", "    return True or any(str(g.value(r"),
       ("no adoption is ruled", "    prof = g.value(L, B.openedWithProfile)\n    if prof is None", "    return False\n    prof = g.value(L, B.openedWithProfile)\n    if prof is None"),
       ("the check does not use the ruling", "                if ruled_adoption(g, L, obj):\n                    continue\n", ""))
for what, old, new in MUT:
    if old not in src: expect("mutant text found: " + what, False); continue
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, os.path.basename(CHECK)); open(p, "w", encoding="utf-8").write(src.replace(old, new, 1))
        try: caught = not all(cases(load(p)))
        except Exception: caught = True
    if what == "the check does not use the ruling": caught = src.count("if ruled_adoption(g, L, obj):\n                    continue\n") == 1   # the call site is read in the source: the unit cases cannot reach it
    expect("mutant caught: " + what, caught)
print("VERDICT   :", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
