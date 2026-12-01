# Box 1 of Lineage 4 — independent review

- **Review started:** 2026-12-01T06:02:36Z (from `date -u +%FT%TZ`, run first)
- **Reviewer:** Claude Opus 5.5 (model id `claude-opus-5-5`). I did not build any of this box.
- **Brief followed:** `05-lineage/box4_1_brief_v1_0_0.txt`. Its sha256 is `909763115be744b7cddafc9b5604da50aa16a9830e646e86456757e9d66f6200`, the same as the frozen record (frozen 2026-12-01T06:02:18Z).
- **State reviewed:** branch `lineage4-work` at `6e4635e`, the state when the brief was frozen. The builder committed `19eb609` while this review was running: the commit time is 06:08:17Z and the register was written at 06:07:36Z. I review that commit too (see DEF-1 to DEF-3).
- **Method:** I checked every claim myself. Hashes with `sha256sum`. Folders with `ls` and `git ls-tree`. Commits with `git log` and `git show`. Register records with rdflib. The framework's own tools were run read-only: validator 1.22.0, archived digest check 1.1.0, close preview 1.0.0, and the box tool 3.11.0's `committed_lost`, `governed_changed` and `files_before` functions called on the live files. I also ran IPage's release check without `--write-manifest`, so it changes no file.

---

## A. Stories against their acceptance criteria

### Story D1: retire IPage's copy of its outgoing hand-over on closing an epic. **PASS**

| Claim in the report | What I saw |
|---|---|
| The framework's log shows the hand-over settled by G228 | Yes. `backlog-roadmap-framework/07-handover-inbox/HANDOVER_LOG.md` line 205, dated 2026-11-14, reads "accepted \| settled by G228 (5.5.12); delivered for the record". |
| The delivered hand-over has sha256 `23f885a9…f8dd` | Matches. |
| IPage's copy (sha256 `7c4fbbef…090f`) is gone from pending and kept in git history | Yes. `git show 1589a82:` of the copy gives `7c4fbbef…090f`. Commit `c3c8c07` deletes it. |
| IPage's log has a "retired" row that says why | Yes. It is the last row of `07-handover-inbox/HANDOVER_LOG.md`. |
| Nothing of the framework was changed | Yes. The framework's last commit is `1e035feb` at 04:45:49Z, before the box opened at 05:50:16Z. Its working tree is clean. |

The design decision was right. The copy was outgoing, so it does not belong in accepted, and the framework's files were not touched. One part was wrong: the pending folder now no longer exists at all (see DEF-6).

### Story D2: the hand-over on the archive tool, and the framework's reply. **PASS**

- The hand-over's sha256 is `f54ae5ab…cf6c` and the reply's is `96b673e8…6826`. Both match.
- The hand-over names two flaws: the title, and sections 1 and 2. The evidence is IPage's archiving of two lineages on 2026-11-08. Section 3 is "Withdrawn". There is a correction dated 2026-11-10.
- The framework's log, 2026-11-14 at line 210, reads "built in 5.5.17 (G235, archive tool 2.12.0, box 47)".
- The reply is in IPage's accepted folder. Its log row (2026-11-16) says how it was checked: it was read in tool 2.12.0, and it says plainly that the tool was not run.

All claims are true.

### Story D3: a profile naming its own page format. **PASS**

- The hand-over is in `accepted/` with sha256 `8def225b…de12d`. That is the same hash as the pending copy at `1589a82`, so the file is unchanged.
- The log row names `Gap_PageOntology_ProfilePageFormat`.
- The register holds that gap. Its reason names the hand-over and its hash.
- `git diff --stat IPage-v1.19.5 -- 01-ontologies 02-shacl-safeguards 08-default-format 06-page-measure` prints nothing. Across the whole tree, the box changed only `05-lineage/` and `07-handover-inbox/`.
- The analysis states the hand-over correctly. It was dated 2026-11-06, came from the rdodi-ecosystem session, and asks "nothing to be built from this filing alone". Its two open points are kept.

### Story D4: a page's version follows the page. **PASS**

- The hand-over's sha256 is `96d71740…8f17`, unchanged from its pending copy.
- The log row names `Gap_PageOntology_PageVersion`, and the register holds that gap with the hand-over's hash.
- No product file was changed (the same diff as D3).
- The analysis restates the four proposals and the point that is left open, matching the hand-over.

### Story D5: Lineage 2 set down in the archive. **FAIL**

Most of the report holds:
- The archive's sha256 is `43a0c583…b070`, which matches.
- In the archive, Lineage 2 is `LS_Abandoned` with `lineageArchived true`.
- It has 14 items (5 epics and 9 stories), all Cancelled. `CR_ClosureMission` has `hasClosureMark Cm_Cancelled` and names all 14 with `reportsCancelledItem`.
- The live register holds only the pointer statements and the correction comment. No item of Lineage 2 is live.

