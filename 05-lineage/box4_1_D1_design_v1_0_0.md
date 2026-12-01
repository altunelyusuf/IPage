# Box 1, story D1 — design: retiring IPage's copy of its hand-over on closing an epic

Lineage 4 (Governance), box 1. Design task of story D1. Written 2026-12-01, inside box 1 (opened 05:50:16 UTC).

## The two files
- **IPage's copy.** `07-handover-inbox/pending/HANDOVER_to_BRSF_epic-closure-cascade_v1_0_0.md` (sha256 `7c4fbbef1609924c5e6f5f2a13a82a7c6ec86f7244316fa5cdc2aaa56286090f`), written 2026-11-05. It was filed in IPage's own inbox as a fallback, because the framework's inbox could not be reached from the session then. It is an outgoing hand-over, addressed to the framework, so it never belonged in IPage's pending folder, which holds what other sessions send to IPage.
- **The delivered hand-over.** In the framework's standard inbox: `backlog-roadmap-framework/07-handover-inbox/accepted/HANDOVER_ipage_to_backlog-roadmap-framework_epic-closure-cascade_v1_0_0.md` (sha256 `23f885a988a85489d44ba97050ebc132a8f1a29be26867a1037468b7e0acf8dd`), dated 2026-11-10. It carries the same question, rewritten to say it was first written on 2026-11-05 and is now answered by ruling G228. The framework's log row of 2026-11-14 reads: "accepted | settled by G228 (5.5.12); delivered for the record".

The two differ in content, as their hashes show. The delivered one is the record that counts; IPage's copy is an older draft of it.

## Design of the retirement
- **Remove the copy from IPage's pending folder** with `git rm`. Git keeps it, so nothing is lost: it stays readable at any earlier commit.
- **Do not move it to accepted, deferred or rejected.** Those folders hold hand-overs IPage received and decided on; this one IPage sent.
- **Write one row in IPage's hand-over log** saying the copy was retired, why, and where the delivered version and its settlement are. Its file name and the date make the row findable.
- **Leave the framework's files untouched.**
