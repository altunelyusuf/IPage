# Box 3, story D9 (successor) — analysis

IPage, Lineage 4, box 3, analysis task of the story "The release gate refuses a Delivery lineage that opens a box before its packages are chosen and its forecast discussed". Version 1.0.0, 2026-12-02. Corrected after the box's first review, which found the first version's claim that the framework leaves no gap false.

**Question.** Which parts of deliverable D9 does the framework (vendored 5.5.49) refuse already, and which are left for IPage? Deliverable D9 reads: packages chosen before the first box, a forecast discussed with the Owner before its dates are final, and a base plan for every box, read against at the box's end.

| Part of the deliverable | Framework rule (bound by) | What it refuses | Left for IPage |
|---|---|---|---|
| Packages chosen before a box | RNP_SPRINT_NOPKG (RS_PackagesRequired); the kick-off rule (RS_PlanBeforeStart) | A planning event that takes an item into a box when no package targeting that box delivers the item's deliverable; work that starts before a kick-off activates a roadmap report | A box opened with no package on a roadmap targeting it: the framework judges planning events, not the box itself. Rule **IPP_PACKAGE**. |
| Forecast discussed with the Owner | FD_UNDISCUSSED (RS_ForecastDiscussed) | A forecast behind a checkpoint with no record that it was discussed, or a discussion dated before the forecast | A discussion by any other role: the framework accepts any role as the discusser. Rule **IPP_FORECAST_OWNER**. |
| A base plan for every box, read at the box's end | BP_NOBASEPLAN (RS_PlannedDates) | An opened box with no current base plan with a start and an end, but only once the lineage has another box. A lineage's only box is exempt, and so is its first box until a second exists. | A lineage's only box opened with no base plan. Rule **IPP_BASEPLAN**. A box's end is read against its plan when the box has both an end and a base plan; requiring the base plan is what makes that reading possible. |

Lineages 5 and 6 adopt all four rule sets through their opening profile (Profile_AgenticAdaptive).

**Correction of the criterion.** The criterion is corrected so that the framework's rules carry their parts, and IPage's rules carry only the parts the framework does not check (the comment on the criterion, dated 2026-12-02). The correction was first made at this analysis, in the same commit as the first build (f5b2b4f). It wrongly said that no gap was left; after the first review the comment and this analysis were corrected.

**What the gate needs.** The release check runs the framework's rules on the register in its validator step. Release check 1.6.0 also runs IPage's rules on the register and proves each rule, the framework's and IPage's, with a probe that requires the rule's own code.
