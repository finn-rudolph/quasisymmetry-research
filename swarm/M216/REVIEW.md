# M216 proof review · Zero-Hessian moments (09)

**ACCEPTED for the reduction and the proved intermediate results.**
[Statement 09](../../lean-pressure/QS/Statements/ZeroHessianMoments.lean)
remains open in Lean. Its proof now depends on exactly four named lemmas in
[ZeroMomentPhysics](../../lean-pressure/QS/Proofs/ZeroMomentPhysics.lean).
The witness remains a separate, unchanged stub. No mathematical GAP found.

## Check

I ran `SW_CORES=2-3 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure M216 check.sh`
in the clean worktree at `8eac080118e6f2b65d2945b652e9aaa72658f28b`.
**PASS**, exit 0, in the 4096 MiB scope. No comparator was requested or run.

| Check | Result |
|---|---|
| Register and hashes | 144 rows, 109 frozen, 452 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. 54 declarations use `sorry`. M216 replaced the single 09 stub with four named open lemmas. |
| Axiom audit | 7,368 declarations outside tests. Only `propext`, `Classical.choice`, `Quot.sound` and the development allowance for `sorryAx` in proofs and library modules. |

The five review entries without files predate M216. They cover `DefiniteExample`,
`DefiniteCircle`, `PressureP6Rigidity` and the two associated witnesses. Relative
to launch `1cb228a`, the project changes are confined to the 09 proof and
16 new `ZeroMoment` proof modules.

## What is proved

The axiom audit covers 255 declarations in those 17 modules, including
generated declarations. Of these, 237 are free of `sorryAx`. I traced the
dependencies of the other 18 with the checker's `qsCheckSorries`
via `swarm/sw lean-pressure M216 lake env lean --stdin`. Names below are in
`QS.ZeroMoment` unless qualified otherwise.

| Declaration or result | Status or named `sorry` dependencies |
|---|---|
| `Setting.zeroRank`, `Setting.exists_current`, `frame_core`, `binormal_transport` | Proved. The cubic and return come from the proved 06 on the same data. In particular $B(V\lambda)=0$ on the core. |
| `bracket_binormal`, `Setting.bracket_tangent`, `bracket_normal`, `Setting.tangent_current_cubic` | Proved. These give the bracket values on the core and the cubic bound for $T\lambda$. |
| `shear_closes`, `exists_periodic_primitive`, `exists_quartic` | Proved. The periodic primitive allows every initial shear. The transported quartic is the actual fourth Taylor term, including the zero case. |
| `Solution.first_mean`, `Solution.second_mean` | Proved for any supplied `IsPeriodicMomentSolution`. |
| `hasDerivAt_energy`, `binormal_current`, `exists_energy`, `normal_transport_param`, `normal_transport`, `exists_normal_current` | `trace_core` |
| `transport_second_order`, `first_transport_param`, `first_transport`, `second_transport`, `exists_first_current`, `exists_second_current` | `bracket_second_order` |
| `physicalMoments`, `QS.ZeroHessianMoments.proof` | `trace_core`, `bracket_second_order`, `first_moment`, `second_moment` |

