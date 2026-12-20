# M316 result · FiniteOrderFrontier_of and A4

Revision: the lane's last commit on branch M316 (base 6931591). Both statements are proved with the
three standard axioms. No GAP, no `sorry`, no change to a frozen statement.

## Per statement

| Statement | Status | `#print axioms` |
|---|---|---|
| `QS.FiniteOrderFrontier_of` (B4.4a ∧ B4.4b ∧ B4.4c → B4.4) | **proved** | `propext, Classical.choice, Quot.sound` |
| `QS.IsodynamicJoinInputs` (A4) | **proved** | `propext, Classical.choice, Quot.sound` |

Also standard axioms only: `QS.JoinInputs.speed_ne_zero` (A2, public), `QS.JoinSetting.meridian_inputs`,
`QS.JoinSetting.defect_transport`, `QS.JoinSetting.strain_eq`, `QS.ZeroJoinSetting.toJoinSetting`.
No new named open lemmas and no inherited `sorry` (the B4.1 proofs that B4.4 uses are merged).

## Checks (lean-pressure README, Proof checks 1)

* `swarm/sw lean-pressure M316 lake build QS.Proofs.IsodynamicJoinInputs QS.Proofs.FiniteOrderFrontier_of`:
  success (6451 jobs, cached; built locally only the modules missing from the cache: B4.1–B4.4a,
  J1 and the four new files). No warnings in the new files.
* `#print axioms` as above (`lean-pressure/scratch/M316ax.lean`, not in git).
* Frozen hashes of the five touched statement and definition files match `STATEMENTS.md`; no file in
  `QS/Defs/`, `QS/Statements/`, `QS/Data/` was added or edited, so no register row.
* Forbidden constructs: a grep of the four new files finds none; every file starts with `module`.
* The import closure of both proof modules (93 project modules) does not contain
  `QS.Proofs.AngularRigidity`. No tests in `QS/Tests/` read these statements.
* The full `check.sh` was not run (it builds everything); the orchestrator's batch check covers it.

## Files

| File | Content |
|---|---|
| `QS/Proofs/FiniteOrderFrontier_of.lean` | M308's fit ([swarm/M308/fit/](../M308/fit/README.md)), moved in unchanged in substance |
| `QS/Proofs/JoinInputsSetting.lean` | `QS.JoinSetting` and 34's setting lemmas from ZeroJoinFacts, Average, Reference, Shrink, Strain |
| `QS/Proofs/JoinInputsMeridian.lean` | 34's `meridian_collar` … `meridian_inputs` for `JoinSetting`, with `α c = A t₀` |
| `QS/Proofs/IsodynamicJoinInputs.lean` | A2 (`speed_ne_zero`), X318's `of_adapted`/`of_inputs`, `QS.IsodynamicJoinInputs.proof` |
| [copy_diff.txt](copy_diff.txt) | `diff -u` of the two copies against 34's chunks after the rename: only headers, section wrappers and the patches below |

## Route for A4, and where it departs from the sources

The source route is M287 §1.3 A4 and X318 result, items 2–3: generalize 34's `ZeroJoinSetting` and
`meridian_inputs` to an isodynamic join at any pairing. I followed it.

1. **Setting.** `QS.JoinSetting` is 34's `ZeroJoinSetting` without `leaves` (angular leaves on the
   whole band, false at an isodynamic join) and without `pairing_zero`, with the speed `a t₀ ≠ 0` as a
   field. `ZeroJoinSetting.toJoinSetting` shows 34's setting is a special case.
