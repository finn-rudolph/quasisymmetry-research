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

The [generator](gen/transverse.py) builds all three families from
[the disk, multipliers and chart inputs](gen/transverse/README.md).

**Corrected equations.** The [gauge V recurrence](gen/transverse/gen.py)
and [triangular solves](gen/transverse/reduce.py) give
[six raw rows](QS/Proofs/TransverseInvSystem.lean).
For $K=k^2$, $Kr=1$ and $G=p^2+T^2\ne0$,
[`Flow.correct`](QS/Proofs/TransverseInvCorrect.lean) uses
[the first three corrections](QS/Data/TransverseInvCorrections.lean)
and [`Flow.identity_N`](QS/Data/TransverseInvN.lean) to turn
$R_{20},R_{32},R_{30},R_{43}$ into $Q,C,M,N$.
The [differential subtraction](gen/transverse/correct.py) uses $Q$ through
its third derivative and $C,M$ through their first. The bounded case
retains $R_{40},R_{42}$.

**Pole tests.** For constant $K$, [`Correct.constant`](QS/Proofs/TransverseInvConstant.lean)
excludes a pole of $T$ using [scaled jets](QS/Data/TransverseInvScaledJets.lean)
and [leading forms](QS/Data/TransverseInvPole.lean). For moving $K$,
[`Sample.laws`](QS/Proofs/TransverseAlgSignedRows.lean) uses
[the signed leading coefficients](QS/Data/TransverseAlgSignedHeads.lean)
for each choice of square root of $-1$. At the fast point,
[`Rows.moments`](QS/Proofs/TransverseAlgTableRows.lean) extracts
[twenty Laurent coefficients](QS/Data/TransverseAlgTaylorRows.lean).
[`Fast.pair` and `Fast.exclude`](QS/Proofs/TransverseAlgBranch.lean)
combine the [higher equations](gen/transverse/curve/fast_higher.py) and
[elimination](QS/Data/TransverseAlgEliminate.lean) to exclude a graded
branch with the required angular coordinate.

**Polar equations and local tests.** [The orbit field](QS/Proofs/TransverseInvOrbit.lean)
uses [the highest derivatives of $Q,C$](QS/Data/TransverseInvPolar.lean).
[`Path.polar_rows`](QS/Proofs/TransverseInvPath.lean) gets the
[chart polynomials](QS/Data/TransverseAlgQuartic.lean) from
[`angularLow`](QS/Proofs/TransversePolarC.lean) and
[`quarticLow`](QS/Proofs/TransversePolarM.lean).
The [six local tests](QS/Proofs/TransverseInvTests.lean) start with
the [unit case](QS/Data/TransverseInvResonance.lean).
For the other five, [the ordinary](QS/Proofs/TransverseEndLayers.lean)
and [signed](QS/Proofs/TransverseEndSignedLayers.lean) decompositions
apply the [weight calculations](gen/transverse/ends/rows.py).

| Local lemma | Argument | Checked calculation |
| --- | --- | --- |
| `Path.zero_bounds` | [Zero curvature](QS/Proofs/TransverseEndSlowFinal.lean) | [Slow substitution](QS/Data/TransverseEndSlowRules.lean) |
| `Path.bounded_decay` | [Bounded decay](QS/Proofs/TransverseEndBounded.lean) | [Fourth-degree slices](QS/Data/TransverseEndSliceFour.lean) |
| `Path.fast_test` | [Fast pole](QS/Proofs/TransverseEndFastLocal.lean) | [Speed defects](QS/Data/TransverseEndForceElimination.lean) |
| `Path.linear_test` | [Linear end](QS/Proofs/TransverseEndLinear.lean) | [Mixed profile](QS/Data/TransverseEndMixRemove.lean) |
| `Path.lift_test` | [Lift](QS/Proofs/TransverseEndLift.lean) | [Second-order terms](QS/Data/TransverseEndSecond.lean) |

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
