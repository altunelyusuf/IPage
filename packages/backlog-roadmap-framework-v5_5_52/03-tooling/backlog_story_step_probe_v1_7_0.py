#!/usr/bin/env python3
# register-use: reference-only
# (audited: the probe reads no record of the framework register; it builds its scratch register from the reference part of the register file, the statements
#  about subjects that are not records of the framework, and the records it writes itself)
"""backlog_story_step_probe v1.7.0 (CT-S33: the check counts from the commit that recorded the start; a start with uncommitted code is refused) -- v1.6.0 (CT-S30: a task that is not a build task changes no code, shapes or vocabulary) -- v1.5.1 (CT-S27: the help names the four files of one release) -- v1.5.0 -- a story runs task by task, with no iteration, and a fault is refused at the step (G256; Lineage 36).

The probe copies the package's vocabulary, shapes and tools into a scratch git repository, opens a small lineage there with the shipped tools (lineage
template, opening block, plan step), and drives one story through backlog_story_step. Nothing of the live register is changed and no record of it is
read: the lineage the probe works in is its own.
v1.1.0 (Lineage 36, story CT-S5): the scratch register is no longer a copy of the framework's register. It holds the reference part of the register file
(every statement whose subject is not a record of the framework: the vocabulary individuals, profiles and rule sets), the register root and the agent
roles, and the probe's own records. v1.0.0 counted the waiting tasks of the whole copy and failed the day another story of the live register had tasks
waiting; it also ran again in the gate for every changed record (219 seconds). Its inputs now move only with the vocabulary, the shapes and the tools.

Expectations:
  1 a lineage that does not say it commits its work task by task is refused, before anything is written;
  2 a plan with no task, with a task type the register does not know, or with a Definition of Done that is not in the register is refused;
  3 a plan is kept: the planning event names the tasks and no iteration, the story is Ready, its tasks wait;
  4 a task that was not started cannot be finished;
  5 a start is kept, and the lineage's own status follows its first started work;
  6 a planted fault (evidence that only asserts) is refused BY THE STEP, with the rule named, and the register is byte for byte what it was;
  7 a finish with real evidence is kept;
  8 the last open task of a story cannot be finished alone (a story is Done in the step its last task is);
  9 a completion without a reading of the objective the story can move is refused; with it, the story is Done;
 10 afterwards the lineage's own records validate with no violation and hold no iteration, and an iteration planted in it is refused by the register.
v1.2.0 (Lineage 36, stories CT-S2 and CT-S8): the record of a step, on the same scratch lineage.
  O  the lineage template writes the opening whole (profile block, depth, domain, who decided the mission), refuses a specification without them with the
     register untouched, writes a full story of its specification, rehearses the run and leaves an approval of the lineage;
  6  (changed) the refused step leaves the register as it was plus one record of the refusal, naming the rule and the level;
  A  each kept step leaves an approval on its level with the digest of its item; the approval of the story relies on those of its tasks; a record changed
     afterwards makes its approval stale and the one above it with it;
  G  each record gap planted by hand (a cancelled container with no dissolution, a base plan with no time, a checkpoint with no predicted date in a lineage that
     plans its dates, an item cancelled with no record of the move, a stage mark that a rebase left pointing at no commit of the history) is refused by the step tool that runs next (lineage steps), with the rule named and inside the time of a focused check; the same for a
     step kept by hand (backlog_step_check keep), the urgency tool and a checkpoint of the box tool; a step with nothing planted is kept and approved;
  R  (v1.3.0, story CT-S12) a step relies on the approvals below it: with every approval of the lineage current, a step says how many it relied on and does not
     check the whole lineage; a fault that shows only on an unchanged record two links from the change is still refused, and a copy of the tool that does not
     look beside the change misses it; with a stale approval the whole lineage is checked; a step on the level of the lineage checks the whole lineage;
  U  (v1.3.0) a step is judged by the violations it adds: an urgent interruption that ran past its time box is resolved and resumed with the urgency tool;
  P  the refused steps are listed until a retrospective decides them: a retrospective that leaves one undecided is refused, one that decides all is kept.
Usage: probe [--tool PATH_TO_A_STORY_STEP_TOOL]   (a mutant, to show the probe fails it).  Exit 0 when all hold.
"""
import glob, json, os, re, shutil, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.dirname(HERE)
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
newest = lambda d, stem, ext: sorted(glob.glob(os.path.join(d, stem + "_v*." + ext)), key=sv)[-1]
TOOLS = ["backlog_story_step", "backlog_validate", "backlog_sparql_memo", "backlog_lineage_template", "backlog_open_lineage", "backlog_lineage_steps", "backlog_step_check", "backlog_urgency", "backlog_box_step", "backlog_next_act"]
FWNS = "http://example.org/backlog-framework-register#"
KEEP_FW = ("Register", "Exec_Builder", "Exec_Verifier", "Exec_Overseer", "Exec_Approver", "Method_RICE")   # the register root, the agent roles and the scoring method: definitions, not records of a lineage
def reference_part():
    """The statements of the newest register file about subjects that are not records of the framework, with the few definitions above, as sorted N-Triples lines."""
    import rdflib
    g = rdflib.Graph(); g.parse(newest(os.path.join(PKG, "01-ontologies"), "backlog_abox", "ttl"), format="turtle")
    keep = {rdflib.URIRef(FWNS + k) for k in KEEP_FW}
    return sorted(" ".join(x.n3() for x in t) + " ." for t in g if not (isinstance(t[0], rdflib.URIRef) and str(t[0]).startswith(FWNS)) or t[0] in keep)
if sys.argv[1:] == ["--deps"]:
    # the register file is an input only through its reference part: that part is written to a file of the session and the file is named, so a new record of the register moves nothing
    import hashlib
    memo = os.environ.get("BACKLOG_VALIDATE_MEMO_DIR") or os.path.join(os.path.expanduser("~"), ".backlog_validate_memo"); os.makedirs(memo, exist_ok=True)
    ref = os.path.join(memo, "story_step_probe_reference_part.nt")
    body = "\n".join(l for l in reference_part() if "owl#versionInfo" not in l and "owl#versionIRI" not in l and "owl#priorVersion" not in l) + "\n"
    if not os.path.exists(ref) or open(ref, encoding="utf-8").read() != body: open(ref, "w", encoding="utf-8").write(body)
    print(os.path.abspath(__file__))
    for t in TOOLS: print(newest(HERE, t, "py"))
    for d, s in (("01-ontologies", "backlog_tbox"), ("02-shacl-safeguards", "backlog_shacl")): print(newest(os.path.join(PKG, d), s, "ttl"))
    print(ref)
    sys.exit(0)
MUTANT = sys.argv[sys.argv.index("--tool") + 1] if "--tool" in sys.argv else None

bad = []
COUNT = [0]
def expect(what, ok, detail=""):
    COUNT[0] += 1
    print(("PASS  " if ok else "FAIL  ") + what + ("" if ok else "   <- " + str(detail)[-300:]))
    if not ok: bad.append(what)

D = tempfile.mkdtemp(prefix="story_step_probe_"); P = os.path.join(D, "pkg")
for d in ("01-ontologies", "02-shacl-safeguards", "03-tooling"): os.makedirs(os.path.join(P, d))
for d, s in (("01-ontologies", "backlog_tbox"), ("02-shacl-safeguards", "backlog_shacl")):
    shutil.copy(newest(os.path.join(PKG, d), s, "ttl"), os.path.join(P, d))
