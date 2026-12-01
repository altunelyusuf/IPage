#!/usr/bin/env python3
"""backlog_box_step_probe v1.17.0 (Lineage 36, CT-S23: a box planned in advance and opened in place keeps the paths disclosed at its opening) -- v1.15.0 (Lineage 36, story CT-S11; course-management handover of 2026-11-30: a close writes a reading for every objective its story pursues or can move, refuses at the step when one is missing, and records a container Done with its last member; cases CT1 to CT6 at the end). v1.14.1 (Lineage 36, CT-S3: `--deps` names what the probe reads and runs nothing; without it the gate ran the whole probe, minutes of it, each time it only asked for the inputs). v1.14.0 (box 58: the tool honours grooming, Definition of Done and concerns the register already holds; the fixture story now links its acceptance criterion, as a real register does). v1.11.0 (box 50: an owed general evidence class is now written by the close, so the case that proved its refusal now proves it is covered). v1.10.0 (box 49: every close spec carries a finding, since the box tool v3.2.0 refuses a close that names none; the refusal itself is proved in backlog_box_close_links_probe). v1.9.0 (Lineage 29, package 14; 2SISA delivery handover, G233): a story opened with `KEY:design+build+verification` holds three tasks of those three types, each with its own readiness check, transitions and, at the close, its own evidence, and a task or a task's evidence that is missing is refused; a bare KEY still records the one build task; a refused step prints every violation it found, grouped by the check that raised it, not the first few, and puts the register back. v1.8.0 (IPage handover box-tool-for-an-adopting-register, C5): a planned box is opened in place whatever ORDER its own predicates
are written in, because a graph serializer is free to reorder them (it alphabetises them) and the tool must still open the box, not refuse it. v1.7.0
treated box 5's layout (hasCapacity before hasState, named "odd") as one the tool "cannot open in place" and refused; that was this exact reordering,
so v1.7.0's assertion is superseded here, not silently dropped: box 5 now opens correctly, and a genuinely unrecoverable layout (box 6, no hasCapacity
at all) takes over proving that a truly unreadable box is still refused rather than guessed at.
v1.7.0 (Lineage 29, box 41: a time-box planned in advance is opened in place, once, with its base plan kept, and only with member stories; a time-box already open is still refused) -- v1.6.0 -- the step tool accepts a box recorded in order and refuses each fault made by hand (Lineage 21, D3), and reads the obligations of a status from the register (Lineage 22, D3).

A tiny package inside a throwaway git repository (the package sits one folder down, as the real one does). The tool is run as it is run for real; each refusal is planted and the same box then passes once the fault is removed
(a tool that refuses is not thereby correct). Planted: work before the box opened, a story not Proposed, a box opened twice, a close with no checkpoint, a name changed by hand, a published
statement edited away, an artifact older than the box. Positive: open, checkpoint and close leave a Done story with a single state, a Done box and a deployment unit.
"""
import os, re, shutil, subprocess, sys, tempfile, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = sorted((f for f in os.listdir(HERE) if re.match(r"backlog_box_step_v\d+_\d+_\d+\.py$", f)), key=lambda f: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)", f)[0]])[-1]
if sys.argv[1:] == ["--deps"]:
    print(os.path.abspath(__file__)); print(os.path.join(HERE, TOOL)); sys.exit(0)
MUTANT = sys.argv[sys.argv.index("--tool") + 1] if "--tool" in sys.argv else None   # a planted mutant of the tool, to prove the cases can fail
bad, COUNT = [], [0]
def expect(name, ok):
    COUNT[0] += 1
    print(("PASS  " if ok else "FAIL  ") + name)
    if not ok: bad.append(name)
work = tempfile.mkdtemp()
pk = os.path.join(work, "pkg"); os.makedirs(os.path.join(pk, "01-ontologies")); os.makedirs(os.path.join(pk, "03-tooling"))
shutil.copy(MUTANT or os.path.join(HERE, TOOL), os.path.join(pk, "03-tooling", TOOL))
REG = os.path.join(pk, "01-ontologies", "backlog_abox_v1_1_0.ttl")
open(REG, "w").write("""@prefix fw: <http://example.org/backlog-framework-register#> .
@prefix backlog: <http://example.org/backlog#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
<http://example.org/backlog> owl:versionInfo "1.1.0" .
fw:L_AdaptiveProof a backlog:Lineage ; backlog:hasLineageStatus backlog:LS_InProgress .
fw:KO a backlog:KickOff ; backlog:kicksOffLineage fw:L_AdaptiveProof .
fw:ST_AP_A a backlog:Story ; backlog:hasIdentifier "A" ; backlog:hasState backlog:Proposed ; backlog:hasEffort 3.0 ;
    backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:producedByStage fw:Out_B ; backlog:hasAcceptanceCriterion fw:AC_AP_A .
fw:AC_AP_A a backlog:AcceptanceCriterion ; backlog:hasGherkinText "Given a, When b, Then c." .
fw:ST_AP_P a backlog:Story ; backlog:hasIdentifier "P" ; backlog:hasState backlog:InProgress ; backlog:hasEffort 1.0 ;
    backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:producedByStage fw:Out_B .
""")
ART = "03-tooling/artifact.txt"
def git(*a): return subprocess.run(["git", "-C", pk] + list(a), capture_output=True, text=True)
def publish():
    git("add", "-A"); git("-c", "user.email=p@p", "-c", "user.name=p", "commit", "-qm", "p"); git("update-ref", "refs/remotes/origin/main", "HEAD")
