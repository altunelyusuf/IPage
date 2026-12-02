#!/usr/bin/env python3
"""backlog_validate v1.16.0 — conformance validator for the Backlog & Roadmap
Semantic Framework (http://example.org/backlog 1.0.0).

v1.22.0 (Lineage 36, story CT-S4, 2026-11-29): `--validate-lineage` and `--focus-changed` run their queries as the full check does, and the lineage check takes its list of records from a file (no slices that each load the graph again), and a lineage of more than 400 records is read from the report of the full check. Both hand the work to a pyshacl
process of its own, and that process did not load the query module (backlog_sparql_memo): every query was parsed again for every record and its patterns were ordered without
knowing the checked record, so the check of one lineage's records cost more than the check of the whole register (52 to 169 s for three small lineages, over 600 s for the
largest, against 110 s for the register). The process now loads the module first; inputs, outputs, messages and exit codes are as before.

v1.21.0 (Lineage 29 resume, 2026-11-25): `--validate-lineage` splits its list of records into slices that fit the operating system's argument limit and checks every slice; a lineage of several thousand records crashed with "Argument list too long".
v1.20.0 (Lineage 33, box 66, review r1): `--validate-lineage` and `--focus-changed` no longer read a pyshacl that crashed, or printed nothing, as a clean report: they exit 2 and say so. Found by an independent review that put a pyshacl exiting 1 in front of the validator and saw "0 Violation ... safe profile source". Review r2: the lineage check also reads the records that link to, or are linked from, the lineage's own records and belong to no other lineage (the box tool's records carry no belongsToLineage), for two links (further reaches the shared executor definitions and every other lineage's runs).

v1.16.0 (G103, consumer-package handover, correctness): Gate K's walk of every shipped, versioned
.ttl file for an owl:Ontology declaration now SKIPS 03-tooling/fixtures/. Found running the new
OntologyHeaderVersionConsistencyShape's own proving fixture through the real release gate, not by
inspection: a fixture individual planted to test a header MISMATCH (Hdr_Mismatch, deliberately wrong
versionInfo/versionIRI, by design) is itself a real owl:Ontology declaration inside a real versioned
.ttl file on disk, so Gate K read it as a genuine file-level version claim about the FIXTURE FILE and
failed. A fixture proves what a shape catches; it does not make a real claim about its own filename's
version, which is exactly the distinction Gate K exists to check for files that do. Checked that no
other owl:Ontology declaration currently ships under 03-tooling/fixtures/ before narrowing the walk,
so nothing this gate already caught stops being caught.

v1.17.0 (G126, resources only): the per-shape results are kept in ONE bundle file per data key (`shapes_<data key>.json`, shape key -> report), not one file per shape. The
cache directory of this package's own gate held 1,371,528 files, 460 MB of data and 5.7 GB of disk, because every file takes a whole disk block and a data change writes
about 475 of them. A bundle is read once, a missing shape is judged and added, and the bundle is rewritten whole (re-read and merged first, so two runs lose at most their
own new entries, never a wrong one). The key of a shape result is unchanged, so a bundle can only replay an identical computation. A bundle keeps at most 4,000 entries
(oldest dropped). Results are compared one by one with the per-file run in backlog_validate_cache_probe.

v1.15.0 (G99 release D, speed only): each SPARQL query text is parsed once per process, not once per focus node (backlog_sparql_memo). Measured on one validation of the live register: 21.6 s, of which rdflib's parser and translator took 19.1 s; with the parse kept, 3.8 s. Results compared one by one on three fixtures: identical. The memo module is named in every cache key.

v1.14.0 (G99 release A2, speed only): a result is kept PER SHAPE. The judgement of one top-level shape is a pure function of that shape's definition (and the shapes it
points to, and the prefix and function declarations), of the data after the rules have run, and of the pyshacl version; pyshacl itself loops over the shapes and
judges each against the same graph. So the key of a shape's result is the hash of exactly those inputs, and a release that changes one shape judges that
shape again and replays the rest. A changed byte of any data file, T-Box, rule, declaration or of this tool changes the data key and judges every shape
again. Nothing is skipped: backlog_validate_cache_probe proves equality with the uncached run and that each planted change misses.
BACKLOG_VALIDATE_NOSHAPECACHE=1 gives the v1.13.0 run; the memo dir (BACKLOG_VALIDATE_MEMO_DIR, or BACKLOG_VALIDATE_SHAPE_DIR when set) holds the shape results as shape_<key>.ttl.

v1.13.0 (G99 release A, speed only): one validation is split over the machine's cores. Every shard loads the same shapes and data and runs
EVERY rule first (rules can add statements other shapes read), then judges its own share of the top-level shapes (named shapes sorted by IRI,
dealt out in turn; unnamed shapes go to shard 0). Shapes that other shapes point to are still resolved in full inside each shard. The parent merges
the shard reports and REFUSES the run if the shards do not together judge exactly the shapes there are (each shard reports "mine of total").
Nothing is skipped or loosened: backlog_validate_cache_probe proves, on a register that violates, that the sharded report equals the unsharded
one result for result. BACKLOG_VALIDATE_SHARDS=1 gives the old single-process run; the default is the core count, at most 4.

v1.12.0 (Lineage 17, OESC-S01): the package ships one vocabulary, one data and one shapes file per subject. The rules that used to
ship as a second shapes file are in the shapes file, and the severity-promotion overlay is no longer a shipped file: it is derived
from the shapes and the audit's own record in the data file (backlog_make_promoted_shapes) whenever a register adopting the audit
is validated. The memo key hashes the inputs the derivation is a function of (shapes and data file), so it stays stable.

Design points that are not incidental:

* The SUPPRESSION COST of the declared conformance level is reported on every
  run. A register declaring L1_Core is validated against 43 fewer constraints
  than one declaring L3_Governed — measured, not estimated — and until now the
  report said only "0 Violation", with nothing indicating how many checks never
  executed. A clean result at a low level and a clean result at a high level
  printed identically. They are not the same claim and should not read the same.

* Advisory results are reported as a GROUPED DIGEST — a count per distinct
  message — not as a bare total and not as one line per result. A reader of a
  parallel session put the failure precisely: "175 Warning" with no content is a
  number a human learns to skip past, and the advisory tier then protects nothing
  it was built to surface. One line per result is the opposite failure: 175 lines
  nobody reads either. The digest is the granularity that says WHAT KIND of advice
  is outstanding, which is the decision-relevant fact. Individual advisory lines
  are still printed while the total stays small enough to read.

* Conformance is reported as ZERO sh:Violation results, not as an empty
  report. pyshacl sets conforms=False when any result exists, including
  advisory sh:Warning and sh:Info, but SHACL-spec conformance is about
  violations. Counting all results would fail a register on advice.
* Every PASS line prints the shapes file, its SHA-256, the pyshacl and
  rdflib versions, and the mode. A pass claim that does not carry its
  measurement configuration is not a measurement.
* owl:imports statements are stripped before validation. The framework's
  upstream subjects (core, testing, release-history) are not resolvable
  from this package, and a silently failed import would validate a
  smaller graph than the one claimed.

* Gate K (--gate-k) checks version identity mechanically: for every shipped
  ontology file, owl:versionInfo must equal the owl:versionIRI token and the
  filename version token. A mismatch is invisible to a reader who trusts the
  filename, so it is never left to inspection.

Usage:
  backlog_validate_v1_5_0.py DATA.ttl [DATA2.ttl ...]
  backlog_validate_v1_5_0.py --next DATA.ttl [--method IRI]
  backlog_validate_v1_5_0.py --gate-k
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import warnings
warnings.filterwarnings("ignore", message=".*UTF-8 encoding.*")   # v1.19.0: the N-Triples intermediate files draw rdflib's encoding notice on every read; it says nothing about the data
import glob
import subprocess
import sys
import tempfile

try:
    import rdflib
    from rdflib import Graph, URIRef
except ImportError:
    sys.exit("rdflib is required: pip install rdflib pyshacl --break-system-packages")

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
SH = rdflib.Namespace("http://www.w3.org/ns/shacl#")
BL = rdflib.Namespace("http://example.org/backlog#")

def _semver(path):
    m = re.search(r"_v(\d+)_(\d+)_(\d+)\.[a-z]+$", os.path.basename(path))
    return tuple(int(x) for x in m.groups()) if m else (0, 0, 0)


def latest(subdir, stem, ext="ttl"):
    """Resolve a pointer by PATTERN, not by pinned filename: the highest-versioned
    stem_v*.ext in subdir. Version bumps of an ontology then never require editing
    the tooling that reads it — the same version-independent pointer rule the OE
    Operating Discipline applies to its own artifact references."""
    hits = glob.glob(os.path.join(PKG, subdir, "%s_v*.%s" % (stem, ext)))
    if not hits:
        raise SystemExit("no artifact matching %s/%s_v*.%s" % (subdir, stem, ext))
    return sorted(hits, key=_semver)[-1]


TBOX = latest("01-ontologies", "backlog_tbox")
ABOX = latest("01-ontologies", "backlog_abox")
SHAPES = os.environ.get("BACKLOG_VALIDATE_SHAPES") or latest("02-shacl-safeguards", "backlog_shacl")


# v1.15.0: parse each SPARQL query text once per process, not once per focus node (backlog_sparql_memo; measured 21.6 s -> 3.8 s on one validation, identical results).
# The module is part of every cache key below, because a cache must name every file the computation reads (OE rule R9).
SPARQL_MEMO = None
_memo_hits = sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "backlog_sparql_memo_v*.py")), key=_semver)
if _memo_hits:
    SPARQL_MEMO = _memo_hits[-1]
    import importlib.util as _ilu
    _spec = _ilu.spec_from_file_location("backlog_sparql_memo", SPARQL_MEMO)
    _mod = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_mod); _mod.install()


_OVERLAY = [None]


def _derived_overlay():
    """The severity-promotion overlay, derived from SHAPES and the audit's SeverityPromotion individuals in ABOX. Written to a
    throwaway file because pyshacl is handed a path; never shipped."""
    if _OVERLAY[0] is None:
        import importlib.util
        mk = sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "backlog_make_promoted_shapes_v*.py")), key=_semver)[-1]
        spec = importlib.util.spec_from_file_location("backlog_make_promoted_shapes", mk)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        g, _unaudited, dropped, bad = m.derive(Graph().parse(SHAPES, format="turtle"), Graph().parse(ABOX, format="turtle"))
        if dropped or bad:
            raise SystemExit("the severity audit's record is not derivable: %d dropped, %d malformed (run backlog_make_promoted_shapes)" % (len(dropped), len(bad)))
        fd, path = tempfile.mkstemp(suffix=".promoted.ttl"); os.close(fd)
        g.serialize(path, format="turtle")
        _OVERLAY[0] = path
    return _OVERLAY[0]


def sha256(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def load(paths):
    g = Graph()
    for p in paths:
        g.parse(p, format="nt" if str(p).endswith(".nt") else "turtle")
    for triple in list(g.triples((None, rdflib.OWL.imports, None))):
        g.remove(triple)
    return g


_REF = {}
_FW = "http://example.org/backlog-framework-register#"


# v1.19.0 (Lineage 31, story Probes; speed only): BACKLOG_VALIDATE_ONLY_MESSAGE=TEXT judges only the top-level shapes whose own definition (with the shapes it reaches) carries TEXT, so a probe that
# counts the results of one named shape does not wait for the other ~776. The rules still all run first and the data is the same, so the shape judged gives the result the full run gives it (backlog_validate_only_probe proves
# this on planted faults, and that a text matching no shape is REFUSED, never read as silence). The report says it is restricted and its verdict line reads RESTRICTED, so a partial run cannot be mistaken for conformance.
# v1.18.0 (Lineage 22): the roadmap-report runs the plan step records in the register are register statements too. They sit in another namespace than the register's, so they were kept as
# "controlled individuals" while the register they report on was dropped, and the first one made the positive fixture violate "a report must name the register" (the gate refused release 1.468.0).
_RUNS = "http://example.org/report#"


def reference_abox(data_files):
    """The data file as REFERENCE for validating other data. The package's one data file holds the controlled individuals and, in
    the framework's own namespace, the live register. When something else is being validated (a fixture, a candidate register), only
    the controlled individuals may be reference: the live register's adoptions, completions and scores must not judge it. When the
    data file itself is among the files validated, it is used whole."""
    if any(os.path.abspath(f) == os.path.abspath(ABOX) for f in data_files):
        return ABOX
    if "p" not in _REF:
        # v1.19.0: the reference is a pure function of the data file's bytes, so it is kept beside the memo under that digest and read back (parsing the live register to strip it took 3 s of every validation)
        _cd = os.environ.get("BACKLOG_VALIDATE_MEMO_DIR") or tempfile.gettempdir()
        _cp = os.path.join(_cd, "aux_reference_%s.nt" % hashlib.sha256((sha256(ABOX) + _FW + _RUNS + sha256(os.path.abspath(__file__))).encode()).hexdigest()[:32])
        if os.path.isfile(_cp) and os.path.getsize(_cp) > 0:
            _REF["p"] = _cp
            return _cp
        g = Graph().parse(ABOX, format="turtle")
        for t in [t for t in g if isinstance(t[0], rdflib.URIRef) and (str(t[0]).startswith(_FW) or str(t[0]).startswith(_RUNS))]:
            g.remove(t)
        fd, path = tempfile.mkstemp(suffix=".reference.nt"); os.close(fd)
        g.serialize(path, format="nt")
        try:
            _tmp = _cp + ".%d.tmp" % os.getpid(); shutil.copyfile(path, _tmp); os.replace(_tmp, _cp)
        except OSError:
            pass
        _REF["p"] = path
    return _REF["p"]


def serialize(graph, suffix):
    fd, path = tempfile.mkstemp(suffix=suffix)
    os.close(fd)
    graph.serialize(path, format="nt" if suffix.endswith(".nt") else "turtle")     # v1.19.0: the files the run itself reads again are N-Triples, which rdflib parses several times faster than Turtle
    return path


def _serialized_shapes(shapes):
    """v1.19.0: the shapes as the run reads them (parsed, owl:imports dropped, serialised) are a pure function of the file's bytes, so they are kept beside the memo under that digest."""
    cd = os.environ.get("BACKLOG_VALIDATE_MEMO_DIR") or tempfile.gettempdir()
    cp = os.path.join(cd, "aux_shapes_%s.nt" % hashlib.sha256((sha256(shapes) + sha256(os.path.abspath(__file__))).encode()).hexdigest()[:32])
    if os.path.isfile(cp) and os.path.getsize(cp) > 0:
        return cp
    path = serialize(load([shapes]), ".shapes.nt")
    try:
        tmp = cp + ".%d.tmp" % os.getpid(); shutil.copyfile(path, tmp); os.replace(tmp, cp)
    except OSError:
        pass
    return path


