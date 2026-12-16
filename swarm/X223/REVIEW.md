# X223 proof review · Statement 20

Reviewed `d2a14007d8cfd8b176a9fdb74fc96a44d2f3755c` in `lean-pressure/`.

**Accept the partial reduction.** [Statement 20](../../lean-pressure/QS/Statements/ParticularAlgebraicity.lean)
remains open. X223 replaces the single `fast_branch` admission by
eleven principal direction lemmas and six signed boundary lemmas.
The three earlier obligations `QS.ParticularAlg.signed_limits`,
`QS.ParticularAlg.fast_early` and `QS.ParticularAlg.fast_pair` remain
outside this assignment. The witness has its own unfinished proof.

## Pressure check

**PASS**, exit 0 in about eight minutes including the queue. I ran
the following on the requested revision with the existing cache, on
cores 6–7 under the 5120 MB scope cap, without a comparator.

```sh
SW_TIMEOUT=3600 SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X223 check.sh
```

The register and hash check covered 174 rows, 136 frozen, and 2,328
project files. The forbidden-construct scan found zero hits. The build
including tests passed with 72 declarations reporting `sorry`. The
axiom audit checked 71,567 declarations outside tests. It allows
`Classical.choice`, `Quot.sound` and `propext`, plus `sorryAx` in
`QS/Proofs/` and `QS/Lib/` during development.

The audit shows only the three standard axioms for `Principal.surface`,
`Signed.star`, `Opposite.impossible`, `Signed.Section.equation`,
`Signed.ExtraCurve.exclude`, `Signed.transverse_normal`,
`Signed.Landing.arrive` and `Model.complete`. It still shows `sorryAx`
for `principal`, `Signed.select`, `construct`, `fast_branch` and
`QS.ParticularAlgebraicity.proof`. The last depends on exactly the
20 admissions identified above and detailed below. The graph line
records the development check only.

Lean: QS.ParticularAlgebraicity, commit d2a14007d8cfd8b176a9fdb74fc96a44d2f3755c, check passed

## Scope

