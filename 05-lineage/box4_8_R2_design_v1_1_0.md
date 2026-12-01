# Box 8, defect R2 — design: IPage's release check runs BRSF's own checks

IPage, Lineage 4 (Governance), box 8, design task of defect R2. Version 1.1.0, 2026-12-01. A dated account of the design as it stood before the build (1.0.0 in git history). Dated note added in 1.1.0: defect R3, named in section 3, was withdrawn before it started; the stage revision of ruling IP-R15 made Lineage 4's stages reproduce, and the release check now passes them. The release check as built is described in its own description and in the R2 verification report.
Read on `03-tooling/release_check_v1_3_0.py`, `05-lineage/digest_audit_v1_1_0.py`, `05-lineage/evidence_audit_v1_0_0.py` and BRSF 5.5.42 vendored in `packages/backlog-roadmap-framework-v5_5_42/`.

## 1. What decides today, and what replaces it

| Check of release_check 1.3.0 | Decided today by | Replaced by (BRSF 5.5.42, vendored) |
|---|---|---|
| 5a. every recorded verification reproduces | IPage's `evidence_audit_v1_0_0.py`. It accepts only evidence written as `python3 SPEC MEASUREMENT KEY SHA256 exited 0`, so it refuses the evidence BRSF's box tool writes | `backlog_evidence_bridge_v1_1_0.py` on the live register |
| 5b. every closed stage still holds what it closed on, per lineage with stage outputs | IPage's `digest_audit_v1_1_0.py`. It sets aside elements tied to a change by `prov:wasDerivedFrom`, a convention of its own | live lineages: `backlog_pipeline_verify_v1_15_0.py --lineage LN` on the live register and the archive together; archived lineages: `backlog_archived_digest_check_v1_1_0.py --archive ARCHIVE --baseline BASELINE` |
| 4. the register conforms; each lineage holds clean | BRSF's validator, found in a BRSF clone beside IPage | unchanged in kind, but read from the vendored copy, so the release no longer depends on a clone |
| 1. one live version | the release check itself | unchanged; it fails today on box 1's two briefs and two reviews, so the build removes the earlier versions |

The framework is read from the vendored copy, the highest `packages/backlog-roadmap-framework-v*/`. IPage then releases on the framework it adopted, not on whatever clone sits beside it. BRSF_ROOT stays as an override.

## 2. Evidence: what the bridge decides

Run on the live register today, the bridge reports 0 verified and 18 unverified. Every one is a box 1 report: "spec exists but no --test-command given; existence alone does not prove passing". BRSF's box tool records each verification report as `TestEvidence`, with the report as its spec. Its proof is the independent review the close records, not a command. So the release check reads the bridge's report per record:
- **Fail:** the spec or artifact is missing, or a recorded hash does not match. The record no longer points at what was checked; a removed evidence file reads like this.
- **Accept, and print:** "spec exists but no command". The verification is a report whose proof is the box's independent review, and the bridge says honestly that it re-ran nothing.
- **Pass:** verified.

No hand-written flag passes. The bridge writes its own result to a file outside the register (`-o`), and the release check reads that output.

## 3. Stage digests: live lineages and archived ones

- **Live lineages (Lineage 4):** `backlog_pipeline_verify --lineage Lineage04` with the live register and the archive. Today it fails Scope, Goal, Objective and Backlog: the domain entity added after the Scope stage closed (defect R3, waiting on BRSF). The release check names those four as R3's and reports them as failing; it does not pass them. R2's criterion holds this; the release itself stays held until R3 is Done.
- **Archived lineages (2 and 3):** BRSF's archived digest check, its own tool for archived lineages, with a ratchet baseline. Run on IPage's archive v1.2.0 today: Lineage 2 reproduces; Lineage 3 "reproduces under none of v1 to v5". Lineage 3 is archived and stays under the rules of its own day; it is not adapted to newer ones. So it is listed in IPage's own baseline file `05-lineage/archived_digest_baseline_v1_0_0.txt`, with the reason, in BRSF's format. A newly archived lineage that fails, and is not listed, fails the release. A listed one that starts to pass is reported for removal.
- **IPage's two audit scripts** are no longer called. They stay in the tree as earlier tooling until a release removes them; deciding nothing, they are not deleted inside this box.

## 4. Planted faults (verification)

- A copy of the register with one recorded stage digest of Lineage 4 changed: the Mission stage, which reproduces today: the verifier reports it not reproducing, beside R3's four, and the release check fails on it.
- A copy of the workspace with one box report removed: the bridge reports a missing spec, and the release check fails.

## 5. Models

No UML model is produced. The design replaces calls inside one script; the record kinds are BRSF's own.