def pyshacl_version():
    try:
        import pyshacl
        return getattr(pyshacl, "__version__", "unknown")
    except ImportError:
        return "unknown"


def promoted_overlay(data_files):
    """v1.248.0: if the DATA declares backlog:adoptsRuleSet backlog:RS_SeverityAudit_20260909, this
    register is validated against the severity-promotion overlay instead of the base shapes. A change
    in what a rule REFUSES binds only work that declared it; enforcement never runs before the
    development in progress has completed (G89, G91).

    v1.12.0: the adoption is read from the data's TRIPLES, not searched for in its text. Until v1.11.0 this looked for the two
    words in the file's text, which was harmless while the vocabulary and the register lived in different files; once one data
    file holds the controlled individuals (the audit's own rule set among them) and the register, the two words are always
    present and every register would have been judged by the promoted severities. Found by validating the merged file: 54
    violations where the unmerged register had 0."""
    g = load(data_files)
    B_ = rdflib.Namespace("http://example.org/backlog#")
    for s in g.subjects(B_.adoptsRuleSet, B_.RS_SeverityAudit_20260909):
        if (s, rdflib.RDF.type, B_.Lineage) not in g:
            return _derived_overlay()
    return None


def _latest_overlay():
    """The derived overlay (a throwaway file), or None when the audit's record is absent from the data file."""
    try:
        return _derived_overlay()
    except SystemExit:
        raise


