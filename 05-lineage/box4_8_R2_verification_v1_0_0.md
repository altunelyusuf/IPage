# Box 8, defect R2 — verification report

IPage, Lineage 4, box 8, verification task of defect R2. Version 1.0.0, 2026-12-01.
Criterion (AC4_R2): IPage's release check, run on the release that carries this repair, must do three things.
- Audit each lineage's sealed stages with the framework's verifier, and each recorded verification with the framework's evidence bridge. IPage's own digest and evidence audit scripts decide nothing.
- Hold one live version of every versioned file.
- Pass every check except the reproduction of Lineage 4's own Scope, Goal, Objective and Backlog stages. Defect R3 repairs those, and the check reports them by name as failing.

A planted fault (a tampered stage digest, a verified evidence file removed) must make it fail.

Built: `03-tooling/release_check_v1_4_0.py` (commit f7fd915) and `05-lineage/archived_digest_baseline_v1_0_0.txt`. Every run below is of that file, on a copy of the repository at f7fd915 (`/tmp/r2ws`). Each run used `--write-manifest`, which a release does before its check, so the manifest line reflects the tree.

## 1. Run on the tree as built

Command: `python3 03-tooling/release_check_v1_4_0.py --write-manifest`. Output, as printed:

```
PASS one live version of every versioned file
PASS the ontology conforms to its shapes
PASS self-test of measure_governance_v1_1_0.py
PASS self-test of measure_ipage_home_v1_1_0.py
PASS self-test of measure_page_ontology_v2_2_0.py
PASS self-test of measure_page_rules_v1_1_0.py
PASS the register conforms to the framework's shapes -- results     : 0 Violation
PASS Lineage02 holds clean under the current shapes
PASS Lineage03 holds clean under the current shapes
PASS Lineage04 holds clean under the current shapes
PASS every recorded verification is checked by the framework's evidence bridge -- 0 re-run and verified, 18 report(s) whose proof is the box's independent review
FAIL every closed stage of Lineage04 still holds what it closed on (framework's pipeline verifier) -- not reproducing: Stage_Scope, Stage_Goal, Stage_Objective, Stage_Backlog
PASS every archived lineage reproduces or is in the ratchet baseline (framework's archived digest check) -- VERDICT: within the baseline
PASS VERSION.txt has its changelog -- 1.19.5
PASS the manifest matches -- 403 files
RELEASE CHECK: FAIL
```

What the output shows:
- **The framework decides.** Evidence goes through `backlog_evidence_bridge_v1_1_0.py`, Lineage 4's stages through `backlog_pipeline_verify_v1_15_0.py --lineage Lineage04` on the live register and the archive, and archived lineages through `backlog_archived_digest_check_v1_1_0.py` with IPage's ratchet baseline (Lineage 3 listed, Lineage 2 reproducing). All are read from the vendored `packages/backlog-roadmap-framework-v5_5_42/`.
- **IPage's own scripts decide nothing.** Neither `digest_audit` nor `evidence_audit` is called; `grep -c 'digest_audit\|evidence_audit' 03-tooling/release_check_v1_4_0.py` reads 1, the version note that says so.
- **One live version passes.** Release check 1.3.0 and box 1's first brief and first review left the tree.
- **The only failing line is Lineage 4's four stages, named.** They are R3's.

## 2. Planted fault: a tampered stage digest

Lineage 4's Mission stage output's recorded digest was changed (`caf1e639…` to `0000e639…`) in the copy. Output, failing lines only:

```
FAIL every closed stage of Lineage04 still holds what it closed on (framework's pipeline verifier) -- not reproducing: Stage_Mission, Stage_Scope, Stage_Goal, Stage_Objective, Stage_Backlog
RELEASE CHECK: FAIL
```

The Mission stage, which reproduces in the run above, is now named as not reproducing.

## 3. Planted fault: a verified evidence file removed

`05-lineage/box4_1_D2_verification_v1_0_0.md` (the report of story D2) was moved out of the copy. Output, failing lines only:

```
FAIL every recorded verification is checked by the framework's evidence bridge -- UNVERIF. Ev_4_Story4_D2_Verification: spec not found at /tmp/r2ws/05-lineage/box4_1_D2_verification_v1_0_0.md; UNVERIF. Ev_4_Story4_D2: spec not found at /tmp/r2ws/05-lineage/box4_1_D2_verification_v1_0_0.md
FAIL every closed stage of Lineage04 still holds what it closed on (framework's pipeline verifier) -- not reproducing: Stage_Scope, Stage_Goal, Stage_Objective, Stage_Backlog
RELEASE CHECK: FAIL
```

The bridge reports the missing spec, and the evidence line fails.

## 4. Verdict

The criterion holds on the built release check. The release itself stays held: Lineage 4's four stage digests are R3's to repair, and R3 waits on BRSF's answer to IPage's proposal. The evidence line accepts box reports whose proof is the box's independent review; the bridge re-runs no command for them, and the line says so.