One qualification to [the lane report](result.md#departures-from-the-source-route)
matters for reuse. `normal_transport` uses the vanishing of $V\lambda$,
which depends on `trace_core`. The proved `binormal_transport` gives
constancy of $V\lambda$. Its value follows only after the periodic energy
argument. The constancies of $\alpha,\beta$ depend on the bracket lemma
alone. No step in 09 depends on the rigidity theorem 10.

## The four new open lemmas

**All four are acceptable as open lemmas.** Each has an exact statement,
a plausible derivation and strictly smaller scope than 09. Each has a whole
proof of `sorry`. [Setting](../../lean-pressure/QS/Proofs/ZeroMomentCore.lean#L28)
packages precisely the filling, unit core data and rank-zero signature.
[IsAxisParam](../../lean-pressure/QS/Proofs/ZeroMomentCurve.lean#L50)
packages the three curve hypotheses. `Setting.exists_current` supplies the
common $\lambda_0$. All appear with the required quantifiers in the
[assembly](../../lean-pressure/QS/Proofs/ZeroHessianMoments.lean#L122).

### 1. [`trace_core`](../../lean-pressure/QS/Proofs/ZeroMomentPhysics.lean#L32)

This is the single scalar identity $4(x^2+y^2+w/4)'=V\lambda$ along
each magnetic parametrization. In [X156 (3)](../X156/moments.md#L108),
$f=\log|B|$ and $\xi=Tf=BF/(2F^{3/2})$ for $F=|B|^2$.
The [06 estimates](../../lean-pressure/QS/Defs/RankEstimates.lean#L38)
make $\xi$ cubic, hence $\Delta\xi=0$ on the core. Unit strength
identifies $T$ with the curve velocity there. This leaves precisely
the asserted sign and factor. The lemma assumes neither constant energy
nor $V\lambda=0$. The caller derives both by periodicity.

### 2. [`bracket_second_order`](../../lean-pressure/QS/Proofs/ZeroMomentPhysics.lean#L42)

Only the first spatial derivative of $[T,V]=DV\,T-DT\,V$ on $\Gamma$
is open. Its value there is proved separately. I checked the shorter
argument in [result.md](result.md) independently. Let $D$ be the Jacobian
of $T$, $Jv=T\times v$, $b=D\,T$, $g=\nabla f$ and $\rho=b-g$.
Since $D$ has image in $T^\perp$, its restriction $A$ to this plane
satisfies $JA^\top+AJ=(\operatorname{tr} A)J$. This gives
$JD^\top+DJ=(\operatorname{div}T)J$ in space. Now
$\nabla_T g=\nabla\xi-D^\top g$, $\operatorname{div}T=-\xi$
and $\nabla_T(T\times b)=J\nabla_T b$. Consequently

$$
 [T,V]=J\nabla\xi+\xi Jg+J\nabla_T\rho-DJ\rho .
$$

Force balance gives $\rho=\nabla p/F-\xi T$. Both $\rho$ and $\xi$
vanish through order two by smoothness and the cubic bounds of 06.
Every term therefore has zero first derivative on $\Gamma$.
This verifies the paper argument without requiring a transverse frame
expansion. The Lean caller uses exactly this derivative in
[`transport_second_order`](../../lean-pressure/QS/Proofs/ZeroMomentSecondOrder.lean#L326).

### 3–4. The two moment equations

[`first_moment`](../../lean-pressure/QS/Proofs/ZeroMomentPhysics.lean#L47)
and [`second_moment`](../../lean-pressure/QS/Proofs/ZeroMomentPhysics.lean#L58)
each give one pointwise row of [X156 (8)](../X156/moments.md#L200).
These are substantial open steps. Neither constructs the periodic data,
transports the quartic, proves constancy of the subtractions, or computes
a mean. Both take $r=E-w/4$, $m'=2y/w$ and the
[physical quartic](../../lean-pressure/QS/Defs/PhysicalMoments.lean#L34).
The second also takes $d\lambda(W)=\gamma$ with
`normalField` equal to $N/k$ on the axis. `exists_energy` with
`energy_translate`, `exists_periodic_primitive`, `exists_quartic` and
`exists_normal_current` supply these inputs in
[`physicalMoments`](../../lean-pressure/QS/Proofs/ZeroHessianMoments.lean#L59).
There is no requirement on $m(0)$, the sign of the quartic or pressure variation.

I checked the scalar simplifications from [X156 (2), (5)–(6)](../X156/moments.md#L130)
by `ring` over the reals via Lean stdin. With $w'=2wx$, $\lambda'=0$
and $E=x^2+y^2+w/4$, the residuals before imposing constant energy are

$$
\begin{aligned}
 VE+2S' &= (4y-\lambda)E'-yV\lambda,\\
 w(WE-7E/2+3\lambda^2/8-2Cy)+2G &= 4xE'-E'' .
\end{aligned}
$$

Here $S'$ differentiates $xy'-yx'+(E+r)y$ with varying $E$ and
the first row retains $-V\lambda/2$ in $Vy$. Both residuals vanish on the
core by the energy identity and trace. This check covers the algebra only.
The derivation still needs the trace through first transverse order
**before** restriction, as in [X156 review §1](../X156/REVIEW.md#L69).

On normal displacements $V=\partial_v$ and $Z=W-mV=\partial_u$.
For $\xi_3=-Q_v/A_0$, the degree-one term of $\Delta\xi$ comes from
$w(\partial_{uu}+2m\partial_{uv}+(m^2+w^{-2})\partial_{vv})\xi_3$.
Each relevant fourth partial of $Q$ gives 24 times its binomially
normalized coefficient. Since $VE=-2S'$ and
$ZE=7E/2-3\lambda^2/8-2\mathcal T$, dividing [X156 (4)](../X156/moments.md#L120)
by $-8$ gives both rows with the [frozen conventions](../../lean-pressure/QS/Defs/Moments.lean#L19).

| Lemma | Left side | Coefficients multiplied by $3/A_0$ | Term subtracted |
|---|---|---|---|
| `first_moment` | $S''$ | $(c_4,d_4,e_4)$ | $d(V\lambda)(V)/8$ |
| `second_moment` | $\mathcal T'$ | $(b_4,c_4,d_4)$ | $d(V\lambda)(W-mV)/8$ |

The second row uses $\mathcal T=G/w-Cy-mS'$ with
$g=2E^2-\lambda_0^2 E/2$ and $C=\lambda_0-\gamma/2$.
Both rows differentiate the spatial function $V\lambda$. The signed control
at $w=m=A_0=1$ gives forcings $4\epsilon,-4\epsilon$, as required
by [09](../../lean-pressure/statements/ZeroHessianMoments.md#witnesses).
For $Q=0$ both forcings vanish directly.

## GAPs and frozen statements

No mathematical GAP was reported or found. The four outstanding Lean
proofs remain open. No changes to frozen statements were proposed or made.

## Frozen statement status

The check reported **65 frozen proof declarations, 17 proved and 48 open**.
The right column gives the checker's names for all reachable `sorry`
declarations. A single matching statement name denotes its own stub.

| Proof | Status or named `sorry` dependencies |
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
| `QS.CoreActionExtension_witness.proof` | `QS.CoreActionExtension_witness` |
| `QS.CubicFirstExclusion.proof` | `QS.CubicFirstExclusion` |
| `QS.CubicFirstExclusion_witness.proof` | `QS.CubicFirstExclusion_witness` |
| `QS.DefiniteBoozerDisk.proof` | `QS.DefiniteBoozerDisk` |
| `QS.DefiniteBoozerDisk_witness.proof` | `QS.DefiniteBoozerDisk_witness` |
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
| `QS.ParticularAlgebraicity.proof` | `QS.ParticularAlgebraicity` |
| `QS.ParticularAlgebraicity_witness.proof` | `QS.ParticularAlgebraicity_witness` |
| `QS.ParticularConics.proof` | `QS.ParticularConics` |
| `QS.ParticularConics_witness.proof` | `QS.ParticularConics_witness` |
| `QS.ParticularPlaces.proof` | `QS.ParticularPlaces` |
| `QS.ParticularPlaces_witness.proof` | `QS.ParticularPlaces_witness` |
| `QS.PeriodicMomentRigidity.proof` | `QS.MomentField.exists_order_pole`, `QS.MomentField.exists_power_rule`, `QS.MomentField.exists_puiseux_order`, `QS.PeriodicMoment.IsMixedArcState.false_of_place_mw` |
| `QS.PeriodicMomentRigidity_witness.proof` | proved |
| `QS.PreferredHelicity.proof` | `QS.PreferredHelicity` |
| `QS.PressureRigidity.proof` | `QS.PressureRigidity` |
| `QS.PressureRows.proof` | `QS.PressureRows` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | proved |
| `QS.PrimitiveRanks_witness.proof` | `QS.PrimitiveRanks_witness` |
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
| `QS.SingularDefectBounds.proof` | `QS.SingularDefectBounds` |
| `QS.SingularDefectBounds_witness.proof` | `QS.SingularDefectBounds_witness` |
| `QS.TransverseKernelRigidity.proof` | `QS.TransverseKernelRigidity` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness` |
| `QS.ZeroHessianCircle.proof` | `QS.ZeroHessianCircle` |
| `QS.ZeroHessianCircle_witness.proof` | `QS.ZeroHessianCircle_witness` |
| `QS.ZeroHessianMoments.proof` | `QS.ZeroMoment.bracket_second_order`, `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.ZeroMoment.trace_core` |
| `QS.ZeroHessianMoments_witness.proof` | `QS.ZeroHessianMoments_witness` |

## Graph evidence

These lines cover the shear integral and transported fourth jet in
[fa7660ff](../../knowledge/graph/fa7660ff.md). The full 09 proof is still conditional.

Lean: QS.ZeroMoment.shear_closes, commit 8eac080118e6f2b65d2945b652e9aaa72658f28b, check passed

Lean: QS.ZeroMoment.exists_quartic, commit 8eac080118e6f2b65d2945b652e9aaa72658f28b, check passed
