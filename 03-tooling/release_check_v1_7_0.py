#!/usr/bin/env python3
"""release_check_v1_7_0.py - the gate every IPage release passes before it is committed and pushed.

  python3 03-tooling/release_check_v1_7_0.py                   run every check; exit 0 only if all pass
  python3 03-tooling/release_check_v1_7_0.py --write-manifest  rewrite MANIFEST_SHA256.txt, then run every check

Checks, in order:
  1. one live version: each file name stem in 01-ontologies, 02-shacl-safeguards, 03-tooling, 05-lineage and 06-page-measure has one version
     (a changed file gets a new versioned name and the old one leaves; OE BP-D7);
  2. the ontology conforms to its shapes (pyshacl, T-Box as the ontology graph);
  3. the measurement scripts pass their self-tests (05-lineage and 06-page-measure alike);
  4. the register conforms to the backlog framework's shapes, and every lineage of it with a stage output holds clean under them;
  5. every recorded verification in the register is checked by the framework's evidence bridge, and every closed stage still holds what it
     closed on: live lineages by the framework's pipeline verifier, archived lineages by its archived digest check and IPage's ratchet baseline;
  6. VERSION.txt names a version that has its changelog;
  7. MANIFEST_SHA256.txt lists every tracked file with its SHA-256, and every hash matches;
  8. (1.5.0, story D7) the framework's order check reads every live lineage of the register in order, and refuses the planted probe
     05-lineage/probes/probe_D7_v*.ttl (a Delivery lineage whose Backlog stage output precedes its Objective stage output);
  9. (1.5.0, story D10) the framework's release item check passes on the span from the previous release tag (IPage-vX.Y.Z, the newest
     tag that is an ancestor of HEAD and not the version being released) to HEAD, and refuses a planted span built in a scratch
     repository at each run: a governed file changed, no item moved, VERSION.txt naming the planted version, and its changelog whose
     unplanned-work line is "None"; the step passes only on the check's refusal of a bare declaration (framework rule G194).
     The governed folders are IPage's work folders and the top folder of every path a live lineage governs by its own record
     (backlog:governsWorkPath), so the handover inbox Lineage 4 governs is counted.
 10. (1.6.0, stories D8 and D9) the register holds under IPage's own shapes (its lineage rules read it), and eight planted probes in
     05-lineage/probes are refused, each by the rule named for it and in that rule's own words. By IPage's rules: probe_D8_order (a later
     Delivery lineage of a governed queue runs while an earlier one waits; IPQ_ORDER), probe_D9_owner (a forecast discussed, but not with
     the Owner; IPP_FORECAST_OWNER), probe_D9_solebox (a lineage's only box opened with no base plan; IPP_BASEPLAN), probe_D9_nopackage (a
     box opened that no package on a roadmap targets; IPP_PACKAGE). By the framework's rules: probe_D8_two (two Delivery lineages run at
     once with nothing connecting them; RS_ConcurrentLineages), probe_D9_packages (a box plans an item no package targeting it delivers;
     RNP_SPRINT_NOPKG), probe_D9_forecast (a forecast with no record of its discussion; FD_UNDISCUSSED), probe_D9_baseplan (a box with no
     base plan in a lineage with more than one box; BP_NOBASEPLAN). A missing probe fails the step.
 11. (1.7.0, the framework take-up story) the framework's validator, from the newest vendored copy, does not refuse the planted probe
     probe_D10_governedpair (a governance lineage in progress governing a production lineage at Scoped, nothing else connecting them)
     with the concurrency rule's words: a governing pair counts as connected (the framework's G104 following G227).
 12. (1.7.0, stories D16 and D17) planted probes refused in the rule's own words. By the framework's validator: probe_D16_noevidence (a
     Done story with no evidence), probe_D16_unattested (a Done story whose criterion no verified evidence attests), probe_D16_nodod (a story
     no Definition of Done governs), probe_D17_uncleaned (a review that closes its box with a member neither Done nor carried). By the
     framework's evidence bridge: probe_D16_changedfile (an evidence record whose file has another hash) is left unverified for a hash
     mismatch, which check 5 counts as a failure for any record except the changed or outside paths of an earlier release-check run
     (check 5's facts of kind "changes" and "outside" that are no item's evidence; a validator fact of an earlier run that fails still fails). The bridge compares a
     recorded hash with the file the evidence names only for ArtifactEvidence (a ReleaseEvidence hash is matched against any file of the
     workspace, bound to no path). By IPage's shapes: probe_D16_unhashed (a Done item whose evidence records no hash, so a later
     change to its file could not be found; IPD_EVIDENCE), probe_D16_testhashed (a Done item whose only hash sits on TestEvidence, which
     the bridge never compares; IPD_EVIDENCE), probe_D17_noreview (a closed box no review names; IPR_NOREVIEW), and probe_D17_carry,
     probe_D17_carry_noscore, probe_D17_carry_noplan, probe_D17_carry_intodone and probe_D17_carry_intoearlier (work carried over and not
     re-ranked, or not re-planned after the review into a later box, defined below;
     IPR_CARRY); and probe_D17_carry_ok, carried-over work re-ranked and re-planned into a later box, which IPR_CARRY must accept. A
     missing probe fails the step. After the box's third review: IPD_EVIDENCE also refuses probe_D16_unrelatedhash (the hash on an
     unrelated file) and probe_D16_attestingonly (the evidence attesting the criterion, linked only through it, names a file with no hashed
     ArtifactEvidence), and accepts probe_D16_hashed_ok; a later box is of the same lineage, Proposed, Ready or In Progress, and either
     started after the reviewed box or not started (Proposed or Ready, no start, no planning held at or before the reviewed box's start), so
     IPR_CARRY also refuses probe_D17_carry_nostartopen, probe_D17_carry_otherlineage, probe_D17_carry_intocancelled and
     probe_D17_carry_plannedbefore, and accepts probe_D17_carry_ok_started; and for evidence typed with two kinds, check 5 keeps the
     unverified line (probe_D16_dualkind, run through check 5's bridge reader). After the fourth review: of a record's bridge lines the worst
     counts (a hash mismatch or missing file before a report line, a report line before a verified one), so probe_D16_testartifact (one
     record typed TestEvidence and ArtifactEvidence, its hash wrong) is counted as a failure; check 5's history and deletion exemptions are
     only for facts generated by a recorded ControlRun that no item names as evidence and no criterion is attested by, nor any record
     sharing such evidence's local name, so probe_D16_borrowrun (an item's evidence claiming an earlier run) and probe_D16_borrowname (an
     item's evidence sharing an earlier fact's local name) are counted as failures, while probe_D16_history_ok (a fact of an earlier run,
     no item's evidence) still counts as history. Each of these probes is run through check 5's own reader. After the fifth review: the
     "replaced by a newer version" exemption is given to an item's evidence only when the named file is in git history, with the recorded
     hash when one is recorded (probe_D16_replaced, a record naming a versioned file that never existed, counted as a failure); and IPage's rule IPW_FORM pins every property the rules read (a box's start, state and
     lineage, a review's box, time and closed box, a planning event's item, box and time, a score's time, an evidence record's path, hash,
     test spec and review record: at most one each, times as xsd:dateTime, a review closing only the box it is for and held after that box
     started), refusing probe_D16_twopaths, probe_D17_closesother, probe_D17_twostart, probe_D17_heldbefore and probe_D17_stringtime.
     After the sixth review: IPW_FORM finds its records by every property the framework reads on them (a node closing a box or flagging
     carry-over is a typed review; a score is any object of hasPriorityScore or subject of scoredAt, whatever its subclass; any node with a
     time held), and a box records exactly one state; it refuses probe_D17_untypedreview, probe_D17_wsjfscore, probe_D17_untypedscore and
     probe_D17_nostatebox. IPR_CARRY reads every node that flags carry-over, and its later box must be typed a box.
     After the seventh review: IPW_FORM also requires every node using a backlog-framework property to be typed with the property's declared
     domain or a subclass (shapes generated from the framework's vocabulary, 755 properties; the 15 the register itself uses outside their
     domain are left out and reported to the framework; of the vocabulary's 841 properties, 86 are not covered this way: 58 with a union domain
     or none, such as hasState and hasPriorityScore, which the shapes above target by property where the rules read them, 15 the register
     uses outside their domain, and the rest with a domain outside the framework's namespace), so an untyped node cannot
     out-scope a member or dissolve a box; it refuses probe_D17_untypedoutscope and probe_D17_untypeddissolve. After the eighth review: a
     closed box of a governed Delivery lineage needs a review that records it closes the box (IPR_NOREVIEW; probe_D17_noclose), an evidence
     record must be named by an IRI (IPW_FORM; probe_D16_blankevidence), and check 5's history exemption reads only the release check's own
     recorders (activities ending in _Changes, _Validate or _Outside). And a story still planned into a box when the review closing it is
     held, neither Done nor Cancelled, must be flagged by the closing review for carry-over: it may not be moved to another box by membership alone
     (as at the eighth review; the tenth review added the Owner's out-scoping and dropped the Cancelled exemption)
     (IPR_MOVED; probe_D17_silentmove refused, probe_D17_replannedbefore_ok, re-planned by a planning event before the review, accepted).
     After the ninth review: a review closing a governed box leaves no member of any type that is not Done, not flagged for carry-over and
     not out-scoped by a typed partial-scope declaration (IPR_LEFT; probe_D17_substory, a member of a locally declared subclass of Story set
     Cancelled, and probe_D17_leftdefect, a defect set Cancelled, refused; probe_D17_left_ok accepted), and the register may not declare a
     subclass, subproperty or equivalent of a framework term (IPW_FORM; probe_D17_substory). After the tenth review: the register writes
     each framework link in the direction the framework's rules read, never the inverse hasMember, partOf or blocks (IPW_FORM;
     probe_D17_hasmember); work planned into a closing box may leave it only Done, flagged for carry-over, or out-scoped by the Owner, so
     work cancelled away is refused (IPR_MOVED; probe_D17_cancelledaway); and an out-scoping counts only when the Owner decided it
     (IPR_LEFT and IPR_MOVED; probe_D17_outscope_notowner).
     After the eleventh review: the register states facts only: beside labels, comments and see-also, only its one ontology header, a node
     typed owl:Ontology and nothing else, the only such node (after the thirteenth review; probe_D17_secondheader), carries
     its version and an import, and it imports only the framework's vocabulary (IPW_FORM, as completed after the twelfth review;
     probe_D17_localinverse, a local inverse of memberOfContainer, probe_D17_sameas, a second name for a box, probe_D17_importaxiom, an
     import of another file, and probe_D17_headeronnode, header properties on a record, refused); and anything with a state records
     exactly one (IPW_FORM). After the fourteenth review: check 5 counts as a failure any evidence record or fact whose local name is
     empty, not a plain token, or shared, and gives no exemption under such a name (probe_D16_emptyname); a box a review closes records
     Done, or Cancelled by a dissolution (IPW_FORM; probe_D17_closedopen); IPR_CARRY reads the item's latest planning event, into a box no
     review closes (probe_D17_planback); and IPR_MOVED exempts only a re-plan before the review into a box of the same lineage, open and
     closed by no review (probe_D17_moveother). IPR_MOVED requires the closing review's flag for carry-over, not membership.
     After the fifteenth review: every time the rules compare (a box's start, a time held, planned or scored) carries a time zone
     (IPW_FORM; probe_D17_naivetime); a tie between planning events counts against the carried work (probe_D17_tie); and a later box is
     judged as it was when the work was planned into it (no review had closed it then; not dissolved), so a correct history in which
     that box later finishes, or carries the work on, is accepted (probe_D17_completed_ok, probe_D17_movechain_ok).
     After the sixteenth review: a member counts as Done at a review only when its finish (finishedAt, or its move into Done) is at or before
     the review, so work finished later was left unfinished (IPR_LEFT, IPR_MOVED; probe_D17_donelater), and IPW_FORM pins those times; a
     later box that had already ended at the re-plan does not count (probe_D17_intoended); and a tie between plans into the same box no
     longer counts against the work.
The backlog framework is read from BRSF_ROOT or, without it, from the vendored copy (packages/backlog-roadmap-framework-v*, the newest; from
1.4.0 a sibling clone is not read); the Ontologies monorepo from ONTOLOGIES_ROOT or a sibling clone named ontologies or Ontologies.
v1.1.0 (2026-11-08): a lineage set down in the archive (05-lineage/archive) is still audited: the checks of Lineage 3 (holds clean, evidence,
digests) read the live register together with the newest archive file, because what they check moved there (lineage discipline step 6:
checks of live records must read the archive too). The register as a whole is still validated alone.
v1.2.0 (2026-11-08): every lineage of the register with a recorded stage output is audited, not only Lineage 3: each holds clean under the
current shapes and each closed stage still holds what it closed on (Lineage 4, the Governance lineage, closes its stages from 1.8.0 on).
v1.3.0 (2026-11-08): the evidence and digest audits are found by their name pattern (the newest version), not by a fixed file name.
v1.4.0 (2026-12-01, Lineage 4 box 8, defect R2): the framework decides, not IPage's own scripts. The framework is read from the vendored copy
(packages/backlog-roadmap-framework-v*, the newest), BRSF_ROOT overriding. Evidence: backlog_evidence_bridge on the live register. A verification
report with no command (the box tool's report, proven by the box's independent review) is accepted and printed as such. Of the facts this
script records (--record-facts): every fact the bridge verifies counts as verified, whatever run recorded it. Of the rest: a validator fact
fails (its saved output is missing or changed); a changed path of an earlier run that the bridge cannot find, or whose recorded hash no longer
matches, counts as history, the latest run deciding; a changed path of the latest run that the bridge cannot find counts as a recorded deletion.
(1.5.0) Evidence of a box whose file was a versioned file now replaced by a newer version of the same name in the same folder (OE BP-D7:
the old version leaves the tree, git keeps it) counts as replaced, not as missing. Any other missing spec or artifact, or hash that does not match, fails. Stage digests: backlog_pipeline_verify --lineage on the live register and the archive for
each live lineage with stage outputs; backlog_archived_digest_check on the archive for archived lineages, with the ratchet baseline
05-lineage/archived_digest_baseline_v*.txt (an archived lineage stays under the rules of its own day). IPage's evidence_audit and digest_audit
decide nothing.
v1.7.0 (2026-12-02, Lineage 4 box 4): check 11, the governed pair, and the take-up of the framework's release 5.5.52; check 12, the
close on re-verifiable evidence (D16) and the review with carry-over (D17), the framework's rules first and IPage's shapes 1.5.0 for the rest.
v1.6.0 (2026-12-02, Lineage 4 box 3, stories D8 and D9): check 10. The framework refuses two unconnected active lineages, an item planned
outside a package that targets its box, a forecast with no discussion record, and a box with no base plan once a lineage has two; IPage adds,
in its own shapes (1.4.0), the queue order, the Owner as the forecast's discusser, a base plan for a lineage's only box, and a package on a
roadmap for every opened box. Every rule is proven by its probe.
v1.5.0 (2026-12-01, Lineage 4 box 2, stories D7 and D10): checks 8 and 9, the framework's order check and release item check, each with its
planted fault run at every release; and the evidence of a replaced versioned file, marked (1.5.0) in the 1.4.0 paragraph.
--record-facts (1.4.0, box 8, defect R1): before the checks, the facts four objectives of Lineage 4 count are appended to the register as
the framework's own records, one backlog:ControlRun per control (its planned backlog:ControlActivity, when it ran, its result in words) and one
backlog:ArtifactEvidence per fact generated by that run (prov:wasGeneratedBy): its path, and a SHA-256 only on a validator fact, of the saved
output; a changed path is a fact of a change, not a delivered file, and carries none. The run names the objectives
it serves (dcterms:subject). This script only lists facts; the objectives' stored SPARQL queries count them, and the framework's runner reads them.
  validate (Conf): one evidence per violation of the framework's validator on the register and per live lineage not holding clean, each pointing at
  the output saved in 05-lineage/release_facts/ (saved only when there are findings); changes (Contained, Product): one evidence per path changed since Lineage 4 opened (dcb3e70);
  outside (Outside): one evidence per Ontologies monorepo path changed since 2026-11-08T13:05Z by a commit IPage's session authored (its subject
  opens as IPage's hand-over, reply or withdrawal commits do), the commit kept on the fact.
"""
import os, re, sys, glob, hashlib, subprocess

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
vk = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)", os.path.basename(p))[-1]]
results = []


