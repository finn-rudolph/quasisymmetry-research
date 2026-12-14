# M224 proof review · Signed witnesses for 09

**ACCEPTED for the reduction. The signed witness remains open in Lean.**
The sole missing step is existence of a smooth scalar label. Given that
label, Lean proves the entire [frozen witness](../../lean-pressure/QS/Statements/ZeroHessianMoments_witness.lean#L16)
for every axial pressure and both signs. The Hessian claim in the lane's
closing observations needs a nondegeneracy qualification, explained below.

| Frozen proof | Named `sorry` dependency | Scope |
|---|---|---|
| `QS.ZeroHessianMoments_witness.proof` | `QS.ZeroMomentExample.exists_meridianLabel` | M224 |
| `QS.ZeroHessianMoments.proof` | `QS.ZeroHessianMoments` | Separate main theorem, unchanged and unused by the witness |

## Check

I ran `SW_CORES=8-11 SW_MEM_GB=4 SW_TIMEOUT=3600 LEAN_NUM_THREADS=1 swarm/sw lean-pressure M224 check.sh`
in the clean worktree at `5189f991397fc04da84e00388d5b69f6a85f87d8`.
**PASS**, exit 0 in 82 seconds under the 4096 MiB cap, without comparator.
The output from the package header through PASS matched the [lane log](check.txt)
of the run on `8c2fb1f`. The final commit changed only lane records.

| Step | Result |
|---|---|
| Register and hashes | 161 rows, 119 frozen, 528 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. 53 declarations use `sorry` across the package. M224 replaced the witness stub with one new named `sorry`. |
| Axiom audit | 9,046 declarations outside tests. Allowed axioms were `propext`, `Classical.choice` and `Quot.sound`, with `sorryAx` allowed in `QS/Proofs/` and `QS/Lib/` during development. |

The five notes about missing files in review concern `RotationJets`,
`PropagateRotation`, `ZeroPairingJoin` and the latter two witnesses.
All predate M224. From launch `b281b02` the only project changes were
13 new `ZeroMomentExample*` proof modules and the witness proof.

## What Lean proves

I checked the axiom audit for all 468 declarations in those 14 modules.
Exactly three reach `sorryAx`. They are `QS.ZeroMomentExample.exists_meridianLabel`,
its corollary `QS.ZeroMomentExample.exists_signedLabel` and the witness proof.
In particular the [solid and leaf charts](../../lean-pressure/QS/Proofs/ZeroMomentExampleLeaf.lean#L361)
are proved for any `IsMeridianLabel D f`. They use no open rank-one chart lemma.

I also replayed the [witness assembly](../../lean-pressure/QS/Proofs/ZeroHessianMoments_witness.lean#L25)
through `swarm/sw lean-pressure M224 lake env lean --stdin`. In memory I made
the theorem private, took `D`, `f` and `hm` as arguments and removed the
`obtain` at line 28. The rest of the proof was unchanged. Lean checked

```lean
M224Referee.conditionalWitness (D : Set (ℝ × ℝ)) (f : ℝ × ℝ → ℝ)
    (hm : QS.ZeroMomentExample.IsMeridianLabel D f) : QS.ZeroHessianMoments_witness
```

and `#print axioms` returned only `propext`, `Classical.choice` and `Quot.sound`.

The label is $v=f(R^2,z)$. One solid works for both $\epsilon=\pm1$.
The field uses $\Psi=\epsilon v^2$ and $B=(K\times\nabla\Psi+K)/R^2$.
The current $16\epsilon vK$ gives $J\times B=-32v^2\nabla v$ for either
sign, as required for $p=p_0-32v^3/3$. The [moments](../../lean-pressure/QS/Proofs/ZeroMomentExampleMoments.lean#L100)
use the witness choice $m\equiv1$. This gives $(\alpha,\beta)=(4\epsilon,-4\epsilon)$
and quartic coefficients $\epsilon(4,-2,4/3,-1,1)$, in agreement with
[X156](../X156/moments.md#L213). The arbitrary initial shear belongs to
the separate main theorem.

## The one new `sorry`

[`QS.ZeroMomentExample.exists_meridianLabel`](../../lean-pressure/QS/Proofs/ZeroMomentExampleMeridian.lean#L42)
is **ACCEPTED as an open lemma**. Its whole body is `sorry` at line 56.
It has no hypotheses. It asks for an open neighborhood $D$ of $(1,0)$
in $t>0$ and a function $f:\mathbb R^2\to\mathbb R$ smooth on $D$ with
$$
4t\,\partial_{tt}(f^2)+\partial_{zz}(f^2)=16tf,\qquad
f(1,0)=0,\quad df(1,0)=0,\quad D^2f(1,0)=\operatorname{diag}(1/2,2).
$$
Openness and smoothness ensure the derivatives are genuine throughout
$D$. Values outside $D$ are free. This is strictly smaller than the
witness construction. It asks only for a local scalar solution with its
second-order data. The caller needs no field, topology, charts or moments
as inputs.

For plausibility I checked [X154 (87)–(89)](../X154/finite_control.md#L21)
and [its convergence argument](../X154/REVIEW.md#L375). At $k=2$,
$G=8R^2$ gives $\Delta^*(v^2)=16R^2v$. With $t=R^2$,
$\partial_{RR}-R^{-1}\partial_R=4t\partial_{tt}$. The analytic solution
in $x=R-1,z$ pulls back by $x=\sqrt t-1$ to a smooth local $f$ with
quadratic part $(t-1)^2/4+z^2$. The equation extends to the center by
continuity. In degree $n=a+b\ge3$ the multiplier $4(ab+n-1)$ is positive
and bounds both the first derivative cost $n$ and the Laplacian cost
$4ab$. The scalar majorant has zero constant term and zero derivative
in the unknown at the origin, so the analytic implicit function argument
applies. The outstanding Lean task is existence on a neighborhood.
A formal Taylor series alone would leave that task open.

## GAPs and frozen statements

The lane reported no GAP. I found no gap in the cited mathematical
construction and no proposed or actual change to a frozen statement.

**Correction to [result.md, lines 139–144](result.md#L139).** At a critical
zero, the PDE forces the displayed Hessian **if the Hessian is nonsingular**.
For $s=t-1$, the degenerate quadratic $f=s^2/3$ solves the full PDE
exactly, since $(f^2)_{tt}=4s^2/3=4f$ and $(f^2)_{zz}=0$.
It has the required value and gradient but lacks the required Hessian.

Indeed, write the quadratic term as $Q=u^\top M u$ with $u=(s/2,z)$
and $M$ symmetric. In these coordinates the degree-two equation is
$\Delta_u(Q^2)=16Q$, hence
$$
M\big(2M+(\operatorname{tr}M-4)I\big)=0.
$$
If $M$ is invertible this gives $M=I$. For an exact quadratic the cubic
terms also require $(Q^2)_{ss}=4Q$, which fails for $Q=s^2/4+z^2$.
Thus there is no quadratic solution **with the specified Hessian**.
The Lean lemma explicitly requests that Hessian, so the overstatement
does not affect the reduction.

Two smaller conventions in [the same observations](result.md#L122)
matter for reuse. `hasPhysicalMoments` accepts any real $\epsilon$,
while [`HasPrimitiveSignature`](../../lean-pressure/QS/Defs/NormalJets.lean#L26) explicitly requires the sign condition
even at rank zero. The formula $(1+|\nabla\Psi|^2)/R^2$ gives $|B|^2$
for this rotation-invariant primitive.

## Graph evidence

These lines cover the proved implications from a supplied meridian
label to a spatial label and a small solid with charts, and from a
supplied spatial label to the moments. The existential witness remains
open in Lean.

Lean: QS.ZeroMomentExample.IsMeridianLabel.isSignedLabel, commit 5189f991397fc04da84e00388d5b69f6a85f87d8, check passed

Lean: QS.ZeroMomentExample.IsMeridianLabel.exists_signedSolid, commit 5189f991397fc04da84e00388d5b69f6a85f87d8, check passed

Lean: QS.ZeroMomentExample.IsSignedLabel.hasPhysicalMoments, commit 5189f991397fc04da84e00388d5b69f6a85f87d8, check passed

## Package status

All 73 proof rows are frozen. The check reports **22 proved** and
**51 open**. The table preserves the checker's names for dependencies,
including the statement name when its own proof is a stub.

<details>
<summary>Full status table at 5189f99</summary>

| Frozen proof | Status or named `sorry` dependencies |
|---|---|
| `QS.ActiveClockField.proof` | `QS.ActiveClockField` |
| `QS.ActiveClockField_witness.proof` | `QS.ActiveClockField_witness` |
| `QS.AngularDefect.proof` | proved |
| `QS.AngularDefect_witness.proof` | proved |
| `QS.AngularRigidity.proof` | `QS.AngularRigidity` |
| `QS.AngularRigidity_witness_resonant.proof` | proved |
| `QS.AngularRigidity_witness_varying.proof` | proved |
| `QS.AxialStrength.proof` | proved |
| `QS.AxialStrength_witness.proof` | proved |
| `QS.BinormalMixedRigidity.proof` | `QS.BinormalMixedRigidity` |
| `QS.BinormalMixedRigidity_witness.proof` | `QS.BinormalMixedRigidity_witness` |
| `QS.BinormalSliceRigidity.proof` | `QS.BinormalSliceRigidity` |
| `QS.BinormalSliceRigidity_witness.proof` | `QS.BinormalSliceRigidity_witness` |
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
| `QS.ForceFreeProfile.proof` | `QS.ForceFreeProfile` |
| `QS.ForceFreeProfile_witness.proof` | proved |
| `QS.IndependentClockDimension.proof` | `QS.IndependentClockDimension` |
| `QS.IndependentClockDimension_witness.proof` | `QS.IndependentClockDimension_witness` |
| `QS.IndependentClockExclusion.proof` | `QS.IndependentClockExclusion` |
| `QS.IndependentClockExclusion_witness.proof` | `QS.IndependentClockExclusion_witness` |
| `QS.JointBoozerAtlas.proof` | proved |
| `QS.JointBoozerAtlas_witness.proof` | proved |
| `QS.MagneticTimeAnalytic.proof` | proved |
| `QS.MagneticTimeAnalytic_witness.proof` | `QS.MagneticTimeAnalytic_witness` |
| `QS.NonzeroPairingJoin.proof` | `QS.NonzeroPairingJoin` |
| `QS.NonzeroPairingJoin_witness.proof` | proved |
| `QS.ParticularAlgebraicity.proof` | `QS.ParticularAlgebraicity` |
| `QS.ParticularAlgebraicity_witness.proof` | `QS.ParticularAlgebraicity_witness` |
| `QS.ParticularConics.proof` | `QS.ParticularConics` |
| `QS.ParticularConics_witness.proof` | `QS.ParticularConics_witness` |
| `QS.ParticularPlaces.proof` | `QS.ParticularPlaces` |
| `QS.ParticularPlaces_witness.proof` | `QS.ParticularPlaces_witness` |
| `QS.PeriodicMomentRigidity.proof` | `QS.MomentField.exists_puiseux_order`, `QS.PeriodicMoment.IsMixedArcState.false_of_place_mw` |
| `QS.PeriodicMomentRigidity_witness.proof` | proved |
| `QS.PreferredHelicity.proof` | `QS.PreferredHelicity` |
| `QS.PressureP6Rigidity.proof` | `QS.PressureP6Rigidity` |
| `QS.PressureP6Rigidity_witness.proof` | `QS.PressureP6Rigidity_witness` |
| `QS.PressureRigidity.proof` | `QS.PressureRigidity` |
| `QS.PressureRows.proof` | `QS.PressureRows` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | proved |
| `QS.PrimitiveRanks_witness.proof` | `QS.CoreExample.meridian_radial`, `QS.CoreExample.meridian_vertical`, `QS.CoreExample.rotChart_radial`, `QS.CoreExample.rotChart_vertical` |
| `QS.QuarticRigidity.proof` | `QS.QuarticRigidity` |
| `QS.QuarticRigidity_witness.proof` | `QS.QuarticRigidity_witness` |
| `QS.RadialTransport.proof` | `QS.RadialTransport` |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness` |
| `QS.RankOneCircle.proof` | `QS.RankOneCircle` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness` |
| `QS.RankOneDisk.proof` | `QS.RankOneDisk` |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness` |
| `QS.RegularAngularAction.proof` | proved |
| `QS.RegularAngularAction_witness.proof` | proved |
| `QS.ResonantAzimuthal.proof` | `QS.ResonantAzimuthal` |
| `QS.ResonantAzimuthal_witness.proof` | proved |
| `QS.SingularDefectBounds.proof` | proved |
| `QS.SingularDefectBounds_witness.proof` | `QS.CoreExample.meridian_radial`, `QS.CoreExample.rotChart_radial` |
| `QS.TransverseKernelRigidity.proof` | `QS.TransverseKernelRigidity` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness` |
| `QS.ZeroHessianCircle.proof` | `QS.MomentField.exists_puiseux_order`, `QS.PeriodicMoment.IsMixedArcState.false_of_place_mw`, `QS.ZeroHessianMoments` |
| `QS.ZeroHessianCircle_witness.proof` | proved |
| `QS.ZeroHessianMoments.proof` | `QS.ZeroHessianMoments` |
| `QS.ZeroHessianMoments_witness.proof` | `QS.ZeroMomentExample.exists_meridianLabel` |

</details>
