#!/usr/bin/env python3
"""backlog_box_step v3.13.0 -- records the work of one box in order, with the clock of its run, and refuses the faults made by hand.

v3.13.0 (Lineage 36, CT-S22): the steps of a box rely on the approvals below them, as the steps of a story do. A step that writes records (open, baseline,
close) asks the shared step check whether every newest approval of the lineage is current; when they are, the step check is beside the tool and the register is in a
git repository, the step is judged by that check (what changed since the last commit and the records beside it) and the whole register or lineage is not validated
again before or after. Otherwise the step is judged as before. The approvals a step leaves name the control that judged it.
(CT-S23, IPage handover of 2026-12-01) A box planned in advance and opened in place with paths disclosed (--allow) keeps the disclosure in its record, in the
form the close reads, as a box the opening creates does; before, the in-place branch wrote only the state and the start, and the close refused the disclosed paths.

v3.12.0 (Lineage 36, CT-S19; handover of 2026-12-01): at the close a governed file moved with git mv inside the box is no longer read as changed before the box
opened. A moved file keeps the modification time it had; a pure move (the bytes of a published file under another path, unchanged since a commit made at or after the
start of the box) is taken as made when it was committed. Every other change is judged by its modification time as before.

v3.11.0 (Lineage 36, story CT-S11; course-management handover of 2026-11-30): `close` writes every record the rules ask of that step. (1) A reading is owed for each
objective a closing story pursues or can move (the objective names the story with metricMovableBy), found by the register's own links, as the story step tool already asks; an
entry of `observations` names a story key, as before, or the objective's own local name, and the close is refused, before anything is written, when an owed reading is missing.
An objective with no metric of its own, or whose outcome is already recorded, owes none. (2) When the stories closed here were the last open members of a container, the
container's recorded state is set to Done in the same step, and so on upwards; before, the close left the container In Progress against its derived state and the validator
refused the register (L1). A register whose stories each pursue one objective and whose containers stay open closes exactly as before.
(3) (story CT-S2) A checkpoint (`act`) is judged by the shared step check when it is written: a record that breaks a rule puts the register back and the refusal is
recorded. A box that opens or closes has passed this tool's own guarded validation, and leaves an approval of the box and, at the close, of each story on its level. Where
backlog_step_check is not beside the tool, the step is written as before and the tool says it was not checked this way.
v3.10.0 (Lineage 29, box 66, story CloseByRegister; archbim-papers handover of 2026-11-21 and its addendum of 2026-11-25): `close` finds the records of a box by the same links the opening uses, not by names derived from the box number and the story keys. The box's own Iteration is the one found by its box identifier (`resolve_it_id`), and a story groomed in advance for the box (a refinement that refines it and groomsForIteration the box) has no refinement of the tool's own name to be found, because the opening wrote none (v3.6.0). The task record of a story is read up to its closing full stop, so a task that carries a later note (the rationale an urgent pause leaves) is found and finished; v3.9.0 stopped on it. A name that was changed by hand is still refused and named.

v3.9.0 (Urgency 2, Lineage 33, G252 release): `--scope lineage` checks a step against the lineage's own records only (the validator's `--validate-lineage`, the full current shapes on that lineage's subjects) instead of the whole register: about 16 to 60 seconds against 20 to 60 minutes, measured on Lineage 33 on 2026-11-24; `owes` alone ran over an hour because it validates the whole register twice. Without the flag nothing changes (the whole register, as before). A step checked by lineage scope reads the records that carry belongsToLineage of that lineage and those linked to or from them within two links that belong to no other lineage (validator 1.20.0), so it can miss a violation on a record that does not, and it refuses when the validator checked no subject at all (review r1), so the whole-register check stays at the release gate and is never skipped there; the default changes only on the Owner's confirmation after a live proof.

v3.7.0 (box 61, G247): `open` refuses, before anything is written, a clone where the guard is not armed (backlog_next_act armed: the guard configuration, the git hooks and the session hooks, or the framework's own clone), saying how to arm it; a rule is enforced before the act, not only found after it. Nothing else changes.

v3.6.0 (box 58): the tool honours what the register already holds. A story already groomed for the box (a refinement that groomsForIteration it) gets no second refinement; its readiness is decided from the register (open dependency, open impediment, effort over capacity, no acceptance criterion all refuse); the Definition of Done the story applies is used, the generic one is written only for a story that applies none; a story that already states its concerns, or states none apply, keeps that statement, and one that states none applies but plans an architecture task is refused.

v3.5.0 (box 56, same release): no change of behaviour; the file is renamed because box 54 changed it after its release (BP-D7). The carried-forward story it names on a closing review is now left out of the container state by the shapes 1.227.0 (rules R1a-R1c), so the closed box derives Done instead of In progress.
v3.4.0 (Lineage 29, package 20, box 53, story BasePlanLink; IPage handover of 2026-11-16): the base plan of a box is found by its link, as the box record already is (`resolve_it_id`), and not by this tool's own name. `base_plan_of` finds a backlog:PlanBaseline that points to the box by `baselineFor` and carries `isCurrentBaseline true`, in whatever prefix and under whatever name the register gives it, reading every statement of the subject; `has_base_plan` adds this tool's own name `PB_<prefix>_<n>` as the fallback. `open` of a box planned in advance says its base plan stands, and writes none, when either finds one; `baseline` refuses, saying a base plan exists and moving it is a rebaseline, when either finds one. A base plan linked to another box, or not current, is not the box's. A box with no linked base plan still gets one under the tool's own name. Before: a base plan planned under another name was not seen, `open` printed that it had none and reached the refusal about pace, and a second current base plan would have been written once a pace existed.
v3.4.0 (box 54, same release): `close` names on the closing review, as carried forward, each story planned into the box that this close does not finish (`carry_over_clause`), so a box planned with a story that was not opened in it can close; before, such a story was left unflagged and the shape IterationNotCleanedShape would refuse the closed box.
v3.3.0 (Lineage 29, package 17, box 50, story OwesAtOpen; course-management handover of 2026-11-14, gap 3): (1) `open` prints, for each typed task it records, what that task will owe at its close under the obligation sets the lineage adopts (the Required obligations, read from the register by their links), and says which of them this tool writes and which are to be supplied in the register. (2) A design or architecture task of the close spec may give `model_kinds`, a list of kinds (or {kind, level} pairs), and one model is recorded for each; `model_kind` still gives one. (3) The evidence record of a task is also typed with the general evidence class when an adopted obligation of that task type owes it, since the guard runs without inference and a test evidence record does not count as the general class.
v3.2.0 (Lineage 29, package 17, box 49, stories CloseByLinks and DoDRead; course-management handover of 2026-11-14, G236): (1) `close` finds the acceptance criteria, the objective and the metric of each story by the story's own links (hasAcceptanceCriterion, pursuesObjective, and the objective's hasSuccessMetric), as `open` finds the story, and attests, demonstrates and observes those records; the names this tool mints (AC_<prefix>_<key>, Obj_<prefix>_<key>, Metric_<prefix>_<key>) remain the fallback for a story that holds no such link, and a closing observation named by a story key is about the objective that story pursues. (2) `close` writes an execution modality on the story it closes when it holds none (the spec may give `modality`, default Mode_Automated). (3) `close` refuses a spec that names no finding, before anything is written: the retrospective shape needs one. (The Definition of Done the guard reads is a shapes change, shapes 1.224.0.) Before: a register whose records were named otherwise was refused three times at the close, and the closing observations of boxes 47 and 48 of this lineage were written against objectives that do not exist.
v3.1.0 (Lineage 29, package 14, stories TypedTasks and AllViolations; 2SISA delivery handover of 2026-11-11, G233):
(1) `open` takes typed tasks: a story key may be followed by the kinds of its tasks, `KEY:design+build+verification`, and the tool then records a design task (Task_DesignDefinition),
a build task (Task_Implementation) and a verification task (Task_Verification) of that story, each with its own planning link, readiness check, transitions and, at the close, its own
evidence (the spec gives `tasks: {"design": {...}, "verification": {...}}` beside the story's own evidence, each with artifact, tool and method; a design task that produced a model adds `model_kind`, one of the declared kinds such as Kind_ClassDiagram, and the tool records the model it produced -- a lineage that adopts the severity audit refuses a closed design task with none; one that concluded no model is needed leaves it out). A bare KEY records the one build
task as before, with the same identifiers. `close` finds the tasks of a story from the planning event that produced them (producesTask), so a task deleted by hand is refused as any
other name changed by hand. (3) Before the validator runs, `guarded` runs the shapes that read what this tool writes (TaskTypeShape, GroomingShape, ModelArtifactShape, the obligation and concern shapes, StageObligationShape) AND every shape the severity audit promotes, with pyshacl exactly as the validator runs it (advanced, no inference, T-box plus reference A-box plus register), borrowing the validator's own T-box, shapes, loader, reference A-box, overlay and lineage scope (it loads the newest validator as a module; with none, it uses the shapes and T-box beside the tool and base severities). A Violation present after the step and not before refuses the step with the shape's name and message, and the register is put back, before the validator's 2.5 to 13 minutes are spent. Nothing an obligation set or the audit demands is re-derived in this tool. A story with an architecture task cannot be opened where an adopted Required architecture-concern obligation owes a model the lineage lacks: the validator refuses that too. (2) A refused step prints every violation it found, grouped by the check that raised it (the code before the first colon of its message), not the first
four; the register is put back as before. Before: a story groomed with a design and a verification task ended with only the build task on record, and a control that asks a finished
story for those two tasks flagged every story the tool closed; and finding the rest of a refusal meant calling the tool's own functions by hand.

v3.0.0 (IPage handover box-tool-for-an-adopting-register, tried and refused on IPage's own register at commit 6832e82 before this fix, and re-run clean to the end after it):
IPage ran v2.0.0 on its real register (`05-lineage/interactive_page_lineage_abox_v0_70_0.ttl`, a Turtle writer's own layout, alphabetical properties, ending each story in
`satisfiesDeliverable` with no `producedByStage` anywhere) and it refused every story it holds, because `story_block` matched only a block ending in the literal text
`backlog:producedByStage fw:<x> .` -- a pattern this framework's own writer happens to produce and no other Turtle writer is bound to. `story_block` is now serialization-order-tolerant:
it takes the subject's whole statement, from its own line to the line before the next top-level subject (the same stop rule `cmd_open` already used for a planned box's own block),
whatever order its properties were written in and whichever one is last. This is still a text scan, not a literal rdflib graph parse; it is tolerant of property order and multi-line
values within one subject's own statement, which is what actually blocked IPage, not of a serializer that interleaves subjects. A full graph-native read is left as further hardening,
named honestly rather than claimed again without the proof to back it, since the same overclaim is what broke trust last time. The published-register lookup and the
governed-files check no longer assume `01-ontologies/`: `published_register_text` lists the register's own directory, and the register's own relative path is always exempt from
`governed_changed`, alongside `RECORD_FILES`, whatever directory it lives in.

Fixing `story_block` let `open` run far enough to expose three further bugs IPage's own test never reached, each the same mistake in a different place -- a BRSF-own naming habit
assumed instead of read from the register: (1) `is_agentic` looked only at the lineage's own block nearest `openedWithProfile`, missing a rule set recorded in a separate statement
for the same subject (which is how IPage records it, and -- found only once this was fixed and checked against this framework's own register too -- how part of this framework's own
Lineage 29 records it as well: `is_agentic` was wrongly False for it before this fix, not only for IPage's register). It now reads every one of the subject's own top-level statements
(`whole_subject_text`), wherever Turtle writes them. (2) The box's own Iteration was assumed to be named "It_<prefix>_<n>"; IPage's own planner had already named box 1's Iteration
"It4_1", no underscore, so `open` never recognised the pre-planned box and built a conflicting duplicate instead of opening the real one in place -- the exact fault C5 was supposed to
rule out, not actually proven before now. `resolve_it_id` now finds it by its own hasIdentifier suffix ("-BOX-<n>", the one every planner already writes) and its own
`belongsToLineage`, across every one of its statements, falling back to this tool's own naming only for a box not yet planned. (3) The register's own root individual, which the
kick-off step needs to name what it activates, was assumed to be named "Register"; `register_root_iri` now finds it by its own marker, `backlog:isRegisterRoot true`, wherever that
statement sits. C3 (stories found by their own link, not a name pattern), C5 (a planned box opens in place) and the agentic-ceremony detection are now proven directly against
IPage's own register below -- `open 1 "Box 1" ... Story4_D3,Story4_D4,Story4_D1,Story4_D2,Story4_D5 --lineage pcl:Lineage04 --prefix 4` runs to completion (exit 0; the only thing it
still reports is the unrelated, already-known "no pace to predict the end of box 1 from", which is the first-lineage forecast gap filed separately and left for that work) -- not a
fixture built by this session. C4, C6, C7, C8 were not disputed by IPage's report and are re-checked, not rebuilt. C9 (this framework's own register: re-checked read-only above,
including the `is_agentic` correction) and C10 (the proof ships with the tool) still stand as open work.

Lineage 21, deliverable D3. The faults came from boxes 4 to 9 of Lineage 20, each written down as a finding there:
  * a close composed in one pass          -> `close` refuses a box with no checkpoint recorded between its start and the close
  * a committed record edited in place    -> `close` refuses when a statement of the last published register is gone or changed
                                             (what moves is the state of an item, the status of the lineage and the version header of the file, so those are exempt)
  * work before the box was opened        -> `open` refuses when a governed file already differs from the last published tree;
                                             `close` refuses an artifact older than the box or a governed file older than the box
  * a name changed by hand                -> every identifier is made here from the box number and the story key, and `close` refuses when one the opening wrote is gone
  * the effort read from the wrong place  -> effort is read from `hasEffort` of the stories, or `hasCostEstimate`/`hasEffortEstimate` when that is absent (book-ontology handover, 2026-11-10), nowhere else

v1.12.0 (Lineage 29, story OpenPlanned, box 41): `open` opens a time-box that was planned in advance. A time-box recorded in the state Proposed (with its stories and its base plan) is moved to In progress and given its start; no second record of the time-box and no second base plan is written; its stories must already be members of it. A time-box that is already open or closed, is planned in another lineage, or whose stories are not members of it is refused; membership may be in the story's block or in a line appended after it; a planned time-box with no base plan is given one ("already has records"). Before, the tool could only create a time-box, so every time-box planned in advance was refused.
v1.11.0 (Lineage 29, story Grantor): the builder run that grants the verifier its access is recorded as acting for a person (prov:actedOnBehalfOf the owner), as the Owner ruled on 2026-11-04 (option 2: an agent may be the giver when it acts for a named person). The record states it; nothing verifies it.
v1.10.0 (Lineage 28, G187): `open` records a base plan for the box (a PlanBaseline: the box's start, and an end predicted from the effort of its stories and the pace delivered in earlier boxes, with the buffer written beside it) and checks the objectives the box moves against it; `baseline N` records one for a box opened without. A finished box is measured against its baseline, not refused for differing from it.
v1.9.0 (Lineage 27): the place-unchanged digest also covers the register, git-ignored files and the old path of a renamed file.
v1.8.0 (Lineage 27): the box being closed (its stories, tasks, iteration and deployment unit) is not reported as stalled by the monitor.
v1.7.0 (Lineage 26, G184): in an agentic lineage the close records the verifier's session as the Agentic-Systems package defines it (v0.78.0): the plan with its digest, the grant of
access, the way it started, the session, whether the place was unchanged, and a configuration recorded before the run; the verifier run is stamped when the review started, not at the close; the
iteration and the deployment unit of the box name their overseer, verifier and approver; and each item of the overseer's escalation list becomes a finding. Before the verifier starts the builder runs
`freeze BRIEF.txt`, which fixes the digest of the brief and of the governed files at that moment (`BRIEF.txt.frozen.json`); the spec names it (verifier: plan, started, model).
v1.2.0 (Lineage 22): the Definition of Done the tool writes states its criterion text with rdfs:comment; v1.1.0 wrote a predicate declared nowhere, which the link-control probe refused.
v1.1.0 (Lineage 22, D3): the obligations of a status are read from the register, not carried as code. `owes` validates a copy of the register with the lineage moved to the named status and
prints what is violated there that is not violated now; `open` prints the same for the status it enters. `open` and `close` then validate the register they wrote and, when they introduced a
violation, put the register back as it was and refuse, naming it. With no validator beside the tool nothing is checked and the tool says so.

Usage:  backlog_box_step.py REGISTER.ttl owes STATUS      (e.g. LS_InProgress: what that status owes that the register does not yet hold)
        backlog_box_step.py REGISTER.ttl open  N "title" "sprint goal" STORY_KEY[:design+build+verification][,STORY_KEY...] [--capacity C] [--allow PATH ...]
        backlog_box_step.py REGISTER.ttl baseline N               (record the base plan of an open box that has none)
        backlog_box_step.py REGISTER.ttl act   N STORY_KEY "what was done"
        backlog_box_step.py REGISTER.ttl freeze BRIEF.txt        (agentic lineage: fix the verifier's plan and the state of the governed files before the verifier starts)
        backlog_box_step.py REGISTER.ttl close N SPEC.json
The lineage and prefix are fixed by --lineage (default L_AdaptiveProof) and --prefix (default AP).

Every record time is read from the clock when the record is written; a later record is at least one second after the one before.
Git is the witness of the published tree: the tool reads it with `git show origin/main:<path>`.
"""
import sys, os, re, json, time, glob, datetime, subprocess
import rdflib
BB = rdflib.Namespace("http://example.org/backlog#")

