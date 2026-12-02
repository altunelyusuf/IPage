#!/usr/bin/env python3
"""backlog_urgency v1.5.0 -- the urgent-interruption ceremony as one recorded step each (G158).

v1.5.0 (Lineage 36, CT-S28): ending an urgency reads an urgent item that is no longer in the live register in the archive beside it (the newest file
matching *archive*.ttl in the register's folder or its archive/ folder): Done or Cancelled there counts as finished; any other state, or no record in either, refuses
and names the item. Before, an item of an archived lineage had no state in the live register and kept the urgency open for ever.

v1.4.0 (Lineage 36, CT-S14; handover of 2026-11-30): a move is written only for a held record that is a work item. v1.1.0 left out iterations alone, so a held backlog or
  package got a move, which the shape of a recorded move refuses (the item it names must be a work item), and the whole step was put back. The state and the rationale of
  every held record change as before.

v1.2.0 (2026-11-27, handover course-materials -> BRSF): `add` names one more urgent item on an interruption that is open (declare said "add the urgent work to it" and no step did).
  The urgent lineage is opened in this order: `backlog_lineage_template REGISTER SPEC --seed-only` records the lineage, its mission and the seed story (G218); `declare` names the
  seed as the urgent item and pauses the running lineage; `backlog_lineage_template REGISTER SPEC` builds the chain. When no lineage is running there is nothing to pause and no
  interruption to declare: the seed and the chain are written by the template alone, and the register's own old interruption, if it is past its time box, is resolved first (a check
  the validator already makes).

v1.1.0 (2026-11-25, found resuming Lineage 29): a held iteration (box) is not a work item, so no move is recorded for it (only its state and rationale change); the move of a held work item carries the executor, taken from the interruption's earlier moves when none is given. v1.0.0 wrote a move for iterations (refused: "must name the item that moved") and none carried an executor (G118).

  declare   The Owner stops a running lineage for an emergency. One step: the UrgentInterruption record; every started item of the lineage
            moved to Suspended with a rationale and a recorded move; the held items named; the urgent items named. Stamped from the clock.
  resolve   The emergency is over: refused unless every urgent item is Done or Cancelled.
  resume    The lineage goes back to work: refused unless the emergency is resolved and an impact assessment exists (or is given with
            --impact); every held item moves back to In Progress with a recorded move.
  add       One more urgent item on an open interruption: refused when the interruption is not open, the item is not in the register, or it started before the interruption was declared.
  status    Open interruptions, their time box and held items. Exit 2 when one is past its time box.

The tool appends text to the register and changes the state of the items it holds; nothing else. v1.3.0: each step is then judged by the shared step check
(backlog_step_check): a record that breaks a rule puts the register back and the refusal is recorded; a step that passes leaves an approval.
Usage: backlog_urgency.py declare REGISTER --lineage IRI --reason TEXT --until ISO --urgent IRI [--urgent IRI ...] [--executor IRI]
       backlog_urgency.py resolve REGISTER --interruption IRI
       backlog_urgency.py resume  REGISTER --interruption IRI [--impact TEXT] [--executor IRI]
       backlog_urgency.py add     REGISTER --interruption IRI --urgent IRI
       backlog_urgency.py status  REGISTER
"""
import argparse, datetime, glob, os, re, sys
import rdflib
from rdflib import URIRef, Literal, Namespace, RDF
from rdflib.namespace import XSD
B = Namespace("http://example.org/backlog#")
# the ranks of the lineage statuses (backlog_abox LS_*), used when the register does not carry the framework's own individuals
RANKS = {"LS_Opened": 1, "LS_Scoped": 2, "LS_Goaled": 3, "LS_Objectived": 4, "LS_Backlogged": 5, "LS_InProgress": 6, "LS_Revived": 6,
         "LS_Achieved": 7, "LS_Abandoned": 7, "LS_Archived": 8}
def now(): return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def load(path):
    g = rdflib.Graph(); g.parse(path, format="turtle"); return g
def lit(t): return f'"{t}"^^<http://www.w3.org/2001/XMLSchema#dateTime>'
def esc(t): return t.replace("\\", "\\\\").replace('"', '\\"')
def lineage_items(g, lin):
    s = set(g.subjects(B.belongsToLineage, lin))
    for o in g.subjects(B.belongsToLineage, lin):
        s |= set(g.subjects(B.admittedByOutput, o))
    return {i for i in s if (i, B.hasState, None) in g}
