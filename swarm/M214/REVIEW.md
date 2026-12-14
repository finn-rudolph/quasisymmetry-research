# M214 proof review · Core action and Hessian examples

**ACCEPTED for witness 05 and the reductions of 06 and 07.**
Of the three witnesses, only 05 is complete in Lean. The last two
conjuncts of 06 need both rank-one fillings. The last conjunct of 07
needs the same radial filling as 06.

## Check at `10e5b29756153066931557c7bdc67f3c756de52c`

I ran `SW_CORES=8-11 SW_MEM_GB=4 swarm/sw lean-pressure M214 check.sh`
from the clean worktree under the 4096 MiB cap. **PASS**, exit 0, without
comparator. The check output from the package header through PASS matched
[the lane log](check.txt).

| Step | Result |
|---|---|
| Register and hashes | 144 rows, 109 frozen, 448 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. The build listed 52 declarations using `sorry`, four in M214. |
| Axioms | 7,502 declarations outside tests. The check allows `propext`, `Classical.choice` and `Quot.sound`, plus `sorryAx` in `QS/Proofs/` and `QS/Lib/` during development. |

The five missing files flagged as `review` concern DefiniteExample,
DefiniteCircle and PressureP6Rigidity, all outside M214. Relative to
`ef8e66a`, the Lean changes are twelve `CoreExample*` modules and the three
witness proofs. The main proofs, register and frozen files are unchanged.

## Status of M214's frozen witnesses

| No. | Proof | Status or named `sorry` dependencies |
|---|---|---|
| 05 | `QS.CoreActionExtension_witness.proof` | proved |
| 06 | `QS.PrimitiveRanks_witness.proof` | `QS.CoreExample.meridian_radial`, `QS.CoreExample.meridian_vertical`, `QS.CoreExample.rotChart_radial`, `QS.CoreExample.rotChart_vertical` |
| 07 | `QS.SingularDefectBounds_witness.proof` | `QS.CoreExample.meridian_radial`, `QS.CoreExample.rotChart_radial` |

I checked the closures separately with `#print axioms` via
`swarm/sw lean-pressure M214 lake env lean --stdin`. Witness 05 uses only the
three standard axioms. It covers arbitrary $p_0,C$, the squared label on
$(0,1/16)$, reversed input, unbounded speed and extended primitive $-s-C$
with its core products. Both other witnesses and both `hasRankOneFilling_*`
theorems use `sorryAx`. The resonant and varying filling and core data,
`extended_resonant`, the rank-zero and rank-two calculations, and both
rank-one Hessian projections use only the three standard axioms.
The main theorem `QS.SingularDefectBounds.proof` remains open.
Its `sorry` appears in none of the three witness closures.

## Four new `sorry` lemmas

