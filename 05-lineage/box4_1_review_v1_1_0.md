# Box 1 of Lineage 4 — second independent review

- **Review started:** 2026-12-01T06:23:28Z (from `date -u +%FT%TZ`, run first)
- **Reviewer:** Claude Opus 5.5 (model id `claude-opus-5-5`). I built none of this box and I did not write the first review.
- **Brief followed:** `05-lineage/box4_1_brief_v1_1_0.txt`. Its sha256 is `19a38d5b…acc94`, the same as the plan digest in its frozen record (frozen 2026-12-01T06:23:17Z).
- **State reviewed:** branch `lineage4-work` at `146c692`. Nothing was committed after the freeze, and the working tree was clean when I started.
- **The state is the frozen one.** I recomputed the box tool's own `tree_digest` while leaving out the freeze record itself. It gives `4949189…d7164`, which is exactly the frozen tree digest.
- **Method:** I checked every claim myself.
  - Hashes: `sha256sum`.
  - Folders: `ls` and `git ls-tree`.
  - Commits: `git log`, `git show` and `git diff`.
  - Register and archive: rdflib.
  - Read-only runs of the framework's tools: pipeline verifier 1.15.0, validator 1.22.0 and archived digest check 1.1.0. I also called the box tool 3.11.0's own functions (`committed_lost`, `governed_changed`, `files_before`, `tree_digest`) on the live files.
  - IPage's release check, run without `--write-manifest`. I did not run IPage's measurement script.

---

## A. The repairs, defect by defect

| First review | What was done | What I saw | Status |
|---|---|---|---|
| **DEF-1**: seven committed measurement queries edited (`19eb609`) | Reverted in `ab57694` | The revert restores the seven `hasMeasurementQuery` values exactly. Since `6e4635e`, the register diff only adds lines. The box tool's `committed_lost(origin/main register, current register)` now returns **0**. | **Repaired** |
| **DEF-2**: the work changed after the brief was frozen | Reverted; a second brief was frozen at 06:23:17Z | No commit came after the freeze. The tree digest, without the freeze record, equals the frozen digest. | **Repaired** |
| **DEF-3**: unplanned work in the box, with no item | Reverted. `Imp_4_1` was raised as Decision waiting and owned by the Owner. Ruling IP-R12 (fix the measurement first) was replaced by IP-R13 (finish the sprint; record what is incomplete). | The stored queries are back to IPage's own script commands, as `Imp_4_1` states. The claim "planted facts moved it as defined" went out with the revert. Rewriting the queries as SPARQL is still undone and has no item yet. Under IP-R13 it is recorded at the close and processed in the retrospective. | **Carried to the retrospective** (acceptable under IP-R13) |
| **DEF-4**: the D5 report misreported the digest audit | Check 5 rewritten, with a dated correction note | I ran the verifier on the two files together. It parses both, finds 5 of 5 stage outputs, all reproducing, prints `VERDICT: PASS`, and exits 0. The correction note truthfully says what the first text claimed. | **Repaired** |
| **DEF-5**: false claim of a defect item for the Lineage 3 finding | Claim withdrawn in the report | The report now says "No defect item exists for it yet". That is true: the register has no Defect or ChangeRequest for it. The finding still stands: `backlog_archived_digest_check_v1_1_0.py` today still ends `Lineage03 reproduces under none of v1 to v5 … VERDICT: FAIL (1 new)` with exit 2, while IPage's release check passes it. | False claim **repaired**. The finding is **carried to the retrospective**. |
| **DEF-6**: IPage's inbox lost `pending/` | `07-handover-inbox/pending/.gitkeep` restored in `0a216f2` | The folder is in the tree (`git ls-tree` lists `pending/.gitkeep`) and holds no hand-over. **But the D1 report, the artifact of AC4_D1, still says the opposite** (see DEF-A). | Tree **repaired**; the claim in the report is **still standing** |

**The impediment `pcl:Imp_4_1`.**
- It is in the register once, with consistent records. It was raised at 06:12:23Z, of kind `Imp_DecisionWaiting`, with the Owner as its owner, and it impedes `It4_1`.
- It was resolved at 06:17:53Z by `Mth_AskOwnerOneQuestion`.
- Its statement discloses the reverted earlier attempt.
- The first `Imp_4_1` (raised at 06:05:32Z and "cleared" by `Mth_SatisfyInStep`) was removed by the revert. That is acceptable: it was never published, and the new statement tells its history.

**The rulings `pcl:Ruling_IP12` and `pcl:Ruling_IP13`.**
- Both are `GovernanceRuling`s with an identifier, a statement, a dated source quoting the Owner, and `enforcedByShape OwnerRulingDatedShape`. The validator reports no violation on them.
- IP-R13 says in its text that it replaces the order of IP-R12. No link records this (O-B).

