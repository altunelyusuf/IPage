#!/usr/bin/env python3
"""backlog_step_check v1.1.0 -- a step is checked when it is taken, and leaves a record either way (Lineage 36, stories CT-S2 and CT-S8).

The tools that write a step of a lineage (the story step tool, the lineage steps tool, the urgency tool, the lineage template, the box tool's checkpoint and
base plan) call this module after they wrote the register. It runs the focused check on every record that differs from the last commit, compares the stage
marks of the lineage with the history of the repository (a rebase changes the history and no record), and runs the check of the lineage when one is named. What follows is one of two records:

  the step passes   a StepApproval for each item of the step: the level of progress, the control, and a SHA-256 digest of the item's own statements as they
                    stand. An approval relies, by a link, on the newest approval of each part the item is decomposed into.
  the step fails    the register is put back as it was, a RefusedStep is appended (what the step was about, the rules that refused it in the words printed,
                    the level, the time), the rules are printed and the tool exits 2.

v1.1.0 (answer to the handover of an adopting session, 2026-11-30): a step is judged by the violations it adds. A violation that the last commit already held is
named and not counted against the step; before, the step that resolves an interruption past its time box was refused for the very violation it ends.
v1.1.0 (Lineage 36, story CT-S12): a step relies on the approvals below it. When the items of the lineage that hold an approval are all current before the
step, the step checks the records that changed and the records within two links of them (what points at them and what they point at; a record that very many
others point at, such as the lineage itself, is judged and not passed through) and does not check the whole lineage again; it says how many approvals it relied on. When an approval is stale before the step, when the lineage holds none, or when the
step is on the level of the lineage itself, the whole lineage is checked as before. The release still checks the whole register.

A record written by hand (a cancellation, a dissolution, a checkpoint) is a step too, and is kept the same way:

  backlog_step_check.py keep REGISTER --level CL_Story --item fw:ST_X [--item ...] [--lineage fw:L_X] [--control TEXT]
        checks what differs from the last commit; exit 0 and the approvals appended, or exit 2 with the rules named. A hand-written step is not put back: its
        author repairs it. --no-record keeps the register untouched on a refusal.
  backlog_step_check.py approvals REGISTER [--lineage fw:L_X] [--strict]
        the newest approval of each item on each level: CURRENT when the item's statements still give the recorded digest and every approval it relies on is
        current, STALE otherwise, with the reason. --strict exits 1 when one is stale.
  backlog_step_check.py failures REGISTER [--lineage fw:L_X]
        the refused steps no retrospective finding decides. Exit 0 always: it is a list for the retrospective, not a gate.

Levels are the control levels of the vocabulary (CL_TaskStep, CL_Task, CL_Story, CL_SprintPhase, CL_Sprint, CL_Package, CL_Stage, CL_Lineage, CL_Release).
"""
import datetime, glob, hashlib, importlib.util, io, contextlib, os, re, subprocess, sys
import rdflib
from rdflib import URIRef, Namespace, RDF

B = Namespace("http://example.org/backlog#")
SH = Namespace("http://www.w3.org/ns/shacl#")
HERE = os.path.dirname(os.path.abspath(__file__))
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
esc = lambda t: str(t).replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")
local = lambda x: str(x).rsplit("#", 1)[-1].rsplit("/", 1)[-1]
STD = {"backlog": str(B), "xsd": "http://www.w3.org/2001/XMLSchema#"}
HUB = 40   # a record with more neighbours than this is a hub: judged, not passed through


def now():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)


def stamp(t):
    return '"%s"^^xsd:dateTime' % t.strftime("%Y-%m-%dT%H:%M:%SZ")


def newest(stem):
    f = sorted(glob.glob(os.path.join(HERE, stem + "_v*.py")), key=sv)
    return f[-1] if f else None


def graph_of(text):
    g = rdflib.Graph(); g.parse(data=text, format="turtle"); return g


