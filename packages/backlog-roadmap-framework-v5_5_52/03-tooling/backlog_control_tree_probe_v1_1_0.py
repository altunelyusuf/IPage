#!/usr/bin/env python3
# register-use: copy
# (audited: the probe copies the newest vocabulary, shapes, register and gate script into a scratch folder and plants its faults there)
"""backlog_control_tree_probe v1.1.0 (cases 7 to 9, story CT-S7: a probe nothing runs, a retired probe, a level's step tool) -- a control that is on no level of the control tree is refused, and each planted fault is named (Lineage 36, story CT-S1).

On a scratch copy of the package (vocabulary, shapes, register, gate script, and the names of the shipped probes):
  1 the shipped package passes: every shape, gate section and probe is on one level;
  2 a shape added with a target class that is on no level is refused, by name;
  3 a shape whose target classes are on two levels is refused; the same shape with its level stated passes;
  4 a probe that ships with no record is refused; a record of a probe that does not ship is refused;
  5 a section added to the gate script with no record is refused;
  6 a register with no control level ends in "no tree" (exit 2), not in a pass.
Three mutants of the tool (the shapes not asked, the probes not compared, the gate sections not compared) must each lose the refusal its case expects. Usage: probe [--deps].  Exit 0 when all hold.
"""
import glob, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.dirname(HERE)
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
newest = lambda pat: sorted(glob.glob(pat), key=sv)[-1]
TOOL = newest(os.path.join(HERE, "backlog_control_tree_v*.py"))
SHAPES = newest(os.path.join(PKG, "02-shacl-safeguards", "backlog_shacl_v*.ttl")); REG = newest(os.path.join(PKG, "01-ontologies", "backlog_abox_v*.ttl"))
GATE = newest(os.path.join(HERE, "backlog_gate_v*.sh"))
TBOX = newest(os.path.join(PKG, "01-ontologies", "backlog_tbox_v*.ttl"))
if sys.argv[1:] == ["--deps"]:
    print("\n".join([os.path.abspath(__file__), TOOL, SHAPES, REG, TBOX, GATE])); sys.exit(0)

bad = []
def expect(what, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + what + ("" if ok else "   <- " + str(detail)[-300:]))
    if not ok: bad.append(what)

D = tempfile.mkdtemp(prefix="control_tree_probe_")
def fresh(name):
    """A scratch package: the three real files, and an empty file for every shipped probe (the tool reads their names only)."""
    p = os.path.join(D, name)
    for d in ("01-ontologies", "02-shacl-safeguards", "03-tooling"): os.makedirs(os.path.join(p, d))
    shutil.copy(REG, os.path.join(p, "01-ontologies")); shutil.copy(TBOX, os.path.join(p, "01-ontologies")); shutil.copy(SHAPES, os.path.join(p, "02-shacl-safeguards")); shutil.copy(GATE, os.path.join(p, "03-tooling"))
    for f in glob.glob(os.path.join(HERE, "*.py")):   # v1.1.0: every shipped tool, since a level names the tool that runs its controls
        open(os.path.join(p, "03-tooling", os.path.basename(f)), "w").close()
    return p
def add(path_glob, text):
    f = glob.glob(path_glob)[0]
    with open(f, "a", encoding="utf-8") as fh: fh.write(text)
