#!/usr/bin/env python3
"""backlog_release_tool v1.20.0 -- the release steps a session used to do by hand, as one tested tool (G99 release A; OE rule R4).

Subcommands (each prints what it did and exits non-zero on any refusal):
  bump-data NEWVER                      rename the package data file to the new version and move its header (versionInfo, versionIRI, priorVersion)
  roll VERSION --title T --body B --unplanned U   the next register and change-log versions, the new change-log entry, and PROBE_INPUTS.json names, in one step
  bump DIR PREFIX OLD NEW PRIORBASE VERSIONBASE
                                        the same for any versioned Turtle file, e.g. 02-shacl-safeguards backlog_shacl 1.151.0 1.152.0
                                        http://example.org/backlog-shapes http://example.org/backlog/shacl
  clean-bytecode [DIR]                  remove every __pycache__ (a stowaway the publisher's manifest check refuses)
  push-retry REPO_DIR [--tries N] [--delay S]
                                        git push origin HEAD:main, retried when the remote answers with a server error (a transient HTTP 5xx); a
                                        rejection that is not transient (non-fast-forward, permission) is NOT retried
  release VERSION [--dry-run] [--step-timeout S] [--delete PATH ...]
                                        the whole path for a version whose changelog entry is already written: backup, VERSION.txt, manifest,
                                        gate, public copy and its push, the publisher, then the tag check. Every step is time-limited and prints its
                                        duration; --dry-run prints the plan and the refusals it already knows (missing changelog entry) and runs nothing
  prune-cache [DIR] [--days N] [--legacy]          remove cache files (shape_*.ttl, memo *.json, stamps) older than N days (default 14) from the validation cache; they are rebuilt on demand
  republish VERSION                     only the publisher and the tag check (after a transient failure of the public push)
v1.20.0 (Lineage 36, CT-S18): the early check's comparison of names measures from the last published release (last_release), not from the remote head. Step commits
are pushed before a release, so the remote head already held a published file's changed bytes and the check did not name it (the register in releases 5.5.37 to 5.5.39),
and it named a file never published once that file was changed after its first push. With no published release to measure from, the remote head is the base as before.
v1.19.0 (Lineage 36, story CT-S15): the early check and the gate share one verdict on the same bytes. Measured on the tree of release 5.5.39: the early check took 168 s and
the gate then computed again what it had just computed (the validation of the register 67 and 69 s, the link-control probe 29 and 37 s, the vocabulary probe 7 and 9 s). Now
the validator is run with the gate's own place for kept verdicts, so the gate reads the register's validation back; the probes the gate also runs (vocabulary, link control,
kinds and categories) are run under the gate's key and stamp, so the gate skips them; the stage digests of each live lineage and the publisher's link check are kept by the
bytes they read. (CT-S16) The release-item check measures from the last published release when that is newer than the newest tag (last-release prints it; the
gate asks the same). A verdict is kept only when it passed, and any changed byte of a file it stands on makes it be computed again (BACKLOG_COLD=1 computes everything).
v1.18.0 (Lineage 36, story CT-S6): the preflight also asks the three questions whose refusals release 5.5.34 met after it had said go: the gate's lineage-discipline section (the size limit of the discipline document), the gate's check of the archived lineages' stage digests, and the publisher's link check.
v1.17.0 (Lineage 29, box 62, story PreflightSections): the preflight also runs the gate's number-origin section (`--strict`) and its doc-coverage section, each under one second, so a numeric property with no declared origin and a class the standard does not name are refused at once; release 5.5.26 was refused by both inside the gate, and the preflight had not asked them. `gate_section_failures` holds them, each under a time limit (120 s, `BACKLOG_PREFLIGHT_SECTION_TIMEOUT`) so a check that hangs is a refusal, not a stuck preflight; like the vocabulary probe they run only in a package with an ontologies folder.
v1.16.0 (Lineage 29, box 47, story KindProbePreflight; G235): the preflight also runs the kind and category probe (about 2 s), so a refusal the gate raised 38 minutes in (release 5.5.15) comes at once, with the probe's own FAIL line; `kind_probe_failures` holds it.
v1.13.0 (Lineage 29, story Preflight): the preflight also runs the vocabulary probe (about 6 s, and the release path asks the preflight twice), so a vocabulary refusal comes before the long gate and not after it (finding of the review of Lineage 29).
v1.12.0 (Lineage 31, story Probes): prune-cache also removes the validator's kept inputs (aux_reference, aux_shapes, aux_list files) older than N days (the review of box 2 found they would grow without bound).
v1.11.0 (Lineage 31, story Probes): the gate-times file is a record file, so a stage release that writes it is not refused as changing more than records (the independent review of box 1 found this).
v1.10.0 (Lineage 31, story Know): after a passing gate the seconds of every gate section and every probe are written into the package, 06-package-provenance/GATE_TIMES/gate_times_vVERSION.tsv, before the manifest is rebuilt, so where the release time goes is kept per release and not lost with the work folder.
v1.9.0 (Lineage 22, box 2): the preflight also runs the link-control probe (release 1.468.0 was refused a second time, 30 minutes into the gate, for a predicate declared nowhere; the probe takes seconds).
v1.8.0 (Lineage 22): the preflight also validates the positive fixture (the gate's Gate R section aborts when it does not validate, 10 minutes into a release; release 1.468.0 was refused there).
v1.7.0 (Lineage 22, time; G178): (1) the receipt's head is read with the publisher's own default repository (v1.6.0 read another one, so no receipt was written in v1.462.0 and the publisher ran the gate again). (2) `release VERSION --stage` is a release of a chain stage: it is allowed only when the release changes records alone (the register, the change-log, PROBE_INPUTS.json and the files the tool itself writes) and when fewer than four stage releases came since the last full one; it runs the LIGHT gate (BACKLOG_GATE_LIGHT=1: the chain, order, archive, register, manifest and version checks, not the probes and proofs about tools and shapes) and records the kind of every release in 06-package-provenance/LIGHT_RELEASES.txt. Every stage keeps its own commit, so git still witnesses the order; the fifth release of a batch, and every release that changes anything but records, runs the full gate.
v1.6.0 (Lineage 22, time): (1) `preflight` also validates the newest register (a violation stops the release), verifies the recorded stage digests of every lineage and the archive integrity, all in seconds; v1.461.0 passed with a register violation because nothing in the release path validated the register as a whole. (2) The gate's pass is recorded as a receipt (oe_gate_receipt) just before the publisher, so the publisher reuses it instead of running the same gate on the same bytes again (262 s of 293 s in v1.461.0). The receipt is valid only for the same package bytes, the same upstream tree, the same head of the target repository and a short age; it is removed after the publisher; when its head cannot be read nothing is written and the publisher runs its gates as before. (3) `roll VERSION --title T --body B --unplanned U` does the hand-work between two releases in one command: the next register version, the next change-log version with the new entry, and the names in PROBE_INPUTS.json.
v1.5.0 (G152): the gate runs through `timed_gate`, which writes the same log and a sidecar `gate_VERSION.log.timing.tsv` (seconds per "== section ==" header) and prints the five slowest sections, so where a long run goes is recorded, not guessed.
v1.4.0 (G151): `preflight VERSION` and the start of `release` run, in seconds, the refusals that used to come after a 25-minute gate: the changelog entry, an inbox item that arrived on origin and is not in the working tree, the release-item accounting (an item moved, or a changelog "Unplanned work:" line), and Gate K. The inbox is looked at again just before the publisher; on an arrival the release stops there, names the files and says to disposition them and run `republish`, which now rebuilds the manifest first, so the gate is not run again for a change that touches only the inbox.
v1.3.5 (G138): the release path creates both stamp files (`ensure_stamps`: .fixture-suite-stamp and .clause-proof-stamp) when absent, so a release no longer needs them touched by hand beforehand.
v1.3.4 (G128): after the proof stamps the measured probe inputs are exported to 06-package-provenance/PROBE_INPUTS.json; `public_keep` (the files the public copy keeps) is a function of its own and has a test.
v1.3.3 (G126): `release --cold` runs every gate step (BACKLOG_COLD=1); after a passing gate the proof stamps are exported to 06-package-provenance/PROOF_STAMPS.json and the manifest is rebuilt; prune-cache --legacy removes the one-file-per-shape cache and prunes the shape bundles.
v1.3.2 (G124): the public copy keeps its own README.md, DISTRIBUTION.md and LICENSE, but 04-documentation/README.md is taken from the derivation whenever the derivation has one, so a changed README no longer needs a hand fix in the public copy.
v1.3.1 (G115): a gate line that only REPORTS a zero count of failures ("declaration FAILED : 0", printed by the clause proof whenever it runs rather than being skipped) is no longer read as a failure; before, the first release that changed a shape stopped at that line. Real failures (a non-zero count, a VERDICT: FAIL, an ABORT) still stop it. The public copy step keeps README.md, DISTRIBUTION.md, LICENSE and 04-documentation/README.md only when the public copy has them (it stopped with FileNotFoundError on a public copy that holds none).
v1.3.0: prune-cache also removes the Merkle-cache per-fixture and per-probe stamp files (stamp_*.key, G99 release E -- they live in the same off-package memo directory, so retiring a removed fixture or probe's stamp needs no gitignore or manifest change).
v1.2.0: prune-cache also removes the archived-digest result files (archdigest_*.json); the gate now runs it by itself at its start (entries unused for 14 days go; every entry is rebuilt on demand).
v1.1.0: the fixture-suite stamp is KEPT (v1.0.0 deleted it, so the publisher's own gate re-run redid the whole fixture suite cold, about 9 minutes; the stamp is git-ignored and
manifest-exempt, and the gate keys it on every input including the validator); bytecode is cleaned before AND after the publisher; --delete PATH (repeatable) names a
file the release removes, passed to the publisher as --expect-delete; prune-cache removes validation cache files older than N days.
Nothing here loosens a check: the gate and the publisher run unchanged; the tool only removes the hand-work around them.
Environment: BRSF_PUBCOPY (the public copy's clone), BRSF_PUBLISHER_DIR (where oe_publish_v*.sh lives), BRSF_WORK (scratch), GH_TOKEN, OE_SESSION,
RELEASE_COMMIT_TRAILER (text appended to the public-copy commit message).
"""
import glob, os, re, shutil, subprocess, sys, tarfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
REPO = os.path.dirname(PKG)
PKGNAME = os.path.basename(PKG)


