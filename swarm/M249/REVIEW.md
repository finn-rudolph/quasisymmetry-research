# M249 proof review · Continuation at nonzero pairing (33)

**ACCEPTED for the reduction. [Statement 33](../../lean-pressure/QS/Statements/NonzeroPairingJoin.lean#L13)
remains open in Lean.** [`QS.NonzeroPairingJoin.proof`](../../lean-pressure/QS/Proofs/NonzeroPairingJoin.lean#L208)
reaches exactly two unfinished proofs. M249 introduces the local PDE lemma
`QS.NonzeroJoin.carleman_unique_continuation`. The other is the existing
[statement 32 stub](../../lean-pressure/QS/Proofs/ResonantAzimuthal.lean#L5),
`QS.ResonantAzimuthal.proof`. Statements 03 and 31 and the witnesses
of 32 and 33 are proved.

## Check

**PASS, exit 0** on the clean worktree at
`3ca7df54d494e50658092ee53a98af65d0016db5` in a 4096 MiB scope.
No comparator was requested or run.

```sh
SW_CORES=6-7 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure M249 check.sh
```

| Check | Result |
|---|---|
| Register and hashes | 174 rows, 136 frozen, 699 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. The package has 56 declarations using `sorry` directly. |
| Axiom audit | 12,716 declarations outside tests. Only `propext`, `Quot.sound`, `Classical.choice` and the development allowance for `sorryAx` in proofs and libraries. |
| Frozen proof entries | 35 proved and 53 open, including witnesses. The full table is below. |

## What the audit establishes

Since launch `96ebe30`, the Lean changes replace the stub of 33 and add
six `NonzeroJoin*` modules. The checker's `axioms.out` lists 115 declarations
in these seven modules, including generated ones. **111 are free of
`sorryAx`**. These include `normalized_system`, `strain_sub_rotation`,
`exists_transverse_orbit`, `orbit_patch`, `lines_meet_orbits`,
`flow_eq_rotatePoint_along` and `matches_of_zero_interval`. The last two
take 31 and 32 respectively as explicit hypotheses.

| Declaration | Unfinished dependencies |
|---|---|
| `QS.NonzeroJoin.carleman_unique_continuation` | New whole-proof `sorry` |
| `QS.NonzeroJoin.local_cauchy` | Carleman lemma |
| `QS.NonzeroJoin.nonzeroPairingJoin_of` | Carleman lemma, with 32, 31 and 03 as explicit hypotheses |
| `QS.NonzeroPairingJoin.proof` | Carleman lemma and `QS.ResonantAzimuthal.proof` |

**Reporting correction.** The [opening summary](result.md#L7) gives the
right dependencies for 33. The [claim about every other lemma](result.md#L17)
overlooks `nonzeroPairingJoin_of`. Both it and `local_cauchy` have proof
bodies but still depend on Carleman, despite the [table heading](result.md#L66).

## The new open lemma

[`QS.NonzeroJoin.carleman_unique_continuation`](../../lean-pressure/QS/Proofs/NonzeroJoinCarleman.lean#L39)
is **accepted as an exact, plausible and strictly smaller open problem**.
Its whole proof is `sorry`. It treats local vanishing of a field in
Euclidean three-space. The MHD normalization, construction of the
transverse orbit, identification of a fixed rotation and passage from
one patch to full leaves are separate steps.

Write $D=B\cdot\nabla$, $Z=DU$ and $u=U\cdot\nabla H$. On an open set
$W$, the fields, scalar functions, linear forms $\ell_i$ and linear maps
$M_i$ are smooth, $B$ is nonvanishing and
divergence-free, $Dr=0$, $U\perp B$, and
$$
 \operatorname{div}U=\ell_1 Z+\ell_0 U,\qquad
 DZ=-\nabla u+M_1 Z+M_0 U.
$$
The derivative in the second equation acts on the entire function
$x\mapsto DU(x)$, including the varying direction $B$. At $x_0\in W$
the hypothesis $dH(\nabla r\times B)\ne0$ is exactly
$(B\times\nabla H)\cdot\nabla r\ne0$. If $U$ vanishes locally on
either strict side of the level through $x_0$, the conclusion is
vanishing on a neighbourhood of $x_0$.

### Why the source estimates apply

I checked the generalization to arbitrary smooth coefficients against
[S6, lines 575–616](../../rounds/R22/strategy/strategy.tex#L575)
and [Q5, §5c](../../rounds/R22/strategy/REVIEW.md#L122).

* The transversality hypothesis makes $G=\operatorname{proj}_{B^\perp}\nabla H$ nonzero and
  $L=(B\times\nabla H)/|B\times\nabla H|$ transverse to the level locally.
  Then $U=uG/|G|^2+zL$ with $z=U\cdot L$. Divergence and its first
  derivatives bound $L(j^1z)$ by a constant times
  $|j^2u|+|j^1U|+|j^1Z|$.
* Taking divergence of $DZ$ introduces $D^2\operatorname{div}U$.
  The commutators $[\partial_i,D]D+D[\partial_i,D]$ cost at most
  first derivatives of $U,Z$ after commuting $D$ through $\partial_j U$.
  The only third directional derivative from the divergence equation is
  $D^2Z$. Differentiate the second equation once and use
  $D\nabla u=\nabla(Du)-(\nabla B)^\top\nabla u$ with
  $Du=Z\cdot\nabla H+U\cdot D\nabla H$. This gives
  $|\Delta u|\lesssim |j^1 U|+|j^1 Z|$ without assuming an MHD identity
  for $H$ or a special form of the matrices.
* Set $\rho=\pm(r-r(x_0))$ so the known side is $\rho<0$.
  For $\varphi=-\rho+b\rho^2-\epsilon|x-x_0|^2$, shrink the ball so
  $|b\rho|<1/8$ and $|L\varphi|$ stays bounded below.
  The $2b\,d\rho\otimes d\rho$ Hessian term gives a lower bound
  of order $b$ in the gradient direction, with the negative part of
  the Hessian bounded independently of $b$. Since $D\rho=0$, $D^2\varphi=-\epsilon D^2|x-x_0|^2$
  is independent of $b$, and $\operatorname{div}B=0$ gives $D^*=-D$
  on compact supports. These are the hypotheses needed for the magnetic
  estimate with a uniform constant.
* In S6's weighted norms put $X=X_t(u)$, $P=\|j^1 U\|_*$,
  $Y=\|j^1 Z\|_*$. Up to exponentially small cutoff errors, transport
  gives $tP\lesssim X+Y$ and magnetic integration by parts gives
  $Y^2\lesssim P(X+Y)+tP^2$. Thus $Y\lesssim X/\sqrt t$ and
  $\sqrt{b/t}\,X\lesssim P+Y\lesssim X/\sqrt t$. Fix $b$ large
  using the uniform constants and then let $t$ grow. On the cutoff
  annulus where $\rho\ge0$ the weight is strictly negative, so these
  bounds force $U=0$ near the centre. This argument covers both signs.

### Application in Lean

[`local_cauchy`](../../lean-pressure/QS/Proofs/NonzeroJoinCauchy.lean#L73)
supplies every premise at [the call](../../lean-pressure/QS/Proofs/NonzeroJoinCauchy.lean#L139).
It takes $W=V\cap\{A(s)\ne0\}$, $r=s$, $F=|B|^2$, $H=p+F/2$ and
$U=v-(B\cdot v/A(s))K$. The band gives the field conditions and $Ds=0$.
The pairing $B\cdot K=A(s)$ gives $U\perp B$. [`normalized_system`](../../lean-pressure/QS/Proofs/NonzeroJoinNormal.lean#L359)
supplies both equations and smooth coefficients. The pressure derivative
vanishes on leaf tangents, hence
$$
 dH(\nabla s\times B)=\tfrac12(B\times\nabla F)\cdot\nabla s .
$$
[`exists_transverse_orbit`](../../lean-pressure/QS/Proofs/NonzeroJoinVariation.lean#L186)
makes the right-hand side nonzero along a whole orbit. Vanishing of
$v=K-R$ on the given side implies the same for $U$. The conclusion is
local proportionality of $v$ to $K$, exactly the input needed for
[`orbit_patch`](../../lean-pressure/QS/Proofs/NonzeroJoinGeometry.lean#L230).

## GAPs, scope and reuse

**No mathematical GAP reported or found. No frozen change made or proposed.**
The [reduction](../../lean-pressure/QS/Proofs/NonzeroPairingJoin.lean#L87)
keeps the same unit rotation and works from either side. It requires
$A(t_0)\ne0$ only at the joining torus. On the patch, periodicity of
the rotation and freeness of the action force the multiplier to be an
integer in $(1/2,3/2)$, hence one. Shrink the collar to labels met by
the patch. When $a\ne0$, the magnetic trajectory through each point
meets a patch orbit and 31 propagates equality along the trajectory.
The label map is open, so within the collar a label with
a point of disagreement would lie in an open interval of such labels.
Every speed there must be zero. [Statement 32](../../lean-pressure/QS/Statements/ResonantAzimuthal.lean#L13)
then gives a single rotation on that interval. Agreement on a nonempty
open subset identifies it with the original rotation. This handles
arbitrary zero sets of $a$, including $a(t_0)=0$.

* **Imports.** The [last note](result.md#L125) omits one helper.
  [`PropagateFlow`](../../lean-pressure/QS/Proofs/PropagateFlow.lean#L6)
  also imports [`PropagateFlat`](../../lean-pressure/QS/Proofs/PropagateFlat.lean#L3).
  Neither uses 35 or 40. The dependency goes from
  [35](../../lean-pressure/QS/Proofs/PropagateRotation.lean#L104) and
  [40](../../lean-pressure/QS/Proofs/CircleRotation.lean#L19) to 33.
* **Reuse on isodynamic leaves.** The [chart direction](../../lean-pressure/QS/Proofs/NonzeroJoinLines.lean#L230)
  and [reparametrization](../../lean-pressure/QS/Proofs/NonzeroJoinLines.lean#L359)
  are separate from variation. The current signatures of
  [`lines_meet_orbits`](../../lean-pressure/QS/Proofs/NonzeroJoinLines.lean#L424)
  and [`pressure_deriv_tangent`](../../lean-pressure/QS/Proofs/NonzeroJoinCauchy.lean#L46)
  still require [`HasAngularLeaves`](../../lean-pressure/QS/Defs/RegularBand.lean#L25),
  which includes [nonconstant strength](../../lean-pressure/QS/Defs/LeafAngles.lean#L40).
  For X186 the proofs could be factored to take a joint chart and,
  for the line argument, an orbit translation in that chart.

## Graph evidence

These lines cover proved steps of [22ddbfcd](../../knowledge/graph/22ddbfcd.md)
under their stated hypotheses. The full collar assertion awaits both
open proofs above.

Lean: QS.NonzeroJoin.normalized_system, commit 3ca7df54d494e50658092ee53a98af65d0016db5, check passed

Lean: QS.NonzeroJoin.exists_transverse_orbit, commit 3ca7df54d494e50658092ee53a98af65d0016db5, check passed

Lean: QS.NonzeroJoin.orbit_patch, commit 3ca7df54d494e50658092ee53a98af65d0016db5, check passed

Lean: QS.NonzeroJoin.lines_meet_orbits, commit 3ca7df54d494e50658092ee53a98af65d0016db5, check passed

Lean: QS.NonzeroJoin.flow_eq_rotatePoint_along, commit 3ca7df54d494e50658092ee53a98af65d0016db5, check passed

## Full status table

All 88 entries are frozen. Each open row lists the checker's names for
the reachable `sorry` declarations. For a statement stub the checker
drops the final `.proof`. In addition to 33, the new lemma is reachable
from `PropagateRotation`, `CircleRotation`, `AngularRigidity`,
`ForceFreeProfile` and `PressureRigidity`.

| Proof | Status or named `sorry` dependencies |
|---|---|
| `QS.ActiveClockField.proof` | `QS.ActiveClockField` |
| `QS.ActiveClockField_witness.proof` | `QS.ActiveClockField_witness` |
| `QS.AngularDefect.proof` | proved |
| `QS.AngularDefect_witness.proof` | proved |
| `QS.AngularRigidity.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.DefiniteCircle`, `QS.FormalRotation`, `QS.NonzeroJoin.carleman_unique_continuation`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ResonantAzimuthal`, `QS.ZeroHessianRotation`, `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.ZeroPairingJoin` |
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
| `QS.CircleRotation.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.FormalRotation`, `QS.NonzeroJoin.carleman_unique_continuation`, `QS.ResonantAzimuthal`, `QS.ZeroHessianRotation` |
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
| `QS.ForceFreeProfile.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.DefiniteCircle`, `QS.FormalRotation`, `QS.NonzeroJoin.carleman_unique_continuation`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ResonantAzimuthal`, `QS.ZeroHessianRotation`, `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.ZeroPairingJoin` |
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
| `QS.NonzeroPairingJoin.proof` | `QS.NonzeroJoin.carleman_unique_continuation`, `QS.ResonantAzimuthal` |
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
| `QS.PressureRigidity.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.DefiniteCircle`, `QS.FormalRotation`, `QS.NonzeroJoin.carleman_unique_continuation`, `QS.PreferredPlane_meridian`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ResonantAzimuthal`, `QS.ZeroHessianRotation`, `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.ZeroPairingJoin` |
| `QS.PressureRows.proof` | `QS.PressureRows` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | proved |
| `QS.PrimitiveRanks_witness.proof` | proved |
| `QS.PropagateRotation.proof` | `QS.NonzeroJoin.carleman_unique_continuation`, `QS.ResonantAzimuthal`, `QS.ZeroPairingJoin` |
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
| `QS.ZeroPairingJoin.proof` | `QS.ZeroPairingJoin` |
| `QS.ZeroPairingJoin_witness.proof` | proved |