Each is a whole named theorem in `QS.CoreExample` with no extra premise.
Write $q=R^2$, $g(q,z)=\Psi$ for the indicated [control](../../lean-pressure/QS/Defs/RankExamples.lean#L19)
and $S=\{q>0,\ (q-1)^2+z^2<r^2,\ g(q,z)<b\}$.

| Lemma in `CoreExampleControlsGeo.lean` | Control and $(r,b)$ | Verdict |
|---|---|---|
| [`meridian_vertical`](../../lean-pressure/QS/Proofs/CoreExampleControlsGeo.lean#L294) | Vertical, $(1/20,10^{-6})$ | Accept as open. Smooth disk onto $S$. |
| [`rotChart_vertical`](../../lean-pressure/QS/Proofs/CoreExampleControlsGeo.lean#L309) | Vertical, $(1/20,10^{-6})$ | Accept as open. Equivariant chart for every $0<t<b$. |
| [`meridian_radial`](../../lean-pressure/QS/Proofs/CoreExampleControlsGeo.lean#L322) | Radial, $(1/10,1/20000)$ | Accept as open. Smooth disk onto $S$. |
| [`rotChart_radial`](../../lean-pressure/QS/Proofs/CoreExampleControlsGeo.lean#L331) | Radial, $(1/10,1/20000)$ | Accept as open. Equivariant chart for every $0<t<b$. |

The following arguments check plausibility for the full stated domains.
For each control the smoothness, [star and boundary inequalities](../../lean-pressure/QS/Proofs/CoreExampleStar.lean#L45)
and the midplane derivative bound have no `sorryAx` dependency. In particular
$q\ge 1-r>0$ on the closed disk. Along every ray from $(1,0)$, $g$ starts
at zero, has positive radial derivative away from the center through radius
$r$, and reaches at least $b$ there. Each level $0<t\le b$ therefore occurs
once per ray, transversely. The implicit function theorem gives a smooth
periodic radius, also at a possible contact with the outer circle for $t=b$.

### Meridian disks

[`IsMeridianChart`](../../lean-pressure/QS/Proofs/CoreExampleMeridian.lean#L33)
requires a smooth injective map on the open unit disk with image exactly $S$
and bijective derivative throughout. A direct inverse construction works for
both controls. Put $v=(q-1,z)$, $d^2=v_1^2+v_2^2$ and map $S$ to the disk by
$$
F(q,z)=\frac{v}{\sqrt{d^2+b-g(q,z)}}.
$$
It preserves direction. On each ray its radius increases from zero to the
limit one, with derivative
$(b-g+d\,\partial_d g/2)/(d^2+b-g)^{3/2}>0$.
The angular scale is positive and the derivative at the center is
$b^{-1/2}I$. Thus $F$ is a smooth bijective local diffeomorphism. Its inverse,
extended arbitrarily outside the open disk, supplies the required map.
`Axi.isOpenSolidTorus_starSolid` handles revolution and the longitude fibers.
This isolates just the solid topology.

### Leaf charts

[`IsRotChart`](../../lean-pressure/QS/Proofs/CoreExampleBoozer.lean#L75)
requires a $C^1$ immersion onto the whole leaf with fibers exactly modulo
$2\pi$ in both angles, the rotation orbit with generator $K=e_z\times x$,
and a constant [poloidal row](../../lean-pressure/QS/Defs/LeafAngles.lean#L22).
There is no parameter regularity requirement across leaves.

For fixed $0<t<b$, lift the meridian level by $(q,z)\mapsto(\sqrt q,0,z)$.
This gives one smooth embedded circle $C$. Write $G=\nabla\Psi$ and
$V=K\times G$. Both are nonzero there, and $V$ is tangent to $C$. Orient
arclength $\ell$ along $V$ and set
$$
D=\frac1{2\pi}\oint_C\frac{1+|G|^2}{|V|}\,d\ell,\qquad
d\theta=\frac{1+|G|^2}{D|V|}\,d\ell .
$$
The resulting meridian $Y(\theta)$ runs once per $2\pi$, with
$Y'=aV$ for $a=D/(1+|G(Y)|^2)$. Let $\bar a$ be the mean of $a$ over
$0\le\theta\le 2\pi$ and take a periodic primitive $\nu$ of $a-\bar a$. Then
$X(\theta,\phi)=\operatorname{Rot}_{\phi+\nu(\theta)}Y(\theta)$ covers the
leaf. The meridian determines $\theta$ modulo $2\pi$ and periodic drift
then leaves exactly the longitude period since $R>0$.
At $X$ the columns are $aV+(a-\bar a)K$ and $K$, independent and with the
required rotation law. For $B=(V+K)/q$, the identities $V\times K=qG$ and
$|V|^2=q|G|^2$ give
$$
B\cdot X_\theta=D-\bar a,\qquad
G\cdot(B\times X_\theta)/|G|^2=-\bar a .
$$
This checks both signs and both closing conditions.

`Axi.chart_of_rotChart` supplies the toroidal row, strength phase and
variation. `Axi.rankOneGeometry_of_star` and `Axi.hasRankOneFilling_of`
assemble the rest. These implications and the revolution theorem have
only the standard axioms. All four open statements are exact, plausible
and strictly smaller than the requested fillings. None assumes a filling
or a conclusion that its caller must first establish.

## GAPs and frozen statements

The lane reported no GAP. I found no mathematical gap in the
[S6 controls](../../rounds/R22/strategy/strategy.tex#L972) or the change to
explicit star-shaped sublevels. The four constructions above remain to be
formalized. No frozen statement change was proposed.

<details>
<summary>Remaining frozen status rows from the check (65 total including M214, 18 proved and 47 open)</summary>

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
| `QS.TransverseKernelRigidity.proof` | `QS.TransverseKernelRigidity` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness` |
| `QS.ZeroHessianCircle.proof` | `QS.ZeroHessianCircle` |
| `QS.ZeroHessianCircle_witness.proof` | `QS.ZeroHessianCircle_witness` |
| `QS.ZeroHessianMoments.proof` | `QS.ZeroHessianMoments` |
| `QS.ZeroHessianMoments_witness.proof` | `QS.ZeroHessianMoments_witness` |

</details>

## Graph evidence

Lean: QS.CoreActionExtension_witness, commit 10e5b29756153066931557c7bdc67f3c756de52c, check passed