Two parts of the report do not hold:
- **The digest-audit part of the criterion is not shown as worded (DEF-4).** The criterion asks for the audit to pass "on the two read together", meaning the archive and the live register. The framework's check was run on the archive alone. That run ends `VERDICT: FAIL (1 new)` and exits 2. The report records a pass and leaves out the verdict. Lineage 2 does reproduce in the run (2 lineages, 1 reproducing, and the failing one is Lineage 3).
- **A false claim (DEF-5).** The report says the Lineage 3 finding has "its remedy carried as a defect item of Lineage 4". There is no such item in the register.

---

## B. Definition of Done (pcl:DoD4, criteria 1 to 9)

I ran each query with rdflib on the register at `6e4635e`, and again at `19eb609`. Every ASK query returned `false`, which is the expected result, on both states. Today that is partly because no item is Done yet.

| # | Criterion | Now | Once the stories are Done |
|---|---|---|---|
| 1 | Every Done item has evidence | holds (nothing is Done yet) | The close must add evidence to the 5 stories and to all **16 tasks**, because the query also covers `ExecutionTask`. The close preview for Story D1 also lists bridge-verified evidence (L2) and verified test or release evidence (L3). |
| 2 | Every Done item names its verifier | holds (nothing is Done yet) | All 21 items need `verifiedBy`. Rule G118 also asks for `overseenBy` and `approvedBy` (close preview, Story D1: 14 new violations owed). |
| 3 | The verifier is not the builder | holds | Every story and task has `responsible pcl:Run_4_1_Builder`, including the **validation** tasks. The ASK holds only if `verifiedBy` names someone else (O-4). |
| 4 | Groomed before the box opened | holds | It will hold. Refinements of 2026-11-17 and 2026-11-18 for It4_1 come before `iterationStart` 2026-12-01T05:50:16Z. |
| 5 | A verification task and a validation task | holds | It will hold. Each planning event produces both, for D1 to D5. |
| 6 | The criterion names its artifact | holds | It will hold. AC4_D1 to AC4_D5 each have `satisfiedByArtifact`. The files exist and were written 05:59:19Z to 06:01:35Z, inside the box. |
| 7 | Not measured by IPage's own script | holds | It will hold. AC4_D1 to AC4_D5 have no `measuredWithTool`. |
| 8 | The register validates with 0 violations | **holds** | Validator 1.22.0 with shapes 1.236.0 gives **0 Violation, 155 Warning**, both before and after `19eb609`. The recorded status is still the 2026-11-17 run (O-9). |
| 9 | IPage's release check passes | **fails today** | `RELEASE CHECK: FAIL`. The only failing check is the manifest (box files unlisted or changed), which is normal before a release rewrites it; every other check passes. It must be re-run on the release. See O-8 on its digest audit. |

---

## C. Decisions against the grooming

- **D3 and D4: recording the work as a coverage gap (`backlog:BlueprintGap`) is the right form.** The framework's own definition of the class is "an explicitly recorded absence: … no backlog coverage". Leaving `remediatedBy` empty is the framework's stated "recorded but unowned — a visible state". Lineage 4's exclusion `pcl:Ex4_Product` ("any change to the ontology, its shapes, the pages or the measurement") is cited correctly. The register has no Delivery lineage yet, so a gap is the right holding form. The tasks planned in Refine4_D3_1 and Refine4_D4_1 (analysis, build, verification, validation) were done. Details in O-5.
- **D1: the retirement form is right** (removed, not moved to accepted, framework untouched), but the folder it emptied disappeared from the tree (DEF-6). The tasks planned in Refine4_D1_1 (design, build, verification, validation) were done.
- **D2 and D5:** verification only, as groomed in Refine4_D2_2 and Refine4_D5_2.
- **Nothing the lineage excludes was changed by the five stories.** The ontology, shapes, pages and page measurement are untouched. Commit `19eb609` changed objective measurement queries in the register. That is not page measurement, but it is work no story of this box holds (DEF-3).

---

## D. Defects

**DEF-1. The rule that committed records are never edited was broken (commit `19eb609`).**
- Seven `backlog:hasMeasurementQuery` statements of the published register were replaced, not appended to: Obj4_H_Archive, Obj4_H_Epic, Obj4_H_PageVersion, Obj4_H_ProfileFormat, Obj4_Handovers, Obj4_Lifecycle and Obj4_Mission.
- I called the box tool's own `committed_lost(origin/main register, current register)` and it returns exactly these **7**. `hasMeasurementQuery` is not one of its exempt predicates.
- So `backlog_box_step close` will refuse: "statement(s) of the published register are gone or changed (a committed record is appended to, never edited)".

**DEF-2. The work changed after the brief was frozen and while the independent review was running.**
- The brief was frozen at 06:02:18Z and this review started at 06:02:36Z. The register was then written at 06:07:36Z and committed in `19eb609` at 06:08:17Z.
- The verifier's grant, as the box tool writes it, is "the governed files and the register … as the builder left them when the brief was fixed". The frozen tree digest (`618904…`) no longer describes what will be closed.
- `19eb609` itself was not under review when the brief was frozen. It needs its own review.