def lineage_rule_set_adopters(data_files):
    """v1.11.0 (an adopting project handover, successor-opening-ruleset-scope-and-mission-digest): the lineages
    that adopt RS_SeverityAudit_20260909 for themselves. A register-level adoption binds everything the
    register carries; a lineage-level one binds only that lineage's own work and the items it admitted,
    so a successor can adopt at its opening without its predecessor's closed history being re-judged
    (G89). Returns the set of adopting Lineage URIs (empty when adoption, if any, is register-level)."""
    B_ = rdflib.Namespace("http://example.org/backlog#")
    g = load(data_files)
    out = set()
    for s in g.subjects(B_.adoptsRuleSet, B_.RS_SeverityAudit_20260909):
        if (s, rdflib.RDF.type, B_.Lineage) in g:
            out.add(s)
    return out


def _lineage_scope(g, lineages):
    """The focus nodes a lineage-level adoption binds: the lineage, everything created during it, and
    the items its own Backlog-stage output admitted (a successor's carried work)."""
    B_ = rdflib.Namespace("http://example.org/backlog#")
    nodes = set()
    for L in lineages:
        nodes.add(L)
        nodes.update(g.subjects(B_.belongsToLineage, L))
        for o in g.subjects(B_.belongsToLineage, L):
            nodes.update(g.subjects(B_.admittedByOutput, o))
    return nodes


def _memo_key(data_files):
    h = hashlib.sha256()
    _ov = promoted_overlay(data_files)
    for p in [os.path.abspath(__file__), TBOX, ABOX, SHAPES] + ([SPARQL_MEMO] if SPARQL_MEMO else []) + sorted(data_files):
        h.update(os.path.basename(p).encode()); h.update(open(p, "rb").read())
    h.update(("|only|" + (os.environ.get("BACKLOG_VALIDATE_ONLY_MESSAGE") or "")).encode())     # v1.19.0: a restricted run's output is never replayed for a whole run, nor a whole run's for a restricted one
    return h.hexdigest()


def _resolve_baseline_file(path, tag, root):
    """Resolve a versioned file's own past version at an older tag, by stem not filename --
    the same real bug found and fixed in backlog_lineage_order_check_v1_8_0.py (L-123):
    a versioned file is renamed on every real content change (G94), so the current filename
    routinely never existed at an older tag at all. Returns the real, historical content as
    a string, or None if genuinely absent at that tag under any version."""
    rel = os.path.relpath(os.path.abspath(path), root)
    r = subprocess.run(["git", "show", "%s:%s" % (tag, rel)], cwd=root, capture_output=True, text=True)
    if r.returncode == 0:
        return r.stdout
    rel_dir, base_name = os.path.split(rel)
    stem = re.sub(r"_v\d+_\d+_\d+(\.\w+)$", r"", base_name)
    ls = subprocess.run(["git", "ls-tree", "--name-only", tag, "--", (rel_dir + "/" if rel_dir else "")],
                         cwd=root, capture_output=True, text=True)
    cands = sorted(n for n in ls.stdout.splitlines() if os.path.basename(n).startswith(stem + "_v"))
    if not cands:
        return None
    r2 = subprocess.run(["git", "show", "%s:%s" % (tag, cands[-1])], cwd=root, capture_output=True, text=True)
    return r2.stdout if r2.returncode == 0 else None


def _changed_subjects(data_files, baseline_tag, root):
    """Real subjects whose own triples differ between the baseline tag and the current data
    files -- new subjects and subjects with any changed triple. Used only to scope a fast,
    explicitly-opt-in focused validation; never used to decide what a full validation checks."""
    cur = load(data_files)
    base_g = Graph()
    for f in data_files:
        text = _resolve_baseline_file(f, baseline_tag, root)
        if text is None:
            continue
        try:
            base_g.parse(data=text, format="turtle")
        except Exception:
            continue
    changed = set()
    for s, p, o in cur:
        if (s, p, o) not in base_g:
            changed.add(s)
    return changed, cur


def _focus_file(names):
    fd, path = tempfile.mkstemp(suffix=".focus.txt"); os.write(fd, ",".join(names).encode()); os.close(fd)
    return path


# v1.22.0: pyshacl's own command line, run in a process that has loaded the query module first (when there is one), as the full check's workers have.
_PYSHACL_RUN = ("import sys, importlib.util\n"
                "m = sys.argv.pop(1)\n"
                "if m:\n"
                "    sp = importlib.util.spec_from_file_location('backlog_sparql_memo', m); mm = importlib.util.module_from_spec(sp); sp.loader.exec_module(mm); mm.install()\n"
                "for i, a in enumerate(sys.argv):\n"
                "    if a.startswith('@focus:'): sys.argv[i] = open(a[7:]).read()\n"
                "from pyshacl.cli import main\n"
                "sys.argv[0] = 'pyshacl'\n"
                "main()\n")
_PYSHACL = [sys.executable, "-c", _PYSHACL_RUN, SPARQL_MEMO or ""]


def validate_focused(data_files, baseline_tag):
    """v1.7.0: FAST, EXPLICITLY-OPT-IN, POTENTIALLY INCOMPLETE. Not memoized, not a substitute
    for validate() -- a real, measured 210x-plus speedup (confirmed: 210.3s full vs ~1s focused,
    same fixture) from scoping pyshacl's own --focus to only the real subjects that changed
    since baseline_tag, instead of re-checking the whole graph on every call. The real,
    honest risk this trades for that speed: shapes that compare a changed subject against
    OTHER, unchanged ones (uniqueness, sibling checks) can miss a new violation that the
    change causes on an unchanged sibling's own focus node, because that sibling is never
    re-checked. Exists for fast, local iteration during active development, per the adopting project's
    own real, evidenced handover (backlog_validate-runtime-at-production-scale) -- always run
    a full validate() before any real commit or publish; this function never replaces it."""
    root = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                           cwd=os.path.dirname(os.path.abspath(data_files[0])),
                           capture_output=True, text=True).stdout.strip()
    if not root:
        print("FOCUSED VALIDATION: not available -- not inside a git repository, no baseline to diff against")
        return 2, {}
    changed, cur = _changed_subjects(data_files, baseline_tag, root)
    if not changed:
        print("FOCUSED VALIDATION: no real subject differs from %s -- nothing to check" % baseline_tag)
        return 0, {"Violation": 0, "Warning": 0, "Info": 0}
    _ov = promoted_overlay(data_files)
    shapes = _ov if _ov else SHAPES
    shapes_path = serialize(load([shapes]), ".shapes.ttl")
    data_path = serialize(load([TBOX, reference_abox(data_files)] + data_files), ".data.ttl")
    focus_list = ",".join(sorted(str(s) for s in changed if not isinstance(s, rdflib.BNode)))
    proc = subprocess.run(
        _PYSHACL + ["-s", shapes_path, "-a", "-f", "turtle",
         "--focus", focus_list, data_path],
        capture_output=True, text=True,
    )
    report = Graph()
    if proc.returncode not in (0, 1) or not proc.stdout.strip():
        print("ERROR: pyshacl did not produce a report (exit %s); nothing was checked" % proc.returncode)
        print(proc.stderr[-500:], file=sys.stderr)
        return 2, {}
    try:
        report.parse(data=proc.stdout, format="turtle")
    except Exception:
        print(proc.stdout)
        print(proc.stderr, file=sys.stderr)
        return 2, {}
    counts = {"Violation": 0, "Warning": 0, "Info": 0}
    for result in report.subjects(rdflib.RDF.type, SH.ValidationResult):
        sev = report.value(result, SH.resultSeverity)
        name = str(sev).rsplit("#", 1)[-1] if sev else "Violation"
        counts[name] = counts.get(name, 0) + 1
    print("FOCUSED VALIDATION -- FAST, POTENTIALLY INCOMPLETE, not a substitute for a full run")
    print("baseline    : %s" % baseline_tag)
    print("real subjects checked: %d (of the full graph's own real, larger total)" % len(changed))
    print("counts      : %d Violation, %d Warning, %d Info"
          % (counts.get("Violation", 0), counts.get("Warning", 0), counts.get("Info", 0)))
    print("WARNING     : cross-subject shapes (uniqueness, sibling comparisons) on an UNCHANGED "
          "subject that this change newly affects are not re-checked here. Run a full validate() "
          "before any real commit or publish.")
    return (2 if counts.get("Violation", 0) else 0), counts


