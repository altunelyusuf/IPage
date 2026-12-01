#!/usr/bin/env python3
"""backlog_probe_inputs_probe v1.7.0 (case S9: a scope that names a property; v1.6.0: cases S1 to S8, story CT-S13: a scoped key moves with the records its probe names and with nothing else) -- the measured inputs of a probe are measured, and a stamp built on them moves exactly when they do (G128).

Builds a throwaway package, runs small probes in it under backlog_probe_inputs, and shows: what is read is listed; a changed input changes the key and an unread
file does not; a file added to a listed directory, an absent file appearing, and a new version of a tool the probe read each change it; a run that read outside the
package, wrote inside it, changed directory, or was not traced is not usable; the exported file and the session record agree. v1.5.0: a probe that says its inputs are the declared ones is run untraced, leaves no record, has no measured key and is not asked
for a measurement, while its unmarked twin is measured as before; two mutants of the tool (the line ignored at the run, the line ignored at the question) are seen. Exit 0 when every expectation holds."""
import glob, importlib.util, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
TOOL = sorted(glob.glob(os.path.join(HERE, "backlog_probe_inputs_v*.py")), key=sv)[-1]
if sys.argv[1:] == ["--deps"]:
    print(TOOL); print(os.path.abspath(__file__)); sys.exit(0)
spec = importlib.util.spec_from_file_location("pin", TOOL); pin = importlib.util.module_from_spec(spec); spec.loader.exec_module(pin)
bad = []; COUNT = [0]


def expect(name, ok):
    COUNT[0] += 1
    print(("PASS  " if ok else "FAIL  ") + name)
    if not ok:
        bad.append(name)


if not pin.strace_works():
    print("VERDICT: NOT RUN -- strace cannot trace in this environment, so no input can be measured here (the gate keeps the declared inputs)")
    sys.exit(0)

work = os.path.realpath(tempfile.mkdtemp(prefix="pin_probe_"))
pkg = os.path.join(work, "pkg"); memo = os.path.join(work, "memo")
os.makedirs(os.path.join(pkg, "03-tooling")); os.makedirs(os.path.join(pkg, "data")); os.makedirs(os.path.join(pkg, "lists"))
w = lambda rel, t: open(os.path.join(pkg, rel), "w").write(t)
for r, t in (("data/a.txt", "a1"), ("data/b.txt", "b1"), ("data/unread.txt", "u1"), ("lists/one.txt", "1"), ("03-tooling/tool_v1_0_0.py", "X = 1\n"), ("03-tooling/other_v1_0_0.py", "Y = 1\n")):
    w(r, t)


def probe(name, body):
    w("03-tooling/%s_v1_0_0.py" % name, "import os, sys, glob\nsys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\nP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))\n" + body)
    return os.path.join(pkg, "03-tooling", "%s_v1_0_0.py" % name)


def run(name, body, env=None):
    s = probe(name, body)
    old = dict(os.environ)
    try:
        os.environ.update(env or {})
        rc = pin.cmd_run(s, pkg, memo, os.path.join(work, name + ".out"))
    finally:
        os.environ.clear(); os.environ.update(old)
    return rc, json.load(open(pin._recfile(memo, name)))


def key(name):
    return pin.key_of(json.load(open(pin._recfile(memo, name))), pkg)


rc, rec = run("reader", "import tool_v1_0_0\nopen(os.path.join(P,'data','a.txt')).read(); open(os.path.join(P,'data','b.txt')).read()\nglob.glob(os.path.join(P,'lists','*.txt'))\nos.path.exists(os.path.join(P,'data','later.txt'))\n")
expect("a clean run is usable and exits 0", rc == 0 and rec["usable"])
expect("the files read are listed (the probe itself, the tool it imports, two data files)", {"data/a.txt", "data/b.txt", "03-tooling/tool_v1_0_0.py", "03-tooling/reader_v1_0_0.py"} <= set(rec["files"]))
expect("a file that was not read is not listed", "data/unread.txt" not in rec["files"] and "03-tooling/other_v1_0_0.py" not in rec["files"])
expect("the directory the probe globbed is listed, and the path it looked for and did not find is recorded as absent", "lists" in rec["dirs"] and "data/later.txt" in rec["absent"])
k0 = key("reader")
expect("the key is stable while nothing changed", key("reader") == k0)
w("data/unread.txt", "u2")
expect("changing a file the probe did not read leaves the key alone", key("reader") == k0)
w("03-tooling/unrelated_v1_0_0.py", "Z = 1\n")
expect("an unrelated new tool in the script directory leaves the key alone", key("reader") == k0)
w("data/b.txt", "b2")
k1 = key("reader")
expect("changing a file the probe read changes the key", k1 != k0)
w("lists/two.txt", "2")
k2 = key("reader")
expect("a file added to a directory the probe listed changes the key", k2 != k1)
w("data/later.txt", "now")
k3 = key("reader")
expect("the absent file appearing changes the key", k3 != k2)
w("03-tooling/tool_v1_1_0.py", "X = 2\n")
expect("a new version of a tool the probe read changes the key", key("reader") != k3)