WORK_ITEM = ("WorkItem", "Defect", "Enabler", "Epic", "ExecutionTask", "Feature", "Initiative", "ProductBacklogItem", "Spike", "Story", "Task")
def is_work_item(g, i):
    """v1.4.0: the classes the vocabulary files under WorkItem (the tool's probe holds this list against the vocabulary). A recorded move may name only such a record."""
    return any((i, RDF.type, B[c]) in g for c in WORK_ITEM)
def state(g, i):
    return next(g.objects(i, B.hasState), None)
def archive_graph(register):
    """v1.5.0: the newest archive file beside the register (its folder, or its archive/ folder), or None."""
    d = os.path.dirname(os.path.abspath(register))
    files = glob.glob(os.path.join(d, "*archive*.ttl")) + glob.glob(os.path.join(d, "archive", "*archive*.ttl"))
    if not files: return None
    vkey = lambda f: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)", f)[0]] if re.search(r"_v\d+_\d+_\d+", f) else [0]
    return load(sorted(files, key=vkey)[-1])
def state_live_or_archived(g, i, ag):
    """v1.5.0: the item's state in the live register, or, when it has none there, in the archive."""
    s = state(g, i)
    return s if s is not None or ag is None else state(ag, i)
def block_state(path, iri, old, new):
    s = open(path).read(); g = load(path)
    # find the subject statement in the text by either its prefixed name or its full IRI
    names = {f"<{iri}>"} | {f"{p}:{str(iri)[len(str(n)):]}" for p, n in g.namespaces() if str(iri).startswith(str(n)) and str(n)}
    for nm in names:
        m = re.search(r'^%s a [^\n]*\n(?:(?!^\S)[^\n]*\n)*' % re.escape(nm), s, re.M)
        if m:
            blk = m.group(0)
            nb, k = re.subn(r'backlog:hasState backlog:%s' % old, 'backlog:hasState backlog:%s' % new, blk, count=1)
            if k != 1: sys.exit(f"cannot change state of {iri}: its record has no 'hasState {old}' in the text")
            open(path, "w").write(s[:m.start()] + nb + s[m.end():]); return
    sys.exit(f"cannot find the statement of {iri} in {path}")
def add_rationale(path, iri, text):
    s = open(path).read(); g = load(path)
    names = {f"<{iri}>"} | {f"{p}:{str(iri)[len(str(n)):]}" for p, n in g.namespaces() if str(iri).startswith(str(n)) and str(n)}
    for nm in names:
        m = re.search(r'^%s a [^\n]*\n(?:(?!^\S)[^\n]*\n)*' % re.escape(nm), s, re.M)
        if m:
            blk = m.group(0).rstrip("\n"); assert blk.endswith("."), iri
            nb = blk[:-1].rstrip() + f' ;\n    backlog:hasRationale "{esc(text)}" .\n'
            open(path, "w").write(s[:m.start()] + nb + s[m.end():]); return
    sys.exit(f"cannot find the statement of {iri}")
def append(path, text):
    with open(path, "a") as f: f.write("\n" + text.strip("\n") + "\n")
def move(n, item, via, at, note, executor):
    ex = f" ; backlog:transitionedByExecutor <{executor}>" if executor else ""
    return (f'<{n}> a backlog:TransitionEvent ; backlog:transitionedItem <{item}> ; backlog:viaTransition backlog:{via} ; '
            f'backlog:transitionedAt {lit(at)} ; backlog:transitionedBy backlog:Owner{ex} ; backlog:hasTransitionNote "{esc(note)}" .')
def prefixes(path):
    return "" if any(l.startswith("@prefix backlog:") for l in open(path)) else "@prefix backlog: <http://example.org/backlog#> .\n"
def open_ones(g):
    return [u for u in g.subjects(RDF.type, B.UrgentInterruption) if (u, B.urgencyResumedAt, None) not in g]
