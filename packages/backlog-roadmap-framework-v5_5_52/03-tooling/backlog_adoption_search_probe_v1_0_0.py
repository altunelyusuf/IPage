#!/usr/bin/env python3
"""backlog_adoption_search_probe v1.0.0 -- proof that the lineage-order check finds the first commit of an adoption although one commit between the probes holds a register that does not parse
(found gating release 5.5.32: such a commit was read as "no adoption", so an adoption made at the opening looked late). A scratch repository holds seven commits of a register: no adoption,
no adoption, the adoption, a register that does not parse, then the adoption again three times. The first commit with the adoption is the third; the search must name it. Planted faults in a
copy of the check (an unparsable commit read as absent; read as present; the newest commit not skipped when unparsable) are caught. Exit 0 when every expectation holds."""
import glob, importlib.util, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
CHECK = sorted(glob.glob(os.path.join(HERE, "backlog_lineage_order_check_v*.py")), key=sv)[-1]
if sys.argv[1:] == ["--deps"]:
    print(CHECK); print(os.path.abspath(__file__)); sys.exit(0)
bad = []
def expect(n, ok):
    print(("PASS  " if ok else "FAIL  ") + n)
    if not ok: bad.append(n)
G = lambda root, *a: subprocess.run(["git", "-c", "user.email=p@p", "-c", "user.name=p", *a], cwd=root, capture_output=True, text=True, check=True).stdout.strip()
HEAD = "@prefix backlog: <http://example.org/backlog#> .\n@prefix x: <http://example.org/x#> .\nx:L a backlog:Lineage .\n"
ADOPT = "x:L backlog:adoptsRuleSet backlog:RS_D .\n"
STATES = (HEAD, HEAD + "x:M a backlog:Mission .\n", HEAD + ADOPT, "this is { not turtle\n", HEAD + ADOPT + "x:N a backlog:Goal .\n", HEAD + ADOPT + "x:O a backlog:Goal .\n", HEAD + ADOPT + "x:P a backlog:Goal .\n")
def scratch(last_broken=False, early=False):
    d = tempfile.mkdtemp(); G(d, "init", "-q"); os.makedirs(d + "/01-ontologies"); hs = []
    sts = list(STATES) + (["broken again {\n"] if last_broken else [])
    if early: sts = [HEAD, HEAD + "# 1\n", HEAD + "# 2\n", "broken {\n", HEAD + "# 4\n", HEAD + ADOPT, HEAD + ADOPT + "x:N a backlog:Goal .\n", HEAD + ADOPT + "x:O a backlog:Goal .\n"]
    for t in sts:
        open(d + "/01-ontologies/reg_v1_0_0.ttl", "w").write(t); G(d, "add", "-A"); G(d, "commit", "-q", "-m", "c"); hs.append(G(d, "rev-parse", "--short", "HEAD"))
    return d, hs
def first(path, root):
    spec = importlib.util.spec_from_file_location("ac_" + str(abs(hash(path))), path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    w = m.GitWitness(root, "01-ontologies", "HEAD"); w.reg_files = ["01-ontologies/reg_v1_0_0.ttl"]
    from rdflib import URIRef
    r = w.adoption_first(URIRef("http://example.org/x#L"), m.B.adoptsRuleSet, m.B.RS_D)
    return r[0] if r else None
def judge(path):
    d, hs = scratch(); d2, hs2 = scratch(last_broken=True); d3, hs3 = scratch(early=True)
    try: return (first(path, d) == hs[2], first(path, d2) == hs2[2], first(path, d3) == hs3[5])
    finally:
        import shutil; shutil.rmtree(d, ignore_errors=True); shutil.rmtree(d2, ignore_errors=True); shutil.rmtree(d3, ignore_errors=True)
a, b, c = judge(CHECK)
expect("the first commit with the adoption is named although a commit between the probes does not parse", a)
expect("it is named when the newest commit does not parse either", b)
expect("it is not named too early when the commit that does not parse comes before the adoption", c)
src = open(CHECK, encoding="utf-8").read()
MUT = (("an unparsable commit is read as without the adoption", "((str(lineage), str(prop), str(obj)) in got) if known else None", "((str(lineage), str(prop), str(obj)) in got)"),
       ("an unparsable commit is read as with the adoption", "((str(lineage), str(prop), str(obj)) in got) if known else None", "((str(lineage), str(prop), str(obj)) in got) if known else True"),
       ("the newest commit is probed even when it does not parse", "while hi >= 0 and present(hs[hi]) is None: hi -= 1", "pass"),
       ("probes between are not skipped when they do not parse", "while k < hi and present(hs[k]) is None: k += 1", "pass"))
for what, old, new in MUT:
    if old not in src: expect("mutant text found: " + what, False); continue
    with tempfile.TemporaryDirectory() as md:
        p = os.path.join(md, os.path.basename(CHECK)); open(p, "w", encoding="utf-8").write(src.replace(old, new, 1))
        try: caught = not all(judge(p))
        except Exception: caught = True
    expect("mutant caught: " + what, caught)
print("VERDICT   :", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
