# M240 proof review · Azimuthal fields on a resonant band (32)

**ACCEPTED for the reduction. Statement 32 remains open in Lean.**
The [proof of `QS.ResonantAzimuthal`](../../lean-pressure/QS/Proofs/ResonantAzimuthal.lean#L24)
depends on exactly one named lemma, `QS.ResonantBand.frenet_moment`.
The [witness](../../lean-pressure/QS/Proofs/ResonantAzimuthal_witness.lean) is proved.
I found no mathematical GAP.

## Check

I ran the following in a clean M240 worktree at `94c8787793d101248896a00b5b3b28d865a20575`.

```sh
SW_CORES=4-5 SW_MEM_GB=4 SW_TIMEOUT=3600 LEAN_NUM_THREADS=1 swarm/sw lean-pressure M240 check.sh
```

**PASS**, exit 0, in the 4096 MiB scope. No comparator was requested or run.

| Check | Result |
|---|---|
| Register and hashes | 173 rows, 136 frozen hashes matched, 649 project files |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. Across the package 57 declarations use `sorry` directly. |
| Axiom audit | 11,075 declarations outside tests. The checker permits `propext`, `Classical.choice`, `Quot.sound` and, during development, `sorryAx` in `QS/Proofs` and `QS/Lib`. |
| Statement and witness status | 88 frozen entries, 32 proved, 56 with named dependencies. The full table follows the review. |

Relative to launch `3a44b07`, M240 replaced the stub for 32 and added eleven
`ResonantBand*` proof modules. The witness and consumers are unchanged.
The only other statement modules in the target's import closure are
03 (`AngularDefect`) and 08 (`ClosedFrenetCircle`), both proved.
There is no dependence on 35, 40, 41 or the global dimensional conclusion.

## What is proved

Of the 240 declarations audited in those twelve modules, 234 are free of
`sorryAx`. The six reaching it are the open lemma, `frenet_scalars_eq_zero`,
`frameHyp_band`, `frame_rigid`, `local_rotation` and `QS.ResonantAzimuthal.proof`.
Short names here are in `QS.ResonantBand`.

| Conclusion | What the audit establishes without `sorryAx` |
|---|---|
| Pairing and pressure | [`pairing_eq_const` and `fderiv_pressure_eq_zero`](../../lean-pressure/QS/Proofs/ResonantBandPairing.lean#L26) give one signed constant $A=c\ne0$ on $D$ and $dp=0$ at every zero-speed point. |
| Field-line geometry | `strengthGrad_ne_zero` and `frenetHyp_band` give positive curvature and the smooth Frenet data. [The current identities](../../lean-pressure/QS/Proofs/ResonantBandClosure.lean#L42) give $J=\lambda B$ and $B\lambda=0$. |
| Closure | `closure_of_moment` takes the two moment identities as explicit hypotheses and uses 08 to obtain $\tau=\lambda=0$. `FrenetHyp.toFrameHyp` and `FrameHyp.rigid` then supply the implications to transverse rigidity and the locally fixed frame data. |
| One line, speed and leaves | Given local rotation, [`exists_rotationField_of_local`](../../lean-pressure/QS/Proofs/ResonantBandGlue.lean#L73) gives one pair $(o,e)$ for all of $D$. [`norm_eq_one_of_free` and `image_leaf_eq`](../../lean-pressure/QS/Proofs/ResonantBandFlow.lean#L139) use the exact stabilizer and label invariance to give unit speed and equality of every rotated leaf with itself. |
| Field and current | Given $K=R=e\times(X-o)$, freeness gives $R\ne0$ and [`field_eq_azimuthal`](../../lean-pressure/QS/Proofs/ResonantBandField.lean#L21) gives $B=cR/\lVert R\rVert^2$ with the same $c$. On the open band [`curl_congr` and `curl_azimuthal`](../../lean-pressure/QS/Proofs/ResonantBandCurl.lean#L45) give $J=0$. |

## The one new `sorry`

[§32](../../lean-pressure/QS/Statements/ResonantAzimuthal.lean#L13) and
[`QS.ResonantBand.frenet_moment`](../../lean-pressure/QS/Proofs/ResonantBandFrenet.lean#L49)
have the same hypotheses through $a|_D=0$. The latter ends in a single
`sorry`. It takes the given regular band, angular leaves, action and
nonempty open interval $D\subseteq I$. The [caller](../../lean-pressure/QS/Proofs/ResonantBandClosure.lean#L273)
passes those data unchanged, once at a point and once for the entire band
to [`closure_of_moment`](../../lean-pressure/QS/Proofs/ResonantBandClosure.lean#L127).
No magnetic axis, analyticity, vacuum hypothesis or transverse constancy of
the parallel current is required.

**Verdict — exact, plausible and smaller than 32.** Put $T=B/|B|$,
$f=\frac12\log |B|^2$, $\kappa=\nabla f=kN$, $L=T\times N$ and take
primes along $T$. On $V\cap s^{-1}(D)$, [`frenetHyp_band`](../../lean-pressure/QS/Proofs/ResonantBandFrenet.lean#L200)
gives $T'=\kappa$, $Tf=0$, $\operatorname{div}T=0$ and $k>0$.
Thus the [three scalar definitions](../../lean-pressure/QS/Proofs/ResonantBandTwist.lean#L71) give

$$
x=\frac{\kappa\cdot\kappa'}{k^2}=\frac{k'}k,\qquad
\tau=\frac{\kappa'\cdot L}{k}=N'\cdot L,\qquad
\lambda=T\cdot\operatorname{curl}T.
$$

The requested identities at every point are $x=0$ and $2\tau=\lambda$.
This is $x=y=0$ for $y=\tau-\lambda/2$ in [S6](../../rounds/R22/strategy/strategy.tex#L664).
The two identities still allow nonzero torsion until closure is used.
They name no line or rotation. Deducing local rotation, gluing the lines
and normalizing the speed are separate steps in the checked reduction.

### Check of the moment argument

I checked the interval and sign conventions against [X164 §1](../X164/audit.md#1-action-current-and-resonance),
[X182](../X182/result.md#L51), [Q5 §§3a–b](../../rounds/R22/strategy/REVIEW.md#L48)
and the [moving frame calculation](../../rounds/R22/strategy/review/moments.md#moving-frame-and-holonomy).

* **Return in all directions.** With $A=c\ne0$ and $K=c e^{-f}T$ throughout the
  open band, $\gamma(u)=\Phi_{\mu u}(z)$ has unit tangent $T$ for
  $\mu=|B(z)|/c$. At $P=2\pi/|\mu|$ the action time is $\pm2\pi$, so the
  return and its spatial derivative are the identity for either sign of $c$.
  To check the shear, put $Z(u)=D\Phi_{\mu u}(z)[N(z)/k(z)]$ and
  $a_N=Z\cdot N$, $d_L=Z\cdot L$. On the orbit $\mu DK=DT-T\otimes df$,
  using the open band to differentiate. The transverse block of $DT$ in
  $(N,L)$ is $\left(\begin{smallmatrix}-x&-\tau\\ \lambda-\tau&x\end{smallmatrix}\right)$.
  Differentiating the frame as well gives
  $a_N'=-xa_N$ and $d_L'=-2y a_N+xd_L$. Hence $ka_N=1$ and
  $m=-d_L/k$ satisfies $m'=2y/k^2$ with $m(P)=m(0)$. This gives the required
  zero integral. The [variational equation](../../lean-pressure/QS/Proofs/AngularDefectFlow.lean#L131)
  is already available. A single zero-speed leaf would not justify the transverse derivative of $K$ used here.
* **Two constants.** Set $b=k^2$, $U=kL$, $W=N/k$ and $E=x^2+y^2+b/4$.
  The [S6 brackets](../../rounds/R22/strategy/strategy.tex#L669) are
  $[T,U]=0$, $[T,W]=-T+(2y/b)U$ and $[U,W]=\lambda T+dU$ with
  $d=-1+2(x'-2\tau y)/b$. Jacobi gives $d'=U(2y/b)$.
  Substituting $U\log k=-2x\tau-\tau'$ and
  $U\tau=(x'+x^2-\tau^2+b/2)'$, with $\lambda'=0$, gives
  $U\lambda=8xx'+8yy'+2bx=4E'$. Since $[T,U]=0$, $U\lambda$ is constant
  on each closed orbit. Periodicity forces $E'=U\lambda=0$ throughout the
  band. Now $\mathcal D=U+\lambda T$ commutes with $T$, and substitution gives
  $\mathcal D E=S_6'$ for $S_6=2(yx'-xy')-(4E-b/2)y$. The same periodicity
  argument gives $S_6'=0$. This allows $\lambda$ to vary across orbits at the outset.
* **Existing Lean result for the zero set.** One part of the open work described in [result.md](result.md)
  is already proved elsewhere in this package. [`QS.PeriodicMoment.stationary_S_moving`](../../lean-pressure/QS/Proofs/PeriodicMomentConstant.lean#L59)
  handles continuation through every zero of $r=x^2+y^2$. With $w=b$
  and $r=E-b/4$, the project's [`Moments.S`](../../lean-pressure/QS/Defs/Moments.lean#L24)
  is $xy'-yx'+(E+r)y=-S_6/2$. The theorem takes smoothness, $b>0$,
  $b'=2bx$, the energy relation, stationarity of this scalar and one point
  with $r\ne0$. It then gives one constant $C$ with
  $x'=-b/4+Cy/b$ on the entire line. Thus $(x-Cm/2)'=-b/4<0$, impossible
  since $x-Cm/2$ takes the same value at $0$ and $P$. This uses no second
  forcing equation from 10. The axiom audit lists only the three standard
  axioms for `stationary_S_moving`. The geometric derivation and its application
  to this scalar theorem still need formalization.

For a follow-up proof, the current declaration order matters. `frenet_moment`
precedes `frenetHyp_band` and the current identities are in a module that
imports it. Placing the moment argument after those identities and before
`frenet_scalars_eq_zero` would make the inputs available without circular imports.

**GAPs and frozen changes.** No mathematical GAP was reported or found.
The missing proof is a Lean obligation in the accepted interval argument.
For the current S6 text, the scalar endgame is at [lines 717–728](../../rounds/R22/strategy/strategy.tex#L717),
past the lane's cited line 712. No frozen change was proposed or made.

## Graph evidence

For [b018fce0](../../knowledge/graph/b018fce0.md), the first two lines
cover constant pairing and nonvanishing strength gradient. The third covers
closure assuming the two scalar identities. The full theorem still needs
`frenet_moment`.

Lean: QS.ResonantBand.pairing_eq_const, commit 94c8787793d101248896a00b5b3b28d865a20575, check passed

Lean: QS.ResonantBand.strengthGrad_ne_zero, commit 94c8787793d101248896a00b5b3b28d865a20575, check passed

Lean: QS.ResonantBand.closure_of_moment, commit 94c8787793d101248896a00b5b3b28d865a20575, check passed

## Full status table

<details>
<summary>All 88 frozen statements and witnesses at 94c8787</summary>

| Declaration | Proved or named `sorry` dependencies |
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
| `QS.BinormalKernelRotation.proof` | `QS.BinormalKernelRotation` |
| `QS.BinormalKernelRotation_witness.proof` | proved |
| `QS.BinormalMixedRigidity.proof` | `QS.BinormalMixedRigidity` |
| `QS.BinormalMixedRigidity_witness.proof` | `QS.BinormalMixedRigidity_witness` |
| `QS.BinormalSliceRigidity.proof` | `QS.BinormalSliceRigidity` |
| `QS.BinormalSliceRigidity_witness.proof` | `QS.BinormalSliceRigidity_witness` |
| `QS.BinormalTraceRotation.proof` | `QS.BinormalTraceRotation` |
| `QS.BinormalTraceRotation_witness.proof` | proved |
| `QS.CircleRotation.proof` | `QS.CircleRotation` |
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
| `QS.ForceFreeProfile.proof` | `QS.ForceFreeProfile` |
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
| `QS.PeriodicMomentRigidity.proof` | `QS.MomentField.exists_puiseux_coef` |
| `QS.PeriodicMomentRigidity_witness.proof` | proved |
| `QS.PreferredHelicity.proof` | `QS.PreferredHelicity` |
| `QS.PressureP6Rigidity.proof` | `QS.PressureP6Rigidity` |
| `QS.PressureP6Rigidity_witness.proof` | `QS.PressureP6Rigidity_witness` |
| `QS.PressureRigidity.proof` | `QS.PressureRigidity` |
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
| `QS.RankOneCircle.proof` | `QS.BinormalMixedRigidity`, `QS.BinormalSliceRigidity`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.row_one`, `QS.RankDisk.rows`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness` |
| `QS.RankOneDisk.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.row_one`, `QS.RankDisk.rows` |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness` |
| `QS.RegularAngularAction.proof` | proved |
| `QS.RegularAngularAction_witness.proof` | proved |
| `QS.ResonantAzimuthal.proof` | `QS.ResonantBand.frenet_moment` |
| `QS.ResonantAzimuthal_witness.proof` | proved |
| `QS.SingularDefectBounds.proof` | proved |
| `QS.SingularDefectBounds_witness.proof` | proved |
| `QS.TransverseKernelRigidity.proof` | `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness` |
| `QS.ZeroHessianCircle.proof` | `QS.MomentField.exists_puiseux_coef`, `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment` |
| `QS.ZeroHessianCircle_witness.proof` | proved |
| `QS.ZeroHessianMoments.proof` | `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment` |
| `QS.ZeroHessianMoments_witness.proof` | `QS.ZeroMomentExample.exists_meridianLabel` |
| `QS.ZeroHessianRotation.proof` | `QS.ZeroHessianRotation` |
| `QS.ZeroHessianRotation_witness.proof` | proved |
| `QS.ZeroHessianRotation_witness_quartic.proof` | `QS.ZeroMomentExample.exists_meridianLabel` |
| `QS.ZeroPairingJoin.proof` | `QS.ZeroPairingJoin` |
| `QS.ZeroPairingJoin_witness.proof` | proved |

</details>
