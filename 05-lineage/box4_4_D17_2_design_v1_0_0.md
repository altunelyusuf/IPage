# Box 4, story D17 (successor) — design

IPage, Lineage 4, box 4, design task of the story "The release gate refuses a sprint with no review, or unfinished work not carried, re-ranked, into the next sprint". Version 1.0.0, 2026-12-02.

**Concern: architecture.** IPage's two rules sit beside the framework's, and the release check runs both. The model artefact is this design.

- **IPage's shapes, version 1.5.0** (`02-shacl-safeguards/interactive_page_ontology_shacl_v1_5_0.ttl`; 1.4.0 moves to the folder's archive):
  - `ipo:DeliveryBoxReviewedShape`, code `IPR_NOREVIEW:`. A Done box of a governed production lineage must have a sprint review that names it (`ceremonyFor`).
  - `ipo:DeliveryCarryOverShape`, code `IPR_CARRY:`. For each story a review of such a box flags for carry-over, there must be a score of the story made at or after the review, and a planning event, made at or after the review, that takes it into a later box: a box of the same lineage, Proposed, Ready or In Progress (so not Done and not dissolved), that records a start after the reviewed box's start, or has not started (Proposed or Ready, no start, and no planning held at or before the reviewed box's start). The reviewed box must record its start. (The condition on the box was added after the second review, defect N2, and completed after the third, defect M1; new probes `probe_D17_carry_nostartopen`, `probe_D17_carry_otherlineage`, `probe_D17_carry_intocancelled`, `probe_D17_carry_plannedbefore`, refused, and `probe_D17_carry_ok_started`, accepted.)
- **Release check 1.7.0, check 12.**
  - IPage's shapes run on `probe_D17_noreview_v1_0_0.ttl` (a closed box with no review), `probe_D17_carry_v1_0_0.ttl` (a story carried over and left), `probe_D17_carry_noscore_v1_0_0.ttl` (re-planned later but not re-ranked) `probe_D17_carry_noplan_v1_0_0.ttl` (re-ranked, but only planned before into an earlier box), and, added after the second review (defect N2), `probe_D17_carry_intodone_v1_0_0.ttl` (re-ranked and re-planned after the review, but into an earlier box already Done) and `probe_D17_carry_intoearlier_v1_0_0.ttl` (the same, into a box still open that started before the reviewed box); each must be refused with `IPR_CARRY:` or `IPR_NOREVIEW:`. `probe_D17_carry_ok_v1_0_0.ttl` (re-ranked and re-planned after the review) must not be refused by IPR_CARRY.
  - The framework's validator runs on `probe_D17_uncleaned_v1_0_0.ttl` (a review closing its box with a member in progress) and must print the L1 words of IterationNotCleanedShape.
  - Each step requires its rule's own words. The register passes IPage's shapes in check 10.

**What moves.** X_Review counts deliverable D17 while it is unmet. It reads 0 when this story is Done.


**After the fifth review (Q1, Q2, Q3).** IPage's rule IPW_FORM pins what IPR_CARRY reads: a box has at most one start, state and lineage; a review is for exactly one box, held at exactly one xsd:dateTime, closes no box but the one it is for, and is held after that box started; a planning event plans one item into at most one box at most at one time; a score has at most one time. Probes `probe_D17_closesother`, `probe_D17_twostart`, `probe_D17_heldbefore` and `probe_D17_stringtime` are refused with `IPW_FORM:`.


**After the sixth review (U1, U3, U5).** IPW_FORM finds its records by every property the framework reads on them: a node that closes a box or flags carry-over must be a typed review (`probe_D17_untypedreview`); a score is any object of hasPriorityScore or subject of scoredAt, whatever its subclass, with at most one time (`probe_D17_wsjfscore`, `probe_D17_untypedscore`); a box is any node typed a box or used as one, and records exactly one state, so a box the framework derives Done has an asserted Done that IPR_NOREVIEW reads (`probe_D17_nostatebox`). IPR_CARRY reads every node that flags carry-over, and its later box must be typed a box (sixth review, O2). Each probe is refused with `IPW_FORM:`.


**After the eighth review (W1, its O1).** IPR_NOREVIEW now requires a review that records both `ceremonyFor` and `closesIteration` for the closed box, so the framework's rule on a box closed uncleaned reads it (`probe_D17_noclose`). A new rule, IPR_MOVED (`ipo:DeliveryNoSilentMoveShape`), refuses a story still planned into a box when the review closing it is held, neither Done nor Cancelled, that is not a member flagged for carry-over (`probe_D17_silentmove` refused, `probe_D17_replannedbefore_ok` accepted).

**After the ninth review (X1, its O1 and O2).** A new rule, IPR_LEFT (`ipo:DeliveryNothingLeftShape`), reads every member of a box a review closes, whatever its type: each is Done, flagged by that review for carry-over, or out-scoped by a typed partial-scope declaration. A member set Cancelled at the closing review is refused, in agreement with the framework's rule. IPW_FORM also forbids the register to declare a subclass, subproperty or equivalent of a framework term (`ipo:FormNoExtensionShape`). Probes: `probe_D17_substory` and `probe_D17_leftdefect` refused, `probe_D17_left_ok` accepted.