_real = open(newest(os.path.join(PKG, "01-ontologies"), "backlog_abox", "ttl"), encoding="utf-8").read()
with open(os.path.join(P, "01-ontologies", "backlog_abox_v1_0_0.ttl"), "w", encoding="utf-8") as _fh:   # the scratch register: prefixes, the reference part, nothing of a live lineage
    _fh.write("\n".join(l for l in _real.split("\n") if l.startswith("@prefix")) + "\n\n" + "\n".join(reference_part()) + "\n")
for f in glob.glob(os.path.join(HERE, "*.py")): shutil.copy(f, os.path.join(P, "03-tooling"))
if MUTANT:
    for f in glob.glob(os.path.join(P, "03-tooling", "backlog_story_step_v*.py")): os.remove(f)
    shutil.copy(MUTANT, os.path.join(P, "03-tooling", "backlog_story_step_v9_9_9.py"))
T = os.path.join(P, "03-tooling"); A = newest(os.path.join(P, "01-ontologies"), "backlog_abox", "ttl")
ENV = dict(os.environ, GIT_AUTHOR_NAME="probe", GIT_AUTHOR_EMAIL="probe@example.org", GIT_COMMITTER_NAME="probe", GIT_COMMITTER_EMAIL="probe@example.org", BACKLOG_NO_TRACE="1")
def sh(*a, cwd=P):
    r = subprocess.run(list(a), cwd=cwd, capture_output=True, text=True, env=ENV); return r.returncode, r.stdout + r.stderr
def tool(name, *a):
    return sh(sys.executable, "-B", newest(T, name, "py"), *a)
def commit(msg): sh("git", "add", "-A"); sh("git", "commit", "-q", "-m", msg)
def append(text): open(A, "a").write(text)
F = "http://example.org/backlog-framework-register#"
sh("git", "init", "-q")
# the scratch clone is armed as a working clone is (guard configuration, git hooks, session hooks), so the opening tool prints the opening block there
open(os.path.join(P, ".backlog-guard.json"), "w").write("{}"); os.makedirs(os.path.join(P, ".githooks")); open(os.path.join(P, ".githooks", "commit-msg"), "w").write("#!/bin/sh\n"); os.chmod(os.path.join(P, ".githooks", "commit-msg"), 0o755)
sh("git", "config", "core.hooksPath", ".githooks"); os.makedirs(os.path.join(P, ".claude")); open(os.path.join(P, ".claude", "settings.json"), "w").write('{"x": "backlog_guard_claude_hook"}')
commit("scratch")

# ---- a small lineage of the probe's own, opened with the shipped tools ----
spec = {"lineage": "L_StepProbe", "key": "SPB", "title": "A lineage of the story-step probe", "prefix": "fw", "date": "2026-11-30T00:00:00Z",
        "mission": {"statement": "The probe of the story-step tool has a lineage of its own to drive one story through, so that it relies on no live story.", "source": "backlog_story_step_probe", "decided_by": "Owner"},
        "depth": "Depth_StoryDirect", "domain": "Domain_Infrastructure",
        "seed": {"iri": "ST_SPB_Seed", "id": "SPB-S1", "title": "One story is driven through its steps on a scratch register", "ac": "Given a scratch register, When the story is planned, started and finished task by task, Then each kept step validates and each planted fault is refused.", "reach": 1, "impact": 1, "confidence": 0.9, "effort": 1, "covers": "Creation"},
        "scope": {"text": "The steps of one story on a scratch register.", "area": "The steps of a story", "area_measure": "Counted in the probe: four steps (plan, start, finish, complete).", "area_location": "a scratch copy", "deliverables": [["One story driven through its steps", "to drive one story through"], ["Each planted fault refused", "to refuse each planted fault"]], "exclusion": "Any record of a live lineage", "exclusion_why": "The probe changes nothing outside its scratch copy.", "entity_iri": "fw:Entity_SPB_Story"},
        "goals": {"mission": "The probe relies on no live story", "area": "Each step of a story is driven once", "contain": "No record of a live lineage is changed"},
        "objectives": {k: {"metric": m, "unit": "step", "baseline": b, "target": t, "direction": d, "rationale": "Counted in the probe's own run.", "method": "Counted in the probe's own run.", "checkpoint": "2026-12-31T00:00:00Z"}
                       for k, (m, b, t, d) in {"mission": ("Steps of the probe that rely on a live story", 1, 0, "Decrease"), "area": ("Steps of a story driven by the probe", 0, 4, "Increase"), "contain": ("Records of a live lineage changed by the probe", 0, 0, "Hold")}.items()},
        "stories": ["ST_SPB_Seed", {"iri": "ST_SPB_Two", "id": "SPB-S2", "title": "A second story, given whole in the specification", "ac": "Given the specification, When the chain is written, Then this story is in the register.", "reach": 1, "impact": 1, "confidence": 0.8, "effort": 1, "covers": "Creation", "deliverable": 1}],
        "gaps": {"ActiveUse": "The lineage lives for one run of the probe.", "SuspensionException": "No suspension is introduced.", "Termination": "The scratch copy is removed when the probe ends."}}
SPEC = os.path.join(D, "spec.json"); json.dump(spec, open(SPEC, "w"))
_b0 = open(A).read()
json.dump({k: v for k, v in spec.items() if k != "depth"}, open(os.path.join(D, "spec_bad.json"), "w"))
rcx, outx = tool("backlog_lineage_template", A, os.path.join(D, "spec_bad.json"), "--seed-only")
expect("O1: a specification that gives no depth opens no lineage, and the register is untouched", rcx != 0 and '"depth"' in outx and open(A).read() == _b0, outx)
rc, out = tool("backlog_lineage_template", A, SPEC, "--seed-only"); _t = open(A).read()
block = _t if ("fw:L_StepProbe backlog:openedWithProfile" in _t and "backlog:adoptsRuleSet" in _t) else ""
expect("O2: the lineage the template records carries its opening block, its depth, its domain and who decided its mission",
       rc == 0 and bool(block) and "fw:L_StepProbe backlog:hasLineageDepthLevel backlog:Depth_StoryDirect ; backlog:hasLineageArtifactDomain backlog:Domain_Infrastructure" in _t and "fw:Mission_StepProbe backlog:decidedBy backlog:Owner" in _t, out)
r2 = subprocess.CompletedProcess([], 0, "", "")
append('\nfw:Fc_SPB_Chain a backlog:Forecast ; backlog:forecastFor fw:Register ; backlog:forecastMadeAt "2026-11-30T00:00:00Z"^^xsd:dateTime ; backlog:forecastCompletion "2026-12-30T00:00:00Z"^^xsd:dateTime ;\n'
       '    backlog:forecastAssumption "The probe runs once; one point remains." ; backlog:forecastObservedVelocity "0.42"^^xsd:decimal ; backlog:forecastIterationsObserved 10 .\n'
       + "".join("fw:CP_SPB_%s backlog:datePredictedBy fw:Fc_SPB_Chain .\n" % k for k in ("Mission", "Area", "Contain")))
