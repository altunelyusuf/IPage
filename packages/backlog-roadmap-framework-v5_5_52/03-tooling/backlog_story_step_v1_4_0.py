#!/usr/bin/env python3
"""backlog_story_step v1.4.0 -- the steps of a story in a lineage that commits its work task by task (Owner ruling G256, 2026-11-29).

A lineage whose record says hasExecutionCadence Cadence_TaskByTask holds no iteration: a story is planned into its tasks, the tasks are started and
finished one by one, and the story is finished when its tasks are. This tool writes the records of each of those steps, and it checks the records
it has written, with the validator's focused check and then the check of the lineage's own records, BEFORE it keeps them: a step whose records break a rule is refused and the register is left as
it was. The obligations are those of any story and task (grooming, readiness, planning before work, typed tasks, the Definition of Done, evidence,
every move recorded); only the iteration is absent.

  backlog_story_step.py plan     REGISTER --story IRI --spec SPEC.json
        SPEC: {"dod": "fw:DoD_X", "refinement": "what the grooming looked at and found",
               "no_concern": "why no design concern applies"   (or the story already declares its concerns),
               "tasks": [{"key": "Design", "type": "Task_DesignDefinition"}, {"key": "Build", "type": "Task_Implementation"}, ...]}
        The task types are read from the register: a type is an individual of class TaskType there (the framework's own register declares the standard ones;
        an adopting register declares those it uses), and a type that is not in the register is refused.
        Writes the grooming of the story and its readiness, the planning event that names the tasks and no iteration, and each task (Refined: it waits for its start).
  backlog_story_step.py start    REGISTER --task IRI
        Records the readiness of the task, makes it ready and starts it (and starts the story with its first task).
  backlog_story_step.py finish   REGISTER --task IRI --spec SPEC.json
        SPEC: {"artifact": "path", "tool": "name and version", "method": "what was run and what it showed", "test_id": "...", "test_spec": "path"}
        Records the evidence of the task and its harness (the "harness" text, or the method when none is given) and finishes it.
        "verifier": "fw:Some_Executor" (v1.2.0) names who checked the task and is written on it (verifiedBy). A register or a lineage that adopted independent
        verification (RS_IndependentVerification, G109) asks it of every finished task and story; a verifier that is the executor, inside it or over it is refused.
  backlog_story_step.py complete REGISTER --story IRI --spec SPEC.json
        SPEC: the same keys for the story's own evidence, plus "harness": "what the harness is and what it holds", "demo": {"shown": "...", "result": "passes"},
              "last_task": {the finish keys of the one task still in progress}, and, for every objective the story can move,
              "observations": [{"objective": "fw:Obj_X", "value": 0, "method": "how it was counted"}].
        A story is Done in the step its last task is (G148): this step finishes that task and the story together, and `finish` refuses the last open task.
        The objectives meant are those that name this story as able to move them (metricMovableBy); an objective only another story moves asks nothing here.
        "verifier" (v1.2.0) names who checked the story; "last_task" may name its own, and takes the story's when it names none.
  retrospect REGISTER --story IRI --spec FILE
        The retrospective of a finished story (v1.1.0): the controls that fired and those that did not are judged, and each lesson is decided by a finding.
        FILE: {"findings": [{"key": "Name", "root_cause": "...", "remedy": "...", "scope": "LineageLocal|Methodology", "decides": ["fw:Refused_...", ...]}]}.
        Every step of the story or of its tasks that was refused is decided by a finding ("decides"; "all" for every one not yet decided), or the step is
        refused and lists them. A re-score is not made here: a finding says it is needed, and the planning that follows makes it and names the finding.
v1.1.0 (Lineage 36, stories CT-S2 and CT-S8): the step's own control is the shared one (backlog_step_check). A step that passes leaves an approval of the task
or the story on its level, with a digest of its statements, relying on the approvals of the tasks below; a step that is refused leaves a record of the refusal
with the rule and the level, in the register as it was before the step.
v1.2.0 (Lineage 36, defect CT-S21, from a handover of an adopting session): (1) the specification of `finish` and `complete` takes a verifier. (2) A container
of the story that asserts a state follows its members: when the step that starts or completes a story would leave the asserted state different from the derived
one, and the shapes' own rule would refuse the difference, the step moves the asserted state. Both the derivation and the rule are read from the shapes file
beside the tools, not written again here. (3) The help says where the task types are read, which objectives need a reading and which shapes the records need.
The records of a step are checked by the validator and the shapes that stand beside this tool, and are meant to be read with those or later ones: a planning
event of a lineage run task by task names no iteration, which is right from shapes 1.234.0 (ruling G256) and refused by shapes before it.
v1.2.1 (CT-S27, handover of 2026-12-02): copy four files of ONE release together: the validator, the shapes, the vocabulary (T-Box) and the reference
register (A-Box). A newer validator alone applies no newer rule, because the rules live in the shapes, and the shapes read the ontology files of their own
release. Release 5.5.35 (shapes 1.235.0) is the earliest that holds the task-by-task rule (G256) without the rule that every step stores an approval (shapes 1.236.0).
v1.3.0 (CT-S30, gap found by the review of the closure report of Lineage 36): a task that is not a build task (its type is not
Task_Implementation) changes no code, shapes or vocabulary. `finish` reads the package files changed since the task started (those its own commits since its startedAt
named and that still differ from the start, and the uncommitted ones) and refuses, with a recorded refusal naming the files, when one of them is a .py or .sh file or a .ttl file of shapes (shacl) or
vocabulary (tbox). The register, evidence and other records stay allowed.
A commit that names its work items (Work-Item lines) and none of this task or its story is another story's work, done beside it, and is left out. Outside a git working clone the step says so and goes on.
v1.4.0 (CT-S33, found by the verification of CT-S30): the check counts from the commit that recorded the task's start, not from the last commit
before its time (searched in every version of the register, so a renamed register is no start). A start by this version refuses uncommitted code,
so everything in the commit of its start and after it is the task's; for a task started by an older version the work of the task before may share
the commit of the start, so that commit is not judged, and the step says so. And the start of a task that is not a build is
refused while code, shapes or vocabulary are uncommitted, naming them, so that the work of the task before is committed before the next task starts.
Every step: --dry-run prints the records and writes nothing. Exit 0 kept, 2 refused.
Refusals before anything is written: the lineage is not task by task; the story or task is not in the register or not in the state the step
starts from; the lineage adopted RS_PlanBeforeStart and has no kick-off; the Definition of Done is not in the register.
"""
import argparse, datetime, glob, importlib.util, json, os, re, subprocess, sys
import rdflib
from rdflib import URIRef, Namespace, RDF