def qname(g, iri):
    """The prefixed name the register itself uses for a full IRI."""
    iri = str(iri)
    for k, v in sorted(((k, str(v)) for k, v in g.namespaces()), key=lambda kv: -len(kv[1])):
        if k and iri.startswith(v) and re.fullmatch(r"[A-Za-z0-9_\-]+", iri[len(v):]): return "%s:%s" % (k, iri[len(v):])
    return "<%s>" % iri


def to_iri(g, name):
    if isinstance(name, URIRef): return name
    if name.startswith("http"): return URIRef(name)
    k, _, loc = name.partition(":")
    ns = dict((a, str(b)) for a, b in g.namespaces())
    if k not in ns: raise SystemExit('REFUSED: the register binds no prefix "%s:"' % k)
    return URIRef(ns[k] + loc)


def header(g):
    """@prefix lines for what the records written here use and the register does not bind."""
    bound = dict((k, str(v)) for k, v in g.namespaces())
    return "".join("@prefix %s: <%s> .\n" % (k, v) for k, v in STD.items() if k not in bound)


def digest(g, item):
    """SHA-256 over the item's own statements, sorted: what an approval of the item covers."""
    lines = sorted("%s %s" % (p.n3(), o.n3()) for p, o in g.predicate_objects(item))
    return hashlib.sha256("\n".join(lines).encode()).hexdigest()


def approvals_of(g, item, level=None):
    out = [a for a in g.subjects(B.approvesItem, item) if level is None or (a, B.approvalOnControlLevel, level) in g]
    return sorted(out, key=lambda a: (str(g.value(a, B.approvedAt)), str(a)))


def approval_text(g, items, level, control, at=None):
    """The approval records of ITEMS, computed on the graph G that already holds the step. An entry of ITEMS is an item (approved on LEVEL) or a pair (item, level);
    they are written in the order given, so a part is named before the whole that relies on it."""
    at = at or now(); o = ""; fresh = {}
    for i, it in enumerate(items):
        item, lvl = it if isinstance(it, tuple) else (it, level)
        q = qname(g, item); pfx = q.split(":")[0] if not q.startswith("<") else None
        n = len(approvals_of(g, item, B[lvl])) + 1
        name = ("%s:Appr_%s_%s_%d" % (pfx, local(item), lvl[3:], n)) if pfx else "<%s_Appr_%s_%d>" % (item, lvl[3:], n)
        below = [fresh.get(c) or (qname(g, approvals_of(g, c)[-1]) if approvals_of(g, c) else None) for c in sorted(g.objects(item, B.decomposesInto))]
        below = [b for b in below if b]
        o += ('%s a backlog:StepApproval ; backlog:approvesItem %s ; backlog:approvalOnControlLevel backlog:%s ;\n    backlog:approvedByControl "%s" ; backlog:coversContentDigest "%s" ; backlog:approvedAt %s%s .\n'
              % (name, q, lvl, esc(control), digest(g, item), stamp(at + datetime.timedelta(seconds=i)), (" ;\n    backlog:reliesOnApproval " + " , ".join(below)) if below else ""))
        fresh[item] = name
    return o


def refusal_text(g, item, level, rules, step, lineage=None, at=None):
    at = at or now(); q = qname(g, item)
    pfx = q.split(":")[0] if not q.startswith("<") else None
    name = ("%s:Refused_%s_%s" % (pfx, local(item), at.strftime("%Y%m%dT%H%M%SZ"))) if pfx else "<%s_Refused_%s>" % (item, at.strftime("%Y%m%dT%H%M%SZ"))
    return ('%s a backlog:RefusedStep ; backlog:refusalConcernsItem %s ; backlog:caughtAtControlLevel backlog:%s ; backlog:refusedAt %s ;\n    backlog:refusedInStep "%s"%s ;\n    backlog:refusedByRule %s .\n'
            % (name, q, level, stamp(at), esc(step), (" ; backlog:belongsToLineage %s" % qname(g, lineage)) if lineage is not None else "",
               " ,\n        ".join('"%s"' % esc(r)[:600] for r in (rules or ["the step was refused"]))))