commit("seed")
rc3, out3 = tool("backlog_lineage_template", A, SPEC, "--commit"); _t = open(A).read()
expect("O3: the chain is rehearsed, judged and then written; a full story of the specification is written, and the lineage has an approval on its level",
       rc3 == 0 and 'backlog:hasIdentifier "SPB-S2"' in _t and "approved:" in out3 and re.search(r"fw:Appr_L_StepProbe_Lineage_1 a backlog:StepApproval ; backlog:approvesItem fw:L_StepProbe ; backlog:approvalOnControlLevel backlog:CL_Lineage", _t) is not None, out3)
rc4, out4 = tool("backlog_lineage_steps", "plan", A, "--lineage", F + "L_StepProbe", "--container", F + "Register", "--by", "Builder")
append('\nfw:DoD_SPB a backlog:DefinitionOfDone ; rdfs:label "Definition of Done of the probe\'s lineage"@en ; backlog:hasDoDCriterion fw:DoD_SPB_1 .\n'
       'fw:DoD_SPB_1 a backlog:DoDCriterion ; rdfs:label "Each kept step validates"@en ; rdfs:comment "The step tool keeps a step only when its records validate." ;\n'
       '    backlog:hasCheckQuery "The step tool\'s own check." ; backlog:hasExpectedResult "0 violations" ; backlog:hasCriterionStatus backlog:Holds .\n')
commit("lineage ready")
rc5, lin = tool("backlog_validate", "--validate-lineage", "L_StepProbe", A)
setup_ok = bool(block) and rc3 == 0 and rc4 == 0 and "0 Violation" in lin
expect("setup: the probe's own lineage is opened with the shipped tools and validates", setup_ok, " | ".join(x.strip()[-160:] for x in (out, "" if block else "no opening block: " + r2.stdout + r2.stderr, out3, out4, lin)))
if not setup_ok:
    print("VERDICT: FAIL -- the probe could not set its lineage up; nothing was proven"); shutil.rmtree(D); sys.exit(1)

def root_state():
    _x = open(A).read()
    m = re.search(r"^fw:Register a backlog:Backlog [^\n]*\n(?:[ \t][^\n]*\n)*", _x, re.M)
    s = re.search(r"backlog:hasState backlog:(\w+)", m.group(0)) if m else re.search(r"^<%sRegister> <http://example.org/backlog#hasState> <http://example.org/backlog#(\w+)> \.$" % re.escape(F), _x, re.M)
    return s.group(1) if s else None
def step(*a):
    return tool("backlog_story_step", *a)
def spec_file(d):
    p = os.path.join(D, "s%d.json" % len(os.listdir(D))); json.dump(d, open(p, "w")); return p
PLAN = {"dod": "fw:DoD_SPB", "refinement": "The criterion was read clause by clause in the probe.", "no_concern": "No design concern applies: a scratch run.",
        "tasks": [{"key": "Build", "type": "Task_Implementation"}, {"key": "Verification", "type": "Task_Verification"}]}
GOOD = {"artifact": "03-tooling/backlog_story_step_probe", "tool": "backlog_story_step_probe 1.1.0", "method": "The step was run on the scratch register and its records validated with no violation; the planted fault was refused with its rule named."}

rc, out = step("plan", A, "--story", "fw:ST_SPB_Seed", "--spec", spec_file(PLAN))
expect("case 1: a lineage that does not commit its work task by task is refused", rc == 2 and "task by task" in out, out)
append("\nfw:L_StepProbe backlog:hasExecutionCadence backlog:Cadence_TaskByTask .\n"); commit("task by task")
for label, change in (("no task", {"tasks": []}), ("an unknown task type", {"tasks": [{"key": "X", "type": "Task_NoSuchType"}]}), ("a Definition of Done that is not in the register", {"dod": "fw:DoD_NoSuch"})):
    rc, out = step("plan", A, "--story", "fw:ST_SPB_Seed", "--spec", spec_file(dict(PLAN, **change)))
    expect("case 2: a plan with %s is refused" % label, rc == 2 and "REFUSED" in out, out)
rc, out = step("plan", A, "--story", "fw:ST_SPB_Seed", "--spec", spec_file(PLAN)); text = open(A).read()
plan_rec = re.search(r"fw:Plan_SPB_Seed a backlog:PlanningEvent[^\n]*\n[^\n]*\n", text)
expect("case 3: a plan is kept; the planning event names the tasks and no iteration", rc == 0 and plan_rec is not None and "producesTask" in plan_rec.group(0) and "plannedInto" not in plan_rec.group(0), out)
expect("case 3: the story is Ready and its tasks wait", 'backlog:hasIdentifier "SPB-S1"' in text and re.search(r'hasIdentifier "SPB-S1"[^\n]*hasState backlog:Ready', text) is not None and text.count("backlog:hasState backlog:Refined ;\n    backlog:hasTaskType") == 2, out)
rc, out = step("finish", A, "--task", "fw:T_SPB_Seed_Build", "--spec", spec_file(GOOD))
expect("case 4: a task that was not started cannot be finished", rc == 2 and "REFUSED" in out, out)
_r0 = root_state(); rc, out = step("start", A, "--task", "fw:T_SPB_Seed_Build"); text = open(A).read()
expect("V1 (v1.4.0): the start of a story moves the asserted state of its container to the one derived from its members, and says so (it asserted %s)" % _r0,
       rc == 0 and _r0 not in (None, "InProgress") and "follows its members: %s -> InProgress" % _r0 in out and root_state() == "InProgress", out[-500:])
expect("case 5: a start is kept and the lineage's status follows", rc == 0 and re.search(r"fw:L_StepProbe a backlog:Lineage[^.]*hasLineageStatus backlog:LS_InProgress", text, re.S) is not None, out)
before = open(A, "rb").read()
rc, out = step("finish", A, "--task", "fw:T_SPB_Seed_Build", "--spec", spec_file(dict(GOOD, method="ok")))
expect("case 6: evidence that only asserts is refused by the step, with the rule named", rc == 2 and "break" in out and "Ev_SPB_Seed_Build" in out, out)
_after = open(A, "rb").read().decode(); _added = _after[len(before.decode()):] if _after.startswith(before.decode().rstrip("\n")) else None
expect("case 6: after the refusal the register is what it was, plus one record of the refused step that names the rule and the level",
       _added is not None and _added.count("a backlog:RefusedStep") == 1 and "backlog:refusalConcernsItem fw:T_SPB_Seed_Build" in _added and "backlog:caughtAtControlLevel backlog:CL_Task" in _added and "Ev_SPB_Seed_Build" in _added and "recorded as fw:Refused_T_SPB_Seed_Build_" in out, (_added or _after[-400:]))
rc, out = step("finish", A, "--task", "fw:T_SPB_Seed_Build", "--spec", spec_file(GOOD))
expect("case 7: a finish with real evidence is kept", rc == 0 and "finished" in out, out)
rc, out = step("start", A, "--task", "fw:T_SPB_Seed_Verification")
rc, out = step("finish", A, "--task", "fw:T_SPB_Seed_Verification", "--spec", spec_file(GOOD))
expect("case 8: the last open task of a story cannot be finished alone", rc == 2 and "last open task" in out, out)
DONE = dict(GOOD, harness="The probe itself: its expectations are the harness.", demo={"shown": "The story driven through its steps on the scratch register.", "result": "passes"}, last_task=GOOD)
rc, out = step("complete", A, "--story", "fw:ST_SPB_Seed", "--spec", spec_file(DONE))
expect("case 9: a completion with no reading of the objective the story can move is refused", rc == 2 and "reading" in out, out)
obs = [{"objective": "fw:Obj_SPB_Mission", "value": 0, "method": "Counted in the probe's run: no step relies on a live story."},
       {"objective": "fw:Obj_SPB_Area", "value": 4, "method": "Counted in the probe's run: plan, start, finish and complete were driven."},
       {"objective": "fw:Obj_SPB_Contain", "value": 0, "method": "Counted in the probe's run: no record of a live lineage was changed."}]
