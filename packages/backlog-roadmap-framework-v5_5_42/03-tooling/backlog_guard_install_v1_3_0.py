#!/usr/bin/env python3
"""backlog_guard_install v1.2.0 -- put the work guard in the path of the act, in one command (ruling G101).

  backlog_guard_install_v1_3_0.py REPO --tooling-dir DIR --register FILE                                    (the register decides: ruling G258, the convention of a new lineage)
  backlog_guard_install_v1_3_0.py REPO --tooling-dir DIR --register FILE --lineage NAME --work-path GLOB [...]   (the earlier way: one named lineage and its folders)
  v1.3.0: with no --lineage and no --work-path the configuration names neither; the guard reads the lineages and the paths they govern from the register
  (backlog:governsWorkPath on each lineage), so nothing has to be changed when a lineage ends and the next one starts.
                                       [--exempt-path GLOB ...]

  REPO         the consumer repository (a git work tree)
  --tooling-dir  where the framework's tools are vendored INSIDE the repo (relative), e.g.
               packages/backlog-roadmap-framework-v1_331_0/03-tooling
  Writes (idempotent; existing content is merged, never replaced):
    .backlog-guard.json                      the configuration, with governed_from = the current commit
    .githooks/commit-msg, .githooks/pre-push git hooks (+ git config core.hooksPath .githooks)
    .claude/settings.json                    SessionStart and PreToolUse hooks added beside whatever is there
    .github/workflows/backlog-work-guard.yml the CI range check: the layer `--no-verify` cannot skip
  v1.2.0 (G248): the arming is committed in ONE commit that carries `Guard-Install: first installation` (the work guard accepts the first installation of the configuration with the guard's own
  files), and the installer prints that command; a work path that matches no tracked file is reported as a warning, which the guard also treats as a warning until the lineage is ready.
  Four layers, because each one alone has been argued past: the session sees the rule at start (SessionStart), edits
  to governed paths stop before they happen (PreToolUse), a commit without a ready Work-Item stops (commit-msg, pre-push),
  and a pull request or push that contains one fails (CI). Mark the CI job as a required status check in the host.
"""
import json, os, stat, subprocess, sys

COMMIT_MSG = """#!/bin/sh
# installed by backlog_guard_install: a commit that changes governed work must name a ready Work-Item.
exec python3 "$(git rev-parse --show-toplevel)/{tools}/{guard}" commit-msg "$1"
"""
PRE_PUSH = """#!/bin/sh
# installed by backlog_guard_install: no push of a range containing work outside the register.
TOP="$(git rev-parse --show-toplevel)"
ZERO=0000000000000000000000000000000000000000
while read lref lsha rref rsha; do
  [ "$lsha" = "$ZERO" ] && continue
  if [ "$rsha" = "$ZERO" ]; then base="$(git merge-base "$lsha" origin/main 2>/dev/null || git merge-base "$lsha" origin/master 2>/dev/null || echo)"; else base="$rsha"; fi
  if [ -z "$base" ]; then rng="$lsha"; else rng="$base..$lsha"; fi
  python3 "$TOP/{tools}/{guard}" range "$rng" || exit 1
done
exit 0
"""
WORKFLOW = """name: Backlog work guard
# Every commit that changes governed work must name a ready Work-Item. Mark this job as a required status check.
on:
  pull_request:
  push:
jobs:
  guard:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout with full history
        run: |
          git clone --no-checkout "https://x-access-token:${{{{ github.token }}}}@github.com/${{{{ github.repository }}}}.git" repo
          cd repo && git fetch origin "${{{{ github.sha }}}}" && git checkout --detach "${{{{ github.sha }}}}" && git fetch --unshallow origin 2>/dev/null || true
      - name: Install rdflib
        run: pip install rdflib
      - name: Work guard over the commits this event brings
        working-directory: repo
        run: |
          if [ "${{{{ github.event_name }}}}" = "pull_request" ]; then RANGE="${{{{ github.event.pull_request.base.sha }}}}..${{{{ github.sha }}}}"
          else RANGE="${{{{ github.event.before }}}}..${{{{ github.sha }}}}"; fi
          case "$RANGE" in 000000*) RANGE="${{{{ github.sha }}}}";; esac
          # v1.1.0 (G119): the guard that judges a range is the one that was in the repository BEFORE it, so a commit that
          # edits the vendored tools cannot judge itself. A range that installs the guard is judged by the tip's.
          BASE="${{RANGE%%..*}}"; TOOL="{tools}/{guard}"
          if [ "$BASE" != "$RANGE" ] && git cat-file -e "$BASE:{tools}/{guard}" 2>/dev/null; then
            mkdir -p ../guardbase && git archive "$BASE" {tools} | tar -x -C ../guardbase && TOOL="../guardbase/{tools}/{guard}"
          fi
          python3 "$TOOL" --config .backlog-guard.json range "$RANGE"
"""


