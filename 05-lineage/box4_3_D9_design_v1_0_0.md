# Box 3, story D9 (successor) — design

IPage, Lineage 4, box 3, design task of the story "The release gate refuses a Delivery lineage that opens a box before its packages are chosen and its forecast discussed". Version 1.0.0, 2026-12-02. Corrected after the box's first review (analysis).

**Concern: architecture.** The gate runs the framework's rules for their parts, and IPage's rules for the parts the framework does not check.

**IPage's rules,** in IPage's one shapes file, version 1.4.0. Each binds a lineage with the framework's production role that a governance lineage governs:
- `ipo:DeliveryForecastOwnerShape`, code `IPP_FORECAST_OWNER:`. The forecast behind a checkpoint of such a lineage's objective must be discussed by the Owner (`forecastDiscussedBy backlog:Owner`), at or after it was made.
- `ipo:DeliveryBoxBasePlanShape`, code `IPP_BASEPLAN:`. Every opened box of such a lineage, its only box included, must have a current base plan with a start and an end.
- `ipo:DeliveryBoxPackageShape`, code `IPP_PACKAGE:`. Every opened box of such a lineage must be targeted by a package of that lineage that is placed on a roadmap.

**Release check 1.6.0, step 10.** Each probe in `05-lineage/probes` holds one fault. The step passes only on the refusal that carries the rule's code, and a missing probe fails it.
- IPage's shapes run on `probe_D9_owner_v1_0_0.ttl` (the forecast discussed by the Builder), `probe_D9_solebox_v1_0_0.ttl` (an only box with no base plan) and `probe_D9_nopackage_v1_0_0.ttl` (an opened box no package targets).
- The framework's validator runs on `probe_D9_packages_v1_0_0.ttl` (RNP_SPRINT_NOPKG), `probe_D9_forecast_v1_0_0.ttl` (FD_UNDISCUSSED) and `probe_D9_baseplan_v1_0_0.ttl` (BP_NOBASEPLAN, on a lineage with two boxes).
- The register must pass both IPage's shapes and the framework's validator.

**What moves.** A_Planning counts four planning deliverables (D9, D13, D14, D18) while they are unmet. It reads one less when this story is Done.