def check(name, ok, note=""):
    results.append(ok); print(("PASS " if ok else "FAIL ") + name + (f" -- {note}" if note else ""))


def brsf():
    if os.environ.get("BRSF_ROOT") and glob.glob(os.path.join(os.environ["BRSF_ROOT"], "03-tooling", "backlog_validate_v*.py")): return os.environ["BRSF_ROOT"]
    vend = sorted(glob.glob(os.path.join(ROOT, "packages", "backlog-roadmap-framework-v*")), key=lambda p: [int(x) for x in re.findall(r"\d+", os.path.basename(p))])
    for d in reversed(vend):
        if glob.glob(os.path.join(d, "03-tooling", "backlog_validate_v*.py")): return d
    return ""


def tool(fw, stem):
    return sorted(glob.glob(os.path.join(fw, "03-tooling", stem + "_v*.py")), key=vk)[-1]


def tracked():
    out = subprocess.run(["git", "-C", ROOT, "ls-files", "--cached", "--others", "--exclude-standard"], capture_output=True, text=True).stdout.split()
    return sorted(f for f in out if f != "MANIFEST_SHA256.txt" and "__pycache__" not in f and os.path.isfile(os.path.join(ROOT, f)))


def sha(f): return hashlib.sha256(open(os.path.join(ROOT, f), "rb").read()).hexdigest()