def record_refusal(path, item, level, rules, step, lineage=None):
    """Appends the record of a refused step to the register at PATH (which holds the state before the step). Never raises: a refusal is printed whatever happens here."""
    try:
        text = open(path, encoding="utf-8").read(); g = graph_of(text)
        rec = refusal_text(g, to_iri(g, item), level, rules, step, to_iri(g, lineage) if lineage is not None else None)
        graph_of("".join("@prefix %s: <%s> .\n" % (k, v) for k, v in g.namespaces()) + header(g) + rec)
        open(path, "w", encoding="utf-8").write(text.rstrip("\n") + "\n" + header(g) + rec)
        return rec.split(" ", 1)[0]
    except Exception as e:
        print("  (the refusal could not be recorded: %s)" % str(e)[:160]); return None


def focused(path, beside=None, forced=None, seen=None):
    """The focused check on what differs from the last commit: [(focus, message)] of the violations, or one entry saying the check did not run. With BESIDE (a lineage) the
    records of that lineage within two links of a changed record are judged too: a change can break a rule on a record that did not change (an objective left with nothing to move it)."""
    vpath = newest("backlog_validate")
    if not vpath: return [("the focused check", "no validator beside this tool; nothing can be said about the records")]
    sp = importlib.util.spec_from_file_location("backlog_validate_mod", vpath); v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
    cap = {}; orig = v.subprocess.run
    def run(*a, **k):
        r = orig(*a, **k)
        if a and "pyshacl" in " ".join(map(str, a[0])): cap["o"] = r.stdout
        return r
    inner = v._changed_subjects
    def wider(data_files, tag, root):
        changed, cur = inner(data_files, tag, root)
        if forced is not None: return {x for x in forced if (x, None, None) in cur}, cur
        if beside is not None:
            # two links out, in both directions; a record that very many others point at (a lineage, the register root) is judged itself and not passed through,
            # or every step would reach the whole lineage again
            def around(c):
                return ({x for x in cur.subjects(None, c) if isinstance(x, URIRef)}
                        | {o for o in cur.objects(c, None) if isinstance(o, URIRef) and not str(o).startswith(str(B)) and (o, None, None) in cur})
            first = set()
            for c in changed: first |= around(c)
            second = set()
            for c in first - set(changed):
                n = around(c)
                if len(n) <= HUB: second |= n
            # only records of the lineage are judged beside the change: the lineage itself and the register root are judged at their own level
            changed = set(changed) | {x for x in first | second if (x, B.belongsToLineage, beside) in cur}
        if seen is not None: seen.update(changed)
        return changed, cur
    try:
        v.subprocess.run = run; v._changed_subjects = wider
        with contextlib.redirect_stdout(io.StringIO()) as said: res = v.validate_focused([path], "HEAD")
        if "o" not in cap:
            if "nothing to check" in said.getvalue(): return []
            if "not inside a git repository" in said.getvalue(): return None
            return [("the focused check", "did not run; nothing can be said about the records")]
        rg = rdflib.Graph(); rg.parse(data=cap["o"] or "", format="turtle")
        return [(local(rg.value(r, SH.focusNode)), str(rg.value(r, SH.resultMessage))[:260]) for r in rg.subjects(SH.resultSeverity, SH.Violation)]
    except SystemExit: raise
    except Exception as e:
        return [("the focused check", "failed to run: %s" % str(e)[:200])]
    finally:
        v.subprocess.run = orig; v._changed_subjects = inner


def lineage_violations(path, lineage):
    vpath = newest("backlog_validate")
    r = subprocess.run([sys.executable, "-B", vpath, "--validate-lineage", local(lineage), path], capture_output=True, text=True)
    out = r.stdout + r.stderr
    m = re.search(r"counts\s*:\s*(\d+) Violation", out)
    if not m: return [("the lineage check", "did not report its counts: %s" % out.strip()[-200:])]
    return [("the lineage", l.strip()[:300]) for l in out.splitlines() if "Violation http" in l or "[Violation]" in l] if int(m.group(1)) else []


