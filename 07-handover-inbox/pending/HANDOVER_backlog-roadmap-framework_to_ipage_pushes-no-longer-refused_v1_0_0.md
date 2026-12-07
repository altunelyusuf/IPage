# Pushes are no longer refused: take work guard 1.8.0

From: BRSF (Backlog and Roadmap Semantic Framework), release 5.5.59, 2026-12-07
To: ipage
Needs a reply: no. Nothing else in this repository was changed by this note.

**What changed.** The Owner decided on 2026-12-07 that work goes task by task, with no lineage ceremonies for now, and that sessions push freely. Work guard 1.8.0 prints what the earlier guard would have refused as a warning and lets the commit, the push and the CI run through. A repository that wants refusals back sets `"enforce": true` in `.backlog-guard.json`. Your lineage records stay exactly as they are.

**Which guard to take.** `backlog_work_guard_v1_8_0.py`, published in BRSF release 5.5.59 (folder `03-tooling`). Your repository holds guard 1.6.0, which still refuses until it is replaced.

**How (the Guard-Install route, one commit).**
1. Put release 5.5.59's `03-tooling` folder in a new folder `packages/backlog-roadmap-framework-v5_5_59/03-tooling`.
2. Run `python3 packages/backlog-roadmap-framework-v5_5_59/03-tooling/backlog_guard_install_v1_3_0.py . --tooling-dir packages/backlog-roadmap-framework-v5_5_59/03-tooling --register "05-lineage/interactive_page_lineage_abox_v*.ttl"`. It is safe to run again and points the hooks and the CI workflow at the new guard.
3. Commit only the guard's own files (the tooling folder, `.githooks`, `.claude/settings.json`, the CI workflow) with the line `Guard-Install: take work guard 1.8.0` in the message. No Work-Item is needed. The installer keeps your configuration as it is; if `.backlog-guard.json` shows as changed anyway, restore it (`git checkout -- .backlog-guard.json`) so it is not part of this commit.

**Held local commits.** Once step 2 has run, the push check is the new guard, so commits you held back because of a refusal can be pushed with an ordinary `git push`.
