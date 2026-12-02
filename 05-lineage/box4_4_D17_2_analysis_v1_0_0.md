# Box 4, story D17 (successor) — analysis

IPage, Lineage 4, box 4, analysis task of the story "The release gate refuses a sprint with no review, or unfinished work not carried, re-ranked, into the next sprint". Version 1.0.0, 2026-12-02.

**Question.** What does the framework (vendored 5.5.52, shapes 1.239.0) refuse of a box's review and carry-over, and what is left for IPage?

| Fault | Framework rule (its words) | Left for IPage |
|---|---|---|
| A review that closes its box while a member is neither Done nor flagged for carry-over | IterationNotCleanedShape ("L1: this review closed its iteration, but at least one story still a member of it is neither Done nor named in this review's own flagsForCarryOver"), but only for a review that records closesIteration | Rule **IPR_NOREVIEW** (after the eighth review, W1): a closed box of a governed Delivery lineage needs a review that records it closes the box, so this framework rule reads it; and rule **IPR_MOVED** (after the eighth review, its O1): a story still planned into the box when the review is held, not Done or Cancelled, is a member flagged for carry-over, not moved away by membership alone |
| A review with no box, no time, no plan reviewed, or no decision | SprintReviewCeremonyShape (four L1 rules) | none |
| A closed box that no review names | No rule. The framework judges a review that exists. | Rule **IPR_NOREVIEW** |
| Work carried over that is never re-ranked or planned into a later box | Advisory only: the framework says that the box a story was planned into "has already ended, and the story is not Done", and that carrying it forward is achievable with an ordinary planning event. Nothing refuses it. | Rule **IPR_CARRY**: a story a review flags for carry-over has a score made at or after the review, and a planning event, made at or after the review, into a later box: a box of the same lineage, Proposed, Ready or In Progress (not Done, not dissolved), that started after the reviewed box, or has not started (Proposed or Ready, no start, no planning held at or before the reviewed box's start). The records it reads are pinned by rule **IPW_FORM** (fifth review, Q1 to Q3): a box has at most one start, a review is for one box, closes only that box, and is held after it started, and every time is an xsd:dateTime |

**IPage's rules** bind only a box of a Delivery lineage that a governance lineage governs. Lineage 4's own boxes close with the framework's box tool, which writes its review.


**After the sixth review.** Rows 3 and 4 hold on records IPW_FORM accepts, and IPW_FORM now finds every record the framework reads by the properties it reads (a node closing a box or flagging carry-over is a typed review; every score, whatever its subclass; every box, with exactly one state).

**After the seventh review (V1, V2).** The framework derives a box's state from properties it reads on any node, while some of its own guarding rules find their records by class. IPW_FORM now requires every node that uses a framework property to be typed with that property's declared domain (shapes generated from the framework's vocabulary 1.187.0 for every property with a single declared domain, 755 of its 841 properties; 15 more are left out because the register, as the framework's own tools write it, uses them outside their domain; the 58 with a union domain or none, such as hasState and hasPriorityScore, are covered where IPage's rules read them by the shapes that target them by property). So no untyped node can close, out-scope, flag or dissolve. An owner-decided, typed partial-scope declaration or dissolution still ends work without carry-over; that is the framework's own path, accepted by IPR_CARRY's words, and goes to the retrospective for a ruling (seventh review, O1).