---

## B. Stories against their acceptance criteria

### Story D1: retire IPage's copy of its hand-over on closing an epic. **PASS** (criterion holds), with a false claim left in its report (DEF-A)

- **The framework's log shows it settled.** Yes. `backlog-roadmap-framework/07-handover-inbox/HANDOVER_LOG.md` line 205 (2026-11-14) reads "accepted | settled by G228 (5.5.12); delivered for the record".
- **The delivered hand-over's hash.** The file in the framework's `accepted/` has sha256 `23f885a9…f8dd`, as cited.
- **No copy in IPage's pending folder.** Yes. `pending/` holds only `.gitkeep`. The removed copy, read at `1589a82`, has sha256 `7c4fbbef…090f`, as cited, and git keeps it.
- **IPage's log says the copy was retired, and why.** Yes. It is the last row of `07-handover-inbox/HANDOVER_LOG.md`.
- **Nothing of the framework was changed.** Yes. The framework's last commit is `1e035feb` (04:45:49Z), before the box opened at 05:50:16Z.
- **The report is in error on one point.** Check 3 still says the pending folder "is empty and absent from the tree … senders create it when they deliver". The folder is now in the tree, and the repair commit itself says senders deliver into it. See DEF-A.

### Story D2: the hand-over on the archive tool, and the framework's reply. **PASS**

- **The hand-over.** It is in the framework's `accepted/` with sha256 `f54ae5ab…cf6c`, as cited.
  - Its title reads "two flaws of the lineage archive tool, and one reported flaw withdrawn".
  - Sections 1 and 2 are the two flaws. Their evidence is IPage's archiving on 2026-11-08 (1.7.0 and 1.13.0).
  - Section 3 is "Withdrawn". There is a correction dated 2026-11-10.
- **The fixes were built.** The framework's log line 210 reads "built in 5.5.17 (G235, archive tool 2.12.0, box 47)".
- **The reply.** It is in IPage's `accepted/` with sha256 `96b673e8…6826`, as cited.
- **The log row says how the reply was checked.** IPage's log row 10 (2026-11-16) says how it was read in 2.12.0, and plainly that the tool was not run.

### Story D3: a profile naming its own page format. **PASS**

- **The hand-over is accepted and unchanged.** It is in `accepted/` with sha256 `8def225b…de12d`, the same as its pending form at `1589a82`.
- **The log row names the gap.** It names `Gap_PageOntology_ProfilePageFormat`.
- **The register holds the gap.** It is a `BlueprintGap` on `DomainEntity_PageOntology` / `Stage_ActiveUse`, and its reason cites the hand-over by name and hash, for "the Delivery lineage on profiles and page formats".
- **Nothing was built for it.** `git diff --stat IPage-v1.19.5 HEAD -- 01-ontologies 02-shacl-safeguards 08-default-format 06-page-measure` prints nothing.

### Story D4: a page's version follows the page. **PASS**

- **The hand-over is accepted and unchanged.** It is in `accepted/` with sha256 `96d71740…8f17`, the same as its pending form.
- **The log row names the gap.** It names `Gap_PageOntology_PageVersion`.
- **The register holds the gap.** Its reason cites the hand-over and its hash.
- **Nothing was built for it.** The diff is the same as for D3: it prints nothing.

### Story D5: Lineage 2 set down in the archive. **PASS**

- **The archive file.** sha256 `43a0c583…b070`, as cited. It was last changed in `de2a343` (2026-11-08).
- **In the archive.**
  - Lineage 2 is `LS_Abandoned` with `lineageArchived true`.
  - It has 14 items, 5 epics and 9 stories, all Cancelled.
  - `CR_ClosureMission`, "Closure report of Mission 1: replaced, nothing delivered", is `Cm_Cancelled`, and its `reportsCancelledItem` set equals those 14 exactly.
- **In the live register.** No subject belongs to Lineage 2. It carries only `archivalTrigger`, `archiveFile`, `archivedAt`, `hasLineageStatus LS_Archived`, `lineageArchived` and the correction comment.
- **The verifier, on the two files together.** I ran the command from the brief. Its output is "stage outputs recorded: 5 of 5 … Mission, Scope, Goal, Objective, Backlog reproduces … VERDICT: PASS", with exit 0. I checked in its source that it parses every file given.

---

## C. Definition of Done (pcl:DoD4)

I ran the seven query criteria with rdflib on the register as it stands. I ran them again on an in-memory copy in which the 5 stories and their 16 tasks are set to Done. That copy was not written anywhere.

