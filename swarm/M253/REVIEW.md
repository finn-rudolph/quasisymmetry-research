# M253 proof review · Rank-one disk reconstruction (12)

**ACCEPTED for the source comparisons, the degree induction and the reduction to `jet_velocity`.**
[The assigned theorem](../../lean-pressure/QS/Lib/RankDiskPhysical.lean#L145)
remains **open** on that single lemma. [Statement 12](../../lean-pressure/QS/Statements/RankOneDisk.lean#L14)
also depends on `exists_gauged_disk` and `rows`. The separate witness remains open.

## Check at the requested revision

I ran `SW_CORES=8-11 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure M253 check.sh`
in the clean worktree at `45c5a85319f2f6d118d4f8918dcbf6bfa87b5e7a`.
**PASS**, exit 0 in 2 min 28.6 s including the shared check queue, in a 4096 MiB scope.
No comparator was requested or run. This covers the final changes that the
[lane report](result.md) left unchecked.

| Check | Result |
|---|---|
| Register | 174 rows, 136 frozen, 719 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. Across the package 54 declarations use `sorry` directly. |
| Axiom audit | 13,421 declarations outside tests. Only `Classical.choice`, `Quot.sound`, `propext` and the development allowance for `sorryAx` in proofs and libraries. |

Relative to launch `9bdd9f0`, M253 added 14 `RankDiskReconstruct*` libraries and
replaced the body of `reconstructed` in `RankDiskPhysical`, retaining its type.
The other two placeholders in that file are unchanged. Of the 580 declarations
in the new modules, 570 are free of `sorryAx`. The other ten are `jet_velocity`
and nine declarations in [RankDiskReconstructLinks](../../lean-pressure/QS/Lib/RankDiskReconstructLinks.lean#L68).

## Which parts are proved

I inspected the axiom audit and ran the checker's `qsCheckSorries` on the affected
intermediate declarations via `swarm/sw lean-pressure M253 lake env lean --stdin`.
Names below are in `QS.RankDisk` unless qualified.

| Result | Status or exact open dependencies |
|---|---|
| `jetPoly_comp`, `jet_shear`, `jet_potential`, `jet_multiplier_flat` | Proved. These cover one-sided profile composition, shear, the potential through degree five and flatness of the multiplier at every order. |
| `jet_normalized`, `jet_force`, `sourcePivots_of_links`, `longitudinal_close` | Proved. The physical $q$ and $\Lambda$ agree with the recurrence through degrees four and three respectively. |
| `actualShape_linear`, `actualShape_free`, `selectFree_eq_of_curl`, `shape_close`, `curl_step` | Proved. The induction takes the pivot equations as hypotheses. |
| `norm_of_velocity`, `area_of_velocity`, `pairing_of_velocity` | Proved with the velocity comparison explicit as a hypothesis and the relevant source comparison for area or pairing. |
| `jet_norm`, `jet_area`, `jet_pairing_E`, `jet_tangent`, `jet_curl`, `shapePivots_of_links`, `shape_close_actual`, `reconstructed_of_links`, `rows_of_links` | `jet_velocity` |
| `reconstructed` | `jet_velocity` |
| `reconstruction`, `hasRows_of_isStrengthDisk` | `jet_velocity`, `rows` |
| `QS.RankOneDisk.proof` | `exists_gauged_disk`, `jet_velocity`, `rows` |

I also checked two implications on stdin. From `IsStrengthDisk` and $H_{xy}(0)=0$
alone I obtained both [source fields of `Reconstructed`](../../lean-pressure/QS/Defs/PhysicalRankOneRows.lean#L61).
Adding the conclusion of `jet_velocity` as a local hypothesis, I assembled
`ShapePivots` from the three `*_of_velocity` lemmas, the linear data and the
free coefficient. Applying `shape_close` and `curl_step` gave all of
`d.Reconstructed` and all nine rows for $2\le m\le4$, $0\le i<m$.
Both checks used only the three standard axioms. Neither needed a branch hypothesis.

I separately checked that [`rows_of_links hd hdiag`](../../lean-pressure/QS/Lib/RankDiskReconstructLinks.lean#L187)
fits the existing [`rows` signature](../../lean-pressure/QS/Lib/RankDiskPhysical.lean#L152)
directly. The brief reserved that lemma. A future edit can remove its separate
`sorry` immediately, leaving the shared dependence on `jet_velocity`.

## New open lemma

**ACCEPTED as an exact, plausible and smaller obligation.** The only new
`sorry` is the whole body of [`jet_velocity`](../../lean-pressure/QS/Lib/RankDiskReconstructVelocity.lean#L76).

```lean
theorem jet_velocity (hd : IsStrengthDisk V B p d) (hdiag : BoozerDisk.jet d.H 1 1 = 0) :
    Close 5 (actualField d) (d.data.velocity (actualShape d)) := sorry
```

[`Close 5`](../../lean-pressure/QS/Lib/RankDiskReconstructStep.lean#L41)
compares all three components in total degrees 0 through 4 at every longitude.
The left side uses the jets of $dX(Y)$ projected onto the scaled Frenet basis.
The right side applies the [velocity formula](../../lean-pressure/QS/Defs/RankOneRows.lean#L25)
to degree-five jets of the **actual** displacement. It makes no assertion that
the recursive shape agrees with that displacement. It assumes no rows or pivots.
Every caller has `hd` and `hdiag` already. In the outer proof these come from
[`hcov.disk` and the diagonal gauge](../../lean-pressure/QS/Proofs/RankOneDisk.lean#L18).

For the geometric check write $z=y+sx$, $\widetilde H=H(x,z-sx)$ and
$U=(n,v,w)$ for the actual displacement components. Evaluate $q$ and
$\rho$ at $y=z-sx$ in the moving coordinates. Pushing forward
$(q,-H_y,H_x)$ gives
$\mathcal D=q\partial_l-\widetilde H_z\partial_x+(\widetilde H_x+qs'x)\partial_z$.
With $e_1=N/k$, $e_2=kL$, $K=k^2$ and $L_0=k'/k$,
[the Frenet equations](../../lean-pressure/QS/Lib/RankDiskFrame.lean#L53) give

$$
 e_1'=-L_0 e_1+(\tau/K)e_2-T,\qquad
 e_2'=-K\tau e_1+L_0 e_2,\qquad T'=K e_1 .
$$

Applying $\mathcal D$ to $\gamma+n e_1+v e_2+wT$ gives the components
$\mathcal D U+q(-L_0n-K\tau v+Kw,\ L_0v+\tau n/K,\ 1-n)$,
as in [X157](../X157/disk.md#L61). One transverse derivative costs one
degree, so degree five for $U$ and $\widetilde H$ and degree four for $q$
suffice. [`jet_potential`](../../lean-pressure/QS/Lib/RankDiskReconstructPotential.lean#L116)
uses the diagonal gauge to omit the mixed quadratic term. The source
comparison is independent of `jet_velocity`. For the remaining longitudinal
derivative, [joint smoothness of the chart](../../lean-pressure/QS/Defs/RankOneDisk.lean#L76),
[smooth tilt](../../lean-pressure/QS/Lib/RankDiskAxis.lean#L97) and positive
curvature allow the longitude derivative at fixed $(x,z)$ to commute with the
transverse jets near each center. [`cf_D`](../../lean-pressure/QS/Lib/RankDiskJet.lean#L172)
already gives the coefficientwise derivative on polynomials. The corresponding
commutation for physical jets and its use in the frame calculation remain open.

The [induction](../../lean-pressure/QS/Lib/RankDiskReconstructInduction.lean#L352)
recovers [the actual $[x^m z^0]v$](../../lean-pressure/QS/Lib/RankDiskReconstructLinks.lean#L114)
in both orientations. In L ($b=0$) the recurrence keeps the supplied coefficient.
In V ($b=1$), and more generally for $b\ne0$, the trial shape with the actual
coefficient already agrees through degree $m$. Its curl column $i=1$ fixes
the coefficient since the change is $-m(m-1)bK f_m$ and $K>0$.
This avoids assuming the final rows to prove reconstruction.

## GAPs and frozen statements

The lane reported no GAP. I found no change to the source mathematics and
no missing hypothesis. No frozen statement change was proposed or made.

* [RankDiskReconstructVelocity.lean line 73](../../lean-pressure/QS/Lib/RankDiskReconstructVelocity.lean#L73)
  has a factor error in the comment. The tangent term of $(N/k)'$ is $-T$.
  The comment prints $-K T$. I separately verified $\langle T,(N/k)'\rangle=-1$
  in Lean from smoothness, unit speed and positive curvature with only the
  three standard axioms. The frozen formula correctly uses $q(1-n)$.
* [RankDiskPhysical.lean line 143](../../lean-pressure/QS/Lib/RankDiskPhysical.lean#L143)
  still calls all six physical links open. The two source links are proved.
  The other four share the single frame obligation. For the normalized residual
  in the following `rows` comment, the curl is
  $d_\perp(\rho/F)\wedge d_\perp\widetilde H$ in moving coordinates.
  The [pairing identities](../../lean-pressure/QS/Lib/RankDiskReconstructPairing.lean#L155)
  include the factor $1/F$. The [flatness proof](../../lean-pressure/QS/Lib/RankDiskReconstructFlat.lean#L33)
  uses the power-one bound and criticality.

## Graph evidence

For [f5853066](../../knowledge/graph/f5853066.md) these lines cover the physical
source equations on a diagonal strength disk, the two conditional inductions
and flatness on a strength disk. The full physical implication of 12 remains open.

Lean: QS.RankDisk.sourcePivots_of_links, commit 45c5a85319f2f6d118d4f8918dcbf6bfa87b5e7a, check passed

Lean: QS.RankDisk.longitudinal_close, commit 45c5a85319f2f6d118d4f8918dcbf6bfa87b5e7a, check passed

Lean: QS.RankDisk.shape_close, commit 45c5a85319f2f6d118d4f8918dcbf6bfa87b5e7a, check passed

Lean: QS.RankDisk.jet_multiplier_flat, commit 45c5a85319f2f6d118d4f8918dcbf6bfa87b5e7a, check passed

## Package status

The check reports **88 frozen proof entries, 37 proved and 51 open**.
Each open entry lists every reachable named `sorry` as printed by the checker.

| Proof | Status or named `sorry` dependencies |
|---|---|
| `QS.ActiveClockField.proof` | `QS.ActiveClockField` |
| `QS.ActiveClockField_witness.proof` | `QS.ActiveClockField_witness` |
| `QS.AngularDefect.proof` | proved |
| `QS.AngularDefect_witness.proof` | proved |
| `QS.AngularRigidity.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.DefiniteCircle`, `QS.FormalRotation`, `QS.NonzeroPairingJoin`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.jet_velocity`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ResonantBand.frenet_moment`, `QS.ZeroHessianRotation`, `QS.ZeroPairingJoin` |
| `QS.AngularRigidity_witness_resonant.proof` | proved |
| `QS.AngularRigidity_witness_varying.proof` | proved |
| `QS.AxialStrength.proof` | proved |
| `QS.AxialStrength_witness.proof` | proved |
| `QS.BinormalKernelRotation.proof` | `QS.BinormalKernelRotation` |
| `QS.BinormalKernelRotation_witness.proof` | proved |
| `QS.BinormalMixedRigidity.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.jet_velocity`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced` |
| `QS.BinormalMixedRigidity_witness.proof` | `QS.BinormalMixedRigidity_witness` |
| `QS.BinormalSliceRigidity.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.jet_velocity`, `QS.RankDisk.rows`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes` |
| `QS.BinormalSliceRigidity_witness.proof` | `QS.BinormalSliceRigidity_witness` |
| `QS.BinormalTraceRotation.proof` | `QS.BinormalTraceRotation` |
| `QS.BinormalTraceRotation_witness.proof` | proved |
| `QS.CircleRotation.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.FormalRotation`, `QS.NonzeroPairingJoin`, `QS.ResonantBand.frenet_moment`, `QS.ZeroHessianRotation` |
| `QS.CircleRotation_witness.proof` | proved |
| `QS.ClockCurveExclusion.proof` | `QS.ClockCurveExclusion` |
| `QS.ClockCurveExclusion_witness.proof` | `QS.ClockCurveExclusion_witness` |
| `QS.ClosedFrenetCircle.proof` | proved |
| `QS.ClosedFrenetCircle_witness.proof` | proved |
| `QS.CoreActionExtension.proof` | proved |
| `QS.CoreActionExtension_witness.proof` | proved |
| `QS.CubicFirstExclusion.proof` | `QS.CubicFirstExclusion` |
| `QS.CubicFirstExclusion_witness.proof` | `QS.CubicFirstExclusion_witness` |
| `QS.DefiniteBoozerDisk.proof` | `QS.DefiniteBoozerDisk` |
| `QS.DefiniteBoozerDisk_witness.proof` | `QS.DefiniteBoozerDisk_witness` |
| `QS.DefiniteCircle.proof` | `QS.DefiniteCircle` |
| `QS.DefiniteCircle_witness.proof` | `QS.DefiniteCircle_witness` |
| `QS.ForceFreeProfile.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.DefiniteCircle`, `QS.FormalRotation`, `QS.NonzeroPairingJoin`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.jet_velocity`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ResonantBand.frenet_moment`, `QS.ZeroHessianRotation`, `QS.ZeroPairingJoin` |
| `QS.ForceFreeProfile_witness.proof` | proved |
| `QS.FormalRotation.proof` | `QS.FormalRotation` |
| `QS.FormalRotation_witness.proof` | proved |
| `QS.IndependentClockDimension.proof` | `QS.IndependentClockDimension` |
| `QS.IndependentClockDimension_witness.proof` | `QS.IndependentClockDimension_witness` |
| `QS.IndependentClockExclusion.proof` | `QS.IndependentClockExclusion` |
| `QS.IndependentClockExclusion_witness.proof` | `QS.IndependentClockExclusion_witness` |
| `QS.JointBoozerAtlas.proof` | proved |
| `QS.JointBoozerAtlas_witness.proof` | proved |
| `QS.MagneticTimeAnalytic.proof` | proved |
| `QS.MagneticTimeAnalytic_witness.proof` | proved |
| `QS.NonzeroPairingJoin.proof` | `QS.NonzeroPairingJoin` |
| `QS.NonzeroPairingJoin_witness.proof` | proved |
| `QS.ParticularAlgebraicity.proof` | `QS.ParticularAlgebraicity` |
| `QS.ParticularAlgebraicity_witness.proof` | `QS.ParticularAlgebraicity_witness` |
| `QS.ParticularConics.proof` | `QS.ParticularConics` |
| `QS.ParticularConics_witness.proof` | `QS.ParticularConics_witness` |
| `QS.ParticularPlaces.proof` | `QS.ParticularPlaces` |
| `QS.ParticularPlaces_witness.proof` | `QS.ParticularPlaces_witness` |
| `QS.PeriodicMomentRigidity.proof` | proved |
| `QS.PeriodicMomentRigidity_witness.proof` | proved |
| `QS.PreferredHelicity.proof` | `QS.PreferredPlane_meridian` |
| `QS.PressureP6Rigidity.proof` | `QS.PressureP6Rigidity` |
| `QS.PressureP6Rigidity_witness.proof` | `QS.PressureP6Rigidity_witness` |
| `QS.PressureRigidity.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.DefiniteCircle`, `QS.FormalRotation`, `QS.NonzeroPairingJoin`, `QS.PreferredPlane_meridian`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.jet_velocity`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ResonantBand.frenet_moment`, `QS.ZeroHessianRotation`, `QS.ZeroPairingJoin` |
| `QS.PressureRows.proof` | `QS.PressureRows` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | proved |
| `QS.PrimitiveRanks_witness.proof` | proved |
| `QS.PropagateRotation.proof` | `QS.NonzeroPairingJoin`, `QS.ZeroPairingJoin` |
| `QS.PropagateRotation_witness.proof` | proved |
| `QS.QuarticRigidity.proof` | `QS.QuarticRigidity` |
| `QS.QuarticRigidity_witness.proof` | `QS.QuarticRigidity_witness` |
| `QS.RadialTransport.proof` | `QS.RadialTransport` |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness` |
| `QS.RankOneCircle.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.jet_velocity`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness` |
| `QS.RankOneDisk.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.jet_velocity`, `QS.RankDisk.rows` |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness` |
| `QS.RegularAngularAction.proof` | proved |
| `QS.RegularAngularAction_witness.proof` | proved |
| `QS.ResonantAzimuthal.proof` | `QS.ResonantBand.frenet_moment` |
| `QS.ResonantAzimuthal_witness.proof` | proved |
| `QS.SingularDefectBounds.proof` | proved |
| `QS.SingularDefectBounds_witness.proof` | proved |
| `QS.TransverseKernelRigidity.proof` | `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness` |
| `QS.ZeroHessianCircle.proof` | proved |
| `QS.ZeroHessianCircle_witness.proof` | proved |
| `QS.ZeroHessianMoments.proof` | proved |
| `QS.ZeroHessianMoments_witness.proof` | proved |
| `QS.ZeroHessianRotation.proof` | `QS.ZeroHessianRotation` |
| `QS.ZeroHessianRotation_witness.proof` | proved |
| `QS.ZeroHessianRotation_witness_quartic.proof` | proved |
| `QS.ZeroPairingJoin.proof` | `QS.ZeroPairingJoin` |
| `QS.ZeroPairingJoin_witness.proof` | proved |
