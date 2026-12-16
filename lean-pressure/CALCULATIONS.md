# Generated calculations in the pressure proof

Each entry starts at a companion and follows the proof to the finite
identities it uses. Lean checks the committed sources. Python supplies
coefficients and proof scripts. A calculation can be checked while its
application still depends on open lemmas. See the
[proof checks](README.md#proof-checks) for the dependency audit.

For 23 use the scratch replay below. For other calculations run generators
in a disposable copy of the repository. Some write directly into the source tree.

## 23. [Quartic transport](statements/QuarticRigidity.md)

[`QuarticRigidity_of`](QS/Proofs/QuarticRigidity.lean) applies 22 to the
original P5 data. It removes the degree-four addition for the calculations
and uses [19’s increments](QS/Proofs/QuarticRigidityTransport.lean) to
recover the four affected P6 equations.

**Replay.** From the repository root run
`swarm/sw run X254 lean-pressure/gen/quartic_release.py --check`.
The [driver](gen/quartic_release.py) regenerates the data, the elimination
argument and both pivot summaries in an empty scratch tree. It compares
the files byte for byte and checks the [register](STATEMENTS.md).
Use `--emit` to install the generated files and update draft rows. The
driver leaves the handwritten proof applications in place. The
[integer replay](gen/quartic_verify_half.py) checks the two half-speed
entries and the conic remainder separately from Lean.

**Constant curvature.** With $k>0$, $n\ne0$, $x=-n\sigma$ and
$T=\tau-I_2+n/k^2$, [`FixedK.rigidity`](QS/Proofs/QuarticRigidityConstant.lean)
uses the [constant-norm identity](gen/quartic_circle.py) and the bounded-$T$
calculation below.
[`polynomial_relation`](QS/Proofs/QuarticRigidityEliminate.lean) eliminates
$DT$ from the [flow equations](gen/quartic_flow.py) built from
[the $Q_2,C_{32}$ jets](gen/quartic_fixed.py). This gives an algebraic
relation for $x,T$ and allows a pole argument for $x^2+T^2$.
Alongside the [pole balances](gen/quartic_pole.py),
the [bounded-$T$ calculation](gen/quartic_bound.py) isolates $-414720nx^{10}$.
[`bsum_check` and the weight bounds](QS/Data/QuarticRigidityBoundSum.lean#L3956)
use kernel reduction. The [quadratic](QS/Data/QuarticRigidityJetQ2.lean#L59)
and [cubic](QS/Data/QuarticRigidityJetC32.lean#L258) checks start from
the defining shape. [`FixedK.bounded_rows`](QS/Proofs/QuarticRigidityBounded.lean)
uses the undivided [cubic](QS/Data/QuarticRigidityBoundQ3.lean#L564)
and [quartic](QS/Data/QuarticRigidityBoundQ4.lean#L3946) equations, including
the seventh and eighth derivatives of $T$.
For the [Jacobian correction](QS/Proofs/QuarticRigidityDeepInput.lean),
$X_u,X_v$ differentiate the degree-four shape. Only $X_l$ takes its
degree-three truncation, so it differentiates only supported jet variables.
[`FixedK.exclude_zero_T`](QS/Proofs/QuarticRigidityLine.lean) specializes that
same identity to $T=0$. All its derivatives vanish. The weight bound puts
the remaining polynomial in $x$ below degree ten, contradicting $n\ne 0$
when $x$ takes infinitely many values.

**Moving curvature.** On the [conic](QS/Proofs/QuarticRigidityChart.lean),
$A>1$, $\omega\ne0$, $K=k^2$, $z=-Dk/\omega$ and $\eta=kz$.
The [jet recurrence](gen/quartic_conic.py) and [basis change](gen/quartic_basis.py)
give [expansions](QS/Proofs/QuarticRigidityCoefficients.lean)
$K^{10}F=p(K)+\eta q(K)$. [`exclude_conic`](QS/Proofs/QuarticRigidityMoving.lean)
combines the [P5 pivots](gen/quartic_pivots.py) with the
[transport tests](QS/Proofs/QuarticRigidityTests.lean) and
[final certificates](gen/quartic_rigidity.py). Full speed ($n=\omega$)
uses $C_{52},C_{53},C_{54},Q_5$. Half speed ($n=2\omega$) needs only $C_{52}$.

**Direct terminal coefficients.** [`step_ok`](QS/Proofs/QuarticRigidityRecurrence.lean)
advances the shape with the free displacement for $n=a\omega$. In each
degree the kernel checks all required columns of the same terminal
polynomial together. [`Full.lower`](QS/Proofs/QuarticRigidityFullLower.lean)
and [`Half.lower`](QS/Proofs/QuarticRigidityHalfLower.lean) apply the
[full-speed](QS/Data/QuarticRigidityFullLowerJets.lean) and
[half-speed](QS/Data/QuarticRigidityHalfLowerJets.lean) identities through
degree four. At full speed [`checks5`](QS/Data/QuarticRigidityFullFifth.lean#L9579)
computes all four P6 columns from the original inputs.
[`Full.last`](QS/Proofs/QuarticRigidityFullLast.lean) applies `c_direct`
and `q_direct` to those columns and their basis changes.

**Half-speed coefficients.** [`y5_check`](QS/Data/QuarticRigidityHalfY5.lean#L16069)
computes the shape through the fifth Euler correction. The order and
integer scales here fix the inputs to both endpoint calculations.
[`raw_before_rep`](QS/Proofs/QuarticRigidityHalfDirect.lean)
represents the shape before the free fifth-degree term.
[`jetC52_check`](QS/Data/QuarticRigidityHalfC52.lean#L3416) checks the curl
$3((P_v)_{32}-(P_u)_{23})$ on the [generated entries](gen/quartic_last.py).
For the actual shape [`rep_row5`](QS/Proofs/QuarticRigidityLast.lean)
identifies this curl with $6C_{52}$, using
[`before5_eq`](QS/Proofs/QuarticRigidityQuintic.lean) to omit the free term.
[`pu23_rep`](QS/Proofs/QuarticRigidityHalfPU23.lean) and
[`pv32_rep`](QS/Proofs/QuarticRigidityHalfPV32.lean) apply
[`pu23_check`](QS/Data/QuarticRigidityHalfPU23.lean#L5751) and
[`pv32_check`](QS/Data/QuarticRigidityHalfPV32.lean#L5683)
to the same shape with input `fifth 2` and scale 2,764,800.

[`transferC52`](QS/Proofs/QuarticRigidityHalfBasisC52.lean) combines the
[encoding and carry checks](QS/Data/QuarticRigidityHalfC52.lean#L6794)
in [`transfer`](QS/Proofs/QuarticRigidityRecode.lean) with
[`transferRemainder`](QS/Data/QuarticRigidityHalfC52.lean#L6800).
One kernel check proves that
`face * quotC52 + 48 * recode RawHalf.pC52 − k²⁰ * jetC52`
reduces to zero, where `face` is $k^2+k^{-2}+z^2-2A$.
With these checks, [`Half.last`](QS/Proofs/QuarticRigidityHalfLast.lean)
applies `c5` to obtain the formula for $2160K^{10}C_{52}$.
The [transport argument](QS/Proofs/QuarticRigidityTop.lean) removes the
fourth harmonic. The coefficient of $K^{12}$ in $p$ then gives the
last equation in [`RawHalf.finish`](QS/Proofs/QuarticRigidityHalfSummary.lean).

The [split generator](gen/quartic_half_split.py) supplies
[`outU_compare`](QS/Data/QuarticRigidityHalfSplitOUTU.lean#L25582) and
[`outV_compare`](QS/Data/QuarticRigidityHalfSplitOUTV.lean#L20589).
These preserve the original comparison against any target by checking
[ordered replacements](QS/Proofs/QuarticRigidityHalfSplit.lean),
[support](QS/Proofs/QuarticRigidityHalfSplitGuards.lean) and
[scale recovery](QS/Proofs/QuarticRigidityHalfSplitScale.lean).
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

**Open steps.** [`Path.norm_algebraic`](QS/Proofs/TransverseInvPath.lean)
still needs the polar equations, the
[projective classification](QS/Proofs/TransverseAlgFamilies.lean),
direction tests and the construction and grading of the fast branch.
[`Path.conclusion`](QS/Proofs/TransverseInvMoving.lean) then uses
[local tests](QS/Proofs/TransverseInvTests.lean) on the algebraic curve.
For a place with finite nonzero curvature, `Path.unit_test` is proved.
In `Path`, `zero_bounds`, `bounded_decay`, `fast_test`, `linear_test`
and `lift_test` remain open.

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