OPEN_BASE, OPEN_AT = "dcb3e70", "2026-11-08T13:05:00Z"
ACT = {"validate": "Ctl4_8_Validate", "changes": "Ctl4_8_Changes", "outside": "Ctl4_8_Outside"}
SUBJ = {"validate": ["Obj4v2_Conf"], "changes": ["Obj4v2_Contained", "Obj4v2_Product"], "outside": ["Obj4v2_Outside"]}


def _mono():
    for d in (os.environ.get("ONTOLOGIES_ROOT", ""), os.path.join(ROOT, "..", "ontologies"), os.path.join(ROOT, "..", "Ontologies")):
        if d and os.path.isdir(os.path.join(d, "backlog-roadmap-framework", "07-handover-inbox")): return d
    return ""


def record_facts():
    import datetime, json
    reg = sorted(glob.glob(os.path.join(ROOT, "05-lineage", "interactive_page_lineage_abox_v*.ttl")), key=vk)[-1]
    fw = brsf(); now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0); stamp = now.strftime("%Y%m%dT%H%M%SZ")
    facts = {}
    v = tool(fw, "backlog_validate")
    out = subprocess.run([sys.executable, v, reg], capture_output=True, text=True).stdout
    viol = [l.strip() for l in out.splitlines() if l.strip().startswith("[Violation]")]
    import rdflib
    g = rdflib.Graph(); g.parse(reg, format="turtle"); Bv = "http://example.org/backlog#"
    unclean = []
    for L in g.subjects(rdflib.RDF.type, rdflib.URIRef(Bv + "Lineage")):
        if g.value(L, rdflib.URIRef(Bv + "hasLineageStatus")) == rdflib.URIRef(Bv + "LS_Archived"): continue
        ln = str(L).split("#")[-1]
        o = subprocess.run([sys.executable, v, "--validate-lineage", ln, reg], capture_output=True, text=True).stdout
        if "holds clean" not in o: unclean.append(ln)
    os.makedirs(os.path.join(ROOT, "05-lineage", "release_facts"), exist_ok=True)
    vf = "05-lineage/release_facts/validate_%s.txt" % stamp
    if viol or unclean:   # the output is saved only when facts name it, so every saved output is one a fact protects
        open(os.path.join(ROOT, vf), "w").write(out + "\nlineages not holding clean: " + ", ".join(unclean) + "\n")
    facts["validate"] = ([(vf, l[:200]) for l in viol] + [(vf, "lineage not holding clean: " + ln) for ln in unclean],
                         "%d violation(s) of the framework's shapes; %d live lineage(s) not holding clean" % (len(viol), len(unclean)))
    ch = subprocess.run(["git", "-C", ROOT, "diff", "--name-only", OPEN_BASE], capture_output=True, text=True).stdout.split()
    un = subprocess.run(["git", "-C", ROOT, "ls-files", "--others", "--exclude-standard"], capture_output=True, text=True).stdout.split()
    paths = sorted(set(ch) | set(un))
    facts["changes"] = ([(p, None) for p in paths], "%d path(s) changed since Lineage 4 opened (%s)" % (len(paths), OPEN_BASE))
    mono = _mono()
    if mono:
        # an IPage commit is one IPage's session authored: its subject opens as IPage's own hand-over and reply commits do; a commit of
        # another session that only names IPage (a disposition, an answer, a log row) is not one. The subject is kept on each fact.
        log = subprocess.run(["git", "-C", mono, "log", "--since=" + OPEN_AT, "--format=@@%h %s", "--name-only"], capture_output=True, text=True).stdout
        own = re.compile(r"^(IPage handover|Handovers? from IPage|Reply from IPage|Withdraw .*IPage handover)")
        mp = {}; cur = None
        for ln in log.splitlines():
            if ln.startswith("@@"): cur = ln[2:] if own.match(ln[2:].split(" ", 1)[1] if " " in ln[2:] else "") else None
            elif ln.strip() and cur: mp.setdefault(ln.strip(), cur)
        facts["outside"] = ([("monorepo:" + p, "changed by " + c) for p, c in sorted(mp.items())], "%d monorepo path(s) changed by IPage's own commits since %s" % (len(mp), OPEN_AT))
    else:
        print("no Ontologies monorepo clone (set ONTOLOGIES_ROOT): the outside facts are not recorded"); 
    t = ["", "# ---- facts recorded by release_check --record-facts at %s ----" % now.isoformat().replace("+00:00", "Z")]
    esc = lambda x: x.replace("\\", "\\\\").replace('"', '\\"')
    for k, (items, result) in facts.items():
        run = "Run4_%s_%s" % (k, stamp)
        t.append('pcl:%s a backlog:ControlRun ; backlog:runOfActivity pcl:%s ; backlog:ranAt "%s"^^xsd:dateTime ; backlog:hasRunResult "%s"^^xsd:string ; %s .'
                 % (run, ACT[k], now.isoformat().replace("+00:00", "Z"), esc(result), " ; ".join("dcterms:subject pcl:" + s_ for s_ in SUBJ[k])))
        for i, (path, note) in enumerate(items):
            fp = os.path.join(ROOT, path) if not path.startswith("monorepo:") else os.path.join(mono, path[len("monorepo:"):])
            h = sha_abs(fp) if k == "validate" and os.path.isfile(fp) else None   # a changed path is a fact of a change, not a delivered file: its content moves on
            rp = path[len("monorepo:"):] if path.startswith("monorepo:") else path
            t.append('pcl:%s_e%d a backlog:ArtifactEvidence ; prov:wasGeneratedBy pcl:%s ; backlog:hasArtifactPath "%s"^^xsd:string%s%s .'
                     % (run, i + 1, run, esc(rp), (' ; backlog:hasArtifactSHA256 "%s"^^xsd:string' % h) if h else "", (' ; rdfs:label "%s"^^xsd:string' % esc(note)) if note else ""))
    open(reg, "a").write("\n".join(t) + "\n")
    print("recorded: " + "; ".join(r for _, r in facts.values()))


