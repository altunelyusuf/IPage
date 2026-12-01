# Box 1, story D4 — verification report

Lineage 4 (Governance), box 1. Verification task of story D4. Written 2026-12-01, inside box 1 (opened 05:50:16 UTC), after the build commit.

**Criterion (AC4_D4).** The hand-over on a page's version sits in the accepted folder, and its log row names the gap it became. The register holds that gap, citing the hand-over, as work for the Delivery lineage it belongs to. IPage's pages and ontology behave as before, since nothing is built here for it. This report records this, citing the hand-over by its content hash.

| # | Check | Result |
|---|---|---|
| 1 | The hand-over sits in the accepted folder | `07-handover-inbox/accepted/HANDOVER_course-management-session_to_IPage_page-version-follows-the-page-not-the-template_v1_0_0.md`, sha256 `96d71740815cd1104c0b93dc9d0a694e549369485df9f9e56f444de1ef0d8f17`, unchanged from its pending form |
| 2 | Its log row names the gap | yes: "... recorded as the gap Gap_PageOntology_PageVersion for the Delivery lineage that models page records and their versions" |
| 3 | The register holds the gap and cites the hand-over | yes: `pcl:Gap_PageOntology_PageVersion` is a coverage gap on the page ontology in its active-use stage; its reason names the hand-over and holds its hash |
| 4 | Nothing was built for it in IPage's pages, ontology, shapes or measurement | `git diff --stat IPage-v1.19.5 -- 01-ontologies 02-shacl-safeguards 08-default-format 06-page-measure` prints nothing |

Analysis followed: `05-lineage/box4_1_D4_analysis_v1_0_0.md`. Result: the criterion holds.
