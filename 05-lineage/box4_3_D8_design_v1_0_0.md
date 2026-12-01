# Box 3, story D8 (successor) — design

IPage, Lineage 4, box 3, design task of the story "The release gate refuses a queue whose order is broken or that runs two unconnected Delivery lineages at once". Version 1.0.0, 2026-12-02.

**Concern: architecture.** A rule of IPage sits beside the framework's rules, and the release check runs both.

- **The queue-order rule.** `ipo:QueueOrderShape` in IPage's one shapes file, now version 1.4.0 (`02-shacl-safeguards/interactive_page_ontology_shacl_v1_4_0.ttl`; 1.3.0 moves to the folder's archive). It targets every lineage holding the framework's production role. It refuses one that is active (status Scoped to InProgress, or Revived) while a production lineage with a lower ordinal, governed by the same governance lineage, is still at Opened. Its message begins `IPQ_ORDER:`. It reads only the lineage register; the page ontology has no lineages, so it does not fire there.
- **Two at once.** This stays the framework's rule (`UnconnectedActiveLineagesShape`, RS_ConcurrentLineages), run by the release check's validator step (step 4) on the register.
- **Release check 1.6.0, step 10.**
  - It validates the register against IPage's shapes (pyshacl), which must pass.
  - It runs IPage's shapes on `05-lineage/probes/probe_D8_order_v1_0_0.ttl`, where the later lineage (ordinal 6) is in progress while the earlier one (ordinal 5) waits. The step passes only on a refusal carrying `IPQ_ORDER:`.
  - It runs the framework's validator on `probe_D8_two_v1_0_0.ttl`, where two production lineages that adopt the rule set are in progress with no link. The step passes only when the validator fails and prints "L1: this lineage and another are both active".
  - A missing probe fails the step.
- **Probes use the production role**, not a label (box 2 finding ProbeRoleByLabel).

**What moves.** X_Order counts deliverable D8 while it is unmet, and reads 0 when this story is Done.