| # | Criterion | Now | At the close (21 items Done) |
|---|---|---|---|
| 1 | Every Done item has evidence | holds | **would fail**: none of the 21 items has `hasEvidence` yet, and the query covers `ExecutionTask` too. The close must write evidence for all 21. |
| 2 | Every Done item names its verifier | holds | **would fail** for the same reason: no `verifiedBy` on any of the 21 yet |
| 3 | The verifier is not the builder | holds | holds only if `verifiedBy` names someone other than `Run_4_1_Builder`. Every task, the validation tasks included, has `responsible Run_4_1_Builder` (O-D). |
| 4 | Groomed before the box opened | holds | holds |
| 5 | A verification task and a validation task | holds | holds |
| 6 | The criterion names its artifact | holds | holds. All five `satisfiedByArtifact` files exist. |
| 7 | Not measured by IPage's own script | holds | holds. No `measuredWithTool` on AC4_D1 to AC4_D5. |
| 8 | The register validates with 0 violations | **holds** | Validator 1.22.0 with shapes 1.236.0 gives `0 Violation, 155 Warning, 0 Info` and `CONFORMANT`. |
| 9 | IPage's release check passes | **fails** | `RELEASE CHECK: FAIL` on two checks. (a) The manifest: normal before a release rewrites it. (b) **New since the first review: "one live version of every versioned file — 05-lineage: box4_1_brief_v1_0_0.txt, box4_1_brief_v1_1_0.txt".** This review (`box4_1_review_v1_1_0.md` beside `_v1_0_0.md`) adds a second pair. Rewriting the manifest does not clear this check. See DEF-B. |

Criteria 8 and 9 still carry `hasCriterionStatus Holds` from the 2026-11-17 runs (first review, O-9; still open).

---

## D. The seven objective readings (own observation, as the state stands now)

| Objective | Reading | What I observed |
|---|---|---|
| `pcl:Obj4_H_Archive`: the hand-over on the archive tool's flaws not yet in the framework's inbox (unit: hand-over) | **0** | It is in `backlog-roadmap-framework/07-handover-inbox/accepted/` (sha256 `f54ae5ab…cf6c`), and the framework's log line 210 records it accepted. |
| `pcl:Obj4_H_Epic`: the hand-over on closing an epic not yet in the framework's inbox, or a copy left in IPage's pending (unit: hand-over) | **0** | The delivered version is in the framework's `accepted/` (log line 205). IPage's `pending/` holds only `.gitkeep`. |
| `pcl:Obj4_H_PageVersion`: the hand-over on a page's version still pending in IPage's inbox (unit: hand-over) | **0** | It is in IPage's `accepted/`, not in `pending/`. |
| `pcl:Obj4_H_ProfileFormat`: the hand-over on a profile's own page format still pending in IPage's inbox (unit: hand-over) | **0** | It is in IPage's `accepted/`, not in `pending/`. |
| `pcl:Obj4_Handovers`: hand-overs not settled in their own recipient's inbox (unit: hand-over; derived from the four above, baseline 4) | **0** | It is the sum of the four readings above. Both `pending/` folders hold no hand-over (IPage: `.gitkeep`; framework: `README.md`). Outside these four, three later IPage hand-overs sit *deferred* in the framework's inbox (O-F). |
| `pcl:Obj4_Lifecycle`: concluded lineages still held in the live register, plus Lineage 2 if not set down (unit: lineage) | **0** | The live register has 3 lineage statuses: Lineage02 `LS_Archived` (archived), Lineage03 `LS_Archived` (archived), Lineage04 `LS_InProgress`. No concluded lineage is live, and Lineage 2 is set down (story D5). |
| `pcl:Obj4_Mission`: deliverables of the Governance lineage's scope not met (unit: deliverable) | **14** | There are 19 `ScopeDeliverable`s belonging to `Lineage04`. Del4_D1 to D5 count as met, because my checks of their stories' criteria pass. Del4_D6 to D19 are not met, and every story serving them is Proposed. Examples: no lineage at Opened is queued (D6, D8); IPage's release check runs no order check, release-item check or monitor (D7, D10, D12); there are no packages or deployments of a Delivery lineage (D13, D19). I did not count the deliverables worded as "every … of a Delivery lineage" as met just because no Delivery lineage exists yet. |

---

## E. Defects

**DEF-A. A false claim stands in the D1 report, the artifact named by AC4_D1.**
- `05-lineage/box4_1_D1_verification_v1_0_0.md`, check 3, says: "The folder is empty and absent from the tree, as IPage's deferred and rejected folders already are; senders create it when they deliver."
- Since `0a216f2`, `07-handover-inbox/pending/.gitkeep` is in the tree. That commit's own message says senders deliver into this folder (the README). The first review's DEF-6 found the reasoning "senders create it" wrong, because it has another session create IPage's structure.
- The D5 report received a dated correction note after the first review. The D1 report did not.
- The criterion itself still holds: no copy is in pending.
- **Remedy:** append a dated correction to the D1 report, as was done for D5.

