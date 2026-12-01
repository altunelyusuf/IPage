#!/usr/bin/env python3
"""backlog_control_tree v1.1.0 -- is every control of the package on a level of the control tree? (Lineage 36, story CT-S1)

The control tree is data: the levels (ControlLevel) and the level below each (reliesOnControlLevel), the level each class marks (onControlLevel, stated in
the vocabulary file), and the level each gate check and each probe guards (guardsControlLevel). The rules on those records are shapes and are read by the validator with every other
rule. Three facts are not in the register and are read here, because a shape cannot read them:
  1 the shapes file itself: every shape reaches exactly one level. The rule is ShapeReachesLevelShape, a shape of the shapes file; this tool runs that
    shape's own query on every shape of the file (the file is never the data of a validation, so the validator alone would never ask it);
  2 the gate script: every section of the newest gate has its record, and no record is of a section that is not there;
  3 the tooling folder: every shipped probe has its record by the stem of its file, and no record is of a probe that does not ship.
v1.1.0 (Lineage 36, story CT-S7): a shipped probe that no section of the gate runs is named (NOT RUN) and, with --strict, fails the check; a probe
that was retired keeps its record with the reason (probeRetiredBecause) and must not ship; a level names the tools that run its controls when a step on the
level is taken (controlsRunByToolStem), each of which must ship, and a level with neither a gate section nor such a tool is printed as unguarded.
It prints the tree: per level, the classes, shapes, gate sections and probes, the probes no gate section runs, and the recorded gaps.

Usage: backlog_control_tree.py [--package DIR] [--table FILE.tsv] [--strict]
Exit 0 every control is placed; 1 something is unplaced (each is named); 2 the tree itself is missing.
"""
import glob, os, re, sys
import rdflib
from rdflib.plugins.sparql import prepareQuery

HERE = os.path.dirname(os.path.abspath(__file__))
B = rdflib.Namespace("http://example.org/backlog#"); SH = rdflib.Namespace("http://www.w3.org/ns/shacl#"); RDF = rdflib.RDF
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
def newest(pat):
    f = sorted(glob.glob(pat), key=sv)
    return f[-1] if f else None
local = lambda x: str(x).split("#")[-1]
NOT_PROBES = {"backlog_probe_changed", "backlog_probe_inputs"}   # tools about probes, not probes
OLD_SECTIONS = {"Gate0_ManifestSelfVerify": 1, "GateP_TurtleParse": 2, "GateK_VersionIdentity": 3, "GateR_ShaclReconcile": 5}   # recorded before the sections were numbered