FW = "http://example.org/backlog-framework-register#"
DEFAULT_EXEC = "<http://example.org/fixture-autofix#DefaultExecutor>"
RECORD_FILES = re.compile(r"^(04-documentation/CHANGELOG_v[\d_]+\.md|06-package-provenance/PROBE_INPUTS\.json|MANIFEST_SHA256\.txt|VERSION\.txt|RELEASE_METRICS\.txt)$")
EXEMPT_PREDICATES = {"http://example.org/backlog#hasState", "http://example.org/backlog#hasLineageStatus",
                     "http://www.w3.org/2002/07/owl#versionInfo", "http://www.w3.org/2002/07/owl#versionIRI", "http://www.w3.org/2002/07/owl#priorVersion"}   # the header moves with every release


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


_last = [""]


def tick():
    """A strictly later second than the record before, taken from the clock."""
    t = now()
    while t <= _last[0]:
        time.sleep(0.25)
        t = now()
    _last[0] = t
    return t


def dt(t):
    return '"%s"^^xsd:dateTime' % t


def esc(s):
    return s.replace("\\", "\\\\").replace('"', '\\"')


def parse_t(t):
    return datetime.datetime.strptime(t, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)


# ---- the refusals, as functions the probe plants faults against ----

def committed_lost(published_text, current_text):
    """Statements of the published register that the current one no longer holds (hasState excepted). A statement with a blank node is compared by its other parts."""
    import rdflib
    a = rdflib.Graph().parse(data=published_text, format="turtle")
    b = rdflib.Graph().parse(data=current_text, format="turtle")
    lost = []
    for s, p, o in a:
        if str(p) in EXEMPT_PREDICATES or isinstance(s, rdflib.BNode) or isinstance(o, rdflib.BNode):
            continue
        if (s, p, o) not in b:
            lost.append((str(s), str(p), str(o)))
    return sorted(lost)


def files_before(paths, t0):
    """Paths whose modification time is earlier than the box's start t0 (an ISO second)."""
    t0s = parse_t(t0).timestamp()
    return [p for p in paths if os.path.getmtime(p) + 1 < t0s]


def changed_before_box(root, paths, t0, ref="origin/main"):
    """v3.12.0 (Lineage 36, CT-S19; handover of 2026-12-01): the governed files, of PATHS, that were changed before the box opened. A file is judged by its
    modification time, as before, except a pure move made inside the box: a file moved with git mv keeps the time it had, so its move read as a change made before
    the box opened and a right close was refused. A pure move is a file that is unchanged since its last commit, whose last commit was made at or after the start of
    the box, and whose bytes are those of a file the published tree holds under another path. Every other change, a change of content committed inside the box
    included, is still judged by its modification time."""
    old = files_before(paths, t0)
    if not old:
        return old
    g = lambda *a: subprocess.run(["git", "-C", root] + list(a), capture_output=True, text=True)
    top = g("rev-parse", "--show-toplevel").stdout.strip()
    if not top:
        return old
    pub = {}
    for ln in subprocess.run(["git", "-C", top, "ls-tree", "-r", ref], capture_output=True, text=True).stdout.splitlines():
        meta, _, name = ln.partition("\t")
        parts = meta.split()
        if len(parts) == 3 and parts[1] == "blob": pub.setdefault(parts[2], set()).add(name)
    t0s = parse_t(t0).timestamp(); out = []
    for p in old:
        rel = os.path.relpath(p, top)
        blob = g("hash-object", p).stdout.strip()
        clean = not g("status", "--porcelain", "--", p).stdout.strip()
        when = g("log", "-1", "--format=%ct", "--", p).stdout.strip()
        moved = bool(blob) and clean and when.isdigit() and int(when) + 1 >= t0s and blob in pub and rel not in pub[blob]
        if not moved: out.append(p)
    return out


def governed_changed(root, ref="origin/main", allow=(), reg=None):
    """Governed files of the package that differ from the published tree: changed, new or removed, record files excluded.
    REG, when given, is the register object (or a path) actually in use: its own relative path is exempt wherever it lives
    (C1/C4/C6 — RECORD_FILES no longer hardcodes "01-ontologies/backlog_abox...", since an adopting register may sit anywhere)."""
    out = subprocess.run(["git", "-C", root, "diff", "--relative", "--no-renames", "--name-status", ref, "--", "."], capture_output=True, text=True).stdout.split("\n")
    new = subprocess.run(["git", "-C", root, "ls-files", "--others", "--exclude-standard", "--", "."], capture_output=True, text=True).stdout.split("\n")
    rel = lambda p: p
    paths = []
    for ln in out:
        if ln.strip():
            paths.append(ln.split("\t")[-1])
    paths += [p for p in new if p.strip()]
    ign = subprocess.run(["git", "-C", root, "ls-files", "--others", "--ignored", "--exclude-standard", "--", "."], capture_output=True, text=True).stdout.split("\n")
    paths += [p for p in ign if p.strip() and not re.match(r"^\.[a-z-]+-stamp$", p)]   # the stamps the release gate leaves in the tree are not work
    pk = subprocess.run(["git", "-C", root, "rev-parse", "--show-prefix"], capture_output=True, text=True).stdout.strip()
    reg_path = reg.path if hasattr(reg, "path") else reg
    reg_rel = os.path.relpath(os.path.abspath(reg_path), os.path.abspath(root)) if reg_path else None
    res = []
    for p in paths:
        q = p[len(pk):] if pk and p.startswith(pk) else p
        if "__pycache__" in q or q.endswith(".pyc"):
            continue
        if not RECORD_FILES.match(q) and q != reg_rel and q not in allow:
            res.append(q)
    return sorted(set(res))


def published_register_text(root, reg):
    """The newest register file of the published tree (paths are read relative to the package, which may sit inside a larger repository).
    The file-name stem (everything before _vN_N_N.ttl) is read from REG itself, not assumed to be the framework's own "backlog_abox" (C1/C2),
    and the directory searched is the register's own directory, not assumed to be "01-ontologies/" (C1/C4/C6: an adopting register may sit
    anywhere its own package lays its lineage files out, e.g. IPage's "05-lineage/")."""
    stem_m = re.match(r"(.+)_v\d+_\d+_\d+\.ttl$", os.path.basename(reg))
    stem = stem_m.group(1) if stem_m else "backlog_abox"
    reg_dir = os.path.relpath(os.path.dirname(os.path.abspath(reg)), root)
    names = subprocess.run(["git", "-C", root, "ls-tree", "--name-only", "origin/main", "./" + reg_dir + "/"], capture_output=True, text=True).stdout.split("\n")
    ab = [n for n in names if re.search(r"%s_v\d+_\d+_\d+\.ttl$" % re.escape(stem), n)]
    if not ab:
        raise SystemExit("REFUSED: the published tree holds no register file to compare with")
    ab.sort(key=lambda n: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)", n)[0]])
    return subprocess.run(["git", "-C", root, "show", "origin/main:./" + ab[-1]], capture_output=True, text=True).stdout


# ---- the register's own namespace (C1/C2: never a hardcoded constant) ----

def resolve_lineage_ns(path, lineage_arg):
    """What (namespace IRI, short prefix token, local name) the register itself uses for LINEAGE_ARG.
    LINEAGE_ARG may be a bare local name (legacy: assumed to live in fw:, the framework's own namespace -- unchanged for the framework's own invocations),
    "PREFIX:Local" (PREFIX's IRI is read from the register's own @prefix line, never assumed), or a full "<http://...#Local>" IRI given on the command line."""
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^<([^>]+)#([^>#]+)>$", lineage_arg)
    if m:
        return m.group(1) + "#", "fw", m.group(2)
    if ":" in lineage_arg:
        pfx, local = lineage_arg.split(":", 1)
        mm = re.search(r"@prefix\s+%s:\s*<([^>]+)>\s*\." % re.escape(pfx), text)
        if not mm:
            raise SystemExit("REFUSED: the register declares no @prefix %s: -- its namespace cannot be read from a constant" % pfx)
        return mm.group(1), pfx, local
    return FW, "fw", lineage_arg


def _alias_in(text, ns, pfx):
    """Working copy: the register's own namespace, however it spells it, read as fw: (so the framework's own refusal logic, unchanged below, operates on it)."""
    if pfx != "fw":
        text = re.sub(r"(?<![A-Za-z0-9_])%s:" % re.escape(pfx), "fw:", text)
    if ns != FW:
        text = text.replace("<" + ns, "<" + FW)
    return text


def _alias_out(text, ns, pfx):
    """The reverse of _alias_in, applied just before anything is written back to disk."""
    if ns != FW:
        text = text.replace("<" + FW, "<" + ns)
    if pfx != "fw":
        text = re.sub(r"(?<![A-Za-z0-9_])fw:", pfx + ":", text)
    return text


# ---- the register file ----

STD_PREFIXES = {"rdfs": "http://www.w3.org/2000/01/rdf-schema#", "xsd": "http://www.w3.org/2001/XMLSchema#"}   # standard vocabularies the tool's own records use; an adopting register that never used one of them yet (or a serializer that drops an unused @prefix line) still needs it declared


def _ensure_prefixes(text):
    missing = [p for p, iri in STD_PREFIXES.items() if not re.search(r"@prefix\s+%s:\s*<" % re.escape(p), text)]
    if not missing:
        return text
    return "".join("@prefix %s: <%s> .\n" % (p, STD_PREFIXES[p]) for p in missing) + text


def num_of(txt, what):
    """A number written in the register's Turtle: a bare decimal (5.0) or a typed literal ("5"^^xsd:decimal, 5, "5.0"^^xsd:float); anything else is refused with a message, never a traceback (course-management handover, 2026-11-12)."""
    m = re.match(r'^"?([-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?)"?(?:\^\^\S+)?$', txt.strip())
    if not m:
        raise SystemExit("REFUSED: %s is not a number the tool can read: %r" % (what, txt.strip()))
    return float(m.group(1))


class Reg:
    def __init__(self, path, lineage, prefix):
        self.ns, self.pfx, local = resolve_lineage_ns(path, lineage)
        self.adopting = (self.ns != FW or self.pfx != "fw")
        self.path, self.L, self.P = path, "fw:" + local, prefix
        raw = open(path, encoding="utf-8").read()
        self.s = _ensure_prefixes(_alias_in(raw, self.ns, self.pfx) if self.adopting else raw)

    def has(self, ident):
        return re.search(r"^fw:%s\s" % re.escape(ident), self.s, re.M) is not None

    def append(self, text):
        self.s = self.s.rstrip("\n") + "\n" + text.rstrip("\n") + "\n"

    def story_ident(self, key):
        """The local name KEY actually refers to (C3): the legacy ST_<P>_<key> pattern this framework mints its own stories with, if a story of that
        name exists; otherwise KEY itself when a backlog:Story of that exact name already exists in the register -- so a story authored under the
        adopting register's own naming convention is found by its own identity, never forced into this framework's name pattern."""
        legacy = "ST_%s_%s" % (self.P, key)
        if re.search(r"^fw:%s\s+a\s+backlog:Story\b" % re.escape(legacy), self.s, re.M):
            return legacy
        if re.search(r"^fw:%s\s+a\s+backlog:Story\b" % re.escape(key), self.s, re.M):
            return key
        raise SystemExit("REFUSED: no story %s in the register" % key)

    def story_block(self, key):
        """The story's own statement, however its properties were ordered or which one its writer put last (C3/C5): from its own
        line to the line before the next top-level subject, the same stop rule used for a planned box's own block below."""
        sid = self.story_ident(key)
        m = re.search(r"^fw:%s a backlog:Story\b(?:(?!\nfw:|\n#).)*" % re.escape(sid), self.s, re.M | re.S)
        if not m:
            raise SystemExit("REFUSED: no story %s in the register" % key)
        return m

    def story_value(self, key, prop):
        m = re.search(r"backlog:%s ([^;\n]+?)\s*[;.](?=\s|$)" % prop, self.story_block(key).group(0))
        return m.group(1).strip() if m else None

    def effort_of_story(self, key):
        """A story's effort (book-ontology handover, 2026-11-10): hasEffort when present on the story itself, otherwise
        hasEffortEstimate of the backlog:CostEstimate it hasCostEstimate -- never zero or refused merely because a
        register built on the validator's own cost-estimate vocabulary carries effort that way instead. Read across
        every one of the story's own top-level statements, and then every one of that cost estimate's own, not only
        the block that first declares each one's type."""
        sid = self.story_ident(key)
        blk = whole_subject_text(self, sid)
        m = re.search(r"backlog:hasEffort\s+([^;\n]+?)\s*[;.](?=\s|$)", blk)
        if m:
            return num_of(m.group(1), "hasEffort of story %s" % key)
        m = re.search(r"backlog:hasCostEstimate\s+fw:([^;,.\s]+)", blk)
        if m:
            m2 = re.search(r"backlog:hasEffortEstimate\s+([^;\n]+?)\s*[;.](?=\s|$)", whole_subject_text(self, m.group(1)))
            if m2:
                return num_of(m2.group(1), "hasEffortEstimate of story %s" % key)
        raise SystemExit("REFUSED: story %s has no effort: neither hasEffort nor hasCostEstimate/hasEffortEstimate" % key)

    def set_state(self, key, old, new):
        m = self.story_block(key)
        blk = m.group(0)
        if "backlog:hasState backlog:%s ;" % old not in blk:
            raise SystemExit("REFUSED: story %s is not %s" % (key, old))
        self.s = self.s[:m.start()] + blk.replace("backlog:hasState backlog:%s ;" % old, "backlog:hasState backlog:%s ;" % new, 1) + self.s[m.end():]

    def to_disk(self, text):
        """TEXT, in this object's working (fw:) space, translated back to the register's own real spelling."""
        return _alias_out(text, self.ns, self.pfx) if self.adopting else text

    def save(self):
        open(self.path, "w", encoding="utf-8").write(self.to_disk(self.s))


TASK_KINDS = {"architecture": ("Architecture", "backlog:Task_ArchitectureDefinition", "The task defines the architecture the acceptance criterion tests"),
              "design": ("Design", "backlog:Task_DesignDefinition", "The task designs what the acceptance criterion tests"),
              "build": ("Build", "backlog:Task_Implementation", "The task builds what the acceptance criterion tests"),
              "verification": ("Verification", "backlog:Task_Verification", "The task verifies what the acceptance criterion tests"),
              "analysis": ("Analysis", "backlog:Task_SystemAnalysis", "The task analyses what the acceptance criterion tests"),
              "requirements": ("Requirements", "backlog:Task_RequirementsDefinition", "The task defines the requirements the acceptance criterion tests"),
              "validation": ("Validation", "backlog:Task_Validation", "The task validates that what the acceptance criterion tests meets the need"),
              "integration": ("Integration", "backlog:Task_Integration", "The task integrates what the acceptance criterion tests"),
              "correction": ("Correction", "backlog:Task_MaintenanceTask", "The task corrects what review or verification found in what the acceptance criterion tests")}