rc, rec = run("outsider", "import os\nf = os.path.expanduser('/home/claude/.pin_outside_test'); open(f, 'w').write('x'); open(f).read(); os.remove(f)\n") if os.access("/home/claude", os.W_OK) else (0, {"usable": False})
expect("a run that read a file outside the package is not usable", not rec["usable"])
rc, rec = run("writer", "open(os.path.join(P,'data','made.txt'),'w').write('x')\n")
expect("a run that wrote a file inside the package is not usable", not rec["usable"])
rc, rec = run("mover", "import subprocess\nsubprocess.run(['true'], cwd='/')\n")
expect("a run whose child changed directory is not usable", not rec["usable"])
rc, rec = run("quiet", "print('x')\n", env={"BACKLOG_NO_TRACE": "1"})
expect("an untraced run writes an unusable record and no key is offered", not rec["usable"] and subprocess.run([sys.executable, TOOL, "key", "quiet", pkg, memo], capture_output=True).returncode == 1)
rc, rec = run("failing", "sys.exit(3)\n")
expect("the exit code of the probe is the exit code of the run", rc == 3)

repo = os.path.join(work, "PROBE_INPUTS.json")
pin.cmd_export(memo, repo)
doc = json.load(open(repo))
expect("the export holds the record of every probe that exited 0, usable or not, and is sorted", "reader" in doc["probes"] and "failing" not in doc["probes"] and list(doc["probes"]) == sorted(doc["probes"]))
shutil.rmtree(memo)
out = subprocess.run([sys.executable, TOOL, "key", "reader", pkg, memo, repo], capture_output=True, text=True)
key_after = pin.key_of(doc["probes"]["reader"], pkg)
expect("a fresh session builds the same key from the exported record", out.returncode == 0 and out.stdout.strip() == key_after)
out = subprocess.run([sys.executable, TOOL, "key", "writer", pkg, memo, repo], capture_output=True, text=True)
expect("an exported record that is not usable offers no key", out.returncode == 1 and not out.stdout.strip())
w("03-tooling/reader_v1_0_0.py", "import tool_v1_0_0, os, sys\n")
expect("a changed probe changes its own key (the script is one of its inputs)", pin.key_of(doc["probes"]["reader"], pkg) != key_after)

has = lambda n, m, r=None: subprocess.run([sys.executable, TOOL, 'has', n, m] + ([r] if r else []), capture_output=True).returncode
nm = os.path.join(work, "memo2"); rf2 = os.path.join(work, "inputs2.json")
expect("has: a probe with no record in the session or the file has none", has("reader", nm, rf2) == 1)
rc, rec = run("quiet2", "print('x')\n", env={"BACKLOG_NO_TRACE": "1"})
doc2 = pin.cmd_export(memo, os.path.join(work, "inputs3.json"))
expect("has: the repo file holds a record after the export, and a probe that was only run untraced is not in it",
       has("reader", nm, repo) == 0 and "quiet2" not in json.load(open(os.path.join(work, "inputs3.json")))["probes"])

