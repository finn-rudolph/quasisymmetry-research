# M252 proof review · Frenet moments on a resonant band (32)

**ACCEPTED for the reduction. [Statement 32](../../lean-pressure/QS/Statements/ResonantAzimuthal.lean#L13) remains open in Lean.**
[The proof of 32](../../lean-pressure/QS/Proofs/ResonantAzimuthal.lean#L24)
now depends on exactly two named lemmas, `QS.ResonantBand.jet_energy`
and `QS.ResonantBand.jet_moment`. Both are sound local obligations.
The [witness](../../lean-pressure/QS/Proofs/ResonantAzimuthal_witness.lean) is proved.
I found no mathematical GAP.

## Check

I ran the following on the clean M252 worktree at
`c6ffa0d44a1d21a29b2ab811c3582c1e3f691fc7`, on cores 14–15 in the
4096 MiB scope. **PASS**, exit 0. No comparator was requested or run.

~~~sh
SW_CORES=14-15 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure M252 check.sh
~~~

| Check | Result |
|---|---|
| Register and hashes | 174 rows, 714 project files, all 136 frozen hashes matched |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. Across the package 55 declarations directly use `sorry`. |
| Axiom audit | 12,929 declarations outside tests. The checker permits `propext`, `Classical.choice`, `Quot.sound` and the development allowance for `sorryAx` in `QS/Proofs` and `QS/Lib`. |
| Frozen entries | 37 proved (12 statements and 25 witnesses), 51 with named dependencies. The full table follows below. |

Relative to launch `cb381ae`, M252 changed twelve `ResonantBand*`
proof modules, nine of them new. I followed the imports of
`QS.Proofs.ResonantAzimuthal`. The 53 project modules including the root
form an acyclic graph. The only statement modules are 03, 08 and 32.
The scalar argument imports 10's `PeriodicMomentConstant` with its
helpers. There is no import of 33–35 or 40. In the other direction the
audit lists both jets under 40, 41, 43 and 44 as well as 32.

## What is proved

The checker's `axioms.out` gives **148 of 157 declarations free of
`sorryAx`** in the twelve changed modules, including generated declarations.
The [report's heading “all axiom-clean”](result.md#L68) is too broad.
The following table accounts for the nine affected declarations and the
unchanged entry point. Short names are in `QS.ResonantBand`.

| Declaration | Named `sorry` dependencies |
|---|---|
| `jet_energy`, `jet_moment` | Each is a direct `sorry`. |
| `energy_const` | `jet_energy` |
| `moment_const`, `frenet_moment` | Both jets |
| `frenet_scalars_eq_zero`, `frameHyp_band`, `frame_rigid`, `local_rotation`, `QS.ResonantAzimuthal.proof` | Both jets |

The following steps pass with just the three standard axioms. On the
band, $T=B/\lVert B\rVert$ and $f=\log\lVert B\rVert$. Primes denote
differentiation along $T$, and $V$ below denotes the binormal field.

* **Orbit and return.** [`exists_band_orbit`](../../lean-pressure/QS/Proofs/ResonantBandOrbit.lean#L104)
  gives a closed unit-speed orbit. For signed pairing $c\ne0$, put
  $\mu=\lVert B(z)\rVert/c$ and $P=2\pi/|\mu|$. The time $\mu P=\pm2\pi$
  is fixed when taking the spatial derivative. The action at this time
  is the identity on an open set, so
  [its differential](../../lean-pressure/QS/Proofs/ResonantBandReturn.lean#L84)
  returns $\kappa(z)=\nabla f(z)$ to itself for either sign. With
  $Z(u)=D\Phi_{\mu u}(z)\kappa(z)$, $V=T\times\kappa$, $w=|\kappa|^2$
  and $y=\tau-\lambda/2$, the [pairings](../../lean-pressure/QS/Proofs/ResonantBandRates.lean#L30)
  give $\alpha=Z\cdot\kappa=w(z)>0$ and
  $((Z\cdot V)/w)'=-2\alpha y/w$. This gives
  [`zero_integral`](../../lean-pressure/QS/Proofs/ResonantBandReturn.lean#L44),
  $\int_0^P (y/w)\,du=0$. Closure of a single trajectory would give no such spatial derivative.
* **Transport.** [`fderiv_frenetTwist_along`](../../lean-pressure/QS/Proofs/ResonantBandConstants.lean#L34)
  gives $T\lambda=0$ on the band. [`FrenetHyp.fderiv_V_T`,
  `along_V_along` and `orbit_eq_zero`](../../lean-pressure/QS/Proofs/ResonantBandCommute.lean#L102)
  give $[T,V]=0$, transport of $Vg$ when $Tg=0$ throughout the open set,
  and vanishing of a $T$-constant total derivative on a closed orbit.
* **Scalar conclusion.** [`FrenetHyp.orbit_rigid`](../../lean-pressure/QS/Proofs/ResonantBandScalars.lean#L152)
  takes $E'=S'=0$ on the open set and the zero integral on the orbit as
  explicit hypotheses. In [`endgame_of_moments`](../../lean-pressure/QS/Proofs/ResonantBandEndgame.lean#L28),
  the normalization is `Moments.S` $=-S/2$ since $r=x^2+y^2=E-w/4$.
  If $r$ is ever positive, [`stationary_S_moving`](../../lean-pressure/QS/Proofs/PeriodicMomentConstant.lean#L59)
  gives $x'=-w/4+C y/w$ with one $C$ across all zeros. Integration over
  a period contradicts $w>0$. Thus $x=y=0$.

## Verdicts on the two new `sorry` lemmas

The [moved `frenet_moment`](../../lean-pressure/QS/Proofs/ResonantBandMoment.lean#L34)
keeps its statement from `cb381ae`. It asks for $x=0$ and $2\tau=\lambda$
on the whole resonant band. Both new lemmas ask for differential
identities at each point of an arbitrary open set $W$. They require no
action, periodicity, current profile or rigidity conclusion.

In [`FrenetHyp W T f`](../../lean-pressure/QS/Proofs/ResonantBandTwist.lean#L60),
$T,f$ are smooth on $W$, $T$ is unit and divergence free, and
$\nabla_TT=\kappa=\nabla f\ne0$ with $T\cdot\kappa=0$.
The [scalar fields](../../lean-pressure/QS/Proofs/ResonantBandScalars.lean#L36)
use $x=w'/(2w)$, $\tau=\kappa'\cdot V/w$, $\lambda=T\cdot\operatorname{curl}T$ and

$$
 E=x^2+y^2+w/4,\qquad S=2(yx'-xy')-(4E-w/2)y .
$$

1. **[`jet_energy`](../../lean-pressure/QS/Proofs/ResonantBandJets.lean#L27) — accepted as exact, plausible and smaller.**
   Under `FrenetHyp` and $T\lambda=0$ throughout $W$, it asserts
   $V\lambda=4E'$. [`energy_const`](../../lean-pressure/QS/Proofs/ResonantBandConstants.lean#L46)
   supplies both premises using `frenetHyp_band` and `fderiv_frenetTwist_along`
   on the open part $W$ of the given regular band over $D$.
   Transport makes $V\lambda$ constant along each orbit.
   Periodicity of $4E$ then forces $E'=0$ at every point of $W$.
2. **[`jet_moment`](../../lean-pressure/QS/Proofs/ResonantBandJets.lean#L34) — accepted as exact, plausible and smaller.**
   Under the same premises and $E'=0$ throughout $W$, it asserts
   $VE=S'$. [`moment_const`](../../lean-pressure/QS/Proofs/ResonantBandConstants.lean#L79)
   obtains the extra premise from `energy_const` for every point, so
   transport applies to $VE$ too. Periodicity of $S$ gives $S'=0$.
   There is no circular use of the second jet to obtain the first constant.

## Independent calculation of the jets

I used the orthogonal frame $(T,\kappa,V)$, retaining both transverse
lengths $\sqrt w$. This checks [S6](../../rounds/R22/strategy/strategy.tex#L669)
and [Q5](../../rounds/R22/strategy/review/moments.md#second-moment)
without needing to fix curvature in the [lane's Taylor calculation](review/jetreduce.py).
I checked the algebra of the frame projections symbolically. The derivation
below is on paper. Both Lean proofs remain to be supplied.

Write $\ell=\tfrac12\log w$, $h=\kappa\ell$, $b=V\ell$,
$q=\langle\nabla_V\kappa,V\rangle/w$ and $p=\lambda-\tau$.
Here $\kappa\ell$ denotes differentiation along $\kappa$.
The frame equations are

$$
\begin{array}{c|ccc}
X & \nabla_X T & \nabla_X\kappa & \nabla_X V\\ \hline
T & \kappa & -wT+x\kappa+\tau V & -\tau\kappa+xV\\
\kappa & -x\kappa+pV & wxT+h\kappa+bV & -wpT-b\kappa+hV\\
V & -\tau\kappa+xV & w\tau T+b\kappa+qV & -wxT-q\kappa+bV
\end{array}
$$

Indeed, differentiating $T\cdot\kappa=0$ and using symmetry of $\nabla^2 f$
fixes the $\kappa$ components in the first column. Curl and divergence
give its two remaining transverse coefficients. The same Hessian symmetry
and the definitions give the middle column. The last follows from
$V=T\times\kappa$ with the project's [orientation](../../lean-pressure/QS/Defs/Space.lean#L21).
In particular $[V,T]=0$, $[\kappa,T]=wT-2x\kappa-2yV$ and
$[\kappa,V]=-w\lambda T-2b\kappa+(h-q)V$.

Use $[\nabla_X,\nabla_Y]F=\nabla_{[X,Y]}F$ in Euclidean space.
For $F=T$ and $(X,Y)=(\kappa,T),(V,T)$ the transverse coefficients give

$$
 h=w-x'+x^2+3\tau^2-2\lambda\tau,\qquad
 b=-\tau'-2x\tau,\qquad q=x'+x^2-\tau^2.
$$

For $F=\kappa$ and $(X,Y)=(V,T)$ they give $Vx=b'$ and
$V\tau=q'+wx$. For $F=T$ and $(X,Y)=(\kappa,V)$ the $V$ coefficient
is $\kappa x-Vp+x(h+q)-\lambda b=-2bp+x(h-q)$.
Thus $Vp=\kappa x+2xq-2yb$. Apply $[\kappa,T]$ to $\ell$ to get
$\kappa x=h'+wx-2xh-2yb$. Adding $V\tau$ and using $\lambda'=0$ yields

$$
 V\lambda=(h+q)'+2wx+2x(q-h)-4yb
          =8xx'+8yy'+2wx=4E'.
$$

For the second jet put $\mathcal D=V+\lambda T$. Since $\lambda'=0$,

$$
 \mathcal D\ell=-y'-2xy,\qquad
 \mathcal D x=(-y'-2xy)',\qquad
 \mathcal D y=(x'+x^2-y^2+w/2)'-V\lambda/2.
$$

Expanding $\mathcal D E=2x\mathcal D x+2y\mathcal D y+(w/2)\mathcal D\ell$
with $w'=2wx$ gives $\mathcal D E-S'=y(4E'-V\lambda)=0$ by the first jet.
Consequently $VE=S'$ when $E'=0$. The calculation never divides by
$x$, $y$ or $x^2+y^2$.

## GAPs and frozen changes

None reported or found. The open work consists of the two local Lean
proofs. No frozen change was proposed or made.

## Graph evidence

For [b018fce0](../../knowledge/graph/b018fce0.md), these lines cover the
return integral, transport and the conditional scalar conclusion.
The full resonant-band theorem still depends on both jets.

Lean: QS.ResonantBand.zero_integral, commit c6ffa0d44a1d21a29b2ab811c3582c1e3f691fc7, check passed

Lean: QS.ResonantBand.FrenetHyp.along_V_along, commit c6ffa0d44a1d21a29b2ab811c3582c1e3f691fc7, check passed

Lean: QS.ResonantBand.FrenetHyp.orbit_rigid, commit c6ffa0d44a1d21a29b2ab811c3582c1e3f691fc7, check passed

## Full status table

<details>
<summary>All 88 frozen entries at c6ffa0d</summary>

| Declaration | Proved or named `sorry` dependencies |
|---|---|
| `QS.ActiveClockField.proof` | `QS.ActiveClockField` |
| `QS.ActiveClockField_witness.proof` | `QS.ActiveClockField_witness` |
| `QS.AngularDefect.proof` | proved |
| `QS.AngularDefect_witness.proof` | proved |
| `QS.AngularRigidity.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.DefiniteCircle`, `QS.FormalRotation`, `QS.NonzeroPairingJoin`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ResonantBand.jet_energy`, `QS.ResonantBand.jet_moment`, `QS.ZeroHessianRotation`, `QS.ZeroPairingJoin` |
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
| `QS.CircleRotation.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.FormalRotation`, `QS.NonzeroPairingJoin`, `QS.ResonantBand.jet_energy`, `QS.ResonantBand.jet_moment`, `QS.ZeroHessianRotation` |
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
| `QS.ForceFreeProfile.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.DefiniteCircle`, `QS.FormalRotation`, `QS.NonzeroPairingJoin`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ResonantBand.jet_energy`, `QS.ResonantBand.jet_moment`, `QS.ZeroHessianRotation`, `QS.ZeroPairingJoin` |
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
| `QS.PressureRigidity.proof` | `QS.BinormalKernelRotation`, `QS.BinormalTraceRotation`, `QS.DefiniteCircle`, `QS.FormalRotation`, `QS.NonzeroPairingJoin`, `QS.PreferredPlane_meridian`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants`, `QS.ResonantBand.jet_energy`, `QS.ResonantBand.jet_moment`, `QS.ZeroHessianRotation`, `QS.ZeroPairingJoin` |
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
| `QS.RankOneCircle.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.rows`, `QS.RankMixed.formal_moving_arc`, `QS.RankMixed.row20_identity`, `QS.RankMixed.row31_reduced`, `QS.RankMixed.row32_identity`, `QS.RankMixed.row4_reduced`, `QS.RankSlice.drift_arc_S_const`, `QS.RankSlice.row_jets`, `QS.RankSlice.slice_vanishes`, `QS.RankTransverse.constantInvariants`, `QS.RankTransverse.movingInvariants` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness` |
| `QS.RankOneDisk.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.rows` |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness` |
| `QS.RegularAngularAction.proof` | proved |
| `QS.RegularAngularAction_witness.proof` | proved |
| `QS.ResonantAzimuthal.proof` | `QS.ResonantBand.jet_energy`, `QS.ResonantBand.jet_moment` |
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

</details>
