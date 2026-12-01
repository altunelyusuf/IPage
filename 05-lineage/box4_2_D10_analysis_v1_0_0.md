# Box 2, story D10 (successor) — analysis

IPage, Lineage 4, box 2, analysis task of the story "The release gate runs, for every live lineage, the checks of the rule sets it adopted". Version 1.0.0, 2026-12-01.

**Question.** What does the framework's release item check (`backlog_release_item_check` 1.9.0, vendored framework 5.5.42) need from IPage to run in its release check, given that IPage's release tags are local only?

**Call form** (practice guide 1.2.0, "Running the tools on your own register"): `backlog_release_item_check PACKAGE BASELINE_TAG --register 'GLOB' --governed DIRS --changelog 'GLOB'`. The globs are quoted, and the register's directory must be named in `--governed`, or a change to it is not counted.

**What IPage supplies.**
- PACKAGE: the repository root.
- BASELINE_TAG: the previous release. IPage tags each release `IPage-vX.Y.Z` in the session's own clone, and the tags are not pushed. The check therefore takes the newest such tag that is an ancestor of HEAD. It is not the tag of the version being released, because at release time VERSION.txt already names the new version. Without any tag the step fails and says why; it is not skipped.
- `--register '05-lineage/interactive_page_lineage_abox_v*.ttl'`, and `--changelog '04-documentation/CHANGELOG_v*.md'`.
- `--governed`: IPage's work folders (01-ontologies, 02-shacl-safeguards, 03-tooling, 05-lineage, 06-page-measure, 08-default-format), which include the register's own, and the top folder of every path a live lineage governs by its own record. Lineage 4 governs paths in the handover inbox (07-handover-inbox), so that folder is counted too (box 2 second review, N2).

**What the validator part needs.** Step 4 of the release check already validates the whole register and runs `--validate-lineage` for every lineage that has a stage output (Lineage 2 and 3, both archived, and Lineage 4, the only live one). Each lineage fails the step when it does not hold clean. No change is needed for that part of the criterion.

**What the gate lacked.** The release item check ran at IPage's releases 1.19.4 and 1.19.5 (their changelogs say so), but outside the release check: release check 1.4.0, released in 1.19.6, does not call it, so a release could pass the release check without it. No test showed it refusing a release whose work reached no item.