# ---- v1.2.0: a probe marked `register-use: reference-only` is keyed on the reference part of the register file, not on its bytes or its versioned name ----
rp = os.path.join(work, "refpkg"); os.makedirs(os.path.join(rp, "01-ontologies")); os.makedirs(os.path.join(rp, "03-tooling"))
FWN = "http://example.org/backlog-framework-register#"
BASE = "<http://example.org/backlog> <http://www.w3.org/2002/07/owl#versionInfo> \"1.1.0\" .\n<http://example.org/backlog#V1> a <http://example.org/backlog#RuleSet> .\n<%sS1> a <http://example.org/backlog#Story> .\n" % FWN
open(os.path.join(rp, "01-ontologies", "backlog_abox_v1_1_0.ttl"), "w").write(BASE)
open(os.path.join(rp, "03-tooling", "marked_probe_v1_0_0.py"), "w").write("#!/usr/bin/env python3\n# register-use: reference-only\n")
open(os.path.join(rp, "03-tooling", "plain_probe_v1_0_0.py"), "w").write("#!/usr/bin/env python3\n")
mk = lambda n: {"probe": n, "script_dir": "03-tooling", "files": ["01-ontologies/backlog_abox_v1_1_0.ttl"], "present_dirs": [], "dirs": ["01-ontologies"], "absent": [], "family": []}
k0m, k0p = pin.key_of(mk("marked_probe"), rp), pin.key_of(mk("plain_probe"), rp)
os.rename(os.path.join(rp, "01-ontologies", "backlog_abox_v1_1_0.ttl"), os.path.join(rp, "01-ontologies", "backlog_abox_v1_2_0.ttl"))
r2 = lambda n: mk(n)   # the record still names the OLD file name, as a real record does one release later
_f = os.path.join(rp, "01-ontologies", "backlog_abox_v1_2_0.ttl"); _t = open(_f).read().replace('\"1.1.0\"', '\"1.2.0\"'); open(_f, "w").write(_t)   # the header version moves with every release (v1.4.0)
open(os.path.join(rp, "01-ontologies", "backlog_abox_v1_2_0.ttl"), "a").write("<%sS2> a <http://example.org/backlog#Story> .\n" % FWN)
expect("reference-only: a new record in the register and a new versioned file name leave the key unchanged", pin.key_of(r2("marked_probe"), rp) == k0m)
expect("an unmarked probe is keyed on the bytes: the same two changes move its key", pin.key_of(r2("plain_probe"), rp) != k0p)
open(os.path.join(rp, "01-ontologies", "backlog_abox_v1_2_0.ttl"), "a").write("<http://example.org/backlog#V2> a <http://example.org/backlog#RuleSet> .\n")
expect("reference-only: a change to the controlled vocabulary moves the key", pin.key_of(r2("marked_probe"), rp) != k0m)

# ---- v1.6.0 (story CT-S13): a probe that names the records it reads is keyed on them and on the definitions ----
BK = "http://example.org/backlog#"
def more(text): open(_f, "a").write(text)
more("<%sR9> <%shasRulingIdentifier> \"G9\" .\n<%sR8> <%shasRulingIdentifier> \"G8\" .\n<%sL_A> a <%sLineage> .\n<%sI_A> <%sbelongsToLineage> <%sL_A> .\n<%sC_A> <%scheckpointOfBox> <%sI_A> .\n<%sI_B> <%sbelongsToLineage> <%sL_B> .\n"
     % (FWN, BK, FWN, BK, FWN, BK, FWN, BK, FWN, FWN, BK, FWN, FWN, BK, FWN))
open(os.path.join(rp, "03-tooling", "scoped_probe_v1_0_0.py"), "w").write("#!/usr/bin/env python3\n# register-use: scoped; rulings G9; lineages L_A\n")
open(os.path.join(rp, "03-tooling", "empty_scope_probe_v1_0_0.py"), "w").write("#!/usr/bin/env python3\n# register-use: scoped;\n")
ks = lambda: pin.key_of(mk("scoped_probe"), rp)
mk2 = lambda n: dict(mk(n), files=["01-ontologies/backlog_abox_v1_2_0.ttl"])
k = ks(); ke = pin.key_of(mk2("empty_scope_probe"), rp)
more("<%sI_B> <%shasTitle> \"a record of another lineage\" .\n<%sR8> <%shasTitle> \"another ruling\" .\n<%sS3> a <%sStory> .\n" % (FWN, BK, FWN, BK, FWN, BK))
expect("S1: a change of a record of another lineage, of another ruling and a new record leave the scoped key", ks() == k)
expect("S2: a scope line that names nothing is no scope: the probe is keyed on the bytes of the file and the same changes move its key", pin.key_of(mk2("empty_scope_probe"), rp) != ke)
more("<%sR9> <%shasTitle> \"the named ruling changed\" .\n" % (FWN, BK)); k1 = ks()
expect("S3: a change of the named ruling record moves the key", k1 != k)
more("<%sI_A> <%shasTitle> \"a record of the named lineage changed\" .\n" % (FWN, BK)); k2 = ks()
expect("S4: a change of a record of the named lineage moves the key", k2 != k1)
more("<%sC_A> <%shasTitle> \"a record two links from the lineage changed\" .\n" % (FWN, BK)); k3 = ks()
expect("S5: a change of a record that points at a record of the lineage (two links) moves the key", k3 != k2)
more("<%sV3> a <%sRuleSet> .\n" % (BK, BK))
expect("S6: a change of the definitions moves the key", ks() != k3)
# a probe whose measured record cannot be used: keyed on what it declares, the register read through its line
DEP = "import sys, os\nif sys.argv[1:] == ['--deps']:\n    print(os.path.abspath(__file__)); print(%r); sys.exit(0)\n" % _f
open(os.path.join(rp, "03-tooling", "scoped_decl_probe_v1_0_0.py"), "w").write("#!/usr/bin/env python3\n# register-use: scoped; rulings G9\n" + DEP)
open(os.path.join(rp, "03-tooling", "plain_decl_probe_v1_0_0.py"), "w").write("#!/usr/bin/env python3\n" + DEP)
dk = lambda n: pin.declared_key(os.path.join(rp, "03-tooling", n + "_v1_0_0.py"), rp)
d0 = dk("scoped_decl_probe"); more("<%sS4> a <%sStory> .\n" % (FWN, BK)); d1 = dk("scoped_decl_probe"); more("<%sR9> <%shasTitle> \"again\" .\n" % (FWN, BK))
expect("S7: with no usable measured record a scoped probe is keyed on what it declares: a record outside its scope leaves the key, one inside moves it", d0 is not None and d1 == d0 and dk("scoped_decl_probe") != d1)
expect("S8: a probe with no register-use line has no such key and falls back as before", dk("plain_decl_probe") is None)
open(os.path.join(rp, "03-tooling", "pred_probe_v1_0_0.py"), "w").write("#!/usr/bin/env python3\n# register-use: scoped; rulings G9; predicates adoptsRuleSet\n")
kp = lambda: pin.key_of(mk("pred_probe"), rp); p0 = kp(); more("<%sS5> a <%sStory> .\n" % (FWN, BK)); p1 = kp(); more("<%sL_B> <%sadoptsRuleSet> <%sV1> .\n" % (FWN, BK, BK))
expect("S9: a scope that names a property: a statement made with it moves the key whoever its subject is, another new record does not", p1 == p0 and kp() != p1 and ks() == pin.key_of(mk("scoped_probe"), rp))

