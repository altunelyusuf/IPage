# Box 4, the framework take-up story — design

IPage, Lineage 4, box 4, design task of the story "The release gate runs the framework's current release, so a governance lineage and the production lineage it governs run together". Version 1.0.0, 2026-12-02.

**Concern: architecture.** The gate's framework copy changes, and the gate gains one probe. The model artefact is this design.

- **The copy.** `packages/backlog-roadmap-framework-v5_5_52/` holds the framework's ontology, shapes and tooling folders and its VERSION file, copied together from the published release. The copies of 5.5.42 and 5.5.49 stay: register records name tools in them, and they are history.
- **The guard.** `.backlog-guard.json`, the two git hooks, the CI workflow and the session hook name the tooling of 5.5.52. The guard's tool versions are the same in 5.5.52.
- **The probe.** `05-lineage/probes/probe_D10_governedpair_v1_0_0.ttl` holds a governance lineage in progress that governs a production lineage at Scoped. Both adopt the rule set on concurrent lineages, and nothing else connects them. The framework's validator must not refuse it with the concurrency rule's words ("L1: this lineage and another are both active").
- **Release check 1.7.0, step 11.** It runs the framework's validator, from the newest copy, on that probe. The step passes only when the output carries a verdict and does not carry the concurrency refusal. A missing probe fails the step. The probe holds other violations, because it is not a whole lineage, so the step reads only the concurrency rule's words.

**What moves.** X_Rules counts deliverable D10 while it is unmet. It reads 1 while this story is open and 0 when the story is Done.
