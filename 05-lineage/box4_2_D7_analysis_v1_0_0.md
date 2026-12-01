# Box 2, story D7 (successor) — analysis

IPage, Lineage 4, box 2, analysis task of the story "The release gate refuses a Delivery lineage whose stage or ceremony is missing or out of order". Version 1.0.0, 2026-12-01.

**Question.** Why did the framework's order check (`backlog_lineage_order_check` 1.25.0, vendored framework 5.5.42) fail Lineage 4, and which recorded route answers it?

**Finding (box 8, carried into this story's grooming).** Two causes, both recorded on the bypass record of ruling IP-R16 as its root cause:
1. Lineage 4's stage outputs named the commit that closed them in words ("the commit that records this output …"). The order check reads a closing commit only as a commit hash or as the framework's own tag form, so it had no witness for them.
2. Lineage 4's epics and stories first appear in releases 1.16.0 and 1.17.0, before its Backlog stage output, recorded in 1.18.0. The order check reads a work item first seen before the Backlog output as a bypass of the chain.

**Routes considered.**
- Edit the stage outputs' commit text into hashes: refused. A published statement is appended to, never edited, and the edit would assert a history that git does not show.
- Ask the framework for an exception: not needed. The lineage has its own route.
- Record the bypass and restart the lineage from its Mission stage (the framework's LineageBypass and LineageRestart): chosen, ruling IP-R16 (Owner's answer "Restart from Mission"). The five stage outputs were rebuilt one per commit, each followed by a commit that records its closing hash. The earlier items are kept as items that came before the restarted chain.

**What the order check reads now** (run on the register at commit aa8c31b):

```
  Lineage04                ORDERED      outputs=5 items=73 backlog_output=9e40dd9 restart=e25c8cb
VERDICT     : PASS — every live lineage's chain is witnessed in order, or its order is unwitnessed and disclosed
```

The PLANNED_LATE lines it also prints (a story first seen before its planning event) are notes. They describe stories that were groomed before they were planned, which is the order the practice guide asks for, and they do not change the verdict.

**What the gate lacked before this box.** Release check 1.4.0, released in 1.19.6, did not run this check, so a later fault in the order would have passed a release, and no test showed that the check refuses a lineage out of order. The design answers both; step 8 of release check 1.5.0 carries it (commit 42bce0e).