# v1.5.0: a probe that says `# inputs: declared` (Lineage 36, story CT-S9)
import contextlib, io
def quiet(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()) as buf: rc = fn(*a, **k)
    return rc, buf.getvalue().strip()
def declared_cases(mod):
    BODY = "open(os.path.join(P, 'data', 'a.txt')).read()\nprint('ok')\n"
    sd = probe("declared_probe", BODY); t = open(sd).read(); open(sd, "w").write("# inputs: declared\n" + t)
    sp = probe("twin_probe", BODY)
    for n in ("declared_probe", "twin_probe"):
        if os.path.exists(mod._recfile(memo, n)): os.remove(mod._recfile(memo, n))
    rc_d = mod.cmd_run(sd, pkg, memo, os.path.join(work, "declared.out")); rc_t = mod.cmd_run(sp, pkg, memo, os.path.join(work, "twin.out"))
    return {"a marked probe runs and passes untraced": rc_d == 0 and open(os.path.join(work, "declared.out")).read().strip() == "ok",
            "a marked probe leaves no record": not os.path.exists(mod._recfile(memo, "declared_probe")),
            "a marked probe has no measured key": quiet(mod.cmd_key, "declared_probe", pkg, memo)[0] == 1,
            "a marked probe is not asked for a measurement": quiet(mod.cmd_has, "declared_probe", memo, None, pkg)[0] == 0,
            "its unmarked twin is measured: a usable record and a key": rc_t == 0 and os.path.exists(mod._recfile(memo, "twin_probe")) and json.load(open(mod._recfile(memo, "twin_probe")))["usable"] and quiet(mod.cmd_key, "twin_probe", pkg, memo)[0] == 0,
            "a probe with no record and no line is asked for a measurement": quiet(mod.cmd_has, "never_run_probe", memo, None, pkg)[0] == 1}
for k, v in declared_cases(pin).items(): expect("declared inputs -- " + k, v)
_src = open(TOOL, encoding="utf-8").read()
for what, old, new in (("the line is ignored at the run", "    if declared_only(script):\n        with open(out", "    if False:\n        with open(out"),
                       ("the line is ignored at the question", "    if sc and declared_only(sc):\n        return 0 ", "    if False:\n        return 0 ")):
    if _src.count(old) != 1:
        expect("mutant text found: " + what, False); continue
    mp = os.path.join(work, "backlog_probe_inputs_v9_9_9.py"); open(mp, "w", encoding="utf-8").write(_src.replace(old, new))
    sp_ = importlib.util.spec_from_file_location("pin_mut", mp); mm = importlib.util.module_from_spec(sp_); sp_.loader.exec_module(mm)
    expect("mutant caught: " + what, not all(declared_cases(mm).values()))

shutil.rmtree(work, ignore_errors=True)
print("VERDICT: %s" % ("PASS -- %d expectations hold" % COUNT[0] if not bad else "FAIL -- " + "; ".join(bad)))
sys.exit(1 if bad else 0)