rc, out = step("complete", A, "--story", "fw:ST_SPB_Seed", "--spec", spec_file(dict(DONE, observations=obs))); text = open(A).read()
expect("case 9: with the readings the story is Done", rc == 0 and re.search(r'hasIdentifier "SPB-S1"[^\n]*hasState backlog:Done', text) is not None, out)
rc, lin = tool("backlog_validate", "--validate-lineage", "L_StepProbe", A)
expect("case 10: the lineage's own records validate with no violation", "0 Violation" in lin, lin)
expect("case 10: the lineage holds no iteration", re.search(r"a backlog:Iteration[^.]*belongsToLineage fw:L_StepProbe", text, re.S) is None)
_k10 = open(A).read()
append('\nfw:It_SPB_1 a backlog:Iteration ; backlog:hasIdentifier "SPB-BOX-1" ; backlog:hasTitle "A box that must not be" ; backlog:hasState backlog:Proposed ; backlog:belongsToLineage fw:L_StepProbe .\n')
rc, lin = tool("backlog_validate", "--validate-lineage", "L_StepProbe", A)
expect("case 10: an iteration planted in the lineage is refused by the register", "TBT_ITERATION" in lin, lin)
open(A, "w").write(_k10)

# ---- v1.2.0: the record of a step ----
SC = lambda *a: tool("backlog_step_check", *a)
text = open(A).read(); G = lambda: __import__("rdflib").Graph().parse(data=open(A).read(), format="turtle")
import rdflib, hashlib
BK = rdflib.Namespace("http://example.org/backlog#"); FW = rdflib.Namespace(F)
g = G()
def appr(item, level): return sorted((a for a in g.subjects(BK.approvesItem, FW[item]) if (a, BK.approvalOnControlLevel, BK[level]) in g), key=lambda a: str(g.value(a, BK.approvedAt)))
dg = lambda item: hashlib.sha256("\n".join(sorted("%s %s" % (p.n3(), o.n3()) for p, o in g.predicate_objects(FW[item]))).encode()).hexdigest()
sa, ba, va = appr("ST_SPB_Seed", "CL_Story"), appr("T_SPB_Seed_Build", "CL_Task"), appr("T_SPB_Seed_Verification", "CL_Task")
expect("A1: each kept step left an approval on its level (story: plan, the start that moved it, completion; build task: start and finish; verification task: start and completion)", (len(sa), len(ba), len(va)) == (3, 2, 2), (len(sa), len(ba), len(va)))
expect("A2: the newest approval of each carries the digest of its item's statements as they stand", bool(sa and ba and va) and all(str(g.value(x[-1], BK.coversContentDigest)) == dg(i) for x, i in ((sa, "ST_SPB_Seed"), (ba, "T_SPB_Seed_Build"), (va, "T_SPB_Seed_Verification"))))
expect("A3: the approval of the finished story relies on the newest approvals of its two tasks", bool(sa and ba and va) and set(g.objects(sa[-1], BK.reliesOnApproval)) == {ba[-1], va[-1]})
commit("story done")
rc, out = SC("approvals", A, "--lineage", "fw:L_StepProbe", "--strict")
expect("A4: every newest approval is current (the story, its two tasks, and the lineage, approved again by the start that moved its status); the strict listing exits 0",
       rc == 0 and "STALE" not in out and len(re.findall(r"^CURRENT", out, re.M)) == 4, out)
_keep = open(A).read(); append('\nfw:T_SPB_Seed_Build rdfs:comment "changed after its approval" .\n')
rc, out = SC("approvals", A, "--lineage", "fw:L_StepProbe", "--strict")
expect("A5: a record changed afterwards makes its approval stale, and the approval of the story above it with it; the strict listing exits 1",
       rc == 1 and re.search(r"STALE\s+Task\s+T_SPB_Seed_Build .*changed after it", out) is not None and re.search(r"STALE\s+Story\s+ST_SPB_Seed .*relies on", out) is not None and re.search(r"CURRENT\s+Task\s+T_SPB_Seed_Verification", out) is not None, out)
open(A, "w").write(_keep)

# ---- G: record gaps planted by hand are refused by the step that runs next, with the rule named ----
import time as _time
GAPS = [("a cancelled container with no dissolution", 'fw:Pk_SPB_Gone a backlog:Package ; rdfs:label "A package ended by hand"@en ; backlog:hasState backlog:Cancelled .\n', "dissolution"),
        ("a base plan with no time", 'fw:PB_SPB_NoTime a backlog:PlanBaseline ; rdfs:label "A base plan with no time"@en ; backlog:baselineFor fw:Pk_SPB_Plain ; backlog:isCurrentBaseline true .\nfw:Pk_SPB_Plain a backlog:Package ; rdfs:label "A package"@en ; backlog:hasState backlog:Proposed .\n', "PB_SPB_NoTime"),
        ("a checkpoint with no predicted date, in a lineage that plans its dates", 'fw:L_Dated a backlog:Lineage ; rdfs:label "A lineage that plans its dates"@en ; backlog:lineageOrdinal 9002 ; backlog:lineageArchived false ; backlog:hasLineageStatus backlog:LS_InProgress ; backlog:memberOfContainer fw:Register ; backlog:adoptsRuleSet backlog:RS_PlannedDates .\n'
         'fw:It_DT_1 a backlog:Iteration ; backlog:belongsToLineage fw:L_Dated ; backlog:iterationStart "2026-11-01T00:00:00Z"^^xsd:dateTime ; backlog:hasState backlog:Done .\nfw:It_DT_2 a backlog:Iteration ; backlog:belongsToLineage fw:L_Dated ; backlog:iterationStart "2026-11-08T00:00:00Z"^^xsd:dateTime ; backlog:hasState backlog:InProgress .\n'
         'fw:Obj_DT a backlog:Objective ; backlog:belongsToLineage fw:L_Dated ; backlog:hasCheckpoint fw:CP_DT_Bare .\nfw:CP_DT_Bare a backlog:ObjectiveCheckpoint ; backlog:checkpointDate "2026-12-31T00:00:00Z"^^xsd:dateTime .\n', "PD_UNPLANNED"),
        ("an item cancelled with its reason and no record of the move", None, "no recorded move"),
        ("a stage mark that is no commit of the history, as a rebase leaves it", "MARK", "stage mark")]