def run(pkg, tool=TOOL, *more):
    r = subprocess.run([sys.executable, "-B", tool, "--package", pkg] + list(more), capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr

SHP = lambda p: os.path.join(p, "02-shacl-safeguards", "*.ttl")
P_NOLEVEL = "\nbacklog:PlantedNoLevelShape a sh:NodeShape ; sh:targetClass backlog:LineageStatus .\n"          # a class of pure vocabulary: on no level
P_TWO = "\nbacklog:PlantedTwoLevelsShape a sh:NodeShape ; sh:targetClass backlog:Story , backlog:Lineage .\n"
P_TWO_OK = P_TWO + "backlog:PlantedTwoLevelsShape backlog:guardsControlLevel backlog:CL_Story .\n"

p = fresh("sound"); rc, out = run(p)
expect("case 1: the shipped package passes", rc == 0 and "VERDICT: PASS" in out, out)
p2 = fresh("nolevel"); add(SHP(p2), P_NOLEVEL); rc, out = run(p2)
expect("case 2: a shape whose target class is on no level is refused by name", rc == 1 and "shape PlantedNoLevelShape reaches no control level" in out, out)
p3 = fresh("two"); add(SHP(p3), P_TWO); rc, out = run(p3)
expect("case 3: a shape whose targets are on two levels is refused", rc == 1 and "shape PlantedTwoLevelsShape" in out, out)
p3b = fresh("twook"); add(SHP(p3b), P_TWO_OK); rc, out = run(p3b)
expect("case 3: the same shape with its level stated passes", rc == 0, out)
p4 = fresh("probe"); open(os.path.join(p4, "03-tooling", "backlog_planted_thing_probe_v1_0_0.py"), "w").close(); rc, out = run(p4)
expect("case 4: a probe that ships with no record is refused", rc == 1 and "probe backlog_planted_thing_probe ships and has no record" in out, out)
p4b = fresh("record"); add(os.path.join(p4b, "01-ontologies", "backlog_abox_v*.ttl"), '\nbacklog:Probe_ghost a backlog:ControlProbe ; backlog:probeFileStem "backlog_ghost_probe" ; backlog:guardsControlLevel backlog:CL_Task .\n'); rc, out = run(p4b)
expect("case 4: a record of a probe that does not ship is refused", rc == 1 and "names a file that does not ship (backlog_ghost_probe)" in out, out)
p5 = fresh("gate"); add(os.path.join(p5, "03-tooling", "backlog_gate_v*.sh"), '\necho "== A planted section — nothing records it =="\n'); rc, out = run(p5)
expect("case 5: a gate section with no record is refused", rc == 1 and "(A planted section" in out and "has no record" in out, out)
p6 = fresh("notree"); f = glob.glob(os.path.join(p6, "01-ontologies", "backlog_abox_v*.ttl"))[0]
open(f, "w", encoding="utf-8").write(open(f, encoding="utf-8").read().replace("backlog:ControlLevel ;", "backlog:BacklogConcept ;")); rc, out = run(p6)
expect("case 6: a register with no control level ends in no tree, not in a pass", rc == 2 and "NO TREE" in out, out)

REGF = lambda p: os.path.join(p, "01-ontologies", "backlog_abox_v*.ttl")
p7 = fresh("unrun"); open(os.path.join(p7, "03-tooling", "backlog_planted_idle_probe_v1_0_0.py"), "w").close()
add(REGF(p7), '\nbacklog:Probe_planted_idle a backlog:ControlProbe ; backlog:probeFileStem "backlog_planted_idle_probe" ; backlog:guardsControlLevel backlog:CL_Task .\n'); rc, out = run(p7)
expect("case 7: a shipped probe with its record that no section of the gate runs is named", "NOT RUN: probe backlog_planted_idle_probe ships and no section of the gate runs it" in out, out)
rc, out = run(p7, TOOL, "--strict")
expect("case 7: with --strict it is refused", rc == 1 and "UNPLACED: probe backlog_planted_idle_probe ships and no section of the gate runs it" in out, out)
p8 = fresh("retired"); add(REGF(p8), '\nbacklog:Probe_gone a backlog:ControlProbe ; backlog:probeFileStem "backlog_gone_probe" ; backlog:guardsControlLevel backlog:CL_Task ; backlog:probeRetiredBecause "What it proved is proven by another probe." .\n'); rc, out = run(p8)
expect("case 8: a retired probe keeps its record with the reason and passes without its file", rc == 0 and "retired probes: " in out, out)
open(os.path.join(p8, "03-tooling", "backlog_gone_probe_v1_0_0.py"), "w").close(); rc, out = run(p8)
expect("case 8: a probe recorded as retired that still ships is refused", rc == 1 and "probe backlog_gone_probe is recorded as retired and still ships" in out, out)
p9 = fresh("steptool"); add(REGF(p9), '\nbacklog:CL_Task backlog:controlsRunByToolStem "backlog_no_such_tool" .\n'); rc, out = run(p9)
expect("case 9: a level that names a tool that does not ship is refused", rc == 1 and "names the tool backlog_no_such_tool" in out, out)

src = open(TOOL, encoding="utf-8").read()
MUT = [("the shapes are not asked", "if list(both.query(pq, initBindings={\"this\": shp})):", "if False:", p2),
       ("the probes are not compared", "for st in sorted(shipped - set(recp)): bad.append(", "for st in []: bad.append(", p4),
       ("the gate sections are not compared", "if i not in rec: bad.append(", "if i not in rec: (lambda *a: None)(", p5),
       ("a probe nothing runs is not refused", "if not run: (bad if strict else idle).append(", "if not run: (lambda *a: None)(", p7)]
for k, (name, old, new, planted) in enumerate(MUT):
    ok_text = src.count(old) == 1
    expect("mutant text is in the tool (%s)" % name, ok_text)
    if not ok_text: continue
    m = os.path.join(D, "backlog_control_tree_v9_9_%d.py" % k); open(m, "w", encoding="utf-8").write(src.replace(old, new))
    rc, out = run(planted, m, *(("--strict",) if k == 3 else ()))
    named = {0: "shape PlantedNoLevelShape reaches no control level", 1: "probe backlog_planted_thing_probe ships and has no record", 2: "(A planted section", 3: "probe backlog_planted_idle_probe ships and no section"}[k]
    expect("mutant caught: the refusal the case expects is gone (%s)" % name, named not in out, out)
shutil.rmtree(D, ignore_errors=True)
print("VERDICT: " + ("PASS -- %d expectations hold" % 21 if not bad else "FAIL -- " + "; ".join(bad)))
sys.exit(1 if bad else 0)
