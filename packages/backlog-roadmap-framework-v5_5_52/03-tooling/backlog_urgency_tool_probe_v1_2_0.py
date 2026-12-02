#!/usr/bin/env python3
# register-use: reference-only
# (audited: the probe opens no record of the framework register; it judges scratch registers with the validator, which keeps only the controlled individuals,
#  and where it reads the data file itself it reads the profiles, their revisions and rule sets, which are definitions)
"""backlog_urgency_tool_probe v1.2.0 (Lineage 36, CT-S28: ending an urgency reads an archived urgent item) -- v1.1.0 -- re-runnable proof of the urgent-interruption recorder (backlog_urgency v1.0.0, G158).

  Runs the whole ceremony on a scratch register: declare (started items held and Suspended, urgent item named), the refusals (a second
  open interruption, resolving with open urgent work, resuming before the end or without an assessment), resolve, resume (held items
  back In Progress), and the real validator after each step reports no G158 violation. Exit 0 when every expectation holds.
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
    for pat in ("03-tooling/backlog_validate_v*.py", "03-tooling/backlog_urgency_v*.py", "02-shacl-safeguards/backlog_shacl_v*.ttl", "01-ontologies/backlog_tbox_v*.ttl"):
        print(latest(pat))
    print(_reference_file()); print(os.path.abspath(__file__)); sys.exit(0)
val = latest("03-tooling/backlog_validate_v*.py"); tool = latest("03-tooling/backlog_urgency_v*.py")
bad = []
def expect(name, ok):
    print(("PASS  " if ok else "FAIL  ") + name)
    if not ok: bad.append(name)
REG = """@prefix backlog: <http://example.org/backlog#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix x: <http://example.org/urg-tool#> .
x:L a backlog:Lineage ; backlog:hasLineageStatus backlog:LS_InProgress .
x:A a backlog:Story ; backlog:hasState backlog:InProgress ; backlog:belongsToLineage x:L .
x:B a backlog:Story ; backlog:hasState backlog:InProgress ; backlog:belongsToLineage x:L .
x:C a backlog:Story ; backlog:hasState backlog:Ready ; backlog:belongsToLineage x:L .
x:UW a backlog:Defect ; backlog:hasState backlog:InProgress ; backlog:belongsToLineage x:L .
"""
N = "http://example.org/urg-tool#"
def run(*args):
    r = subprocess.run([sys.executable, tool, *args], capture_output=True, text=True); return r.returncode, r.stdout + r.stderr
def g158(reg):
    out = subprocess.run([sys.executable, val, reg], capture_output=True, text=True, timeout=900).stdout
    return [l for l in out.splitlines() if "[Violation]" in l and "G158" in l]
with tempfile.TemporaryDirectory() as d:
    reg = os.path.join(d, "r.ttl"); open(reg, "w").write(REG)
    c, o = run("declare", reg, "--lineage", N + "L", "--reason", "service down", "--until", "2099-01-01T00:00:00Z", "--urgent", N + "UW")
    expect("declare succeeds and holds the two started items, not the Ready one", c == 0 and "2 item(s) held" in o)
    t = open(reg).read()
    expect("the held items read Suspended and the Ready one is untouched", t.count("backlog:hasState backlog:Suspended") == 2 and "x:C a backlog:Story ; backlog:hasState backlog:Ready" in t)
    expect("the register has no G158 violation while the pause is open", g158(reg) == [])
    c, o = run("declare", reg, "--lineage", N + "L", "--reason", "again", "--until", "2099-01-01T00:00:00Z", "--urgent", N + "UW")
    expect("a second open interruption on the lineage is refused", c != 0)
    u = N + "Urgent_1"
    c, o = run("resolve", reg, "--interruption", u)
    expect("resolve is refused while the urgent item is open", c != 0)
    c, o = run("resume", reg, "--interruption", u, "--impact", "x")
    expect("resume is refused before the emergency is resolved", c != 0)
    s = open(reg).read(); open(reg, "w").write(s.replace("x:UW a backlog:Defect ; backlog:hasState backlog:InProgress", "x:UW a backlog:Defect ; backlog:hasState backlog:Done"))
    c, o = run("resolve", reg, "--interruption", u)
    expect("resolve succeeds once the urgent item is Done", c == 0)
    c, o = run("resume", reg, "--interruption", u)
    expect("resume is refused without an impact assessment", c != 0)
    c, o = run("resume", reg, "--interruption", u, "--impact", "Two stories slipped one day; the ranking is unchanged.")
    expect("resume succeeds with an assessment and moves the held items back", c == 0 and "2 item(s) moved back" in o)
    t = open(reg).read()
    expect("the held items read In Progress again", t.count("backlog:hasState backlog:Suspended") == 0 and t.count("backlog:hasState backlog:InProgress") == 2)
    v = g158(reg)
    expect("the register has no G158 violation after the resume" + ("" if not v else ": " + v[0][:200]), v == [])
    c, o = run("status", reg)
    expect("status reports no open interruption", c == 0 and "no open" in o)
# v1.1.0 (Lineage 36, CT-S14): a held container that is not an iteration (a backlog, a package) beside held work items and a held iteration.
REG2 = REG + """x:BL a backlog:Backlog ; backlog:hasState backlog:InProgress ; backlog:belongsToLineage x:L .
x:PK a backlog:Package ; backlog:hasState backlog:InProgress ; backlog:belongsToLineage x:L .
x:IT a backlog:Iteration ; backlog:hasState backlog:InProgress ; backlog:belongsToLineage x:L .
"""
def moves(t, item): return len(re.findall(r"backlog:transitionedItem <%s%s>" % (re.escape(N), item), t))
def named(reg):
    out = subprocess.run([sys.executable, val, reg], capture_output=True, text=True, timeout=900).stdout
    return [l for l in out.splitlines() if "[Violation]" in l and "must name the item that moved" in l]
with tempfile.TemporaryDirectory() as d:
    reg = os.path.join(d, "r.ttl"); open(reg, "w").write(REG2)
    c, o = run("declare", reg, "--lineage", N + "L", "--reason", "service down", "--until", "2099-01-01T00:00:00Z", "--urgent", N + "UW")
    t = open(reg).read()
    expect("declare with a held backlog, package and iteration succeeds and holds five records", c == 0 and "5 item(s) held" in o)
    expect("no move is written for the backlog, the package or the iteration", moves(t, "BL") == 0 and moves(t, "PK") == 0 and moves(t, "IT") == 0)
    expect("each held work item is moved as before", moves(t, "A") == 1 and moves(t, "B") == 1)
    expect("the three containers read Suspended like the work items", t.count("backlog:hasState backlog:Suspended") == 5)
    expect("no recorded move is refused for the item it names, after declare", named(reg) == [])
    s2 = open(reg).read(); open(reg, "w").write(s2.replace("x:UW a backlog:Defect ; backlog:hasState backlog:InProgress", "x:UW a backlog:Defect ; backlog:hasState backlog:Done"))
    c, o = run("resolve", reg, "--interruption", N + "Urgent_1")
    c2, o2 = run("resume", reg, "--interruption", N + "Urgent_1", "--impact", "Two stories slipped one day; the ranking is unchanged.")
    t = open(reg).read()
    expect("resume succeeds and moves the five held records back", c == 0 and c2 == 0 and "5 item(s) moved back" in o2)
    expect("resume writes no move for a container and one more for each work item", moves(t, "BL") == 0 and moves(t, "PK") == 0 and moves(t, "IT") == 0 and moves(t, "A") == 2 and moves(t, "B") == 2)
    expect("every held record reads In Progress again", t.count("backlog:hasState backlog:Suspended") == 0 and t.count("backlog:hasState backlog:InProgress") == 5)
    expect("no recorded move is refused for the item it names, after resume", named(reg) == [])
# v1.2.0 (CT-S28): an urgent item of an archived lineage is read in the archive beside the register
ARCH = """@prefix backlog: <http://example.org/backlog#> .
@prefix x: <http://example.org/urg-tool#> .
x:OldSeed a backlog:Story ; backlog:hasState backlog:Cancelled .
x:OldOpen a backlog:Story ; backlog:hasState backlog:InProgress .
"""
def archived_case(extra_urgent, with_archive=True, toolfile=None):
    with tempfile.TemporaryDirectory() as d:
        reg = os.path.join(d, "r_v1_0_0.ttl"); open(reg, "w").write(REG)
        if with_archive: os.makedirs(os.path.join(d, "archive")); open(os.path.join(d, "archive", "r_archive_v1_0_0.ttl"), "w").write(ARCH)
        c, o = run("declare", reg, "--lineage", N + "L", "--reason", "service down", "--until", "2099-01-01T00:00:00Z", "--urgent", N + "UW")
        s = open(reg).read(); open(reg, "w").write(s.replace("x:UW a backlog:Defect ; backlog:hasState backlog:InProgress", "x:UW a backlog:Defect ; backlog:hasState backlog:Done")
                                                    + "\n<%sUrgent_1> backlog:urgentItem <%s%s> .\n" % (N, N, extra_urgent))
        r = subprocess.run([sys.executable, toolfile or tool, "resolve", reg, "--interruption", N + "Urgent_1"], capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr
c, o = archived_case("OldSeed")
expect("A1: an urgent item Cancelled in the archive and absent from the live register lets the urgency end", c == 0 and "resolved at" in o)
c, o = archived_case("OldOpen")
expect("A2: an urgent item still open in the archive keeps the urgency open and is named", c != 0 and "OldOpen" in o)
c, o = archived_case("Nowhere")
expect("A3: an urgent item in neither the register nor the archive keeps the urgency open and is named", c != 0 and "Nowhere" in o)
c, o = archived_case("OldSeed", with_archive=False)
expect("A4: with no archive beside the register an absent urgent item keeps the urgency open", c != 0 and "OldSeed" in o)
_src = open(tool).read(); _old = "bad = [str(i) for i in g.objects(u, B.urgentItem) if state_live_or_archived(g, i, ag) not in (B.Done, B.Cancelled)]"
with tempfile.TemporaryDirectory() as d2:
    mut = os.path.join(d2, "urgency_mutant.py"); open(mut, "w").write(_src.replace(_old, "bad = [str(i) for i in g.objects(u, B.urgentItem) if state(g, i) not in (B.Done, B.Cancelled)]"))
    c, o = archived_case("OldSeed", toolfile=mut)
expect("A5: a copy of the tool that reads only the live register keeps the urgency open, so the case can fail", _src.count(_old) == 1 and c != 0)
import rdflib, importlib.util
tg = rdflib.Graph(); tg.parse(latest("01-ontologies/backlog_tbox_v*.ttl"), format="turtle")
WI = rdflib.URIRef("http://example.org/backlog#WorkItem"); seen = {WI}; todo = [WI]
while todo:
    for sub in tg.subjects(rdflib.RDFS.subClassOf, todo.pop()):
        if sub not in seen: seen.add(sub); todo.append(sub)
sp = importlib.util.spec_from_file_location("urg", tool); um = importlib.util.module_from_spec(sp); sp.loader.exec_module(um)
expect("the tool's list of work item classes is the vocabulary's (%d classes)" % len(seen), sorted(um.WORK_ITEM) == sorted(str(x).rsplit("#", 1)[1] for x in seen))
print("VERDICT   :", "PASS" if not bad else "FAIL"); [print("  ", b) for b in bad]
sys.exit(1 if bad else 0)