def declare(a):
    g = load(a.register); lin = URIRef(a.lineage)
    if (lin, RDF.type, B.Lineage) not in g: sys.exit("not a lineage in this register: " + a.lineage)
    for u in open_ones(g):
        if (u, B.interruptsLineage, lin) in g: sys.exit("this lineage already has an open interruption: " + str(u) + " (add the urgent work to it)")
    st = next(g.objects(lin, B.hasLineageStatus), None)
    rk = next(g.objects(st, B.statusRank), None) if st else None
    if st is not None and rk is None: rk = RANKS.get(str(st).rsplit("#", 1)[-1])
    if rk is None or not 2 <= int(rk) <= 6: sys.exit("the lineage is not running (status rank must be 2 to 6); nothing to pause")
    urgent = {URIRef(u) for u in a.urgent}
    for u in urgent:
        if (u, B.hasState, None) not in g: sys.exit("the urgent item is not in the register (record it first): " + str(u))
        if (u, B.startedAt, None) in g: sys.exit("the urgent item has started already; urgent work is declared first and built afterwards, and work built first is set aside and entered through the route (G195): " + str(u))
    until = a.until if a.until.endswith("Z") else a.until + "Z"
    t = now()
    if until <= t: sys.exit("the time box must end after now (" + t + ")")
    held = sorted(i for i in lineage_items(g, lin) if state(g, i) == B.InProgress and i not in urgent)
    ns = str(lin).rsplit("#", 1)[0] + "#" if "#" in str(lin) else str(lin).rsplit("/", 1)[0] + "/"
    n = sum(1 for _ in g.subjects(RDF.type, B.UrgentInterruption)) + 1
    uid = f"{ns}Urgent_{n}"
    out = [prefixes(a.register) + f'<{uid}> a backlog:UrgentInterruption ; rdfs:label "Urgent interruption {n}"@en ; backlog:interruptsLineage <{lin}> ; backlog:decidedBy backlog:Owner ;\n'
           f'    backlog:urgencyDeclaredAt {lit(t)} ; backlog:urgencyReason "{esc(a.reason)}" ; backlog:urgencyTimeBoxUntil {lit(until)}']
    for u in sorted(urgent): out[0] += f' ;\n    backlog:urgentItem <{u}>'
    for h in held: out[0] += f' ;\n    backlog:holdsItem <{h}>'
    out[0] += " ."
    for k, h in enumerate(held):
        if not is_work_item(g, h): continue   # v1.4.0: a container (iteration, backlog, package) is not a work item; no move is recorded for it
        out.append(move(f"{uid}_Hold_{k+1}", h, "T_Suspend", t, "paused by the urgent interruption: " + a.reason, a.executor))
    append(a.register, "\n".join(out))
    for h in held:
        block_state(a.register, h, "InProgress", "Suspended"); add_rationale(a.register, h, "paused by the urgent interruption " + uid + ": " + a.reason)
    print(f"declared {uid}: {len(held)} item(s) held (Suspended), {len(urgent)} urgent item(s), time box until {until}")
def add(a):
    g = load(a.register); u = URIRef(a.interruption); i = URIRef(a.urgent)
    if (u, RDF.type, B.UrgentInterruption) not in g: sys.exit("no such interruption")
    if u not in open_ones(g): sys.exit("this interruption is no longer open")
    if (i, B.hasState, None) not in g: sys.exit("the urgent item is not in the register (record it first): " + a.urgent)
    if (u, B.urgentItem, i) in g: sys.exit("already named on this interruption")
    d = next(g.objects(u, B.urgencyDeclaredAt)); s = next(g.objects(i, B.startedAt), None)
    if s is not None and s.toPython() < d.toPython(): sys.exit("the item started before the interruption was declared; work built first is set aside and entered through the route (G195)")
    append(a.register, prefixes(a.register) + f'<{u}> backlog:urgentItem <{i}> .')
    print(f"added {a.urgent} to {a.interruption}")
def resolve(a):
    g = load(a.register); u = URIRef(a.interruption)
    if (u, RDF.type, B.UrgentInterruption) not in g: sys.exit("no such interruption")
    ag = archive_graph(a.register) if any(state(g, i) is None for i in g.objects(u, B.urgentItem)) else None
    bad = [str(i) for i in g.objects(u, B.urgentItem) if state_live_or_archived(g, i, ag) not in (B.Done, B.Cancelled)]
    if bad: sys.exit("not resolved: urgent item(s) still open: " + ", ".join(bad))
    t = now(); append(a.register, prefixes(a.register) + f'<{u}> backlog:urgencyResolvedAt {lit(t)} .')
    print("resolved at", t)
