# IPage 1.19.6

Date: 2026-12-01. A batch release of Lineage 4 (IPage's Governance lineage), boxes 1 and 8, from the work branch lineage4-work.

- **Box 1 closed** (stories D1 to D5 Done). The hand-overs on a profile's page format and on a page's version are settled in IPage's inbox. Lineage 2 is verified as set down in the archive. Box 1's findings were replanned into box 8 (ruling IP-R13).
- **Box 8 closed** (repairs R1 and R2 Done; R3 withdrawn before it started).
  - **Native measurement.** Every objective of Lineage 4 is measured by a stored SPARQL query, run with the framework's measurement runner, never by IPage's own script. This came from the fourth stage revision of Lineage 4, decided by the Owner's ruling IP-R15. The revision also put the domain entity added after the Scope stage closed into the rebuilt Scope stage, so all five stages reproduce under the framework's verifier. The 28 script-measured objectives are withdrawn and stay in the record.
  - **The release check runs the framework's own checks.** `03-tooling/release_check_v1_4_0.py` reads the vendored framework. It checks evidence with the framework's evidence bridge, live lineages' stages with its pipeline verifier, and archived lineages with its archived digest check and IPage's ratchet baseline (Lineage 3, under the rules of its own day). It replaces release check 1.3.0, and IPage's own digest and evidence audits decide nothing. Before a release, `--record-facts` records the facts four objectives count (validator findings, changed paths, IPage's own monorepo commits).
  - **One live version** of every versioned file. Earlier briefs, reviews and reports of the boxes are in git history only.
- **Containment.** Under ruling IP-R11, the places Lineage 4's work may change now include the vendored framework and the work guard's files. The objective read 308 before this change, and 1.19.4 and 1.19.5 went out with it unread. It reads 0 now.
- **Open findings** of box 8's retrospective are recorded in the register and are replanned into the next sprints.
- **Release tags.** They are local only: GitHub refuses this session's tag pushes.

**Unplanned work:** the stage revision and the withdrawal of two requests made to the framework, under the Owner's ruling IP-R15 (2026-12-01).
