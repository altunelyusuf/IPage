# Box 1, story D3 — analysis: a profile naming its own page format

Lineage 4 (Governance), box 1. Analysis task of story D3. Written 2026-12-01, inside box 1 (opened 05:50:16 UTC).

## What the hand-over asks
`07-handover-inbox/pending/HANDOVER_to_IPage_programming-subject-default-page-format_v1_0_0.md` (sha256 `8def225b15f6e5ee557d2942a78af2767690598cd8e780476ba1b8f8a96de12d`), from the rdodi-ecosystem session, 2026-11-06. It asks IPage to decide two things, when IPage next works on the default page format:
1. Whether a "programming research-and-documentation" page format belongs in IPage, either as a second named format beside the generic default or as a variant named by a profile.
2. What of the proposal is the page ontology's concern. In particular, a content kind for an executed example.

It asks nothing to be built from the filing alone.

## Where the work belongs
- **Not in Lineage 4.** Deciding and modelling a page format, or a new kind of page content, is a change to the page ontology and the default page. Lineage 4's scope excludes it: its exclusion "Product work" covers "any change to the ontology, its shapes, the pages or the measurement", because product work "belongs to the Delivery lineages this lineage lays out".
- **In a Delivery lineage on the page ontology.** IPage's page ontology (domain entity "The ontology of interactive pages") is where a page format per profile and a content kind fed by an executed example would be modelled. The hand-over itself places it there, since the default page format is "the page every new course page starts from unless its own profile names a different one".
- **No live lineage covers it.** Lineage 4 is the only live lineage, and IPage has opened no Delivery lineage yet; the governance lineage comes first (Owner, 2026-11-17).

## Decision for the build task
Record the work as a coverage gap in the register: a gap on the page ontology in its active-use stage, citing the hand-over by name and hash, as work for the Delivery lineage on profiles and page formats. Then move the hand-over to the accepted folder, with a log row that names the gap. IPage's pages and ontology are not changed for it.

## Kept for that Delivery lineage
The hand-over's two open points, unchanged:
- no vocabulary slot exists yet for an executed example, or for a language construct's syntax or behaviour;
- the course page's graded-exam layer is course-specific, and would ship off by default in a generic profile.