2. **Copies.** 34's lemmas about `ZeroJoinSetting` on the path to `meridian_inputs` were extracted by line
   range (NOTES.md, "Copies", revision 6931591) and renamed. The four readers of `leaves` and
   `pairing_zero` changed as X318 proposed:
   * `strain_eq`: `lie_eq_of_band` instead of 03's `identities.lie_eq` (no leaf variation);
   * `defect_transport`: stated at points with `∇Ψ ≠ 0`, proved as `defect_transport_of_band` with only the
     regular branch of `fderiv_parallelCurrentCoeff_comp`. `transport_bound` takes `∇Ψ ≠ 0`, which every
     point of an adapted `U` has (`Adapted.nonzero`), so the one caller in `estimates_of_slabs` supplies it;
   * `smooth_defect`: `contDiffOn_currentDefect` instead of 03's `defect_smooth`;
   * `pairing_profile`: `α c = A t₀`. The inverse of the radial primitive only needs `a t₀ ≠ 0`, as 34's
     collar already says. The value propagates to `meridian_collar`, `meridian_slabs`,
     `meridian_estimates` and `meridian_inputs`.
   Everything else is 34's proof text. The copies built at the first attempt.
3. **A2, the speed** (M287 §1.3 A2, X318 item 2). At zero pairing it is `no_common_zero`. Otherwise zero
   speed and the decomposition give `|B|² R = A B` on `S` (using `K = R` there), so `ρ|B| = |A|`.
   Constant strength on `S` then makes `ρ` constant on the compact leaf, which the height maximum and
   Lagrange exclude. That last step is M305's `x_not_const` with `top_point`, restated privately because
   `IsodynamicJoinGeometry.lean` has no `public section` and exports only J1. It is built on M305's public
   `lagrange`, `lagrange_const` and `eq_smul_of_perp`, not on Mathlib's `LagrangeMultipliers` as M287
   suggested.
4. **Translation.** X318's fit lemmas `of_adapted` and `of_inputs` (private copies) turn 34's `Adapted`
   and `Inputs` into A4's. 34's `Adapted` does not contain `S ⊆ U`; it comes from
   `Inputs.slabs.inside` at the largest radius, since `S ⊆ cthickening r₀ S ⊆ U`.

FiniteOrderFrontier_of follows M308's fit without change. The known side above `t₀` uses the proved
mirror `CommonLine.above`, not the hypothesis B4.4a, which is used only for agreement below.

## Proposed changes to frozen statements

None.

## What I noticed

* **A4 needs less than `Valid`.** The proof reads only `Core` and, inside A2 at nonzero pairing, the
  chart and constant strength of `S` (`leaves.chart`, `leaves.constant`). `leaves.angular` (primitive
  representations on the other leaves) is never used. At zero pairing `leaves` is not used at all. Put
  differently, `JoinSetting.meridian_inputs` holds for `Core` plus `a t₀ ≠ 0`.
* **A2 is now available to B4.4c and Proposition B.** `QS.JoinInputs.speed_ne_zero : d.Valid →
  d.a d.t₀ ≠ 0` is public in `QS.Proofs.IsodynamicJoinInputs`. X318's fit expects M317 to supply
  `speed : d.a d.t₀ ≠ 0` for `IsodynamicJoinTests`; this lemma gives it. M318's B4.4b and fixed-mode
  proofs can use `JoinSetting` and its lemmas (`QS.Proofs.JoinInputsMeridian`) in place of
  `ZeroJoinSetting` wherever angular leaves at `t₀` were in the way.
* **Duplication worth removing later.** About 1,100 lines of 34 now exist twice, once for
  `ZeroJoinSetting` and once for `JoinSetting`. Re-basing 34's own files on `JoinSetting` (through
  `toJoinSetting`) would delete the originals' proofs. That edits merged files and rebuilds 34's High chain,
  so I left it to the orchestrator. Similarly, making M305's `top_point` and `x_not_const` public (e.g.
  moving them to `IsodynamicJoinGeometryLocal`) would remove my private copies.
* `IsodynamicJoinGeometryLocal.lean` (M305) emits deprecation warnings (`ContinuousLinearMap.smul_apply`,
  `add_apply`). They are harmless and outside this lane.
* Tooling: in this session the Write tool refused a Python generator for the copies, so the copies were
  assembled with `sed -n` plus hand edits. `copy_diff.txt` makes the result reviewable all the same.
