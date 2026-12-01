#!/usr/bin/env python3
# register-use: reference-only
# (audited: the probe opens no record of the framework register; it judges scratch registers with the validator, which keeps only the controlled individuals,
#  and where it reads the data file itself it reads the profiles, their revisions and rule sets, which are definitions)
"""backlog_route_b_exemption_probe v1.0.0 -- re-runnable proof of the act-record exemption on the change-management route (G160).

  A story the owner's route B admits (a ScopeChange, in a lineage the owner's frozenRuling answers, named by the bypass) is not asked for
  a planning event or a concern declaration it cannot honestly have; the same story with no such answer still is. Exit 0 when all hold.
"""
import glob, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.dirname(HERE)
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
latest = lambda pat: sorted(glob.glob(os.path.join(PKG, pat)), key=sv)[-1]
def _reference_file():
    """v1.0.1 (Lineage 36, story CT-S7): the register file is an input only through its reference part (the statements about subjects that are not records of the
    framework). That part is written to a file of the session and the file is named in --deps, so a new record of the register does not re-run this probe."""
    import rdflib
    ns = "http://example.org/backlog-framework-register#"; skip = ("owl#versionInfo", "owl#versionIRI", "owl#priorVersion")
    g = rdflib.Graph(); g.parse(latest("01-ontologies/backlog_abox_v*.ttl"), format="turtle")
    body = "\n".join(sorted(" ".join(x.n3() for x in t) + " ." for t in g if not (isinstance(t[0], rdflib.URIRef) and str(t[0]).startswith(ns)) and not any(s in str(t[1]) for s in skip))) + "\n"
    memo = os.environ.get("BACKLOG_VALIDATE_MEMO_DIR") or os.path.join(os.path.expanduser("~"), ".backlog_validate_memo"); os.makedirs(memo, exist_ok=True)
    ref = os.path.join(memo, "register_reference_part.nt")
    if not os.path.exists(ref) or open(ref, encoding="utf-8").read() != body: open(ref, "w", encoding="utf-8").write(body)
    return ref
if sys.argv[1:] == ["--deps"]:
    for pat in ("03-tooling/backlog_validate_v*.py", "02-shacl-safeguards/backlog_shacl_v*.ttl", "01-ontologies/backlog_tbox_v*.ttl"):
        print(latest(pat))
    print(_reference_file()); print(os.path.abspath(__file__)); sys.exit(0)
val = latest("03-tooling/backlog_validate_v*.py"); bad = []
def expect(name, ok):
    print(("PASS  " if ok else "FAIL  ") + name)
    if not ok: bad.append(name)
HEAD = "@prefix backlog: <http://example.org/backlog#> .\n@prefix x: <http://example.org/rb-probe#> .\nx:L a backlog:Lineage ; backlog:hasLineageStatus backlog:LS_InProgress "
STORY = "x:S a backlog:Story ; backlog:hasState backlog:Done ; backlog:belongsToLineage x:L .\n"
BYP = "x:B a backlog:LineageBypass ; backlog:bypassedItem x:S .\n"
SC = "x:SC a backlog:ScopeChange ; backlog:admitsItem x:S .\n"
DEP = "x:I a backlog:Iteration .\nx:D a backlog:Deployment ; backlog:deploysFrom x:I ; backlog:deploysItem x:S .\n"
K = {"SHIP": "deployment carries an item the iteration never planned", "PLAN": "no PlanningEvent ever took it", "CONC": "neither an applicable design concern"}
SCEN = [("route B: bypassed, admitted by a scope change, owner's ruling", HEAD + '; backlog:frozenBy x:B ; backlog:frozenRuling "route B" .\n' + STORY + BYP + SC, {"PLAN": 0, "CONC": 0}),
        ("same story, no scope change admits it", HEAD + '; backlog:frozenBy x:B ; backlog:frozenRuling "route B" .\n' + STORY + BYP, {"PLAN": 1, "CONC": 1}),
        ("same story, admitted but no owner's ruling", HEAD + "; backlog:frozenBy x:B .\n" + STORY + BYP + SC, {"PLAN": 1, "CONC": 1}),
        ("same story, admitted but never named by a bypass", HEAD + '; backlog:frozenRuling "r" .\n' + STORY + SC, {"PLAN": 1, "CONC": 1})]
SCEN += [("a deployment ships a route B item (iteration planned nothing)", HEAD + '; backlog:frozenBy x:B ; backlog:frozenRuling "route B" .\n' + STORY + BYP + SC + DEP, {"SHIP": 0}),
         ("a deployment ships an ordinary unplanned item", HEAD + ".\n" + STORY + DEP, {"SHIP": 1})]
with tempfile.TemporaryDirectory() as d:
    for name, body, want in SCEN:
        f = os.path.join(d, "s.ttl"); open(f, "w").write(body)
        out = subprocess.run([sys.executable, val, f], capture_output=True, text=True, timeout=900).stdout
        for k, n in want.items():
            got = sum(1 for ln in out.splitlines() if "[Violation]" in ln and K[k] in ln)
            expect(f"{name} [{k}]: expected {n}, got {got}", got == n)
print("VERDICT   :", "PASS" if not bad else "FAIL"); [print("  ", b) for b in bad]
sys.exit(1 if bad else 0)