def main():
    args = sys.argv[1:]
    pkg = os.path.abspath(args[args.index("--package") + 1]) if "--package" in args else os.path.dirname(HERE)
    table = args[args.index("--table") + 1] if "--table" in args else None
    strict = "--strict" in args; idle = []
    tool = os.path.join(pkg, "03-tooling")
    shapes_f = newest(os.path.join(pkg, "02-shacl-safeguards", "backlog_shacl_v*.ttl")); reg_f = newest(os.path.join(pkg, "01-ontologies", "backlog_abox_v*.ttl"))
    gate_f = newest(os.path.join(tool, "backlog_gate_v*.sh"))
    tbox_f = newest(os.path.join(pkg, "01-ontologies", "backlog_tbox_v*.ttl"))
    s = rdflib.Graph(); s.parse(shapes_f, format="turtle"); r = rdflib.Graph(); r.parse(reg_f, format="turtle"); r.parse(tbox_f, format="turtle")   # the level of a class is stated in the vocabulary file
    levels = sorted(set(r.subjects(RDF.type, B.ControlLevel)), key=local)
    if not levels:
        print("VERDICT: NO TREE -- the register holds no control level"); return 2
    # the order of the tree, lowest first
    depth = {}
    def dep(l, seen=()):
        if l in depth: return depth[l]
        below = [x for x in r.objects(l, B.reliesOnControlLevel) if x not in seen]
        depth[l] = 1 + max([dep(x, seen + (l,)) for x in below], default=-1); return depth[l]
    levels.sort(key=lambda l: (dep(l), local(l)))
    bad = []; rows = []; count = {l: {"classes": 0, "shapes": 0, "gate sections": 0, "probes": 0, "probes not run": 0} for l in levels}
    for c, l in r.subject_objects(B.onControlLevel):
        if l in count: count[l]["classes"] += 1; rows.append(("class", local(c), local(l), ""))
    # 1 the shapes file: the rule is the shape's own query
    both = s + r
    q = None
    for c in s.objects(B.ShapeReachesLevelShape, SH.sparql): q = s.value(c, SH.select)
    if q is None:
        bad.append("the shapes file holds no ShapeReachesLevelShape, so no shape is asked for its level")
    else:
        pq = prepareQuery(str(q), initNs={"backlog": B, "sh": SH})
        for shp in sorted(set(s.subjects(RDF.type, SH.NodeShape)), key=local):
            if not isinstance(shp, rdflib.URIRef): continue
            if list(both.query(pq, initBindings={"this": shp})):
                bad.append("shape %s reaches no control level, or more than one" % local(shp)); continue
            lv = both.value(shp, B.guardsControlLevel) or next((both.value(c, B.onControlLevel) for c in s.objects(shp, SH.targetClass) if both.value(c, B.onControlLevel) is not None), None)
            if lv in count: count[lv]["shapes"] += 1; rows.append(("shape", local(shp), local(lv), "stated on the shape" if both.value(shp, B.guardsControlLevel) is not None else "through its target class"))
            else: bad.append("shape %s names a level that is not a control level of the register" % local(shp))
    # 2 the gate script
    gate = open(gate_f, encoding="utf-8").read()
    secs = [re.sub(r" ==$", "", x).strip() for x in re.findall(r'^echo "== (.*?)"', gate, re.M)]
    rec = {}
    for gt in r.subjects(RDF.type, B.ReleaseGate):
        n = OLD_SECTIONS.get(local(gt))
        if n is None:
            m = re.fullmatch(r"GateSection_(\d+)", local(gt)); n = int(m.group(1)) if m else None
        if n is None: bad.append("gate record %s is tied to no section of the gate script" % local(gt)); continue
        if n in rec: bad.append("section %d of the gate has two records (%s, %s)" % (n, local(rec[n]), local(gt)))
        rec[n] = gt
    for i, title in enumerate(secs, 1):
        if i not in rec: bad.append("section %d of the gate (%s) has no record in the register" % (i, title[:60])); continue
        lv = r.value(rec[i], B.guardsControlLevel)
        if lv in count: count[lv]["gate sections"] += 1; rows.append(("gate section", "%02d %s" % (i, title), local(lv), ""))
        else: bad.append("the record of gate section %d names no control level" % i)
    for n in sorted(rec):
        if n > len(secs): bad.append("gate record %s is of section %d, and the gate has %d" % (local(rec[n]), n, len(secs)))
    # 3 the probes
    shipped = {re.sub(r"_v\d+_\d+_\d+\.py$", "", os.path.basename(f)) for f in glob.glob(os.path.join(tool, "*probe*.py")) + glob.glob(os.path.join(tool, "*drill*.py"))} - NOT_PROBES
    recp = {}
    for p in r.subjects(RDF.type, B.ControlProbe):
        st = r.value(p, B.probeFileStem)
        if st is not None: recp[str(st)] = p
    for st in sorted(shipped - set(recp)): bad.append("probe %s ships and has no record in the register" % st)
    retired = {st for st, p in recp.items() if r.value(p, B.probeRetiredBecause) is not None}
    for st in sorted(set(recp) - shipped - retired): bad.append("probe record %s names a file that does not ship (%s) and gives no reason for its retirement" % (local(recp[st]), st))
    for st in sorted(retired & shipped): bad.append("probe %s is recorded as retired and still ships" % st)
    for st in sorted((shipped & set(recp)) - retired):
        lv = r.value(recp[st], B.guardsControlLevel); run = st in gate
        if not run: (bad if strict else idle).append("probe %s ships and no section of the gate runs it: put it in the gate's list or retire it with its reason" % st)
        if lv in count:
            count[lv]["probes"] += 1; count[lv]["probes not run"] += 0 if run else 1
            rows.append(("probe", st, local(lv), "run by the gate" if run else "run by no gate section"))
        else: bad.append("the record of probe %s names no control level" % st)
    # the tree
    print("control tree of %s  (shapes %s, gate %s)" % (os.path.basename(reg_f), os.path.basename(shapes_f), os.path.basename(gate_f)))
    stepby = {}
    for l in levels:
        stepby[l] = sorted(str(x) for x in r.objects(l, B.controlsRunByToolStem))
        for st in stepby[l]:
            if not glob.glob(os.path.join(tool, st + "_v*.py")): bad.append("level %s names the tool %s for its controls, and no such tool ships" % (local(l), st))
    print("%-22s %8s %7s %14s %7s %15s   relies on" % ("level", "classes", "shapes", "gate sections", "probes", "probes not run"))
    for l in levels:
        c = count[l]
        print("%-22s %8d %7d %14d %7d %15d   %s" % (str(r.value(l, rdflib.RDFS.label) or local(l)), c["classes"], c["shapes"], c["gate sections"], c["probes"], c["probes not run"],
                                                    ", ".join(sorted(str(r.value(x, rdflib.RDFS.label) or local(x)) for x in r.objects(l, B.reliesOnControlLevel))) or "-"))
    print("controls run when a step on the level is taken:")
    for l in levels:
        print("  %-22s %s" % (str(r.value(l, rdflib.RDFS.label) or local(l)), ", ".join(stepby[l]) or ("-- (the gate only)" if count[l]["gate sections"] else "UNGUARDED: no gate section and no step tool")))
    print("retired probes: %d" % len(retired))
    gaps = sorted(set(r.subjects(RDF.type, B.ControlGap)), key=local)
    print("recorded gaps: %d" % len(gaps))
    for gp in gaps:
        closers = list(r.objects(gp, B.gapClosedBy)); done = bool(closers) and all((c, B.hasState, B.Done) in r for c in closers)
        print("  %-6s %s  at %s" % ("closed" if done else "open", local(gp), ", ".join(sorted(str(r.value(x, rdflib.RDFS.label) or local(x)) for x in r.objects(gp, B.gapAtControlLevel)))))
    if table:
        with open(table, "w", encoding="utf-8") as fh:
            fh.write("kind\tname\tlevel\tnote\n" + "".join("\t".join(x) + "\n" for x in rows))
    for b in idle: print("NOT RUN: " + b)
    for b in bad: print("UNPLACED: " + b)
    print("VERDICT: " + ("PASS -- every class placed marks one level, and every shape, gate section and probe is on one level" if not bad else "FAIL -- %d control(s) unplaced" % len(bad)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
