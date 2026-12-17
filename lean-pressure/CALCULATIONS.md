# Generated calculations in the pressure proof

Each entry starts at a companion and follows the proof to the finite
identities it uses. Lean checks the committed sources. Python supplies
coefficients and proof scripts. A calculation can be checked while its
application still depends on open lemmas. See the
[proof checks](README.md#proof-checks) for the dependency audit.

For reproduction, run generators only in a disposable copy of the full
repository and compare the output with the committed files. Some write
directly into the source tree. In endpoint mode the
[half-speed generator](gen/quartic_last.py) can write `sorry` in place of proofs.

## 23. [Quartic transport](statements/QuarticRigidity.md)

**Witnesses.** [The helix](QS/Proofs/QuarticExampleHelix.lean) checks four
whole terminal polynomials over rational scalars. For the moving example
the [generator](gen/quartic_example.py) supplies only [profiles and a
polynomial](QS/Data/QuarticExample.lean) in $t=-n$. To compare these inputs
byte for byte run `swarm/sw run X264 lean-pressure/gen/quartic_example.py`.
[The root bounds](QS/Proofs/QuarticExampleRoot.lean) give $A>1$ and nonzero
shear. [Direct substitution](QS/Proofs/QuarticExampleRows.lean) leaves
$K,\eta$ free in all six [P5 formulas](QS/Proofs/QuarticExampleLower.lean).
[`fullSpeed`](QS/Proofs/QuarticExampleMoving.lean) cancels $2160K^{10}$.
The [two unit oscillators](QS/Proofs/QuarticExampleModes.lean) preserve P5.

[`QuarticRigidity_of`](QS/Proofs/QuarticRigidity.lean) applies 22 to the
original P5 data. It removes the degree-four addition for the calculations
and uses [19’s increments](QS/Proofs/QuarticRigidityTransport.lean) to
recover the four affected P6 equations.

**Constant curvature.** With $k>0$, $n\ne0$, $x=-n\sigma$ and
$T=\tau-I_2+n/k^2$, [`FixedK.rigidity`](QS/Proofs/QuarticRigidityConstant.lean)
uses the [zero-$T$](gen/quartic_zero.py) and
[constant-norm](gen/quartic_circle.py) identities.
[`polynomial_relation`](QS/Proofs/QuarticRigidityEliminate.lean) eliminates
$DT$ from the [flow equations](gen/quartic_flow.py) built from
[the $Q_2,C_{32}$ jets](gen/quartic_fixed.py). This gives an algebraic
relation for $x,T$ and allows a pole argument for $x^2+T^2$.
Alongside the [pole balances](gen/quartic_pole.py),
the [bounded-$T$ calculation](gen/quartic_bound.py) isolates $-414720nx^{10}$.
[`bsum_check` and the weight bounds](QS/Proofs/QuarticRigidityBoundSum.lean#L3949)
use kernel reduction. [`FixedK.bounded_rows`](QS/Proofs/QuarticRigidityBounded.lean)
applies them to the undivided cubic and quartic equations, including
[the seventh and eighth derivatives of $T$](QS/Proofs/QuarticRigidityDeepInput.lean).

**Moving curvature.** On the [conic](QS/Proofs/QuarticRigidityChart.lean),
$A>1$, $\omega\ne0$, $K=k^2$, $z=-Dk/\omega$ and $\eta=kz$.
The [jet recurrence](gen/quartic_conic.py) and [basis change](gen/quartic_basis.py)
give [expansions](QS/Proofs/QuarticRigidityCoefficients.lean)
$K^{10}F=p(K)+\eta q(K)$. [`exclude_conic`](QS/Proofs/QuarticRigidityMoving.lean)
combines the [P5 pivots](gen/quartic_pivots.py) with the
[transport tests](QS/Proofs/QuarticRigidityTests.lean) and
[final certificates](gen/quartic_rigidity.py). Full speed ($n=\omega$)
uses $C_{52},C_{53},C_{54},Q_5$. Half speed ($n=2\omega$) needs only $C_{52}$.

**Half-speed coefficients.** [`raw_before_rep`](QS/Proofs/QuarticRigidityHalfDirect.lean)
represents the shape before the free fifth-degree term.
[`jetC52_check`](QS/Proofs/QuarticRigidityHalfJetC52.lean#L3416) checks the curl
$3((P_v)_{32}-(P_u)_{23})$ on the [generated entries](gen/quartic_last.py).
For the actual shape [`rep_row5`](QS/Proofs/QuarticRigidityLast.lean)
identifies this curl with $6C_{52}$, using
[`before5_eq`](QS/Proofs/QuarticRigidityQuintic.lean) to omit the free term.
The two entries match the actual shape by
[`pu23_check`](QS/Proofs/QuarticRigidityHalfPU23.lean#L5752) and
[`pv32_check`](QS/Proofs/QuarticRigidityHalfPV32.lean#L5684).

The [encoding and carry checks](QS/Proofs/QuarticRigidityHalfQuotC52.lean#L3394)
in [`transfer`](QS/Proofs/QuarticRigidityRecode.lean) hold.
[`transferRemainder`](QS/Proofs/QuarticRigidityHalfBasisC52.lean)
proves that
`face * quotC52 + 48 * recode RawHalf.pC52 − k²⁰ * jetC52`
reduces to zero, where `face` is $k^2+k^{-2}+z^2-2A$.
With these checks, [`Half.last`](QS/Proofs/QuarticRigidityHalfLast.lean)
applies `c5` to obtain the formula for $2160K^{10}C_{52}$.
The [transport argument](QS/Proofs/QuarticRigidityTop.lean) removes the
fourth harmonic. The coefficient of $K^{12}$ in $p$ then gives the
last equation in [`RawHalf.finish`](QS/Proofs/QuarticRigidityHalfSummary.lean).

The [split generator](gen/quartic_half_split.py) produces the checks used by
the two entries and the transfer. Reproduce its 69 files in scratch with
[the pinned replay](../swarm/X225/replay_split.sh). The three proof
applications are separate. See [the review](../swarm/X225/REVIEW.md)
for how Lean verifies the reassembly and scaling. The
[Python replay](gen/quartic_verify_half.py) checks arithmetic only.
The only remaining obligations in 23 come through
[companion 22](QS/Proofs/ParticularConics.lean), which uses 20 and 21.

## 13. [Transverse kernel](statements/TransverseKernelRigidity.md)

The [periodic proof](QS/Proofs/TransverseKernelRigidity.lean) uses
[invariants](QS/Proofs/RankTransverseOpen.lean) obtained from Taylor series
at each center.

**Corrected equations.** The [gauge V recurrence](../swarm/X204/gen.py)
and [triangular solves](../swarm/X204/reduce.py) give
[six raw rows](QS/Proofs/TransverseInvSystem.lean).
For $K=k^2$, $Kr=1$ and $G=p^2+T^2\ne0$,
[`Flow.correct`](QS/Proofs/TransverseInvCorrect.lean) uses
[polynomial identities](../swarm/X204/correct.py) to turn
$R_{20},R_{32},R_{30},R_{43}$ into $Q,C,M,N$.
[`Flow.identity_N`](QS/Proofs/TransverseInvN.lean#L960) checks the
[subtraction](../swarm/X204/nrow.py) involving derivatives of the first
three equations using `ring` and `linear_combination`.
The bounded case retains $R_{40},R_{42}$.

**Pole tests.** For constant $K$, [`Correct.constant`](QS/Proofs/TransverseInvConstant.lean)
excludes a pole of $T$ using [scaled jets](../swarm/X204/fixed.py)
and [leading forms](../swarm/X204/face.py). For moving $K$,
[`Sample.laws`](QS/Proofs/TransverseAlgSignedRows.lean#L3462) checks the
[signed leading forms](../swarm/X226/face.py) for each choice of square root of $-1$.
At the fast point, [`Rows.moments`](QS/Proofs/TransverseAlgTableRows.lean#L2355)
extracts [Laurent coefficients](../swarm/X226/table.py).
[`Fast.pair` and `Fast.exclude`](QS/Proofs/TransverseAlgBranch.lean)
combine the [higher equations](../swarm/X226/generate_high.py) and
[elimination](../swarm/X226/late.py) to exclude a graded branch with
the required angular coordinate.

**Polar equations and local tests.** [The polar equations](QS/Proofs/TransverseInvPath.lean#L56)
and [six local tests](QS/Proofs/TransverseInvTests.lean) are proved. The
five additional endpoint arguments treat [zero curvature](QS/Proofs/TransverseEndSlowFinal.lean),
[bounded decay](QS/Proofs/TransverseEndBounded.lean), the [fast](QS/Proofs/TransverseEndFastLocal.lean)
and [linear](QS/Proofs/TransverseEndLinear.lean) cases, and the
[lift](QS/Proofs/TransverseEndLift.lean). See the
[generator map](../swarm/X227/result.md#pointers-for-a-later-data-move).

The audit at `11c9f0d` leaves five obligations for
[`Path.norm_algebraic`](QS/Proofs/TransverseInvPath.lean) and its use in 13.
These are [`Projective.curves`](QS/Proofs/TransverseAlgFamilies.lean),
`Path.no_other`, `Path.iso_limit`, `Path.fast_center` and `Path.fast_grading`.

## 14. [Binormal kernel with mixed cubic](statements/BinormalMixedRigidity.md)

**Reduced rows.** In gauge L with $e\ne0$ and $w=k^2>0$,
[`row32_identity` and `reduced_rows`](QS/Proofs/RankMixedRows.lean)
connect the disk recurrence to [polynomials on jets](QS/Data/RankMixedRowData.lean)
from [`rank_mixed_rows.py`](gen/rank_mixed_rows.py).
[`row32_exact`](QS/Proofs/RankMixedLowThree.lean) uses a
[polynomial cofactor](../swarm/M245/scripts/gen_ring3.py) of $w w^{-1}-1$
in the [generated proof](../swarm/M245/scripts/gen_final3.py). It gives $Da=\varphi$
when $R_{20}=R_{21}=R_{32}=0$ on the open arc.
Solving $R_{20}=R_{30}=0$ with [pivots](QS/Proofs/RankMixedFourPivot.lean)
$2w,3w$ throughout the arc permits differentiation of the formulas for
$Df_2,Df_3$.
The [cubic](../swarm/M245/scripts/gen_ring31.py) and
[fourth-degree](../swarm/X190/emit.py) generators produce the comparisons
[`row31_point`](QS/Proofs/RankMixedLowThreeOne.lean),
[`eqR42`](QS/Proofs/RankMixedFourRow42.lean) and
[`eqR43`](QS/Proofs/RankMixedFourRow43.lean).

**Moving arcs.** [`MixedArc.formal`](QS/Proofs/MixedArcFinish.lean) uses
[pole comparisons](../swarm/X201/rows.py) and [weight bounds](../swarm/X201/weights.py).
In the high projection case, the poles of $x^2$ and $y^2$ cancel at
leading order in $G=x^2+y^2$. With $w/G$ and $G/m^2$ independent,
the [leading equation](../swarm/X201/face.py) leaves three branches.
[`Point.impossible`](QS/Proofs/MixedArcHigh.lean)
excludes each by [generated Taylor comparisons](../swarm/X201/branches.py).
For example, [branch zero](QS/Proofs/MixedArcBranch0.lean) uses
[`nonzero_det` and `obstruction`](QS/Proofs/MixedArcBranch0Matrix.lean).
These calculations have no open steps in the
[proof of 14](QS/Proofs/BinormalMixedRigidity.lean).

## 13 and 20. The signed pressure equation

[Transverse rank one](statements/TransverseKernelRigidity.md) and
[algebraicity at a pole](statements/ParticularAlgebraicity.md) share
the [six differential equations](QS/Proofs/AlgStarSection.lean).
The [input file](QS/Data/AlgStarInputs.lean) contains the two pressure
polynomials, the coefficient equations and the additional pole condition.
Regenerate it with `swarm/sw run X271 lean-pressure/gen/alg_star.py`.

[Signed jets](QS/Proofs/AlgStarNJets.lean) and
[the two weight-seven sums](QS/Proofs/AlgStarNBand.lean) give
[one direct polynomial check](QS/Proofs/AlgStarNIdentity.lean).
The [normalization proof](QS/Proofs/AlgStarN.lean) identifies the
source with $3/4$ of the common residual. The relation holds before
differentiation. In 20 the differentiated equation leaves the resonant
coefficient of index ten free.

The two [mixed products](QS/Proofs/AlgStarMixed.lean) come from
[integer linear combinations](QS/Data/AlgStarMixed.lean) of these rows,
with the additional pole condition in the second identity. The
[common check](QS/Lib/AlgStarMixedCheck.lean) uses the original
coefficients. The [generator](gen/alg_star_mixed.py) supplies the
multipliers and clearing factors for the two identities.
Run `swarm/sw run X275 lean-pressure/gen/alg_star_mixed.py`.

## 13 and 20. Large tilt at the origin

[The Euler arc classification](QS/Proofs/LargeTiltSeries.lean) uses
[the undivided flow and pressure checks](QS/Lib/LargeTiltSeriesFinite.lean)
through index 22 in half-units. [The generator](gen/large_tilt_series.py)
supplies the pressure coefficients and integer multipliers for
[nine identities](QS/Data/LargeTiltSeries.lean). For example, when
the index-seven coefficient of b and the index-ten coefficient of w
vanish, the index-two coefficients A and B of u and v satisfy
$(A^2+B^2)^8=0$. [The branch argument](QS/Lib/LargeTiltSeriesClassify.lean)
determines the free coefficients of H1 or H2, and
[uniqueness](QS/Lib/LargeTiltSeriesUnique.lean) fixes the whole arc.
Run `swarm/sw run X305 lean-pressure/gen/large_tilt_series.py`.

## 21. [Poles of an algebraic solution](statements/ParticularPlaces.md)

The [pole classification](QS/Proofs/ParticularPlacePole.lean) uses
eight Bézout identities. Each `PlaceMixture` file in `QS/Data` gives
the coefficients for one exclusion. The [register](STATEMENTS.md)
lists the generation commands and hashes.

- The spin test uses the [two full-speed cases and the slow case](gen/place_mixture_end.py)
  in `PlaceMixtureEnd0`, `End1` and `End2`. The [determinant checks](QS/Proofs/PlaceMixtureJCheck.lean)
  and [Bézout identities](QS/Lib/PlaceMixtureBezout.lean) enter the
  [last spin comparison](QS/Proofs/PlaceMixtureJEnd.lean).
- For a half-speed pole, the [partner equations](gen/place_mixture_half.py)
  give `PlaceMixtureHalfFast`, `HalfLeft` and `HalfRight`. The
  [three checks](QS/Proofs/PlaceMixtureHalfCheck.lean) feed the
  [residual test](QS/Proofs/PlaceMixturePEnd.lean).
- For the two linear partners, the [higher equations](gen/place_mixture_linear.py)
  give `PlaceMixtureLinearLeft` and `LinearRight`. Their [two checks](QS/Proofs/PlaceMixtureLineCheck.lean)
  enter the [mixture argument](QS/Proofs/PlaceMixtureKEnd.lean).
  Both partner calculations use [the same identity checker](QS/Lib/PlaceMixtureHalfUnit.lean).

## Examples for the companion statements

**21(a) and 22(b).** The [half-speed conic](QS/Proofs/HalfSpeedExample.lean)
uses the three integer polynomials in the
[half-speed tests](QS/Proofs/QuarticRigidityHalfTests.lean).
A [contraction on a rational box](QS/Proofs/HalfSpeedExampleRoot.lean)
proves that they have a common real zero. The
[Newton estimate](QS/Lib/HalfSpeedExampleNewton.lean) bounds the
nonlinear terms by coefficient sums. [Direct substitution](QS/Proofs/HalfSpeedExampleRows.lean)
checks all six P5 equations. The [four places](QS/Proofs/HalfSpeedExamplePlaces.lean)
belong to the same field of Taylor germs.

**25, 28(b) and 29(b).** The [quadratic example](QS/Proofs/ClockQuadraticExample.lean)
uses a positive root between $689/1000$ and $690/1000$.
The [generator](gen/clock_quadratic_example.py) supplies only
[the defining polynomial and profiles](QS/Data/ClockQuadraticExample.lean).
The [recurrence](QS/Lib/ClockQuadraticExample.lean) reconstructs the
displacements through degree four, retaining the free column at each step.
[One kernel calculation](QS/Proofs/ClockQuadraticExampleChecks.lean) checks
the terminal columns. The [soundness proof](QS/Proofs/ClockQuadraticExampleSound.lean)
justifies reduction by the conic equation, and the
[input proof](QS/Proofs/ClockQuadraticExampleInputs.lean) identifies
the resulting equations with P5.
