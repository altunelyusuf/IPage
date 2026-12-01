# Box 8, defect R2 — verification report

IPage, Lineage 4, box 8, verification task of defect R2. Version 1.3.0, 2026-12-01. It replaces 1.2.0, 1.1.0 and 1.0.0, all in git history. 1.3.0 follows box 8's third independent review, which removed a saved validator output that a recorded fact names; the release check still passed, because it took every fact of an earlier run as history. The release check now fails on a validator fact that is missing or changed, whatever run recorded it. The runs are repeated on commit c6842ca, and a fourth planted fault is added.

**Criterion (AC4_R2).** IPage's release check, run on the release that carries this repair, must:
- audit each lineage's sealed stages with the framework's verifier, and each recorded verification with the framework's evidence bridge, IPage's own digest and evidence audit scripts deciding nothing;
- hold one live version of every versioned file;
- pass every check except the reproduction of Lineage 4's own Scope, Goal, Objective and Backlog stages, which defect R3 owned, reported by name.

A planted fault (a tampered stage digest, a verified evidence file removed) must make it fail.

R3 was withdrawn before it started. The stage revision of IP-R15 rebuilt Lineage 4 from its Scope stage, so the exception the criterion allowed is no longer used: every check passes.

**Built.** `03-tooling/release_check_v1_4_0.py` and `05-lineage/archived_digest_baseline_v1_0_0.txt`. In this box the release check also learnt two things for R1:
- to record facts (`--record-facts`);
- to check those facts where they live: a monorepo path in the monorepo clone; a path recorded with no hash as a recorded deletion; a fact of an earlier run as history, the latest run deciding.

Every run below is of the release check at commit c6842ca, on a copy of the repository at that commit (`/tmp/r2ws`), with `ONTOLOGIES_ROOT` set to the monorepo clone and the manifest written first. The counts on the evidence line are those of that run; they grow as each release records facts.

## 1. Run on the tree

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
PASS every recorded verification is checked by the framework's evidence bridge -- 1137 verified, 18 report(s) whose proof is the box's independent review, 72 recorded deletion(s), 10 fact(s) of earlier runs moved on since
PASS every closed stage of Lineage04 still holds what it closed on (framework's pipeline verifier) -- VERDICT     : PASS — every recorded digest reproduces and the chain is a line
PASS every archived lineage reproduces or is in the ratchet baseline (framework's archived digest check) -- VERDICT: within the baseline
PASS VERSION.txt has its changelog -- 1.19.5
PASS the manifest matches -- 411 files
RELEASE CHECK: PASS
```

What the output shows:
- **The framework decides, with one limit.** The evidence bridge, the pipeline verifier (Lineage 4: all five stages reproduce) and the archived digest check (Lineage 3 in IPage's ratchet baseline, Lineage 2 reproducing) all come from the vendored `packages/backlog-roadmap-framework-v5_5_42/`. IPage's own audit scripts are not called. The limit is the evidence line. It accepts the 18 verification reports of box 1 that the bridge marks unverified (no command to re-run): their proof is box 1's independent review, and the bridge re-checks nothing in them. The independent reviewer of box 8 added a sentence to one and the release check still passed. So for those 18 the framework only says the file exists; it does not decide that the file is unchanged. This goes to the retrospective.
- **One live version passes.**
- **The release check passes.**

## 2. Planted fault: a tampered stage digest (Mission stage of Lineage 4)

```
FAIL every closed stage of Lineage04 still holds what it closed on (framework's pipeline verifier) -- not reproducing: Stage_Mission
FAIL the manifest matches -- unlisted [], mismatched ['05-lineage/interactive_page_lineage_abox_v0_75_0.ttl']
RELEASE CHECK: FAIL
```

## 3. Planted fault: a verified evidence file removed (the report of story D2)

```
FAIL every recorded verification is checked by the framework's evidence bridge -- UNVERIF. Ev_4_Story4_D2_Verification: spec not found at /tmp/r2ws/05-lineage/box4_1_D2_verification_v1_0_0.md; UNVERIF. Ev_4_Story4_D2: spec not found at /tmp/r2ws/05-lineage/box
FAIL the manifest matches -- unlisted [], mismatched ['05-lineage/box4_1_D2_verification_v1_0_0.md']
RELEASE CHECK: FAIL
```

## 3a. Planted fault: a saved validator output that recorded facts name, removed

`05-lineage/release_facts/validate_20261201T081855Z.txt` (named by the facts of the first validate run) was moved out of the copy. Output, failing lines only:

```
FAIL every recorded verification is checked by the framework's evidence bridge -- UNVERIF. Run4_validate_20261201T081855Z_e30: artifact not found at /tmp/r2ws/05-lineage/release_facts/validate_20261201T08185; UNVERIF. Run4_validate_20261201T081855Z_e35: artifa
FAIL the manifest matches -- unlisted [], mismatched ['05-lineage/release_facts/validate_20261201T081855Z.txt']
RELEASE CHECK: FAIL
```

In every case the manifest line fails as well, because the copy's files changed after the manifest was written. The line that names the fault is the one the criterion asks for.

## 4. A limit found

When the latest validate run finds nothing, it records no fact, so the bridge checks no hash of its saved output. A tampered output file of that run was caught only by the manifest. The facts that count are the records of each run; the saved output is a convenience for readers. This is stated for the review.

## 5. Verdict

The criterion holds, and the release check passes on the tree.