def newest(repo, tools, stem):
    import glob, re
    c = [f for f in glob.glob(os.path.join(repo, tools, stem + "_v*.py")) if "probe" not in os.path.basename(f)]
    c.sort(key=lambda q: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", q)[0]])
    return os.path.basename(c[-1]) if c else None


def merge_hooks(path, tools, hook):
    cur = json.load(open(path)) if os.path.exists(path) else {}
    hooks = cur.setdefault("hooks", {})
    cmd = f'python3 "$CLAUDE_PROJECT_DIR/{tools}/{hook}"'
    want = {"SessionStart": {"matcher": "", "hooks": [{"type": "command", "command": cmd}]},
            "PreToolUse": {"matcher": "Edit|Write|MultiEdit|NotebookEdit|Bash", "hooks": [{"type": "command", "command": cmd}]}}
    for ev, entry in want.items():
        lst = hooks.setdefault(ev, [])
        if not any("backlog_guard_claude_hook" in h.get("command", "") for e in lst for h in e.get("hooks", [])):
            lst.append(entry)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(cur, open(path, "w"), indent=2)


def main(a):
    def opt(n, multi=False):
        v = [a[i + 1] for i, x in enumerate(a) if x == n]
        return v if multi else (v[0] if v else None)
    if not a or a[0].startswith("--"):
        print(__doc__); return 1
    repo = os.path.abspath(a[0])
    tools = (opt("--tooling-dir") or "").strip("/")
    reg, lin, work, ex = opt("--register", True), opt("--lineage"), opt("--work-path", True), opt("--exempt-path", True)
    if not (tools and reg) or bool(lin) != bool(work):
        print(__doc__); return 1
    guard, hook = newest(repo, tools, "backlog_work_guard"), newest(repo, tools, "backlog_guard_claude_hook")
    if not guard or not hook:
        print(f"the tools are not vendored at {tools}: backlog_work_guard_v*.py or backlog_guard_claude_hook_v*.py is not there"); return 1
    for r in reg:
        if not os.path.isfile(os.path.join(repo, r)):
            print(f"register not found: {r}"); return 1
    head = subprocess.run(["git", "-C", repo, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    cfgp = os.path.join(repo, ".backlog-guard.json")
    cfg = json.load(open(cfgp)) if os.path.exists(cfgp) else {}
    cfg.update({"register": reg, "exempt_paths": ex or cfg.get("exempt_paths", [])})
    if lin:
        cfg.update({"active_lineage": lin, "work_paths": work})
    else:
        cfg.pop("active_lineage", None); cfg.pop("work_paths", None)
    cfg.setdefault("governed_from", head)
    # v1.1.0 (G119): the guard's own files are always governed work and no exempt path releases them.
    cfg["tooling_dir"] = tools
    cfg["protected_paths"] = [".backlog-guard.json", ".githooks/**", ".claude/settings.json", ".github/workflows/backlog-work-guard.yml", tools + "/**"]
    json.dump(cfg, open(cfgp, "w"), indent=2)
    for name, body in (("commit-msg", COMMIT_MSG), ("pre-push", PRE_PUSH)):
        p = os.path.join(repo, ".githooks", name)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(body.format(tools=tools, guard=guard))
        os.chmod(p, os.stat(p).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    subprocess.run(["git", "-C", repo, "config", "core.hooksPath", ".githooks"], check=True)
    merge_hooks(os.path.join(repo, ".claude", "settings.json"), tools, hook)
    wf = os.path.join(repo, ".github", "workflows", "backlog-work-guard.yml")
    os.makedirs(os.path.dirname(wf), exist_ok=True)
    open(wf, "w").write(WORKFLOW.format(tools=tools, guard=guard))
    print(f"installed: .backlog-guard.json (governed_from {cfg['governed_from'][:9]}), .githooks/, .claude/settings.json hooks, CI workflow")
    tracked = subprocess.run(["git", "-C", repo, "-c", "core.quotePath=false", "ls-files"], capture_output=True, text=True).stdout.splitlines()
    import re as _re
    for w in work:
        pat = "^" + _re.escape(w).replace(r"\*\*/", "(?:.*/)?").replace(r"\*\*", ".*").replace(r"\*", "[^/]*").replace(r"\?", "[^/]") + "$"
        if not any(_re.match(pat, x) for x in tracked):
            print(f"warning: the work path '{w}' matches no tracked file; the guard treats that as a warning until the lineage is ready")
    if not lin:
        print("the register decides: record on each lineage the paths it governs, for example  <lineage> backlog:governsWorkPath \"chapters/**\" .  (a commit of the register alone)")
    paths = " ".join([".backlog-guard.json", ".githooks", ".claude/settings.json", ".github/workflows/backlog-work-guard.yml", tools])
    print("next act: commit the arming in one commit that changes nothing else:")
    print(f'  git add {paths} && git commit -m "Install the work guard" -m "Guard-Install: first installation"')
    print("still owed by a person: mark the CI job 'Backlog work guard' as a required status check.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
