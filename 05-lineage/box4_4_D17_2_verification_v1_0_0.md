# Box 4, story D17 (successor) — verification report

IPage, Lineage 4, box 4, verification task of the story "The release gate refuses a sprint with no review, or unfinished work not carried, re-ranked, into the next sprint". Version 1.0.0, 2026-12-02. Corrected after the box's first review. Sections 2 and 3 run at commit 5200572; sections 1 and 3a run at commit df089db, after IPR_CARRY was made to require re-planning after the review. Each run is on a fresh clone with the release tags copied in, the manifest written first, and the vendored framework 5.5.52.

**Criterion (AC4_D17_2).** The release check refuses each of these:
- a box closed with no review;
- a review that leaves a member story neither Done nor carried over;
- carried-over work that is not re-ranked and planned into a later box.

Each refusal comes from the framework's rule, or from IPage's rule for a part it does not check. Each fault has a planted probe that is run at every release and requires the rule's own words. The live register passes. X_Review reads 0 on the release that carries the story.

1. **The release check on the tree.** At df089db all 40 check lines are PASS, these among them:

```
PASS the register holds under IPage's own shapes (its lineage rules)
PASS the framework's rule on a box closed uncleaned refuses the planted probe D17_uncleaned
PASS IPage's rule IPR_NOREVIEW refuses the planted probe D17_noreview
PASS IPage's rule IPR_CARRY refuses the planted probe D17_carry
PASS IPage's rule IPR_CARRY refuses the planted probe D17_carry_noscore
PASS IPage's rule IPR_CARRY refuses the planted probe D17_carry_noplan
PASS IPage's rule IPR_CARRY accepts the planted probe D17_carry_ok
RELEASE CHECK: PASS
```
2. **Planted fault: a closed box of Lineage 5 with no review, in the live register.** In a copy, a Done box of Lineage 5 with no review was added:

```
FAIL the register conforms to the framework's shapes -- results     : 3 Violation
FAIL the register holds under IPage's own shapes (its lineage rules) -- ]
RELEASE CHECK: FAIL
```

   IPage's shapes on that copy name IPR_NOREVIEW, together with IPP_BASEPLAN and IPP_PACKAGE, because the planted box also has no base plan and no package.
3. **Planted fault: the carry-over rule removed.** In a copy, IPR_CARRY was deleted from IPage's shapes:

```
FAIL IPage's rule IPR_CARRY refuses the planted probe D17_carry
RELEASE CHECK: FAIL
```
3a. **Planted fault: IPR_CARRY back to accepting any other box.** The box's first review found that IPR_CARRY took a planning event into an earlier box as re-planning (defect D2). In a copy at df089db, with the rule's date condition removed:

```
FAIL IPage's rule IPR_CARRY refuses the planted probe D17_carry_noplan
RELEASE CHECK: FAIL
```
4. **The objective.** X_Review reads `= 1` now and `= 0` on a copy with the three stories of box 4 set Done. The reading on the release is taken at the box's close.

**Result.** Each part of the criterion holds on these runs.

**After the box's second review (defect N2), at 94c3dea.** IPR_CARRY now requires the box planned into to be a later box: not Done, and not started at or before the reviewed box.