B = Namespace("http://example.org/backlog#")
HERE = os.path.dirname(os.path.abspath(__file__))
SH = Namespace("http://www.w3.org/ns/shacl#")
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
esc = lambda t: str(t).replace("\\", "\\\\").replace('"', '\\"')
_t = [datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)]


def tick():
    """Each record gets its own second, in the order written, so the recorded order is the real one."""
    _t[0] += datetime.timedelta(seconds=1)
    return '"%s"^^xsd:dateTime' % _t[0].strftime("%Y-%m-%dT%H:%M:%SZ")


CTX = {}   # what the running step is about, once known: a refusal after that point is recorded (v1.1.0)


def step_check():
    p = sorted(glob.glob(os.path.join(HERE, "backlog_step_check_v*.py")), key=sv)[-1]
    sp = importlib.util.spec_from_file_location("backlog_step_check_mod", p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m


def refuse(msg):
    print("REFUSED: " + msg)
    if CTX and not CTX.get("dry"):
        name = step_check().record_refusal(CTX["path"], CTX["item"], CTX["level"], [msg], CTX["step"], CTX.get("lineage"))
        if name: print("  recorded as %s" % name)
    sys.exit(2)


class Reg:
    def __init__(self, path):
        if not os.path.isfile(path): refuse("no such file: " + path)
        self.path, self.text = path, open(path).read()
        self.g = rdflib.Graph(); self.g.parse(data=self.text, format="turtle")
        self.ns = dict((k, str(v)) for k, v in self.g.namespaces())

    def q(self, iri):
        """The prefixed name the register itself uses for a full IRI."""
        iri = str(iri)
        for k, v in sorted(self.ns.items(), key=lambda kv: -len(kv[1])):
            if k and iri.startswith(v) and re.fullmatch(r"[A-Za-z0-9_\-]+", iri[len(v):]): return "%s:%s" % (k, iri[len(v):])
        return "<%s>" % iri

    def iri(self, name):
        if name.startswith("http"): return URIRef(name)
        k, _, loc = name.partition(":")
        if k not in self.ns: refuse('the register binds no prefix "%s:"' % k)
        return URIRef(self.ns[k] + loc)

    def state(self, s):
        st = list(self.g.objects(s, B.hasState))
        return str(st[0]).split("#")[-1] if len(st) == 1 else None

    def lineage_of(self, s):
        ls = list(self.g.objects(s, B.belongsToLineage))
        if len(ls) != 1: refuse("%s belongs to no lineage, or to several" % self.q(s))
        if (ls[0], B.hasExecutionCadence, B.Cadence_TaskByTask) not in self.g:
            refuse("the lineage %s does not commit its work task by task (hasExecutionCadence Cadence_TaskByTask); its steps are written by the box tool" % self.q(ls[0]))
        return ls[0]

    def set_state(self, s, old, new):
        """Changes the one hasState of the subject's own record; nothing else of a committed record is touched."""
        qn = re.escape(self.q(s)); full = re.escape("<%s>" % s)
        pat = re.compile(r"^(?:%s|%s) [^\n]*\n(?:[ \t][^\n]*\n)*" % (qn, full), re.M)
        hits = [m for m in pat.finditer(self.text) if "backlog:hasState backlog:%s" % old in m.group(0)]
        if len(hits) != 1: refuse("the record of %s does not hold exactly one state %s to move from" % (self.q(s), old))
        m = hits[0]
        self.text = self.text[:m.start()] + m.group(0).replace("backlog:hasState backlog:%s" % old, "backlog:hasState backlog:%s" % new, 1) + self.text[m.end():]


def lineage_in_progress(reg, L):
    """The lineage's own status line follows its first started work (a status below InProgress with started work is refused by the register)."""
    cur = reg.g.value(L, B.hasLineageStatus)
    if cur is None or str(cur).endswith("#LS_InProgress"): return
    qn = re.escape(reg.q(L)); old = str(cur).split("#")[-1]
    pat = re.compile(r"^%s a backlog:Lineage [^\n]*\n(?:[ \t][^\n]*\n)*" % qn, re.M)
    hits = [m for m in pat.finditer(reg.text) if "backlog:hasLineageStatus backlog:%s" % old in m.group(0)]
    if len(hits) != 1: refuse("the record of the lineage %s does not hold exactly one status %s to move from" % (reg.q(L), old))
    m = hits[0]
    reg.text = reg.text[:m.start()] + m.group(0).replace("backlog:hasLineageStatus backlog:%s" % old, "backlog:hasLineageStatus backlog:LS_InProgress", 1) + reg.text[m.end():]


def names(reg, story):
    """ST_<KEY>_<Name> gives the key and the name every record of the story is called after."""
    loc = str(story).rsplit("#", 1)[-1].rsplit("/", 1)[-1]
    m = re.fullmatch(r"ST_([A-Za-z0-9]+)_(.+)", loc)
    if not m: refuse("the story %s is not named ST_<KEY>_<Name>" % loc)
    pfx = reg.q(story).split(":")[0]
    return pfx, m.group(1), m.group(2)


def move(pfx, item_q, item_loc, transition, note=None):
    n = "%s:Ev1_%s_%s" % (pfx, item_loc, transition)
    return n, ('%s a backlog:TransitionEvent ; backlog:transitionedItem %s ; backlog:viaTransition backlog:%s ; backlog:transitionedAt %s ; backlog:transitionedBy backlog:Builder%s .\n'
               % (n, item_q, transition, tick(), (' ; backlog:hasTransitionNote "%s"' % esc(note)) if note else ""))


READY = [("AC", "The acceptance criterion reads as a test"), ("Dep", "Nothing it depends on is open"), ("Input", "Its inputs are at hand"), ("Size", "It is small enough to finish")]


def readiness(pfx, name, target_q, label):
    ks = ["%s:K_%s_%s" % (pfx, name, k) for k, _ in READY]
    o = "".join('%s a backlog:ReadinessCriterion ; rdfs:label "%s"@en ; backlog:criterionMet true .\n' % (kn, lab) for kn, (_, lab) in zip(ks, READY))
    return o + '%s:Chk_%s a backlog:ReadinessCheck ; rdfs:label "%s"@en ;\n    backlog:checksReadinessOf %s ; backlog:readinessCheckedAt %s ;\n    backlog:hasReadinessCriterion %s .\n' % (pfx, name, esc(label), target_q, tick(), " , ".join(ks))


def evidence(pfx, name, lq, ac_q, spec, label):
    for k in ("artifact", "tool", "method"):
        if not spec.get(k): refuse('the specification gives no "%s" for the evidence' % k)
    art = spec["artifact"]
    return ('%s:%s a backlog:TestEvidence ; rdfs:label "%s"@en ; backlog:belongsToLineage %s ;\n    backlog:attestsCriterion %s ; backlog:evidenceVerified true ; backlog:verifiedAt %s ;\n'
            '    backlog:verifiedByTool "%s" ; backlog:hasVerificationMethod "%s" ;\n    backlog:satisfiedByArtifact "%s" ; backlog:hasTestId "%s" ; backlog:hasTestSpec "%s" .\n'
            % (pfx, name, esc(label), lq, ac_q, tick(), esc(spec["tool"]), esc(spec["method"]), esc(art), esc(spec.get("test_id", name)), esc(spec.get("test_spec", art))))


def verifier_of(reg, spec, default=None):
    """v1.2.0: who checked the work, named in the specification; the link is written on the item, and its independence is judged by the step's check (G109)."""
    v = spec.get("verifier") or default
    if not v: return ""
    vi = reg.iri(v)
    if (vi, None, None) not in reg.g: refuse("the verifier %s is not in the register" % v)
    return " ; backlog:verifiedBy %s" % reg.q(vi)


SHNS = Namespace("http://www.w3.org/ns/shacl#")


def containers_follow(reg, story, o):
    """v1.2.0: a container of the story that asserts a state asserts the one derived from its members. The derivation (ContainerStateRule) and the rule that refuses a
    difference are read from the shapes file and run on the register as the step leaves it; where the rule would refuse, the asserted state is moved. Returns a note."""
    conts = [c for c in reg.g.objects(story, B.memberOfContainer) if reg.g.value(c, B.hasState) is not None]
    spath = os.environ.get("BACKLOG_VALIDATE_SHAPES") or (sorted(glob.glob(os.path.join(HERE, "..", "02-shacl-safeguards", "backlog_shacl_v*.ttl")), key=sv) or [None])[-1]
    if not conts or not spath: return ""
    sg = rdflib.Graph(); sg.parse(spath, format="turtle")
    rules = [str(sg.value(r, SHNS.construct)) for r in sg.objects(B.ContainerStateRule, SHNS.rule) if sg.value(r, SHNS.construct) is not None]
    sel = [str(sg.value(c, SHNS.select)) for c, m in sg.subject_objects(SHNS.message) if str(m).startswith("L1: a container's asserted state disagrees") and sg.value(c, SHNS.select) is not None]
    if not rules or len(sel) != 1: return ""
    g = rdflib.Graph(); g.parse(data=reg.text + o, format="turtle"); pre = "PREFIX backlog: <%s>\n" % B; note = ""
    for c in conts:
        me = "<%s>" % c
        derived = {t[2] for q in rules for t in g.query(pre + q.replace("$this", me)) if t[1] == B.derivedState}
        if len(derived) != 1: continue
        d = derived.pop(); old = g.value(c, B.hasState)
        if d == old: continue
        g.add((c, B.derivedState, d))
        refused = any(True for _ in g.query(pre + sel[0].replace("SELECT $this", "SELECT *", 1).replace("$this", me)))
        g.remove((c, B.derivedState, d))
        if not refused: continue
        # the container's own record holds the state, as a statement of the register's usual form or as one line of full names
        qn = re.escape(reg.q(c)); ol, nl = str(old).rsplit("#", 1)[-1], str(d).rsplit("#", 1)[-1]
        blocks = [m for m in re.finditer(r"^(?:%s|%s) [^\n]*\n(?:[ \t][^\n]*\n)*" % (qn, re.escape(me)), reg.text, re.M) if "backlog:hasState backlog:%s" % ol in m.group(0)]
        line = "%s <%s> <%s> ." % (me, B.hasState, old)
        if len(blocks) == 1: reg.set_state(c, ol, nl)
        elif not blocks and reg.text.count(line) == 1: reg.text = reg.text.replace(line, "%s <%s> <%s> ." % (me, B.hasState, d))
        else:
            print("  the container %s asserts %s and its members derive %s; its record was not found in a form this step can move, so it is left as it is" % (reg.q(c), ol, nl)); continue
        note += "# the container %s asserts %s, the state derived from its members (it asserted %s)\n" % (reg.q(c), str(d).rsplit("#", 1)[-1], str(old).rsplit("#", 1)[-1])
        print("  the container %s follows its members: %s -> %s" % (reg.q(c), str(old).rsplit("#", 1)[-1], str(d).rsplit("#", 1)[-1]))
    return note


def checked_write(reg, new_text, dry, L=None, items=(), control="the focused check of the records of the step, and the check of the lineage"):
    """The step's own control (backlog_step_check): the records are written, the focused check reads what changed, the lineage is checked; a violation puts the
    register back and is recorded, a pass leaves an approval of each item of the step."""
    if dry: print(new_text[len(reg.text):] if new_text.startswith(reg.text) else new_text[-4000:]); return
    try: rdflib.Graph().parse(data=new_text, format="turtle")
    except Exception as e: refuse("the records of the step do not parse: %s" % str(e)[:300])
    before = open(reg.path).read()
    open(reg.path, "w").write(new_text)
    step_check().keep_step(reg.path, before, CTX.get("level", "CL_Story"), "%s: %s" % (CTX.get("step", "backlog_story_step"), control), list(items), L, step=CTX.get("step", "backlog_story_step"))


def cmd_plan(reg, a):
    story = reg.iri(a.story); L = reg.lineage_of(story); lq, sq = reg.q(L), reg.q(story)
    CTX.update(path=reg.path, item=story, level="CL_Story", lineage=L, step="backlog_story_step plan", dry=a.dry_run)
    spec = json.load(open(a.spec)); pfx, K, N = names(reg, story)
    if reg.state(story) != "Proposed": refuse("the story is %s; a story is planned from Proposed" % reg.state(story))
    if (L, B.adoptsRuleSet, B.RS_PlanBeforeStart) in reg.g and not any(True for _ in reg.g.subjects(B.kicksOffLineage, L)):
        refuse("the lineage adopted RS_PlanBeforeStart and has no kick-off; record the plan step first (backlog_lineage_steps plan)")
    if not spec.get("dod"): refuse('the specification names no Definition of Done ("dod")')
    dod = reg.iri(spec["dod"])
    if (dod, RDF.type, B.DefinitionOfDone) not in reg.g: refuse("the Definition of Done %s is not in the register; it is written for the lineage before its first story is planned" % spec["dod"])
    tasks = spec.get("tasks") or []
    if not tasks: refuse("the specification names no task; with no iteration the tasks are the whole commitment")
    for t in tasks:
        if (reg.iri("backlog:" + t["type"]), RDF.type, B.TaskType) not in reg.g: refuse("%s is not a task type of the register" % t["type"])
        if (reg.iri("%s:T_%s_%s_%s" % (pfx, K, N, t["key"])), None, None) in reg.g: refuse("the task T_%s_%s_%s is already in the register" % (K, N, t["key"]))
    if not spec.get("refinement"): refuse('the specification does not say what the grooming looked at ("refinement")')
    declared = any(True for p in reg.g.predicates(story) if "oncern" in str(p))
    if not declared and not spec.get("no_concern"): refuse('the story declares no design concern and the specification gives no "no_concern" statement')
    sloc = "ST_%s_%s" % (K, N); o = "\n# ---- %s planned into its tasks (task by task, G256): backlog_story_step 1.4.0 ----\n" % sq
    o += '%s:Ref_%s_%s a backlog:RefinementEvent ; backlog:hasWorkKind backlog:WorkKind_Preparation ; backlog:refines %s ; backlog:refinedAt %s ; backlog:refinedBy backlog:Builder ;\n    backlog:hasRefinementOutcome "%s" .\n' % (pfx, K, N, sq, tick(), esc(spec["refinement"]))
    o += move(pfx, sq, sloc, "T_Refine", "Groomed and made ready for its tasks.")[1]
    o += readiness(pfx, "%s_%s" % (K, N), sq, "Readiness of the story %s" % N)
    tq = ["%s:T_%s_%s_%s" % (pfx, K, N, t["key"]) for t in tasks]
    o += '%s:Plan_%s_%s a backlog:PlanningEvent ; rdfs:label "Story %s planned into its tasks"@en ;\n    backlog:plansItem %s ; backlog:plannedAt %s ; backlog:plannedBy backlog:Builder ; backlog:producesTask %s .\n' % (pfx, K, N, N, sq, tick(), " , ".join(tq))
    for t, q in zip(tasks, tq):
        loc = q.split(":", 1)[1]
        o += ('%s a backlog:ExecutionTask ; backlog:hasIdentifier "%s" ; backlog:hasState backlog:Refined ;\n    backlog:hasTaskType backlog:%s ; backlog:responsible %s ; backlog:appliesDefinitionOfDone %s ; backlog:belongsToLineage %s ;\n    backlog:hasExecutionModality backlog:Mode_Automated .\n'
              % (q, loc.replace("_", "-").upper(), t["type"], reg.q(next(iter(reg.g.objects(story, B.responsible)), B.Builder)), reg.q(dod), lq))
        o += move(pfx, q, loc, "T_Decompose")[1]
    o += "%s backlog:decomposesInto %s ; backlog:appliesDefinitionOfDone %s%s .\n" % (sq, " , ".join(tq), reg.q(dod), "" if declared else ' ; backlog:hasNoApplicableConcern "%s"' % esc(spec["no_concern"]))
    reg.set_state(story, "Proposed", "Ready")
    checked_write(reg, reg.text + o, a.dry_run, L, [(story, "CL_Story")])
    print("planned %s into %d task(s), no iteration" % (sq, len(tasks)))


def story_of(reg, task):
    ps = list(reg.g.subjects(B.decomposesInto, task))
    if len(ps) != 1: refuse("the task %s is the task of no story, or of several" % reg.q(task))
    return ps[0]


def cmd_start(reg, a):
    task = reg.iri(a.task); L = reg.lineage_of(task); story = story_of(reg, task); tq = reg.q(task); pfx, K, N = names(reg, story)
    CTX.update(path=reg.path, item=task, level="CL_Task", lineage=L, step="backlog_story_step start", dry=a.dry_run)
    if reg.state(task) != "Refined": refuse("the task is %s; a planned task waits in Refined and is made ready and started in one step" % reg.state(task))
    if reg.g.value(task, B.hasTaskType) != B.Task_Implementation:     # v1.4.0 (CT-S33): the work of the task before is committed before this one starts
        root = os.path.dirname(os.path.dirname(os.path.abspath(reg.path)))
        if subprocess.run(["git", "-C", root, "rev-parse"], capture_output=True).returncode == 0:
            bad = [f for f in uncommitted(root) if FORBIDDEN_IN_NON_BUILD.search(os.path.basename(f))]
            if bad: refuse("the task %s is a %s task, not a build task, and code, shapes or vocabulary are uncommitted: %s; commit the work of the task before, then start this one"
                           % (tq, reg.q(reg.g.value(task, B.hasTaskType)), ", ".join(bad)))
    key = tq.split(":", 1)[1][len("T_%s_%s_" % (K, N)):]
    o = "\n# ---- %s made ready and started: backlog_story_step 1.4.0 ----\n" % tq
    o += readiness(pfx, "%s_T_%s_%s" % (K, N, key), tq, "Readiness of the task %s of story %s" % (key, N))
    o += move(pfx, tq, tq.split(":", 1)[1], "T_RefinedToReady")[1]
    ev, rec = move(pfx, tq, tq.split(":", 1)[1], "T_Start"); o += rec
    when = re.search(r'transitionedAt ("[^"]+"\^\^xsd:dateTime)', rec).group(1)
    o += "%s backlog:startedAt %s .\n" % (tq, when)
    reg.set_state(task, "Refined", "InProgress")
    also = []   # a start that moves the story or the lineage's status changes their statements: they are approved again with the task
    if reg.state(story) == "Ready": also.append((story, "CL_Story"))
    if not str(reg.g.value(L, B.hasLineageStatus) or "").endswith("#LS_InProgress"): also.append((L, "CL_Lineage"))
    if reg.state(story) == "Ready":
        ev, rec = move(pfx, reg.q(story), "ST_%s_%s" % (K, N), "T_Start"); o += rec
        o += "%s backlog:startedAt %s .\n" % (reg.q(story), re.search(r'transitionedAt ("[^"]+"\^\^xsd:dateTime)', rec).group(1))
        reg.set_state(story, "Ready", "InProgress")
        o += containers_follow(reg, story, o)
    elif reg.state(story) != "InProgress": refuse("the story of the task is %s; its tasks start when it is Ready or InProgress" % reg.state(story))
    lineage_in_progress(reg, L)
    checked_write(reg, reg.text + o, a.dry_run, L, [(task, "CL_Task")] + also)
    print("started %s" % tq)


def ac_of(reg, story):
    acs = list(reg.g.objects(story, B.hasAcceptanceCriterion))
    if not acs: refuse("the story has no acceptance criterion for the evidence to attest")
    return reg.q(acs[0])


def cmd_finish(reg, a):
    task = reg.iri(a.task); L = reg.lineage_of(task); story = story_of(reg, task); tq = reg.q(task); pfx, K, N = names(reg, story)
    CTX.update(path=reg.path, item=task, level="CL_Task", lineage=L, step="backlog_story_step finish", dry=a.dry_run)
    if reg.state(task) != "InProgress": refuse("the task is %s; a task is finished from InProgress" % reg.state(task))
    others = [t for t in reg.g.objects(story, B.decomposesInto) if t != task and reg.state(t) not in ("Done", "Cancelled")]
    if not others: refuse("this is the last open task of its story: a story is Done in the step its last task is (G148). Use `complete`, which records the evidence of this task and of the story together")
    spec = json.load(open(a.spec))
    o = finish_records(reg, task, story, L, spec)
    checked_write(reg, reg.text + o, a.dry_run, L, [(task, "CL_Task")])
    print("finished %s" % tq)


FORBIDDEN_IN_NON_BUILD = re.compile(r"\.(py|sh)$|(shacl|tbox)[^/]*\.ttl$")


NOTE = []   # what the last call of changed_since could not judge (v1.4.0)


def changed_since(root, since, mine=(), started=None, register=None):
    """The package files the clone itself changed since a task started and that still differ from what they were then: those named by its own commits
    after the base (first parent, merges left out, so work merged in from other clones is not counted) that differ between the base and now, and the
    uncommitted ones. The base is the commit before the one that recorded the start (STARTED, the text of the start statement, searched in every
    version of REGISTER), since a start by this tool refuses uncommitted code; for a start written by an older story step it is the commit of the start
    itself, and the step says what it could not judge; with no start text in the history it is the last commit before the instant SINCE. A file added and taken out again is no change. A commit that names its work items (Work-Item
    lines) and none of MINE is another story's work and is left out. None outside git."""
    r = subprocess.run(["git", "-C", root, "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    if r.returncode: return None
    top = r.stdout.strip(); run = lambda *a: subprocess.run(["git", "-C", root] + list(a), capture_output=True, text=True).stdout
    base, NOTE[:] = "", []
    if started and register:
        files = os.path.join(os.path.dirname(register), re.sub(r"_v\d+_\d+_\d+", "_v*", os.path.basename(register)))   # every version of the register: a rename is no start
        hits = run("log", "--first-parent", "--format=%H", "--since=" + since, "-S", started, "--", files).split()
        if not hits: base = "HEAD"; NOTE.append("the start of the task is not yet committed: every change since the last commit is the task's")
        else:
            m = re.search(re.escape(started.split(" backlog:")[0]) + r" made ready and started: backlog_story_step (\d+)\.(\d+)\.(\d+)", open(register).read())
            if m and tuple(int(x) for x in m.groups()) >= (1, 4, 0): base = hits[-1] + "^"     # its start refused uncommitted code: the commit of the start holds only the task's own
            else:
                base = hits[-1]; NOTE.append("the task was started by a story step older than 1.4.0, which did not refuse uncommitted code at the start: what was committed with its start is not judged")
    base = base or run("rev-list", "-1", "--first-parent", "--before=" + since, "HEAD").strip() or "4b825dc642cb6eb9a060e54bf8d69288fbee4904"
    own = set()
    for c in run("rev-list", "--first-parent", "--no-merges", base + "..HEAD", "--", ".").split():
        items = set(re.findall(r"^Work-Item:\s*(\S+)", run("show", "-s", "--format=%B", c), re.M))
        if items and mine and not items & set(mine): continue     # a commit of another story's work (a build running beside this task) is that story's
        own.update(l.strip() for l in run("show", "--name-only", "--format=", c, "--", ".").splitlines() if l.strip())
    net = set(l.strip() for l in run("diff", "--name-only", base, "--", ".").splitlines() if l.strip())   # against the working tree: committed and not
    files = own & net
    files.update(uncommitted(root))
    return sorted(os.path.normpath(os.path.join(top, f)) for f in files)


def uncommitted(root):
    """The files of the package that differ from the last commit (paths from the top of the repository)."""
    out = subprocess.run(["git", "-C", root, "status", "--porcelain", "--", "."], capture_output=True, text=True).stdout
    return [f for f in (l[3:].split(" -> ")[-1].strip().strip('"') for l in out.splitlines()) if f]

def check_task_files(reg, task, spec):
    """CT-S30: a task that is not a build task changes no code, shapes or vocabulary."""
    if reg.g.value(task, B.hasTaskType) == B.Task_Implementation: return
    since = reg.g.value(task, B.startedAt)
    if since is None: return
    root = os.path.dirname(os.path.dirname(os.path.abspath(reg.path)))
    story = next(reg.g.subjects(B.decomposesInto, task), None)
    files = changed_since(root, str(since), [str(x).rsplit("#", 1)[-1] for x in (task, story) if x is not None], started="%s backlog:startedAt" % reg.q(task), register=os.path.abspath(reg.path))
    if files is None: print("  (not a git working clone: the files changed by the task are not read)"); return
    for n in NOTE: print("  (%s)" % n)
    bad = [f for f in files if FORBIDDEN_IN_NON_BUILD.search(os.path.basename(f)) and f.startswith(root + os.sep)]
    if bad:
        refuse("the task %s is a %s task, not a build task, and code, shapes or vocabulary changed since it started (%s): %s; a build happens in the build task, after it has started"
               % (reg.q(task), reg.q(reg.g.value(task, B.hasTaskType)), since, ", ".join(os.path.relpath(f, root) for f in bad)))


def finish_records(reg, task, story, L, spec):
    check_task_files(reg, task, spec)
    tq = reg.q(task); pfx, K, N = names(reg, story)
    key = tq.split(":", 1)[1][len("T_%s_%s_" % (K, N)):]
    o = "\n# ---- %s finished: backlog_story_step 1.4.0 ----\n" % tq
    en = "Ev_%s_%s_%s" % (K, N, key)
    o += evidence(pfx, en, reg.q(L), ac_of(reg, story), spec, "The check for the task %s of story %s" % (key, N))
    o += '%s:H_%s_%s_%s a backlog:TestHarness ; rdfs:label "Harness for the task %s of story %s"@en ; backlog:harnessFor %s ; backlog:harnessComplete true ; backlog:hasHarnessEvidence %s:%s ;\n    backlog:hasRationale "%s" .\n' % (pfx, K, N, key, key, N, tq, pfx, en, esc(spec.get("harness") or spec["method"]))
    ev, rec = move(pfx, tq, tq.split(":", 1)[1], "T_Complete"); o += rec
    when = re.search(r'transitionedAt ("[^"]+"\^\^xsd:dateTime)', rec).group(1)
    o += "%s backlog:finishedAt %s ; backlog:lastAuditedAt %s ; backlog:hasEvidence %s:%s%s .\n" % (tq, when, when, pfx, en, verifier_of(reg, spec))
    reg.set_state(task, "InProgress", "Done")
    return o


def cmd_complete(reg, a):
    story = reg.iri(a.story); L = reg.lineage_of(story); sq = reg.q(story); pfx, K, N = names(reg, story)
    CTX.update(path=reg.path, item=story, level="CL_Story", lineage=L, step="backlog_story_step complete", dry=a.dry_run)
    if reg.state(story) != "InProgress": refuse("the story is %s; a story is completed from InProgress" % reg.state(story))
    tasks = list(reg.g.objects(story, B.decomposesInto))
    open_ = [t for t in tasks if reg.state(t) not in ("Done", "Cancelled")]
    if len(open_) != 1 or reg.state(open_[0]) != "InProgress":
        refuse("a story is completed in the step that finishes its last task: exactly one task must be InProgress and the others Done; open now: %s" % (", ".join("%s (%s)" % (reg.q(t), reg.state(t)) for t in open_) or "none"))
    spec = json.load(open(a.spec)); ac = ac_of(reg, story)
    for k in ("harness", "demo", "last_task"):
        if not spec.get(k): refuse('the specification gives no "%s"' % k)
    o = finish_records(reg, open_[0], story, L, dict(spec["last_task"], verifier=spec["last_task"].get("verifier") or spec.get("verifier")))
    o += "\n# ---- %s completed: backlog_story_step 1.4.0 ----\n" % sq
    en = "Ev_%s_%s" % (K, N)
    o += evidence(pfx, en, reg.q(L), ac, spec, "The check for story %s" % N)
    o += '%s:H_%s_%s a backlog:TestHarness ; rdfs:label "Harness for story %s"@en ; backlog:harnessFor %s ; backlog:harnessComplete true ; backlog:hasHarnessEvidence %s:%s ;\n    backlog:hasRationale "%s" .\n' % (pfx, K, N, N, sq, pfx, en, esc(spec["harness"]))
    o += '%s:Demo_%s_%s a backlog:DemoRun ; backlog:hasWorkKind backlog:WorkKind_Control ; backlog:demonstratesItem %s ; backlog:demonstratedAgainst %s ; backlog:demoAt %s ;\n    backlog:hasDemoShown "%s" ; backlog:hasDemoResult "%s" .\n' % (pfx, K, N, sq, ac, tick(), esc(spec["demo"]["shown"]), esc(spec["demo"]["result"]))
    if not any(True for _ in reg.g.objects(reg.iri(ac), B.satisfiedByArtifact)):
        o += '%s backlog:satisfiedByArtifact "%s" .\n' % (ac, esc(spec["artifact"]))     # the criterion of Done work names the artefact that makes it true
    ev, rec = move(pfx, sq, "ST_%s_%s" % (K, N), "T_Complete"); o += rec
    when = re.search(r'transitionedAt ("[^"]+"\^\^xsd:dateTime)', rec).group(1)
    o += "%s backlog:finishedAt %s ; backlog:lastAuditedAt %s ; backlog:hasEvidence %s:%s%s .\n" % (sq, when, when, pfx, en, verifier_of(reg, spec))
    # A finished story that can move an objective is followed by a reading of that objective: the measure is taken, not assumed.
    given = dict((str(reg.iri(x["objective"])), x) for x in spec.get("observations", []))
    for obj in sorted(set(reg.g.subjects(B.metricMovableBy, story))):
        x = given.get(str(obj))
        if not x or "value" not in x or not x.get("method"): refuse('the story can move the objective %s and the specification gives no reading of it ("observations": [{"objective", "value", "method"}])' % reg.q(obj))
        metric = reg.g.value(obj, B.hasSuccessMetric)
        if metric is None: refuse("the objective %s names no metric to read" % reg.q(obj))
        oloc = str(obj).rsplit("#", 1)[-1]
        o += ('%s:Obs_%s_after_%s a backlog:MetricObservation ; rdfs:label "Reading after story %s"@en ; backlog:belongsToLineage %s ;\n    backlog:observesMetric %s ; backlog:observationFor %s ; backlog:hasObservedValue %s ; backlog:observedAt %s ;\n    backlog:hasObservationMethod "%s" .\n'
              % (pfx, oloc[4:] if oloc.startswith("Obj_") else oloc, N, N, reg.q(L), reg.q(metric), reg.q(obj), float(x["value"]), tick(), esc(x["method"])))
    reg.set_state(story, "InProgress", "Done")
    o += containers_follow(reg, story, o)
    checked_write(reg, reg.text + o, a.dry_run, L, [(open_[0], "CL_Task"), (story, "CL_Story")])
    print("completed %s" % sq)


def cmd_retrospect(reg, a):
    """v1.1.0 (CT-S8): the retrospective of a finished story. Every refused step of the story or of its tasks is decided by a finding of this retrospective."""
    story = reg.iri(a.story); L = reg.lineage_of(story); sq = reg.q(story); pfx, K, N = names(reg, story)
    CTX.update(path=reg.path, item=story, level="CL_Story", lineage=L, step="backlog_story_step retrospect", dry=a.dry_run)
    if reg.state(story) != "Done": refuse("the story is %s; its retrospective is held when it is Done" % reg.state(story))
    spec = json.load(open(a.spec)); fs = spec.get("findings") or []
    if not fs: refuse('the specification names no finding ("findings": [{"key", "root_cause", "remedy"}]); a retrospective that found nothing cannot be told from one that was not held')
    n = 1 + len([r for r in reg.g.subjects(B.retrospectiveOfStory, story)])
    about = {story} | set(reg.g.objects(story, B.decomposesInto))
    open_ref = [r for r in reg.g.subjects(RDF.type, B.RefusedStep) if reg.g.value(r, B.refusalConcernsItem) in about and not any(True for _ in reg.g.subjects(B.decidesRefusedStep, r))]
    decided = set(); o = "\n# ---- retrospective of %s: backlog_story_step 1.4.0 ----\n" % sq; names_ = []
    for x in fs:
        for k in ("key", "root_cause", "remedy"):
            if not x.get(k): refuse('a finding of the specification gives no "%s"' % k)
        d = x.get("decides") or []
        d = list(open_ref) if d == "all" else [reg.iri(r) for r in d]
        for r in d:
            if (r, RDF.type, B.RefusedStep) not in reg.g: refuse("%s is not a refused step of the register" % reg.q(r))
        decided |= set(d)
        fn = "%s:Find_%s_%s_%s" % (pfx, K, N, x["key"]); names_.append(fn)
        if (reg.iri(fn), None, None) in reg.g: refuse("the finding %s is already in the register" % fn)
        o += ('%s a backlog:RetrospectiveFinding ; backlog:belongsToLineage %s ; backlog:hasFindingScope backlog:Scope_%s ; backlog:relatesToWorkItem %s ;\n    backlog:hasRootCause "%s" ;\n    backlog:hasRemedy "%s"%s .\n'
              % (fn, reg.q(L), x.get("scope", "LineageLocal"), sq, esc(x["root_cause"]), esc(x["remedy"]), (" ;\n    backlog:decidesRefusedStep " + " , ".join(reg.q(r) for r in d)) if d else ""))
    left = [r for r in open_ref if r not in decided]
    if left:
        refuse("%d refused step(s) of this story have no decision: %s. Name each under a finding (\"decides\"), or \"all\" under the finding that decides them together" % (len(left), ", ".join(reg.q(r) for r in left)))
    o += '%s:Retro_%s_%s_%d a backlog:StoryRetrospective ; rdfs:label "Retrospective of story %s"@en ; backlog:belongsToLineage %s ; backlog:hasWorkKind backlog:WorkKind_Closure ;\n    backlog:retrospectiveOfStory %s ; backlog:heldAt %s ; backlog:producesFinding %s .\n' % (pfx, K, N, n, N, reg.q(L), sq, tick(), " , ".join(names_))
    CTX["dry"] = True   # a refusal of the retrospective itself is printed, not recorded as one more step to decide
    checked_write(reg, reg.text + o, a.dry_run, L, [])
    print("retrospective of %s: %d finding(s), %d refused step(s) decided" % (sq, len(fs), len(decided)))


def main(argv):
    ap = argparse.ArgumentParser(description="The steps of a story in a lineage that commits its work task by task (G256).")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, args in (("plan", ("--story", "--spec")), ("start", ("--task",)), ("finish", ("--task", "--spec")), ("complete", ("--story", "--spec")), ("retrospect", ("--story", "--spec"))):
        p = sub.add_parser(name); p.add_argument("register")
        for x in args: p.add_argument(x, required=True)
        p.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    reg = Reg(a.register)
    {"plan": cmd_plan, "start": cmd_start, "finish": cmd_finish, "complete": cmd_complete, "retrospect": cmd_retrospect}[a.cmd](reg, a)
    return 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--deps"]:
        print("\n".join([os.path.abspath(__file__)] + sorted(glob.glob(os.path.join(HERE, "backlog_validate_v*.py")), key=sv)[-1:] + sorted(glob.glob(os.path.join(HERE, "backlog_step_check_v*.py")), key=sv)[-1:])); sys.exit(0)
    sys.exit(main(sys.argv[1:]))
