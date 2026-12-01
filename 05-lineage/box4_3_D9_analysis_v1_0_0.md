# Box 3, story D9 (successor) — analysis

IPage, Lineage 4, box 3, analysis task of the story "The release gate refuses a Delivery lineage that opens a box before its packages are chosen and its forecast discussed". Version 1.0.0, 2026-12-02.

**Question.** Which of the three faults does the framework (vendored 5.5.49) already refuse, and what is left for IPage?

| Fault | Framework rule | Message code | Bound by |
|---|---|---|---|
| A box plans an item that belongs to no package targeting that box | packages required (G219) | RNP_SPRINT_NOPKG | RS_PackagesRequired |
| A forecast behind a checkpoint has no record that it was discussed with the role that decides | forecast discussed (G198) | FD_UNDISCUSSED | RS_ForecastDiscussed |
| An opened box has no current base plan with a start and an end | base plan (G187, G231, G251) | BP_NOBASEPLAN | RS_PlannedDates |

Lineages 5 and 6 adopt all three rule sets through their opening profile (Profile_AgenticAdaptive). The framework exempts a lineage's own first box from the base-plan rule (G231), and IPage follows the framework's ruling. **No gap is left for an IPage shape.** The criterion said "a rule in IPage's shapes" for the package fault, so it was corrected before any build and before release (the comment on the criterion, dated 2026-12-02).

**What the gate needs.** The release check's validator step already runs these rules on every live lineage. What is missing is proof: no probe shows the gate refusing each fault, and none requires the rule's own code. A probe passes only when the validator names that fault's code, so the step fails if the rule stops working.