def stage_marks(path, lineages):
    """A stage output records the commit that closed its stage. After a rebase or an amended commit that hash is no longer in the history, and no shape can see
    it: the records are unchanged, the history is not. For each stage output of LINEAGES whose mark is a full commit hash (not the zeros of an uncommitted run,
    not a release tag), the hash must be a commit of the repository and, unless the lineage is witnessed on a branch of its own, in the history of HEAD."""
    root = os.path.dirname(os.path.abspath(path)); bad = []
    g = graph_of(open(path, encoding="utf-8").read())
    git = lambda *a: subprocess.run(["git", "-C", root] + list(a), capture_output=True, text=True)
    for L in lineages:
        own_branch = any(True for _ in g.objects(L, B.witnessedOnBranch))
        for o in sorted(set(g.subjects(B.belongsToLineage, L))):
            if (o, RDF.type, B.StageOutput) not in g: continue
            for c in g.objects(o, B.closedAtCommit):
                h = str(c).strip()
                if not re.fullmatch(r"[0-9a-f]{40}", h) or set(h) == {"0"}: continue
                if git("cat-file", "-e", h + "^{commit}").returncode != 0:
                    bad.append((local(o), "the stage mark names the commit %s, which is not a commit of this repository: a rebase or an amended commit changed the history after the stage was closed" % h[:12]))
                elif not own_branch and git("merge-base", "--is-ancestor", h, "HEAD").returncode != 0:
                    bad.append((local(o), "the stage mark names the commit %s, which is not in the history of the branch: a rebase or an amended commit changed the history after the stage was closed" % h[:12]))
    return bad


def reliance(before_text, lineage):
    """(n, None) when the lineage's newest approvals, n of them, are all current in the register as it stood before the step, so the step may rely on them;
    (0, why) when it may not: the lineage holds no approval, or one is stale."""
    try: g = graph_of(before_text)
    except Exception as e: return 0, "the register before the step does not parse"
    newest_of = {}
    for a in g.subjects(RDF.type, B.StepApproval):
        item = g.value(a, B.approvesItem)
        if item != lineage and (item, B.belongsToLineage, lineage) not in g: continue
        k = (item, g.value(a, B.approvalOnControlLevel))
        if k not in newest_of or str(g.value(a, B.approvedAt)) > str(g.value(newest_of[k], B.approvedAt)): newest_of[k] = a
    if not newest_of: return 0, "the lineage holds no approval to rely on"
    for (item, lv), a in sorted(newest_of.items(), key=lambda kv: str(kv[0][0])):
        r = stale_reason(g, a)
        if r: return 0, "the approval %s is stale (%s)" % (local(a), r)
    return len(newest_of), None


