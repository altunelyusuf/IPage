# Box 1, story D1 — verification report

Lineage 4 (Governance), box 1. Verification task of story D1. Written 2026-12-01, inside box 1 (opened 05:50:16 UTC), after the build commit.

**Criterion (AC4_D1).** The framework's hand-over log shows IPage's hand-over on closing an epic settled by the ruling that answers it (G228). IPage's pending folder no longer holds a copy. IPage's hand-over log says the copy was retired and why. This report records all three, citing the delivered hand-over by its content hash.

| # | Check | Result |
|---|---|---|
| 1 | The framework's log (`backlog-roadmap-framework/07-handover-inbox/HANDOVER_LOG.md`) has a row for `HANDOVER_ipage_to_backlog-roadmap-framework_epic-closure-cascade_v1_0_0.md` | yes, 2026-11-14: "accepted \| settled by G228 (5.5.12); delivered for the record" |
| 2 | The delivered hand-over sits in the framework's accepted folder | yes; sha256 `23f885a988a85489d44ba97050ebc132a8f1a29be26867a1037468b7e0acf8dd` |
| 3 | IPage's pending folder holds no copy | yes. `git rm` of `HANDOVER_to_BRSF_epic-closure-cascade_v1_0_0.md` (sha256 `7c4fbbef1609924c5e6f5f2a13a82a7c6ec86f7244316fa5cdc2aaa56286090f`, kept in git history). The folder is empty and absent from the tree, as IPage's deferred and rejected folders already are; senders create it when they deliver. |
| 4 | IPage's log has a row saying the copy was retired and why | yes, one row: "the IPage session (outgoing) \| retired \| 2026-12-01", naming the fallback filing of 2026-11-05, the delivered version and its settlement |
| 5 | Nothing of the framework was changed | yes: no commit in the framework's repository from this box |

Design followed: `05-lineage/box4_1_D1_design_v1_0_0.md`. Result: the criterion holds.

**Correction, 2026-12-01 (after the first independent review).** Check 3 above says the pending folder "is empty and absent from the tree ... senders create it when they deliver". That stopped being true with commit 0a216f2, which restored `07-handover-inbox/pending/` (with an empty `.gitkeep`). IPage's README documents the folder as where senders deliver, and a session may not leave another session to create IPage's folders. The criterion still holds: the pending folder holds no copy of the hand-over.