From launch `7ae4d68` the lane added 80 `AlgFastBranch` modules. The
only edit to a pre-existing Lean file adds an import and applies
`Fast.Branch.construct h hv hG` to the unchanged
[`fast_branch`](../../lean-pressure/QS/Proofs/ParticularAlgSurface.lean#L23).
The inputs are an analytic moving chart with $G>0$, particular degrees
one and two and P4, the pole bound for $N=C_{43}$ with the cubic
pairs deleted, and transcendence of $G$ over $\mathbb C(k)$.
The conclusion still includes the differential map on the entire
state algebra, transcendence degree at most one for the coefficient
field, and the condition that $zU_1,z^3U_3$ cannot both lie in $zO$.

[`construct`](../../lean-pressure/QS/Proofs/AlgFastBranchFinish.lean)
uses the principal directions both to bound the surface dimension
and to reach the signed point. [`select`](../../lean-pressure/QS/Proofs/AlgFastBranchSelection.lean)
uses a branch there and, when needed, a second one at a new equilibrium.
These supply the curve for the passage to the fast frame. This separates
the remaining tests from the construction at the fast point and the
later coefficient comparisons.

## Verdicts on the new admissions

**Accept each of the following as an exact, plausible, strictly smaller
open lemma.** Each has a single whole-proof `sorry`. I checked the
predicates and the inputs at their uses. The names below are relative
to `QS.ParticularAlg.Fast.Branch`. The source calculations cited here
are evidence for plausibility. They still need Lean proofs.

### Eleven tests at a pole

[PoleTests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean)
uses the [faces](../../lean-pressure/QS/Proofs/AlgFastBranchFaces.lean)
of [X153 P](../X153/directions.md) and the two evaluations of
[X158 §2](../X158/algebraicity.md#2-principal-directions-and-the-algebraic-norm-case).
All have the actual `Chart` through `polar h`.
[`principal`](../../lean-pressure/QS/Proofs/AlgFastBranchPrincipal.lean)
treats any place of order $-1$ on $G$, trivial on $\mathbb C(k)$.
This gives generic nonzero curvature and forces $G$ transcendental over
$\mathbb C(k)$. `Place.exists_over` supplies such a place in `construct`.
The order takes values in $\mathbb Q$. The residue field can be larger
than $\mathbb C$. The tests use leading identities before specialization.

* **`principal_faces`.** The proposed cover retains the two stationary
  candidates and all the exceptional charts to be tested below.
  One qualification to [the report](result.md#L97) matters for a future
  proof. The [degree check](../X153/verify_directions.txt) uses the
  quartic and nine derivatives. The number 16 is the degree bound from
  the cut. The cover also needs the moving angular argument at $u=p/\rho=0$.
  Indeed (A) with $v=T/\rho=1$ gives $b=-2\pm\sqrt2$, so these points
  are neither `Isolated` ($b=0$) nor in `FiniteFace`. Since $D_0u=-bv\ne0$,
  the flow reaches the moving conic in the $p$ chart. Use the rank test
  there, as in [X153 P](../X153/directions.md#angular-directions-a).
  A common rank lemma on the image closure would also serve `Angle.moving`.
* **`Angle.moving`.** On the finite conic the two nonvanishing conditions
  make $B(1+v^2)$ nonzero in residue. The flow and the generic five-column
  rank test apply even when curvature depends on the conic parameter.
* **`Angle.axis`.** At zero velocity with $B=0$, `Angle.unit` gives
  $v^2=1$. Transcendental curvature supplies the axis. At $k^2=0$
  the Jacobian has rank four. Its kernel has rates $0,-2$ and zero
  $z$ component, giving the local exclusion together with the moving test.
* **`Isotropic.tilt`.** Nonzero residue of $x=X/p$ makes $p/X$ finite
  and nonzero. This is the isotropic family leading to H1. The test
  includes the equilibrium at $p/X=-1/2$ and the exceptional profile
  $d=-9/4$. At $x=0$ in residue `Isotropic.direction` already suffices.
* **`Isolated.exclude`.** All five smaller ratios in the isolated $T$
  chart are specified. Both comparisons in P apply, including the second
  when the tilt is small compared with the larger of $p/T,\alpha/T$.
  After eliminating $b,s$ with pivots 8 and 8, the second system uses
  the [determinant and minors](../X153/verify_directions.txt) in the
  two cases for the leading $\alpha$ component.
* **`LargeTilt.exclude`.** The ratios are exactly the starting place of
  [H](../X153/horizon.md). The norm pole and generic curvature supply
  the lower dimension bound. H and [L](../X153/lifts.md) still require a
  substantial proof, including the exceptional H2 lifts. This obligation
  concerns only the $X$-dominant chart.
* **`Vertical.line`.** With $\rho=\alpha$, `Vertical.sign` gives
  $D\beta/\alpha^2\to2j$. Away from $b=-j$ the velocity $2(b+j)$
  sweeps the line. The rank-four test at $b=0$ forces the normal
  coordinates to be $O(1/\alpha)$, incompatible with $1/G\to0$.
* **`Vertical.axis`.** For $b=-j$ the obligation is the existence of
  the [ring and centre](../../lean-pressure/QS/Proofs/AlgFastBranchVertical.lean#L169).
  Localize the normalized chart at the generic axis. Excluding the
  other nearby directions makes the radical of $(1/G)$ there equal to
  the centre $P$, so Noetherianity supplies $P^e\subseteq(1/G)$.
  The field vanishes on the axis and $-D\alpha/\alpha^2$ has residue 2.
  The local isolation step needs the exclusions on the image closure,
  beyond their statements just at the original place. The opposite
  rates contradiction is separate in `Vertical.fixed`.
* **`Vertical.beta`.** The vertical equation and $\alpha/\beta\to0$
  leave the pure $\beta$ direction. The pure terms gain powers of
  $(x,a,s)$ while the linear terms cycle between $p/\beta,T/\beta$.
  Even without discreteness, multiples of a fixed positive rational
  order eventually exceed the smaller finite order of this pair.
  At least one member is nonzero since $G\ne0$.
* **`Station.first`** and **`Station.second`.** At
  $(x,a,v^2)=(0,2/3,-145/117)$ and $(1,1,0)$ respectively,
  `Leading` asks for the residues of $c^7N$ and $c^7(cDN)$, $c=1/p$.
  These are $f,7af$ with $f=-4096(1-145/117)/243$ and $f=-384$
  respectively. The sign follows from $\delta c=-\lambda c$ and
  $\lambda=a$ there. The weight-seven term is curvature independent.
  Both evaluations require the reduction of the actual $C_{43}$.
  `Leading.zero` uses the pole bound afterwards, so neither evaluation
  assumes a vanishing residual.

### Six tests on the signed boundary

These names have the additional prefix `Signed.`. On the section
$c=\ell=0$, a [`Path`](../../lean-pressure/QS/Proofs/AlgFastBranchPaths.lean#L20)
is a nonconstant series over an extension field of $\mathbb C$,
centred at the specified point, with $\delta z=z$. It carries the
[differentiated equation](../../lean-pressure/QS/Proofs/AlgFastBranchHorizon.lean#L249)
for the actual residual. The signed parameter $t=jT/p$ equals 1
at the star and both secondary points used below. Thus $1+t$ is
a unit on these series. Cancelling the clearing power recovers
$(\delta+7a-5bt)\mathcal N=0$ as in [X158 §3](../X158/algebraicity.md#3-the-last-surface).
In particular the diagonal multiplier at the star vanishes at
source order five. One cannot impose $\mathcal N_5=0$.

* **[`signed_lift`](../../lean-pressure/QS/Proofs/AlgFastBranchSelection.lean#L21).**
  It only requires a representative of $(1+t)^m\ell Yc^5N$ in
  the eight-generator horizon algebra for some $m$. The signed jet
  inequalities of [X153 S](../X153/boundary.md#a-regular-chart-and-a-second-row)
  allow all other denominators to be cleared by
  $c^2=\ell Y(1-t^2)$. This works before choosing a point.
  The later series tests will also need the explicit representative
  and its restriction to the section.
* **[`Path.mixed_products`](../../lean-pressure/QS/Proofs/AlgFastBranchStarTests.lean#L41).**
  In [`Path.slots`](../../lean-pressure/QS/Proofs/AlgFastBranchPaths.lean#L213),
  $(X,Y,B,V,A)=(x_2,Y_2,s_2,t_4,a_4)$. The indices double those of
  the rate-two parameter in the source. The requested products are
  $X^8Y^7$ when $V=0$ and $X^{14}Y^2$ when $VXY\ne0$. They agree
  with the [rational identities](../X158/check_mixed.txt) through
  source order eleven. In the second case the squared pressure identity
  forces $\Pi=0$ before eliminating $W$. This uses the original chart,
  available through `h`, even though $W$ is absent from the generators.
* **[`Path.axis_products`](../../lean-pressure/QS/Proofs/AlgFastBranchStarTests.lean#L44).**
  All five [`Axes` implications](../../lean-pressure/QS/Proofs/AlgFastBranchPaths.lean#L160)
  agree with the homogeneous versions of the small systems. In
  particular the $X=0$, $Y\ne0$ case keeps the fourth power of
  $16A+Y^2$ and both factors multiplying $16V-B(B+Y)$.
  The two product lemmas supply `Slots.choose` in `Path.first`.
  Neither asks for an all-orders identification of the curve.
* **[`TiltCurve.quadratic`](../../lean-pressure/QS/Proofs/AlgFastBranchStarTests.lean#L224).**
  At $x=1$, the H1 point has $(t,a,b,s)=(1,-1/5,9/5,-102/25)$,
  exactly the values supplied by `TiltCurve.exclude`. Modulo $x-1$
  the two goals are $J\subseteq(c,Y)+\mathfrak mJ$ and
  $Y^2\in cJ+\mathfrak mJ^2$, where $J$ is the ideal generated by
  the six specified normal coordinates and $\mathfrak m=\ker\chi$.
  In [L](../X153/lifts.md#family-h1) the five pivot columns include
  the auxiliary pressure variable. It can be eliminated by the
  pressure row, whose coefficient there is $-3/4$. The invertible
  minor gives the first inclusion. The [projection](../X153/verify_lifts.py#L21)
  kills the linear part for **all** $\ell$. This matters because
  $\ell J$ need not lie in $\mathfrak mJ^2$. After projection one can
  discard quadratics containing $c$ or with a coefficient in
  $\mathfrak m$. Substituting the linear solution leaves the
  [three coefficients](../X153/verify_lifts.txt#L6) times $Y^2$.
  I checked that even the first two suffice. Removing scalar factors,
  their integer quadratics reduce modulo 11 to $6d^2+2d+8$ and
  $3d^2+7d+1$. Their resultant is 2 modulo 11, hence nonzero over
  $\mathbb Q$. This gives the second inclusion once the projected
  identities are proved. The norm square, cubic step and
  transverse exclusion are separate. This test needs more information
  about the pressure remainder than its logarithmic rate alone.
* **[`Path.middle_series`](../../lean-pressure/QS/Proofs/AlgFastBranchSecondary.lean#L220).**
  At $Y=-4,t=1,b=2$ the only positive joint rate is 1 and its
  vector has nonzero $x$ component. The same profile value must
  satisfy both [order-three and order-four equations](../X158/secondary.txt)
  once $x_1\ne0$. The coefficients match, including the quartic
  factor $x_1^4$. The lemma packages the entire local obstruction.
  The elementary incompatibility is already proved in `incompatible`.
* **[`Path.right_coefficients`](../../lean-pressure/QS/Proofs/AlgFastBranchSecondary.lean#L225).**
  At $Y=-4,t=1,b=3$ the positive rates are 2 and 6. The source
  order-eight unit ideal with normalized first tilt excludes $x_2\ne0$.
  The order-three residual at $x_2=0$ reduces to $51Y_2^3$.
  These are the two inputs to the remaining comparison in `Path.second`.

## GAPs and frozen statements

The lane reports no mathematical GAP. I found no change needed in
[X153](../X153/REVIEW.md) or [X158](../X158/REVIEW.md). The extra
angular case in `principal_faces` is work to include from P, and the
uniform projection needed for H1 is present in L. No change to a
frozen statement was proposed. The witnesses and generators are
unchanged. The mathematical evidence for [40380b5f](../../knowledge/graph/40380b5f.md)
remains separate from the unfinished formal proof.

## Package status table

Of 44 statements and 44 witnesses, **24 statements and 25 witnesses
are proved**. Each row refers to `QS.<name>.proof` and the corresponding
`_witness.proof` where present. **Self** means that proof itself is
the sole admission. A dash means there is no witness entry. A sum
denotes the union of the dependency groups below.

| Statement | Proof | Witness |
|---|---|---|
| `ActiveClockField` | Proved | Self |
| `AngularDefect` | Proved | Proved |
| `AngularRigidity` | C + T + M + Z + D | `witness_resonant` proved, `witness_varying` proved |
| `AxialStrength` | Proved | Proved |
| `BinormalKernelRotation` | Proved | Proved |
| `BinormalMixedRigidity` | M | Self |
| `BinormalSliceRigidity` | Proved | Self |
| `BinormalTraceRotation` | Proved | Proved |
| `CircleRotation` | C | Proved |
| `ClockCurveExclusion` | Self | Self |
| `ClosedFrenetCircle` | Proved | Proved |
| `CoreActionExtension` | Proved | Proved |
| `CubicFirstExclusion` | Self | Self |
| `DefiniteBoozerDisk` | Proved | Self |
| `DefiniteCircle` | Self | Self |
| `ForceFreeProfile` | C + T + M + Z + D | Proved |
| `FormalRotation` | Proved | Proved |
| `IndependentClockDimension` | Self | Self |
| `IndependentClockExclusion` | Self | Self |
| `JointBoozerAtlas` | Proved | Proved |
| `MagneticTimeAnalytic` | Proved | Proved |
| `NonzeroPairingJoin` | Proved | Proved |
| `ParticularAlgebraicity` | A | Self |
| `ParticularConics` | A + P | Self |
| `ParticularPlaces` | P | Self |
| `PeriodicMomentRigidity` | Proved | Proved |
| `PreferredHelicity` | Proved | — |
| `PressureP6Rigidity` | Self | Self |
| `PressureRigidity` | C + T + M + Z + D | — |
| `PressureRows` | Proved | Self |
| `PrimitiveRanks` | Proved | Proved |
| `PropagateRotation` | Z | Proved |
| `QuarticRigidity` | A + P + Q | Self |
| `RadialTransport` | Proved | Self |
| `RankOneCircle` | T + M | Self |
| `RankOneDisk` | Proved | Self |
| `RegularAngularAction` | Proved | Proved |
| `ResonantAzimuthal` | Proved | Proved |
| `SingularDefectBounds` | Proved | Proved |
| `TransverseKernelRigidity` | T | Self |
| `ZeroHessianCircle` | Proved | Proved |
| `ZeroHessianMoments` | Proved | Proved |
| `ZeroHessianRotation` | C | `witness` proved, `witness_quartic` proved |
| `ZeroPairingJoin` | Z | Proved |

### Named dependencies

All names omit the initial `QS.`. Where a prefix is given, append
each listed suffix to it.

| Group | Prefix | Unfinished declarations |
|---|---|---|
| C | `CoreZero.Background.` | `critical_gain`, `pressure_elimination` |
| T | `RankTransverse.V.Path.` | `bounded_decay`, `fast_test`, `lift_test`, `linear_test`, `norm_algebraic`, `tilt_algebraic`, `zero_bounds` |
| M | — | `RankMixed.formal_moving_arc` |
| Z | — | `zeroJoin_high_modes` |
| D | — | `DefiniteCircle` |
| A | `ParticularAlg.` | `fast_early`, `fast_pair`, `signed_limits` and all 17 `Fast.Branch.` lemmas in the [verdicts](#verdicts-on-the-new-admissions) above |
| P | `PressurePlace.Orbit.` | `double_test`, `fast_coeff`, `finite_mixture`, `half_residual`, `linear_coeff`, `linear_test`, `n_projection`, `spin_fine`, `spin_lift`, `spin_test`, `tilt_both`, `zero_one_sided`, `zero_slow` |
| Q | `Quartic.Ellipse.Half.` | `pu23_check`, `pv32_check`, `transferRemainder` |