def head_text(path):
    root = subprocess.run(["git", "-C", os.path.dirname(os.path.abspath(path)), "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
    if not root: return None
    r = subprocess.run(["git", "-C", root, "show", "HEAD:" + os.path.relpath(os.path.realpath(path), os.path.realpath(root))], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def added_by_step(path, bad, again):
    """Of the violations BAD, those the step added: the same control (AGAIN) is run on the register as the last commit holds it, and a violation that stood there
    already is named and not counted against the step. A step is refused for what it breaks, not for what was broken before it: otherwise the one step that can
    repair a standing violation (resolving an interruption that ran past its time box) is refused for the violation it is there to end (v1.1.0)."""
    if not bad or bad[0][0] in ("the focused check", "the lineage check"): return bad
    head = head_text(path)
    if head is None: return bad
    now_text = open(path, encoding="utf-8").read()
    try:
        open(path, "w", encoding="utf-8").write(head); before = again()
    finally:
        open(path, "w", encoding="utf-8").write(now_text)
    if before is None or (before and before[0][0] in ("the focused check", "the lineage check")): return bad
    stood = [b for b in bad if b in before]
    if stood:
        print("  %d violation(s) stood in the register before this step and are not counted against it (the release still refuses them):" % len(stood))
        for n, m in stood: print("    %s: %s" % (n, m[:200]))
    return [b for b in bad if b not in before]


def check(path, lineage=None, marks_for=(), rely=0):
    """The violations of the step, [] when it passes, None when nothing could be checked (the register is in no git repository, so there is no last commit to compare with).
    RELY > 0: the step relies on that many current approvals, so the records beside the change are judged and the whole lineage is not checked again."""
    seen = set()
    bad = focused(path, beside=lineage if rely > 0 else None, seen=seen)
    if bad is None: return None
    bad = added_by_step(path, bad, lambda: focused(path, forced=seen))
    if not bad: bad = stage_marks(path, [lineage] if lineage is not None else list(marks_for))
    if not bad and lineage is not None and not rely: bad = added_by_step(path, lineage_violations(path, lineage), lambda: lineage_violations(path, lineage))
    return bad


def keep_step(path, before, level, control, items, lineage=None, step="", restore=True, record=True):
    """PATH holds the register with the step written; BEFORE is its text before the step. Returns the names of the approvals appended, or exits 2 after
    putting the register back (RESTORE) and recording the refusal (RECORD)."""
    new = open(path, encoding="utf-8").read()
    try: g = graph_of(new)
    except Exception as e:
        bad = [("the register", "does not parse with the step written: %s" % str(e)[:240])]; g = None
    else:
        items = [(to_iri(g, i[0]), i[1]) if isinstance(i, tuple) else to_iri(g, i) for i in items]; lineage = to_iri(g, lineage) if lineage is not None else None
        firsts = [i[0] if isinstance(i, tuple) else i for i in items]
        marks = [] if lineage is not None else sorted({(i if (i, RDF.type, B.Lineage) in g else g.value(i, B.belongsToLineage)) for i in firsts} - {None})
        rely, why = (0, None)
        if lineage is not None:
            rely, why = (0, "a step on the level of the lineage checks the whole lineage") if level == "CL_Lineage" else reliance(before, lineage)
            print("  relied on %d current approval(s) of the lineage: the records that changed and those beside them were checked, the whole lineage was not checked again" % rely if rely
                  else "  the whole lineage is checked: %s" % why)
            if rely: control = control.replace(", and the check of the lineage", "") + "; the records beside the change were checked and %d current approval(s) of the lineage were relied on" % rely
        bad = check(path, lineage, marks, rely)
    if bad is None:
        print("NOT CHECKED: the register is in no git repository, so there is no last commit to compare the step with; no approval is recorded")
        return []
    if bad:
        if restore: open(path, "w", encoding="utf-8").write(before)
        for n, m in bad: print("  %s: %s" % (n, m))
        if record and restore and items:
            first = items[0][0] if isinstance(items[0], tuple) else items[0]
            name = record_refusal(path, first, items[0][1] if isinstance(items[0], tuple) else level, ["%s: %s" % b for b in bad], step or control, lineage)
            if name: print("  recorded as %s" % name)
        print("REFUSED: the records of this step break %d rule(s)%s" % (len(bad), "; the register is as it was" if restore else "; repair them and keep the step again"))
        sys.exit(2)
    rec = approval_text(g, items, level, control)
    open(path, "w", encoding="utf-8").write(new.rstrip("\n") + "\n" + header(g) + rec)
    return re.findall(r"^(\S+) a backlog:StepApproval", rec, re.M)


def approve(path, items, level, control):
    """Appends the approvals of ITEMS for a step that the calling tool has already judged with its own control (named in CONTROL). No check is run here."""
    text = open(path, encoding="utf-8").read(); g = graph_of(text)
    items = [(to_iri(g, i[0]), i[1]) if isinstance(i, tuple) else to_iri(g, i) for i in items]
    rec = approval_text(g, items, level, control)
    open(path, "w", encoding="utf-8").write(text.rstrip("\n") + "\n" + header(g) + rec)
    return re.findall(r"^(\S+) a backlog:StepApproval", rec, re.M)


def stale_reason(g, a, seen=()):
    """None when approval A is current, else why it is stale."""
    item = g.value(a, B.approvesItem)
    if str(g.value(a, B.coversContentDigest)) != digest(g, item): return "the statements of %s changed after it" % local(item)
    for b in g.objects(a, B.reliesOnApproval):
        # a part that was approved again since is relied on by its newest approval: the approval above stands while its parts stand
        same = approvals_of(g, g.value(b, B.approvesItem), g.value(b, B.approvalOnControlLevel))
        b = same[-1] if same else b
        if b in seen or b == a: continue
        r = stale_reason(g, b, seen + (a,))
        if r: return "it relies on %s, which is stale (%s)" % (local(b), r)
    return None


def cmd_approvals(path, lineage, strict):
    g = graph_of(open(path, encoding="utf-8").read()); L = to_iri(g, lineage) if lineage else None
    newest_of = {}
    for a in g.subjects(RDF.type, B.StepApproval):
        k = (g.value(a, B.approvesItem), g.value(a, B.approvalOnControlLevel))
        if L is not None and k[0] != L and (k[0], B.belongsToLineage, L) not in g: continue
        if k not in newest_of or str(g.value(a, B.approvedAt)) > str(g.value(newest_of[k], B.approvedAt)): newest_of[k] = a
    stale = 0
    for (item, lv), a in sorted(newest_of.items(), key=lambda kv: (str(kv[0][1]), str(kv[0][0]))):
        r = stale_reason(g, a); stale += 1 if r else 0
        print("%-8s %-14s %-40s %s%s" % ("STALE" if r else "CURRENT", local(lv)[3:], local(item), local(a), ("  -- " + r) if r else ""))
    print("approvals: %d newest, %d stale" % (len(newest_of), stale))
    return 1 if (strict and stale) else 0


def undecided(g, lineage=None):
    out = []
    for r in sorted(g.subjects(RDF.type, B.RefusedStep), key=lambda x: (str(g.value(x, B.refusedAt)), str(x))):
        if lineage is not None and (r, B.belongsToLineage, lineage) not in g: continue
        if not any(True for _ in g.subjects(B.decidesRefusedStep, r)): out.append(r)
    return out


def cmd_failures(path, lineage):
    g = graph_of(open(path, encoding="utf-8").read()); L = to_iri(g, lineage) if lineage else None
    und = undecided(g, L)
    for r in und:
        print("%s  %s  %s  %s\n    %s" % (local(r), str(g.value(r, B.refusedAt)), local(g.value(r, B.caughtAtControlLevel) or "?")[3:], local(g.value(r, B.refusalConcernsItem) or "?"),
                                          " | ".join(str(x)[:200] for x in g.objects(r, B.refusedByRule))))
    print("refused steps with no decision: %d of %d" % (len(und), len([r for r in g.subjects(RDF.type, B.RefusedStep) if L is None or (r, B.belongsToLineage, L) in g])))
    return 0


def main(argv):
    if len(argv) < 2 or argv[0] not in ("keep", "approvals", "failures") or not os.path.isfile(argv[1]):
        print(__doc__); return 2
    cmd, path, rest = argv[0], argv[1], argv[2:]
    opt = lambda f: rest[rest.index(f) + 1] if f in rest else None
    if cmd == "approvals": return cmd_approvals(path, opt("--lineage"), "--strict" in rest)
    if cmd == "failures": return cmd_failures(path, opt("--lineage"))
    items = [rest[i + 1] for i, x in enumerate(rest) if x == "--item"]; level = opt("--level")
    if not items or not level or not re.fullmatch(r"CL_[A-Za-z]+", level): print('REFUSED: keep needs --level CL_... and at least one --item'); return 2
    root = subprocess.run(["git", "-C", os.path.dirname(os.path.abspath(path)), "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
    head = subprocess.run(["git", "-C", root, "show", "HEAD:" + os.path.relpath(os.path.abspath(path), root)], capture_output=True, text=True) if root else None
    made = keep_step(path, head.stdout if head is not None and head.returncode == 0 else open(path, encoding="utf-8").read(), level, opt("--control") or "backlog_step_check keep: the focused check of what differs from the last commit" + (", and the check of the lineage" if opt("--lineage") else ""),
                     items, opt("--lineage"), step="a step written by hand", restore=False, record=False)
    print("kept: %s" % ", ".join(made)); return 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--deps"]:
        print(os.path.abspath(__file__)); print(newest("backlog_validate")); sys.exit(0)
    sys.exit(main(sys.argv[1:]))
