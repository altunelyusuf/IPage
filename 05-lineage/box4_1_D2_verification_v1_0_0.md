# Box 1, story D2 — verification report

Lineage 4 (Governance), box 1. Verification task of story D2. Written 2026-12-01, inside box 1 (opened 05:50:16 UTC).

**Criterion (AC4_D2).** IPage's hand-over on the archive tool names the tool's two flaws with their evidence of 2026-11-08, and says the third was withdrawn. The framework's reply that built the fixes is accepted in IPage's inbox, with a log row saying how it was checked. This report records this, citing the hand-over and the reply by their content hashes.

The hand-over was delivered on 2026-11-10 and the reply accepted on 2026-11-16, both before this box. As the framework answered on point 5 (2026-11-17), they are this story's evidence; this report is the artifact made inside the box.

| # | Check | Result |
|---|---|---|
| 1 | The hand-over is in the framework's standard inbox | `backlog-roadmap-framework/07-handover-inbox/accepted/HANDOVER_ipage_to_backlog-roadmap-framework_archive-tool-flaws_v1_0_0.md`, sha256 `f54ae5abe4dc282de3ba04610fe40b73d9ec0f05521cdb5edf2a18b6741ccf6c` |
| 2 | It names two flaws with their evidence of 2026-11-08 | yes. Its title is "two flaws of the lineage archive tool, and one reported flaw withdrawn". Flaw 1: "It writes 'achieved' for an abandoned mission"; flaw 2: "It reads the register's header as text, in one exact form". The evidence is IPage's archiving of two lineages on 2026-11-08. |
| 3 | It says the third was withdrawn | yes, section 3: "Withdrawn: refusing a lineage whose items were still open", with a correction of 2026-11-10 on a line reference |
| 4 | The framework built the fixes | the framework's log, 2026-11-14: "accepted \| built in 5.5.17 (G235, archive tool 2.12.0, box 47)" |
| 5 | The framework's reply is accepted in IPage's inbox | `07-handover-inbox/accepted/RESPONSE_BRSF_to_IPage_archive-tool-flaws-fixed_v1_0_0.md`, sha256 `96b673e863c775c8103663907d36e87bc433f0bd2cdefd6e6cae74ff7e3e6826` |
| 6 | IPage's log row says how the reply was checked | yes, 2026-11-16: "Read in archive tool 2.12.0 (BRSF 5.5.20): the trigger text takes the mission's outcome ... move_header accepts a version line ending in a semicolon or a full stop ...". It also says the tool was not run, since IPage had no lineage to archive. |

Result: the criterion holds.