NO_CONCERN = "No design concern applies: the change is to tooling or records and is checked by probes."
KNOWN_MODEL_LEVELS = {"Level_Analysis", "Level_Design"}   # the two individuals of backlog:ModelLevel (owl:oneOf in the T-Box)
KNOWN_MODEL_KINDS = {"Kind_ClassDiagram", "Kind_ObjectDiagram", "Kind_PackageDiagram", "Kind_CompositeStructure", "Kind_ComponentDiagram", "Kind_DeploymentDiagram", "Kind_ProfileDiagram", "Kind_UseCaseDiagram", "Kind_ActivityDiagram", "Kind_StateMachineDiagram", "Kind_SequenceDiagram", "Kind_CommunicationDiagram", "Kind_TimingDiagram", "Kind_InteractionOverview"}
TASK_ORDER = ("Analysis", "Requirements", "Architecture", "Design", "Build", "Integration", "Verification", "Validation", "Correction")   # the order a story's work runs in


def parse_keys(arg):
    """`KEY` or `KEY:design+build+verification`, comma separated: the story keys and, for each, the task names to record (a bare KEY is the legacy single build task, kept so earlier boxes stay reproducible; a story is opened with its kinds)."""
    keys, kinds = [], {}
    for item in arg.split(","):
        k, _, ks = item.partition(":")
        names = set()
        for x in (ks.split("+") if ks else ["build"]):
            if x.strip().lower() not in TASK_KINDS:
                raise SystemExit("REFUSED: %s is not a task kind (analysis, requirements, architecture, design, build, integration, verification, validation, correction)" % x)
            names.add(TASK_KINDS[x.strip().lower()][0])
        keys.append(k)
        kinds[k] = sorted(names, key=TASK_ORDER.index)
    return keys, kinds


def tname(P, k, name):
    return "T_%s_%s_%s" % (P, k, name)


def tsuf(name):
    """The task's suffix in the identifiers of its readiness check: none for the build task, which keeps the names every earlier box wrote."""
    return "" if name == "Build" else "_" + name


def tasks_of_story(reg, P, n, k):
    """The task names of story K in box N, read from the planning event that produced them (producesTask)."""
    m = re.search(r"^fw:Plan_%s_%d_%s a backlog:PlanningEvent .*?backlog:producesTask ([^.\n]+?) \." % (re.escape(P), n, re.escape(k)), reg.s, re.M | re.S)
    if not m:
        return ["Build"]
    return [x.strip().rsplit("_", 1)[-1] for x in m.group(1).split(",")]


def box_ids(P, n):
    return dict(it="It_%s_%d" % (P, n), plan="Ceremony_%s_Planning%d" % (P, n), rel="Rel_%s_%d" % (P, n),
                dplan="DPlan_%s_%d" % (P, n), act="Act_%s_%d_Validate" % (P, n), run="Run_%s_%d_Validate" % (P, n),
                review="Review_%s_%d" % (P, n), retro="Retro_%s_%d" % (P, n))


def opening_ids(P, n, keys, tasks=None, it=None, groomed=()):
    """Every identifier the opening of box n writes. v3.10.0: the box's own Iteration is IT (found by its link) when given, and a story in GROOMED
    was groomed in advance, so the opening wrote no refinement of its own name for it; the rest is derived from the box number and the story keys."""
    ids = box_ids(P, n)
    out = [it or ids["it"], ids["plan"], ids["dplan"], ids["act"]]
    for k in keys:
        out += ([] if k in groomed else ["Ref_%s_%d_%s" % (P, n, k)]) + ["Chk_%s_%d_%s" % (P, n, k), "Plan_%s_%d_%s" % (P, n, k),
                "Ev%d_ST_%s_%s_T_Refine" % (n, P, k), "Ev%d_ST_%s_%s_T_Start" % (n, P, k)]
        out += ["K_%s_%d_%s_%s" % (P, n, k, x) for x in ("AC", "Size", "Dep", "Input")]
        for nm in (tasks or {}).get(k, ["Build"]):
            out += [tname(P, k, nm), "Chk_%s_%d_T_%s%s" % (P, n, k, tsuf(nm))]
            out += ["K_%s_%d_T_%s%s_%s" % (P, n, k, tsuf(nm), x) for x in ("AC", "Size", "Dep", "Input")]
            out += ["Ev%d_%s_%s" % (n, tname(P, k, nm), x) for x in ("T_Decompose", "T_RefinedToReady", "T_Start")]
    return out


TASK_RECORD = r"^fw:%s a backlog:ExecutionTask .*?backlog:startedAt \"[^\"]+\"\^\^xsd:dateTime(?: ;\s*backlog:hasRationale \"(?:[^\"\\]|\\.)*\")* \."


def find_task_record(text, tn):
    """A started task's own record, up to its closing full stop, with or without the rationale an urgent pause leaves after its start (v3.10.0)."""
    return re.search(TASK_RECORD % re.escape(tn), text, re.M | re.S)


def groomed_stories(text, it, story_of):
    """The keys whose story was groomed in advance for the iteration IT: a refinement that refines the story, grooms it for IT, and was made before IT started.
    Such a story has no refinement of the tool's own name, because the opening wrote none (v3.6.0). A refinement added after the box started (by hand) does not
    count, so the tool's own refinement is still expected then. STORY_OF maps each key to its story's local name."""
    g = rdflib.Graph(); g.parse(data=text, format="turtle"); N = rdflib.Namespace(FW)
    start = g.value(N[it], BB.iterationStart)
    def before(r):
        at = g.value(r, BB.refinedAt)
        if start is None or at is None: return False   # a refinement with no time, or a box with no start, is not shown to be made in advance
        a, b = at.toPython(), start.toPython()
        if (a.tzinfo is None) != (b.tzinfo is None):
            a = a.replace(tzinfo=datetime.timezone.utc) if a.tzinfo is None else a; b = b.replace(tzinfo=datetime.timezone.utc) if b.tzinfo is None else b
        return a < b
    return {k for k, sid in story_of.items()
            if any((r, BB.groomsForIteration, N[it]) in g and before(r) for r in g.subjects(BB.refines, N[sid]))}


def missing_opening_ids(text, P, n, keys, tasks, it, groomed):
    """The names the opening wrote that the register no longer holds (v3.10.0: the box's iteration found by its link, no tool-named refinement for a story groomed in advance)."""
    return [i for i in opening_ids(P, n, keys, tasks, it=it, groomed=groomed) if not re.search(r"^fw:%s\s" % re.escape(i), text, re.M)]


def check_opening_names(text, P, n, keys, tasks, L, story_of):
    """The close's refusal of a name changed by hand (v3.10.0): the box's iteration is found by its link, a story groomed in advance expects no refinement of the tool's own name, and every other name the opening wrote must still be there."""
    it = resolve_it_id(type("Text", (), {"s": text})(), P, n, L)
    groomed = groomed_stories(text, it, story_of)
    gone = missing_opening_ids(text, P, n, keys, tasks, it, groomed)
    if gone:
        raise SystemExit("REFUSED: %d identifier(s) written at the opening of box %d are gone, so a name was changed by hand: %s" % (len(gone), n, ", ".join(gone[:3])))


def whole_subject_text(reg, subj):
    """Every top-level statement SUBJ (a bare local name, no "fw:" prefix) appears as, concatenated: an adopting register
    may write one subject's properties as a single block, or (as this framework's own register does, growing by appends
    over time) as several separate statements scattered through the file. A check that only reads the first such block
    misses whatever a later, separate statement adds -- the mistake this exists to avoid."""
    return "\n".join(m.group(0) for m in re.finditer(r"^fw:%s\b(?:(?!\nfw:|\n#).)*" % re.escape(subj), reg.s, re.M | re.S))


def effort_of_rdflib(g, B, subject):
    """A story's (or other work item's) effort read through rdflib (book-ontology handover, 2026-11-10): hasEffort
    when present, otherwise hasEffortEstimate of the backlog:CostEstimate it hasCostEstimate -- the same fallback as
    Reg.effort_of_story, for the rdflib-graph callers (cmd_baseline here, and backlog_date_plan) that read the register
    as a graph rather than as text."""
    from rdflib import URIRef
    v = g.value(subject, URIRef(B + "hasEffort"))
    if v is not None:
        return float(v)
    ce = g.value(subject, URIRef(B + "hasCostEstimate"))
    if ce is not None:
        v2 = g.value(ce, URIRef(B + "hasEffortEstimate"))
        if v2 is not None:
            return float(v2)
    return 0.0


def register_root_iri(reg):
    """The register's own root individual, as the full IRI the external lineage-steps tool (which reads the file
    directly, outside this tool's internal "fw:" alias) is given: found by its own marker, backlog:isRegisterRoot true,
    not assumed to be named "Register" (an adopting register may root itself under another name, e.g. IPage's own
    "pcl:Backlog"). The marker's own statement always carries its subject, whether that statement stands alone (this
    framework's own register writes it as a lone "fw:Register backlog:isRegisterRoot true .") or sits inside a longer
    block, so one pass over every top-level statement is enough -- no need to gather a subject's other statements too."""
    for m in re.finditer(r"^fw:(\S+)\b(?:(?!\nfw:|\n#).)*", reg.s, re.M | re.S):
        if re.search(r"backlog:isRegisterRoot\s+true\b", m.group(0)):
            return reg.ns + m.group(1)
    return reg.ns + "Register"


def resolve_it_id(reg, P, n, L):
    """The real identifier of box n's own Iteration (C5): a pre-planned box may already carry one in the register under its
    own naming convention, not this tool's assumed "It_P_n" (IPage's own planner, for instance, writes "It4_1", no underscore).
    Found by belonging to this lineage and an hasIdentifier ending "-BOX-<n>", the one suffix every planner of a box, this
    tool included, already writes -- never by guessing the local name from the box number. The two properties may sit in
    separate statements for the same subject (whole_subject_text), not only in the block that first declares the type.
    Falls back to this tool's own "It_P_n" pattern when no such Iteration is found (a box not yet planned, about to be
    created fresh by this run)."""
    for subj in sorted(set(re.findall(r"^fw:(\S+) a backlog:Iteration\b", reg.s, re.M))):
        blk = whole_subject_text(reg, subj)
        if ("backlog:belongsToLineage %s" % L) in blk and re.search(r'backlog:hasIdentifier\s+"[^"]*-BOX-%d"' % n, blk):
            return subj
    return "It_%s_%d" % (P, n)


def read_box(reg, n):
    ids = box_ids(reg.P, n)
    ids["it"] = resolve_it_id(reg, reg.P, n, reg.L)
    m = re.search(r"^fw:%s a backlog:Iteration .*?backlog:iterationStart \"([^\"]+)\"" % ids["it"], reg.s, re.M | re.S)
    if not m:
        raise SystemExit("REFUSED: box %d is not open" % n)
    st = re.search(r"^fw:%s a backlog:Iteration .*?backlog:hasState backlog:(\w+)" % ids["it"], reg.s, re.M | re.S).group(1)
    stories = re.findall(r"backlog:plansItem fw:ST_%s_(\w+) ;" % reg.P, reg.s[reg.s.index("fw:%s a " % ids["plan"]):]) if reg.has(ids["plan"]) else []
    return ids, m.group(1), st


# ---- commands ----


# ---- an agentic lineage records who acts (Lineage 24) ----
AGENTS = (("Builder", "The builder agent: the session that does the work of a box"), ("Overseer", "The overseeing agent: the agent monitor, which reads the register and reports what needs attention"),
          ("Verifier", "The verifying agent: an agent that did not do the work and judges it against the evidence"), ("Approver", "The approving agent: the register validator, which accepts the box only if the register holds no new violation"))

def is_agentic(reg):
    """True when the lineage's own statement adopts RS_AgentAccountability, wherever that rule sits among its properties (C9/C10):
    read over every one of the lineage's own top-level statements (whole_subject_text), not just its first block or the
    neighbourhood of backlog:openedWithProfile — an adopting register may carry the rule set on a separate property
    (e.g. backlog:adoptsRuleSet, listed earlier in an alphabetically-ordered serialization) rather than beside that one,
    and this framework's own register, which grows by separate appended statements for the same subject, may carry it in
    a later statement than the lineage's own type declaration."""
    return "RS_AgentAccountability" in whole_subject_text(reg, reg.L[3:] if reg.L.startswith("fw:") else reg.L)

def run_id(P, n, role): return "fw:Run_%s_%d_%s" % (P, n, role)

def agent_defs(reg):
    return "".join("fw:Exec_%s a backlog:Executor_SingleAgent ; rdfs:label \"%s\"@en .\n" % (r, d) for r, d in AGENTS if not reg.has("Exec_" + r))

def agent_run(P, n, role, t, version):
    return "%s a backlog:ExecutorInstance , backlog:Executor_SingleAgent ; backlog:instanceOf fw:Exec_%s ; backlog:instantiatedFromVersion \"%s\" ; backlog:instantiatedAt %s ." % (run_id(P, n, role), role, version, dt(t))

def made_by(recs, P, n):
    """Every move the tool records names the run that made it."""
    return [r.replace("backlog:transitionedBy backlog:Builder", "backlog:transitionedBy backlog:Builder ; backlog:transitionedByExecutor %s" % run_id(P, n, "Builder")) for r in recs]

import hashlib

BRIDGE = """@prefix agsys: <http://example.org/agentic-systems#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
fw:StartWay_Request a agsys:StartWay ; rdfs:label "On the builder's request"@en .
fw:AccessRoute_FileSystem a agsys:AccessRoute ; rdfs:label "The working tree of the package, on the file system of the session"@en ."""


def tree_digest(root, reg_path):
    """sha256 over the governed files that differ from the published tree (path and content: changed, new, removed, the old path of a renamed file, and git-ignored files) and over the register itself; the review notes and briefs, where the verifier writes, stay out."""
    h = hashlib.sha256()
    for f in governed_changed(root, reg=reg_path):
        if f.startswith("06-package-provenance/reviews/") or os.path.join(root, f) == os.path.realpath(reg_path):
            continue
        p = os.path.join(root, f)
        h.update(f.encode()); h.update(open(p, "rb").read() if os.path.isfile(p) else b"<removed>")
    h.update(b"<register>"); h.update(open(reg_path, "rb").read())
    return h.hexdigest()


def file_digest(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def cmd_freeze(reg, root, brief):
    p = os.path.join(root, brief)
    if not os.path.isfile(p) or os.path.getsize(p) == 0:
        raise SystemExit("REFUSED: the brief %s does not exist or is empty" % brief)
    fz = {"frozen_at": now(), "plan_digest": file_digest(p), "tree_digest": tree_digest(root, reg.path)}
    json.dump(fz, open(p + ".frozen.json", "w"))
    print("frozen at %s: plan %s..., governed files %s..." % (fz["frozen_at"], fz["plan_digest"][:12], fz["tree_digest"][:12]))


def escalation_items(text):
    out, on = [], False
    for ln in text.splitlines():
        if ln.startswith("== Escalation"): on = True
        elif on and ln.strip().startswith("- "): out.append(ln.strip()[2:])
    clean = lambda s: re.sub(r"\bRel_\w+", "a deployment unit", re.sub(r"\bIt_\w+", "an iteration", re.sub(r"\b(ST|T|Run|Ev|Obj)_\w+", "a record", s)))
    return [clean(x) for x in out]

TOOL_VERSION = "3.6.0"

def has_own_kickoff(text, L):
    """True when the register holds a kick-off of this lineage itself; the kick-off of another lineage does not count (Lineage 24, held by a probe in Lineage 25)."""
    return re.search(r"backlog:kicksOffLineage\s+(?:fw:|<http://example.org/backlog-framework-register#)%s\b" % re.escape(L[3:]), text) is not None


def _date_plan():
    import importlib.util
    f = sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "backlog_date_plan_v*.py")), key=lambda x: [int(y) for y in re.findall(r"_v(\d+)_(\d+)_(\d+)", x)[0]])
    if not f: return None
    sp = importlib.util.spec_from_file_location("backlog_date_plan_mod", f[-1]); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return m


