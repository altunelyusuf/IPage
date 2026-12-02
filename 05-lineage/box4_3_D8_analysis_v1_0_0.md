# Box 3, story D8 (successor) — analysis

IPage, Lineage 4, box 3, analysis task of the story "The release gate refuses a queue whose order is broken or that runs two unconnected Delivery lineages at once". Version 1.0.0, 2026-12-02.

**Question.** What does the framework (vendored 5.5.49) already refuse in a queue of Delivery lineages, and what is left for IPage?

**Two at once with no link: the framework refuses it.**
- The rule set RS_ConcurrentLineages ("at most one active lineage unless they are connected", ruling G104) carries the shape `UnconnectedActiveLineagesShape`. It refuses two lineages that are both active (status Scoped to InProgress, or Revived) when nothing connects them and they are not maintained by different parties. Its message begins "L1: this lineage and another are both active".
- A connection is a parent and its part (parentLineage), a work item of one lineage that depends on a work item of the other (followed transitively), or an urgent interruption.
- A lineage at Opened is the framework's own queue: a mission recorded and waiting, which has started nothing. The rule does not judge it.
- Lineages 5 and 6 adopt the rule set through their opening profile (Profile_AgenticAdaptive), and so does Lineage 4.

**An order broken: the framework does not check it.** No framework rule compares the order of the lineages one governance lineage governs. IPage records the order as the lineages' ordinals: Lineage 5 first, then Lineage 6 (story D6). A broken order is a later lineage of the queue becoming active while an earlier one of the same governor still waits at Opened. This is the gap, and IPage covers it with a rule in its own shapes.

**A fact for the queue's future, found here.** The framework does not count the link from Lineage 4 to the lineages it governs (`governsLineage`) as a connection. While Lineage 4 is active, Lineage 5 can become active only if one of its work items depends on a work item of Lineage 4. That dependency is a true one: Lineage 5's work runs under the gates this lineage builds. So it is recorded when Lineage 5 starts. Recording it now would not be correct.

**Correction of the criterion.** The criterion named a rule in IPage's shapes for both faults. Since the framework already refuses the first, it was corrected at this analysis and before release (the comment on the criterion, dated 2026-12-02). The correction went into the same commit as the first build (f5b2b4f), so git cannot show that it came first. The framework's rule now covers two at once, and IPage's rule covers only the order.

**What the gate needed, at this analysis.** Release check 1.5.0 validated every live lineage with the framework's validator (its step 4). It did not validate the register against IPage's own shapes, and no probe showed either refusal. Release check 1.6.0 adds both (design).
