#!/usr/bin/env python3
"""backlog_order_revision_probe v1.1.0 -- a stage revision from the Backlog stage reads as ordered in the order check (G130).

A planted lineage on a witness map (no git): old Backlog output O1 at commit c3, items admitted by it at c4, then a StageRevision retracts O1, the rebuilt output O2 appears at c6.
  1 items first seen after O1, admitted by O2, revision recorded: ORDERED
  2 a new item added after the retraction and before O2, admitted by O2: ORDERED
  3 an item first seen BEFORE O1 (never in the chain): still BYPASS
  4 O1 flagged retracted but no StageRevision names it: BYPASS (the record is verified, not trusted)
  5 an item after O1 that O2 does not admit: BYPASS
  6 (v1.1.0) an item admitted by O1 and again by O2, as a second revision does: ORDERED
  7 an item admitted twice, by two outputs that are both retracted, no active one: BYPASS
  8 an item admitted by O1 (retracted) only, after O1: BYPASS
  and two mutants of the checker, each caught: only the first admission in name order is read (case 6 fails), and any admission counts, retracted or not (cases 7 and 8 fail)
Exit 0 when every expectation holds, 1 otherwise."""
import glob, json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.dirname(HERE)
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
latest = lambda pat: sorted(glob.glob(os.path.join(PKG, pat)), key=sv)[-1]
if sys.argv[1:] == ["--deps"]:
    print(latest("03-tooling/backlog_lineage_order_check_v*.py")); print(latest("03-tooling/fixtures/fixture_lineage_bypass_negative_v*.ttl")); print(latest("03-tooling/fixtures/fixture_lineage_bypass_negative_witness_v*.json")); print(os.path.abspath(__file__)); sys.exit(0)
CHK = latest("03-tooling/backlog_lineage_order_check_v*.py")
HEAD = "@prefix backlog: <http://example.org/backlog#> .\n@prefix ex: <http://example.org/orp#> .\n"
OUT = lambda n, st, c, cons, extra="": 'ex:%s a backlog:StageOutput ; backlog:outputOfStage backlog:Stage_%s ; backlog:belongsToLineage ex:L ; backlog:closedAtCommit "%s" ; backlog:hasStateDigest "d%s" %s%s .\n' % (n, st, c, n, ("; backlog:consumesOutput ex:%s " % cons) if cons else "", extra)
def register(items, record=True, retract=True, extra_retracted=False):
    t = HEAD + "ex:L a backlog:Lineage ; backlog:lineageArchived false .\nex:M a backlog:Mission ; backlog:belongsToLineage ex:L .\n"
    t += OUT("OM", "Mission", "c1", "") + OUT("OS", "Scope", "c1b", "OM") + OUT("OG", "Goal", "c2", "OS") + OUT("OO", "Objective", "c2b", "OG")
    t += OUT("O1", "Backlog", "c3", "OO", "; backlog:outputRetracted true" if retract else "") + OUT("O2", "Backlog", "c6", "OO")
    if extra_retracted:
        t += OUT("O0", "Backlog", "c2c", "OO", "; backlog:outputRetracted true")
    if record:
        t += "ex:Rev a backlog:StageRevision ; backlog:revisesLineage ex:L ; backlog:revisesFromStage backlog:Stage_Backlog ; backlog:retractsOutput ex:O1 ; backlog:revisionReason \"Two pieces of work.\" ; backlog:revisedAtCommit \"c5\" .\n"
    for n, adm in items:
        t += 'ex:%s a backlog:Story ; backlog:hasIdentifier "%s" ; backlog:hasState backlog:Done ; backlog:belongsToLineage ex:L ; ' % (n, n)
        t += " ; ".join('backlog:admittedByOutput ex:%s' % a for a in adm.split(",")) + " .\n"
    return t
W = {"L": ["c0", 100], "M": ["c1", 110], "OM": ["c1", 110], "OS": ["c1b", 115], "OG": ["c2", 120], "OO": ["c2b", 125], "O1": ["c3", 130], "O2": ["c6", 160],
     "Rev": ["c5", 150], "O0": ["c2c", 127], "Old": ["c4", 140], "New": ["c5b", 155], "Pre": ["c0", 100], "Odd": ["c4", 140]}
bad = []
def verdict(name, text, want):
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "r.ttl"); open(f, "w").write(text); w = os.path.join(d, "w.json"); json.dump(W, open(w, "w"))
        out = subprocess.run([sys.executable, CHK, f, "--witness", w], capture_output=True, text=True).stdout
    got = "BYPASS" if "BYPASS" in out else ("ORDERED" if "ORDERED" in out else "OTHER")
    ok = got == want
    print(("PASS  " if ok else "FAIL  ") + "%s (%s)" % (name, got))
    if not ok: bad.append(name)