def base_plan_of(reg, it):
    """The current base plan of the box whose Iteration is IT (a bare local name): a backlog:PlanBaseline that points to the box by baselineFor and carries isCurrentBaseline true, under whatever name and prefix the register gives it (the register is read with its own prefix as fw:). Every statement of the subject is read (whole_subject_text). None when there is none."""
    for subj in sorted(set(re.findall(r"^fw:(\S+) a [^\n]*\bbacklog:PlanBaseline\b", reg.s, re.M))):
        blk = whole_subject_text(reg, subj)
        if re.search(r"backlog:baselineFor\s+fw:%s\b" % re.escape(it), blk) and re.search(r"backlog:isCurrentBaseline\s+true\b", blk):
            return subj
    return None


def has_base_plan(reg, P, n, it):
    """A base plan of box n exists: found by its link to the box, else by this tool's own name."""
    return base_plan_of(reg, it) is not None or reg.has("PB_%s_%d" % (P, n))


def carry_over_clause(reg, it, finished):
    """The members of box IT that this close does not finish, named on the closing review as carried forward on purpose (the shape IterationNotCleanedShape asks every member of a closed iteration to be Done or flagged): a story planned into the box and not opened in it stays Proposed and is carried. FINISHED is the set of story names this close finishes. Returns the clause to append to the review statement, or ''."""
    out = []
    for subj in sorted(set(re.findall(r"^fw:(\S+) a backlog:Story\b", reg.s, re.M))):
        if subj in finished:
            continue
        blk = whole_subject_text(reg, subj)
        member = any(re.search(r"\bfw:%s\b" % re.escape(it), m.group(1)) for m in re.finditer(r"backlog:memberOfContainer\s+(.*?)(?:;|\s\.(?:\s|$))", blk, re.S))
        if member and not re.search(r"backlog:hasState\s+backlog:Done\b", blk):
            out.append("fw:" + subj)
    return (" ; backlog:flagsForCarryOver " + " , ".join(out)) if out else ""


def cmd_baseline(reg, n, buffer=1.5):
    """The base plan of box n: its start, and an end predicted from the effort of its stories and the pace delivered in earlier boxes. Refused when the register holds no pace to predict from."""
    P = reg.P
    ids = box_ids(P, n)
    ids["it"] = resolve_it_id(reg, P, n, reg.L)
    bid = "PB_%s_%d" % (P, n)
    if not reg.has(ids["it"]):
        raise SystemExit("REFUSED: box %d is not open" % n)
    if has_base_plan(reg, P, n, ids["it"]):
        raise SystemExit("REFUSED: box %d already has a base plan; moving it is a Rebaseline decided by the Owner" % n)
    dp = _date_plan()
    if dp is None:
        raise SystemExit("REFUSED: no backlog_date_plan beside this tool, so no pace to predict from")
    from rdflib import Graph, URIRef
    reg.save()
    g = Graph(); g.parse(reg.path, format="turtle")
    B = dp.B
    it = URIRef(reg.ns + ids["it"])
    vel_s = dp.samples(g)
    if not vel_s:
        raise SystemExit("REFUSED: the register holds no pair of consecutive boxes with delivered effort: there is no pace to predict the end of box %d from" % n)
    import statistics
    vel = statistics.median(vel_s)
    stories = [g.value(ev, URIRef(B + "plansItem")) for ev in g.subjects(URIRef(B + "plannedInto"), it)]
    pts = sum(effort_of_rdflib(g, B, st) for st in stories if st is not None)
    start = g.value(it, URIRef(B + "iterationStart"))
    t0 = dp.dt(start)
    end = t0 + datetime.timedelta(hours=(pts / vel) * buffer)
    tb = tick()
    reg.append("fw:%s a backlog:PlanBaseline ; rdfs:label \"Base plan of box %d\"@en ;\n    backlog:baselineFor fw:%s ; backlog:baselinedAt %s ; backlog:isCurrentBaseline true ;\n"
               "    backlog:hasBaselineStart %s ; backlog:hasBaselineEnd %s ;\n"
               "    rdfs:comment \"Predicted end of the box: %s points of its stories at the median delivered pace of %.2f points per elapsed hour (%d pair(s) of earlier boxes), times a buffer of %s.\"@en ."
               % (bid, n, ids["it"], dt(tb), dt(t0.strftime("%Y-%m-%dT%H:%M:%SZ")), dt(end.strftime("%Y-%m-%dT%H:%M:%SZ")), pts, vel, len(vel_s), buffer))
    reg.save()
    print("base plan of box %d: ends %s (%s points at %.2f points per hour, buffer %s)" % (n, end.strftime("%Y-%m-%d %H:%MZ"), pts, vel, buffer))
    # the objectives these stories move, against the end of the box
    for st in stories:
        for obj in g.subjects(URIRef(B + "metricMovableBy"), st):
            for cp in g.objects(obj, URIRef(B + "hasCheckpoint")):
                d = dp.dt(g.value(cp, URIRef(B + "checkpointDate")))
                if d and d < end:
                    print("WARNING: the checkpoint %s of %s is dated %s, before this box is planned to end (%s)" % (str(cp).rsplit("#", 1)[-1], str(obj).rsplit("#", 1)[-1], d.strftime("%Y-%m-%d %H:%MZ"), end.strftime("%Y-%m-%d %H:%MZ")))


BL_NS = "http://example.org/backlog#"
EVIDENCE_SUPERCLASSES = {"Evidence"}   # the classes a TestEvidence record is a kind of in the T-box; the guard reads types without inference, so each is written on the record when owed


def obligations_of(reg):
    """The Required obligations the lineage adopts, read from the register by their links: {task type local name: [(class, kind, level, depth)]}."""
    from rdflib import Graph, URIRef, RDF
    g = Graph(); g.parse(data=reg.s, format="turtle")
    B = lambda x: URIRef(BL_NS + x)
    loc = lambda u: str(u).split("#")[-1] if u is not None else None
    lin = [u for u in g.subjects(RDF.type, B("Lineage")) if str(u).split("#")[-1] == reg.L.replace("fw:", "")]
    sets = {o for l in lin for o in g.objects(l, B("adoptsObligationSet"))}
    out = {}
    for ob in g.subjects(RDF.type, B("StageObligation")):
        if g.value(ob, B("inObligationSet")) not in sets or loc(g.value(ob, B("obligationSeverity"))) != "Oblig_Required":
            continue
        tt, cls = loc(g.value(ob, B("obligationOfTaskType"))), loc(g.value(ob, B("owesClass")))
        if tt and cls:
            out.setdefault(tt, []).append((cls, loc(g.value(ob, B("owesKind"))), loc(g.value(ob, B("owesLevel"))), loc(g.value(ob, B("owesDepth")))))
    return {t: sorted(v, key=lambda x: tuple(y or "" for y in x)) for t, v in out.items()}


def owed_lines(reg, kinds):
    """What each typed task of the box will owe at its close, one line per task, saying what this tool writes (G236, gap 3)."""
    ob = obligations_of(reg)
    lines = []
    for k, names in kinds.items():
        for nm in names:
            tt = TASK_KINDS[nm.lower()][1].replace("backlog:", "")
            for cls, kind, level, depth in ob.get(tt, []):
                what = cls + "".join(" %s" % x for x in (kind, level, depth) if x)
                if cls == "ModelArtifact" and nm.lower() in ("design", "architecture"):
                    how = "written by the close from the spec's model_kind or model_kinds"
                elif cls == "TestEvidence" or cls in EVIDENCE_SUPERCLASSES:
                    how = "written by the close on the task's evidence"
                else:
                    how = "not written by this tool: supply it in the register"
                lines.append("the %s task of story %s owes %s (%s)" % (nm.lower(), k, what, how))
    return lines


def register_facts(reg, ids, keys, sid):
    """What the register already says about each story of a box (box 58, IPage handovers of 2026-11-17 and 2026-11-18): the grooming that names this box
    (a refinement that refines the story and groomsForIteration the box), the Definition of Done the story applies, the concerns it declares, and what
    decides each readiness criterion (acceptance criterion present, effort, open dependencies, open impediments)."""
    g = rdflib.Graph()
    try:
        g.parse(data=reg.s, format="turtle")
    except Exception as e:
        raise SystemExit("REFUSED: the register cannot be read as Turtle (%s)" % str(e).splitlines()[0][:100])
    N = rdflib.Namespace(FW); it = N[ids["it"]]   # the working text names the register's own namespace as fw: (an adopting register is aliased in), so facts are read in that one
    done = (BB.Done, BB.Cancelled)
    out = {}
    for k in keys:
        s_ = N[sid[k]]
        d = {}
        d["refinements"] = sorted(r for r in g.subjects(BB.refines, s_) if (r, BB.groomsForIteration, it) in g)
        d["dods"] = sorted(g.objects(s_, BB.appliesDefinitionOfDone))
        d["concerns"] = sorted(g.objects(s_, BB.hasApplicableConcern))
        d["noconcern"] = bool(list(g.objects(s_, BB.hasNoApplicableConcern)))
        d["ac"] = bool(list(g.objects(s_, BB.hasAcceptanceCriterion)))
        d["open_deps"] = sorted(x for x in g.objects(s_, BB.dependsOn) if not any((x, BB.hasState, dn) in g for dn in done))
        d["impediments"] = sorted(i_ for i_ in g.subjects(BB.impedes, s_) if not list(g.objects(i_, BB.resolvedAt)))
        out[k] = d
    return out


def loc_of(iri):
    """The local name of a node, for a message."""
    t = str(iri)
    return re.split(r"[#/]", t)[-1]


def ref_of(reg, iri):
    """A node as the working text names it: the aliased fw: form when it is in the register's own namespace (read as fw: in the working text), else the full IRI."""
    t = str(iri)
    return "fw:" + t[len(FW):] if t.startswith(FW) else "<%s>" % t


