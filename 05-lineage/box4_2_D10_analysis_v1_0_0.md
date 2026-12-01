# Box 2, story D10 (successor) — analysis

IPage, Lineage 4, box 2, analysis task of the story "The release gate runs, for every live lineage, the checks of the rule sets it adopted". Version 1.0.0, 2026-12-01.

**Question.** What does the framework's release item check (`backlog_release_item_check` 1.9.0, vendored framework 5.5.42) need from IPage to run in its release check, given that IPage's release tags are local only?

**Call form** (practice guide 1.2.0, "Running the tools on your own register"): `backlog_release_item_check PACKAGE BASELINE_TAG --register 'GLOB' --governed DIRS --changelog 'GLOB'`. The globs are quoted, and the register's directory must be named in `--governed`, or a change to it is not counted.

**What IPage supplies.**
- PACKAGE: the repository root.
- BASELINE_TAG: the previous release. IPage tags each release `IPage-vX.Y.Z` in the session's own clone, and the tags are not pushed. The check therefore takes the newest such tag that is an ancestor of HEAD. It is not the tag of the version being released, because at release time VERSION.txt already names the new version. Without any tag the step fails and says why; it is not skipped.
- `--register '05-lineage/interactive_page_lineage_abox_v*.ttl'`, and `--changelog '04-documentation/CHANGELOG_v*.md'`.
- `--governed 01-ontologies,02-shacl-safeguards,03-tooling,05-lineage,06-page-measure,08-default-format`: every folder whose files a story changes, including the register's own.

**What the validator part needs.** Step 4 of the release check already validates the whole register and runs `--validate-lineage` for each live lineage with a stage output (Lineage 2, 3 and 4). Each lineage fails the step when it does not hold clean. No change is needed for that part of the criterion.

**What the gate lacked.** IPage's releases had never run the release item check (lesson of 2026-11-17, point 2), and no test showed it refusing a release whose work reached no item.