verdict("1 items admitted by the rebuilt output, revision recorded", register([("Old", "O2")]), "ORDERED")
verdict("2 a new item added after the retraction, admitted by the rebuilt output", register([("Old", "O2"), ("New", "O2")]), "ORDERED")
verdict("3 an item first seen before the first Backlog output is still a bypass", register([("Pre", "O2")]), "BYPASS")
verdict("4 flagged retracted with no StageRevision naming it: still a bypass", register([("Old", "O2")], record=False), "BYPASS")
verdict("5 an item the rebuilt output does not admit: still a bypass", register([("Odd", "O1")]), "BYPASS")
verdict("6 an item admitted by the retracted output and again by the rebuilt one reads ordered", register([("Old", "O1,O2")]), "ORDERED")
verdict("7 an item admitted only by outputs that are both retracted is still a bypass", register([("Old", "O0,O1")], extra_retracted=True), "BYPASS")
verdict("8 an item admitted by the retracted output only is still a bypass", register([("Old", "O1")]), "BYPASS")
# two mutants of the checker, each run on the cases it must fail
SRC = open(CHK).read()
MUT = {"A: only the first admission in name order is read": ("any(o in active_backlog for o in g.objects(i, B.admittedByOutput))", "sorted(g.objects(i, B.admittedByOutput))[0] in active_backlog", [6]),
       "B: any admission counts, a retracted one too": ("any(o in active_backlog for o in g.objects(i, B.admittedByOutput))", "any(True for o in g.objects(i, B.admittedByOutput))", [7, 8])}
CASES = {6: register([("Old", "O1,O2")]), 7: register([("Old", "O0,O1")], extra_retracted=True), 8: register([("Old", "O1")])}
WANT = {6: "ORDERED", 7: "BYPASS", 8: "BYPASS"}
for name, (old, new, cases) in MUT.items():
    assert SRC.count(old) == 1, name
    with tempfile.TemporaryDirectory() as d:
        m = os.path.join(d, "mut.py"); open(m, "w").write(SRC.replace(old, new)); w = os.path.join(d, "w.json"); json.dump(W, open(w, "w"))
        caught = []
        for c in cases:
            f = os.path.join(d, "r.ttl"); open(f, "w").write(CASES[c])
            out = subprocess.run([sys.executable, m, f, "--witness", w], capture_output=True, text=True).stdout
            got = "BYPASS" if "BYPASS" in out else ("ORDERED" if "ORDERED" in out else "OTHER")
            if got != WANT[c]: caught.append(c)
        ok = len(caught) == len(cases)
        print(("PASS  " if ok else "FAIL  ") + "mutant %s: caught by case(s) %s" % (name, caught))
        if not ok: bad.append("mutant " + name)

# ---- v1.2.0 (Lineage 36, story CT-S13): with a baseline, the order check relies on the release that judged an unchanged lineage and judges a changed one.
# A scratch git repository holds the shipped fixture of a bypassed lineage as its register, committed: that commit is the baseline. ----
import shutil
def expect(what, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + "relies " + what + ("" if ok else "   <- " + str(detail)[-300:]))
    if not ok: bad.append("relies " + what)
TOOL = latest("03-tooling/backlog_lineage_order_check_v*.py"); FIX = latest("03-tooling/fixtures/fixture_lineage_bypass_negative_v*.ttl"); WIT = latest("03-tooling/fixtures/fixture_lineage_bypass_negative_witness_v*.json")
D = tempfile.mkdtemp(prefix="order_relies_probe_"); os.makedirs(os.path.join(D, "01-ontologies"))
R = os.path.join(D, "01-ontologies", "backlog_abox_v1_0_0.ttl"); shutil.copy(FIX, R)
ENV = dict(os.environ, GIT_AUTHOR_NAME="probe", GIT_AUTHOR_EMAIL="probe@example.org", GIT_COMMITTER_NAME="probe", GIT_COMMITTER_EMAIL="probe@example.org")
git = lambda *a: subprocess.run(["git", "-C", D] + list(a), capture_output=True, text=True, env=ENV)
git("init", "-q"); git("add", "-A"); git("commit", "-q", "-m", "baseline"); BASE = git("rev-parse", "HEAD").stdout.strip()
def run(*a):
    r = subprocess.run([sys.executable, "-B", TOOL, R, "--witness", WIT] + list(a), capture_output=True, text=True, env=ENV); return r.returncode, r.stdout + r.stderr
rc, out = run("--baseline", BASE)
expect("1: with nothing changed since the baseline no lineage is judged, each is named as relied on, and the verdict is a pass", rc == 0 and "relied on   : 2 lineage(s)" in out and "BYPASS" not in out and "VERDICT     : PASS" in out, out)
rc, out = run("--baseline", BASE, "--judge-untouched")
expect("2: with --judge-untouched the unchanged lineages are judged as before: the bypass is shown and does not block", rc == 0 and "T1 first c1 < Stage_Backlog output c9" in out and "relied on" not in out, out)
open(R, "a").write('\nex:T_New a backlog:ExecutionTask ; backlog:belongsToLineage ex:L .\n')
rc, out = run("--baseline", BASE)
expect("3: a changed record of the bypassed lineage has that lineage judged again and its bypass blocks; the other lineage is relied on", rc == 2 and re.search(r"^  L\s+BYPASS", out, re.M) is not None and "< Stage_Backlog output c9" in out and "relied on   : 1 lineage(s)" in out, "rc=%s %s" % (rc, out))
rc, out = run()
expect("4: without a baseline every lineage is judged and the bypass blocks, as before", rc == 2 and "relied on" not in out, out)
shutil.rmtree(D, ignore_errors=True)
print("VERDICT: %s" % ("PASS -- 12 expectations hold, 2 mutants caught" if not bad else "FAIL -- " + "; ".join(bad)))
sys.exit(1 if bad else 0)
