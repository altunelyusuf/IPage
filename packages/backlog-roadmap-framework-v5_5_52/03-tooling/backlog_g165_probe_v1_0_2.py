#!/usr/bin/env python3
# register-use: scoped; predicates awaitsWitness, correctsLesson, enforcedByShape, hasExperienceStatement, hasLessonConfidence, hasProfileScope, inLessonFamily, learnedInSegment, lessonOfShape, lessonWitnessedBy, noWitnessRecordedAsOf
# (audited 2026-12-01, Lineage 36, CT-S7: of the records of the register it reads only what this line names)
"""backlog_g165_probe v1.0.2 -- re-runnable proof that the lessons are recorded as experience (G165).

  Every safeguard in the shapes is either the enforcer a governance ruling names or the subject of a lesson record that states, in the words of the experience, what went wrong in practice.
  Checks the shipped files, then plants a bare lesson and expects the validator to refuse it. Exit 0 when every expectation holds."""
import glob, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.dirname(HERE)
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
latest = lambda pat: sorted(glob.glob(os.path.join(PKG, pat)), key=sv)[-1]
TB, AB, SH, VAL = (latest("01-ontologies/backlog_tbox_v*.ttl"), latest("01-ontologies/backlog_abox_v*.ttl"), latest("02-shacl-safeguards/backlog_shacl_v*.ttl"), latest("03-tooling/backlog_validate_v*.py"))
if sys.argv[1:] == ["--deps"]:
    print("\n".join([TB, AB, SH, VAL, os.path.abspath(__file__)])); sys.exit(0)
from rdflib import Graph, Namespace, RDF
B = Namespace("http://example.org/backlog#"); SHN = Namespace("http://www.w3.org/ns/shacl#")
bad = []
def expect(name, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + name + (" (%s)" % detail if detail else ""))
    if not ok: bad.append(name)
g = Graph(); g.parse(AB, format="turtle"); s = Graph(); s.parse(SH, format="turtle")
shapes = {x for x in s.subjects(RDF.type, SHN.NodeShape)} | {x for x in s.subjects(RDF.type, SHN.PropertyShape)}
enforced = {o for r in g.subjects(RDF.type, B.GovernanceRuling) for o in g.objects(r, B.enforcedByShape)}
lessons = list(g.subjects(RDF.type, B.ShapeLesson)); lesson_of = {g.value(l, B.lessonOfShape) for l in lessons}
expect("every safeguard is covered, by a ruling that names it or by a lesson record", not (shapes - enforced - lesson_of), "%d uncovered" % len(shapes - enforced - lesson_of))
# v1.0.1 (Lineage 36, CT-S7): the ruling says a safeguard that no ruling names is recorded by its lesson. A safeguard that had its lesson and was named by a later ruling keeps
# the lesson (records are appended, not removed); what must not happen is a lesson written for a safeguard a ruling of that day already named.
_num = lambda r: int(re.sub(r"\D", "", str(r).rsplit("_G", 1)[-1]) or 0)
_both = {sh: [r for r in g.subjects(B.enforcedByShape, sh)] for sh in enforced & lesson_of}
expect("a safeguard covered both ways had its lesson first: every ruling that names it is later than this ruling (%d such)" % len(_both), all(_num(r) > 165 for rs in _both.values() for r in rs))
expect("every lesson names a safeguard that exists", lesson_of <= shapes, "%d unknown" % len(lesson_of - shapes))
expect("the nine families are all used", len({g.value(l, B.inLessonFamily) for l in lessons}) == 9)
expect("each lesson is complete: statement, family, segment, profile scope, confidence", all(all(g.value(l, p) is not None for p in (B.hasExperienceStatement, B.inLessonFamily, B.learnedInSegment, B.hasProfileScope, B.hasLessonConfidence)) for l in lessons), "%d lessons" % len(lessons))
expect("no lesson statement just repeats the safeguard's name", all(str(g.value(l, B.lessonOfShape)).split("#")[-1] not in str(g.value(l, B.hasExperienceStatement)) for l in lessons))
H = "@prefix backlog: <http://example.org/backlog#> .\n@prefix x: <http://example.org/g165#> .\n"
with tempfile.TemporaryDirectory() as d:
    f = os.path.join(d, "s.ttl"); open(f, "w").write(H + "x:L a backlog:ShapeLesson .\n")
    out = subprocess.run([sys.executable, VAL, f], capture_output=True, text=True, timeout=900).stdout
    for m in ("name the one safeguard", "state the experience", "one lesson family", "where in the lineage", "which profiles", "how sure"):
        expect("a bare lesson is refused: " + m, any("[Violation]" in ln and m in ln for ln in out.splitlines()))
