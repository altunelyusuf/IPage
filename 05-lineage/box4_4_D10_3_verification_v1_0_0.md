# Box 4, the framework take-up story — verification report

IPage, Lineage 4, box 4, verification task of the story "The release gate runs the framework's current release, so a governance lineage and the production lineage it governs run together". Version 1.0.0, 2026-12-02. All runs are at commit 5200572, each on a fresh clone with the release tags copied in and the manifest written first.

**Criterion (AC4_D10_3).** At a release:
- the guard, its hooks, its CI and the release check read the vendored copy of 5.5.52, its four parts copied together;
- the register and its archive hold conformant under it;
- a planted governed-pair probe is accepted by the framework's concurrency rule at every release;
- X_Rules reads 0 on the release that carries the story.

1. **The copy and the guard.** `packages/backlog-roadmap-framework-v5_5_52/` holds the ontology, shapes and tooling folders and the VERSION file of the published release 5.5.52. The guard's configuration, both hooks, the CI workflow and the session hook name its tooling (commit 0eddc8e). The release check reads the newest copy.
2. **The register and archive.** The release check on the tree prints `PASS the register conforms to the framework's shapes`, together with the archived-digest and pipeline lines. All 36 check lines are PASS, and the result is `RELEASE CHECK: PASS`.
3. **The governed pair.** The release check prints `PASS the framework's concurrency rule accepts the planted governed pair`. Run directly, the validator of 5.5.49 prints the concurrency refusal on the probe once, and the validator of 5.5.52 prints it zero times.
4. **Planted fault: the new copy removed.** In a copy with `packages/backlog-roadmap-framework-v5_5_52` deleted, the release check falls back to 5.5.49:

```
FAIL the framework's concurrency rule accepts the planted governed pair
RELEASE CHECK: FAIL
```
5. **The objective.** X_Rules reads `= 1` on the register now and `= 0` on a copy with the three stories of box 4 set Done. The reading on the release is taken at the box's close.

**Result.** Each part of the criterion holds on these runs. The reading on the release is taken at the close.