def cmd_open(reg, root, n, title, goal, keys, capacity, allow=(), integrity=2, kinds=None):
    kinds = kinds or {}
    P, L = reg.P, reg.L
    ids = box_ids(P, n)
    ids["it"] = resolve_it_id(reg, P, n, L)   # C5: a planned box's real identifier, not this tool's assumed "It_P_n"
    planned = None
    if reg.has(ids["it"]):
        stmt = re.search(r"^fw:%s a backlog:Iteration ;(?:(?!\nfw:|\n#).)*" % ids["it"], reg.s, re.M | re.S).group(0)
        if "backlog:hasState backlog:Proposed" not in stmt or "backlog:iterationStart" in stmt:
            raise SystemExit("REFUSED: box %d already has records" % n)
        if ("backlog:belongsToLineage %s" % L) not in stmt:
            raise SystemExit("REFUSED: box %d is planned in another lineage" % n)
        if not (re.search(r"backlog:hasState\s+backlog:Proposed\s*;", stmt) and re.search(r"backlog:hasCapacity\s+[\d.]+\s*;", stmt)):
            raise SystemExit("REFUSED: box %d is planned with its state and capacity laid out in a way this tool cannot open in place" % n)
        planned = True
        for k in keys:   # a story is a member of a planned box in its own block or in a line appended after it (C3: found by its own identity, never forced into ST_<P>_<key>)
            sidk = reg.story_ident(k)
            if not (re.search(r"backlog:memberOfContainer[^;]*\bfw:%s\b" % ids["it"], reg.story_block(k).group(0))
                    or re.search(r"^fw:%s backlog:memberOfContainer[^.\n]*\bfw:%s\b" % (re.escape(sidk), ids["it"]), reg.s, re.M)):
                raise SystemExit("REFUSED: story %s is not a member of the planned box %d" % (k, n))
    subprocess.run(["git", "-C", root, "fetch", "-q", "origin"], capture_output=True)
    dirty = governed_changed(root, allow=allow, reg=reg)
    if dirty:
        raise SystemExit("REFUSED: governed files already differ from the published tree, so work began before the box was opened: " + ", ".join(dirty))
    for k in keys:
        if reg.story_value(k, "hasState") != "backlog:Proposed":
            raise SystemExit("REFUSED: story %s is not Proposed" % k)
    sid0 = {k: reg.story_ident(k) for k in keys}
    facts = register_facts(reg, ids, keys, sid0)
    cap_eff = float(capacity)
    if planned is not None:
        mc = re.search(r"backlog:hasCapacity\s+([\d.]+)\s*;", stmt)
        cap_eff = float(mc.group(1))
    total = 0.0
    for k in keys:   # each readiness criterion is decided from the register, never written as met without a check (IPage handover, box 58)
        f_ = facts[k]
        if not f_["ac"]:
            raise SystemExit("REFUSED: story %s has no acceptance criterion, so it is not ready for box %d" % (k, n))
        if f_["open_deps"]:
            raise SystemExit("REFUSED: story %s depends on work that is still open (%s), so it is not ready for box %d" % (k, ", ".join(sorted(loc_of(x) for x in f_["open_deps"])), n))
        if f_["impediments"]:
            raise SystemExit("REFUSED: story %s has an open impediment (%s), so it is not ready for box %d" % (k, ", ".join(sorted(loc_of(x) for x in f_["impediments"])), n))
        if f_["noconcern"] and "Architecture" in (kinds or {}).get(k, []):
            raise SystemExit("REFUSED: story %s states that no design concern applies, and an architecture task is planned for it; settle the story's grooming first" % k)
        total += float(reg.effort_of_story(k))
    if total > cap_eff:
        raise SystemExit("REFUSED: the effort of the stories (%s points) exceeds the capacity of box %d (%s points)" % (total, n, cap_eff))
    need_generic_dod = any(not facts[k]["dods"] for k in keys)
    if need_generic_dod and not reg.has("DoD_%s" % P):
        reg.append("fw:DoD_%s a backlog:DefinitionOfDone ; rdfs:label \"Definition of Done for the stories of Lineage 21\"@en ;\n    backlog:hasDoDCriterion fw:DoD_%s_1 , fw:DoD_%s_2 .\n"
                   "fw:DoD_%s_1 a backlog:DoDCriterion ; rdfs:label \"Evidence attests the acceptance criterion\"@en ;\n    rdfs:comment \"A test or a measured run of a tool attests the acceptance criterion, and the artifact it names exists.\" ;\n    backlog:hasCheckQuery \"ASK { ?e a backlog:TestEvidence . FILTER NOT EXISTS { ?e backlog:attestsCriterion ?c } }\" ; backlog:hasExpectedResult \"false\" ; backlog:hasCriterionStatus backlog:Holds .\n"
                   "fw:DoD_%s_2 a backlog:DoDCriterion ; rdfs:label \"The register validates\"@en ;\n    rdfs:comment \"The register validates with no violation after the box is closed.\" ;\n    backlog:hasCheckQuery \"backlog_validate: 0 sh:Violation.\" ; backlog:hasExpectedResult \"0 violations\" ; backlog:hasCriterionStatus backlog:Holds .\n" % (P, P, P, P, P))
    # the status being entered owes a kick-off recorded before the first start (RS_PlanBeforeStart) and the status itself
    if not has_own_kickoff(reg.s, L):  # this lineage's own kick-off, not any lineage's
        reg.save()
        steps = sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "backlog_lineage_steps_v*.py")), key=lambda x: [int(y) for y in re.findall(r"_v(\d+)_(\d+)_(\d+)", x)[0]])[-1]
        r = subprocess.run([sys.executable, steps, "plan", reg.path, "--lineage", reg.ns + reg.L[3:], "--container", register_root_iri(reg), "--by", "Builder"], capture_output=True, text=True)
        if r.returncode:
            raise SystemExit("REFUSED: the plan step failed: " + (r.stdout + r.stderr)[-400:])
        print(r.stdout.strip())
        raw = open(reg.path, encoding="utf-8").read()
        reg.s = _ensure_prefixes(_alias_in(raw, reg.ns, reg.pfx) if reg.adopting else raw)
    m = re.search(r"^%s a backlog:Lineage .*?backlog:hasLineageStatus backlog:(\w+)" % re.escape(L), reg.s, re.M | re.S)
    if m and m.group(1) in ("LS_Backlogged",):
        reg.s = reg.s[:m.start(1)] + "LS_InProgress" + reg.s[m.end(1):]
    # refinement and readiness, one second apart, before the box is planned
    sid = {k: reg.story_ident(k) for k in keys}   # C3: the local name each key actually refers to, resolved once
    recs = []
    dod_ref = {}
    for k in keys:
        names = kinds.get(k, ["Build"])
        dod_ref[k] = ref_of(reg, facts[k]["dods"][0]) if facts[k]["dods"] else "fw:DoD_%s" % P
        if facts[k]["concerns"] or facts[k]["noconcern"]:
            concern_text = ""   # the story already states its concerns: that statement stands
        elif "Architecture" in names:
            concern_text = " backlog:hasApplicableConcern backlog:Concern_Architecture ;"
        else:
            concern_text = " backlog:hasNoApplicableConcern \"%s\" ;" % NO_CONCERN
        t1 = tick()
        eff = reg.effort_of_story(k)
        if facts[k]["refinements"]:   # the story is already groomed for this box: that grooming stands and the planning cites it
            recs.append("fw:Ev%d_ST_%s_%s_T_Refine a backlog:TransitionEvent ; backlog:transitionedItem fw:%s ; backlog:viaTransition backlog:T_Refine ; backlog:transitionedAt %s ; backlog:transitionedBy backlog:Builder ; backlog:hasTransitionNote \"Made ready for box %d from the grooming the register already holds.\" ." % (n, P, k, sid[k], dt(t1), n))
        else:
            recs.append("fw:Ref_%s_%d_%s a backlog:RefinementEvent ; backlog:hasWorkKind backlog:WorkKind_Preparation ; backlog:refines fw:%s ; backlog:refinedAt %s ;\n"
                        "    backlog:hasRefinementOutcome \"Groomed for box %d: the acceptance criterion reads as a test, the effort is %s points, and the change is to shapes, tooling or records with probe checks.\" ;\n"
                        "    backlog:refinedBy backlog:Builder%s ." % (P, n, k, sid[k], dt(t1), n, eff, (" ; backlog:addressesConcern backlog:Concern_Architecture" if "Architecture" in names else "")))
            recs.append("fw:Ev%d_ST_%s_%s_T_Refine a backlog:TransitionEvent ; backlog:transitionedItem fw:%s ; backlog:viaTransition backlog:T_Refine ; backlog:transitionedAt %s ; backlog:transitionedBy backlog:Builder ; backlog:hasTransitionNote \"Groomed and made ready for box %d.\" ." % (n, P, k, sid[k], dt(t1), n))
        t2 = tick()
        recs.append("fw:Chk_%s_%d_%s a backlog:ReadinessCheck ; rdfs:label \"Readiness of the story %s\"@en ;\n    backlog:checksReadinessOf fw:%s ; backlog:readinessCheckedAt %s ;\n    backlog:hasReadinessCriterion fw:K_%s_%d_%s_AC , fw:K_%s_%d_%s_Size , fw:K_%s_%d_%s_Dep , fw:K_%s_%d_%s_Input ." % (P, n, k, k, sid[k], dt(t2), P, n, k, P, n, k, P, n, k, P, n, k))
        for suf, lab in (("AC", "The acceptance criterion reads as a test the validator can run"), ("Size", "The effort is estimated and fits the box"), ("Dep", "Nothing it depends on is open"), ("Input", "No decision of the Owner is waited on")):
            recs.append("fw:K_%s_%d_%s_%s a backlog:ReadinessCriterion ; rdfs:label \"%s\"@en ; backlog:criterionMet true ." % (P, n, k, suf, lab))
    tp = tick()
    recs.append("fw:%s a backlog:DeploymentPlan ; backlog:hasWorkKind backlog:WorkKind_Planning ; backlog:deploymentPlanForBox fw:%s ; backlog:plansDeploymentUnit fw:%s ; backlog:deploymentPlannedAt %s ." % (ids["dplan"], ids["it"], ids["rel"], dt(tp)))
    t0 = tick()
    if planned is None:
        recs.append("fw:%s a backlog:Iteration ; backlog:hasIdentifier \"%s-BOX-%d\" ; backlog:hasTitle \"%s\" ;\n    backlog:hasSprintGoal \"%s\" ;\n"
                    "    backlog:hasState backlog:InProgress ; backlog:iterationStart %s ;\n    backlog:hasCapacity %s ; backlog:belongsToLineage %s%s ." % (ids["it"], P, n, esc(title), esc(goal), dt(t0), float(capacity), L, (" ;\n    rdfs:comment \"Disclosed at the opening: these governed files already differed from the published tree, so work on them began before the box was open: %s.\"@en" % ", ".join(allow)) if allow else ""))
    else:  # the planned time-box is opened in place: its state, its start and (v3.13.0) the disclosure, nothing else
        pm = re.search(r"^fw:%s a backlog:Iteration ;(?:(?!\nfw:|\n#).)*?backlog:hasState\s+backlog:Proposed\s*;" % ids["it"], reg.s, re.M | re.S)
        blk = re.sub(r"backlog:hasState\s+backlog:Proposed\s*;", "backlog:hasState backlog:InProgress ; backlog:iterationStart %s ;" % dt(t0), pm.group(0), count=1)
        if allow:   # v3.13.0 (CT-S23, IPage handover of 2026-12-01): the disclosure is written as the create branch writes it, so the close reads it back
            blk = blk.replace("backlog:iterationStart %s ;" % dt(t0), "backlog:iterationStart %s ;\n    rdfs:comment \"Disclosed at the opening: these governed files already differed from the published tree, so work on them began before the box was open: %s.\"@en ;" % (dt(t0), ", ".join(allow)), 1)
        reg.s = reg.s[:pm.start()] + blk + reg.s[pm.end():]
    tpl = tick()
    recs.append("fw:%s a backlog:SprintPlanningCeremony ; backlog:hasWorkKind backlog:WorkKind_Planning ; backlog:ceremonyFor fw:%s ; backlog:heldAt %s ;\n    backlog:includesPlanningEvent %s ." % (ids["plan"], ids["it"], dt(tpl), " , ".join("fw:Plan_%s_%d_%s" % (P, n, k) for k in keys)))
    for k in keys:
        tq = tick()
        names = kinds.get(k, ["Build"])
        recs.append("fw:Plan_%s_%d_%s a backlog:PlanningEvent ; rdfs:label \"Story %s planned into box %d\"@en ;\n    backlog:plansItem fw:%s ; backlog:plannedInto fw:%s ; backlog:plannedAt %s ; backlog:plannedBy backlog:Builder ; backlog:producesTask %s ." % (P, n, k, k, n, sid[k], ids["it"], dt(tq), " , ".join("fw:" + tname(P, k, nm) for nm in names)))
        tss = None
        for nm in names:
            ttype, tlab = [(v[1], v[2]) for v in TASK_KINDS.values() if v[0] == nm][0]
            tdec = tick(); tck = tick(); trdy = tick(); tsk = tick(); tss = tick()
            tn = tname(P, k, nm)
            recs.append("fw:%s a backlog:ExecutionTask ; backlog:hasIdentifier \"T-%s-%s-%s\" ; backlog:hasState backlog:InProgress ;\n"
                        "    backlog:hasTaskType %s ; backlog:responsible %s ; backlog:memberOfContainer fw:%s ; backlog:appliesDefinitionOfDone %s ; backlog:belongsToLineage %s ;\n"
                        "    backlog:hasExecutionModality backlog:Mode_Automated ; backlog:startedAt %s ." % (tn, P, k.upper(), nm.upper(), ttype, DEFAULT_EXEC, ids["it"], dod_ref[k], L, dt(tsk)))
            kk = "K_%s_%d_T_%s%s" % (P, n, k, tsuf(nm))
            recs.append("fw:Chk_%s_%d_T_%s%s a backlog:ReadinessCheck ; rdfs:label \"Readiness of the %stask of story %s\"@en ;\n    backlog:checksReadinessOf fw:%s ; backlog:readinessCheckedAt %s ;\n    backlog:hasReadinessCriterion fw:%s_AC , fw:%s_Size , fw:%s_Dep , fw:%s_Input ." % (P, n, k, tsuf(nm), ("" if nm == "Build" else nm.lower() + " "), k, tn, dt(tck), kk, kk, kk, kk))
            for suf, lab in (("AC", tlab), ("Size", "The effort is estimated and fits the box"), ("Dep", "Nothing it depends on is open"), ("Input", "No decision of the Owner is waited on")):
                recs.append("fw:%s_%s a backlog:ReadinessCriterion ; rdfs:label \"%s\"@en ; backlog:criterionMet true ." % (kk, suf, lab))
            for via, t in (("T_Decompose", tdec), ("T_RefinedToReady", trdy), ("T_Start", tsk)):
                recs.append("fw:Ev%d_%s_%s a backlog:TransitionEvent ; backlog:transitionedItem fw:%s ; backlog:viaTransition backlog:%s ; backlog:transitionedAt %s ; backlog:transitionedBy backlog:Builder ." % (n, tn, via, tn, via, dt(t)))
        recs.append("fw:%s backlog:decomposesInto %s ; backlog:memberOfContainer fw:%s ;%s%s backlog:startedAt %s ." % (sid[k], " , ".join("fw:" + tname(P, k, nm) for nm in names), ids["it"], ("" if facts[k]["dods"] else " backlog:appliesDefinitionOfDone %s ;" % dod_ref[k]), concern_text, dt(tss)))
        recs.append("fw:Ev%d_ST_%s_%s_T_Start a backlog:TransitionEvent ; backlog:transitionedItem fw:%s ; backlog:viaTransition backlog:T_Start ; backlog:transitionedAt %s ; backlog:transitionedBy backlog:Builder ." % (n, P, k, sid[k], dt(tss)))
        reg.set_state(k, "Proposed", "InProgress")
    recs.append("fw:%s a backlog:ControlActivity ; rdfs:label \"Validate the register and run the probes before the box is reviewed\"@en ;\n    backlog:hasWorkKind backlog:WorkKind_Control ; backlog:plannedInBox fw:%s ." % (ids["act"], ids["it"]))
    if is_agentic(reg):
        recs = [r.replace("backlog:responsible " + DEFAULT_EXEC, "backlog:responsible " + run_id(P, n, "Builder")) for r in made_by(recs, P, n)]
        recs.insert(0, agent_run(P, n, "Builder", t0, TOOL_VERSION))
        for k in keys:
            recs.append("fw:%s backlog:responsible %s ; backlog:integrityLevel %d ." % (sid[k], run_id(P, n, "Builder"), integrity))
            for nm in kinds.get(k, ["Build"]):
                recs.append("fw:%s backlog:integrityLevel %d ." % (tname(P, k, nm), integrity))
        defs = agent_defs(reg)
        if defs: recs.insert(0, defs.rstrip("\n"))
    reg.append("\n# ---- box %d of %s: opened %s by backlog_box_step ----\n" % (n, L, t0) + "\n".join(recs))
    reg.save()
    print("box %d opened at %s; stories %s now InProgress" % (n, t0, ", ".join(keys)))
    if planned is not None:
        if has_base_plan(reg, P, n, resolve_it_id(reg, P, n, reg.L)):
            print("box %d was planned in advance: its base plan stands" % n)
            return
        print("box %d was planned in advance with no base plan: one is recorded now" % n)
    try:
        cmd_baseline(reg, n)
    except SystemExit as e:
        print("NO BASE PLAN: " + str(e))


def cmd_act(reg, n, key, note):
    ids, t0, st = read_box(reg, n)
    if st != "InProgress":
        raise SystemExit("REFUSED: box %d is not in progress" % n)
    named = re.findall(r"\bG\d{2,4}\b|\b[A-Za-z][A-Za-z0-9]*_[A-Za-z0-9_]+\b|\b(?:backlog|fw):\w+|\b[A-Z]{1,4}\d*-[A-Z]\d+\b", note)
    if named:
        raise SystemExit("REFUSED: the note names a modelled thing by identifier (%s). A connection is a link, not text: say it in words and record the link in the register." % ", ".join(sorted(set(named))))
    count = len(re.findall(r"^fw:Ckp_%s_%d_\d+ " % (reg.P, n), reg.s, re.M)) + 1
    t = tick()
    reg.append("fw:Ckp_%s_%d_%d a backlog:DailyCheckpoint ; rdfs:comment \"%s: %s\"@en ; backlog:hasWorkKind backlog:WorkKind_Monitoring ; backlog:checkpointOfBox fw:%s ; backlog:checkpointAt %s ;\n    backlog:openItemCount 0 ; backlog:inProgressItemCount %d ; backlog:doneItemCount 0 ." % (reg.P, n, count, key, esc(note), ids["it"], dt(t), len(re.findall(r"^fw:Plan_%s_%d_\w+ a " % (reg.P, n), reg.s, re.M))))
    reg.save()
    print("checkpoint %d of box %d at %s" % (count, n, t))


def validator_module():
    """The newest validator, loaded as a module (never run), when it offers what the shape check borrows from it: its own T-box, shapes, loader, reference A-box and
    severity-audit overlay and scope -- so this check judges a register with the validator's own choices, not copies of them. None when it does not."""
    import importlib.util
    v = validator()
    if not v:
        return None
    try:
        sp = importlib.util.spec_from_file_location("backlog_validate_as_module", v); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    except BaseException:
        return None
    need = ("TBOX", "SHAPES", "load", "reference_abox", "promoted_overlay", "lineage_rule_set_adopters", "_lineage_scope", "_latest_overlay")
    return m if all(hasattr(m, x) for x in need) else None


def shape_violations(text):
    """What the shapes that read what this tool writes find in a register text: the real pyshacl run, advanced mode, no inference, over T-box plus reference A-box plus the
    register, with only those shapes (copied from the shapes file, never re-derived), every shape the severity audit promotes, and every shape that holds a rule (the validator runs every rule first, and promoted shapes read what rules derive), graded as the validator grades them. Shapes outside those three sets are judged by the validator itself
    (a register-level adoption by the overlay; a lineage-level one by re-grading the results inside the adopting lineage's scope). Returns {(focus, 'Shape: message')} of Violations,
    or None when no shapes and T-box can be found."""
    from rdflib import Graph, Namespace, BNode, URIRef
    from rdflib.namespace import RDF
    import pyshacl, tempfile
    SH = Namespace("http://www.w3.org/ns/shacl#"); BL = Namespace("http://example.org/backlog#")
    m = validator_module()
    here = os.path.realpath(os.path.join(os.path.dirname(os.path.realpath(__file__)), ".."))
    shapes_path = m.SHAPES if m else latest_file(here, "02-shacl-safeguards", "backlog_shacl")
    tbox_path = m.TBOX if m else latest_file(here, "01-ontologies", "backlog_tbox")
    if not (shapes_path and tbox_path):
        return None
    fd, tmp = tempfile.mkstemp(suffix=".ttl"); os.close(fd)
    try:
        open(tmp, "w", encoding="utf-8").write(text)
        if m:
            dg = m.load([m.TBOX, m.reference_abox([tmp]), tmp])
            overlay = adopters = None
            try:
                overlay = m.promoted_overlay([tmp])
                adopters = m.lineage_rule_set_adopters([tmp])
                ovpath = overlay or (m._latest_overlay() if adopters else None)
            except SystemExit:
                ovpath = None
        else:
            dg = Graph(); dg.parse(tbox_path, format="turtle"); dg.parse(tmp, format="turtle"); overlay = adopters = ovpath = None
        sg = Graph(); sg.parse(shapes_path, format="turtle")
        base_sev = {x: o for x, o in sg.subject_objects(SH.severity) if isinstance(x, URIRef)}
        ovg = Graph()
        if ovpath:
            ovg.parse(ovpath, format="turtle")
        over_sev = {x: o for x, o in ovg.subject_objects(SH.severity) if isinstance(x, URIRef)}
        promoted = {x for x, o in over_sev.items() if base_sev.get(x) != o}
        rule_holders = sorted({x for x in sg.subjects(SH.rule, None) if isinstance(x, URIRef)})   # the validator runs EVERY rule first: statements they derive are read by promoted shapes (derivedContainerDependency, harnessComplete)
        names = [BL[n] for n in SHAPES_READ_BY_THE_TOOL] + sorted(promoted) + rule_holders
        red, seen, trip = Graph(), set(), set()
        def walk(n):
            if n in seen:
                return
            seen.add(n)
            for p_, o in sg.predicate_objects(n):
                trip.add((n, p_, o))
                if isinstance(o, BNode) or p_ in (SH.prefixes, SH.declare):
                    walk(o)
        for n in names:
            walk(n)
        for t_ in trip:
            red.add(t_)
        _, rg, _ = pyshacl.validate(dg, shacl_graph=red, advanced=True, inference="none")
        scope = m._lineage_scope(dg, adopters) if (m and adopters and not overlay) else None
        owner = {}
        for n in names:
            for c in set(sg.objects(n, SH.sparql)) | set(sg.objects(n, SH.property)):
                owner[c] = n
        out = set()
        for r in rg.subjects(RDF.type, SH.ValidationResult):
            shape = owner.get(rg.value(r, SH.sourceConstraint)) or owner.get(rg.value(r, SH.sourceShape)) or rg.value(r, SH.sourceShape)
            focus = rg.value(r, SH.focusNode)
            sev = base_sev.get(shape)
            if overlay and shape in over_sev:
                sev = over_sev[shape]
            elif scope is not None and focus in scope and shape in promoted:
                sev = over_sev[shape]
            if sev == SH.Violation:
                out.add((str(focus).split("#")[-1], "%s: %s" % (str(shape).split("#")[-1], str(rg.value(r, SH.resultMessage) or ""))))
        return out
    finally:
        os.unlink(tmp)