def resume(a):
    g = load(a.register); u = URIRef(a.interruption)
    if (u, RDF.type, B.UrgentInterruption) not in g: sys.exit("no such interruption")
    if (u, B.urgencyResolvedAt, None) not in g: sys.exit("resolve the emergency first")
    t = now(); lin = next(g.objects(u, B.interruptsLineage))
    assessed = (None, B.assessesInterruption, u) in g
    if not assessed and not a.impact: sys.exit("no impact assessment: give --impact TEXT (what slipped, what was re-prioritised, what the pause cost)")
    out = []
    if not assessed:
        out.append(prefixes(a.register) + f'<{u}_Impact> a backlog:ImpactAssessment ; backlog:assessesInterruption <{u}> ; backlog:identifiesAffectedLineage <{lin}> ; backlog:hasImpactStatement "{esc(a.impact)}" .')
    held = sorted(i for i in g.objects(u, B.holdsItem) if state(g, i) == B.Suspended)
    ex = a.executor
    if not ex:   # v1.1.0: the executor that made the holds
        ex = next((str(e) for ev in g.subjects(B.viaTransition, B.T_Suspend) if str(ev).startswith(str(u) + "_Hold_") for e in g.objects(ev, B.transitionedByExecutor)), None)
    for k, h in enumerate(held):
        if not is_work_item(g, h): continue
        out.append(move(f"{u}_Back_{k+1}", h, "T_Resume", t, "resumed after the urgent interruption", ex))
    out.append(f'<{u}> backlog:urgencyResumedAt {lit(t)} .')
    append(a.register, "\n".join(out))
    for h in held: block_state(a.register, h, "Suspended", "InProgress")
    print(f"resumed at {t}: {len(held)} item(s) moved back to In Progress")
def status(a):
    g = load(a.register); late = False; ops = open_ones(g)
    for u in ops:
        box = str(next(g.objects(u, B.urgencyTimeBoxUntil), "")); over = box and box < now()
        late |= bool(over)
        print(f"{u}  lineage {next(g.objects(u, B.interruptsLineage), '?')}  held {len(list(g.objects(u, B.holdsItem)))}  urgent {len(list(g.objects(u, B.urgentItem)))}  until {box}{'  PAST TIME BOX' if over else ''}")
    if not ops: print("no open urgent interruption")
    sys.exit(2 if late else 0)

def kept(a, before, step, item, level="CL_Lineage"):
    """v1.3.0 (Lineage 36, story CT-S2): the step is checked when it is taken. The shared step check reads every record that differs from the last commit; a violation
    puts the register back, is recorded as a refused step and exits 2; a pass leaves an approval of the item on its level."""
    import glob as _g, importlib.util as _u, re as _r
    if open(a.register, encoding="utf-8").read() == before: return
    fs = sorted(_g.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "backlog_step_check_v*.py")), key=lambda p: [int(x) for x in _r.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]])
    if not fs:
        print("NOT CHECKED: backlog_step_check is not beside this tool, so the step was written unchecked"); return
    sp = _u.spec_from_file_location("backlog_step_check_mod", fs[-1]); m = _u.module_from_spec(sp); sp.loader.exec_module(m)
    made = m.keep_step(a.register, before, level, "%s: the focused check of the records of the step" % step, [item], None, step=step)
    if made: print("approved: " + ", ".join(made))
def main():
    p = argparse.ArgumentParser(); sp = p.add_subparsers(dest="cmd", required=True)
    for c in ("declare", "add", "resolve", "resume", "status"):
        q = sp.add_parser(c); q.add_argument("register")
        if c == "declare":
            q.add_argument("--lineage", required=True); q.add_argument("--reason", required=True); q.add_argument("--until", required=True)
            q.add_argument("--urgent", action="append", required=True)
        if c in ("add", "resolve", "resume"): q.add_argument("--interruption", required=True)
        if c == "add": q.add_argument("--urgent", required=True)
        if c == "resume": q.add_argument("--impact")
        if c in ("declare", "resume"): q.add_argument("--executor")
    a = p.parse_args()
    before = open(a.register, encoding="utf-8").read() if os.path.isfile(a.register) else ""
    {"declare": declare, "add": add, "resolve": resolve, "resume": resume, "status": status}[a.cmd](a)   # a step that stops itself exits here and nothing is kept
    if a.cmd != "status": kept(a, before, "backlog_urgency " + a.cmd, a.lineage if a.cmd == "declare" else a.interruption)
if __name__ == "__main__": main()