def sha_abs(fp): return hashlib.sha256(open(fp, "rb").read()).hexdigest()


def main(write):
    if "--record-facts" in sys.argv: record_facts()
    if write:
        open(os.path.join(ROOT, "MANIFEST_SHA256.txt"), "w").write("".join(f"{sha(f)}  {f}\n" for f in tracked()))
    # 1
    stems = {}
    for d in ("01-ontologies", "02-shacl-safeguards", "03-tooling", "05-lineage", "06-page-measure"):
        for f in glob.glob(os.path.join(ROOT, d, "*_v*_*_*.*")):
            stems.setdefault((d, re.sub(r"_v\d+_\d+_\d+\.\w+$", "", os.path.basename(f))), []).append(os.path.basename(f))
    dup = {k: v for k, v in stems.items() if len(v) > 1}
    check("one live version of every versioned file", not dup, "; ".join(f"{k[0]}: {', '.join(sorted(v))}" for k, v in dup.items()))
    # 2
    newest = lambda pat: sorted(glob.glob(os.path.join(ROOT, pat)), key=vk)[-1]
    tb, ab, sh = newest("01-ontologies/interactive_page_ontology_tbox_v*.ttl"), newest("01-ontologies/interactive_page_ontology_abox_v*.ttl"), newest("02-shacl-safeguards/interactive_page_ontology_shacl_v*.ttl")
    r = subprocess.run([sys.executable, "-m", "pyshacl", "-s", sh, "-e", tb, ab], capture_output=True, text=True)
    check("the ontology conforms to its shapes", "Conforms: True" in r.stdout)
    # 3
    for d in ("05-lineage", "06-page-measure"):
        for s in sorted(glob.glob(os.path.join(ROOT, d, "measure_*_v*.py"))):
            r = subprocess.run([sys.executable, s, "--selftest"], capture_output=True, text=True)
            check("self-test of " + os.path.basename(s), r.returncode == 0)
    # 4
    reg = newest("05-lineage/interactive_page_lineage_abox_v*.ttl"); fw = brsf()
    arc = sorted(glob.glob(os.path.join(ROOT, "05-lineage", "archive", "*_archive_v*.ttl")), key=vk)
    lreg = reg
    if arc:   # the lineage's records live partly in the archive: audit them together
        import tempfile, rdflib
        gl = rdflib.Graph(); gl.parse(reg, format="turtle"); ga = rdflib.Graph(); ga.parse(arc[-1], format="turtle")
        LS = rdflib.URIRef("http://example.org/backlog#hasLineageStatus")
        for s_ in set(gl.subjects(LS, None)): ga.remove((s_, LS, None))   # a lineage's status is a pointer: the live register's value is the current one
        gm = rdflib.Graph()
        for t in gl: gm.add(t)
        for t in ga: gm.add(t)
        lreg = os.path.join(tempfile.mkdtemp(), "interactive_page_lineage_abox_v0_0_0.ttl"); gm.serialize(destination=lreg, format="turtle")
    import rdflib as _r
    _g = _r.Graph(); _g.parse(lreg, format="turtle"); _B = "http://example.org/backlog#"
    lineages = sorted({str(_g.value(o, _r.URIRef(_B + "belongsToLineage"))).split("#")[-1] for o in _g.subjects(_r.RDF.type, _r.URIRef(_B + "StageOutput")) if _g.value(o, _r.URIRef(_B + "belongsToLineage")) is not None})
    if not fw: check("the register conforms (backlog framework found)", False, "no vendored framework and no BRSF_ROOT")
    else:
        v = sorted(glob.glob(os.path.join(fw, "03-tooling", "backlog_validate_v*.py")), key=vk)[-1]
        o = subprocess.run([sys.executable, v, reg], capture_output=True, text=True).stdout
        m = re.search(r"results\s*:\s*(\d+) Violation", o); check("the register conforms to the framework's shapes", bool(m) and m.group(1) == "0", m.group(0) if m else "no result line")
        for ln in lineages:
            o = subprocess.run([sys.executable, v, "--validate-lineage", ln, lreg], capture_output=True, text=True).stdout
            check(f"{ln} holds clean under the current shapes", "holds clean" in o)
    # 5
    if fw:
        def bridge(ws, src=None):
            out = os.path.join(__import__("tempfile").mkdtemp(), "bridge.ttl")
            r = subprocess.run([sys.executable, tool(fw, "backlog_evidence_bridge"), src or reg, "--workspace", ws, "-o", out], capture_output=True, text=True)
            rows = {}
            # One line per evidence and kind. For evidence of two kinds the worst line wins: a hash mismatch or a missing file outranks a
            # report line, and a report line outranks a verified one (third review O4; fourth review K1).
            rank = lambda l: 1 if l.startswith("VERIFIED") else (2 if "no --test-command given" in l else 3)
            for l in r.stdout.splitlines():
                if l.startswith(("VERIFIED", "UNVERIF")):
                    k = l.split()[1]
                    if k not in rows or rank(l) > rank(rows[k]): rows[k] = l
            return rows
        # A fact the release check recorded (prov:wasGeneratedBy a ControlRun) is checked where it lives: a monorepo path in the monorepo
        # clone. Every fact the bridge verifies counts as verified, whatever run recorded it. Of the rest: a validator fact fails (its saved
        # output is missing or changed); a changed path of an earlier run that the bridge cannot find, or whose recorded hash no longer matches,
        # counts as history, the latest run deciding; a changed path of the latest run that the bridge cannot find counts as a recorded deletion.
        PV, Bv = "http://www.w3.org/ns/prov#", "http://example.org/backlog#"
        def classify(G, rows, mrows_of):
            # The history and deletion exemptions belong to facts the release check recorded, never to an item's evidence: a record that an
            # item names (hasEvidence) or that attests a criterion gets no exemption, and neither does any record sharing its local name,
            # since bridge lines are keyed by local name (fourth review, K2). A fact's run must be a recorded ControlRun.
            item_ev = {str(e).split("#")[-1] for e in G.objects(None, _r.URIRef(Bv + "hasEvidence"))} | \
                      {str(e).split("#")[-1] for e in G.subjects(_r.URIRef(Bv + "attestsCriterion"), None)}
            fact, latest, fact_act = {}, {}, {}
            runs = set(G.subjects(_r.RDF.type, _r.URIRef(Bv + "ControlRun")))
            for run in runs:
                act = str(G.value(run, _r.URIRef(Bv + "runOfActivity")) or ""); t = str(G.value(run, _r.URIRef(Bv + "ranAt")) or "")
                if act not in latest or t > latest[act][0]: latest[act] = (t, run)
            for e, run in G.subject_objects(_r.URIRef(PV + "wasGeneratedBy")):
                name = str(e).split("#")[-1]
                act = str(G.value(run, _r.URIRef(Bv + "runOfActivity")) or "")
                if run not in runs or name in item_ev or not act.endswith(("_Changes", "_Validate", "_Outside")): continue   # only the release check's own recorders (eighth review, W3)
                fact[name] = ("outside" if act.endswith("_Outside") else "other", G.value(e, _r.URIRef(Bv + "hasArtifactSHA256")) is not None,
                              latest.get(act, (None, None))[1] == run)
                fact_act[name] = "changes" if act.endswith("_Changes") else ("validate" if act.endswith("_Validate") else "outside")
            # Names (fourteenth review, E1): the bridge prints each record by its local name, and these lines are matched by that name. A record
            # whose local name is empty or not a plain token, or a local name two records share, cannot be matched safely: each such record is a
            # failure, and no line under such a name gets an exemption.
            ev_nodes = set(G.objects(None, _r.URIRef(Bv + "hasEvidence"))) | set(G.subjects(_r.URIRef(Bv + "attestsCriterion"), None)) | \
                       set(G.subjects(_r.URIRef(Bv + "hasArtifactPath"), None)) | set(G.subjects(_r.URIRef(Bv + "hasTestSpec"), None)) | \
                       set(G.subjects(_r.URIRef(Bv + "hasReviewRecordRef"), None)) | set(G.subjects(_r.URIRef(PV + "wasGeneratedBy"), None))
            by_name = {}
            for e in ev_nodes: by_name.setdefault(re.split(r"[#/]", str(e))[-1], set()).add(e)
            unsafe = {n for n, es in by_name.items() if len(es) > 1 or not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_-]*", n)}
            bad_names = ["UNVERIF. %s: evidence named by an empty, unplain or shared local name (%d record(s)); the bridge's lines cannot be matched to it" % (n or "<empty>", len(by_name[n])) for n in sorted(unsafe)]
            ev_hash = {}
            for e in set(G.objects(None, _r.URIRef(Bv + "hasEvidence"))) | set(G.subjects(_r.URIRef(Bv + "attestsCriterion"), None)):
                h = G.value(e, _r.URIRef(Bv + "hasArtifactSHA256"))
                if h is not None: ev_hash[str(e).split("#")[-1]] = str(h)
            mrows = mrows_of(fact)
            out = {"bad": list(bad_names), "reports": 0, "deletions": 0, "verified": 0, "history": 0, "superseded": 0}
            for name, l in rows.items():
                if name in unsafe or name not in by_name:
                    if not l.startswith("VERIFIED"): out["bad"].append(l)
                    else: out["verified"] += 1
                    continue
                kind, hashed, current = fact.get(name, (None, None, None))
                if kind == "outside":
                    l = mrows.get(name, l)
                if l.startswith("VERIFIED"): out["verified"] += 1
                elif "no --test-command given" in l: out["reports"] += 1
                elif fact_act.get(name) in ("changes", "outside") and not current: out["history"] += 1   # a changed path of an earlier run: what it named has moved on; the latest run decides
                elif kind is not None and not hashed and "not found" in l: out["deletions"] += 1   # a changed path of the latest run, absent now
                elif kind is None and "not found" in l and superseded(l) and (name not in item_ev or in_history(l, ev_hash.get(name))): out["superseded"] += 1
                    # OE BP-D7: a versioned file replaced by its newer version. For an item's evidence, only when the named file is in git
                    # history, with the recorded hash when one is recorded: a file that never existed is not replaced (fifth review, P2).
                else: out["bad"].append(l)
            return out
        def in_history(line, sha=None):
            m = re.search(r"not found at (\S+?)(?:;|$)", line)
            if not m: return False
            rel = os.path.relpath(m.group(1), ROOT)
            if rel.startswith(".."): return False
            revs = subprocess.run(["git", "-C", ROOT, "log", "--all", "--format=%H", "--", rel], capture_output=True, text=True).stdout.split()
            if not revs: return False
            if sha is None: return True
            for h in revs:
                blob = subprocess.run(["git", "-C", ROOT, "show", "%s:%s" % (h, rel)], capture_output=True).stdout
                if blob and __import__("hashlib").sha256(blob).hexdigest() == sha: return True
            return False
        def superseded(line):
            m = re.search(r"not found at (\S+?)(?:;|$)", line)
            if not m: return False
            path = m.group(1); d, b = os.path.dirname(path), os.path.basename(path)
            mm = re.match(r"(.+)_v(\d+)_(\d+)_(\d+)(\.[\w.]+)$", b)
            if not mm: return False
            mine = [int(mm.group(i)) for i in (2, 3, 4)]
            for f in glob.glob(os.path.join(d, mm.group(1) + "_v*" + mm.group(5))):
                m2 = re.match(re.escape(mm.group(1)) + r"_v(\d+)_(\d+)_(\d+)" + re.escape(mm.group(5)) + "$", os.path.basename(f))
                if m2 and [int(x) for x in m2.groups()] > mine: return True
            return False
        rows = bridge(ROOT); mono = _mono()
        c5 = classify(_g, rows, lambda fact: bridge(mono) if mono and any(v[0] == "outside" for v in fact.values()) else {})
        bad, reports, deletions, verified, history, superseded_n = c5["bad"], c5["reports"], c5["deletions"], c5["verified"], c5["history"], c5["superseded"]
        check("every recorded verification is checked by the framework's evidence bridge", bool(rows) and not bad,
              "; ".join(" ".join(l.split()[:2]) + ": " + l.split(None, 2)[-1][:80] for l in bad[:3]) if bad else
              f"{verified} verified, {reports} report(s) whose proof is the box's independent review, {deletions} recorded deletion(s), {history} fact(s) of earlier runs moved on since, {superseded_n} evidence file(s) replaced by a newer version")
        arcs = [a for a in arc[-1:]]
        for ln in lineages:
            if any(_g.value(L, _r.URIRef(_B + "hasLineageStatus")) == _r.URIRef(_B + "LS_Archived") for L in _g.subjects(_r.RDF.type, _r.URIRef(_B + "Lineage")) if str(L).endswith("#" + ln)):
                continue
            r = subprocess.run([sys.executable, tool(fw, "backlog_pipeline_verify"), reg] + arcs + ["--lineage", ln], capture_output=True, text=True)
            failing = [l.split()[0] for l in r.stdout.splitlines() if "DOES NOT REPRODUCE" in l]
            check(f"every closed stage of {ln} still holds what it closed on (framework's pipeline verifier)", r.returncode == 0,
                  ("not reproducing: " + ", ".join(failing)) if failing else (r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr.strip()[-200:]))
        if arc:
            bl = sorted(glob.glob(os.path.join(ROOT, "05-lineage", "archived_digest_baseline_v*.txt")), key=vk)
            r = subprocess.run([sys.executable, tool(fw, "backlog_archived_digest_check"), "--archive", arc[-1]] + (["--baseline", bl[-1]] if bl else []), capture_output=True, text=True)
            verdict = [l for l in r.stdout.splitlines() if l.startswith("VERDICT")]
            check("every archived lineage reproduces or is in the ratchet baseline (framework's archived digest check)", bool(verdict) and verdict[-1].startswith("VERDICT: within the baseline"),
                  verdict[-1] if verdict else r.stderr.strip()[-200:])
    else:
        check("the framework's evidence and digest checks ran", False, "no vendored framework and no BRSF_ROOT")
    # 6
    ver = open(os.path.join(ROOT, "VERSION.txt")).read().strip()
    check("VERSION.txt has its changelog", os.path.isfile(os.path.join(ROOT, "04-documentation", "CHANGELOG_v" + ver.replace(".", "_") + ".md")), ver)
    # 7
    mf = os.path.join(ROOT, "MANIFEST_SHA256.txt")
    if not os.path.isfile(mf): check("the manifest matches", False, "no MANIFEST_SHA256.txt; run with --write-manifest")
    else:
        rows = dict((l.split("  ", 1)[1].strip(), l.split("  ", 1)[0]) for l in open(mf) if l.strip())
        files = tracked(); missing = [f for f in files if f not in rows]; wrong = [f for f, h in rows.items() if not os.path.isfile(os.path.join(ROOT, f)) or sha(f) != h]
        check("the manifest matches", not missing and not wrong, f"unlisted {missing[:3]}, mismatched {wrong[:3]}" if missing or wrong else f"{len(rows)} files")
    # 8 (story D7): the framework's order check on the register, and its planted probe
    if fw:
        oc = tool(fw, "backlog_lineage_order_check")
        r = subprocess.run([sys.executable, oc, reg], capture_output=True, text=True, cwd=ROOT)
        v = [l for l in r.stdout.splitlines() if l.startswith("VERDICT")]
        check("every live lineage reads in order under the framework's order check", r.returncode == 0, v[-1][:160] if v else r.stderr.strip()[-200:])
        probes = sorted(glob.glob(os.path.join(ROOT, "05-lineage", "probes", "probe_D7_v*.ttl")), key=vk)
        wits = sorted(glob.glob(os.path.join(ROOT, "05-lineage", "probes", "probe_D7_witness_v*.json")), key=vk)
        if probes and wits:
            r = subprocess.run([sys.executable, oc, probes[-1], "--witness", wits[-1]], capture_output=True, text=True, cwd=ROOT)
            check("the order check refuses the planted probe of story D7", r.returncode == 2, "exit %d" % r.returncode)
        else:
            check("the order check refuses the planted probe of story D7", False, "no probe in 05-lineage/probes/")
    # 9 (story D10): the framework's release item check on this release's span, and a planted span it must refuse
    if fw:
        ric = tool(fw, "backlog_release_item_check")
        ver = open(os.path.join(ROOT, "VERSION.txt")).read().strip()
        tags = subprocess.run(["git", "-C", ROOT, "tag", "--merged", "HEAD", "--list", "IPage-v*"], capture_output=True, text=True).stdout.split()
        tags = sorted([t for t in tags if t != "IPage-v" + ver and re.match(r"IPage-v\d+\.\d+\.\d+$", t)], key=lambda t: [int(x) for x in t[7:].split(".")])
        gov = ["01-ontologies", "02-shacl-safeguards", "03-tooling", "05-lineage", "06-page-measure", "08-default-format"]
        # the folders the live lineages govern by their own record (backlog:governsWorkPath) join the list (box 2 second review, N2)
        import rdflib
        _g = rdflib.Graph(); _g.parse(reg, format="turtle")
        for (_p,) in _g.query("""PREFIX backlog: <http://example.org/backlog#>
            SELECT ?p WHERE { ?l a backlog:Lineage ; backlog:governsWorkPath ?p .
              FILTER NOT EXISTS { ?l backlog:hasLineageStatus ?st . FILTER (?st IN (backlog:LS_Archived, backlog:LS_Closed)) } }"""):
            top = str(_p).split("/")[0]
            if top and "*" not in top and top not in gov:
                gov.append(top)
        args = ["--register", "05-lineage/interactive_page_lineage_abox_v*.ttl", "--governed", ",".join(gov), "--changelog", "04-documentation/CHANGELOG_v*.md"]
        if tags:
            r = subprocess.run([sys.executable, ric, ROOT, tags[-1]] + args, capture_output=True, text=True, cwd=ROOT)
            v = [l for l in r.stdout.splitlines() if l.startswith("VERDICT")]
            check("the framework's release item check passes from %s" % tags[-1], bool(v) and "PASS" in v[-1], v[-1][:160] if v else r.stderr.strip()[-200:])
        else:
            check("the framework's release item check passes", False, "no earlier IPage-v* release tag in this clone (the tags are local to the session's clone)")
        import tempfile, shutil
        tmp = tempfile.mkdtemp()
        def g(*a): return subprocess.run(["git", "-C", tmp] + list(a), capture_output=True, text=True)
        g("init", "-q"); g("config", "user.email", "probe@ipage"); g("config", "user.name", "probe")
        os.makedirs(os.path.join(tmp, "03-tooling")); os.makedirs(os.path.join(tmp, "05-lineage")); os.makedirs(os.path.join(tmp, "04-documentation"))
        shutil.copy(reg, os.path.join(tmp, "05-lineage", os.path.basename(reg)))
        open(os.path.join(tmp, "03-tooling", "tool_v1_0_0.py"), "w").write("print(1)\n")
        g("add", "-A"); g("commit", "-qm", "base"); g("tag", "IPage-v0.0.1")
        open(os.path.join(tmp, "03-tooling", "tool_v1_0_0.py"), "w").write("print(2)\n")
        open(os.path.join(tmp, "VERSION.txt"), "w").write("0.0.2\n")   # without it the check never reads the changelog (box 2 review, D1)
        open(os.path.join(tmp, "04-documentation", "CHANGELOG_v0_0_2.md"), "w").write("# probe\n\n**Unplanned work:** None.\n")
        g("add", "-A"); g("commit", "-qm", "a governed change with no item moved")
        r = subprocess.run([sys.executable, ric, tmp, "IPage-v0.0.1"] + args, capture_output=True, text=True, cwd=tmp)
        v = [l for l in r.stdout.splitlines() if l.startswith("VERDICT")]
        check("the release item check refuses the planted span of story D10 as a bare declaration", bool(v) and "PASS" not in v[-1] and "bare declaration" in v[-1], v[-1][:160] if v else "no verdict: " + r.stderr.strip()[-160:])
        shutil.rmtree(tmp, ignore_errors=True)
    # 10 (1.6.0, stories D8 and D9): the queue and planning rules, each refusing its planted probe in its own words
    import pyshacl, rdflib
    ish = newest("02-shacl-safeguards/interactive_page_ontology_shacl_v*.ttl")
    def ipage_shapes(path):
        dg = rdflib.Graph(); dg.parse(path, format="turtle")
        sg = rdflib.Graph(); sg.parse(ish, format="turtle")
        ok, _, text = pyshacl.validate(dg, shacl_graph=sg, advanced=True)
        return ok, text
    ok, text = ipage_shapes(reg)
    check("the register holds under IPage's own shapes (its lineage rules)", ok, "" if ok else text.strip()[-200:])
    def probe(name):
        ps = sorted(glob.glob(os.path.join(ROOT, "05-lineage", "probes", "probe_%s_v*.ttl" % name)), key=vk)
        return ps[-1] if ps else None
    for name, code in (("D8_order", "IPQ_ORDER"), ("D9_owner", "IPP_FORECAST_OWNER"), ("D9_solebox", "IPP_BASEPLAN"), ("D9_nopackage", "IPP_PACKAGE")):
        p = probe(name)
        if p is None: check("IPage's rule %s refuses the planted probe %s" % (code, name), False, "probe missing"); continue
        ok, text = ipage_shapes(p)
        check("IPage's rule %s refuses the planted probe %s" % (code, name), (not ok) and (code + ":") in text)
    v = sorted(glob.glob(os.path.join(fw, "03-tooling", "backlog_validate_v*.py")), key=vk)[-1]
    for name, words, rule in (("D8_two", "L1: this lineage and another are both active", "the framework's rule on concurrent lineages"),
                              ("D9_packages", "RNP_SPRINT_NOPKG:", "the framework's rule RNP_SPRINT_NOPKG"),
                              ("D9_forecast", "FD_UNDISCUSSED:", "the framework's rule FD_UNDISCUSSED"),
                              ("D9_baseplan", "BP_NOBASEPLAN:", "the framework's rule BP_NOBASEPLAN")):
        p = probe(name)
        if p is None: check("%s refuses the planted probe %s" % (rule, name), False, "probe missing"); continue
        r = subprocess.run([sys.executable, v, p], capture_output=True, text=True)
        check("%s refuses the planted probe %s" % (rule, name), r.returncode != 0 and words in r.stdout)
    # 11 (1.7.0, the framework take-up story): a governing pair counts as connected
    p = probe("D10_governedpair")
    if p is None: check("the framework's concurrency rule accepts the planted governed pair", False, "probe missing")
    else:
        r = subprocess.run([sys.executable, v, p], capture_output=True, text=True)
        check("the framework's concurrency rule accepts the planted governed pair", "VERDICT" in r.stdout and "L1: this lineage and another are both active" not in r.stdout)
    # 12 (1.7.0, stories D16 and D17): the close on evidence and the review with carry-over, each probe refused in the rule's own words
    for name, words, rule in (("D16_noevidence", "L2: a Done item must carry at least one Evidence artifact", "the framework's rule on Done without evidence"),
                              ("D16_unattested", "L3: an acceptance criterion of this Done item is attested by no bridge-verified evidence", "the framework's rule on an unattested criterion"),
                              ("D16_nodod", "L2: no Definition of Done governs this item", "the framework's rule on a missing Definition of Done"),
                              ("D17_uncleaned", "L1: this review closed its iteration, but", "the framework's rule on a box closed uncleaned")):
        p = probe(name)
        if p is None: check("%s refuses the planted probe %s" % (rule, name), False, "probe missing"); continue
        r = subprocess.run([sys.executable, v, p], capture_output=True, text=True)
        check("%s refuses the planted probe %s" % (rule, name), r.returncode != 0 and words in r.stdout)
    p = probe("D16_changedfile")
    if p is None: check("the framework's evidence bridge leaves the planted changed file unverified", False, "probe missing")
    else:
        out = os.path.join(__import__("tempfile").mkdtemp(), "bridge.ttl")
        r = subprocess.run([sys.executable, tool(fw, "backlog_evidence_bridge"), p, "--workspace", ROOT, "-o", out], capture_output=True, text=True)
        check("the framework's evidence bridge leaves the planted changed file unverified", any(l.startswith("UNVERIF") and "hash mismatch" in l for l in r.stdout.splitlines()))
    for name, code in (("D16_unhashed", "IPD_EVIDENCE"), ("D16_testhashed", "IPD_EVIDENCE"), ("D16_unrelatedhash", "IPD_EVIDENCE"), ("D16_attestingonly", "IPD_EVIDENCE"),
                       ("D17_noreview", "IPR_NOREVIEW"), ("D17_carry", "IPR_CARRY"), ("D17_carry_noscore", "IPR_CARRY"), ("D17_carry_noplan", "IPR_CARRY"),
                       ("D17_carry_intodone", "IPR_CARRY"), ("D17_carry_intoearlier", "IPR_CARRY"), ("D17_carry_nostartopen", "IPR_CARRY"),
                       ("D17_carry_otherlineage", "IPR_CARRY"), ("D17_carry_intocancelled", "IPR_CARRY"), ("D17_carry_plannedbefore", "IPR_CARRY"),
                       ("D16_twopaths", "IPW_FORM"), ("D17_closesother", "IPW_FORM"), ("D17_twostart", "IPW_FORM"), ("D17_heldbefore", "IPW_FORM"),
                       ("D17_stringtime", "IPW_FORM"), ("D17_untypedreview", "IPW_FORM"), ("D17_wsjfscore", "IPW_FORM"), ("D17_untypedscore", "IPW_FORM"),
                       ("D17_nostatebox", "IPW_FORM"), ("D17_untypedoutscope", "IPW_FORM"), ("D17_untypeddissolve", "IPW_FORM"),
                       ("D17_noclose", "IPR_NOREVIEW"), ("D16_blankevidence", "IPW_FORM"), ("D17_silentmove", "IPR_MOVED"),
                       ("D17_substory", "IPR_LEFT"), ("D17_substory", "IPW_FORM"), ("D17_leftdefect", "IPR_LEFT"),
                       ("D17_hasmember", "IPW_FORM"), ("D17_cancelledaway", "IPR_MOVED"), ("D17_outscope_notowner", "IPR_LEFT"),
                       ("D17_localinverse", "IPW_FORM"), ("D17_sameas", "IPW_FORM"), ("D17_importaxiom", "IPW_FORM"), ("D17_headeronnode", "IPW_FORM"),
                       ("D17_secondheader", "IPW_FORM"), ("D17_closedopen", "IPW_FORM"), ("D17_planback", "IPR_CARRY"), ("D17_moveother", "IPR_MOVED"),
                       ("D17_naivetime", "IPW_FORM"), ("D17_tie", "IPR_CARRY"), ("D17_donelater", "IPR_LEFT"), ("D17_intoended", "IPR_CARRY")):
        p = probe(name)
        if p is None: check("IPage's rule %s refuses the planted probe %s" % (code, name), False, "probe missing"); continue
        ok, text = ipage_shapes(p)
        check("IPage's rule %s refuses the planted probe %s" % (code, name), (not ok) and (code + ":") in text)
    for name, code in (("D17_carry_ok", "IPR_CARRY"), ("D17_carry_ok_started", "IPR_CARRY"), ("D16_hashed_ok", "IPD_EVIDENCE"), ("D17_replannedbefore_ok", "IPR_MOVED"), ("D17_left_ok", "IPR_LEFT"),
                       ("D17_completed_ok", "IPR_CARRY"), ("D17_movechain_ok", "IPR_MOVED")):
        p = probe(name)
        if p is None: check("IPage's rule %s accepts the planted probe %s" % (code, name), False, "probe missing"); continue
        ok, text = ipage_shapes(p)
        check("IPage's rule %s accepts the planted probe %s" % (code, name), (code + ":") not in text)
    for name, want in (("D16_testartifact", "bad"), ("D16_borrowrun", "bad"), ("D16_borrowname", "bad"), ("D16_replaced", "bad"), ("D16_emptyname", "bad"), ("D16_history_ok", "history")):
        p = probe(name)
        what = "check 5 counts the planted probe %s as %s" % (name, "a failure" if want == "bad" else "history")
        if p is None or not fw: check(what, False, "probe or framework missing"); continue
        pg = _r.Graph(); pg.parse(p, format="turtle")
        c = classify(pg, bridge(ROOT, p), lambda fact: {})
        check(what, any(("hash mismatch" in l or "not found" in l or "cannot be matched" in l) for l in c["bad"]) if want == "bad" else (c["history"] == 1 and not c["bad"]))
    p = probe("D16_dualkind")
    if p is None or not fw: check("check 5 keeps the unverified line of evidence of two kinds (probe D16_dualkind)", False, "probe or framework missing")
    else:
        rows = bridge(ROOT, p)
        check("check 5 keeps the unverified line of evidence of two kinds (probe D16_dualkind)", rows.get("E1", "").startswith("UNVERIF") and "hash mismatch" in rows.get("E1", ""))
    print("RELEASE CHECK: " + ("PASS" if all(results) else "FAIL"))
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main("--write-manifest" in sys.argv))