ASSESS = ("backlog_lineage_steps", "assess", A, "--lineage", F + "L_StepProbe", "--fit-gap", "Read in the probe.", "--impact", "None: a scratch run.")
for label, plant, word in GAPS:
    base = open(A).read()
    if plant == "MARK":
        _m = re.search(r'(fw:Out_Scope_StepProbe backlog:closedAtCommit ")([0-9a-f]{40})"', base)
        open(A, "w").write(base.replace(_m.group(0), _m.group(1) + ("f" if _m.group(2)[0] != "f" else "e") + _m.group(2)[1:] + '"', 1) if _m else base)
    elif plant is None: open(A, "w").write(re.sub(r'(hasIdentifier "SPB-S2"[^\n]*hasState backlog:)Proposed', r"\1Cancelled", base, count=1) + '\nfw:ST_SPB_Two backlog:hasRationale "Withdrawn by hand in the probe." .\n')
    else: append("\n" + plant)
    planted = open(A).read(); t0 = _time.time()
    rc, out = tool(*ASSESS); dt = _time.time() - t0; now_ = open(A).read()
    expect("G: %s, planted by hand, is refused by the step that runs next, with the rule named, in %d s" % (label, dt),
           rc == 2 and "REFUSED" in out and word in out and "Assess" not in now_[len(planted):] and dt < 120, out[-500:])
    expect("G: after that refusal the register holds what it held before the step, plus the record of the refusal at the lineage level",
           now_.startswith(planted.rstrip("\n")) and now_[len(planted.rstrip("\n")):].count("a backlog:RefusedStep") == 1 and "backlog:caughtAtControlLevel backlog:CL_Lineage" in now_[len(planted.rstrip("\n")):], now_[-300:])
    if label.startswith("a base plan"):
        open(A, "w").write(planted)
        rc, out = SC("keep", A, "--level", "CL_Package", "--item", "fw:Pk_SPB_Plain")
        expect("G: the same gap kept by hand (backlog_step_check keep) is refused with the rule named, and the hand-written text is left for its author", rc == 2 and word in out and open(A).read() == planted, out[-400:])
    open(A, "w").write(base)
rc, out = tool(*ASSESS); _t = open(A).read()
expect("G: with nothing planted the same step is kept and leaves an approval of the lineage", rc == 0 and "approved:" in out and _t.count("backlog:approvesItem fw:L_StepProbe ; backlog:approvalOnControlLevel backlog:CL_Lineage") == 4, out[-400:])
commit("assessed")
rc, out = SC("approvals", A, "--lineage", "fw:L_StepProbe", "--strict")
expect("A6: the step renewed the approval of the lineage: every newest approval is current and the strict listing exits 0", rc == 0 and "STALE" not in out and len(re.findall(r"^CURRENT", out, re.M)) == 4, out)
# the urgency tool: the urgent item is recorded first, a gap is planted, the declaration is refused; without the gap it is kept
append('\nfw:ST_SPB_Urgent a backlog:Story ; backlog:hasIdentifier "SPB-U1" ; backlog:hasTitle "Urgent work of the probe"@en ; backlog:hasState backlog:Proposed ; backlog:memberOfContainer fw:Register .\n')
commit("urgent item"); base = open(A).read(); append("\n" + GAPS[0][1])
URG = ("backlog_urgency", "declare", A, "--lineage", F + "L_StepProbe", "--reason", "A planted urgency of the probe.", "--until", "2099-01-01T00:00:00Z", "--urgent", F + "ST_SPB_Urgent")
rc, out = tool(*URG)
expect("G: the urgency tool refuses its step over a gap planted beside it, with the rule named", rc == 2 and "dissolution" in out and "a backlog:UrgentInterruption" not in open(A).read(), out[-500:])
open(A, "w").write(base)
rc, out = tool(*URG)
expect("G: with nothing planted the urgency tool's step is kept and leaves an approval", rc == 0 and "approved:" in out and "a backlog:UrgentInterruption" in open(A).read(), out[-500:])
open(A, "w").write(base)
# the box tool's checkpoint, on a minimal open box of another scratch lineage (committed, so that only the checkpoint is judged)
append('\nfw:L_BoxLike a backlog:Lineage ; rdfs:label "A lineage with one open box"@en ; backlog:lineageOrdinal 9001 ; backlog:lineageArchived false ; backlog:hasLineageStatus backlog:LS_Opened ; backlog:memberOfContainer fw:Register .\n'
       'fw:It_BX_1 a backlog:Iteration ; backlog:hasIdentifier "BX-BOX-1" ; backlog:hasTitle "An open box"@en ; backlog:belongsToLineage fw:L_BoxLike ; backlog:hasState backlog:InProgress ; backlog:iterationStart "2026-11-30T00:00:00Z"^^xsd:dateTime ;\n    backlog:hasCapacity 3.0 .\n')
commit("an open box"); base = open(A).read()
BOX = lambda *a: tool("backlog_box_step", A, "--lineage", "fw:L_BoxLike", "--prefix", "BX", *a)
rc, out = BOX("act", "1", "X", "worked on the build")
expect("G: a checkpoint of the box tool with nothing planted is kept and leaves an approval of the box", rc == 0 and "approved:" in out and "backlog:approvesItem fw:It_BX_1 ; backlog:approvalOnControlLevel backlog:CL_Sprint" in open(A).read(), out[-500:])
open(A, "w").write(base); append("\n" + GAPS[0][1]); planted = open(A).read()
rc, out = BOX("act", "1", "X", "worked on the build")
expect("G: a checkpoint of the box tool is refused over a gap planted beside it, with the rule named, and the checkpoint is not kept", rc == 2 and "dissolution" in out and "a backlog:DailyCheckpoint" not in open(A).read(), out[-500:])
open(A, "w").write(base)
# ---- B (v1.5.0, defect CT-S22): a step of a box that writes records relies on the lineage's current approvals, as a step of a story does ----
import contextlib as _cl, importlib.util as _iu, io as _io
def box_guarded(toolfile, fn_text):
    """Runs the box tool's guarded step on the scratch register with FN_TEXT appended by the step; (kept?, what the tool printed)."""
    sp = _iu.spec_from_file_location("box_tool_%d" % len(os.listdir(D)), toolfile); bm = _iu.module_from_spec(sp); sp.loader.exec_module(bm)
    bm.BOX_LINEAGE = F + "L_BoxLike"
    said = _io.StringIO(); kept = True
    with _cl.redirect_stdout(said):
        try: bm.guarded(A, lambda: open(A, "a").write(fn_text))
        except SystemExit as e: kept = False; said.write(str(e))
    return kept, said.getvalue()
rc, out = BOX("act", "1", "X", "worked on the build"); commit("a checkpoint with its approval")
_bt = newest(T, "backlog_box_step", "py"); _b1 = open(A).read()
kept, out = box_guarded(_bt, '\nfw:L_BoxLike rdfs:comment "A note written by a step of the box."@en .\n')
expect("B1: with the lineage's approvals current a step of a box is judged by the shared step check and relies on them; the whole register is not checked again",
       kept and re.search(r"relied on \d+ current approval", out) is not None and "whole register is checked" not in out, out[-500:])