def semver_key(p):
    m = re.search(r"_v(\d+)_(\d+)_(\d+)\.[a-z]+$", p)
    return tuple(int(x) for x in m.groups()) if m else (0, 0, 0)


def newest(pattern):
    c = sorted(glob.glob(pattern), key=semver_key)
    return c[-1] if c else None


def die(msg, code=2):
    print("REFUSED: " + msg); sys.exit(code)


# ---------------------------------------------------------------- header bumps
def bump_file(path, old, new, version_base, prior_base):
    """Rename PATH from version OLD to NEW and move its header. Refuses (returns an error text) when the file is not at OLD."""
    base = os.path.basename(path)
    otok, ntok = old.replace(".", "_"), new.replace(".", "_")
    if "_v" + otok + "." not in base:
        return "the file name %s does not carry version %s" % (base, old)
    if not re.fullmatch(r"\d+\.\d+\.\d+", new) or semver_key("x_v%s.ttl" % ntok) <= semver_key("x_v%s.ttl" % otok):
        return "the new version %s is not above %s" % (new, old)
    if not os.path.isfile(path):
        return "%s does not exist" % base
    s = open(path, encoding="utf-8").read()
    if 'owl:versionInfo "%s"' % old not in s or "owl:versionIRI <%s/%s>" % (version_base, old) not in s:
        return "the header of %s does not read version %s with versionIRI %s/%s" % (base, old, version_base, old)
    s = s.replace("owl:versionIRI <%s/%s>" % (version_base, old), "owl:versionIRI <%s/%s>" % (version_base, new), 1)
    s = s.replace('owl:versionInfo "%s"' % old, 'owl:versionInfo "%s"' % new, 1)
    if "owl:priorVersion <" not in s:
        return "the header has no owl:priorVersion to extend"
    s = s.replace("owl:priorVersion <", "owl:priorVersion <%s/%s> , <" % (prior_base, old), 1)
    target = os.path.join(os.path.dirname(path), base.replace("_v" + otok + ".", "_v" + ntok + ".", 1))
    if os.path.exists(target):
        return "%s already exists" % os.path.basename(target)
    open(path, "w", encoding="utf-8").write(s)
    os.rename(path, target)
    return target


def semver_str(path):
    return ".".join(re.search(r"_v(\d+)_(\d+)_(\d+)\.", os.path.basename(path)).groups())


def cmd_roll(args):
    """roll VERSION --title T --body B --unplanned U: the register and the change-log move to their next versions, the new entry is inserted, and PROBE_INPUTS.json follows the names."""
    import datetime
    if not args or not re.fullmatch(r"\d+\.\d+\.\d+", args[0]):
        die("usage: roll VERSION --title T --body B --unplanned U")
    v, opt = args[0], {}
    it = iter(args[1:])
    for k in it:
        if k in ("--title", "--body", "--unplanned"):
            opt[k[2:]] = next(it, "")
        else:
            die("unknown argument " + k)
    if len(opt) != 3 or not all(opt.values()):
        die("roll needs --title, --body and --unplanned, each non-empty")
    reg = newest(os.path.join(PKG, "01-ontologies", "backlog_abox_v*.ttl"))
    cl = newest(os.path.join(PKG, "04-documentation", "CHANGELOG_v*.md"))
    if not reg or not cl:
        die("no register or change-log found")
    ro = semver_str(reg); ma, mi, pa = [int(x) for x in ro.split(".")]
    rn = "%d.%d.%d" % (ma, mi + 1, 0)
    r = bump_file(reg, ro, rn, "http://example.org/backlog/abox", "http://example.org/backlog/abox")
    if not r.endswith(".ttl"):
        die(r)
    co = semver_str(cl); a, b, c = [int(x) for x in co.split(".")]
    cn = "%d.%d.%d" % (a, b + 1, 0)
    ncl = os.path.join(os.path.dirname(cl), os.path.basename(cl).replace("_v" + co.replace(".", "_") + ".", "_v" + cn.replace(".", "_") + ".", 1))
    text = open(cl, encoding="utf-8").read()
    heads = [(tuple(int(x) for x in m.group(1).split(".")), m.start()) for m in re.finditer(r"^## v(\d+\.\d+\.\d+) \u2014 ", text, re.M)]
    if not heads:
        die("the change-log has no release entry to insert above")
    at = max(heads)[1]
    entry = "## v%s \u2014 %s (%s)\n\n%s\n\n**Unplanned work:** %s\n\n" % (v, datetime.date.today().isoformat(), opt["title"], opt["body"], opt["unplanned"])
    open(ncl, "w", encoding="utf-8").write(text[:at] + entry + text[at:])
    os.remove(cl)
    pi = os.path.join(PKG, "06-package-provenance", "PROBE_INPUTS.json")
    if os.path.exists(pi):
        t = open(pi, encoding="utf-8").read()
        for o, n in ((os.path.basename(reg), os.path.basename(r)), (os.path.basename(cl), os.path.basename(ncl))):
            t = t.replace(o, n)
        open(pi, "w", encoding="utf-8").write(t)
    print("rolled: %s -> %s; %s -> %s; entry v%s inserted; PROBE_INPUTS.json follows" % (os.path.basename(reg), os.path.basename(r), os.path.basename(cl), os.path.basename(ncl), v))