def validate_lineage(data_files, lineage_local_name):
    """v1.8.0: real safety mechanism for profile derivation, built directly from the owner's own
    named risk -- a historic lineage might be non-conformant to CURRENT standards, and deriving a
    profile from it would risk quietly codifying a weaker requirement future lineages inherit.
    backlog_archive_conformance only confirms a RECORDED conformance value has not been tampered
    with since a lineage's own closure; it never re-checks that lineage's real content against
    today's live, current shapes. This does exactly that: finds every real subject
    belongsToLineage <lineage_local_name> across all given data files (the live register AND the
    archive, when both are passed), and validates ONLY those subjects against the CURRENT, live
    shapes and rules via pyshacl's own --focus -- reusing validate_focused()'s own proven
    mechanism, scoped by lineage membership instead of by git-diff. A lineage that does not pass
    cleanly here is NOT a safe source for a new LineageProfile, regardless of what standard was
    in force when it was originally closed."""
    cur = load(data_files)
    B = rdflib.Namespace("http://example.org/backlog#")
    L = None
    for s in cur.subjects(rdflib.RDF.type, B.Lineage):
        if loc_name(s) == lineage_local_name:
            L = s
            break
    if L is None:
        print("VALIDATE-LINEAGE: no real Lineage named %s found in the given data files" % lineage_local_name)
        return 2, {}
    members = set(cur.subjects(B.belongsToLineage, L))
    members.add(L)
    # v1.20.0 (box 66, review r2): the records a box tool or a ceremony writes (readiness checks, transition events, plan baselines, checkpoints,
    # planning and refinement events) carry no belongsToLineage of their own; they are the lineage's by their links. A record joins the lineage when it
    # links to, or is linked from, one of its records, belongs to no other lineage, is not the register root and is not itself a lineage; repeated to a fixed point.
    _ns = str(L).rsplit("#", 1)[0] + "#"
    _skip = {rdflib.RDF.type, B.instanceOf}
    def _plain(x):
        return (isinstance(x, rdflib.URIRef) and str(x).startswith(_ns) and x not in members
                and not list(cur.objects(x, B.belongsToLineage))
                and not (x, B.isRegisterRoot, rdflib.Literal(True)) in cur
                and not (x, rdflib.RDF.type, B.Lineage) in cur and not (x, rdflib.RDF.type, B.Mission) in cur)
    _grow = set(members); _hops = 0
    while _grow and _hops < 2:   # two links out and in: further than that reaches the shared executor definitions and every other lineage's runs
        _hops += 1
        _new = set()
        for m in _grow:
            for p, o in cur.predicate_objects(m):
                if p not in _skip and _plain(o): _new.add(o)
            for s, p in cur.subject_predicates(m):
                if p not in _skip and _plain(s): _new.add(s)
        members |= _new
        _grow = _new
    if not members:
        print("VALIDATE-LINEAGE: %s has no real subjects to check" % lineage_local_name)
        return 0, {"Violation": 0, "Warning": 0, "Info": 0}
    _ov = promoted_overlay(data_files)
    shapes = _ov if _ov else SHAPES
    shapes_path = serialize(load([shapes]), ".shapes.ttl")
    data_path = serialize(load([TBOX, reference_abox(data_files)] + data_files), ".data.ttl")
    # v1.21.0: a large lineage's focus list overran the operating system's argument limit (Lineage 29, "Argument list too long"); the list is split into slices that fit and every slice is checked, the reports joined
    _names = sorted(str(s) for s in members if not isinstance(s, rdflib.BNode))
    # v1.22.0: the list is handed over in a file and read inside the process, so no limit of the operating system applies and one process checks every record
    # (each slice had loaded the whole graph again).
    _slices = [_names]
    # A lineage of more than a few hundred records is most of its register: the full check, which shares the shapes between the cores and keeps each shape's result,
    # is then the cheaper way, and the results for the lineage's own records are taken from its report. BACKLOG_LINEAGE_VIA=focus or =full forces one way (the probe compares them).
    _via = os.environ.get("BACKLOG_LINEAGE_VIA") or ("full" if len(_names) > 400 else "focus")
    _full_outs = None
    if _via == "full":
        os.environ.setdefault("BACKLOG_VALIDATE_MEMO_DIR", os.path.join(os.path.expanduser("~"), ".backlog_validate_memo"))   # the gate's own place: a second lineage of the same register is then read back, not judged again
        _full_outs, _errs = _run_pyshacl(shapes_path, data_path, [TBOX, ABOX] + list(data_files))
        if _full_outs is None:
            print("ERROR: the full check did not produce a report; nothing was checked"); return 2, {}
        _slices = []
    report = Graph()
    if _full_outs is not None:
        _whole = Graph()
        for _o in _full_outs: _whole.parse(data=_o, format="turtle")
        _mine = set(_names)
        for _r in list(_whole.subjects(rdflib.RDF.type, SH.ValidationResult)):
            if str(_whole.value(_r, SH.focusNode)) in _mine:
                for _t in _whole.triples((_r, None, None)): report.add(_t)
    for _sl in _slices:
        proc = subprocess.run(_PYSHACL + ["-s", shapes_path, "-a", "-f", "turtle", "--focus", "@focus:" + _focus_file(_sl), data_path], capture_output=True, text=True)
        if proc.returncode not in (0, 1) or not proc.stdout.strip():
            print("ERROR: pyshacl did not produce a report (exit %s); nothing was checked" % proc.returncode)
            print(proc.stderr[-500:], file=sys.stderr)
            return 2, {}
        try:
            report.parse(data=proc.stdout, format="turtle")
        except Exception:
            print(proc.stdout)
            print(proc.stderr, file=sys.stderr)
            return 2, {}
    counts = {"Violation": 0, "Warning": 0, "Info": 0}
    findings = []
    for result in report.subjects(rdflib.RDF.type, SH.ValidationResult):
        sev = report.value(result, SH.resultSeverity)
        name = str(sev).rsplit("#", 1)[-1] if sev else "Violation"
        counts[name] = counts.get(name, 0) + 1
        findings.append((name, str(report.value(result, SH.focusNode)), str(report.value(result, SH.resultMessage))))
    print("VALIDATE-LINEAGE: %s against CURRENT, live shapes (not its own day's standard)" % lineage_local_name)
    print("real subjects checked: %d" % len(members))
    print("counts      : %d Violation, %d Warning, %d Info"
          % (counts.get("Violation", 0), counts.get("Warning", 0), counts.get("Info", 0)))
    for name, node, msg in findings:
        if name == "Violation":
            print("  - %s %s: %s" % (name, node, msg[:200]))
    if counts.get("Violation", 0):
        print("VERDICT     : NOT a safe profile source -- fails CURRENT standards, regardless of its own day's rules")
    else:
        print("VERDICT     : safe profile source -- holds clean under CURRENT, live shapes")
    return (2 if counts.get("Violation", 0) else 0), counts