subprocess.run(["git", "-C", work, "init", "-q"])
# G247: the packages these cases open boxes in are real git clones, so they are armed like a working clone (guard configuration, git hooks, session hooks) and carry the next-act tool
import glob as _gl
_na = sorted(_gl.glob(os.path.join(HERE, "backlog_next_act_v*.py")), key=lambda f: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)", f)[0]])[-1]
shutil.copy(_na, os.path.join(pk, "03-tooling", os.path.basename(_na)))
open(os.path.join(work, ".backlog-guard.json"), "w").write("{}"); os.makedirs(os.path.join(work, ".githooks")); open(os.path.join(work, ".githooks", "commit-msg"), "w").write("#!/bin/sh\n")
subprocess.run(["git", "-C", work, "config", "core.hooksPath", ".githooks"]); os.makedirs(os.path.join(work, ".claude")); open(os.path.join(work, ".claude", "settings.json"), "w").write('{"x": "backlog_guard_claude_hook"}')
open(os.path.join(pk, "03-tooling", "other.py"), "w").write("x = 1\n"); publish()
def run(*a):
    r = subprocess.run([sys.executable, os.path.join(pk, "03-tooling", TOOL), REG] + list(a), capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr
OPEN = ["open", "1", "t", "g", "A", "--capacity", "3"]
spec = {"stories": {"A": {"artifact": ART, "method": "m", "tool": "t", "harness": "h", "demo": "d", "result": "r"}}, "run_result": "ok", "release_title": "rel",
        "findings": [{"key": "F", "root_cause": "rc", "remedy": "rm"}], "observations": [{"obj": "X", "value": 1, "method": "m"}]}
json.dump(spec, open(os.path.join(work, "spec.json"), "w"))
SP = os.path.join(work, "spec.json")

open(os.path.join(pk, "03-tooling", "other.py"), "w").write("x = 2\n")
rc, out = run(*OPEN)
expect("open is refused when a governed file already differs from the published tree", rc != 0 and "work began before the box was opened" in out)
open(os.path.join(pk, "03-tooling", "other.py"), "w").write("x = 1\n")
rc, out = run("open", "1", "t", "g", "P", "--capacity", "3")
expect("open is refused for a story that is not Proposed", rc != 0 and "not Proposed" in out)
rc, out = run(*OPEN)
expect("the same box opens once the fault is removed", rc == 0 and "now InProgress" in out)
expect("with no validator beside the tool, open says the register was not validated", "NOT CHECKED" in out)
expect("an open box holds no deployment unit yet (a unit may not carry unfinished work) and its plan names the one that will ship (Lineage 23)", "fw:Rel_AP_1 a backlog:DeploymentUnit" not in open(REG).read() and "plansDeploymentUnit fw:Rel_AP_1" in open(REG).read())
rc2, out2 = run(*OPEN)
expect("a box already opened is not opened again", rc2 != 0 and "already has records" in out2)
txt = open(REG).read()
expect("the story moved to InProgress with one state and one start", txt.count("backlog:hasState backlog:InProgress") >= 2 and "T_Start" in txt)
open(os.path.join(pk, ART), "w").write("evidence\n")
rc, out = run("close", "1", SP)
expect("close is refused when no checkpoint was recorded in the box", rc != 0 and "composed in one pass" in out)
rc, out = run("act", "1", "A", "kept by Ruling_Something and G162")
expect("an underscored identifier of any kind is refused too (Lineage 23, review)", run("act", "1", "A", "see DPlan_X_1")[0] != 0 and run("act", "1", "A", "see LS_InProgress")[0] != 0 and run("act", "1", "A", "see fw:Thing")[0] != 0)
expect("a note that names a modelled thing by identifier is refused (Lineage 23)", rc != 0 and "by identifier" in out)
time.sleep(1.1)
rc, out = run("act", "1", "A", "worked")
expect("a checkpoint is recorded with the clock", rc == 0 and "checkpoint 1" in out)
cur = open(REG).read()
open(REG, "w").write(cur.replace("fw:Plan_AP_1_A ", "fw:Plan_AP_1_Renamed "))
rc, out = run("close", "1", SP)
expect("close is refused when an identifier written at the opening was renamed by hand", rc != 0 and ("changed by hand" in out or "no story Renamed in the register" in out))   # v1.14.0: box tool 3.10.0 finds the box by its links, so a renamed plan identifier names no story: still refused, by that message
open(REG, "w").write(cur)
open(REG, "w").write(cur.replace("backlog:hasEffort 3.0 ;", "backlog:hasEffort 4.0 ;", 1))
rc, out = run("close", "1", SP)
expect("close is refused when a published statement was edited in place", rc != 0 and "gone or changed" in out)
open(REG, "w").write(cur)
os.utime(os.path.join(pk, ART), (1577836800, 1577836800))
rc, out = run("close", "1", SP)
expect("close is refused for an artifact older than the box", rc != 0 and "older than the box" in out)
os.utime(os.path.join(pk, ART), None)
_v = open(REG).read().replace('owl:versionInfo "1.1.0"', 'owl:versionInfo "1.2.0"'); open(REG, "w").write(_v)   # the version header moves with every release and is not an edit
# v1.1.0: a validator beside the tool (a stub that reports a planted violation, and a status that owes one)
open(os.path.join(pk, "03-tooling", "backlog_validate_v1_0_0.py"), "w").write("import sys\nt = open(sys.argv[1]).read()\nv = []\nif 'VIOLATE' in t: v.append('  [Violation] FocusV   it holds a planted violation')\nif 'hasLineageStatus backlog:LS_Achieved' in t: v.append('  [Violation] L_AdaptiveProof   claims achieved without a closure report')\nprint(chr(10).join(v)); print('VERDICT : ' + ('NON-CONFORMANT' if v else 'CONFORMANT')); sys.exit(1 if v else 0)\n")
rc, out = run("owes", "LS_Achieved")
expect("owes lists what a status would violate that the register does not violate now", rc == 0 and "claims achieved without a closure report" in out)
rc, out = run("owes", "LS_InProgress")
expect("owes names nothing for a status that adds no violation", rc == 0 and "owes nothing" in out)
before = open(REG).read()
bad_spec = json.loads(open(SP).read()); bad_spec["findings"] = [{"key": "F", "root_cause": "VIOLATE", "remedy": "rm"}]
json.dump(bad_spec, open(os.path.join(work, "spec_bad.json"), "w"))
rc, out = run("close", "1", os.path.join(work, "spec_bad.json"))
expect("close that would introduce a violation is refused, names it, and puts the register back as it was", rc != 0 and "FocusV" in out and open(REG).read() == before)
rc, out = run("close", "1", SP)
final = open(REG).read()
expect("the same box closes once the faults are removed", rc == 0 and "closed" in out)
expect("the story is Done with one state, the box Done, the deployment unit recorded",
       len(re.findall(r"fw:ST_AP_A a backlog:Story .*?backlog:hasState backlog:(\w+)", final, re.S)) == 1
       and re.search(r"fw:ST_AP_A a backlog:Story .*?backlog:hasState backlog:Done", final, re.S) is not None
       and re.search(r"fw:It_AP_1 a backlog:Iteration .*?backlog:hasState backlog:Done", final, re.S) is not None and "fw:Rel_AP_1 a backlog:DeploymentUnit" in final and final.count("fw:Rel_AP_1 a backlog:DeploymentUnit") == 1
       and re.search(r"fw:Rel_AP_1 a backlog:DeploymentUnit .*?backlog:hasState backlog:Done ; backlog:hasDeploymentDate .*?backlog:deploysItem fw:ST_AP_A", final, re.S) is not None and "plansDeploymentUnit fw:Rel_AP_1" in final)
import importlib.util
sp = importlib.util.spec_from_file_location("bs", os.path.join(HERE, TOOL)); bs = importlib.util.module_from_spec(sp); sp.loader.exec_module(bs)
expect("a violation naming lineages that differ only in a digit of their names is a different violation", bs.new_violations({("P", "L1: lineage (http://x#L_Lin4) has no goal")}, {("P", "L1: lineage (http://x#L_Lin3) has no goal")}) == [("P", "L1: lineage (http://x#L_Lin4) has no goal")])
expect("a violation whose message differs from before only in a number is not reported as new, and a different one is", bs.new_violations({("F", "C1: 6 items")}, {("F", "C1: 5 items")}) == [] and bs.new_violations({("F", "C1: 6 items"), ("F", "C2: other")}, {("F", "C1: 5 items")}) == [("F", "C2: other")])
a, b = bs.tick(), bs.tick()
expect("two records written back to back are at least one second apart", b > a)
a, b = "fw:L_Mine", "fw:L_Other"
KO = lambda lin: "fw:K a backlog:KickOff ; backlog:kicksOffLineage %s .\n" % lin
expect("a kick-off of another lineage does not count as the lineage's own (Lineage 25)", not bs.has_own_kickoff(KO(b), a))
expect("a kick-off of the lineage itself counts, in either spelling (Lineage 25)", bs.has_own_kickoff(KO(a), a) and bs.has_own_kickoff("fw:K a backlog:KickOff ; backlog:kicksOffLineage <http://example.org/backlog-framework-register#L_Mine> .\n", a))
expect("a lineage whose name is the start of another's is not mistaken for it (Lineage 25)", not bs.has_own_kickoff(KO("fw:L_MineToo"), a))

# v1.7.0: a time-box planned in advance (state Proposed, with its stories and its base plan) is opened in place
publish()   # box 1 is finished and published: the files it left are the baseline of box 2
_r = open(REG).read()
_r += """
fw:ST_AP_B a backlog:Story ; backlog:hasIdentifier "B" ; backlog:hasState backlog:Proposed ; backlog:hasEffort 2.0 ;
    backlog:memberOfContainer fw:Register ; backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:producedByStage fw:Out_B .
fw:ST_AP_B backlog:memberOfContainer fw:It_AP_2 .
fw:ST_AP_C a backlog:Story ; backlog:hasIdentifier "C" ; backlog:hasState backlog:Proposed ; backlog:hasEffort 1.0 ;
    backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:producedByStage fw:Out_B .
fw:AC_AP_C a backlog:AcceptanceCriterion ; backlog:hasGherkinText "Given a, When b, Then c." .
fw:ST_AP_C backlog:hasAcceptanceCriterion fw:AC_AP_C .
fw:AC_AP_B a backlog:AcceptanceCriterion ; backlog:hasGherkinText "Given a, When b, Then c." .
fw:ST_AP_B backlog:hasAcceptanceCriterion fw:AC_AP_B .
fw:It_AP_2 a backlog:Iteration ; backlog:hasIdentifier "AP-BOX-2" ; backlog:hasTitle "planned" ; backlog:hasSprintGoal "g" ; backlog:hasState backlog:Proposed ; backlog:hasCapacity 3.0 ; backlog:belongsToLineage fw:L_AdaptiveProof .
fw:PB_AP_2 a backlog:PlanBaseline ; backlog:baselineFor fw:It_AP_2 ; backlog:isCurrentBaseline true ; backlog:hasBaselineStart "2026-01-01T00:00:00Z"^^xsd:dateTime ; backlog:hasBaselineEnd "2026-01-01T04:00:00Z"^^xsd:dateTime .
"""
open(REG, "w").write(_r)
rc, out = run("open", "2", "t", "g", "C", "--capacity", "3")
expect("a planned box is not opened with a story that is not a member of it", rc != 0 and "not a member of the planned box" in out)
# v1.17.0 (CT-S23): a planned box opened in place with a disclosed path keeps the disclosure where the close reads it; then the same box is opened as before, without one
DISC = lambda txt: re.search(r"^fw:It_AP_2 a backlog:Iteration .*?Disclosed at the opening: [^:]*: ([^\"]+)\.\"@en", txt, re.M | re.S)   # the close's own pattern
_snap = open(REG).read(); _tool = open(os.path.join(pk, "03-tooling", TOOL)).read()
open(os.path.join(pk, "03-tooling", "other.py"), "w").write("x = 3\n")
rc, out = run("open", "2", "t", "g", "B", "--capacity", "3", "--allow", "03-tooling/other.py"); _d = DISC(open(REG).read())
expect("D1: a planned box opened in place with a path disclosed carries the disclosure in the form the close reads", rc == 0 and _d is not None and "03-tooling/other.py" in [x.strip() for x in _d.group(1).split(",")])
_old = "        if allow:   # v3.13.0 (CT-S23"
expect("D3: the line that writes the disclosure of a box opened in place is in the tool", _tool.count(_old) == 1)
open(REG, "w").write(_snap); open(os.path.join(pk, "03-tooling", TOOL), "w").write(_tool.replace(_old, "        if False:   # v3.13.0 (CT-S23"))
rc, out = run("open", "2", "t", "g", "B", "--capacity", "3", "--allow", "03-tooling/other.py", "--allow", "03-tooling/" + TOOL)   # the copy of the tool is itself a changed governed file
expect("D3: a copy of the tool that drops the disclosure again opens the box with none, so the case can fail", rc == 0 and DISC(open(REG).read()) is None)
open(os.path.join(pk, "03-tooling", TOOL), "w").write(_tool); open(REG, "w").write(_snap); open(os.path.join(pk, "03-tooling", "other.py"), "w").write("x = 1\n")
rc, out = run("open", "2", "t", "g", "B", "--capacity", "3")
expect("a planned box is opened when the membership of its story is a line appended after the story, as in the register", rc == 0)
expect("D2: the same planned box opened in place without a disclosure carries none, so the close judges every changed file", DISC(open(REG).read()) is None)
fin2 = open(REG).read()
expect("a planned box is opened in place: it moves to In progress with its start", rc == 0 and "planned in advance" in out and re.search(r"fw:It_AP_2 a backlog:Iteration ;.*?backlog:hasState backlog:InProgress ; backlog:iterationStart \"", fin2, re.S) is not None)
expect("no second record of the planned box and no second base plan is written", fin2.count("fw:It_AP_2 a backlog:Iteration") == 1 and fin2.count("fw:PB_AP_2 a backlog:PlanBaseline") == 1 and "backlog:hasState backlog:Proposed ; backlog:hasCapacity 3.0 ; backlog:belongsToLineage fw:L_AdaptiveProof" not in fin2.split("fw:PB_AP_2")[0].split("fw:It_AP_2 a")[1].split("\n")[0])
expect("its story is planned into it and now InProgress", "backlog:plannedInto fw:It_AP_2" in fin2 and re.search(r"fw:ST_AP_B a backlog:Story .*?backlog:hasState backlog:InProgress", fin2, re.S) is not None)
rc, out = run("open", "2", "t", "g", "B", "--capacity", "3")
expect("a box already open is still refused after a planned one was opened", rc != 0 and "already has records" in out)
open(REG, "a").write("""
fw:It_AP_3 a backlog:Iteration ; backlog:hasIdentifier "AP-BOX-3" ; backlog:hasTitle "started" ; backlog:hasState backlog:Proposed ; backlog:iterationStart "2026-01-01T00:00:00Z"^^xsd:dateTime ; backlog:hasCapacity 3.0 ; backlog:belongsToLineage fw:L_AdaptiveProof .
fw:It_AP_4 a backlog:Iteration ; backlog:hasIdentifier "AP-BOX-4" ; backlog:hasTitle "other" ; backlog:hasState backlog:Proposed ; backlog:hasCapacity 3.0 ; backlog:belongsToLineage fw:L_Other .
fw:It_AP_5 a backlog:Iteration ; backlog:hasIdentifier "AP-BOX-5" ; backlog:hasTitle "odd" ; backlog:hasCapacity 3.0 ; backlog:hasState backlog:Proposed ; backlog:belongsToLineage fw:L_AdaptiveProof .
fw:ST_AP_D a backlog:Story ; backlog:hasIdentifier "D" ; backlog:hasState backlog:Proposed ; backlog:hasEffort 1.0 ;
    backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:producedByStage fw:Out_B .
fw:ST_AP_D backlog:memberOfContainer fw:It_AP_5 .
fw:ST_AP_D backlog:hasAcceptanceCriterion fw:AC_AP_D .
fw:AC_AP_D a backlog:AcceptanceCriterion ; backlog:hasGherkinText "Given a, When b, Then c." .
fw:It_AP_6 a backlog:Iteration ; backlog:hasIdentifier "AP-BOX-6" ; backlog:hasTitle "unreadable" ; backlog:hasState backlog:Proposed ; backlog:belongsToLineage fw:L_AdaptiveProof .
""")
rc, out = run("open", "3", "t", "g", "C", "--capacity", "3")
expect("a planned box that already has a start is refused", rc != 0 and "already has records" in out)
rc, out = run("open", "4", "t", "g", "C", "--capacity", "3")
expect("a box planned in another lineage is refused", rc != 0 and "another lineage" in out)
rc, out = run("open", "5", "t", "g", "D", "--capacity", "3")
expect("a planned box opens in place however its own predicates are ordered -- capacity written before state, as a graph serializer would (C5) -- no longer refused as 'odd'", rc == 0 and "planned in advance" in out)
rc, out = run("open", "6", "t", "g", "C", "--capacity", "3")
expect("a planned box with no capacity recorded at all is still refused, not guessed at", rc != 0 and "cannot open in place" in out)

# v1.9.0: typed tasks and all violations
publish()
_r = open(REG).read() + """
fw:AC_AP_D a backlog:AcceptanceCriterion ; backlog:hasGherkinText "Given a, When b, Then c." .
fw:ST_AP_D backlog:hasAcceptanceCriterion fw:AC_AP_D .
fw:ST_AP_E a backlog:Story ; backlog:hasIdentifier "E" ; backlog:hasState backlog:Proposed ; backlog:hasEffort 2.0 ;
    backlog:memberOfContainer fw:Register ; backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:producedByStage fw:Out_B .
fw:ST_AP_E backlog:memberOfContainer fw:It_AP_7 .
fw:AC_AP_E a backlog:AcceptanceCriterion ; backlog:hasGherkinText "Given a, When b, Then c." .
fw:ST_AP_E backlog:hasAcceptanceCriterion fw:AC_AP_E .
fw:It_AP_7 a backlog:Iteration ; backlog:hasIdentifier "AP-BOX-7" ; backlog:hasTitle "typed" ; backlog:hasSprintGoal "g" ; backlog:hasState backlog:Proposed ; backlog:hasCapacity 3.0 ; backlog:belongsToLineage fw:L_AdaptiveProof .
fw:PB_AP_7 a backlog:PlanBaseline ; backlog:baselineFor fw:It_AP_7 ; backlog:isCurrentBaseline true ; backlog:hasBaselineStart "2026-01-02T00:00:00Z"^^xsd:dateTime ; backlog:hasBaselineEnd "2026-01-02T04:00:00Z"^^xsd:dateTime .
"""
open(REG, "w").write(_r)
open(os.path.join(pk, "03-tooling", "backlog_validate_v1_0_0.py"), "w").write('import sys, os, tempfile\nHERE = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.join(HERE, "..")\nimport rdflib\nfrom rdflib import Graph\nB = rdflib.Namespace("http://example.org/backlog#"); SH = rdflib.Namespace("http://www.w3.org/ns/shacl#")\nTBOX = (__import__("glob").glob(os.path.join(PKG, "01-ontologies", "backlog_tbox_v*.ttl")) or [os.path.join(PKG, "01-ontologies", "backlog_tbox_none.ttl")])[0]; SHAPES = (__import__("glob").glob(os.path.join(PKG, "02-shacl-safeguards", "backlog_shacl_v*.ttl")) or [os.path.join(PKG, "02-shacl-safeguards", "backlog_shacl_none.ttl")])[0]\ndef load(paths):\n    g = Graph()\n    for q in paths: g.parse(q, format="turtle")\n    return g\ndef reference_abox(files): return files[0]\ndef _latest_overlay():\n    g = Graph(); g.parse(SHAPES, format="turtle")\n    for n in ("GroomingToExecutionShape", "DesignTaskProducesShape", "UndeclaredContainerDependencyAdvisoryShape"):\n        g.set((B[n], SH.severity, SH.Violation))\n    fd, q = tempfile.mkstemp(suffix=".promoted.ttl"); os.close(fd); g.serialize(q, format="turtle"); return q\ndef lineage_rule_set_adopters(files):\n    g = load(files); return {x for x in g.subjects(B.adoptsRuleSet, B.RS_SeverityAudit_20260909) if (x, rdflib.RDF.type, B.Lineage) in g}\ndef promoted_overlay(files):\n    g = load(files)\n    for x in g.subjects(B.adoptsRuleSet, B.RS_SeverityAudit_20260909):\n        if (x, rdflib.RDF.type, B.Lineage) not in g: return _latest_overlay()\n    return None\ndef _lineage_scope(g, lins):\n    n = set(lins)\n    for l in lins: n.update(g.subjects(B.belongsToLineage, l))\n    return n\nif __name__ == "__main__":\n    t = open(sys.argv[1]).read()\n    v = []\n    if \'MANYV\' in t:\n        for i in range(7): v.append(\'  [Violation] F%d   C%d: planted violation %d\' % (i, i % 2, i))\n    if \'LONGV\' in t:\n        v.append(\'  [Violation] FocL   X9: \' + \'x\' * 150 + \' tail one\'); v.append(\'  [Violation] FocL   X9: \' + \'x\' * 150 + \' tail two\')\n    print(chr(10).join(v)); print(\'VERDICT : \' + (\'NON-CONFORMANT\' if v else \'CONFORMANT\')); sys.exit(1 if v else 0)\n')
publish()
rc, out = run("open", "7", "t", "g", "E:design+nonsense", "--capacity", "3")
import importlib.util as _iu
_tsp = _iu.spec_from_file_location("tool_mod0", os.path.join(HERE, TOOL)); _tm = _iu.module_from_spec(_tsp); _tsp.loader.exec_module(_tm)
expect("an effort written as a typed number is read, a bare decimal too, and anything else is refused with a message", _tm.num_of('"5"^^xsd:decimal', "x") == 5.0 and _tm.num_of("5.0", "x") == 5.0 and _tm.num_of('"2.5"^^xsd:float', "x") == 2.5)
try:
    _tm.num_of("five", "hasEffort of story X"); _nr = False
except SystemExit as _e:
    _nr = "REFUSED" in str(_e)
expect("an effort that is no number is refused with a message, not a traceback", _nr)
expect("a task kind that is not one of design, build, verification is refused", rc != 0 and "not a task kind" in out)
os.makedirs(os.path.join(pk, "02-shacl-safeguards"), exist_ok=True)
import glob as _g
def _newest(folder, stem):
    return sorted(_g.glob(os.path.join(HERE, "..", folder, stem + "_v*.ttl")), key=lambda f: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)", f)[0]])[-1]
for _f, _st in (("02-shacl-safeguards", "backlog_shacl"), ("01-ontologies", "backlog_tbox")):
    shutil.copy(_newest(_f, _st), os.path.join(pk, _f, os.path.basename(_newest(_f, _st))))
publish()
open(REG, "a").write("\n" + "".join("backlog:%s a owl:NamedIndividual , backlog:ModelKind .\n" % k for k in ("Kind_ClassDiagram", "Kind_ComponentDiagram", "Kind_SequenceDiagram", "Kind_UseCaseDiagram")) + "".join("backlog:%s a owl:NamedIndividual , backlog:ModelLevel .\n" % k for k in ("Level_Design", "Level_Analysis")) + "backlog:Concern_Architecture a owl:NamedIndividual ; backlog:coversTaskType backlog:Task_ArchitectureDefinition .\n")   # the controlled individuals the framework's own A-box declares, which the shapes' class checks read
_pre7 = open(REG).read()
_CO = "\nfw:L_AdaptiveProof backlog:adoptsObligationSet fw:OS_T .\nfw:ObK a backlog:StageObligation ; backlog:obligationOfConcern backlog:Concern_Architecture ; backlog:owesClass backlog:ModelArtifact ; backlog:owesKind backlog:Kind_ComponentDiagram ; backlog:owesLevel backlog:Level_Design ;%s backlog:obligationSeverity backlog:Oblig_Required ; backlog:inObligationSet fw:OS_T .\n"
open(REG, "w").write(_pre7 + _CO % "")
rc, out = run("open", "7", "t", "g", "E:architecture+build", "--capacity", "3")
expect("a story with an architecture task is not opened where a Required architecture-concern obligation owes a model the lineage lacks, and the reason is named", rc != 0 and "ConcernObligationShape" in out)
open(REG, "w").write(_pre7 + _CO % " backlog:owesDepth backlog:Depth_Brief ;" + "fw:MA_C a backlog:ModelArtifact ; backlog:hasModelKind backlog:Kind_ComponentDiagram ; backlog:hasModelLevel backlog:Level_Design ; backlog:belongsToLineage fw:L_AdaptiveProof .\n")
rc, out = run("open", "7", "t", "g", "E:architecture+build", "--capacity", "3")
expect("the concern obligation is met by the lineage's own model of its kind and level whatever its depth", rc == 0 and "now InProgress" in out)
open(REG, "w").write(_pre7)
rc, out = run("open", "7", "t", "g", "E:architecture+design+build+verification", "--capacity", "3")
t7 = open(REG).read()
expect("a story opened with three task kinds is opened", rc == 0 and "now InProgress" in out)
expect("the story holds a design, a build and a verification task of the three types", all(re.search(r"fw:T_AP_E_%s a backlog:ExecutionTask .*?backlog:hasTaskType backlog:%s " % (n, ty), t7, re.S) for n, ty in (("Architecture", "Task_ArchitectureDefinition"), ("Design", "Task_DesignDefinition"), ("Build", "Task_Implementation"), ("Verification", "Task_Verification"))))
open(REG, "w").write(_pre7)
rc, out = run("open", "7", "t", "g", "E:analysis+requirements+architecture+design+build+integration+verification+validation+correction", "--capacity", "3")
_t9 = open(REG).read()
expect("a story opened with all nine task kinds holds a task of each type, as the rulings let one story carry every kind of its work", rc == 0 and all(re.search(r"fw:T_AP_E_%s a backlog:ExecutionTask .*?backlog:hasTaskType backlog:%s " % (n, ty), _t9, re.S) for n, ty in (("Analysis", "Task_SystemAnalysis"), ("Requirements", "Task_RequirementsDefinition"), ("Architecture", "Task_ArchitectureDefinition"), ("Design", "Task_DesignDefinition"), ("Build", "Task_Implementation"), ("Integration", "Task_Integration"), ("Verification", "Task_Verification"), ("Validation", "Task_Validation"), ("Correction", "Task_MaintenanceTask"))))
open(REG, "w").write(_pre7)
rc, out = run("open", "7", "t", "g", "E:architecture+design+build+verification", "--capacity", "3")
t7 = open(REG).read()
_sa = re.search(r"fw:ST_AP_E backlog:decomposesInto [^\n]*backlog:startedAt (\"[^\"]+\"\^\^xsd:dateTime)", t7); _ev = re.search(r"fw:Ev7_ST_AP_E_T_Start a [^\n]*backlog:transitionedAt (\"[^\"]+\"\^\^xsd:dateTime)", t7)
expect("the story's start and its first move into In progress are the same instant, as the validator's rule G113 requires", _sa is not None and _ev is not None and _sa.group(1) == _ev.group(1))
expect("each task has its own readiness check, its own transitions and the story decomposes into all three", all(("fw:Chk_AP_7_T_E%s a backlog:ReadinessCheck" % sfx) in t7 for sfx in ("_Architecture", "_Design", "", "_Verification")) and all(("fw:Ev7_T_AP_E_%s_T_Start a" % n) in t7 for n in ("Architecture", "Design", "Build", "Verification")) and "backlog:decomposesInto fw:T_AP_E_Architecture , fw:T_AP_E_Design , fw:T_AP_E_Build , fw:T_AP_E_Verification" in t7 and "backlog:producesTask fw:T_AP_E_Architecture , fw:T_AP_E_Design , fw:T_AP_E_Build , fw:T_AP_E_Verification" in t7)
open(os.path.join(pk, "03-tooling", "typed_build.txt"), "w").write("b\n")
open(os.path.join(pk, "03-tooling", "typed_design.txt"), "w").write("d\n")
open(os.path.join(pk, "03-tooling", "typed_arch.txt"), "w").write("a\n")
open(os.path.join(pk, "03-tooling", "typed_verify.txt"), "w").write("v\n")
time.sleep(1.1)
rc, out = run("act", "7", "E", "worked")
spec7 = {"stories": {"E": {"artifact": "03-tooling/typed_build.txt", "method": "m", "tool": "t", "harness": "h", "demo": "d", "result": "r",
                          "tasks": {"architecture": {"artifact": "03-tooling/typed_arch.txt", "tool": "t", "method": "m", "model_kind": "Kind_ClassDiagram", "model_level": "Level_Design"}, "design": {"artifact": "03-tooling/typed_design.txt", "tool": "t", "method": "m"}}}}, "run_result": "ok", "release_title": "rel7", "findings": [{"key": "F7", "root_cause": "rc", "remedy": "rm"}], "observations": []}
json.dump(spec7, open(os.path.join(work, "spec7.json"), "w"))
_cur9 = open(REG).read()
open(REG, "w").write(_t9)
rc, out = run("close", "7", os.path.join(work, "spec7.json"))
expect("a story opened with nine task kinds is not refused at its close as a plan changed by hand, and the close does not stop in a traceback (box 45 found the tool knew four kinds there)", "taken out of the plan" not in out and "Traceback" not in out and rc != 0)
open(REG, "w").write(_cur9)
rc, out = run("close", "7", os.path.join(work, "spec7.json"))
expect("close is refused when a task of the story has no evidence given", rc != 0 and "verification task of story E" in out)
spec7["stories"]["E"]["tasks"]["verification"] = {"artifact": "03-tooling/typed_verify.txt", "tool": "t", "method": "m"}
json.dump(spec7, open(os.path.join(work, "spec7.json"), "w"))
cur7 = open(REG).read()
open(REG, "w").write(cur7.replace("fw:T_AP_E_Verification a backlog:ExecutionTask", "fw:T_AP_E_Gone a backlog:ExecutionTask", 1))
rc, out = run("close", "7", os.path.join(work, "spec7.json"))
expect("close is refused when a task written at the opening was renamed by hand", rc != 0 and "changed by hand" in out)
open(REG, "w").write(cur7)
cur7a = open(REG).read()
spec7n = json.loads(json.dumps(spec7)); spec7n["stories"]["E"]["tasks"]["architecture"].pop("model_kind"); spec7n["stories"]["E"]["tasks"]["architecture"].pop("model_level"); json.dump(spec7n, open(os.path.join(work, "spec7n.json"), "w"))
open(REG, "w").write(cur7a + "\nfw:L_AdaptiveProof backlog:adoptsRuleSet backlog:RS_SeverityAudit_20260909 .\n")
rc, out = run("close", "7", os.path.join(work, "spec7n.json"))
expect("a lineage that adopted the severity audit has a close refused when a design or architecture task gives no model, the promoted shape named", rc != 0 and "DesignTaskProducesShape" in out)
def OB(i, subj, cls, kind=None, level=None, depth=None, sev="Required", st="OS_T"):
    return "fw:%s a backlog:StageObligation ; %s ; backlog:owesClass backlog:%s ;%s%s%s backlog:obligationSeverity backlog:Oblig_%s ; backlog:inObligationSet fw:%s .\n" % (i, subj, cls, " backlog:owesKind backlog:%s ;" % kind if kind else "", " backlog:owesLevel backlog:%s ;" % level if level else "", " backlog:owesDepth backlog:%s ;" % depth if depth else "", sev, st)
ADOPT = "\nfw:L_AdaptiveProof backlog:adoptsObligationSet fw:OS_T .\n"
DES, ARC, VER, BLD = "backlog:obligationOfTaskType backlog:Task_DesignDefinition", "backlog:obligationOfTaskType backlog:Task_ArchitectureDefinition", "backlog:obligationOfTaskType backlog:Task_Verification", "backlog:obligationOfTaskType backlog:Task_Implementation"
def closes(extra, sf="spec7.json"):
    open(REG, "w").write(cur7a + extra)
    rc_, out_ = run("close", "7", os.path.join(work, sf))
    open(REG, "w").write(cur7a)
    return rc_, out_
SHAPEMSG = "the shapes that read what this step writes find"
spec7d = json.loads(json.dumps(spec7)); spec7d["stories"]["E"]["tasks"]["architecture"].pop("model_kind"); spec7d["stories"]["E"]["tasks"]["architecture"].pop("model_level"); spec7d["stories"]["E"]["tasks"]["design"]["model_kind"] = "Kind_ClassDiagram"; spec7d["stories"]["E"]["tasks"]["design"]["model_level"] = "Level_Design"; json.dump(spec7d, open(os.path.join(work, "spec7d.json"), "w"))
spec7d = json.loads(json.dumps(spec7)); spec7d["stories"]["E"]["tasks"]["architecture"].pop("model_kind"); spec7d["stories"]["E"]["tasks"]["architecture"].pop("model_level"); spec7d["stories"]["E"]["tasks"]["design"]["model_kind"] = "Kind_ClassDiagram"; spec7d["stories"]["E"]["tasks"]["design"]["model_level"] = "Level_Design"; json.dump(spec7d, open(os.path.join(work, "spec7d.json"), "w"))
rc, out = closes(ADOPT + OB("Ob1", ARC, "ModelArtifact", "Kind_UseCaseDiagram", "Level_Analysis"))
expect("an adopted obligation of kind and level that the close does not give is refused by the obligation shapes themselves", rc != 0 and SHAPEMSG in out and "TaskTypeObligationLevelShape" in out)
rc, out = closes(ADOPT + OB("Ob1", DES, "ModelArtifact", "Kind_ClassDiagram", "Level_Design") + OB("Ob2", DES, "ModelArtifact", "Kind_SequenceDiagram", "Level_Design"), "spec7d.json")
expect("two Required obligations of one task type: giving one kind leaves the design task refused", rc != 0 and "TaskTypeObligationShape" in out)
rc, out = closes(ADOPT + OB("Ob1", DES, "ModelArtifact", "Kind_ClassDiagram", "Level_Design") + OB("Ob2", DES, "ModelArtifact", "Kind_SequenceDiagram", "Level_Design") + "fw:MA_Prior a backlog:ModelArtifact ; backlog:hasModelKind backlog:Kind_SequenceDiagram ; backlog:hasModelLevel backlog:Level_Design ; backlog:belongsToLineage fw:L_AdaptiveProof .\n", "spec7d.json")
expect("the lineage's own earlier model covers the other obligation, so the close is not refused by the obligation shapes", SHAPEMSG not in out)
rc, out = closes(ADOPT + OB("Ob1", DES, "ModelArtifact", "Kind_ClassDiagram", "Level_Design") + OB("Ob2", DES, "ModelArtifact", "Kind_SequenceDiagram", "Level_Design") + "fw:MA_Prior a backlog:ModelArtifact ; backlog:hasModelKind backlog:Kind_SequenceDiagram ; backlog:hasModelLevel backlog:Level_Design ; backlog:belongsToLineage fw:L_Other .\n", "spec7d.json")
expect("an earlier model of ANOTHER lineage does not cover the obligation", rc != 0 and "TaskTypeObligationShape" in out)
rc, out = closes(ADOPT + OB("Ob1", DES, "ModelArtifact", "Kind_ClassDiagram", "Level_Design", sev="Advisory"), "spec7.json")
expect("an Advisory obligation is not demanded", SHAPEMSG not in out)
rc, out = closes(ADOPT + "fw:L_AdaptiveProof backlog:adoptsObligationSet fw:OS_U .\n" + OB("Ob1", DES, "ModelArtifact", "Kind_ClassDiagram", "Level_Design", st="OS_U") + OB("Ob2", DES, "ModelArtifact", "Kind_SequenceDiagram", "Level_Design", st="OS_U"), "spec7d.json")
expect("every adopted set is read, not the first", rc != 0 and "TaskTypeObligationShape" in out)
rc, out = closes(ADOPT + OB("Ob1", BLD, "Evidence"))
expect("an owed Evidence is covered since the close types the evidence record with the class the obligation names (box 50; before 3.3.0 the shapes, which match the class exactly, refused it)", "TaskTypeObligationShape" not in out)
rc, out = closes(ADOPT + OB("Ob1", DES, "ModelArtifact", "Kind_ClassDiagram", "Level_Design", "Depth_Brief"), "spec7d.json")
expect("an owed depth on a model the tool writes without one is refused", rc != 0 and "TaskTypeObligationLevelShape" in out)
rc, out = closes(ADOPT + OB("Ob1", VER, "TestEvidence", level="Level_Design"))
expect("an owed level on the TestEvidence the tool writes without one is refused", rc != 0 and "TaskTypeObligationLevelShape" in out)
spec7m = json.loads(json.dumps(spec7)); spec7m["stories"]["E"]["tasks"]["architecture"].pop("model_level"); json.dump(spec7m, open(os.path.join(work, "spec7m.json"), "w"))
rc, out = closes(ADOPT + OB("Ob1", ARC, "ModelArtifact", "Kind_ClassDiagram", "Level_Design"), "spec7m.json")
expect("a model written without its level where the adopted set names levels is refused as ModelLevelStatedShape reads it", rc != 0 and "ModelLevelStatedShape" in out)
rc, out = closes(ADOPT + OB("Ob1", ARC, "ModelArtifact", "Kind_ClassDiagram", "Level_Design") + OB("Ob2", ARC, "ModelArtifact", "Kind_ComponentDiagram", "Level_Design", sev="Advisory"))
expect("the architecture model the close gives meets the obligation of the architecture task type", SHAPEMSG not in out)

import importlib.util
_sp = importlib.util.spec_from_file_location("tool_mod", os.path.join(pk, "03-tooling", TOOL)); tool = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(tool)
def fv(txt): return {(f, m.split(":")[0]) for f, m in (tool.shape_violations(txt) or set())}
_t8 = t7.replace("backlog:hasTaskType backlog:Task_ArchitectureDefinition", "backlog:hasTaskType backlog:Task_Implementation")
_AUD = "\nfw:L_AdaptiveProof backlog:adoptsRuleSet backlog:RS_SeverityAudit_20260909 .\n"
expect("the guard's shape run finds a task without a type (TaskTypeShape)", any(x[1] == "TaskTypeShape" for x in fv(re.sub(r"backlog:hasTaskType backlog:Task_Implementation ;?", "", t7, count=1))))
expect("the guard's shape run finds a story that left Proposed with no concern claim (GroomingShape)", ("ST_AP_E", "GroomingShape") in fv(t7.replace("backlog:hasApplicableConcern backlog:Concern_Architecture", "backlog:foo backlog:bar")) and ("ST_AP_E", "GroomingShape") not in fv(t7))
expect("the guard's shape run finds a model with no kind (ModelArtifactShape)", ("ST_AP_E", "GroomingShape") in fv(t7.replace("backlog:hasApplicableConcern backlog:Concern_Architecture", "backlog:foo backlog:bar")))
expect("the guard's shape run finds an obligation bound to nothing (StageObligationShape)", any(x[1] == "StageObligationShape" for x in fv(t7 + "\nfw:ObX a backlog:StageObligation .\n")))
expect("a shape the severity audit promotes is a Violation only for a lineage that adopted it (GroomingToExecutionShape: a concern with no task it covers)", not any(x[1] == "GroomingToExecutionShape" for x in fv(_t8)) and ("ST_AP_E", "GroomingToExecutionShape") in fv(_t8 + _AUD))
_REGAUD = "\nfw:Reg backlog:adoptsRuleSet backlog:RS_SeverityAudit_20260909 .\n"
expect("a register-level adoption of the severity audit grades the promoted shapes for every record, not only an adopting lineage's", ("ST_AP_E", "GroomingToExecutionShape") in fv(_t8 + _REGAUD) and ("ST_AP_E", "GroomingToExecutionShape") not in fv(_t8))
_DEP = "\nfw:It_AP_9 a backlog:Iteration .\nfw:ST_AP_D a backlog:Story ; backlog:hasState backlog:Proposed ; backlog:memberOfContainer fw:It_AP_9 .\nfw:ST_AP_E backlog:dependsOn fw:ST_AP_D .\n"
expect("a promoted shape that reads what a rule derives fires: a member depending on unfinished work in another container with no container dependency declared", ("It_AP_7", "UndeclaredContainerDependencyAdvisoryShape") in fv(t7 + _DEP + _AUD) and not any(x[1] == "UndeclaredContainerDependencyAdvisoryShape" for x in fv(t7 + _DEP)))
_vsave = tool.validator
tool.validator = lambda: None
expect("with no validator the shape check still runs from the shapes and T-box beside the tool", any(x[1] == "ModelArtifactShape" for x in fv(t7 + "\nfw:MA_X a backlog:ModelArtifact .\n")))
tool.validator = _vsave
spec7l = json.loads(json.dumps(spec7d)); spec7l["stories"]["E"]["tasks"]["design"]["model_level"] = "Level_Foo"; json.dump(spec7l, open(os.path.join(work, "spec7l.json"), "w"))
open(REG, "w").write(cur7a)
rc, out = run("close", "7", os.path.join(work, "spec7l.json"))
expect("a model level the framework does not declare is refused", rc != 0 and "Level_Foo is not a model level the framework declares" in out)
open(REG, "w").write(cur7a)
open(os.path.join(pk, "03-tooling", "typed_build.txt"), "w").write("")
rc, out = run("close", "7", os.path.join(work, "spec7.json"))
expect("close is refused for a story whose own evidence artifact is empty", rc != 0 and "does not exist or is empty" in out)
open(os.path.join(pk, "03-tooling", "typed_build.txt"), "w").write("b\n")
spec7["stories"]["E"]["tasks"]["architecture"]["model_kind"] = "Kind_Nonsense"
json.dump(spec7, open(os.path.join(work, "spec7x.json"), "w"))
rc, out = run("close", "7", os.path.join(work, "spec7x.json"))
expect("a model kind the framework does not declare is refused", rc != 0 and "not a model kind" in out)
open(os.path.join(pk, "03-tooling", "typed_design.txt"), "w").write("")
rc, out = run("close", "7", os.path.join(work, "spec7.json"))
expect("close is refused for a typed task whose evidence artifact is empty", rc != 0 and "does not exist or is empty" in out)
open(os.path.join(pk, "03-tooling", "typed_design.txt"), "w").write("d\n")
cur7b = open(REG).read()
open(REG, "w").write(cur7b.replace("backlog:producesTask fw:T_AP_E_Architecture , fw:T_AP_E_Design , fw:T_AP_E_Build , fw:T_AP_E_Verification", "backlog:producesTask fw:T_AP_E_Architecture , fw:T_AP_E_Design , fw:T_AP_E_Build", 1))
rc, out = run("close", "7", os.path.join(work, "spec7.json"))
expect("close is refused when a task was taken out of the planning event by hand while its own record stays", rc != 0 and "taken out of the plan by hand" in out)
open(REG, "w").write(cur7b)
rc, out = run("close", "7", os.path.join(work, "spec7.json"))
c7 = open(REG).read()
expect("the box closes with the evidence of every task given", rc == 0 and "closed" in out)
expect("all three tasks are Done, each with its own evidence, and the story is Done", all(re.search(r"fw:T_AP_E_%s a backlog:ExecutionTask .*?backlog:hasState backlog:Done .*?backlog:hasEvidence fw:%s " % (n, ev), c7, re.S) for n, ev in (("Design", "Ev_AP_E_Design"), ("Build", "Ev_AP_E"), ("Verification", "Ev_AP_E_Verification"))) and re.search(r"fw:ST_AP_E a backlog:Story .*?backlog:hasState backlog:Done", c7, re.S) is not None and "fw:Ev7_T_AP_E_Design_T_Complete a" in c7 and "fw:Ev7_T_AP_E_Verification_T_Complete a" in c7)
expect("the architecture task that produced a model records it, its kind, its level and what it describes, and the task names it; a design task that gave no kind records no model", "fw:Model_AP_E_Architecture a backlog:ModelArtifact ; backlog:hasModelKind backlog:Kind_ClassDiagram ; backlog:hasModelLevel backlog:Level_Design ; backlog:describesItem fw:ST_AP_E" in c7 and "fw:T_AP_E_Architecture backlog:producesModelArtifact fw:Model_AP_E_Architecture" in c7 and "Model_AP_E_Design" not in c7)
expect("a story carries the architecture concern only when it plans an architecture task", "fw:ST_AP_E backlog:decomposesInto" in c7 and re.search(r"fw:ST_AP_E backlog:decomposesInto [^\n]*hasApplicableConcern backlog:Concern_Architecture", c7) is not None and re.search(r"fw:ST_AP_B backlog:decomposesInto [^\n]*hasApplicableConcern", c7) is None)
expect("the build task's readiness check keeps the label every earlier box wrote", 'rdfs:label "Readiness of the task of story B"@en' in c7)
expect("a bare KEY still records the one build task with the names every earlier box wrote", "fw:T_AP_B_Build a backlog:ExecutionTask" in c7 and "fw:T_AP_B_Design" not in c7 and "fw:Chk_AP_2_T_B a backlog:ReadinessCheck" in c7)
publish()
_r = open(REG).read() + """
fw:ST_AP_F a backlog:Story ; backlog:hasIdentifier "F" ; backlog:hasState backlog:Proposed ; backlog:hasEffort 2.0 ;
    backlog:memberOfContainer fw:Register ; backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:producedByStage fw:Out_B .
fw:ST_AP_F backlog:memberOfContainer fw:It_AP_8 .
fw:AC_AP_F a backlog:AcceptanceCriterion ; backlog:hasGherkinText "Given a, When b, Then c." .
fw:ST_AP_F backlog:hasAcceptanceCriterion fw:AC_AP_F .
fw:It_AP_8 a backlog:Iteration ; backlog:hasIdentifier "AP-BOX-8" ; backlog:hasTitle "many" ; backlog:hasSprintGoal "g" ; backlog:hasState backlog:Proposed ; backlog:hasCapacity 3.0 ; backlog:belongsToLineage fw:L_AdaptiveProof .
fw:PB_AP_8 a backlog:PlanBaseline ; backlog:baselineFor fw:It_AP_8 ; backlog:isCurrentBaseline true ; backlog:hasBaselineStart "2026-01-03T00:00:00Z"^^xsd:dateTime ; backlog:hasBaselineEnd "2026-01-03T04:00:00Z"^^xsd:dateTime .
"""
open(REG, "w").write(_r)
rc, out = run("open", "8", "t", "g", "F", "--capacity", "3")
open(os.path.join(pk, "03-tooling", "many.txt"), "w").write("m\n")
time.sleep(1.1)
run("act", "8", "F", "worked")
many = {"stories": {"F": {"artifact": "03-tooling/many.txt", "method": "m", "tool": "t", "harness": "h", "demo": "d", "result": "r"}}, "run_result": "ok", "release_title": "rel8", "findings": [{"key": "G", "root_cause": "MANYV", "remedy": "rm"}], "observations": []}
json.dump(many, open(os.path.join(work, "many.json"), "w"))
before8 = open(REG).read()
rc, out = run("close", "8", os.path.join(work, "many.json"))
expect("a refused step names every one of the 7 violations it found, not the first few", rc != 0 and all(("F%d:" % i) in out for i in range(7)) and "7 violation(s)" in out)
expect("the violations are grouped by the check that raised them", "C0  (4)" in out and "C1  (3)" in out)
many["findings"] = [{"key": "G", "root_cause": "LONGV", "remedy": "rm"}]
json.dump(many, open(os.path.join(work, "many2.json"), "w"))
rc, out = run("close", "8", os.path.join(work, "many2.json"))
expect("two violations on one focus that differ only after 110 characters are both kept, in full", rc != 0 and "tail one" in out and "tail two" in out and "2 violation(s)" in out)
expect("a refused step puts the register back as it was", open(REG).read() == before8)
# v1.12.0 (box 58): the register already holds the grooming, the Definition of Done and the concerns; the tool honours them and decides readiness from the register
publish()
_g = open(REG).read() + """
fw:DoD_Own a backlog:DefinitionOfDone ; rdfs:label "Own"@en .
fw:ST_AP_G a backlog:Story ; backlog:hasIdentifier "G" ; backlog:hasState backlog:Proposed ; backlog:hasEffort 1.0 ; backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:producedByStage fw:Out_B ;
    backlog:hasAcceptanceCriterion fw:AC_AP_G ; backlog:appliesDefinitionOfDone fw:DoD_Own ; backlog:hasNoApplicableConcern "stated by the story" .
fw:AC_AP_G a backlog:AcceptanceCriterion ; backlog:hasGherkinText "Given a, When b, Then c." .
fw:Ref_G_own a backlog:RefinementEvent ; backlog:refines fw:ST_AP_G ; backlog:groomsForIteration fw:It_AP_10 .
fw:ST_AP_H a backlog:Story ; backlog:hasIdentifier "H" ; backlog:hasState backlog:Proposed ; backlog:hasEffort 1.0 ; backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:producedByStage fw:Out_B ; backlog:hasAcceptanceCriterion fw:AC_AP_H .
fw:AC_AP_H a backlog:AcceptanceCriterion ; backlog:hasGherkinText "Given a, When b, Then c." .
fw:ST_AP_I a backlog:Story ; backlog:hasIdentifier "I" ; backlog:hasState backlog:Proposed ; backlog:hasEffort 1.0 ; backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:producedByStage fw:Out_B ;
    backlog:hasAcceptanceCriterion fw:AC_AP_H ; backlog:hasNoApplicableConcern "none" .
fw:ST_AP_J a backlog:Story ; backlog:hasIdentifier "J" ; backlog:hasState backlog:Proposed ; backlog:hasEffort 1.0 ; backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:producedByStage fw:Out_B ;
    backlog:hasAcceptanceCriterion fw:AC_AP_H ; backlog:dependsOn fw:ST_AP_Q .
fw:ST_AP_Q a backlog:Story ; backlog:hasIdentifier "Q" ; backlog:hasState backlog:InProgress ; backlog:belongsToLineage fw:L_AdaptiveProof .
fw:ST_AP_K a backlog:Story ; backlog:hasIdentifier "K" ; backlog:hasState backlog:Proposed ; backlog:hasEffort 1.0 ; backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:producedByStage fw:Out_B ;
    backlog:hasAcceptanceCriterion fw:AC_AP_H .
fw:Imp_K a backlog:Impediment ; backlog:impedes fw:ST_AP_K .
fw:ST_AP_L a backlog:Story ; backlog:hasIdentifier "L" ; backlog:hasState backlog:Proposed ; backlog:hasEffort 5.0 ; backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:producedByStage fw:Out_B ;
    backlog:hasAcceptanceCriterion fw:AC_AP_H .
fw:ST_AP_M a backlog:Story ; backlog:hasIdentifier "M" ; backlog:hasState backlog:Proposed ; backlog:hasEffort 1.0 ; backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:producedByStage fw:Out_B .
fw:ST_AP_N a backlog:Story ; backlog:hasIdentifier "N" ; backlog:hasState backlog:Proposed ; backlog:hasEffort 1.0 ; backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:producedByStage fw:Out_B ;
    backlog:hasAcceptanceCriterion fw:AC_AP_H ; backlog:dependsOn fw:ST_AP_R .
fw:ST_AP_R a backlog:Story ; backlog:hasIdentifier "R" ; backlog:hasState backlog:Done ; backlog:belongsToLineage fw:L_AdaptiveProof .
fw:Imp_N a backlog:Impediment ; backlog:impedes fw:ST_AP_N ; backlog:resolvedAt "2026-01-01T00:00:00Z"^^xsd:dateTime .
"""
open(REG, "w").write(_g)
import rdflib
_BB = rdflib.Namespace("http://example.org/backlog#"); _FW = rdflib.Namespace("http://example.org/backlog-framework-register#")
def _g_of(txt):
    g = rdflib.Graph(); g.parse(data=txt, format="turtle"); return g
def _vals(txt, subj, pred): return sorted(str(o) for o in _g_of(txt).objects(_FW[subj], _BB[pred]))
def _task(txt, k): return re.findall(r"fw:T_AP_%s_\w+ a backlog:ExecutionTask .*?\." % k, txt, re.S)
rc, out = run("open", "10", "t", "g", "G:design+build+verification", "--capacity", "3")
c10 = open(REG).read()
expect("C1: a story already groomed for the box opens", rc == 0 and "now InProgress" in out)
expect("C1: the grooming the register holds is not repeated: no refinement of the tool's own is written", "fw:Ref_AP_10_G " not in c10 and "fw:Ev10_ST_AP_G_T_Refine" in c10)
expect("C1: the story that states no concern applies keeps that statement and gains no second one or an architecture claim", _vals(c10, "ST_AP_G", "hasNoApplicableConcern") == ["stated by the story"] and _vals(c10, "ST_AP_G", "hasApplicableConcern") == [])
_tg = [str(t) for t in _g_of(c10).subjects(_BB.hasTaskType, None) if str(t).startswith(str(_FW) + "T_AP_G_")]
expect("C1: the story's own Definition of Done is the one the story and its three tasks apply", len(_tg) == 3 and all(_vals(c10, t[len(str(_FW)):], "appliesDefinitionOfDone") == [str(_FW) + "DoD_Own"] for t in _tg) and _vals(c10, "ST_AP_G", "appliesDefinitionOfDone") == [str(_FW) + "DoD_Own"])
expect("C1: the story's Definition of Done is not written a second time on the story (its own line plus one per task)", c10.count("appliesDefinitionOfDone fw:DoD_Own") == 4)
rc, out = run("open", "11", "t", "g", "H", "--capacity", "3")
c11 = open(REG).read()
expect("C2: a story with no grooming still gets the tool's own refinement", rc == 0 and "fw:Ref_AP_11_H a backlog:RefinementEvent" in c11)
expect("C2: a story with no concern statement still gets the tool's statement", len(_vals(c11, "ST_AP_H", "hasNoApplicableConcern")) == 1)
_th = [str(t) for t in _g_of(c11).subjects(_BB.hasTaskType, None) if str(t).startswith(str(_FW) + "T_AP_H_")]
expect("C2: a story that applies no Definition of Done gets the generic one, on the story and its task", len(_th) == 1 and _vals(c11, _th[0][len(str(_FW)):], "appliesDefinitionOfDone") == [str(_FW) + "DoD_AP"] and _vals(c11, "ST_AP_H", "appliesDefinitionOfDone") == [str(_FW) + "DoD_AP"] and len(_vals(c11, "DoD_AP", "hasDoDCriterion")) == 2)
rc, out = run("open", "12", "t", "g", "I:analysis+architecture+build", "--capacity", "3")
expect("C3: a story that states no concern applies and has an architecture task is refused plainly", rc != 0 and "states that no design concern applies" in out)
rc, out = run("open", "13", "t", "g", "J", "--capacity", "3")
expect("C4: a story whose dependency is still open is refused, naming it", rc != 0 and "ST_AP_Q" in out and "still open" in out)
rc, out = run("open", "14", "t", "g", "K", "--capacity", "3")
expect("C4: a story with an open impediment is refused, naming it", rc != 0 and "Imp_K" in out and "impediment" in out)
rc, out = run("open", "15", "t", "g", "L", "--capacity", "3")
expect("C4: a story whose effort is over the capacity is refused", rc != 0 and "exceeds the capacity" in out)
rc, out = run("open", "16", "t", "g", "M", "--capacity", "3")
expect("C4: a story with no acceptance criterion is refused", rc != 0 and "no acceptance criterion" in out)
rc, out = run("open", "17", "t", "g", "N", "--capacity", "3")
expect("C5: a story whose dependency is Done and whose impediment is resolved opens", rc == 0 and "now InProgress" in out)
# C6: a register that names its own namespace (an adopting register, as the interactive-page package is) is read the same way: its grooming, Definition of Done and concern statement are honoured
publish()
_zz = """@prefix zz: <http://example.org/zz#> .
@prefix backlog: <http://example.org/backlog#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
<http://example.org/backlog> owl:versionInfo "1.1.0" .
zz:L_AdaptiveProof a backlog:Lineage ; backlog:hasLineageStatus backlog:LS_InProgress .
zz:KO a backlog:KickOff ; backlog:kicksOffLineage zz:L_AdaptiveProof .
zz:DoD_Own a backlog:DefinitionOfDone ; rdfs:label "Own"@en .
zz:ST_AP_G a backlog:Story ; backlog:hasIdentifier "G" ; backlog:hasState backlog:Proposed ; backlog:hasEffort 1.0 ; backlog:belongsToLineage zz:L_AdaptiveProof ; backlog:producedByStage zz:Out_B ;
    backlog:hasAcceptanceCriterion zz:AC_AP_G ; backlog:appliesDefinitionOfDone zz:DoD_Own ; backlog:hasApplicableConcern backlog:Concern_Interface .
zz:AC_AP_G a backlog:AcceptanceCriterion ; backlog:hasGherkinText "Given a, When b, Then c." .
zz:Ref_G_own a backlog:RefinementEvent ; backlog:refines zz:ST_AP_G ; backlog:addressesConcern backlog:Concern_Interface ; backlog:groomsForIteration zz:It_AP_1 .
"""
ZREG = os.path.join(pk, "01-ontologies", "backlog_abox_zz_v1_1_0.ttl")
open(ZREG, "w").write(_zz)
publish()
_r = subprocess.run([sys.executable, os.path.join(pk, "03-tooling", TOOL), ZREG, "--lineage", "zz:L_AdaptiveProof", "--prefix", "AP", "open", "1", "t", "g", "G:design+build+verification", "--capacity", "3"], capture_output=True, text=True)
_z = open(ZREG).read()
if _r.returncode: print(_r.stdout[-600:], _r.stderr[-600:])
expect("C6: a register that names its own namespace opens a story groomed, with its own Definition of Done and concern", _r.returncode == 0 and "now InProgress" in _r.stdout)
expect("C6: it gets no second refinement, no generic Definition of Done and no concern statement of the tool's", "zz:Ref_AP_1_G " not in _z and "zz:DoD_AP " not in _z and "hasNoApplicableConcern" not in _z and "Concern_Architecture" not in _z and _z.count("appliesDefinitionOfDone zz:DoD_Own") == 4)
# v1.15.0 (CT-S11): a story that pursues two objectives and can move a third, the only member of its container
_ct = """@prefix fw: <http://example.org/backlog-framework-register#> .
@prefix backlog: <http://example.org/backlog#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
<http://example.org/backlog> owl:versionInfo "1.1.0" .
fw:L_AdaptiveProof a backlog:Lineage ; backlog:hasLineageStatus backlog:LS_InProgress .
fw:KO a backlog:KickOff ; backlog:kicksOffLineage fw:L_AdaptiveProof .
fw:ST_AP_A a backlog:Story ; backlog:hasIdentifier "A" ; backlog:hasState backlog:Proposed ; backlog:hasEffort 1.0 ;
    backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:producedByStage fw:Out_B ; backlog:hasAcceptanceCriterion fw:AC_AP_A ;
    backlog:pursuesObjective fw:Obj_First , fw:Obj_Second ; backlog:memberOfContainer fw:Housekeeping .
fw:AC_AP_A a backlog:AcceptanceCriterion ; backlog:hasGherkinText "Given a, When b, Then c." .
fw:ST_AP_Z a backlog:Story ; backlog:hasIdentifier "Z" ; backlog:hasState backlog:Cancelled ; backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:memberOfContainer fw:Housekeeping .
fw:Housekeeping a backlog:Backlog ; rdfs:label "Housekeeping"@en ;
    backlog:hasState backlog:InProgress ; backlog:memberOfContainer fw:Outer .
fw:Outer a backlog:Epic ; backlog:hasState backlog:InProgress .
fw:Other a backlog:Epic ; backlog:hasState backlog:InProgress .
fw:ST_AP_Y a backlog:Story ; backlog:hasIdentifier "Y" ; backlog:hasState backlog:Proposed ; backlog:belongsToLineage fw:L_AdaptiveProof ; backlog:memberOfContainer fw:Other .
fw:Obj_First a backlog:Objective ; backlog:hasSuccessMetric fw:Met_First .
fw:Obj_Second a backlog:Objective ; backlog:hasSuccessMetric fw:Met_Second .
fw:Obj_Third a backlog:Objective ; backlog:hasSuccessMetric fw:Met_Third ;
    backlog:metricMovableBy fw:ST_AP_Y , fw:ST_AP_A .
fw:Obj_Settled a backlog:Objective ; backlog:hasSuccessMetric fw:Met_Settled ; backlog:metricMovableBy fw:ST_AP_A ; backlog:hasAchievementStatus backlog:AS_Withdrawn .
fw:Obj_NoMetric a backlog:Objective ; backlog:metricMovableBy fw:ST_AP_A .
"""
CREG = os.path.join(pk, "01-ontologies", "backlog_abox_ct_v1_1_0.ttl")
open(CREG, "w").write(_ct); publish()
crun = lambda *a: (lambda r: (r.returncode, r.stdout + r.stderr))(subprocess.run([sys.executable, os.path.join(pk, "03-tooling", TOOL), CREG, "--lineage", "fw:L_AdaptiveProof", "--prefix", "AP"] + list(a), capture_output=True, text=True))
rc, out = crun("open", "1", "t", "g", "A", "--capacity", "3")
if rc: print(out[-800:])
open(os.path.join(pk, "03-tooling", "ct.txt"), "w").write("c\n"); time.sleep(1.1); crun("act", "1", "A", "worked")
cs = {"stories": {"A": {"artifact": "03-tooling/ct.txt", "method": "m", "tool": "t", "harness": "h", "demo": "d", "result": "r"}}, "run_result": "ok", "release_title": "relct",
      "findings": [{"key": "F", "root_cause": "rc", "remedy": "rm"}], "observations": [{"obj": "A", "value": 1, "method": "m"}]}
json.dump(cs, open(os.path.join(work, "ct1.json"), "w")); _b = open(CREG).read()
rc, out = crun("close", "1", os.path.join(work, "ct1.json"))
expect("CT1: a close that reads only the first objective of a story with three is refused at the step, naming the two unread, and writes nothing",
       rc != 0 and "Obj_Second" in out and "Obj_Third" in out and "Obj_First" not in out.split("no reading of:")[-1] and open(CREG).read() == _b)
expect("CT2: an objective whose outcome is recorded, or with no metric of its own, owes no reading", "Obj_Settled" not in out and "Obj_NoMetric" not in out)
cs["observations"] += [{"obj": "Obj_Second", "value": 2, "method": "m2"}, {"obj": "Obj_Third", "value": 3, "method": "m3"}]
json.dump(cs, open(os.path.join(work, "ct2.json"), "w"))
rc, out = crun("close", "1", os.path.join(work, "ct2.json"))
if rc: print(out[-800:])
_c = open(CREG).read(); _cg = rdflib.Graph().parse(data=_c, format="turtle"); _BK = rdflib.Namespace("http://example.org/backlog#"); _F = rdflib.Namespace("http://example.org/backlog-framework-register#")
_obs = {str(_cg.value(o, _BK.observationFor)).rsplit("#", 1)[-1]: (str(_cg.value(o, _BK.observesMetric)).rsplit("#", 1)[-1], float(_cg.value(o, _BK.hasObservedValue))) for o in _cg.subjects(rdflib.RDF.type, _BK.MetricObservation)}
expect("CT3: the same box closes with a reading for each, and each reading names its own objective and that objective's metric",
       rc == 0 and _obs == {"Obj_First": ("Met_First", 1.0), "Obj_Second": ("Met_Second", 2.0), "Obj_Third": ("Met_Third", 3.0)})
expect("CT4: the container whose last open member finished is recorded Done in the same step, with one state", [str(x).rsplit("#", 1)[-1] for x in _cg.objects(_F.Housekeeping, _BK.hasState)] == ["Done"] and "Housekeeping" in out)
expect("CT5: its own container follows, having no other member", [str(x).rsplit("#", 1)[-1] for x in _cg.objects(_F.Outer, _BK.hasState)] == ["Done"])
expect("CT6: a container with an open member is left as it was", [str(x).rsplit("#", 1)[-1] for x in _cg.objects(_F.Other, _BK.hasState)] == ["InProgress"])
# v1.16.0 (Lineage 36, CT-S19; handover of 2026-12-01): a file moved inside the box keeps its old modification time; a pure move committed inside the box is not a
# change made before the box opened, and every other change is judged by its modification time as before.
import importlib.util as _iu, datetime as _dt
def _moved_cases(toolfile):
    sp = _iu.spec_from_file_location("box_tool_mv", toolfile); m = _iu.module_from_spec(sp); sp.loader.exec_module(m)
    R = {}
    d = tempfile.mkdtemp(); g = lambda *a, env=None: subprocess.run(["git", "-C", d] + list(a), capture_output=True, text=True, env=dict(os.environ, **(env or {})))
    g("init", "-q"); os.makedirs(os.path.join(d, "07-inbox/pending")); os.makedirs(os.path.join(d, "07-inbox/accepted")); os.makedirs(os.path.join(d, "03-tooling"))
    for n, txt in (("07-inbox/pending/a.md", "handover a\n"), ("07-inbox/pending/b.md", "handover b\n"), ("07-inbox/pending/c.md", "handover c\n"), ("07-inbox/pending/e.md", "handover e\n"), ("03-tooling/t.py", "x = 1\n")):
        open(os.path.join(d, n), "w").write(txt)
    OLD = 1577836800; PAST = {"GIT_COMMITTER_DATE": "2020-01-02T00:00:00Z", "GIT_AUTHOR_DATE": "2020-01-02T00:00:00Z"}
    g("add", "-A"); g("-c", "user.email=p@p", "-c", "user.name=p", "commit", "-qm", "published", env=PAST); g("update-ref", "refs/remotes/origin/main", "HEAD")
    g("mv", "07-inbox/pending/e.md", "07-inbox/accepted/e.md"); g("-c", "user.email=p@p", "-c", "user.name=p", "commit", "-qm", "moved before the box", env={"GIT_COMMITTER_DATE": "2020-01-03T00:00:00Z", "GIT_AUTHOR_DATE": "2020-01-03T00:00:00Z"})
    t0 = (_dt.datetime.now(_dt.timezone.utc) - _dt.timedelta(seconds=30)).strftime("%Y-%m-%dT%H:%M:%SZ")
    g("mv", "07-inbox/pending/a.md", "07-inbox/accepted/a.md")                                   # C1: a pure move, committed inside the box
    g("mv", "07-inbox/pending/b.md", "07-inbox/accepted/b.md"); open(os.path.join(d, "07-inbox/accepted/b.md"), "a").write("and more\n")   # moved and changed
    open(os.path.join(d, "03-tooling/t.py"), "w").write("x = 2\n")                               # C2: content changed, committed inside the box, old time
    g("add", "-A"); g("-c", "user.email=p@p", "-c", "user.name=p", "commit", "-qm", "inside the box")
    g("mv", "07-inbox/pending/c.md", "07-inbox/accepted/c.md")                                   # a pure move not yet committed
    paths = [os.path.join(d, x) for x in ("07-inbox/accepted/a.md", "07-inbox/accepted/b.md", "03-tooling/t.py", "07-inbox/accepted/c.md", "07-inbox/accepted/e.md")]
    for p_ in paths: os.utime(p_, (OLD, OLD))
    try: stale = {os.path.relpath(x, d) for x in m.changed_before_box(d, paths, t0)}
    except AttributeError: stale = {os.path.relpath(x, d) for x in m.files_before(paths, t0)}
    R["C1 a file moved with git mv and committed after the box's start, its old time kept, is not a change made before the box"] = "07-inbox/accepted/a.md" not in stale
    R["C2 a file whose content changed keeps being judged by its time, committed inside the box or not, moved or not"] = {"03-tooling/t.py", "07-inbox/accepted/b.md"} <= stale
    R["a move not yet committed, and a move committed before the box opened, are judged by the file's time"] = {"07-inbox/accepted/c.md", "07-inbox/accepted/e.md"} <= stale
    for p_ in paths: os.utime(p_, None)
    R["with the times of now nothing is a change made before the box"] = not m.files_before(paths, t0) and not (m.changed_before_box(d, paths, t0) if hasattr(m, "changed_before_box") else [])
    shutil.rmtree(d, ignore_errors=True)
    return R
_tf = os.path.join(HERE, TOOL)
for _k, _v in _moved_cases(_tf).items(): expect("moved file: " + _k, _v)
_ts = open(_tf, encoding="utf-8").read()
for _what, _a, _b in (("C3 the close goes back to the modification time alone", "    stale = changed_before_box(root, [", "    stale = files_before(["),
                      ("a move committed before the box opened counts as made inside it", "int(when) + 1 >= t0s and ", ""),
                      ("a file moved and changed counts as a pure move", " and blob in pub and rel not in pub[blob]", "")):
    if _ts.count(_a) != 1: expect("moved file: planted fault text found: " + _what, False); continue
    _md = tempfile.mkdtemp(); _mp = os.path.join(_md, TOOL)
    _mt = _ts.replace(_a, _b)
    if _what.startswith("C3"): _mt = _mt.replace("def changed_before_box(root, paths, t0, ref=\"origin/main\"):", "def changed_before_box(root, paths, t0, ref=\"origin/main\"):\n    return files_before(paths, t0)\ndef _unused(root, paths, t0, ref=\"origin/main\"):", 1)
    open(_mp, "w", encoding="utf-8").write(_mt)
    expect("moved file: planted fault caught: " + _what, not all(_moved_cases(_mp).values()))
    shutil.rmtree(_md, ignore_errors=True)
shutil.rmtree(work, ignore_errors=True)
print("VERDICT: %s" % ("PASS -- %d expectations hold" % COUNT[0] if not bad else "FAIL -- " + "; ".join(bad)))
sys.exit(1 if bad else 0)
