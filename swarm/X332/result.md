# X332 · 25F and the splits of 25

**25F proved.** The frozen `QS.ConicCubicFrequency` has its proof in
[ConicCubicFrequency.lean](../../lean-pressure/QS/Proofs/ConicCubicFrequency.lean)
at `14651a2`. No new or inherited open lemma in this proof or N10. No
mathematical GAP and no proposed frozen changes. The separate build of
the rearranged old route is pending as **X332/splits**.

## Proof

I used the increment of 19 on J and both phases of both cubic pairs, with
no `CompatibleOn`, shear, quartic or extra row hypothesis. Two shortcuts
to [NL2a §5](../M329/NL2a.md#5-25f--coniccubicfrequency-proposed) were useful.

1. For the signed period T = π/ω, take the ring of functions agreeing on
   J with a T-periodic real analytic function on ℝ. It is closed under
   differentiation by openness of J and the derivative of a translate.
   The conic formula is strictly positive on the whole line since
   √(A²−1) < A. Thus k and 1/k lie in the ring, followed by σ and τ. At
   a = 1 the quadratic pair has the same period. Apply companion 20's
   [radial_low](../../lean-pressure/QS/Lib/ParticularAlgSource.lean)
   and [Inputs.column](../../lean-pressure/QS/Lib/ParticularAlgClosure.lean)
   to d.without 3. This handles quartics by degree and proves the needed
   extension of C₄₃ directly. There is no need to extend a whole model or
   prove three separate induction results on the disk recursion.
2. The analytic function of x = n l representing a₃₁ − 3a₃₃ inherits the
   period nT = aπ by the identity theorem. At a = 1 it changes sign under
   this shift, so it vanishes. Now for both a = 1 and a = 4/3 it has
   period 4π/3. The index-three wave is fixed by that shift. Averaging the
   forward and backward translates multiplies the index-one wave by
   −1/2, forcing it to vanish. At a = 1 the index-three wave therefore
   vanishes as well. A shift by −π/2 in each wave's own argument recovers
   the second real component. Both signs of n are covered.

## Helpers and splits

- [PressureSubarc](../../lean-pressure/QS/Lib/PressureSubarc.lean) supplies
  `RegularOn.mono`, `CompatibleOn.mono`, `ParticularThrough.mono`, `P5.mono`,
  `ActiveThroughAt.mono` and `PressureData.absentOn_of_inactive`. The latter
  uses the constant squared amplitude of just one oscillator.
- [CubicFirstExclusionTaylor](../../lean-pressure/QS/Proofs/CubicFirstExclusionTaylor.lean)
  supplies `P5.taylorRowsThrough` and reuses it at P6.
  `LowerAlgebraicAt.curvature_algebraic` now accepts any implicit r with
  final arguments `2 ≤ r` and `r ≤ 4`. The old consumer in
  `CubicFirstExclusion` passes those bounds at four.
- At `0836bd2` the five bounded-spin lemmas moved to
  `QS.Lib.ClockEndBalanceBoundedCore`, the three old-route local lemmas
  to `QS.Proofs.ClockCurveExclusionLocalSix`, and `Full.exclude` to
  `QS.Proofs.ClockCurveExclusionFullExclude`. All 38 theorem texts from the
  original three files were preserved verbatim. No edit to Curve or
  its heavy upstream modules. The old `bounded_parameters` hypothesis
  `hs` is unused and stays in place for this moves-only split.

## Verification

[Local output and timings](checks.txt), internally checked at `14651a2`.
Cached Lake builds and ten axiom queries passed for 25F and the helpers.
All ten return only `propext`, `Classical.choice`, `Quot.sound`.
Single-file `lake lean` took 3.42 s at 1,625,924 KiB peak RSS for 25F,
2.31 s at 1,502,380 KiB for PressureSubarc and 3.34 s at 1,599,676 KiB
for CubicFirstExclusionTaylor. The 205 frozen hashes pass, with no
forbidden hits in the ten changed Lean files.

Run `bash swarm/X332/check_splits.sh` from the root. M329's scan assumes
the original Bounded header, so the wrapper checks that precondition on
BoundedCore and asserts the actual closures separately. Both Local and
Spin went from 27 cut modules to zero. The new core, Full.exclude, 25F
and subarc helpers also reach none of the 101 or the old-route wrappers.

**Pending check.** The workstation lacks 158 current modules under Spin.
As diagnostics, the older workstation oleans accepted BoundedCore,
FullExclude, the three LocalSix declarations with temporary fresh names
and the updated CubicFirstExclusion. These diagnostics do not validate
the current old route. The [cluster request](cluster/README.md) at
`0836bd28b4ee851214689efffe43182b003402bc` covers the split timings,
the old 25 and 26 builds and the axiom audit on a private copy of
33884030. Only the independent 25F file changed in Lean after that pin.
The small driver test passed. The cluster login expired before submission.
The pressure guide reserves the combined check.sh for the orchestrator.