# v1.0.2 (ruling G259; Lineage 36, CT-S20): a lesson names what witnessed it.
arc = sorted(glob.glob(os.path.join(PKG, "01-ontologies/archive/backlog_framework_archive_abox_v*.ttl")), key=sv)
ga = Graph(); ga.parse(AB, format="turtle")
if arc: ga.parse(arc[-1], format="turtle")
KINDS = (B.ControlGap, B.RetrospectiveFinding, B.RefusedStep, B.GovernanceRuling, B.Impediment)
wit = [(l, w) for l in lessons for w in g.objects(l, B.lessonWitnessedBy)]
expect("every witness a lesson names is a record of the register or its archive, and is a gap, a finding, a refused step, a ruling or an impediment (%d links)" % len(wit), bool(wit) and all(any((w, RDF.type, k) in ga for k in KINDS) for _, w in wit))
waiting = {l for st in g.subjects(RDF.type, B.UnwitnessedLessonSet) for l in g.objects(st, B.awaitsWitness)}
corrected = set(g.objects(None, B.correctsLesson))
in_force = [l for l in lessons if l not in corrected]
by_shape = {}
for l in in_force: by_shape.setdefault(g.value(l, B.lessonOfShape), []).append(l)
expect("each safeguard with a lesson has one lesson in force (a corrected lesson is replaced by exactly one)", all(len(v) == 1 for v in by_shape.values()) and all(g.value(c, B.lessonOfShape) == g.value(n, B.lessonOfShape) for n, c in g.subject_objects(B.correctsLesson)), "%d safeguards" % len(by_shape))
free = [l for l in in_force if l not in waiting]
expect("every lesson in force that is not in the set awaiting a witness names a witness or the day none was found, never both, and is of high confidence only with a witness (%d lessons, %d still in the set)" % (len(free), len(waiting)),
       bool(free) and all((g.value(l, B.lessonWitnessedBy) is not None) != (g.value(l, B.noWitnessRecordedAsOf) is not None) and (g.value(l, B.hasLessonConfidence) != B.Confidence_High or g.value(l, B.lessonWitnessedBy) is not None) for l in free))
expect("the set awaiting a witness holds at most the 247 lessons of the day of the ruling, each a lesson with no witness and no such day", 0 < len(waiting) <= 247 and all(l in set(lessons) and g.value(l, B.lessonWitnessedBy) is None and g.value(l, B.noWitnessRecordedAsOf) is None for l in waiting))
LES = ('x:%s a backlog:ShapeLesson ; backlog:lessonOfShape backlog:LessonWitnessShape ; backlog:hasExperienceStatement "The work was said to be done and no check had been run on it."@en ; '
       'backlog:inLessonFamily backlog:LessonFamily_1 ; backlog:learnedInSegment backlog:Segment_Backlog ; backlog:hasProfileScope backlog:Scope_Shared ; backlog:hasLessonConfidence backlog:Confidence_%s%s .\n')
H2 = H + "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\nx:F a backlog:RetrospectiveFinding ; backlog:hasRootCause \"The check was not run.\" .\n"
PLANT = (H2 + LES % ("HighBare", "High", "") + LES % ("HighNone", "High", ' ; backlog:noWitnessRecordedAsOf "2026-12-01"^^xsd:date') + LES % ("Both", "Medium", ' ; backlog:lessonWitnessedBy x:F ; backlog:noWitnessRecordedAsOf "2026-12-01"^^xsd:date')
         + LES % ("Witnessed", "High", " ; backlog:lessonWitnessedBy x:F") + LES % ("None", "Medium", ' ; backlog:noWitnessRecordedAsOf "2026-12-01"^^xsd:date') + LES % ("Old", "High", "")
         + LES % ("Wrong", "High", "") + LES % ("Right", "High", " ; backlog:lessonWitnessedBy x:F ; backlog:correctsLesson x:Wrong")
         + "x:Set a backlog:UnwitnessedLessonSet ; backlog:awaitsWitness x:Old .\n")
def refused(ttl, code, shapes=None):
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "s.ttl"); open(f, "w").write(ttl)
        env = dict(os.environ, BACKLOG_VALIDATE_SHAPES=shapes) if shapes else None
        out = subprocess.run([sys.executable, VAL, f], capture_output=True, text=True, timeout=900, env=env).stdout
    return {ln.split()[1] for ln in out.splitlines() if "[Violation]" in ln and code in ln}
got = refused(PLANT, "LESSON_WITNESS")
expect("planted: a lesson with neither, a lesson of high confidence with no witness, and a lesson that says both are refused", got == {"HighBare", "HighNone", "Both"}, str(sorted(got)))
expect("planted: a witnessed lesson, a medium lesson that says none was found, a lesson still in the set and a corrected lesson are not refused", not ({"Witnessed", "None", "Old", "Wrong", "Right"} & got))
big = PLANT + "x:Set backlog:awaitsWitness " + " , ".join("x:M%d" % i for i in range(247)) + " .\n" + "".join("x:M%d a backlog:ShapeLesson .\n" % i for i in range(247))
expect("planted: a set that names 248 lessons is refused, and one that names a witnessed lesson is refused", refused(big, "LESSON_SET") == {"Set"} and refused(PLANT + "x:Set backlog:awaitsWitness x:Witnessed .\n", "LESSON_SET") == {"Set"} and not refused(PLANT, "LESSON_SET"))
with tempfile.TemporaryDirectory() as d:
    old = os.path.join(d, "shapes_before.ttl"); txt = open(SH).read(); i = txt.index("backlog:LessonWitnessShape a sh:NodeShape")
    open(old, "w").write(txt[:i])    # the shapes as they were before the rule
    expect("with the rule taken out of the shapes the planted lessons are not refused, so the rule is what refuses them", not refused(PLANT, "LESSON_WITNESS", old))
print("VERDICT   :", "PASS" if not bad else "FAIL"); [print("  ", b) for b in bad]
sys.exit(1 if bad else 0)