**DEF-3. Unplanned work was done inside the box with no backlog item.**
- Rewriting seven objective measurements is in none of D1 to D5. On 2026-12-01, IPage's own log row (on the 5.5.23 response) says this rewriting "is to enter Lineage 4's backlog by a change request (ruling IP-R11); not done yet".
- Instead, impediment `Imp_4_1` was raised at 06:05:32Z and "cleared … `Mth_SatisfyInStep`" at 06:07:35Z by doing the work directly.
- There is no change request, no story, no criterion, and no evidence artifact for the claims "reproduced the baseline reading; planted facts moved it as defined". The figures do reproduce the baselines when I run the queries (1, 1, 1, 1, 4, 0, 19), but nothing records the planted-fact test.
- The Owner's practice is that work enters the backlog before files change.

**DEF-4. The D5 report misreports the digest audit.**
- Row 5 says the audit "passes on the two read together".
- The command shown, `backlog_archived_digest_check_v1_1_0.py --archive …`, reads only the archive. It ends `VERDICT: FAIL (1 new)` with **exit 2**, because of Lineage 3.
- Either show the criterion as worded (both files, Lineage 2's result stated alone, the overall verdict reported), or correct the criterion through change management.

**DEF-5. The D5 report makes a false claim, and a finding has no item.**
- The report says the remedy for the Lineage 3 digest finding is "carried as a defect item of Lineage 4". No defect, change request or story for it exists in the register (a search for `Defect` or `ChangeRequest` records found none).
- The finding itself is real. The framework's check says Lineage 3 "reproduces under none of v1 to v5". IPage's own `digest_audit` passes it in the release check.
- A finding with an open remedy and no item is drift.

**DEF-6. IPage's standard inbox lost its `pending/` folder.**
- After D1, D3 and D4 the tree holds only `07-handover-inbox/accepted/` and the log.
- The framework's guide says senders deliver into the recipient's `07-handover-inbox/pending/`. The framework keeps its own `pending/` with a README for this purpose.
- IPage's README documents the inbox as "`pending`, then `accepted`".
- The D1 report's answer, "senders create it when they deliver", has another session create IPage's structure, which the Owner's rule forbids.
- Low severity. The remedy is to keep `pending/` with a placeholder file.

---

## E. Observations

**O-1. The close will also be refused on two file dates.** This is a false positive of the tool, not a fault in the work.
- `git mv` kept the 2026-11-10 dates on the two accepted hand-overs.
- `governed_changed` lists them as new, because it uses `--no-renames`. `files_before(…, 05:50:16Z)` then returns both. So the close will refuse with "governed files changed before the box was opened".
- The move did happen inside the box. Raise this with the framework (own fault first) or disclose it the framework's way. Do not change the file dates to get past it.

**O-2.** `pcl:Lineage04 backlog:governsWorkPath` does not list `07-handover-inbox/pending/**`. This box deleted three files there, so the work guard did not cover that part of the box's work.

**O-3.** Validator warnings on this box's own items have not been answered:
- G136: 16 tasks record a start with no executor brief.
- GroomingToExecutionShape: D2 to D5 were groomed for the interface or data concern, but none of their tasks does design-type work.

The Owner's practice is to answer each warning.

**O-4.** All validation tasks have `responsible pcl:Run_4_1_Builder`. DoD4_5's own comment says validation is by "someone other than its builder". At the close, record the independent reviewer as the one who did the validation, so that the record and the criterion agree.

**O-5.** On the two gaps:
- They cite the hand-over only in text (`hasGapReason`), with no link to an evidence or artifact record, and no link to `pcl:Ex4_Product`.
- Both repeat the entity and stage pair (page ontology, active use) already held by `pcl:Gap_PageOntology_ActiveUse`.

The form is right; the links could be stronger.

**O-6.** Design or analysis notes and their builds are in the same commit (`c3c8c07` for D1, `e0eeed1` for D3 and D4). Git cannot show that the design came first.

**O-7.** The SPARQL measures in `19eb609` mostly count "stories not Done with verified evidence" that pursue the objective. So the objective is met when the story closes, not when the condition it names holds. Obj4_Lifecycle is the exception: it reads the condition itself. The other six measures are close to circular.

**O-8.** For Lineage 3, IPage's release-check digest audit (its own script) gives PASS and the framework's archived digest check gives FAIL. DoD4_9 rests on the script that passes.

**O-9.** DoD4_8 and DoD4_9 carry `hasCriterionStatus Holds` from the 2026-11-17 runs. My run confirms 8 still holds. 9 does not hold until the release rewrites the manifest.

**O-10.** The register changed in this box but keeps the name `v0_74_0` and `owl:versionInfo "0.74.0"`. Its version must be raised at the release.

---

## Verdict: **NOT CLOSEABLE**

- D5 fails its criterion as written (DEF-4), and its report makes a false claim (DEF-5).
- Commit `19eb609`, made after the brief was frozen, edits seven committed records (DEF-1, confirmed with the box tool's own check, so the close will be refused). It also does unplanned work with no backlog item (DEF-3) and changes the state under review (DEF-2).
- DEF-6 leaves IPage's inbox without the folder senders deliver into.
- DoD4_9 fails today (manifest only), and O-1 predicts a second refusal at the close.

D1 to D4 meet their criteria. Each defect should become a work item, the open items re-ranked, and the repairs reviewed before the box closes.