SHAPES_READ_BY_THE_TOOL = ("TaskTypeShape", "GroomingShape", "ModelArtifactShape", "TaskTypeObligationShape", "TaskTypeObligationLevelShape", "ConcernObligationShape", "ModelLevelStatedShape", "StageObligationShape")


def latest_file(root, folder, stem):
    d = os.path.join(root, folder)
    if not os.path.isdir(d):
        return None
    fs = sorted((f for f in os.listdir(d) if re.match(r"%s_v\d+_\d+_\d+\.ttl$" % stem, f)), key=lambda f: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)", f)[0]])
    return os.path.join(d, fs[-1]) if fs else None


def links_of(reg, subj, prop):
    """The local names SUBJ points to with PROP, read from every statement SUBJ appears in (v3.2.0, G236): the tool finds a story's records by the story's own links."""
    return [x.split(":", 1)[-1] for m in re.finditer(r"backlog:%s\s+([^;.]+?)\s*(?:;|\.(?:\s|$))" % prop, whole_subject_text(reg, subj)) for x in re.split(r"\s*,\s*", m.group(1).strip()) if x.startswith("fw:")]


def records_of(reg, P, k, sid):
    """(criteria, objective, metric) of story K: by its links hasAcceptanceCriterion and pursuesObjective and the objective's hasSuccessMetric; where the story holds no such link, the names this tool mints
    (AC_<prefix>_<key>, Obj_<prefix>_<key>, Metric_<prefix>_<key>), so a register that grew from this tool's naming closes as before."""
    ac = links_of(reg, sid, "hasAcceptanceCriterion") or ["AC_%s_%s" % (P, k)]
    ob = (links_of(reg, sid, "pursuesObjective") or ["Obj_%s_%s" % (P, k)])[0]
    me = (links_of(reg, ob, "hasSuccessMetric") or ["Metric_%s_%s" % (P, k)])[0]
    return ac, ob, me


def objectives_owed(reg, sid):
    """v3.11.0: the local names of the objectives a reading is owed for when story SID finishes: those it pursues and those that name it as able to move their metric,
    each with a metric of its own and no recorded outcome. Read from the register's own links."""
    out = list(links_of(reg, sid, "pursuesObjective"))
    for m in re.finditer(r"backlog:metricMovableBy\s+([^;.]+?)\s*(?:;|\.(?:\s|$))", reg.s):
        if "fw:" + sid in [x.strip() for x in m.group(1).split(",")]:
            head = reg.s.rfind("\nfw:", 0, m.start())
            hm = re.match(r"\nfw:(\S+)", reg.s[head:head + 300]) if head >= 0 else None
            if hm and hm.group(1) not in out:
                out.append(hm.group(1))
    return [o for o in out if links_of(reg, o, "hasSuccessMetric") and "backlog:hasAchievementStatus" not in whole_subject_text(reg, o)]


def settle_containers(reg, stories):
    """v3.11.0: a container whose members are now all Done or Cancelled, one at least Done, and whose recorded state says otherwise, is recorded Done; then its own
    container, and so on. Members out-scoped or flagged for carry-over are not counted, as the derivation rule (R1) does not count them. Returns the local names set."""
    from rdflib import Graph, URIRef
    B = "http://example.org/backlog#"; P = lambda x: URIRef(B + x)
    done = []
    todo = [x for x in stories if "backlog:memberOfContainer" in whole_subject_text(reg, x)]   # a story in no container costs no reading of the register
    while todo:
        g = Graph(); g.parse(data=reg.s, format="turtle")
        nxt = []
        for it in todo:
            for c in g.objects(URIRef(FW + it), P("memberOfContainer")):
                cl = str(c).rsplit("#", 1)[-1]
                if not str(c).startswith(FW) or cl in done or any(True for _ in g.subjects(P("dissolvesContainer"), c)):
                    continue
                mem = [m for m in g.subjects(P("memberOfContainer"), c) if not any(True for _ in g.subjects(P("outScopes"), m))
                       and not any((cv, P("closesIteration"), c) in g for cv in g.subjects(P("flagsForCarryOver"), m))]
                st = [str(g.value(m, P("hasState"))).rsplit("#", 1)[-1] for m in mem]
                asserted = g.value(c, P("hasState"))
                if asserted is None or str(asserted) == B + "Done" or not st or any(x not in ("Done", "Cancelled") for x in st) or "Done" not in st:
                    continue
                old = str(asserted).rsplit("#", 1)[-1]
                m = re.search(r"^fw:%s\b(?:(?!\nfw:|\n#).)*?backlog:hasState\s+backlog:%s\b" % (re.escape(cl), old), reg.s, re.M | re.S)
                if not m:
                    raise SystemExit("REFUSED: the container %s derives Done with this close and its recorded state (%s) cannot be found to set. Nothing was written." % (cl, old))
                reg.s = reg.s[:m.start()] + re.sub(r"backlog:hasState(\s+)backlog:%s\b$" % old, r"backlog:hasState\1backlog:Done", m.group(0)) + reg.s[m.end():]
                done.append(cl); nxt.append(cl)
        todo = nxt
    return done