def loc_name(uri):
    return str(uri).rsplit("#", 1)[-1]


def validate(data_files):
    """v1.6.0: memoized when BACKLOG_VALIDATE_MEMO_DIR is set. The key covers this
    script's own bytes, the resolved TBox/ABox/shapes/rules bytes and every data
    file's bytes, so no edit to any input can return a stale answer; a cache is
    only ever a replay of an identical computation. Exists because one pyshacl
    evaluation of this suite costs 20-46 s on one core AT THIS PACKAGE'S OWN
    FIXTURE SCALE (133-995 triples) and the release gate plus clause-proof
    evaluate ~20 (fixture, suite) pairs of which fewer than half are distinct --
    and because the gate must be RESUMABLE: a session's per-call runtime ceiling
    is below one full gate run (G10), so a caller that keeps the cache directory
    across calls finishes the same gate in pieces, each piece a real computation,
    none of them repeated. Replaces backlog_validate_memo (a shell shim that only
    the gate could reach; clause-proof calls this script directly and was never
    memoized).

    REAL ADOPTER SCALE (v1.7.0, per the adopting project's own evidenced handover,
    backlog_validate-runtime-at-production-scale): the 20-46s figure above
    describes ONLY this package's own small self-test fixtures. A real, actively-
    developed adopter register measured directly at 24,770 triples (13,132 in
    the adopter's own register alone) took 361.5s (~6 min) uncached, confirmed
    CPU-bound throughout (99.4-99.9%), not I/O-stalled. Confirmed close to
    LINEAR for a largely-conformant graph (13.7x the triples took 15.1x the
    time); a violation-heavy graph costs more per triple (enumerating many
    results is real, separate work). Root cause investigated directly, not
    guessed: SHACL-AF rules contribute only ~7% of runtime; the cost is real
    volume -- (shapes x real content scale), e.g. 39 real shapes alone target
    backlog:WorkItem, and a register with hundreds of real WorkItems means
    thousands of (shape, node) evaluations from that one target class alone.
    This is not a defect in any one shape; it is the honest cost of full,
    every-item validation at that scale. For fast, LOCAL iteration during
    active development, use validate_focused()/--focus-changed TAG instead: a
    measured 210x-plus speedup by scoping to only the real subjects that
    changed since a baseline tag -- but it is explicitly opt-in and
    POTENTIALLY INCOMPLETE (see its own docstring); a full, unscoped
    validate() (this function) remains mandatory before any real commit or
    publish, and memoization here still helps most for exact-repeat calls,
    not the first call after a real edit, which memoization cannot address."""
    memo_dir = os.environ.get("BACKLOG_VALIDATE_MEMO_DIR")
    if not memo_dir:
        return _validate(data_files)
    os.makedirs(memo_dir, exist_ok=True)
    memo_path = os.path.join(memo_dir, _memo_key(data_files) + ".json")
    if os.path.exists(memo_path):
        with open(memo_path) as fh:
            hit = json.load(fh)
        sys.stdout.write(hit["stdout"])
        return hit["code"], hit["counts"]
    import io
    real_stdout, buf = sys.stdout, io.StringIO()
    sys.stdout = buf
    try:
        code, counts = _validate(data_files)
    finally:
        sys.stdout = real_stdout
    sys.stdout.write(buf.getvalue())
    if isinstance(counts, dict) and counts:
        with open(memo_path, "w") as fh:
            json.dump({"code": code, "counts": counts, "stdout": buf.getvalue()}, fh)
    return code, counts


def _shard_count():
    v = os.environ.get("BACKLOG_VALIDATE_SHARDS")
    try:
        n = int(v) if v else min(os.cpu_count() or 1, 4)
    except ValueError:
        n = 1
    return max(1, n)


_SHNS = "http://www.w3.org/ns/shacl#"
_NOFOLLOW = {str(rdflib.RDF.type), _SHNS + "targetClass", _SHNS + "targetNode", _SHNS + "targetSubjectsOf", _SHNS + "targetObjectsOf", _SHNS + "prefixes"}


def _term(g, t, seen=()):
    """Canonical text of a term; a blank node is its own structure (labels differ between parses)."""
    if isinstance(t, rdflib.BNode):
        if t in seen:
            return "[cycle]"
        return "[" + ";".join(sorted(p.n3() + " " + _term(g, o, seen + (t,)) for p, o in g.predicate_objects(t))) + "]"
    return t.n3()


def _flat(g, node):
    return ("<%s>" % node if isinstance(node, URIRef) else "_") + "{" + ";".join(sorted(p.n3() + " " + _term(g, o) for p, o in g.predicate_objects(node))) + "}"


def _is_shape_like(g, n):
    return isinstance(n, URIRef) and any(str(p).startswith(_SHNS) for p in g.predicates(n, None))


def _reach(g, node):
    """The shape and every shape-like node it can lead to (through any non-target predicate, also inside blank nodes and lists)."""
    R, todo = set(), [node]
    while todo:
        x = todo.pop()
        if x in R:
            continue
        R.add(x)
        stack = [x]
        inner = set()
        while stack:                                   # walk blank nodes hanging from x
            y = stack.pop()
            for p, o in g.predicate_objects(y):
                if str(p) in _NOFOLLOW:
                    continue
                if isinstance(o, rdflib.BNode) and o not in inner:
                    inner.add(o); stack.append(o)
                elif _is_shape_like(g, o) and o not in R:
                    todo.append(o)
    return R


def _digest_of(g, nodes):
    h = hashlib.sha256()
    for t in sorted(_flat(g, n) for n in nodes):
        h.update(t.encode("utf-8")); h.update(b"\n")
    return h.hexdigest()


def shape_digests(g, nodes):
    """([(shape id, digest)] in the order of NODES, rules digest). A shape's digest covers its reach and the global declarations; the rules digest covers every
    node that carries a rule (with its reach) and the same declarations, because rules change the graph every shape is judged on."""
    glob_nodes = set(g.subjects(rdflib.RDF.type, URIRef(_SHNS + "SPARQLFunction"))) | set(g.subjects(rdflib.RDF.type, URIRef(_SHNS + "JSFunction")))
    glob_nodes |= set(g.subjects(rdflib.RDF.type, URIRef(_SHNS + "SPARQLTarget"))) | set(g.subjects(rdflib.RDF.type, URIRef(_SHNS + "SPARQLTargetType")))
    decl = sorted(_term(g, o) for o in g.objects(None, URIRef(_SHNS + "declare")))
    gd = hashlib.sha256((_digest_of(g, glob_nodes) + "|".join(decl)).encode()).hexdigest()
    out = []
    for n in nodes:
        d = hashlib.sha256((gd + _digest_of(g, _reach(g, n))).encode()).hexdigest()
        out.append((str(n) if isinstance(n, URIRef) else "bnode:" + d, d))
    rule_nodes = set()
    for n in set(g.subjects(URIRef(_SHNS + "rule"), None)):
        rule_nodes |= _reach(g, n)
    return out, hashlib.sha256((gd + _digest_of(g, rule_nodes)).encode()).hexdigest()