open(A, "w").write(_b1); kept, out = box_guarded(_bt, "\n" + GAPS[0][1])
expect("B2: relying on the approvals, a fault the step writes is refused with the rule named, and the register is put back", not kept and "dissolution" in out and open(A).read() == _b1, out[-500:])
open(A, "w").write(_b1); append('\nfw:It_BX_1 rdfs:comment "Changed after its approval."@en .\n'); commit("the box changed after its approval"); _b2 = open(A).read()
kept, out = box_guarded(_bt, '\nfw:L_BoxLike rdfs:comment "A note written by a step of the box."@en .\n')
expect("B3: with an approval of the lineage stale the step is judged by the whole check as before, and says why", kept and "the whole register is checked" in out and "stale" in out and "relied on" not in out, out[-500:])
open(A, "w").write(_b2); kept, out = box_guarded(_bt, "\n" + GAPS[0][1])
expect("B4: judged by the whole check, the same fault is refused", not kept and "dissolution" in out and open(A).read() == _b2, out[-500:])
_src = open(_bt).read(); _old = "rely, why = m.reliance(orig, URIRef(BOX_LINEAGE))"
expect("B5: the line that asks whether the approvals are current is in the tool", _src.count(_old) == 1)
_mut = os.path.join(D, "box_mutant.py"); open(_mut, "w").write(_src.replace(_old, "rely, why = (1, None)").replace("os.path.dirname(os.path.realpath(__file__))", repr(T)).replace("os.path.dirname(os.path.abspath(__file__))", repr(T)))
open(A, "w").write(_b2); kept, out = box_guarded(_mut, '\nfw:L_BoxLike rdfs:comment "A note written by a step of the box."@en .\n')
expect("B5: a copy of the tool that relies on a stale approval says it relied, so the case can fail", re.search(r"relied on \d+ current approval", out) is not None, out[-400:])
open(A, "w").write(base); commit("back to the base")

# ---- P: refused steps reach a decision ----
rc, out = SC("failures", A, "--lineage", "fw:L_StepProbe"); m = re.search(r"refused steps with no decision: (\d+) of (\d+)", out); n_ref = int(m.group(1)) if m else -1
expect("P1: the refused steps of the lineage are listed while no finding decides them", rc == 0 and n_ref >= 5 and m.group(1) == m.group(2) and "Refused_T_SPB_Seed_Build_" in out, out[-400:])
story_ref = sorted(str(r) for r in G().subjects(rdflib.RDF.type, BK.RefusedStep) if str(G().value(r, BK.refusalConcernsItem)) in (F + "ST_SPB_Seed", F + "T_SPB_Seed_Build", F + "T_SPB_Seed_Verification"))
_b = open(A).read()
rc, out = step("retrospect", A, "--story", "fw:ST_SPB_Seed", "--spec", spec_file({"findings": [{"key": "Asserted", "root_cause": "The evidence of the build task only asserted.", "remedy": "Evidence names the run that showed it.", "decides": ["fw:" + story_ref[0].split("#")[-1]]}]}))
expect("P2: a retrospective that leaves a refused step of its story undecided is refused and names them; nothing is written", rc == 2 and "no decision" in out and (len(story_ref) < 2 or story_ref[1].split("#")[-1] in out) and "a backlog:StoryRetrospective" not in open(A).read(), out[-400:])
open(A, "w").write(_b)
rc, out = step("retrospect", A, "--story", "fw:ST_SPB_Seed", "--spec", spec_file({"findings": [{"key": "CaughtAtTheStep", "root_cause": "Each planted fault of the story was caught by the step that wrote it; none reached the check of the lineage.", "remedy": "None: the controls fired where they stand.", "decides": "all"}]})); g = G()
ret = list(g.subjects(rdflib.RDF.type, BK.StoryRetrospective))
expect("P3: a retrospective that decides every refused step of its story is kept, and each is decided by its finding",
       rc == 0 and len(ret) == 1 and g.value(ret[0], BK.retrospectiveOfStory) == FW.ST_SPB_Seed and len(story_ref) >= 4 and all(any(True for _ in g.subjects(BK.decidesRefusedStep, rdflib.URIRef(r))) for r in story_ref), out[-400:])
rc, out = SC("failures", A, "--lineage", "fw:L_StepProbe"); m2 = re.search(r"refused steps with no decision: (\d+) of (\d+)", out)
expect("P4: the decided ones leave the list; those of the lineage's own steps stay until a decision", rc == 0 and m2 is not None and int(m2.group(1)) == n_ref - len(story_ref), out[-300:])
rc, lin = tool("backlog_validate", "--validate-lineage", "L_StepProbe", A)
expect("P5: with the approvals, the refusals and the retrospective the lineage's own records still validate with no violation", "0 Violation" in lin, lin[-400:])

# ---- R (v1.3.0): a step relies on the approvals below it ----
commit("retrospective held")
rc, out = step("plan", A, "--story", "fw:ST_SPB_Two", "--spec", spec_file(PLAN))
expect("R1: with every approval of the lineage current, a step says how many approvals it relied on and does not check the whole lineage again",
       rc == 0 and re.search(r"relied on \d+ current approval", out) is not None and "the whole lineage is checked" not in out and "relied on" in open(A).read().split("fw:Appr_ST_SPB_Two_Story_1")[-1], out[-400:])
commit("second story planned"); base = open(A).read()
# a refusal recorded late for the finished story: the record itself is whole; the fault is on the retrospective, which did not change and stands two links away
LATE = ('\nfw:Refused_ST_SPB_Seed_late a backlog:RefusedStep ; backlog:refusalConcernsItem fw:ST_SPB_Seed ; backlog:caughtAtControlLevel backlog:CL_Story ; backlog:refusedAt "2026-01-01T00:00:00Z"^^xsd:dateTime ;\n'
        '    backlog:refusedInStep "planted by the probe" ; backlog:belongsToLineage fw:L_StepProbe ; backlog:refusedByRule "planted" .\n')
append(LATE); planted = open(A).read()
KEEP = ("keep", A, "--level", "CL_Story", "--item", "fw:Refused_ST_SPB_Seed_late", "--lineage", "fw:L_StepProbe")
rc, out = SC(*KEEP)
expect("R2: a fault that shows only on an unchanged record two links from the change (the retrospective that no longer decides every refusal) is refused by the step that relies on approvals",
       rc == 2 and "STORY_RETRO_UNDECIDED" in out and "relied on" in out, out[-500:])
_sc = newest(T, "backlog_step_check", "py"); _src = open(_sc).read(); _old = "bad = focused(path, beside=lineage if rely > 0 else None, seen=seen)"
expect("R2: the line that makes the step look beside the change is in the tool", _src.count(_old) == 1)
_mut = os.path.join(D, "step_check_mutant.py"); open(_mut, "w").write(_src.replace(_old, "bad = focused(path, beside=None, seen=seen)").replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % T))
open(A, "w").write(planted); rc, out = sh(sys.executable, "-B", _mut, *KEEP)
expect("R2: a copy of the tool that relies on approvals and does not look beside the change keeps the faulty step, so the case can fail", rc == 0 and "kept:" in out, out[-400:])
open(A, "w").write(base)
append('\nfw:T_SPB_Seed_Build rdfs:comment "changed after its approval" .\n'); commit("a record changed after its approval")
append('\nfw:Find_SPB_Late a backlog:RetrospectiveFinding ; backlog:belongsToLineage fw:L_StepProbe ; backlog:hasFindingScope backlog:Scope_LineageLocal ; backlog:relatesToWorkItem fw:ST_SPB_Two ; backlog:hasRootCause "Planted by the probe." ; backlog:hasRemedy "None." .\n')
rc, out = SC("keep", A, "--level", "CL_Story", "--item", "fw:Find_SPB_Late", "--lineage", "fw:L_StepProbe")
expect("R3: with an approval of the lineage stale before the step, the step says so and checks the whole lineage as before", rc == 0 and "the whole lineage is checked: the approval" in out and "is stale" in out and "relied on" not in out, out[-400:])
commit("kept by hand")
rc, out = tool(*ASSESS)
expect("R4: a step on the level of the lineage checks the whole lineage", rc == 0 and "a step on the level of the lineage checks the whole lineage" in out, out[-400:])