def cmd_close(reg, root, n, spec):
    P, L = reg.P, reg.L
    _ob = obligations_of(reg)
    def evtypes(nm):
        """The classes the evidence record of a NM task is typed with: test evidence, and the general evidence class where an adopted obligation of that task type owes it (G236, gap 3)."""
        tt = TASK_KINDS[nm.lower()][1].replace("backlog:", "")
        return "".join(sorted(", backlog:%s" % c for c, _k, _l, _d in set(x for x in _ob.get(tt, [])) if c in EVIDENCE_SUPERCLASSES))
    ids, t0, st = read_box(reg, n)
    if st != "InProgress":
        raise SystemExit("REFUSED: box %d is not in progress" % n)
    # C4: the box's planning events are found by the planning ceremony's own link (includesPlanningEvent), not by scanning for whatever Plan_ records
    # still happen to exist -- so a planning event deleted outright, not merely renamed, is refused too, and "no records found" is never read as "nothing to close".
    plan_blk = re.search(r"^fw:%s a backlog:SprintPlanningCeremony .*?backlog:includesPlanningEvent ([^.\n]+) \." % re.escape(ids["plan"]), reg.s, re.M | re.S)
    if not plan_blk:
        raise SystemExit("REFUSED: box %d has no planning ceremony linking its planning events" % n)
    expected_plans = [x.strip() for x in plan_blk.group(1).split(",")]
    missing_plans = [p for p in expected_plans if not reg.has(p.split(":", 1)[-1])]
    if missing_plans:
        raise SystemExit("REFUSED: %d planning event(s) linked from the planning ceremony of box %d are gone: %s" % (len(missing_plans), n, ", ".join(missing_plans)))
    keys = []
    for p in expected_plans:
        pid = p.split(":", 1)[-1]
        pm = re.search(r"^fw:%s a backlog:PlanningEvent .*?backlog:plansItem fw:(\S+) ;" % re.escape(pid), reg.s, re.M | re.S)
        if not pm:
            raise SystemExit("REFUSED: the planning event %s does not link to a story (plansItem)" % pid)
        km = re.match(r"Plan_%s_%d_(.+)$" % (re.escape(P), n), pid)
        keys.append(km.group(1) if km else pm.group(1))
    tasks = {k: tasks_of_story(reg, P, n, k) for k in keys}
    check_opening_names(reg.s, P, n, keys, tasks, reg.L, {k: reg.story_ident(k) for k in keys})
    for k in keys:   # the plan's own list of tasks is not the only witness: the task records written at the opening and the story's decomposition must say the same
        found = sorted(re.findall(r"^fw:%s_%s_(%s) a backlog:ExecutionTask " % (re.escape("T_" + P), re.escape(k), "|".join(TASK_ORDER)), reg.s, re.M), key=TASK_ORDER.index)   # every kind the tool records, not only the four of v3.0.0 (box 45 found a story with an analysis task refused at its close)
        if found != sorted(tasks[k], key=TASK_ORDER.index):
            raise SystemExit("REFUSED: the tasks of story %s are %s in their own records and %s in the planning event of box %d: a task was added to or taken out of the plan by hand" % (k, "+".join(found), "+".join(tasks[k]), n))
    if not re.search(r"^fw:Ckp_%s_%d_\d+ " % (P, n), reg.s, re.M):
        raise SystemExit("REFUSED: no checkpoint was recorded between the start of box %d and its close, so the close would be composed in one pass" % n)
    pub = published_register_text(root, reg.path)
    pub = _ensure_prefixes(_alias_in(pub, reg.ns, reg.pfx) if reg.adopting else pub)
    lost = committed_lost(pub, reg.s)
    if lost:
        raise SystemExit("REFUSED: %d statement(s) of the published register are gone or changed (a committed record is appended to, never edited): %s" % (len(lost), "; ".join(" ".join(x.rsplit("#", 1)[-1] for x in l) for l in lost[:3])))
    for k in keys:
        if k not in spec["stories"]:
            raise SystemExit("REFUSED: no evidence given for story %s" % k)
        art = spec["stories"][k]["artifact"]
        p = os.path.join(root, art)
        if not os.path.exists(p) or os.path.getsize(p) == 0:
            raise SystemExit("REFUSED: the artifact %s of story %s does not exist or is empty" % (art, k))
        if files_before([p], t0):
            raise SystemExit("REFUSED: the artifact %s is older than the box: it was not produced inside box %d" % (art, n))
        for nm in tasks[k]:
            if nm == "Build":
                continue
            te = (spec["stories"][k].get("tasks") or {}).get(nm.lower())
            if not te or not all(te.get(x) for x in ("artifact", "tool", "method")):
                raise SystemExit("REFUSED: no evidence given for the %s task of story %s (tasks: %s: artifact, tool, method)" % (nm.lower(), k, nm.lower()))
            tp = os.path.join(root, te["artifact"])
            if not os.path.exists(tp) or os.path.getsize(tp) == 0:
                raise SystemExit("REFUSED: the artifact %s of the %s task of story %s does not exist or is empty" % (te["artifact"], nm.lower(), k))
            if files_before([tp], t0):
                raise SystemExit("REFUSED: the artifact %s is older than the box: it was not produced inside box %d" % (te["artifact"], n))
    disc = re.search(r"^fw:%s a backlog:Iteration .*?Disclosed at the opening: [^:]*: ([^\"]+)\.\"@en" % ids["it"], reg.s, re.M | re.S)
    allow = [x.strip() for x in disc.group(1).split(",")] if disc else []
    stale = changed_before_box(root, [os.path.join(root, f) for f in governed_changed(root, allow=allow, reg=reg) if os.path.exists(os.path.join(root, f))], t0)   # v3.12.0: a pure move committed inside the box is not a change made before it
    if stale:
        raise SystemExit("REFUSED: governed files changed before the box was opened: " + ", ".join(os.path.relpath(x, root) for x in stale))
    efforts = {k: reg.effort_of_story(k) for k in keys}
    sid = {k: reg.story_ident(k) for k in keys}   # C3: the local name each key actually refers to, resolved once
    rec_of = {k: records_of(reg, P, k, sid[k]) for k in keys}   # v3.2.0 (G236): the criteria, objective and metric of each story, by its own links
    def obs_names(ob):
        """The objective and metric a closing observation is about: OB is a story key (the objective that story pursues, by its link, and that objective's metric), the local name
        of an objective of the register (v3.11.0) or, failing both, the name this tool mints."""
        if ob in rec_of:
            return rec_of[ob][1], rec_of[ob][2]
        if reg.has(ob) and links_of(reg, ob, "hasSuccessMetric"):
            return ob, links_of(reg, ob, "hasSuccessMetric")[0]
        return "Obj_%s_%s" % (P, ob), "Metric_%s_%s" % (P, ob)
    read = {obs_names(o["obj"])[0] for o in spec.get("observations", [])}
    unread = sorted({o for k in keys for o in objectives_owed(reg, sid[k])} - read)
    if unread:
        raise SystemExit("REFUSED: the stories of box %d pursue or can move %d objective(s) the spec gives no reading of: %s. A finished story is followed by a reading of each objective it can move; "
                         "name each by its own local name in the spec (observations: obj, value, method). Nothing was written." % (n, len(unread), ", ".join(unread)))
    recs = []
    agentic = is_agentic(reg)
    if agentic:
        v = spec.get("verifier") or {}
        if not v.get("agent") or not v.get("review"):
            raise SystemExit("REFUSED: this lineage is agentic: the spec must name the verifying agent and the file that holds its review (verifier: agent, review)")
        if v["agent"].strip().lower() in ("builder", spec.get("maker", "builder").strip().lower()):
            raise SystemExit("REFUSED: the verifier is the maker. Work that one party produced and the same party then checked has been checked by nobody else.")
        rv = os.path.join(root, v["review"])
        if not os.path.exists(rv) or os.path.getsize(rv) == 0:
            raise SystemExit("REFUSED: the review file %s of the verifying agent does not exist or is empty" % v["review"])
        if files_before([rv], t0):
            raise SystemExit("REFUSED: the review file %s is older than the box: it was not produced inside box %d" % (v["review"], n))
        if not v.get("plan") or not v.get("started"):
            raise SystemExit("REFUSED: this lineage is agentic: the spec must name the plan of the verifier (verifier: plan, the brief fixed with `freeze`) and the time it started (verifier: started)")
        pf = os.path.join(root, v["plan"])
        if not os.path.isfile(pf) or not os.path.isfile(pf + ".frozen.json"):
            raise SystemExit("REFUSED: the plan %s or its frozen record is missing: run `freeze` on the brief before the verifier starts" % v["plan"])
        fz = json.load(open(pf + ".frozen.json"))
        if file_digest(pf) != fz["plan_digest"]:
            raise SystemExit("REFUSED: the brief %s changed after it was fixed: it is not the plan the verifier followed" % v["plan"])
        if not (parse_t(t0) <= parse_t(fz["frozen_at"]) <= parse_t(v["started"]) and parse_t(v["started"]) <= datetime.datetime.fromtimestamp(os.path.getmtime(rv), datetime.timezone.utc) + datetime.timedelta(seconds=2)):
            raise SystemExit("REFUSED: the order is not box opened <= plan fixed <= verifier started <= review written: %s, %s, %s" % (t0, fz["frozen_at"], v["started"]))
        unchanged = (fz["tree_digest"] == tree_digest(root, reg.path))
        mon = sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "backlog_agent_monitor_v*.py")), key=lambda x: [int(y) for y in re.findall(r"_v(\d+)_(\d+)_(\d+)", x)[0]])
        esc_n = "the agent monitor was not found beside the tool"; esc_list = []
        if mon:
            # C8: the monitor is called with full IRIs, not bare local names that would be ambiguous as to which register's namespace they belong to.
            closing_iris = ",".join("<%s%s>" % (reg.ns, x) for x in ([sid[k] for k in keys] + [tname(P, k, nm) for k in keys for nm in tasks[k]] + [ids["it"], ids["rel"]]))
            mr = subprocess.run([sys.executable, mon[-1], reg.path, "--lineage", "<%s%s>" % (reg.ns, reg.L[3:]), "--closing", closing_iris], capture_output=True, text=True)
            esc_list = escalation_items(mr.stdout)
            esc_n = "the agent monitor ran and its escalation list was %s" % ("empty" if mr.returncode == 0 else "not empty (exit %d); each item is a finding of this box" % mr.returncode)
        tov, tapp = tick(), tick()
        cfg = "fw:Config_%s_%d_Verifier" % (P, n)
        recs_a = [BRIDGE if "agsys:StartWay" not in reg.s else "",
                  "fw:Session_%s_%d_Verifier a prov:Agent ; rdfs:label \"%s\"@en ." % (P, n, esc(v["agent"])),
                  "fw:Grant_%s_%d_Verifier a agsys:AccessGrant ; agsys:grantedBy %s ; agsys:viaRoute fw:AccessRoute_FileSystem ; agsys:grantedPlace \"the governed files and the register of the package, as the builder left them when the brief was fixed\" ; agsys:grantMode \"read-only\" ; agsys:grantedAt %s ." % (P, n, run_id(P, n, "Builder"), dt(fz["frozen_at"])),
                  "%s prov:actedOnBehalfOf backlog:%s ." % (run_id(P, n, "Builder"), "Executor_YusufAltunel"),
                  "fw:Plan_%s_%d_Verifier a agsys:VerificationPlan ; agsys:hasPlanDigest \"%s\" ; rdfs:comment \"The brief given to the verifying agent, fixed by its digest before the agent started.\"@en ." % (P, n, fz["plan_digest"]),
                  "%s a agsys:AgentConfiguration ; agsys:isConfigurationOf fw:Exec_Verifier ; agsys:recordedAt %s ; agsys:hasConfigurationItem fw:CfgItem_%s_%d_Brief%s ." % (cfg, dt(fz["frozen_at"]), P, n, (" , fw:CfgItem_%s_%d_Model" % (P, n)) if v.get("model") else ""),
                  "fw:CfgItem_%s_%d_Brief a agsys:ConfigurationItem ; agsys:hasItemKind \"brief\" ; agsys:hasItemValue \"sha256 %s\" ." % (P, n, fz["plan_digest"])]
        if v.get("model"):
            recs_a.append("fw:CfgItem_%s_%d_Model a agsys:ConfigurationItem ; agsys:hasItemKind \"model\" ; agsys:hasItemValue \"%s\" ." % (P, n, esc(v["model"])))
        recs_a += [agent_run(P, n, "Overseer", tov, TOOL_VERSION)[:-2] + "; rdfs:comment \"%s.\"@en ." % esc(esc_n),
                   (agent_run(P, n, "Verifier", v["started"], "Config_%s_%d_Verifier" % (P, n))[:-2] + "; agsys:startedInWay fw:StartWay_Request ; agsys:startedUnderGrant fw:Grant_%s_%d_Verifier ; agsys:followsPlan fw:Plan_%s_%d_Verifier ; agsys:executedBy fw:Session_%s_%d_Verifier ; agsys:placeUnchanged %s ; rdfs:comment \"Reviewed by %s; the review is kept in a file of the package.\"@en ." % (P, n, P, n, P, n, "true" if unchanged else "false", esc(v["agent"]))),
                   agent_run(P, n, "Approver", tapp, TOOL_VERSION)]
        defs = agent_defs(reg)
        if defs: recs_a.insert(0, defs.rstrip("\n"))
        recs_a = [x for x in recs_a if x]
    recs = []
    for k in keys:
        s = spec["stories"][k]
        tf = tick()
        for nm in tasks[k]:
            recs.append("fw:Ev%d_%s_T_Complete a backlog:TransitionEvent ; backlog:transitionedItem fw:%s ; backlog:viaTransition backlog:T_Complete ; backlog:transitionedAt %s ; backlog:transitionedBy backlog:Builder ." % (n, tname(P, k, nm), tname(P, k, nm), dt(tf)))
        recs.append("fw:Ev%d_ST_%s_%s_T_Complete a backlog:TransitionEvent ; backlog:transitionedItem fw:%s ; backlog:viaTransition backlog:T_Complete ; backlog:transitionedAt %s ; backlog:transitionedBy backlog:Builder ." % (n, P, k, sid[k], dt(tf)))
        recs.append("fw:Ev_%s_%s a backlog:TestEvidence%s ; rdfs:label \"The check for story %s\"@en ;\n    backlog:evidenceVerified true ; backlog:hasTestId \"%s\" ;\n    backlog:hasTestSpec \"%s\" ;\n    backlog:attestsCriterion %s ;\n    backlog:hasVerificationMethod \"%s\" ;\n    backlog:verifiedAt %s ; backlog:verifiedByTool \"%s\" ;\n    backlog:satisfiedByArtifact \"%s\" ; backlog:belongsToLineage %s ." % (P, k, evtypes("Build"), k, k, s["artifact"], " , ".join("fw:" + a for a in rec_of[k][0]), esc(s["method"]), dt(tf), esc(s["tool"]), s["artifact"], L))
        for _a in rec_of[k][0]:
            recs.append("fw:%s backlog:satisfiedByArtifact \"%s\" ." % (_a, s["artifact"]))
        recs.append("fw:H_%s_%s a backlog:TestHarness ; rdfs:label \"Harness for story %s\"@en ;\n    backlog:harnessFor fw:%s ; backlog:hasHarnessEvidence fw:Ev_%s_%s ; backlog:harnessComplete true ;\n    backlog:hasRationale \"%s\" ." % (P, k, k, sid[k], P, k, esc(s["harness"])))
        recs.append("fw:Demo_%s_%s a backlog:DemoRun ; backlog:hasWorkKind backlog:WorkKind_Control ; backlog:demonstratesItem fw:%s ; backlog:demonstratedAgainst fw:%s ; backlog:demoAt %s ;\n    backlog:hasDemoShown \"%s\" ;\n    backlog:hasDemoResult \"%s\" ." % (P, k, sid[k], rec_of[k][0][0], dt(tick()), esc(s["demo"]), esc(s["result"])))
        reg.set_state(k, "InProgress", "Done")
        for nm in tasks[k]:
            tn = tname(P, k, nm)
            evid = "Ev_%s_%s" % (P, k)
            if nm != "Build":
                te = s["tasks"][nm.lower()]
                evid = "Ev_%s_%s_%s" % (P, k, nm)
                recs.append("fw:%s a backlog:TestEvidence%s ; rdfs:label \"The check for the %s task of story %s\"@en ;\n    backlog:evidenceVerified true ; backlog:hasTestId \"%s-%s\" ;\n    backlog:hasTestSpec \"%s\" ;\n    backlog:attestsCriterion %s ;\n    backlog:hasVerificationMethod \"%s\" ;\n    backlog:verifiedAt %s ; backlog:verifiedByTool \"%s\" ;\n    backlog:satisfiedByArtifact \"%s\" ; backlog:belongsToLineage %s ." % (evid, evtypes(nm), nm.lower(), k, k, nm.lower(), te["artifact"], " , ".join("fw:" + a for a in rec_of[k][0]), esc(te["method"]), dt(tf), esc(te["tool"]), te["artifact"], L))
            _mks = []
            if nm in ("Design", "Architecture"):
                for _e in (te.get("model_kinds") or ([{"kind": te["model_kind"], "level": te.get("model_level")}] if te.get("model_kind") else [])):
                    _e = _e if isinstance(_e, dict) else {"kind": _e, "level": te.get("model_level")}
                    _mks.append((_e["kind"].replace("backlog:", ""), (_e.get("level") or "").replace("backlog:", "") or None))
            for _i, (mk, ml) in enumerate(_mks):
                if mk not in KNOWN_MODEL_KINDS:
                    raise SystemExit("REFUSED: %s is not a model kind the framework declares (e.g. Kind_ClassDiagram, Kind_UseCaseDiagram)" % mk)
                if ml and ml not in KNOWN_MODEL_LEVELS:
                    raise SystemExit("REFUSED: %s is not a model level the framework declares (e.g. Level_Design, Level_Analysis)" % ml)
                mn = "Model_%s_%s_%s" % (P, k, nm) + ("" if _i == 0 else "_%d" % (_i + 1))
                recs.append("fw:%s a backlog:ModelArtifact ; backlog:hasModelKind backlog:%s ;%s backlog:describesItem fw:%s ; backlog:satisfiedByArtifact \"%s\" ; backlog:belongsToLineage %s .\nfw:%s backlog:producesModelArtifact fw:%s ." % (mn, mk, (" backlog:hasModelLevel backlog:%s ;" % ml) if ml else "", sid[k], te["artifact"], L, tn, mn))
            m = find_task_record(reg.s, tn)
            blk = m.group(0).replace("backlog:hasState backlog:InProgress ;", "backlog:hasState backlog:Done ;", 1)
            blk = blk[:-1].rstrip() + " ; backlog:finishedAt %s ; backlog:hasEvidence fw:%s ." % (dt(tf), evid)
            reg.s = reg.s[:m.start()] + blk + reg.s[m.end():]
        recs.append("fw:%s backlog:finishedAt %s ; backlog:lastAuditedAt %s ; backlog:hasEvidence fw:Ev_%s_%s ; backlog:memberOfContainer fw:%s%s ." % (sid[k], dt(tf), dt(tf), P, k, ids["rel"], "" if "backlog:hasExecutionModality" in whole_subject_text(reg, sid[k]) else " ; backlog:hasExecutionModality backlog:%s" % (s.get("modality") or spec.get("modality") or "Mode_Automated").replace("backlog:", "")))
    trun = tick()
    recs.append("fw:%s a backlog:ControlRun ; backlog:runOfActivity fw:%s ; backlog:ranAt %s ;\n    backlog:hasRunResult \"%s\" ." % (ids["run"], ids["act"], dt(trun), esc(spec["run_result"])))
    trev = tick()
    recs.append("fw:%s a backlog:SprintReviewCeremony ; backlog:hasWorkKind backlog:WorkKind_Closure ;\n    backlog:ceremonyFor fw:%s ; backlog:heldAt %s ; backlog:reviewsCeremony fw:%s ;\n    backlog:closesIteration fw:%s ; backlog:closesStory %s%s ." % (ids["review"], ids["it"], dt(trev), ids["plan"], ids["it"], " , ".join("fw:%s" % sid[k] for k in keys), carry_over_clause(reg, ids["it"], set(sid.values()))))
    trel = tick()
    recs.append("fw:%s a backlog:DeploymentUnit ;\n    backlog:hasIdentifier \"%s-REL-%d\" ; backlog:hasTitle \"%s\" ;\n    backlog:hasState backlog:Done ; backlog:hasDeploymentDate %s ;\n    backlog:deploysFrom fw:%s ; backlog:deploysItem %s ;\n    backlog:decidedBy backlog:Builder ; backlog:hasSelectionBasis backlog:Sel_Committed ; backlog:belongsToLineage %s ." % (ids["rel"], P, n, esc(spec["release_title"]), dt(trel), ids["it"], " , ".join("fw:%s" % sid[k] for k in keys), L))
    if "plansDeploymentUnit fw:%s " % ids["rel"] not in reg.s:  # the plan names its unit at the opening (G170); the unit may not carry unfinished work, so it is written at the close
        recs.append("fw:%s backlog:plansDeploymentUnit fw:%s ." % (ids["dplan"], ids["rel"]))
    fks = []
    for f in spec["findings"]:
        fks.append("fw:Find_%s_%s" % (P, f["key"]))
        recs.append("fw:Find_%s_%s a backlog:RetrospectiveFinding ;\n    backlog:hasFindingScope backlog:Scope_LineageLocal ;\n    backlog:relatesToWorkItem fw:%s ;\n    backlog:hasRootCause \"%s\" ;\n    backlog:hasRemedy \"%s\" ." % (P, f["key"], sid[f.get("story", keys[0])], esc(f["root_cause"]), esc(f["remedy"])))
    if agentic:
        ans = spec.get("escalation_answer", "Open: raised by the overseer and not answered in this box.")
        for i, line in enumerate(esc_list, 1):
            if ('hasRootCause "%s"' % esc(line)) in reg.s:
                continue
            fks.append("fw:Find_%s_Esc%d_%d" % (P, n, i))
            recs.append("fw:Find_%s_Esc%d_%d a backlog:RetrospectiveFinding ;\n    backlog:hasFindingScope backlog:Scope_LineageLocal ;\n    backlog:relatesToWorkItem fw:%s ;\n    backlog:hasRootCause \"%s\" ;\n    backlog:hasRemedy \"%s\" ." % (P, n, i, sid[keys[0]], esc(line), esc(ans)))
    if not fks:
        raise SystemExit("REFUSED: the spec names no finding. A sprint retrospective must produce at least one finding (the retrospective shape refuses none); name what went wrong or was found in this box, with its cause and its remedy (findings: key, root_cause, remedy). Nothing was written.")
    tret = tick()
    # pre-existing defect, fixed here (not in v1.12.0, kept as the historical baseline): with no findings at all, fks is empty and
    # " , ".join(fks) is "", which used to write "backlog:producesFinding  ." -- a predicate with no object, invalid Turtle that a
    # real RDF parser (rdflib, a SHACL validator, the agent monitor) refuses to read. The clause is now simply omitted when there
    # is nothing to name, exactly as every other optional clause in this tool already does.
    recs.append("fw:%s a backlog:SprintRetrospective ; backlog:hasWorkKind backlog:WorkKind_Closure ;\n    backlog:followsReview fw:%s ; backlog:heldAt %s%s ." % (ids["retro"], ids["review"], dt(tret), " ; backlog:producesFinding " + " , ".join(fks) if fks else ""))
    for o in spec["observations"]:
        recs.append("fw:Obs_%s_%s_B%d a backlog:MetricObservation ; rdfs:label \"After box %d: %s\"@en ;\n    backlog:observesMetric fw:%s ; backlog:observationFor fw:%s ; backlog:hasObservedValue %s ; backlog:observedAt %s ;\n    backlog:hasObservationMethod \"%s\" ." % (P, o["obj"], n, n, o["obj"], obs_names(o["obj"])[1], obs_names(o["obj"])[0], float(o["value"]), dt(trun), esc(o["method"])))
    mins = round((parse_t(tret) - parse_t(t0)).total_seconds() / 60, 1)
    # the InProgress/start and the capacity are read and rewritten independently of their order in the file (C1/C5): capacity's own value is never moved, so its position never matters
    m = re.search(r"^fw:%s a backlog:Iteration .*?backlog:hasState\s+backlog:InProgress\s*;\s*backlog:iterationStart\s+(\"[^\"]+\"\^\^xsd:dateTime)\s*;" % ids["it"], reg.s, re.M | re.S)
    if not m:
        raise SystemExit("REFUSED: box %d has no InProgress iteration with a start to close" % n)
    new_state = ('backlog:hasState backlog:Done ; backlog:iterationStart %s ;\n    backlog:iterationEnd %s ;\n    backlog:hasObservedDuration %s ; backlog:hasDurationSource "Wall clock from the start of the box to its review, both taken from the register: %s to %s. Effort of the stories read from hasEffort, or hasCostEstimate/hasEffortEstimate when that is absent: %s points." ;'
                 % (m.group(1), dt(trev), mins, t0, trev, sum(efforts.values())))
    blk = re.sub(r"backlog:hasState\s+backlog:InProgress\s*;\s*backlog:iterationStart\s+\"[^\"]+\"\^\^xsd:dateTime\s*;", new_state, m.group(0), count=1)
    reg.s = reg.s[:m.start()] + blk + reg.s[m.end():]
    if agentic:
        recs = made_by(recs, P, n) + recs_a
        for cont in (ids["it"], ids["rel"]):
            recs.append("fw:%s backlog:overseenBy %s ; backlog:verifiedBy %s ; backlog:approvedBy %s ; backlog:integrityLevel %d ." % (cont, run_id(P, n, "Overseer"), run_id(P, n, "Verifier"), run_id(P, n, "Approver"), 2))
        for k in keys:
            for it in [sid[k]] + [tname(P, k, nm) for nm in tasks[k]]:
                recs.append("fw:%s backlog:overseenBy %s ; backlog:verifiedBy %s ; backlog:approvedBy %s ." % (it, run_id(P, n, "Overseer"), run_id(P, n, "Verifier"), run_id(P, n, "Approver")))
    reg.append("\n".join(recs))
    settled = settle_containers(reg, [sid[k] for k in keys])
    reg.closed = (ids["it"], [sid[k] for k in keys])   # what the step approval names (main)
    reg.save()
    if settled:
        print("recorded Done with their last member: %s" % ", ".join(settled))
    print("box %d closed: review %s, %s min, %s points of effort" % (n, trev, mins, sum(efforts.values())))


