# M250 proof review · 34 ZeroPairingJoin

**ACCEPTED for the reduction. Companion 34 remains open in Lean.** The zero mode and the summation argument are
proved. The only missing inputs to 34 are `QS.zeroJoin_fixed_mode` and `QS.zeroJoin_high_modes`. Both are genuine
analytic subproblems. The suggested frame orientation and the optional isodynamic route need corrections before
reuse.

## Independent check

I ran `SW_CORES=4-5 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure M250 check.sh` at the clean revision
`422bb0deb276eb3f0dfd705a993c60bdc1415317`. **PASS**, exit 0, in 4 min 19 s including the shared audit queue, with
a 4096 MiB cap. No comparator was requested or run.

| Check | Result |
|---|---|
| Register | 174 rows and 712 project files. All 136 frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build | 8,746 jobs including tests, exit 0. Across the package 57 declarations use `sorry`. |
| Axiom audit | 12,830 declarations outside tests. Only `propext`, `Classical.choice`, `Quot.sound` and the development allowance for `sorryAx` in proofs and library modules. |

Relative to launch `eddbf52`, the Lean changes are confined to 19 new `ZeroJoin*` proof modules and the proof of
34. I filtered the fresh axiom audit by those 20 modules. Of 229 declarations, 225 are free of `sorryAx`. The four
exceptions are the two named estimates, `QS.zeroJoin_local` and `QS.ZeroPairingJoin.proof`.

| Relevant result | Status at this commit |
|---|---|
| `QS.zeroJoin_orbit_comparison`, `QS.zeroJoin_mean_mode` | Proved |
| `QS.eq_zero_on_slab_of_modes`, the file-local `collar_of_open` | Proved under their stated premises |
| `QS.zeroJoin_local`, `QS.ZeroPairingJoin.proof` | Depend on `QS.zeroJoin_fixed_mode` and `QS.zeroJoin_high_modes` |
| `QS.ZeroPairingJoin_witness.proof` | Proved, unchanged |
| `QS.PropagateRotation.proof` (35) | Depends on both estimates and `QS.NonzeroPairingJoin` (33) |

The two new obligations also reach `QS.AngularRigidity.proof`, `QS.ForceFreeProfile.proof` and
`QS.PressureRigidity.proof`. The full table below records their other dependencies.

## What the reduction establishes

[Companion 34](../../lean-pressure/QS/Statements/ZeroPairingJoin.lean) asks for the **same** unit rotation on all
full leaves in an open interval around $t_0$ inside $D$. On the regular angular band with the given action, the
input is flat agreement on $S=\{x\in V:s(x)=t_0\}$ with $A(t_0)=0$. Neither side needs prior agreement. Nearby
zeros of $A$ are unrestricted, pressure may be constant, and the defect may be transported.