# ---- U (v1.3.0, handover of an adopting session): a step is judged by what it adds; an interruption past its time box can be resolved and resumed ----
commit("assessed again"); rc, out = tool(*URG); commit("urgency declared"); _t = open(A).read()
_u = re.search(r"<([^>]+)> a backlog:UrgentInterruption|(fw:\S+) a backlog:UrgentInterruption", _t); UI = (_u.group(1) or F + _u.group(2).split(":", 1)[1]) if _u else ""
_t = _t.replace("2099-01-01T00:00:00Z", "2020-01-01T00:00:00Z"); _t = re.sub(r'(hasIdentifier "SPB-U1"[^\n]*hasState backlog:)\w+', r"\1Cancelled", _t, count=1)
open(A, "w").write(_t + '\nfw:ST_SPB_Urgent backlog:hasRationale "Withdrawn by hand in the probe." .\n'); commit("the interruption ran past its time box")
rc, out = tool("backlog_urgency", "resolve", A, "--interruption", UI)
expect("U1: an interruption that ran past its time box is resolved: the violation that stood before the step is named and not counted against it",
       rc == 0 and "stood in the register before this step" in out and "time box" in out and "urgencyResolvedAt" in open(A).read(), out[-600:])
commit("resolved"); rc, out = tool("backlog_urgency", "resume", A, "--interruption", UI, "--impact", "Nothing slipped: a scratch run.")
expect("U2: and resumed, which ends the violation", rc == 0 and "urgencyResumedAt" in open(A).read(), out[-600:])
# ---- V (v1.4.0, defect CT-S21, handover of an adopting session): the verifier is named in the specification; a container follows its members ----
commit("before the adoption")
append('\nfw:Register backlog:adoptsRuleSet backlog:RS_IndependentVerification ; backlog:ruleSetAdoptedAt "%s"^^xsd:dateTime .\n' % time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
commit("the register adopts independent verification")
rc, out = step("start", A, "--task", "fw:T_SPB_Two_Build")
commit("started"); _b = open(A).read()
rc, out = step("finish", A, "--task", "fw:T_SPB_Two_Build", "--spec", spec_file(GOOD))
expect("V2: in a register that adopted independent verification a finish that names no verifier is refused, with the rule named", rc == 2 and "G109" in out and "names no verifiedBy" in out, out[-500:])
rc, out = step("finish", A, "--task", "fw:T_SPB_Two_Build", "--spec", spec_file(dict(GOOD, verifier="fw:Run_SPB_0_Builder")))
expect("V3: a verifier that is the executor is refused, with the rule named", rc == 2 and "G109" in out and "named as verifier" in out, out[-500:])
rc, out = step("finish", A, "--task", "fw:T_SPB_Two_Build", "--spec", spec_file(dict(GOOD, verifier="fw:Exec_Nobody")))
expect("V4: a verifier that is not in the register is refused", rc == 2 and "is not in the register" in out, out[-300:])
_src = open(newest(T, "backlog_story_step", "py")).read(); _old = '    return " ; backlog:verifiedBy %s" % reg.q(vi)'
expect("V5: the line that writes the verifier is in the tool", _src.count(_old) == 1)
_keep = open(A).read(); _mut = os.path.join(D, "story_step_mutant.py"); open(_mut, "w").write(_src.replace(_old, '    return ""').replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % T))
rc, out = sh(sys.executable, "-B", _mut, "finish", A, "--task", "fw:T_SPB_Two_Build", "--spec", spec_file(dict(GOOD, verifier="fw:Exec_Verifier")))
expect("V5: a copy of the tool that drops the verifier is refused where the tool is kept, so the case can fail", rc == 2 and "names no verifiedBy" in out, out[-400:])
open(A, "w").write(_keep)
rc, out = step("finish", A, "--task", "fw:T_SPB_Two_Build", "--spec", spec_file(dict(GOOD, verifier="fw:Exec_Verifier"))); _t = open(A).read()
expect("V6: with a verifier named the finish is kept and the task names it, no record added by hand",
       rc == 0 and re.search(r"fw:T_SPB_Two_Build backlog:finishedAt [^\n]*backlog:verifiedBy fw:Exec_Verifier", _t) is not None, out[-500:])
commit("finished"); rc, out = step("start", A, "--task", "fw:T_SPB_Two_Verification"); commit("started the last task")
rc, out = step("complete", A, "--story", "fw:ST_SPB_Two", "--spec", spec_file(dict(DONE, observations=obs, verifier="fw:Exec_Verifier"))); _t = open(A).read()
expect("V7: the completion writes the verifier on the story and on its last task, which takes the story's",
       rc == 0 and re.search(r"fw:ST_SPB_Two backlog:finishedAt [^\n]*backlog:verifiedBy fw:Exec_Verifier", _t) is not None and re.search(r"fw:T_SPB_Two_Verification backlog:finishedAt [^\n]*backlog:verifiedBy fw:Exec_Verifier", _t) is not None, out[-600:])
_m = re.search(r"follows its members: InProgress -> (\w+)", out)
expect("V8: the completion of the last open story of a container moves the container's asserted state to the derived one (%s)" % (_m.group(1) if _m else "not moved"),
       rc == 0 and _m is not None and root_state() == _m.group(1) and _m.group(1) == "Done", out[-600:])
# ---- W (v1.6.0, CT-S30): a task that is not a build task changes no code, shapes or vocabulary ----
commit("before the file check")
_sp = _iu.spec_from_file_location("story_step_w", newest(T, "backlog_story_step", "py")); SM = _iu.module_from_spec(_sp); _sp.loader.exec_module(SM)
def files_check(task, mod=None):
    """Runs the story step's file check for TASK on the scratch register; (kept?, what it printed)."""
    m = mod or SM; said = _io.StringIO(); kept = True
    with _cl.redirect_stdout(said):
        try: m.check_task_files(m.Reg(A), rdflib.URIRef(F + task), GOOD)
        except SystemExit: kept = False
    return kept, said.getvalue()
