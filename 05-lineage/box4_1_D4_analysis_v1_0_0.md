# Box 1, story D4 — analysis: a page's version follows the page, not the template

Lineage 4 (Governance), box 1. Analysis task of story D4. Written 2026-12-01, inside box 1 (opened 05:50:16 UTC).

## What the hand-over asks
`07-handover-inbox/pending/HANDOVER_course-management-session_to_IPage_page-version-follows-the-page-not-the-template_v1_0_0.md` (sha256 `96d71740815cd1104c0b93dc9d0a694e549369485df9f9e56f444de1ef0d8f17`), from a course-management session, 2026-11-08. It is a finding with measured evidence: a course page's version today is the template, data and builder versions together. So one template release renumbers every chapter page, changed or not. It proposes:
1. A page's file name carries its own version, continuing from its own predecessor and sized by the change to that page.
2. The template, data and builder versions are recorded inside the page as inputs, not counted in its number.
3. A template release that changes nothing in a chapter's content produces no new page.
4. No released page is renamed.

It leaves to IPage which of the template's own numbers stay the template's version.

## Where the work belongs
- **Not in Lineage 4.** Modelling a page's own version and its build inputs (provenance) is a change to the page ontology, and so is IPage's answer on the template's numbering. Lineage 4's exclusion "Product work" covers "any change to the ontology, its shapes, the pages or the measurement".
- **In a Delivery lineage on the page ontology.** The page ontology is where a page's version and the inputs it was built from would be modelled. The check on course files is being built on the course-management side, and does not depend on IPage's answer.
- **No live lineage covers it.** IPage has opened no Delivery lineage yet.

## Decision for the build task
Record the work as a coverage gap in the register: a gap on the page ontology in its active-use stage, citing the hand-over by name and hash, as work for the Delivery lineage that models page records and their versions. Then move the hand-over to the accepted folder, with a log row that names the gap. IPage's pages and ontology are not changed for it.