5. **Clean clone of 94c3dea**, `release_check_v1_7_0.py --write-manifest`: 43 PASS lines, no FAIL, among them the refusals of `D17_carry_intodone` and `D17_carry_intoearlier`, and `D17_carry_ok` accepted.
6. **Planted fault in the live register.** A carried-over story of Lineage 5, re-ranked after the review and re-planned after it only into an earlier box already Done (the second review's case C5): IPage's shapes refuse it with `IPR_CARRY:`.
7. **Planted fault: the Done condition removed.** In a copy:

```
FAIL IPage's rule IPR_CARRY refuses the planted probe D17_carry_intodone
RELEASE CHECK: FAIL
```

**After the box's third review (defect M1).** IPR_CARRY's later box is now of the same lineage, Proposed, Ready or In Progress, and either started after the reviewed box or not started.

8. **Release check on a copy of the repaired tree** (`--write-manifest`): 52 PASS lines, no FAIL, among them the refusals of `D17_carry_nostartopen`, `D17_carry_otherlineage`, `D17_carry_intocancelled` and `D17_carry_plannedbefore`, and `D17_carry_ok` and `D17_carry_ok_started` accepted.
9. **Planted faults in the live register.** The third review's plants M1a (an open box with no start, planned the day before), M1b (a box of Lineage 4) and M1c (a dissolved box), with its D2 and N2: each review refused with `IPR_CARRY:`.
10. **Planted fault in the gate.** With the same-lineage condition removed: `FAIL IPage's rule IPR_CARRY refuses the planted probe D17_carry_otherlineage`, `RELEASE CHECK: FAIL`.

**After the box's fifth review (defects Q1, Q2, Q3).**

11. **Release check on a copy of the repaired tree**: 62 PASS lines, no FAIL, among them the refusals of `D17_closesother`, `D17_twostart`, `D17_heldbefore` and `D17_stringtime` with `IPW_FORM:`.
12. **The fifth review's plants in the live register.** q1 and q3 (a review for one box closing another), b_twostart (a reviewed box with two starts) and b_twoheld: each refused with `IPW_FORM:`.

**After the box's sixth review (defects U1, U3, U5).**

13. **Release check on a copy of the repaired tree** (`--write-manifest`): 66 PASS lines, no FAIL, among them the refusals of `D17_untypedreview`, `D17_wsjfscore`, `D17_untypedscore` and `D17_nostatebox` with `IPW_FORM:`.
14. **The sixth review's plants in the live register.** u0, u1, u1b (an untyped node closing a box and flagging carry-over), u3 and u3untyped (a score with two times), u5 and u5r (a box with no state), u7: refused with `IPW_FORM:`; u6, u8, u9: refused with `IPR_CARRY:`. Its controls u1ok, u1okb, u1none and u3single are accepted.
15. **Planted faults in the gate.** With scores found by class only: `FAIL IPage's rule IPW_FORM refuses the planted probe D17_wsjfscore` and `... D17_untypedscore`. Without a box's required state: `FAIL ... D17_nostatebox`. `RELEASE CHECK: FAIL` each time.

**After the box's seventh review (defects V1, V2).**

16. **Release check on a copy of the repaired tree** (`--write-manifest`): 68 PASS lines, no FAIL, among them the refusals of `D17_untypedoutscope` and `D17_untypeddissolve` with `IPW_FORM:`. The live register meets the 185 generated domain shapes.
17. **The seventh review's plants in the live register.** v1_untyped_outscope and v3_untyped_dissolve: refused with `IPW_FORM:`. v2_psd_outscope (an owner-decided, typed partial-scope declaration) is accepted: the framework's own path, sent to the retrospective (its O1).
18. **Planted fault in the gate.** With the generated shape for ContainerDissolution removed: `FAIL IPage's rule IPW_FORM refuses the planted probe D17_untypeddissolve`, `RELEASE CHECK: FAIL`.

**After the box's eighth review (W1, its O1).**

19. **Release check on a copy of the repaired tree**: 72 PASS lines, no FAIL, among them `IPage's rule IPR_NOREVIEW refuses the planted probe D17_noclose`, `IPage's rule IPR_MOVED refuses the planted probe D17_silentmove` and `IPage's rule IPR_MOVED accepts the planted probe D17_replannedbefore_ok`.
20. **Planted faults in the gate.** With IPR_NOREVIEW back to any review naming the box: `FAIL ... D17_noclose`. Without IPR_MOVED: `FAIL ... D17_silentmove`. `RELEASE CHECK: FAIL` each time.

**After the box's ninth review (X1, its O1, O2).**

21. **Release check on a copy of the repaired tree**: 76 PASS lines, no FAIL, among them `IPage's rule IPR_LEFT refuses the planted probe D17_substory`, the same for `D17_leftdefect`, `IPage's rule IPW_FORM refuses the planted probe D17_substory`, and `IPage's rule IPR_LEFT accepts the planted probe D17_left_ok`.
22. **The ninth review's plants on its own base in the live register.** e_substory: refused with `IPR_LEFT:` and `IPW_FORM:`; e_defect, e_ctl, b_cancel: refused with `IPR_LEFT:`.
23. **Planted faults in the gate.** Without IPR_LEFT: `FAIL ... IPR_LEFT refuses the planted probe D17_substory` and `... D17_leftdefect`. Without the no-extension shape: `FAIL IPage's rule IPW_FORM refuses the planted probe D17_substory`. `RELEASE CHECK: FAIL` each time.

**After the box's tenth review (Y1, its O1, O2).**

24. **Release check on a copy of the repaired tree**: 79 PASS lines, no FAIL; the probes `D17_hasmember` (IPW_FORM), `D17_cancelledaway` (IPR_MOVED) and `D17_outscope_notowner` (IPR_LEFT) are refused.
25. **Planted fault in the gate.** Without the direction shape: `FAIL IPage's rule IPW_FORM refuses the planted probe D17_hasmember`, `RELEASE CHECK: FAIL`.

**After the box's eleventh review (Z1, Z2, its O1, O2).**

26. **Release check on a copy of the repaired tree**: 81 PASS lines, no FAIL, among them the refusals of `D17_localinverse` and `D17_sameas` with `IPW_FORM:`.
27. **Planted fault in the gate.** Without the facts-only shape: `FAIL IPage's rule IPW_FORM refuses the planted probe D17_substory`, `... D17_localinverse`, `... D17_sameas`; `RELEASE CHECK: FAIL`.

**After the box's twelfth review (A1, A2, its O4, O5).**

28. **Release check on a copy of the repaired tree**: 83 PASS lines, no FAIL; the probes `D17_importaxiom` and `D17_headeronnode` are refused with `IPW_FORM:`.
29. **Planted fault in the gate.** With any import allowed: `FAIL IPage's rule IPW_FORM refuses the planted probe D17_importaxiom`, `RELEASE CHECK: FAIL`.

**After the box's thirteenth review (B1, its O3, O4).**

30. **Release check on a copy of the repaired tree**: 84 PASS lines, no FAIL, among them `IPage's rule IPW_FORM refuses the planted probe D17_secondheader`. The one-header rule reads lineage registers only (graphs with a backlog lineage), so the page ontology, checked with its T-box merged in, is not held to it.

**After the box's fourteenth review (E1, E2, E3, its O2, O3, O4).**

31. **Release check on a copy of the repaired tree**: 88 PASS lines, no FAIL, among them the refusals of `D17_closedopen` (IPW_FORM), `D17_planback` (IPR_CARRY), `D17_moveother` (IPR_MOVED), and `check 5 counts the planted probe D16_emptyname as a failure`.
32. **Planted faults in the gate.** Without the closed-box shape: `FAIL IPage's rule IPW_FORM refuses the planted probe D17_closedopen`. Without check 5's name safety: `FAIL check 5 counts the planted probe D16_emptyname as a failure`. `RELEASE CHECK: FAIL` each time.

**After the box's fifteenth review (F1, F2, its O1, O2).**

33. **Release check on a copy of the repaired tree**: 92 PASS lines, no FAIL, among them the refusals of `D17_naivetime` (IPW_FORM) and `D17_tie` (IPR_CARRY), and the acceptance of `D17_completed_ok` (IPR_CARRY) and `D17_movechain_ok` (IPR_MOVED).
34. **The fifteenth review's plants in the live register.** t_earlier_naive, t_planback_naive, t_moved_naive: refused with `IPW_FORM:`; t_planback_tie: refused with `IPR_CARRY:`; t_completed and t_movechain: accepted.
35. **Planted fault in the gate.** Without the time-zone pattern: `FAIL IPage's rule IPW_FORM refuses the planted probe D17_naivetime`, `RELEASE CHECK: FAIL`.

**After the box's sixteenth review (G1, G2, G3, its O3, O5).**

36. **Release check on a copy of the repaired tree**: 94 PASS lines, no FAIL, among them the refusals of `D17_donelater` (IPR_LEFT) and `D17_intoended` (IPR_CARRY); the passing probes now record their Done stories' finish times and are accepted.
37. **Planted fault in the gate.** With IPR_LEFT back to reading the state today: `FAIL IPage's rule IPR_LEFT refuses the planted probe D17_donelater`, `RELEASE CHECK: FAIL`.