def _list_shapes(shapes_path):
    import pyshacl
    from pyshacl.shapes_graph import ShapesGraph
    g = Graph().parse(shapes_path, format="nt" if shapes_path.endswith(".nt") else "turtle")
    sg = ShapesGraph(g)
    nodes = [s.node for s in sg.shapes]
    d, rules = shape_digests(g, nodes)
    total = len(d)
    unmatched = []
    only = os.environ.get("BACKLOG_VALIDATE_ONLY_MESSAGE")
    if only:
        texts = [t for t in only.split("\x1e") if t]
        _hit = {t: False for t in texts}
        _keep = []
        for x, n in zip(d, nodes):
            _fl = [_flat(g, r) for r in _reach(g, n)]
            _m = [t for t in texts if any(t in f for f in _fl)]
            for t in _m: _hit[t] = True
            if _m: _keep.append(x)
        d = _keep
        unmatched = [t for t, h in _hit.items() if not h]
    sys.stdout.write(json.dumps({"digests": [x[1] for x in d], "rules": rules, "total": total, "only": only, "unmatched": unmatched if only else []}))


def shard_worker(k, n, shapes_path, data_path, want_path, data_digest, outdir):
    """One shard: the same graph, every rule, and the k-th share of the WANTED top-level shapes. Each judged shape's report is written to outdir
    as <key>.ttl; the share is reported on stderr."""
    import pyshacl
    from pyshacl.shapes_graph import ShapesGraph
    from pyshacl.shape import Shape
    from pyshacl.validator import Validator
    want = sorted(json.load(open(want_path)))
    orig, seen, caps, depth = ShapesGraph.shapes, {}, {}, [0]

    def shapes(self):
        if "mine" not in seen:
            allsh = list(orig.fget(self))
            dg, _r = shape_digests(self.graph, [s.node for s in allsh])
            keyed = {hashlib.sha256((d + data_digest).encode()).hexdigest(): s for s, (_sid, d) in zip(allsh, dg)}
            mine_keys = [key for i, key in enumerate(want) if i % n == k]
            mine = [keyed[key] for key in mine_keys if key in keyed]
            if os.environ.get("BACKLOG_VALIDATE_SHARD_FAULT") == "drop" and k == n - 1:
                mine = mine[:len(mine) // 2]     # test seam for the probe's self-proof: a share lost, honestly reported
            seen["asked"], seen["mine"] = len(mine_keys), mine
            seen["keys"] = {id(s): key for key, s in keyed.items()}
        return seen["mine"]
    ShapesGraph.shapes = property(shapes)
    ov = Shape.validate

    def val(self, executor, target_graph, focus=None, _evaluation_path=None):
        top = depth[0] == 0
        depth[0] += 1
        try:
            r = ov(self, executor, target_graph, focus, _evaluation_path)
        finally:
            depth[0] -= 1
        if top:
            caps[id(self)] = (r[0], r[1], self.sg)
        return r
    Shape.validate = val
    pyshacl.validate(data_path, shacl_graph=shapes_path, data_graph_format="nt" if data_path.endswith(".nt") else "turtle", shacl_graph_format="nt" if shapes_path.endswith(".nt") else "turtle", advanced=True)
    done = 0
    for sid, (conf, reps, sg) in caps.items():
        key = seen["keys"][sid]
        vg, _t = Validator.create_validation_report(sg, conf, reps)
        tmp = os.path.join(outdir, key + ".tmp")
        vg.serialize(tmp, format="turtle"); os.replace(tmp, os.path.join(outdir, key + ".ttl")); done += 1
    sys.stderr.write("SHARD %d %d %d %d\n" % (k, n, done, seen.get("asked", -1)))


def _bytes_digest(paths):
    h = hashlib.sha256()
    for p in sorted(paths, key=lambda x: os.path.basename(x)):
        h.update(os.path.basename(p).encode()); h.update(open(p, "rb").read())
    return h.hexdigest()


BUNDLE_MAX = 4000


def _bundle_read(path):
    try:
        d = json.load(open(path, encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def _bundle_write(path, fresh):
    """Merge FRESH into whatever the bundle holds NOW (another run may have added to it), keep the newest BUNDLE_MAX, replace atomically. Returns the merged bundle."""
    cur = _bundle_read(path)
    for k, v in fresh.items():
        cur.pop(k, None); cur[k] = v
    while len(cur) > BUNDLE_MAX:
        cur.pop(next(iter(cur)))
    tmp = path + ".%d.tmp" % os.getpid()
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(cur, fh)
    os.replace(tmp, path)
    return cur


def _run_shapes(shapes_path, data_path, input_files):
    """Per-shape cached run. Returns (list of turtle reports, list of notes) or (None, notes) when it must be refused."""
    cache = os.environ.get("BACKLOG_VALIDATE_SHAPE_DIR") or os.environ.get("BACKLOG_VALIDATE_MEMO_DIR") or tempfile.mkdtemp(prefix="shapecache_")
    os.makedirs(cache, exist_ok=True)
    # v1.19.0: the listing is a pure function of the shapes' bytes, this tool's bytes and the restriction, so it is kept under that digest and read back (it took 0.7 s of every validation)
    _lk = hashlib.sha256((_bytes_digest([shapes_path, os.path.abspath(__file__)]) + "|" + (os.environ.get("BACKLOG_VALIDATE_ONLY_MESSAGE") or "") + pyshacl_version()).encode()).hexdigest()[:32]
    _lf = os.path.join(cache, "aux_list_%s.json" % _lk)
    info = None
    if os.path.isfile(_lf):
        try:
            info = json.load(open(_lf))
        except Exception:
            info = None
    if info is None:
        lp = subprocess.run([sys.executable, os.path.abspath(__file__), "--list-shapes", shapes_path], capture_output=True, text=True)
        try:
            info = json.loads(lp.stdout)
        except Exception:
            return None, [lp.stderr[-400:]]
        try:
            _t = _lf + ".%d.tmp" % os.getpid(); json.dump(info, open(_t, "w")); os.replace(_t, _lf)
        except OSError:
            pass
    if info.get("only") and (not info["digests"] or info.get("unmatched")):
        return None, ["RESTRICTED REFUSED: no shape carries the text %r, so a run restricted to it would say nothing" % (info.get("unmatched") or [info["only"]])[0]]
    data_digest = hashlib.sha256((info["rules"] + _bytes_digest(input_files + [os.path.abspath(__file__)] + ([SPARQL_MEMO] if SPARQL_MEMO else [])) + pyshacl_version()).encode()).hexdigest()
    keys = {hashlib.sha256((d + data_digest).encode()).hexdigest() for d in info["digests"]}
    bundle_path = os.path.join(cache, "shapes_" + data_digest + ".json")
    bundle = _bundle_read(bundle_path)
    want = sorted(k for k in keys if k not in bundle)
    notes = ["SHAPECACHE hits=%d ran=%d of %d" % (len(keys) - len(want), len(want), len(keys))]
    if want:
        n = max(1, min(_shard_count(), len(want)))
        out = tempfile.mkdtemp(prefix="shapeout_")
        wp = os.path.join(out, "want.json"); json.dump(want, open(wp, "w"))
        procs = []
        for k in range(n):
            fe = tempfile.TemporaryFile("w+")
            procs.append((subprocess.Popen([sys.executable, os.path.abspath(__file__), "--shard-worker", str(k), str(n), shapes_path, data_path, wp, data_digest, out],
                                           stdout=subprocess.DEVNULL, stderr=fe, text=True), fe))
        asked = done = 0
        for p, fe in procs:
            p.wait(); fe.seek(0); e = fe.read()
            m = re.search(r"^SHARD (\d+) (\d+) (\d+) (-?\d+)$", e, re.M)
            if p.returncode != 0 or not m:
                return None, ["SHARD REFUSED: a shard failed or reported nothing:\n" + e[-400:]]
            done += int(m.group(3)); asked += int(m.group(4))
        got = {f[:-4] for f in os.listdir(out) if f.endswith(".ttl")}
        if got != set(want) or done != len(want) or asked != len(want):
            return None, ["SHARD REFUSED: the shards judged %d of the %d shapes asked for" % (len(got), len(want))]
        fresh = {k: open(os.path.join(out, k + ".ttl"), encoding="utf-8").read() for k in want}
        shutil.rmtree(out, ignore_errors=True)
        bundle = _bundle_write(bundle_path, fresh)
        bundle.update(fresh)
    return [bundle[k] for k in sorted(keys)], notes


def _run_pyshacl(shapes_path, data_path, input_files=()):
    """Return (list of turtle reports, list of stderr texts); (None, notes) is a refusal. BACKLOG_VALIDATE_NOSHAPECACHE=1 is the v1.13.0 run."""
    if not os.environ.get("BACKLOG_VALIDATE_NOSHAPECACHE") and input_files:
        outs, notes = _run_shapes(shapes_path, data_path, list(input_files))
        for x in notes:
            print(x, file=sys.stderr)
        return outs, notes
    n = _shard_count()
    if n == 1 or os.environ.get("BACKLOG_VALIDATE_NOSHAPECACHE") == "single":
        proc = subprocess.run([sys.executable, "-m", "pyshacl", "-s", shapes_path, "-a", "-f", "turtle", data_path], capture_output=True, text=True)
        if proc.returncode not in (0, 1) or not proc.stdout.strip():
            return None, ["pyshacl did not produce a report (exit %s); nothing was checked: %s" % (proc.returncode, proc.stderr[-300:])]
        return [proc.stdout], [proc.stderr]
    return None, ["no shards without the cache are shipped; use BACKLOG_VALIDATE_NOSHAPECACHE=single"]


def _validate(data_files):
    global SHAPES
    _ov = promoted_overlay(data_files)
    if _ov:
        SHAPES = _ov
    data_path = serialize(load([TBOX, reference_abox(data_files)] + data_files), ".data.nt")
    shapes_path = _serialized_shapes(SHAPES)

    outs, errs = _run_pyshacl(shapes_path, data_path, [TBOX, ABOX] + list(data_files))
    if outs is None:
        return 2, {}
    only = os.environ.get("BACKLOG_VALIDATE_ONLY_MESSAGE")
    report = Graph()
    try:
        for o in outs:
            report.parse(data=o, format="turtle")
    except Exception:
        print("\n".join(outs))
        print("\n".join(errs), file=sys.stderr)
        return 2, {}

    # v1.11.0: a lineage-level rule-set adoption. The overlay differs from the base shapes only in the
    # severity of named shapes (the release gate refuses any other difference), so the base results are
    # re-graded: a result whose focus node lies in an adopting lineage takes the overlay's severity.
    _adopters = lineage_rule_set_adopters(data_files)
    if _adopters and _latest_overlay():
        _ovg = Graph(); _ovg.parse(_latest_overlay(), format="turtle")
        _bsg = Graph(); _bsg.parse(SHAPES, format="turtle")
        _sev = lambda gg: {s: o for s, o in gg.subject_objects(SH.severity) if isinstance(s, URIRef)}
        _base_sev, _over_sev = _sev(_bsg), _sev(_ovg)
        _diff = {s: o for s, o in _over_sev.items() if _base_sev.get(s) != o}
        _scope = _lineage_scope(load(data_files), _adopters)
        _regraded = 0
        for result in list(report.subjects(rdflib.RDF.type, SH.ValidationResult)):
            src = report.value(result, SH.sourceShape)
            if report.value(result, SH.focusNode) in _scope and src in _diff:
                report.set((result, SH.resultSeverity, _diff[src])); _regraded += 1
        print("rule set    : RS_SeverityAudit_20260909 adopted by lineage(s) %s -- %d result(s) on their own work re-graded to the severity audit's record in the data file; everything else at base severity"
              % (", ".join(sorted(str(x).rsplit("#", 1)[-1] for x in _adopters)), _regraded))

    counts = {"Violation": 0, "Warning": 0, "Info": 0}
    findings = []
    for result in report.subjects(rdflib.RDF.type, SH.ValidationResult):
        sev = report.value(result, SH.resultSeverity)
        name = str(sev).rsplit("#", 1)[-1] if sev else "Violation"
        counts[name] = counts.get(name, 0) + 1
        findings.append((name,
                         str(report.value(result, SH.focusNode)),
                         str(report.value(result, SH.resultMessage))))

    print("shapes      : %s (sha256 %s)" % (os.path.basename(SHAPES), sha256(SHAPES)[:16]))
    print("data        : %s" % ", ".join(os.path.basename(f) for f in data_files))
    print("tooling     : pyshacl %s, rdflib %s, advanced mode ON" % (pyshacl_version(), rdflib.__version__))

    print("results     : %d Violation, %d Warning, %d Info"
          % (counts["Violation"], counts["Warning"], counts["Info"]))

    # Violations are always listed individually: each one blocks a release and the
    # focus node is the actionable part.
    for name, focus, msg in sorted(f for f in findings if f[0] == "Violation"):
        print("  [%-9s] %-48s %s" % (name, focus.rsplit("#", 1)[-1], msg))

    # Advisories are grouped by message. A total alone teaches a reader to skip it;
    # one line per result is unreadable at scale. The count per distinct message is
    # what a human actually decides on.
    advisories = [f for f in findings if f[0] in ("Warning", "Info")]
    if advisories:
        grouped = {}
        for sev, focus, msg in advisories:
            grouped.setdefault((sev, msg), []).append(focus.rsplit("#", 1)[-1])
        print("advisory    : %d result(s) across %d distinct message(s)"
              % (len(advisories), len(grouped)))
        for (sev, msg), nodes in sorted(grouped.items(), key=lambda kv: (-len(kv[1]), kv[0][1])):
            shown = ", ".join(sorted(nodes)[:4]) + (", …" if len(nodes) > 4 else "")
            print("  %4d x [%-7s] %s" % (len(nodes), sev, msg[:96]))
            print("            on: %s" % shown)
        if len(advisories) <= 20:
            for sev, focus, msg in sorted(advisories):
                print("  [%-9s] %-48s %s" % (sev, focus.rsplit("#", 1)[-1], msg))

    if only:
        print("restricted  : only the shapes carrying %r were judged; this is not a conformance verdict" % only)
        print("VERDICT     : RESTRICTED (%d violations of the shapes judged)" % counts["Violation"])
        return (1 if counts["Violation"] else 0), counts
    if counts["Violation"] == 0:
        print("VERDICT     : CONFORMANT (0 violations at sh:Violation severity; "
              "advisory results above are not conformance failures)")
        return 0, counts
    print("VERDICT     : NON-CONFORMANT (%d violations)" % counts["Violation"])
    return 1, counts


def next_item(data_files, method):
    g = load([TBOX, reference_abox(data_files)] + data_files)
    query = """
    SELECT ?id ?value WHERE {
      ?item backlog:hasState backlog:Ready ;
            backlog:hasIdentifier ?id ;
            backlog:hasPriorityScore ?sc .
      ?sc backlog:scoredByMethod ?method ; backlog:hasScoreValue ?value .
      FILTER NOT EXISTS {
        ?item backlog:dependsOn ?d . ?d backlog:hasState ?ds .
        FILTER(?ds != backlog:Done)
      }
    } ORDER BY DESC(?value) LIMIT 1
    """
    rows = list(g.query(query, initNs={"backlog": BL},
                        initBindings={"method": URIRef(method)} if method else None))
    if not rows:
        print("NEXT: nothing is startable — no Ready item with all dependencies Done and a score under this method.")
        return 0
    for rid, value in rows:
        print("NEXT: %s (score %s, method %s)" % (rid, value, method or "any"))
    return 0


def gate_k():
    """Gate K — versionInfo == versionIRI token == filename token, for every ontology file.

    v1.16.0 (G103): a file the SAME convention `backlog_clause_proof` already uses (any subject
    declared `backlog:hasExpectedPolarity backlog:Polarity_Negative`) marks itself a deliberately-
    adversarial proof fixture, not a real shipped ontology artifact -- an owl:Ontology individual
    planted there to prove a SHAPE catches a header mismatch is making that mismatch on purpose, not
    claiming a false version about its own file. Skipped, with the same [SKIP] convention as a
    missing version token, so the skip is visible rather than silent. A file with no such
    declaration (this package's own TBox, shapes, abox, and its two worked-example exercise
    fixtures) is checked exactly as before -- found by checking, not assumed: confirmed those two
    exercise fixtures' own headers are self-consistent before narrowing anything.
    """
    failures = 0
    checked = 0
    B = rdflib.Namespace("http://example.org/backlog#")
    # every shipped Turtle file, not only the subject directories: an ontology
    # declaration outside 01/02 (package provenance, deposits) carries version
    # metadata too, and a gate that never looks at it cannot fail on it.
    for path in sorted(glob.glob(os.path.join(PKG, "0*", "**", "*.ttl"), recursive=True)):
        g = Graph()
        g.parse(path, format="turtle")
        fname = os.path.basename(path)
        if any(str(pol).endswith("Polarity_Negative") for pol in g.objects(None, B.hasExpectedPolarity)):
            print("  [SKIP ] %s (declares itself a negative proof fixture, not a real ontology artifact)" % fname)
            continue
        m = re.search(r"_v(\d+)_(\d+)_(\d+)\.ttl$", fname)
        if not m:
            print("  [SKIP ] %s (no version token in filename)" % fname)
            continue
        file_ver = ".".join(m.groups())
        for onto in g.subjects(rdflib.RDF.type, rdflib.OWL.Ontology):
            checked += 1
            info = g.value(onto, rdflib.OWL.versionInfo)
            viri = g.value(onto, rdflib.OWL.versionIRI)
            iri_ver = str(viri).rstrip("/").rsplit("/", 1)[-1] if viri else None
            ok = (str(info) == file_ver) and (iri_ver == file_ver)
            if not ok:
                failures += 1
            print("  [%s] %-46s versionInfo=%s versionIRI=%s filename=%s"
                  % ("PASS" if ok else "FAIL", fname, info, iri_ver, file_ver))
    print("Gate K: %d ontology declarations checked, %d mismatches" % (checked, failures))
    return 1 if failures else 0


def main():
    if sys.argv[1:2] == ["--shard-worker"]:
        shard_worker(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6], sys.argv[7], sys.argv[8]); sys.exit(0)
    if sys.argv[1:2] == ["--list-shapes"]:
        _list_shapes(sys.argv[2]); sys.exit(0)
    ap = argparse.ArgumentParser(description="Validate a register against the backlog framework.")
    ap.add_argument("data", nargs="*", help="register Turtle file(s)")
    ap.add_argument("--gate-k", action="store_true", help="run Gate K version-identity check and exit")
    ap.add_argument("--each", action="store_true",
                    help="validate each file SEPARATELY in one process, printing a per-file "
                         "verdict line. Exists because the TBox and shapes are re-parsed and "
                         "re-inferred on every invocation, so validating eight fixtures cost "
                         "eight full loads; the package's release gate grew slower than the "
                         "publisher's runtime and the package became unpublishable. Nothing is "
                         "skipped — each file still gets its own independent validation.")
    ap.add_argument("--polarity", action="store_true",
                    help="print '<file> <positive|negative|undeclared>' for each file, from the "
                         "fixture's own hasExpectedPolarity, and exit. The gate uses this instead "
                         "of inferring from the filename.")
    ap.add_argument("--next", action="store_true", help="print the next item to work instead of validating")
    ap.add_argument("--method", default="http://example.org/backlog#Method_WSJF",
                    help="prioritisation method IRI for --next")
    ap.add_argument("--focus-changed", metavar="TAG",
                    help="v1.7.0, real fix for the adopting project's own evidenced production-scale handover: "
                         "validate ONLY the real subjects that differ from TAG (a git tag/ref), via "
                         "pyshacl's own --focus. A real, measured 210x-plus speedup for a small, local "
                         "edit (confirmed: 210.3s full vs ~1s focused, same fixture) -- but "
                         "POTENTIALLY INCOMPLETE: a shape comparing the change against an unchanged "
                         "sibling can miss a new violation there, since the sibling is never "
                         "re-checked. For fast, local iteration only; always run a full validation "
                         "(no --focus-changed) before any real commit or publish.")
    ap.add_argument("--validate-lineage", metavar="NAME",
                    help="v1.8.0, real safety mechanism for profile derivation: validate ONLY the "
                         "named lineage's own real subjects against CURRENT, live shapes -- not "
                         "the standard in force when it was originally closed. A lineage that does "
                         "not pass cleanly here is not a safe source for a new LineageProfile. Pass "
                         "both the live register and the archive as data files to check an archived "
                         "lineage.")
    args = ap.parse_args()

    if args.gate_k:
        sys.exit(gate_k())
    if not args.data:
        ap.error("no register file given")
    if args.focus_changed:
        code, counts = validate_focused(args.data, args.focus_changed)
        sys.exit(code)
    if args.validate_lineage:
        code, counts = validate_lineage(args.data, args.validate_lineage)
        sys.exit(code)
    if args.polarity:
        for f in args.data:
            print("POLARITY %s %s" % (os.path.basename(f), expected_polarity(f) or "undeclared"))
        sys.exit(0)
    if args.next:
        sys.exit(next_item(args.data, args.method))
    if args.each:
        worst = 0
        for f in args.data:
            code, counts = validate([f])
            print("EACH %s %s violations=%d"
                  % (os.path.basename(f), "FAIL" if code else "PASS",
                     counts.get("Violation", 0) if isinstance(counts, dict) else -1))
            worst = max(worst, code)
        sys.exit(worst)
    code, _ = validate(args.data)
    sys.exit(code)


def expected_polarity(fixture_path):
    """What the suite expects of a fixture, from the fixture itself.

    Replaces inference from the FILENAME. A file with "negative" in its name
    was expected to fail; rename it and the expectation moved with the name,
    silently. A positive fixture renamed for tidiness became a negative one
    that passed by failing.

    Declared on the fixture's own AdoptionProfile, which is already its
    statement about itself. Returns "positive", "negative", or None when the
    fixture declares nothing — None is reported, not guessed, because guessing
    is what this replaces.
    """
    from rdflib import Graph, Namespace, RDF
    B = Namespace("http://example.org/backlog#")
    g = Graph()
    try:
        g.parse(fixture_path, format="turtle")
    except Exception:
        return None
    # v1.6.0: read from ANY subject, not only an AdoptionProfile. 23 of the 51
    # shipped fixtures are minimal test-drive graphs with no profile at all, so
    # a profile-only reader left them undeclared and the gate fell back to the
    # filename rule this property was introduced to replace.
    for _s, pol in g.subject_objects(B.hasExpectedPolarity):
        return str(pol).split("#")[-1].replace("Polarity_", "").lower()
    return None


if __name__ == "__main__":
    main()