_py = os.path.join(T, "backlog_written_in_analysis_v1_0_0.py")
open(_py, "w").write("# written while a task that is not a build task ran\n")
kept, out = files_check("T_SPB_Two_Verification")
expect("W1: a verification task with a .py file changed since it started (not committed) is refused, and the file is named", not kept and "not a build task" in out and "backlog_written_in_analysis_v1_0_0.py" in out, out[-400:])
commit("code committed during the verification task")
kept, out = files_check("T_SPB_Two_Verification")
expect("W2: the same file committed is still found (read from the history since the task started) and refused", not kept and "backlog_written_in_analysis_v1_0_0.py" in out, out[-400:])
kept, out = files_check("T_SPB_Two_Build")
expect("W3: a build task with the same change is kept", kept and "REFUSED" not in out, out[-400:])
os.remove(_py); sh("git", "revert", "--no-edit", "HEAD"); commit("evidence only")
_shp = os.path.join(P, "02-shacl-safeguards", os.path.basename(newest(os.path.join(P, "02-shacl-safeguards"), "backlog_shacl", "ttl")))
open(_shp, "a").write("\n# touched\n"); kept, out = files_check("T_SPB_Two_Verification")
expect("W4: a shapes file changed during a verification task is refused", not kept and "backlog_shacl" in out, out[-400:])
sh("git", "checkout", "--", _shp)
_log_ok = os.path.join(T, "notes_v1_0_0.md"); open(_log_ok, "w").write("a note\n"); append('\nfw:T_SPB_Two_Verification rdfs:comment "a note"@en .\n')
kept, out = files_check("T_SPB_Two_Verification")
expect("W5: a code file added and taken out again is no change; the register and a note changed during the task are kept", kept and "REFUSED" not in out, out[-400:])
os.remove(_log_ok)
_src = open(newest(T, "backlog_story_step", "py")).read(); _old = "    check_task_files(reg, task, spec)\n"
expect("W6: the finish of every task calls the check", _src.count(_old) == 1)
_mutp = os.path.join(D, "story_step_w_mutant.py"); open(_mutp, "w").write(_src.replace("FORBIDDEN_IN_NON_BUILD.search(os.path.basename(f))", "False").replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % T))
_sp = _iu.spec_from_file_location("story_step_w_mut", _mutp); MM = _iu.module_from_spec(_sp); _sp.loader.exec_module(MM)
open(_py, "w").write("# again\n"); kept, out = files_check("T_SPB_Two_Verification", MM); os.remove(_py)
expect("W6: a copy of the tool that does not judge the files keeps the change, so the case can fail", kept, out[-400:])
_py = os.path.join(T, "backlog_built_beside_v1_0_0.py"); open(_py, "w").write("# another story's build\n"); commit("another story built beside the task\n\nWork-Item: ST_SPB_Other")
kept, out = files_check("T_SPB_Two_Verification")
expect("W8: a code file committed for another story (its Work-Item line names that story) is that story's work and is left out", kept and "REFUSED" not in out, out[-400:])
open(_py, "a").write("# this story's build\n"); commit("this story's code, in its verification task\n\nWork-Item: ST_SPB_Two")
kept, out = files_check("T_SPB_Two_Verification")
expect("W8: the same file committed again naming this story is refused", not kept and "backlog_built_beside_v1_0_0.py" in out, out[-400:])
# ---- X (v1.7.0, CT-S33): the check counts from the commit that recorded the task's start; a task that is not a build starts only with its code committed ----
commit("before the start-commit cases"); _x = open(A).read()
_xpy = os.path.join(T, "backlog_built_before_the_start_v1_0_0.py"); open(_xpy, "w").write("# the work of the task before\n")
append('\nfw:ST_SPB_Two backlog:decomposesInto fw:T_SPB_X .\nfw:T_SPB_X backlog:hasTaskType backlog:Task_Verification .\nfw:T_SPB_X backlog:startedAt "%s"^^xsd:dateTime .\n' % time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
time.sleep(2); commit("the build of the task before, committed with the start of the verification\n\nWork-Item: ST_SPB_Two")
kept, out = files_check("T_SPB_X")
expect("X1: the work of the task before, committed in the commit that recorded the start, is not the task's change", kept and "REFUSED" not in out, out[-400:])
_src = open(newest(T, "backlog_story_step", "py")).read(); _old = 'started="%s backlog:startedAt" % reg.q(task)'
expect("X2: the line that makes the check count from the commit of the start is in the tool", _src.count(_old) == 1)
_mutx = os.path.join(D, "story_step_x_mutant.py"); open(_mutx, "w").write(_src.replace(_old, "started=None").replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % T))
_sp = _iu.spec_from_file_location("story_step_x_mut", _mutx); MX = _iu.module_from_spec(_sp); _sp.loader.exec_module(MX)
kept, out = files_check("T_SPB_X", MX)
expect("X2: a copy of the tool that counts from the time of the start refuses that right work, so the case can fail", not kept and "backlog_built_before_the_start_v1_0_0.py" in out, out[-400:])
open(_xpy, "a").write("# changed during the verification\n"); commit("code changed during the verification\n\nWork-Item: ST_SPB_Two")
kept, out = files_check("T_SPB_X")
expect("X3: code changed in a later commit is refused as before", not kept and "backlog_built_before_the_start_v1_0_0.py" in out, out[-400:])
_zpy = os.path.join(T, "backlog_written_after_a_clean_start_v1_0_0.py"); open(_zpy, "w").write("# written after the start\n")
append('\n# ---- fw:T_SPB_Z made ready and started: backlog_story_step 1.4.0 ----\nfw:ST_SPB_Two backlog:decomposesInto fw:T_SPB_Z .\nfw:T_SPB_Z backlog:hasTaskType backlog:Task_Verification .\nfw:T_SPB_Z backlog:startedAt "%s"^^xsd:dateTime .\n' % time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
time.sleep(2); commit("a start by this version, committed with code written after it\n\nWork-Item: ST_SPB_Two")
kept, out = files_check("T_SPB_Z")
expect("X5: for a start written by this version (which refuses uncommitted code), code in the commit of the start is the task's and is refused", not kept and "backlog_written_after_a_clean_start_v1_0_0.py" in out, out[-400:])
kept, out = files_check("T_SPB_X")
expect("X5: for a start written by an older version the step says what it could not judge", "older than 1.4.0" in out, out[-400:])
os.remove(_zpy); commit("the code written after the start taken out")
append('\nfw:T_SPB_Y a backlog:ExecutionTask ; backlog:hasState backlog:Refined ; backlog:hasTaskType backlog:Task_Verification ; backlog:belongsToLineage fw:L_StepProbe .\nfw:ST_SPB_Two backlog:decomposesInto fw:T_SPB_Y .\n')
commit("a verification task waits"); open(_xpy, "a").write("# not yet committed\n"); _y = open(A).read()
rc, out = step("start", A, "--task", "fw:T_SPB_Y")
expect("X4: a task that is not a build is not started while code is uncommitted, and the files are named", rc == 2 and "uncommitted" in out and "backlog_built_before_the_start_v1_0_0.py" in out and "fw:T_SPB_Y backlog:startedAt" not in open(A).read(), out[-400:])
open(A, "w").write(_x); os.remove(_xpy); commit("back before the start-commit cases")
_out = tempfile.mkdtemp(prefix="story_step_nogit_")
expect("W7: outside a git working clone the files are not read, and the step says so rather than refusing", SM.changed_since(_out, "2020-01-01T00:00:00Z") is None)
shutil.rmtree(_out)
shutil.rmtree(D)
# v1.5.1 (CT-S27): the help tells an adopter which files of a release come together (read from the tool beside this probe)
_help = open(newest(os.path.dirname(os.path.abspath(__file__)), "backlog_story_step", "py")).read()
expect("H: the help says that the validator, the shapes, the vocabulary (T-Box) and the reference register (A-Box) of one release are copied together, and that a newer validator alone applies no newer rule",
       all(w in _help for w in ("the validator, the shapes, the vocabulary (T-Box) and the reference", "A newer validator alone applies no newer rule", "Release 5.5.35")))
print("VERDICT: " + ("PASS -- %d expectations hold" % COUNT[0] if not bad else "FAIL -- " + "; ".join(bad)))
sys.exit(1 if bad else 0)