**DEF-B. DoD4_9 cannot pass on the release as the tree stands.**
- IPage's release check fails "one live version of every versioned file" on `box4_1_brief_v1_0_0.txt` and `box4_1_brief_v1_1_0.txt`. The two reviews `box4_1_review_v1_0_0.md` and `_v1_1_0.md` will fail it too.
- Writing the manifest does not clear this check.
- **Remedy:** before the release, decide a naming or archiving for second briefs and reviews. One option is distinct stems, such as `box4_1_brief2_…`. Another is moving the superseded versions out of `05-lineage/`. In either case, the frozen records the close reads must still resolve. This is a finding with a remedy; under IP-R13 it can be carried.

**Still carried from the first review (no item exists yet; acceptable under IP-R13 if recorded at the close):**
- **DEF-3:** rewrite the seven objective queries as SPARQL.
- **DEF-5's finding:** IPage's release check audits Lineage 3's digests with IPage's own script, which passes it, while the framework's check fails it.

## F. Observations

**O-A. Two of the first review's predictions still hold for the close.**
1. `files_before(governed_changed, 05:50:16Z)` still returns the two hand-overs moved with `git mv`, which kept their 2026-11-10 dates. So the close will refuse with "governed files changed before the box was opened". This is a false positive of the tool (first review, O-1). Do not change the file dates to get past it.
2. The close will record `agsys:placeUnchanged false`.
   - The cause is not a change to the work. IPage keeps its briefs, freeze records and reviews in `05-lineage/box4_*`, and the tool's `tree_digest` exempts only `06-package-provenance/reviews/`.
   - My recomputation shows the work is exactly as frozen.
   - Record this beside the close, or raise it with the framework, your own layout choice stated first.

**O-B. Neither ruling, nor the impediment, links to the other records.**
- IP-R13 replaces IP-R12 in its text only. The framework's `supersedesRule` and `supersededBy` do not apply to a `GovernanceRuling`.
- `Imp_4_1` names no ruling that cleared it.
- IP-R12's source says "about 09:20 Istanbul", but the impediment it cleared is marked resolved at 09:17:53 Istanbul (06:17:53Z).

**O-C.** `pcl:Lineage04 governsWorkPath` still omits `07-handover-inbox/pending/**` (first review, O-2). The restore commit `0a216f2` names no Work-Item, so this repair was done outside any item. The revert and the two ruling commits also carry no Work-Item. That is allowed for the register, but nothing links the repairs to an item. The retrospective should record them.

**O-D.** All 16 tasks, the 5 validation tasks included, have `responsible pcl:Run_4_1_Builder` (first review, O-4). DoD4_5's comment says validation is by someone other than the builder. At the close, record the independent reviewer as the validator.

**O-E.** The validator's warnings on this box's own items are still unanswered (first review, O-3):
- G136: 16 tasks have a start and no executor brief.
- GroomingToExecutionShape: D2 to D5.

**O-F.** Three IPage hand-overs to the framework sit in its `deferred/`: `governance-objective-stage-experience`, `groomed-epic-score-owner-proposal` and `seven-points-found-preparing-box-1_v1_1_0`. They are not among Obj4_Handovers' four, so the reading is 0. The objective's label, "hand-overs not settled", is wider than what it counts.

**O-G.** The label of `Del4_D2` still says "naming the archive tool's **three** flaws". The corrected hand-over names two flaws and withdraws the third, and AC4_D2 is worded that way. The deliverable's wording was not brought in line.

**O-H.** The register changed in this box but keeps `v0_74_0` and `owl:versionInfo "0.74.0"` (first review, O-10). Its version must be raised at the release.

---

## Verdict: **NOT CLOSEABLE**

- **All five stories meet their acceptance criteria:** D1, D2, D3, D4 and D5 PASS. The repairs of DEF-1, DEF-2, DEF-4 and DEF-5's false claim hold. DEF-6 is repaired in the tree.
- **One false claim still stands (DEF-A).** The D1 verification report says the pending folder is absent and that senders create it. Under IP-R13 a box is closeable only when no false claim stands.
- **The remedy is small:** a dated correction note in the D1 report. The box is then closeable.
- **Carried to the retrospective, under IP-R13:** DEF-B (DoD4_9's one-live-version check), the SPARQL rewrite (DEF-3), the Lineage 3 digest finding (DEF-5), and O-A to O-H.