# ---- the obligations, read from the register by validating it (v1.1.0) ----

def validator():
    """The newest backlog_validate_v*.py. Looked up first in BRSF_ROOT's own 03-tooling (an env var or --brsf-root, C7: a declared path, never
    assumed), then, for the framework's own invocations, beside this tool itself (unchanged default)."""
    roots = []
    env_root = os.environ.get("BRSF_ROOT")
    if env_root:
        roots.append(os.path.join(env_root, "03-tooling"))
    roots.append(os.path.dirname(os.path.abspath(__file__)))
    for r in roots:
        c = sorted(glob.glob(os.path.join(r, "backlog_validate_v*.py")), key=lambda x: [int(y) for y in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", x)[0]])
        if c:
            return c[-1]
    return None


def parse_violations(out):
    """The set of (focus, message start) of the Violation results in a validator's output."""
    res = set()
    for ln in out.splitlines():
        if "[Violation]" in ln:
            rest = ln.split("[Violation]", 1)[1].strip().split(None, 1)
            res.add((rest[0], (rest[1] if len(rest) > 1 else "").strip()))
    return res


BOX_LINEAGE = None     # v3.13.0: the full IRI of the lineage whose box this run works on, read by guarded() to ask whether the step may rely on its approvals
RELIED = [0]           # v3.13.0: how many approvals the last guarded step relied on (0: it was judged by the whole check)
SCOPE_LINEAGE = None   # v3.9.0: the local name of the lineage whose own records a step is checked against, or None for the whole register


def parse_lineage_violations(out):
    """The Violation lines of the validator's `--validate-lineage` output: `  - Violation <focus>: <message>`."""
    res = set()
    for ln in out.splitlines():
        if ln.startswith("  - Violation "):
            rest = ln[len("  - Violation "):]
            focus, _, msg = rest.partition(": ")
            res.add((focus.strip(), msg.strip()))
    return res


def violations_of(path):
    """The violations of the register at PATH, or None when no validator sits beside the tool."""
    v = validator()
    if not v:
        return None
    if SCOPE_LINEAGE:
        r = subprocess.run([sys.executable, "-B", v, path, "--validate-lineage", SCOPE_LINEAGE], capture_output=True, text=True)
        _n = re.search(r"real subjects checked: (\d+)", r.stdout)
        if r.returncode not in (0, 2) or ("VERDICT" not in r.stdout) or not _n or int(_n.group(1)) == 0:
            raise SystemExit("REFUSED: the validator did not run, or checked nothing: " + (r.stdout + r.stderr).strip()[-300:])
        return parse_lineage_violations(r.stdout)
    r = subprocess.run([sys.executable, "-B", v, path], capture_output=True, text=True)
    if r.returncode not in (0, 1) or ("VERDICT" not in r.stdout):
        raise SystemExit("REFUSED: the validator did not run: " + (r.stdout + r.stderr).strip()[-300:])
    return parse_violations(r.stdout)


def owes(path, lineage, status):
    """What the register would be violated by at STATUS that it is not violated by now (the obligations of that status), as a sorted list; None with no validator."""
    base = violations_of(path)
    if base is None:
        return None
    import tempfile
    s = open(path, encoding="utf-8").read()
    ns, pfx, local = resolve_lineage_ns(path, lineage)
    pat = re.compile(r"(^%s:%s a backlog:Lineage .*?backlog:hasLineageStatus )backlog:\w+" % (re.escape(pfx), re.escape(local)), re.M | re.S)
    if not pat.search(s):
        raise SystemExit("REFUSED: no lineage %s in the register" % lineage)
    with tempfile.TemporaryDirectory() as d:
        t = os.path.join(d, os.path.basename(path))
        open(t, "w", encoding="utf-8").write(pat.sub(lambda m: m.group(1) + "backlog:" + status, s, count=1))
        return new_violations(violations_of(t), base)


def _same_violation(x):
    """A violation's identity for the before/after comparison: its focus and its message with every run of digits read as one (a count or a time in a message is not a different violation)."""
    return (x[0], re.sub(r"(?<![\w#/])\d+(?![\w])", "#", x[1]))


def new_violations(after, before):
    """The violations in AFTER that BEFORE does not hold, sorted; each is printed in full."""
    held = {_same_violation(x) for x in before}
    return sorted(x for x in after if _same_violation(x) not in held)


def grouped_violations(items):
    """Every violation, grouped by the check that raised it (the code before the first colon of its message), one line each: nothing is cut off."""
    groups = {}
    for focus, msg in items:
        code = msg.split(":", 1)[0] if (":" in msg and " " not in msg.split(":", 1)[0] and len(msg.split(":", 1)[0]) < 40) else "(no code)"
        groups.setdefault(code, []).append((focus, msg))
    out = []
    for code in sorted(groups):
        out.append("  %s  (%d)" % (code, len(groups[code])))
        out += ["    %s: %s" % x for x in sorted(groups[code])]
    return "\n".join(out)


def step_check_mod():
    """v3.11.0: the shared step check beside this tool or in BRSF_ROOT, or None."""
    import glob as _g, importlib.util as _u
    roots = [os.path.join(os.environ["BRSF_ROOT"], "03-tooling")] if os.environ.get("BRSF_ROOT") else []
    roots.append(os.path.dirname(os.path.realpath(__file__)))
    for r in roots:
        fs = sorted(_g.glob(os.path.join(r, "backlog_step_check_v*.py")), key=lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]])
        if fs:
            sp = _u.spec_from_file_location("backlog_step_check_mod", fs[-1]); m = _u.module_from_spec(sp); sp.loader.exec_module(m); return m
    return None


def approve_step(reg, path, items, step):
    """v3.11.0: the approvals of a step this tool's guarded validation has passed. ITEMS are (local name, level) pairs in the tool's working space."""
    m = step_check_mod()
    if m is None or validator() is None:   # no approval where nothing judged the step
        return
    try:
        how = ("the shared step check of what the step changed and the records beside it, relying on %d current approval(s) of the lineage" % RELIED[0]) if RELIED[0] \
            else "the tool's guarded validation of the register before and after the step"
        made = m.approve(path, [(URIRef_of(reg, i), lv) for i, lv in items], items[0][1], "backlog_box_step %s: %s" % (step, how))
        print("approved: " + ", ".join(made))
    except Exception as e:
        print("NOT RECORDED: the approval of this step could not be written (%s)" % str(e)[:160])


def URIRef_of(reg, ident):
    from rdflib import URIRef
    return URIRef(reg.ns + ident)


def relies_on(path, orig):
    """v3.13.0: (step check module, number of current approvals of the box's lineage) when the step may rely on them, else (None, 0) with the reason printed."""
    RELIED[0] = 0
    m = step_check_mod()
    if m is None or BOX_LINEAGE is None or validator() is None:
        return None, 0
    inrepo = subprocess.run(["git", "-C", os.path.dirname(os.path.realpath(path)), "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
    if not inrepo:
        print("  the whole register is checked: it is in no git repository, so there is no last commit to compare the step with")
        return None, 0
    try:
        from rdflib import URIRef
        rely, why = m.reliance(orig, URIRef(BOX_LINEAGE))
    except Exception as e:
        rely, why = 0, "the approvals could not be read (%s)" % str(e)[:120]
    if not rely:
        print("  the whole register is checked: %s" % why)
        return None, 0
    return m, rely


def guarded(path, fn):
    """Run FN (which writes the register at PATH); when the register then holds a violation it did not hold before, restore it and refuse.
    v3.13.0: when the lineage's approvals are current the step is judged by the shared step check, and the whole register is not validated again."""
    orig = open(path, encoding="utf-8").read()
    m, rely = relies_on(path, orig)
    before = None if rely else violations_of(path)
    try:
        fn()
    except SystemExit:
        open(path, "w", encoding="utf-8").write(orig)
        raise
    _held = shape_violations(orig)
    if _held is not None:
        held = {_same_violation(x) for x in _held}
        mine = sorted(x for x in shape_violations(open(path, encoding="utf-8").read()) if _same_violation(x) not in held)
        if mine:
            open(path, "w", encoding="utf-8").write(orig)
            raise SystemExit("REFUSED: the shapes that read what this step writes find %d violation(s) it did not hold before, so the validator was not run (the register is put back as it was):\n%s" % (len(mine), grouped_violations(mine)))
    if rely:
        from rdflib import URIRef
        bad = m.check(path, URIRef(BOX_LINEAGE), [], rely)
        if bad:
            open(path, "w", encoding="utf-8").write(orig)
            raise SystemExit("REFUSED: the records of this step break %d rule(s) (the register is put back as it was):\n%s" % (len(bad), "\n".join("  %s: %s" % b for b in bad)))
        if bad is not None:
            RELIED[0] = rely
            print("  relied on %d current approval(s) of the lineage: what the step changed and the records beside it were checked, the whole register was not checked again" % rely)
            return
        # no last commit to compare with after all: the whole check below, from the register as it was before the step
        _now = open(path, encoding="utf-8").read(); open(path, "w", encoding="utf-8").write(orig); before = violations_of(path); open(path, "w", encoding="utf-8").write(_now)
    if before is None:
        print("NOT CHECKED: no validator sits beside this tool, so the register was not validated")
        return
    new = new_violations(violations_of(path), before)
    if new:
        open(path, "w", encoding="utf-8").write(orig)
        raise SystemExit("REFUSED: the register would hold %d violation(s) it did not hold before (it is put back as it was):\n%s" % (len(new), grouped_violations(new)))


def armed_beside():
    """G247: the clone must be armed before a box is opened. Reads backlog_next_act beside this tool; without it the step refuses, saying where it comes from."""
    import glob as _g, importlib.util as _u
    here = os.path.dirname(os.path.realpath(__file__))
    fs = sorted(_g.glob(os.path.join(here, "backlog_next_act_v*.py")), key=lambda f: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)", f)[0]])
    import tempfile as _t
    inrepo = subprocess.run(["git", "-C", here, "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
    if not fs and not inrepo and os.path.realpath(here).startswith(os.path.realpath(_t.gettempdir()) + os.sep) and os.environ.get("BACKLOG_ARMED_STRICT") != "1": return True, "a throwaway package in the temporary directory (a sandbox for probes): its guard is not checked"
    if not fs: return False, "REFUSED: backlog_next_act is not beside this tool. Copy it from the framework (03-tooling) so the guard can be checked, then open the box again."
    sp = _u.spec_from_file_location("backlog_next_act_mod", fs[-1]); m = _u.module_from_spec(sp); sp.loader.exec_module(m)
    return m.armed(os.path.dirname(here))

def main(argv):
    a = [x for x in argv]
    lineage, prefix, capacity = "L_AdaptiveProof", "AP", 5.0
    integrity = 2
    while "--integrity" in a:
        i = a.index("--integrity"); integrity = int(a[i + 1]); del a[i:i + 2]
    allow = []
    while "--allow" in a:
        i = a.index("--allow"); allow.append(a[i + 1]); del a[i:i + 2]
    global SCOPE_LINEAGE
    _scope = None
    if "--scope" in a:
        i = a.index("--scope"); _scope = a[i + 1]; del a[i:i + 2]
        if _scope not in ("lineage", "register"):
            print("REFUSED: --scope is `lineage` (the lineage's own records) or `register` (the whole register, the default)"); return 2
    for flag in ("--lineage", "--prefix", "--capacity", "--brsf-root"):
        if flag in a:
            i = a.index(flag); v = a[i + 1]; del a[i:i + 2]
            if flag == "--lineage": lineage = v
            elif flag == "--prefix": prefix = v
            elif flag == "--brsf-root": os.environ["BRSF_ROOT"] = v   # C7: a declared path to the framework checkout, read by validator()
            else: capacity = float(v)
    if len(a) < 2:
        print(__doc__); return 1
    path, cmd = a[0], a[1]
    if _scope == "lineage":
        SCOPE_LINEAGE = resolve_lineage_ns(path, lineage)[2]
    global BOX_LINEAGE
    try:
        _ns, _p, _loc = resolve_lineage_ns(path, lineage); BOX_LINEAGE = _ns + _loc
    except Exception:
        BOX_LINEAGE = None
    root = os.path.realpath(os.path.join(os.path.dirname(os.path.realpath(path)), ".."))
    if cmd == "owes":
        o = owes(path, lineage, a[2])
        print("NOT CHECKED: no validator sits beside this tool" if o is None else ("at %s the register owes:\n  " % a[2] + "\n  ".join("%s: %s" % x for x in o) if o else "at %s the register owes nothing it does not already hold" % a[2]))
        return 0
    if cmd == "open":
        _ok, _why = armed_beside()
        if not _ok: print(_why); return 2
    reg = Reg(path, lineage, prefix)
    if cmd == "open":
        o = owes(path, lineage, "LS_InProgress")
        if o:
            print("owed at LS_InProgress, before the box is opened:\n  " + "\n  ".join("%s: %s" % x for x in o))
        okeys, okinds = parse_keys(a[5])
        _ol = owed_lines(reg, okinds)
        if _ol:
            print("owed at the close of these tasks under the adopted obligations:\n  " + "\n  ".join(_ol))
        guarded(path, lambda: cmd_open(reg, root, int(a[2]), a[3], a[4], okeys, capacity, allow, integrity, okinds))
        approve_step(reg, path, [(resolve_it_id(Reg(path, lineage, prefix), reg.P, int(a[2]), reg.L), "CL_Sprint")], "open")
    elif cmd == "freeze":
        cmd_freeze(reg, root, a[2])
    elif cmd == "baseline":
        guarded(path, lambda: cmd_baseline(reg, int(a[2])))
    elif cmd == "act":
        _before = open(path, encoding="utf-8").read()
        cmd_act(reg, int(a[2]), a[3], a[4])
        _m = step_check_mod()
        if _m is None:
            print("NOT CHECKED: backlog_step_check is not beside this tool, so the checkpoint was written unchecked")
        elif open(path, encoding="utf-8").read() != _before:
            _made = _m.keep_step(path, _before, "CL_Sprint", "backlog_box_step act: the focused check of the records of the step", [URIRef_of(reg, read_box(reg, int(a[2]))[0]["it"])], None, step="backlog_box_step act")
            if _made: print("approved: " + ", ".join(_made))
    elif cmd == "close":
        guarded(path, lambda: cmd_close(reg, root, int(a[2]), json.load(open(a[3]))))
        approve_step(reg, path, [(x, "CL_Story") for x in reg.closed[1]] + [(reg.closed[0], "CL_Sprint")], "close")
    else:
        print(__doc__); return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
