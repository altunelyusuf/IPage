# Box 2, story D7 (successor) — design

IPage, Lineage 4, box 2, design task of the story "The release gate refuses a Delivery lineage whose stage or ceremony is missing or out of order". Version 1.0.0, 2026-12-01.

**Concern: interface.** IPage's release check calls a framework tool. It does not copy or re-implement the tool's rules.

**Step 8 of the release check (`03-tooling/release_check_v1_5_0.py`).**
1. It runs the vendored order check on the register: `backlog_lineage_order_check REGISTER`. The step passes only when the tool exits 0, and the tool's VERDICT line is printed with the result.
2. It runs the same tool on the planted probe: `backlog_lineage_order_check 05-lineage/probes/probe_D7_v*.ttl --witness 05-lineage/probes/probe_D7_witness_v*.json`, taking the newest version of each file. The step passes only when the tool exits 2, its refusal. A probe file that is missing makes the step fail.

**The probe.** `probe_D7_v1_0_0.ttl` holds one lineage with its mission, five stage outputs (Mission, Scope, Goal, Objective, Backlog) and one story. The witness file `probe_D7_witness_v1_0_0.json` gives each record a commit and a time. The Backlog output is placed at commit c4 and the Objective output at c5, so the Backlog stage closes before the Objective stage it consumes. A witness file is used because the probe needs no git history of its own. The order check offers `--witness` for fixtures of this kind.

**Why the probe runs at every release.** Box 8's finding was that a gate objective read as met from a Done story is never checked again. Because the probe runs inside the release check, every release shows again that the order check still refuses this fault.

**The record that makes Lineage 4 readable.** No new record is needed: the bypass and restart of ruling IP-R16, with closing commits recorded as hashes, already let the check read Lineage 4 as ordered (analysis).

**What moves.** The objective A_Phases counts how many of three deliverables are not yet met: this story's (the order check refusing a planted fault), closing by the Definition of Done, and the sprint review with carry-over. Its stored query is read by the framework's measurement runner, and it falls by one when this story is Done.