def cmd_bump_data(args):
    if len(args) != 1:
        die("usage: bump-data NEWVER")
    cur = newest(os.path.join(PKG, "01-ontologies", "backlog_abox_v*.ttl"))
    old = ".".join(re.search(r"_v(\d+)_(\d+)_(\d+)\.ttl$", cur).groups())
    r = bump_file(cur, old, args[0], "http://example.org/backlog/abox", "http://example.org/backlog/abox")
    if not r.endswith(".ttl"):
        die(r)
    print("bumped %s -> %s" % (os.path.basename(cur), os.path.basename(r)))


def cmd_bump(args):
    if len(args) != 6:
        die("usage: bump DIR PREFIX OLD NEW PRIORBASE VERSIONBASE")
    d, prefix, old, new, prior, vbase = args
    d = d if os.path.isabs(d) else os.path.join(PKG, d)
    r = bump_file(os.path.join(d, "%s_v%s.ttl" % (prefix, old.replace(".", "_"))), old, new, vbase, prior)
    if not r.endswith(".ttl"):
        die(r)
    print("bumped ->", os.path.basename(r))


# ---------------------------------------------------------------- bytecode, push
def public_keep(pd, pubcopy):
    """The files the public copy keeps from its own previous state when the derived distribution is copied over it (v1.3.4 gives this its own test).
    v1.3.2 (G124): 04-documentation/README.md is DERIVED, so the derived one wins when the derivation produced it; the public copy's older one was kept and then
    failed the drift check. The root README, DISTRIBUTION and LICENSE are the public copy's own and are always kept."""
    keep = {}
    derived = os.path.join("04-documentation", "README.md")
    for f in ("README.md", "DISTRIBUTION.md", "LICENSE", derived):
        if f == derived and os.path.exists(os.path.join(pd, f)):
            continue
        if os.path.exists(os.path.join(pubcopy, f)):
            keep[f] = open(os.path.join(pubcopy, f), "rb").read()
    return keep


def ensure_stamps(pkg):
    """v1.3.5 (G138): both stamp files exist (empty when new); an existing one is left as it is. -> the names created."""
    made = []
    for n in (".fixture-suite-stamp", ".clause-proof-stamp"):
        f = os.path.join(pkg, n)
        if not os.path.exists(f):
            open(f, "w").close(); made.append(n)
    return made


def clean_bytecode(root):
    n = 0
    for dp, dn, _ in os.walk(root):
        for d in list(dn):
            if d == "__pycache__":
                shutil.rmtree(os.path.join(dp, d), ignore_errors=True); dn.remove(d); n += 1
    return n


TRANSIENT = re.compile(r"HTTP (5\d\d)|returned error: 5\d\d|Internal Server Error|Bad Gateway|Service Unavailable|Gateway Time-?out|"
                       r"unexpected disconnect|connection reset|early EOF|RPC failed", re.I)


def push_retry(repo, tries=4, delay=15.0):
    last = ""
    for i in range(1, tries + 1):
        p = subprocess.run(["git", "push", "-q", "origin", "HEAD:main"], cwd=repo, capture_output=True, text=True)
        if p.returncode == 0:
            return 0, i
        last = p.stderr + p.stdout
        if not TRANSIENT.search(last):
            print("push refused, not transient:\n" + last[-400:]); return p.returncode, i
        print("push failed with a transient server error (attempt %d of %d); retrying" % (i, tries))
        time.sleep(delay)
    print("push still failing after %d attempts:\n%s" % (tries, last[-400:])); return 1, tries


def cmd_push_retry(args):
    tries, delay, pos, i = 4, 15.0, [], 0
    while i < len(args):
        if args[i] == "--tries":
            tries = int(args[i + 1]); i += 2
        elif args[i] == "--delay":
            delay = float(args[i + 1]); i += 2
        else:
            pos.append(args[i]); i += 1
    if len(pos) != 1:
        die("usage: push-retry REPO_DIR [--tries N] [--delay S]")
    rc, n = push_retry(pos[0], tries, delay)
    print("pushed on attempt %d" % n if rc == 0 else "NOT PUSHED")
    sys.exit(rc)


# ---------------------------------------------------------------- release path
def changelog_entry_ok(version):
    cl = newest(os.path.join(PKG, "04-documentation", "CHANGELOG_v*.md"))
    if not cl:
        return None, "no CHANGELOG found"
    head = open(cl, encoding="utf-8").read()
    if not re.search(r"^#+\s*v?%s\b" % re.escape(version), head, re.M):
        return cl, "the changelog %s has no entry headed v%s" % (os.path.basename(cl), version)
    return cl, None


def inbox_arrivals():
    """Pending inbox files that are on origin/main and not in the working tree (G151). A handover that lands during a release makes the publisher refuse it whole."""
    rel = os.path.relpath(PKG, REPO) + "/07-handover-inbox/pending/"
    subprocess.run(["git", "fetch", "-q", "origin"], cwd=REPO, capture_output=True)
    r = subprocess.run(["git", "ls-tree", "-r", "--name-only", "origin/main", rel], cwd=REPO, capture_output=True, text=True)
    def known(f):  # already here, in pending or dispositioned into accepted/rejected/deferred
        base = os.path.dirname(os.path.dirname(os.path.join(REPO, f)))
        return any(os.path.exists(os.path.join(base, d, os.path.basename(f))) for d in ("pending", "accepted", "rejected", "deferred"))
    return sorted(f for f in r.stdout.split() if not f.endswith("README.md") and not known(f))


MEMO = os.environ.get("BACKLOG_VALIDATE_MEMO_DIR") or os.path.join(os.path.expanduser("~"), ".backlog_validate_memo")


def _memo_env():
    env = dict(os.environ); env["BACKLOG_VALIDATE_MEMO_DIR"] = MEMO
    return env


def _merkle(*a):
    mk = newest(os.path.join(HERE, "backlog_merkle_cache_v*.py"))
    if not mk:
        return None
    return subprocess.run([sys.executable, "-B", mk] + list(a), capture_output=True, text=True)


