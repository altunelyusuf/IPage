# Box 4, the framework take-up story — analysis

IPage, Lineage 4, box 4, analysis task of the story "The release gate runs the framework's current release, so a governance lineage and the production lineage it governs run together". Version 1.0.0, 2026-12-02.

**Question.** What changed between the vendored framework (5.5.49) and the framework's published release 5.5.52 that bears on IPage's register and gate?

**From the framework's changelog (releases 5.5.50 to 5.5.52) and a comparison of the two copies:**
- **Shapes 1.238.0 to 1.239.0, vocabulary 1.186.0 to 1.187.0, reference register 1.237.0 to 1.240.0.**
  - The concurrency rule (G104) now follows the governing link (G227) in both directions. This answers IPage's handover of 2026-12-02 (defect CT-S31): a governance lineage and the production lineage it governs, both active, are no longer read as unconnected. IPage's ruling IP-R19 rests on this.
  - Two rules on objective readings run once per check instead of once per pair of readings, with the same answers (defect CT-S29).
- **Tools.**
  - The story step (1.4.0) refuses the finish of a non-build task that changed a tool, the shapes or the vocabulary (story CT-S30).
  - The urgency tool (1.5.0) reads the archive.
  - Four of the framework's own probes have new versions (finding kind, lineage scope, story step, urgency tool).
  - None of these is a tool IPage's gate calls. The validator, the order check, the release item check, the measurement runner, the box tool, the work guard and its hooks keep their versions.
- **How to take a release up (practice guide 1.2.1).** Copy four files of one release together: the validator, the shapes, the vocabulary and the reference register. A newer validator alone applies no newer rule.

**Fact checked on IPage's register.** The register 0.76.0 holds conformant under 5.5.52's validator, shapes, vocabulary and reference register. On a copy in which Lineage 5 is set Scoped beside Lineage 4, the 5.5.49 copy refuses the pair as unconnected, and 5.5.52 is to accept it (verification).

**What the take-up needs.**
- The framework's folders of 5.5.52 are copied beside the earlier copies.
- The work guard's configuration, its hooks, its CI and the release check read the new copy. The release check already reads the newest copy.
- A probe of the governed pair is run at every release.