* [`ZeroJoinSetting`](../../lean-pressure/QS/Proofs/ZeroJoinEstimates.lean#L39) packages the frozen assumptions at
  $t_0$. The [caller](../../lean-pressure/QS/Proofs/ZeroPairingJoin.lean#L39) gets $t_0\in I$ from
  $t_0\in D\subseteq I$. The [radial primitive](../../lean-pressure/QS/Proofs/ZeroJoinLocal.lean#L100) supplies the
  only extra premise `hc` of both estimates by taking $c=\widehat\Psi(t_0)$. No conclusion about a collar is used
  to build these inputs.
* Orders zero and one of flatness give $K=R$ and $Dv=0$ on $S$ for $v=K-R$. The free action agrees there with the
  rotation. The compact leaf, its thickenings and the slabs are invariant under rotation. The no-common-zero
  hypothesis gives $a(t_0)\ne0$, so the radial primitive is locally injective. The
  [slabs shrink to the leaf](../../lean-pressure/QS/Proofs/ZeroJoinShrink.lean#L133). The
  [orbit comparison](../../lean-pressure/QS/Proofs/ZeroJoinCompare.lean#L66) and
  [period integral](../../lean-pressure/QS/Proofs/ZeroJoinMean.lean#L53) give the zero mode with no assumption that
  the action preserves a thin slab.
* [`QS.eq_zero_on_slab_of_modes`](../../lean-pressure/QS/Proofs/ZeroJoinLocal.lean#L27) is proved with the three
  mode bounds as explicit premises. The common positive radius can be chosen first. For each sign the proof
  combines a finite set of fixed frequencies with a summable tail, using $1/n^2\le 2/(1+n^2)$ for $n\ne0$. Fourier
  inversion halves any common component bound, forcing zero on a slab.
  [`QS.zeroJoin_local`](../../lean-pressure/QS/Proofs/ZeroJoinLocal.lean#L93) uses both open estimates to get
  equality on an open neighbourhood from the two sides.
  [`collar_of_open`](../../lean-pressure/QS/Proofs/ZeroPairingJoin.lean#L20) is proved independently. Leaf
  continuity gives the entire nearby tori and openness of $D$ lets the interval be restricted to $D$.

## Verdict on the two new `sorry` lemmas

Both are precise, plausible and strictly smaller tasks. The fixed-mode estimate leaves a potentially uncontrolled
tail. The tail estimate leaves finitely many low modes. Each is used with its stated quantifiers in the
[local argument](../../lean-pressure/QS/Proofs/ZeroJoinLocal.lean#L106).

Write $\psi$ for the rotational average of $\Psi$. On either side $\tau=\pm1$,
[the slab](../../lean-pressure/QS/Proofs/ZeroJoinSlab.lean#L35) cuts the closed $r$-thickening of $S$ by
$0\le\tau(\psi-c)\le\epsilon$. For each sufficiently small fixed $r>0$, shrinking puts these slabs inside any
smaller collar for sufficiently small $\epsilon$. They contain $S$, so any common bound $M$ on $|v_i|$ is
nonnegative and $F=\sup\|v\|\le\sqrt{3}M$. If $F=0$, rotation invariance makes all modes zero. Otherwise X155's
little-o bounds in $F$ imply the required bounds for **every** such $M$. Rotating the vector back freezes the
equivariant frame at the base point. Thus $a_n=y_n-Lu_n$ and bounded frame coefficients transfer the scalar bounds
to the Cartesian components without shifting frequency. The generic
[frame lemma](../../lean-pressure/QS/Proofs/ZeroJoinFrame.lean#L93) proves this linear combination given
equivariance and continuity.

1. **[`QS.zeroJoin_fixed_mode`](../../lean-pressure/QS/Proofs/ZeroJoinEstimates.lean#L69) — ACCEPTED as an open
   subproblem.** For each fixed integer $n\ne0$ and $\eta>0$, the bound is $\eta M$ for all sufficiently small
   widths, uniformly in point and component. The width may depend on $n$. [X155 §3](../X155/continuation.md#L110)
   and [its review §2](../X155/REVIEW.md#L37) bound the larger six-component system. Normalizing all six components
   bounds $U=A s_0$ without bounding the normalized $s_0$. Integrating the unmultiplied row gives $h-U=2A'u$ in the
   limit, and the return estimate gives $hU=0$ without dividing by $A$. At a point of nonzero curvature the
   imaginary coefficient $i n k$ then forces $u=0$. The reference estimates with derivatives, frame equations and
   normalized limit still need formal proofs.
2. **[`QS.zeroJoin_high_modes`](../../lean-pressure/QS/Proofs/ZeroJoinEstimates.lean#L94) — ACCEPTED as an open
   subproblem.** One cutoff $n_0$ precedes $\eta$. For a common range of widths the bound is $\eta M/n^2$ for every
   nonzero $|n|\ge n_0$. This matches [X155 (11)](../X155/continuation.md#L133). With $\delta=1/(4(J_0+1))$, the
   powers of $F$ are $2-\delta(J_0+1/2)$ and $1+\delta/2$, both greater than one. The finite cover and uniform
   polynomial approximation choose $n_0$ independently of the desired smallness.
   [The geometry argument](../X155/geometry.md#L93) gives finite **mixed** order at each point. The flux bound of
   ten applies on a dense open set. The general operator identity, this finite-order argument and the passage to
   uniform estimates in charts remain open in Lean.

[M191](../M191/result.md#L15) gives general algebra for the first factor under its patch hypotheses and parts of
the second factor. [M197](../M197/result.md#L25) checks degree and leading coefficient for a prescribed input jet.
That example cannot supply the general identity. Neither is a current dependency of 34. The separately built node,
interpolation, return, curvature, Fourier decay, strain, reference and equivariance lemmas are useful inputs. In
particular, [`strain_reference_error`](../../lean-pressure/QS/Proofs/ZeroJoinStrain.lean#L140) is a pointwise
inequality. The required estimates after differentiation still have to be derived.

## GAPs, corrections and frozen statements

M250 reports no GAP. I found no mathematical gap in the conditional reduction and no proposed change to a frozen
statement. The following corrections concern the report and comments.

* [The file table](result.md#L109) labels both final steps proved. Only the implications with explicit premises are
  closed. `QS.zeroJoin_local` and `QS.ZeroPairingJoin.proof` depend on both estimates. Comments in
  [ZeroPairingJoin](../../lean-pressure/QS/Proofs/ZeroPairingJoin.lean#L12) and
  [ZeroJoinLocal](../../lean-pressure/QS/Proofs/ZeroJoinLocal.lean#L16) still list the proved orbit comparison as
  open.
* [The dependency summary](result.md#L17) understates the rotation helpers.
  [`ZeroJoinTorus`](../../lean-pressure/QS/Proofs/ZeroJoinTorus.lean#L61) also uses `rotatePoint_eq_rotateCLM`,
  `rotateCLM_apply` and [`lipschitzWith_rotationField`](../../lean-pressure/QS/Proofs/ZeroJoinTorus.lean#L89). The
  only statement module in the import closure of 34's proof is its own. Neither 35 nor 40 enters.
  [The observation on hypotheses](result.md#L165) applies to the zero-mode and summation arguments. The separate
  [strain](../../lean-pressure/QS/Proofs/ZeroJoinStrain.lean#L69) and
  [transport](../../lean-pressure/QS/Proofs/ZeroJoinStrain.lean#L96) lemmas pass `h.leaves` to 03.
  [Order-one flatness](../../lean-pressure/QS/Proofs/ZeroJoinFacts.lean#L39) gives $Dv=0$ directly.
* **Frame sign.** In [the suggested next step](result.md#L196) and
  [`ZeroJoinFrame`](../../lean-pressure/QS/Proofs/ZeroJoinFrame.lean#L22) (also line 221), use
  $T=E\times N=R\times\nabla\psi/(b\rho^2)$ to match [X155 §2](../X155/continuation.md#L61). The displayed
  $N\times E$ has the opposite sign. The proved equivariance lemmas work for either order.
* **Isodynamic aside only.** [The proposed shortcut](result.md#L185) lacks X186's inputs.
  [X186](../X186/proof.md#L47) uses an infinite-order isodynamic join with $A\ne0$ and nonzero return shear. Its
  [rotation estimate](../X186/rotation.md#L46) requires bounds of order $C_m|n|^{-m}F^{1+\eta_0}$ on both sources
  and their required derivatives throughout the slab. [X155 (3)](../X155/continuation.md#L47) controls the
  transport residual of $h$, leaving $h$ itself in the strain equation. For a zero-pairing isodynamic join,
  [M181's geometric argument](../M181/review/continuation.md#L17) and
  [M181's adaptation of X155](../M181/proof.md#L218) are the relevant precedents. The frozen theorem excludes that
  case. No extension is graded here.

## Graph evidence

For [776ed0e6](../../knowledge/graph/776ed0e6.md), these lines cover the zero mode and the implication from the three mode estimates to vanishing on one slab. The full collar theorem retains its existing mathematical evidence and is still conditional in Lean.

Lean: QS.zeroJoin_mean_mode, commit 422bb0deb276eb3f0dfd705a993c60bdc1415317, check passed

Lean: QS.eq_zero_on_slab_of_modes, commit 422bb0deb276eb3f0dfd705a993c60bdc1415317, check passed

## Complete pressure status table

All 88 rows are frozen. Of these, 35 are proved and 53 have the listed dependencies. Names in the second column follow the checker's spelling, including the target name for a direct placeholder.

| Declaration | Proved or named `sorry` dependencies |
|---|---|
| `QS.ActiveClockField.proof` | `QS.ActiveClockField` |
| `QS.ActiveClockField_witness.proof` | `QS.ActiveClockField_witness` |
| `QS.AngularDefect.proof` | proved |
| `QS.AngularDefect_witness.proof` | proved |
| `QS.AngularRigidity.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.DefiniteCircle`, `QS.FormalRotation`, `QS.NonzeroPairingJoin`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ResonantAzimuthal`, `QS.ZeroHessianRotation`, `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.AngularRigidity_witness_resonant.proof` | proved |
| `QS.AngularRigidity_witness_varying.proof` | proved |
| `QS.AxialStrength.proof` | proved |
| `QS.AxialStrength_witness.proof` | proved |
| `QS.BinormalKernelRotation.proof` | `QS.BinormalKernelRotation` |
| `QS.BinormalKernelRotation_witness.proof` | proved |
| `QS.BinormalMixedRigidity.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced` |
| `QS.BinormalMixedRigidity_witness.proof` | `QS.BinormalMixedRigidity_witness` |
| `QS.BinormalSliceRigidity.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.rows`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes` |
| `QS.BinormalSliceRigidity_witness.proof` | `QS.BinormalSliceRigidity_witness` |
| `QS.BinormalTraceRotation.proof` | `QS.BinormalTraceRotation` |
| `QS.BinormalTraceRotation_witness.proof` | proved |
| `QS.CircleRotation.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.FormalRotation`, `QS.NonzeroPairingJoin`, `QS.ResonantAzimuthal`, `QS.ZeroHessianRotation` |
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
| `QS.ForceFreeProfile.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.DefiniteCircle`, `QS.FormalRotation`, `QS.NonzeroPairingJoin`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ResonantAzimuthal`, `QS.ZeroHessianRotation`, `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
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
| `QS.PressureRigidity.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.DefiniteCircle`, `QS.FormalRotation`, `QS.NonzeroPairingJoin`, `QS.PreferredPlane_meridian`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ResonantAzimuthal`, `QS.ZeroHessianRotation`, `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.PressureRows.proof` | `QS.PressureRows` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | proved |
| `QS.PrimitiveRanks_witness.proof` | proved |
| `QS.PropagateRotation.proof` | `QS.NonzeroPairingJoin`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.PropagateRotation_witness.proof` | proved |
| `QS.QuarticRigidity.proof` | `QS.QuarticRigidity` |
| `QS.QuarticRigidity_witness.proof` | `QS.QuarticRigidity_witness` |
| `QS.RadialTransport.proof` | `QS.RadialTransport` |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness` |
| `QS.RankOneCircle.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness` |
| `QS.RankOneDisk.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.rows` |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness` |
| `QS.RegularAngularAction.proof` | proved |
| `QS.RegularAngularAction_witness.proof` | proved |
| `QS.ResonantAzimuthal.proof` | `QS.ResonantAzimuthal` |
| `QS.ResonantAzimuthal_witness.proof` | proved |
| `QS.SingularDefectBounds.proof` | proved |
| `QS.SingularDefectBounds_witness.proof` | proved |
| `QS.TransverseKernelRigidity.proof` | `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness` |
| `QS.ZeroHessianCircle.proof` | `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment` |
| `QS.ZeroHessianCircle_witness.proof` | proved |
| `QS.ZeroHessianMoments.proof` | `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment` |
| `QS.ZeroHessianMoments_witness.proof` | proved |
| `QS.ZeroHessianRotation.proof` | `QS.ZeroHessianRotation` |
| `QS.ZeroHessianRotation_witness.proof` | proved |
| `QS.ZeroHessianRotation_witness_quartic.proof` | proved |
| `QS.ZeroPairingJoin.proof` | `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` |
| `QS.ZeroPairingJoin_witness.proof` | proved |