def run_kept(name, files, cmd, **kw):
    """v1.19.0: CMD is run unless a passing verdict NAME is kept on the same bytes of FILES (every file the verdict is computed from). Returns the finished process, or a passed one
    with no output when the verdict is read back; only a pass is kept. With no key tool beside this one, or a named file missing, it runs as before."""
    k = None
    if all(f and os.path.exists(f) for f in files):
        r = _merkle("key", *files)
        if r is not None and r.returncode == 0 and r.stdout.strip():
            k = r.stdout.strip()
    if k:
        c = _merkle("check", name, k, MEMO)
        if c is not None and c.returncode == 0:
            return subprocess.CompletedProcess(cmd, 0, "", "")
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if k and r.returncode == 0:
        os.makedirs(MEMO, exist_ok=True); _merkle("record", name, k, MEMO)
    return r


def probe_once(script, cwd):
    """v1.19.0: a probe the gate also runs is run here under the gate's own key and stamp (the key of what it was measured to read, the stamp probe:NAME in the gate's
    place), so the gate does not run it again and a second early check does not either. Returns the finished process, or a passed one with no output when its stamp holds. With no keying
    tool beside this one it runs plainly, as before."""
    name = re.sub(r"_v\d+_\d+_\d+\.py$", "", os.path.basename(script))
    pin = newest(os.path.join(HERE, "backlog_probe_inputs_v*.py"))
    if not pin or _merkle("key", script) is None:
        return subprocess.run([sys.executable, script], capture_output=True, text=True, cwd=cwd)
    pi = os.path.join(PKG, "06-package-provenance", "PROBE_INPUTS.json"); ps = os.path.join(PKG, "06-package-provenance", "PROOF_STAMPS.json")
    def key(repo):
        r = subprocess.run([sys.executable, "-B", pin, "key", name, PKG, MEMO] + ([pi] if repo else []), capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip()
        try:
            d = subprocess.run([sys.executable, script, "--deps"], capture_output=True, text=True, timeout=20)
        except subprocess.TimeoutExpired:
            return None
        deps = d.stdout.split()
        if d.returncode != 0 or not deps or not all(os.path.exists(x) for x in deps):
            return None
        return _merkle("key", *deps).stdout.strip() or None
    k = key(True)
    has = subprocess.run([sys.executable, "-B", pin, "has", name, MEMO, pi], capture_output=True, text=True).returncode == 0
    if k and has and _merkle("check", "probe:" + name, k, MEMO, ps).returncode == 0:
        return subprocess.CompletedProcess([script], 0, "", "")
    os.makedirs(MEMO, exist_ok=True)
    import tempfile
    fd, out = tempfile.mkstemp(prefix="probe_once_"); os.close(fd)
    try:
        rc = subprocess.run([sys.executable, "-B", pin, "run", script, PKG, MEMO, out], capture_output=True, text=True).returncode
        text = open(out, encoding="utf-8", errors="replace").read()
    finally:
        os.remove(out)
    if rc == 0:
        nk = key(False)
        if nk:
            _merkle("record", "probe:" + name, nk, MEMO)
    return subprocess.CompletedProcess([script], rc, text, "")


def kind_probe_failures(here, pkg):
    """The kind and category probe, asked in seconds (the gate asks it too, 38 minutes in: release 5.5.15 was refused there). Empty = go."""
    kp = newest(os.path.join(here, "backlog_kind_category_probe_v*.py"))
    if not kp:
        return []
    r = probe_once(kp, pkg)
    if r.returncode == 0:
        return []
    out = r.stdout.strip().splitlines()
    fl = [l for l in out if l.startswith("FAIL")]
    return ["the kind and category probe fails: " + (fl[0] if fl else (out or ["failed"])[-1])[:240]]


def gate_section_failures(here, pkg):
    """The gate's number-origin and doc-coverage sections, asked in seconds (release 5.5.26 was refused by both inside the gate). Empty = go."""
    out = []
    for pat, args, what in (("backlog_number_origin_v*.py", ["--strict"], "number origin"), ("backlog_doc_coverage_gate_v*.py", [], "doc coverage"), ("backlog_lineage_discipline_check_v*.py", [], "lineage discipline")):
        t = newest(os.path.join(here, pat))
        if not t:
            continue
        try:
            r = subprocess.run([sys.executable, t] + args, capture_output=True, text=True, cwd=pkg, timeout=int(os.environ.get("BACKLOG_PREFLIGHT_SECTION_TIMEOUT", "120")))
        except subprocess.TimeoutExpired:
            out.append("the gate's %s section did not answer in time (it takes under one second here): %s" % (what, os.path.basename(t)))
            continue
        if r.returncode != 0:
            lines = (r.stdout.strip().splitlines() or r.stderr.strip().splitlines() or ["no output"])
            hit = [l.strip() for l in lines if "FAIL" in l or "VERDICT" in l] or lines[-1:]
            out.append("the gate's %s section refuses (exit %d): %s" % (what, r.returncode, hit[-1][:240]))
    return out


def late_refusal_failures(here, pkg, repo):
    """v1.18.0 (Lineage 36, story CT-S6): two refusals release 5.5.34 met only after the preflight had said go. (1) The gate's check of the archived lineages' stage
    digests (about 80 s the first time; it keeps its result by the bytes it stands on, so a second question on the same archive is answered at once). (2) The
    publisher's link check, with the publisher's own tool, baseline and decisions, when the package sits in the repository that holds them. Empty = go."""
    out = []
    adc = newest(os.path.join(here, "backlog_archived_digest_check_v*.py"))
    if adc and glob.glob(os.path.join(pkg, "01-ontologies", "archive", "*.ttl")):
        env = dict(os.environ); env.setdefault("BACKLOG_VALIDATE_MEMO_DIR", os.path.join(os.path.expanduser("~"), ".backlog_validate_memo"))
        try:
            r = subprocess.run([sys.executable, "-B", adc], capture_output=True, text=True, cwd=pkg, env=env, timeout=int(os.environ.get("BACKLOG_PREFLIGHT_DIGEST_TIMEOUT", "600")))
            if r.returncode != 0:
                lines = (r.stdout.strip().splitlines() or r.stderr.strip().splitlines() or ["no output"])
                hit = [l.strip() for l in lines if l.startswith("NEW FAILURE") or "VERDICT" in l] or lines[-1:]
                out.append("the digests of the archived lineages (exit %d; the gate would refuse this): %s" % (r.returncode, " | ".join(h[:200] for h in hit[:3])))
        except subprocess.TimeoutExpired:
            out.append("the check of the archived lineages' digests did not answer in time: " + os.path.basename(adc))
    ld = sorted((f for f in glob.glob(os.path.join(repo, "repo-tooling", "oe_link_discovery_v*.py")) if "_test_" not in os.path.basename(f)), key=semver_key)
    debt = os.path.join(repo, "oe-pack", "04-documentation", "structure-debt")
    base = sorted(glob.glob(os.path.join(debt, "LINK_DISCOVERY_BASELINE_v*.tsv")), key=semver_key); dec = sorted(glob.glob(os.path.join(debt, "LINK_DECISIONS_v*.tsv")), key=semver_key)
    if ld and base and glob.glob(os.path.join(pkg, "01-ontologies", "*tbox*.ttl")):
        cmd = [sys.executable, "-B", ld[-1], repo, "--only", os.path.basename(pkg) + "/", "--baseline", base[-1]] + (["--decisions", dec[-1]] if dec else [])
        try:
            lib = [f for f in glob.glob(os.path.join(repo, "repo-tooling", "oe_structure_classes_v*.py")) + glob.glob(os.path.join(repo, "*", "04-documentation", "OE_STRUCTURE_*.tsv"))]
            onts = [os.path.join(dp, f) for dp, _, fns in os.walk(pkg) for f in fns if re.search(r"_(tbox|abox)_v\d+_\d+_\d+\.ttl$", f)]
            r = run_kept("preflight:publisher_link_check", [ld[-1], base[-1]] + dec[-1:] + sorted(lib) + sorted(onts), cmd, timeout=int(os.environ.get("BACKLOG_PREFLIGHT_LINK_TIMEOUT", "300")))
            if r.returncode == 1:
                cand = [l.strip() for l in r.stdout.splitlines() if re.match(r"\s+(SYN|SEM|TMP|DUP)-", l)][:3]
                out.append("the publisher's link check counts a relationship stated in text and not linked, beyond its baseline (the publisher would refuse this after the gate): " + (" | ".join(c[:160] for c in cand) or "see " + os.path.basename(ld[-1])))
        except subprocess.TimeoutExpired:
            out.append("the publisher's link check did not answer in time: " + os.path.basename(ld[-1]))
    return out


def last_release(tag):
    """v1.19.0 (Lineage 36, CT-S16): where a release-wide check measures from. TAG is the newest release tag as a list (empty when there is none). The release
    commit the publisher made (its subject is the package and the version, it changes VERSION.txt, and origin/main holds it) is the same witness of a published
    release as a tag; where it is newer than the newest tag, or there is no tag, it is returned instead. The tags of this package stopped at 5.5.12 while the
    releases went on, and the release-item check, measuring from that tag, passed on items moved many releases before."""
    g = lambda *a: subprocess.run(["git"] + list(a), cwd=REPO, capture_output=True, text=True)
    vf = g("ls-files", "--full-name", os.path.join(PKG, "VERSION.txt")).stdout.split()
    if not vf:
        return tag
    rel = g("log", "-1", "--format=%H", "--extended-regexp", "--grep=^" + re.escape(PKGNAME) + r" v[0-9]+\.[0-9]+\.[0-9]+$", "HEAD", "--", vf[0]).stdout.strip()
    if not rel or g("merge-base", "--is-ancestor", rel, "origin/main").returncode != 0:
        return tag
    if tag and g("merge-base", "--is-ancestor", tag[0], rel).returncode != 0:
        return tag
    if tag and g("rev-parse", tag[0] + "^{commit}").stdout.strip() == rel:
        return tag   # the tag names that release: as before
    return [rel]


def cmd_last_release(args):
    tag = subprocess.run(["git", "tag", "--list", PKGNAME + "-v*"], cwd=REPO, capture_output=True, text=True).stdout.split()
    tag = last_release(sorted(tag, key=lambda t: [int(x) for x in re.findall(r"\d+", t.split("-v")[-1])])[-1:])
    print(tag[0] if tag else "")
    sys.exit(0)


def preflight(v):
    """Returns the list of refusals found in seconds (empty = go). Nothing here replaces the gate; it only asks the cheap questions first."""
    bad = []
    cl, err = changelog_entry_ok(v)
    if err:
        bad.append(err)
    arr = inbox_arrivals()
    if arr:
        bad.append("handover(s) on origin not in the working tree, disposition them first: " + ", ".join(os.path.basename(a) for a in arr))
    ric = newest(os.path.join(HERE, "backlog_release_item_check_v*.py"))
    tag = subprocess.run(["git", "tag", "--list", PKGNAME + "-v*"], cwd=REPO, capture_output=True, text=True).stdout.split()
    tag = sorted(tag, key=lambda t: [int(x) for x in re.findall(r"\d+", t.split("-v")[-1])])[-1:] 
    tag = last_release(tag)   # v1.19.0: the span starts at the last published release when that is newer than the newest tag
    if ric and tag:
        vpath = os.path.join(PKG, "VERSION.txt"); old = open(vpath).read() if os.path.exists(vpath) else None
        open(vpath, "w").write(v + "\n")
        try:
            r = subprocess.run([sys.executable, ric, PKG, tag[0], "--repo-root", REPO, "--package-prefix", os.path.relpath(PKG, REPO) + "/"], capture_output=True, text=True)
        finally:
            if old is not None: open(vpath, "w").write(old)
        if r.returncode != 0:
            bad.append("release-item accounting: " + (r.stdout.strip().splitlines() or ["failed"])[-1])
    # the publisher's name guard (BP-D7), asked first: a published file that keeps its versioned name with changed bytes
    d = subprocess.run(["git", "diff", "--name-status", "--no-renames", (tag or ["origin/main"])[0], "--", PKG], cwd=REPO, capture_output=True, text=True).stdout.splitlines()   # v1.20.0: from the last published release
    kept = [l.split("\t")[1] for l in d if l.startswith("M\t") and re.search(r"_v\d+_\d+_\d+\.", l)]
    if kept:
        bad.append("a changed file keeps its versioned name (BP-D7), rename it to its next version: " + ", ".join(os.path.basename(k) for k in kept))
    val = newest(os.path.join(HERE, "backlog_validate_v*.py"))
    if val:
        r = subprocess.run([sys.executable, val, "--gate-k"], capture_output=True, text=True)
        if r.returncode != 0:
            bad.append("Gate K: " + (r.stdout.strip().splitlines() or ["failed"])[-1])
    vp = newest(os.path.join(HERE, "backlog_vocabulary_probe_v*.py"))      # v1.13.0: a vocabulary refusal used to come only after the long gate
    if vp and os.path.isdir(os.path.join(PKG, "01-ontologies")):        # the probe reads the T-Box and the A-box: in a package without them it cannot judge
        r = probe_once(vp, PKG)
        if r.returncode != 0:
            tail = (r.stdout.strip().splitlines() or r.stderr.strip().splitlines() or ["no output"])[-1][:200]
            bad.append("the vocabulary probe fails (exit %d; it takes about 6 s here and would refuse after the long gate): %s" % (r.returncode, tail))
    if os.path.isdir(os.path.join(PKG, "01-ontologies")):               # v1.17.0: the gate's number-origin and doc-coverage sections read the T-Box, the shapes and the standard
        bad += gate_section_failures(HERE, PKG)
        bad += late_refusal_failures(HERE, PKG, REPO)   # v1.18.0: the archived lineages' digests and the publisher's link check
    reg = newest(os.path.join(PKG, "01-ontologies", "backlog_abox_v*.ttl"))
    if reg:
        if val:
            r = subprocess.run([sys.executable, val, reg], capture_output=True, text=True, env=_memo_env())   # v1.19.0: kept where the gate reads it back
            if r.returncode != 0:
                lines = [l.strip() for l in r.stdout.splitlines() if "[Violation]" in l][:3]
                bad.append("the register does not validate: " + " | ".join(l[:200] for l in lines or ["see the validator"]))
        pos = newest(os.path.join(HERE, "fixtures", "fixture_positive_v*.ttl"))
        if pos and val:
            r = subprocess.run([sys.executable, val, pos], capture_output=True, text=True, env=_memo_env())
            if r.returncode != 0:
                lines = [l.strip() for l in r.stdout.splitlines() if "[Violation]" in l][:2]
                bad.append("the positive fixture does not validate: " + " | ".join(l[:200] for l in lines or ["see the validator"]))
        pv = newest(os.path.join(HERE, "backlog_pipeline_verify_v*.py"))
        if pv:
            for ln in sorted(set(re.findall(r"^fw:(L_[A-Za-z0-9_]+) a backlog:Lineage", open(reg, encoding="utf-8").read(), re.M))):
                r = run_kept("preflight:stage_digests:" + ln, [pv, reg, newest(os.path.join(PKG, "01-ontologies", "backlog_tbox_v*.ttl"))], [sys.executable, pv, reg, "--lineage", ln])
                if r.returncode != 0:
                    bad.append("stage digests of %s do not reproduce: %s" % (ln, (r.stdout.strip().splitlines() or ["failed"])[-1][:160]))
        lc = newest(os.path.join(HERE, "backlog_link_control_probe_v*.py"))
        if lc:
            r = probe_once(lc, PKG)
            if r.returncode != 0:
                bad.append("the link-control probe fails: " + (r.stdout.strip().splitlines() or ["failed"])[-1][:240])
        bad += kind_probe_failures(HERE, PKG)
        ai = newest(os.path.join(HERE, "backlog_archive_integrity_v*.py"))
        if ai:
            r = subprocess.run([sys.executable, ai], capture_output=True, text=True, cwd=PKG)
            if r.returncode != 0:
                bad.append("archive integrity: " + (r.stdout.strip().splitlines() or ["failed"])[-1][:160])
    return bad


def cmd_preflight(args):
    if len(args) != 1 or not re.fullmatch(r"\d+\.\d+\.\d+", args[0]):
        die("usage: preflight VERSION")
    bad = preflight(args[0])
    for b in bad:
        print("  REFUSED: " + b)
    print("preflight %s: %s" % (args[0], "GO" if not bad else "STOP (%d)" % len(bad)))
    sys.exit(1 if bad else 0)


LIGHT_LOG = os.path.join("06-package-provenance", "LIGHT_RELEASES.txt")
RECORD_FILES = re.compile(r"(^|/)(07-handover-inbox/.+|backlog_abox_v\d+_\d+_\d+\.ttl|CHANGELOG_v\d+_\d+_\d+\.md|PROBE_INPUTS\.json|VERSION\.txt|MANIFEST_SHA256[^/]*\.txt|PROOF_STAMPS\.json|LIGHT_RELEASES\.txt|GATE_TIMES/gate_times_v\d+_\d+_\d+\.tsv)$")
# v1.15.0 (G205): the handover inbox and its log are records too, so filing a handover is a records-only release.
# v1.14.0 (Owner ruling of 2026-11-05 15:28, G205): no cap on records-only releases in a row; the full gate runs when code, data or pages change (anything that is not a record file).


def stage_refusal(changed, log_text):
    """None when a stage release is allowed, else the reason. CHANGED: package-relative names changed since the published tree. LOG_TEXT: the content of LIGHT_RELEASES.txt (kept for the caller; it no longer limits the run)."""
    other = [c for c in changed if not RECORD_FILES.search(c)]
    if other:
        return "a stage release changes records alone, and these are not records: " + ", ".join(sorted(other)[:5])
    return None


def changed_since_published():
    r = subprocess.run(["git", "diff", "--name-only", "--no-renames", "origin/main", "--", PKG], cwd=REPO, capture_output=True, text=True).stdout.split()
    u = subprocess.run(["git", "ls-files", "--others", "--exclude-standard", "--", PKG], cwd=REPO, capture_output=True, text=True).stdout.split()
    pre = os.path.relpath(PKG, REPO) + "/"
    return sorted({x[len(pre):] if x.startswith(pre) else x for x in r + u})


def record_kind(v, kind):
    f = os.path.join(PKG, LIGHT_LOG)
    old = open(f, encoding="utf-8").read() if os.path.exists(f) else "# version kind (stage = light gate, full = the whole gate); written by backlog_release_tool\n"
    if not any(l.split()[:1] == [v] for l in old.splitlines()):
        open(f, "w", encoding="utf-8").write(old + "%s %s\n" % (v, kind))


def origin_head():
    """The head of the target repository, read as the publisher reads it; "" when it cannot be read."""
    default = "the maintainer/Ontologies"
    pub = newest(os.path.join(os.environ.get("BRSF_PUBLISHER_DIR", os.path.join(REPO, "repo-tooling")), "oe_publish_v*.sh"))
    if pub:
        m = re.search(r'^REPO="\$\{OE_TARGET_REPO:-([^}]+)\}"', open(pub, encoding="utf-8", errors="replace").read(), re.M)
        default = m.group(1) if m else default
    url = os.environ.get("OE_TARGET_URL") or "https://x-access-token:%s@github.com/%s.git" % (os.environ.get("GH_TOKEN", ""), os.environ.get("OE_TARGET_REPO", default))
    try:
        r = subprocess.run(["git", "ls-remote", url, "HEAD"], capture_output=True, text=True, timeout=120)
    except Exception:
        return ""
    return r.stdout.split()[0] if r.returncode == 0 and r.stdout.split() else ""


def receipt_path(pkg):
    return pkg.rstrip("/") + ".oe_gate_receipt.json"


def write_receipt(pkg, pubdir, seconds):
    """v1.6.0: record that the gate passed on these bytes so the publisher does not run it again. Returns True when written."""
    tool = newest(os.path.join(pubdir, "oe_gate_receipt_v*.py"))
    head = origin_head()
    if not tool or not head:
        return False
    cmd = [sys.executable, "-B", tool, "write", pkg, "--origin", head, "--seconds", str(int(seconds))]
    up = os.path.join(os.path.dirname(pkg), "oe-pack")
    if os.path.isdir(up):
        cmd += ["--extra", up]
    return subprocess.run(cmd, capture_output=True, text=True).returncode == 0


def write_gate_times(pkg, version, glog):
    """The seconds of every gate section (from the timing sidecar) and of every probe (the 'probe time:' lines of the gate log), kept in the package for the release."""
    rows = []
    side = glog + ".timing.tsv"
    if os.path.exists(side):
        for l in open(side, encoding="utf-8"):
            c = l.rstrip("\n").split("\t")
            if len(c) >= 2:
                rows.append(("section", c[1], c[0], ""))
    text = open(glog, encoding="utf-8", errors="replace").read()
    for m in re.finditer(r"^\s+probe time: (\S+) ([0-9.]+)( skipped)?\s*$", text, re.M):
        rows.append(("probe", m.group(1), m.group(2), "skipped" if m.group(3) else ""))
    d = os.path.join(pkg, "06-package-provenance", "GATE_TIMES")
    os.makedirs(d, exist_ok=True)
    out = os.path.join(d, "gate_times_v%s.tsv" % version.replace(".", "_"))
    with open(out, "w", encoding="utf-8") as f:
        f.write("# gate times of release %s: kind, name, seconds, note\n" % version)
        for r in rows:
            f.write("\t".join(r) + "\n")
    return out, len(rows)


def timed_gate(cmd, glog, limit, cwd):
    """Run the gate with its output unchanged in glog, and record the seconds each "== section ==" took (G152). Returns [(seconds, section)], slowest first."""
    import threading
    secs, cur, t0 = [], None, time.time()
    p = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
    timer = threading.Timer(limit, p.kill); timer.start()
    try:
        with open(glog, "w") as fh:
            for line in p.stdout:
                fh.write(line); fh.flush()
                if line.startswith("== "):
                    now = time.time()
                    if cur is not None: secs.append((now - cur[0], cur[1]))
                    cur = (now, line.strip("= \n"))
        p.wait()
    finally:
        timer.cancel()
    if cur is not None: secs.append((time.time() - cur[0], cur[1]))
    if not timer.is_alive() and time.time() - t0 >= limit:
        die("step 'gate' exceeded its %d s limit (a finding to explain, not a command to run again unchanged)" % limit, 4)
    secs.sort(reverse=True)
    open(glog + ".timing.tsv", "w").write("".join("%.1f\t%s\n" % x for x in secs))
    return secs


class Steps:
    def __init__(self, limit):
        self.limit, self.total = limit, time.time()

    def run(self, name, cmd, limit=None, **kw):
        print("step: %s" % name, flush=True)
        t = time.time()
        try:
            p = subprocess.run(cmd, timeout=limit or self.limit, **kw)
        except subprocess.TimeoutExpired:
            die("step '%s' exceeded its %d s limit (a finding to explain, not a command to run again unchanged)" % (name, limit or self.limit), 4)
        print("  %s: %.0f s" % (name, time.time() - t), flush=True)
        return p


def deletion_args(paths, work):
    """['--expect-delete', FILE] with the package-relative PATHS one per line, or [] when nothing is deleted."""
    if not paths:
        return []
    f = os.path.join(work, "deletions.txt")
    open(f, "w").write("".join(p.strip() + "\n" for p in paths))
    return ["--expect-delete", f]


def prune_cache(cache_dir, days=14.0, now=None, legacy=False):
    """Remove validation cache files not written for DAYS days; returns (removed, kept). Only the cache's own file kinds are touched."""
    now = now or time.time(); removed = kept = 0
    for f in os.listdir(cache_dir):
        if not re.fullmatch(r"(shape_[0-9a-f]+\.ttl|shapes_[0-9a-f]+\.json|[0-9a-f]{64}\.json|(shardproof|cacheproof)_[0-9a-f]+\.ok|archdigest_[0-9a-f]+\.json|stamp_[A-Za-z0-9_.-]+\.key|aux_(reference|shapes|list)_[0-9a-f]+\.(nt|json))", f):
            continue
        p = os.path.join(cache_dir, f)
        if (legacy and f.startswith("shape_") and f.endswith(".ttl")) or now - os.path.getmtime(p) > days * 86400:
            os.remove(p); removed += 1
        else:
            kept += 1
    return removed, kept


def cmd_prune(args):
    days, pos, i, legacy = 14.0, [], 0, False
    while i < len(args):
        if args[i] == "--days":
            days = float(args[i + 1]); i += 2
        elif args[i] == "--legacy":
            legacy = True; i += 1
        else:
            pos.append(args[i]); i += 1
    d = pos[0] if pos else os.environ.get("BACKLOG_VALIDATE_MEMO_DIR") or os.path.join(os.environ.get("HOME", "/tmp"), ".backlog_validate_memo")
    if not os.path.isdir(d):
        die("no cache folder at %s" % d)
    r, k = prune_cache(d, days, legacy=legacy)
    print("pruned %s: %d removed, %d kept (older than %g days)" % (d, r, k, days))



def gate_failures(text):
    """The lines of a gate log that mean the gate failed. The drift section is dropped (a pending version always fails it); a line that only reports
    a count of zero failures is not a failure."""
    text = re.sub(r"(?ms)^== Distribution-drift gate.*?(?=^== |\Z)", "", text)
    return [l for l in text.splitlines() if re.search(r"FAILED|VERDICT *: *FAIL|ABORT", l) and not re.search(r"FAILED\s*:\s*0\s*$", l)]


def cmd_release(args, only_publish=False):
    dry, limit, pos, i, deletes, stage = False, None, [], 0, [], False
    while i < len(args):
        if args[i] == "--delete":
            deletes.append(args[i + 1]); i += 2
        elif args[i] == "--dry-run":
            dry = True; i += 1
        elif args[i] == "--stage":
            stage = True; i += 1
        elif args[i] == "--cold":
            os.environ["BACKLOG_COLD"] = "1"; i += 1
        elif args[i] == "--step-timeout":
            limit = int(args[i + 1]); i += 2
        else:
            pos.append(args[i]); i += 1
    if len(pos) != 1 or not re.fullmatch(r"\d+\.\d+\.\d+", pos[0]):
        die("usage: release VERSION [--dry-run] [--cold] [--stage] [--step-timeout S]")
    v = pos[0]
    work = os.environ.get("BRSF_WORK", "/tmp/brsf_release")
    pubcopy = os.environ.get("BRSF_PUBCOPY", "/home/claude/pubcopy")
    pubdir = os.environ.get("BRSF_PUBLISHER_DIR", os.path.join(REPO, "repo-tooling"))
    publisher = newest(os.path.join(pubdir, "oe_publish_v*.sh"))
    cl, err = (None, None) if only_publish else changelog_entry_ok(v)
    if err:
        die(err)
    gate = newest(os.path.join(HERE, "backlog_gate_v*.sh"))
    plan = ["backup", "VERSION.txt", "manifest", "gate", "public copy", "public push", "publisher", "tag check"]
    if only_publish:
        plan = ["publisher", "tag check"]
    print("release %s of %s: %s" % (v, PKGNAME, " -> ".join(plan)))
    if dry:
        print("dry run: gate=%s publisher=%s pubcopy=%s; nothing run" % (os.path.basename(gate or "MISSING"), os.path.basename(publisher or "MISSING"), pubcopy))
        sys.exit(0 if gate and publisher else 2)
    if not publisher:
        die("no oe_publish_v*.sh in %s (set BRSF_PUBLISHER_DIR)" % pubdir)
    os.makedirs(work, exist_ok=True)
    st = Steps(limit or 600)
    gate_secs = None
    if not only_publish:
        bad = preflight(v)
        if bad:
            die("preflight refuses before the gate: " + " | ".join(bad)[:400], 6)
        print("  preflight: GO")
        if stage:
            lf = os.path.join(PKG, LIGHT_LOG)
            why = stage_refusal(changed_since_published(), open(lf, encoding="utf-8").read() if os.path.exists(lf) else "")
            if why:
                die("stage release refused: " + why, 6)
            os.environ["BACKLOG_GATE_LIGHT"] = "1"
            print("  stage release: the light gate runs; every stage keeps its own commit", flush=True)
        record_kind(v, "stage" if stage else "full")
    P = PKG
    if not only_publish:
        with tarfile.open(os.path.join(work, "pkg_%s.tgz" % v), "w:gz") as tf:
            tf.add(P, arcname=PKGNAME)
        open(os.path.join(P, "VERSION.txt"), "w").write(v + "\n")
        clean_bytecode(P)
        ensure_stamps(P)
        mf = newest(os.path.join(HERE, "build_manifest_v*.py"))
        p = st.run("manifest", [sys.executable, mf], cwd=P, capture_output=True, text=True)
        print("  " + (p.stdout.strip().splitlines() or [""])[-1])
        glog = os.path.join(work, "gate_%s.log" % v)
        print("step: gate (the long step)", flush=True); tg = time.time()
        secs = timed_gate(["bash", gate], glog, limit or 3600, P)
        gate_secs = time.time() - tg
        print("  gate (the long step): %.0f s; slowest sections: %s" % (time.time() - tg, "; ".join("%.0fs %s" % (a, b[:40]) for a, b in secs[:5])), flush=True)
        text = open(glog, encoding="utf-8", errors="replace").read()
        bad = gate_failures(text)
        if bad:
            die("the gate fails (other than the drift check a pending version always shows): " + bad[0][:160] + "  (log %s)" % glog)
        # v1.3.3 (G126): the gate passed whole, so the keys of the steps it ran or replayed are written into the package, where a later session or a fresh container
        # honours them (backlog_merkle_cache check). The manifest is rebuilt because the package now holds the file.
        merkle = newest(os.path.join(HERE, "backlog_merkle_cache_v*.py"))
        memo = os.environ.get("BACKLOG_VALIDATE_MEMO_DIR") or os.path.join(os.environ.get("HOME", "/tmp"), ".backlog_validate_memo")
        gt, gn = write_gate_times(P, v, glog)
        print("  gate times: %d rows kept in %s" % (gn, os.path.relpath(gt, P)), flush=True)
        ps = os.path.join(P, "06-package-provenance", "PROOF_STAMPS.json")
        if True:
            p = st.run("proof stamps", [sys.executable, merkle, "export", memo, ps, "package=" + v, "gate=" + os.path.basename(gate)], capture_output=True, text=True)
            print("  " + (p.stdout.strip().splitlines() or [""])[-1])
            pinp = newest(os.path.join(HERE, "backlog_probe_inputs_v*.py"))
            pi = os.path.join(P, "06-package-provenance", "PROBE_INPUTS.json")
            p = st.run("probe inputs", [sys.executable, pinp, "export", memo, pi], capture_output=True, text=True)
            print("  " + (p.stdout.strip().splitlines() or [""])[-1])
            p = st.run("manifest (with the stamps)", [sys.executable, mf], cwd=P, capture_output=True, text=True)
            print("  " + (p.stdout.strip().splitlines() or [""])[-1])
        clean_bytecode(P)
        derive = newest(os.path.join(HERE, "make_public_distribution_v*.py"))
        pd = os.path.join(work, "pd"); shutil.rmtree(pd, ignore_errors=True)
        st.run("public derivation", [sys.executable, derive, P, pd], capture_output=True)
        if not os.path.exists(os.path.join(pd, "VERSION.txt")):
            die("the public derivation produced nothing", 5)
        subprocess.run(["git", "fetch", "-q"], cwd=pubcopy); subprocess.run(["git", "reset", "-q", "--hard", "origin/main"], cwd=pubcopy)
        keep = public_keep(pd, pubcopy)
        for e in os.listdir(pubcopy):
            if e != ".git":
                q = os.path.join(pubcopy, e); shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
        shutil.copytree(pd, pubcopy, dirs_exist_ok=True)
        for f, b in keep.items():
            open(os.path.join(pubcopy, f), "wb").write(b)
        drift = newest(os.path.join(HERE, "backlog_distribution_drift_check_v*.py"))
        p = st.run("drift check against the new public copy", [sys.executable, drift, P, pubcopy], capture_output=True, text=True)
        print("  " + (p.stdout.strip().splitlines() or [""])[-1])
        msg = "%s v%s public distribution (derived by make_public_distribution)" % (PKGNAME, v)
        if os.environ.get("RELEASE_COMMIT_TRAILER"):
            msg += "\n\n" + os.environ["RELEASE_COMMIT_TRAILER"]
        subprocess.run(["git", "add", "-A"], cwd=pubcopy)
        subprocess.run(["git", "commit", "-q", "-m", msg], cwd=pubcopy)
        rc, n = push_retry(pubcopy)
        if rc:
            die("the public copy could not be pushed (see above); fix the cause, then run: republish %s" % v, 5)
        clean_bytecode(P)
    arr = inbox_arrivals()
    if arr:
        die("handover(s) arrived on origin during the release: %s. Disposition them, then run: republish %s (the gate is not run again for an inbox-only change)" % (", ".join(os.path.basename(a) for a in arr), v), 6)
    if only_publish:
        mf = newest(os.path.join(HERE, "build_manifest_v*.py"))
        st.run("manifest", [sys.executable, mf], cwd=P, capture_output=True, text=True)
    pw = os.path.join(work, "pub"); os.makedirs(pw, exist_ok=True)
    if gate_secs is not None:
        clean_bytecode(P)
        print("  gate receipt: %s" % ("written, the publisher reuses the gate's pass" if write_receipt(P, pubdir, gate_secs) else "not written, the publisher runs its gates"), flush=True)
    plog = os.path.join(work, "pub_%s.log" % v)
    env = dict(os.environ, OE_SESSION=os.environ.get("OE_SESSION", "brsf-session"))
    clean_bytecode(P)
    cmd = ["bash", publisher, os.environ.get("GH_TOKEN", ""), P, PKGNAME] + deletion_args(deletes, work)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        with open(plog, "w") as fh:
            st.run("publisher", cmd, limit=limit or 3600, cwd=pw, env=env, stdout=fh, stderr=subprocess.STDOUT)
    finally:
        clean_bytecode(P)
        try: os.remove(receipt_path(P))
        except OSError: pass
    ptext = open(plog, encoding="utf-8", errors="replace").read()
    print("  " + " | ".join(ptext.strip().splitlines()[-3:])[:300])
    if not re.search(r"^published:", ptext, re.M):
        die("NOT PUBLISHED (the working tree is left untouched; log %s)" % plog, 4)
    subprocess.run(["git", "fetch", "-q", "origin"], cwd=REPO); subprocess.run(["git", "reset", "-q", "--hard", "origin/main"], cwd=REPO)
    tag = "refs/tags/%s-v%s" % (PKGNAME, v); seen = ""
    for _ in range(6):
        seen = subprocess.run(["git", "ls-remote", "--tags", "origin", tag], cwd=REPO, capture_output=True, text=True).stdout.strip()
        if seen:
            break
        time.sleep(10)
    print("release %s: published; tag %s; total %.0f s" % (v, "present" if seen else "NOT YET on the remote (the workflow makes it)", time.time() - st.total))


def main(argv):
    if not argv:
        print(__doc__); return 1
    c, a = argv[0], argv[1:]
    if c == "bump-data": cmd_bump_data(a)
    elif c == "bump": cmd_bump(a)
    elif c == "roll": cmd_roll(a)
    elif c == "clean-bytecode": print("removed %d __pycache__ folder(s)" % clean_bytecode(a[0] if a else PKG))
    elif c == "push-retry": cmd_push_retry(a)
    elif c == "prune-cache": cmd_prune(a)
    elif c == "preflight": cmd_preflight(a)
    elif c == "last-release": cmd_last_release(a)
    elif c == "release": cmd_release(a)
    elif c == "republish": cmd_release(a, only_publish=True)
    else: print(__doc__); return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
