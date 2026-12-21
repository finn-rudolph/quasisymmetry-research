# Generated calculations in the pressure proof

Each entry starts at a companion and follows the proof to the finite
identities it uses. Lean checks the committed sources. Python supplies
coefficients and proof scripts. A calculation can be checked while its
application still depends on open lemmas. See the
[proof checks](README.md#proof-checks) for the dependency audit.

For 23 use the scratch replay below. For other calculations run generators
in a disposable copy of the repository. Some write directly into the source tree.

## 19π. [Fifth-row tests on a conic](statements/ConicFifthSlots.md)

The [three fixed polynomials](QS/Defs/ConicFifthValues.lean) specify the
right sides of [19π](QS/Statements/ConicFifthSlots.lean) before the lower
equations are used for elimination. They contain 388, 496 and 90 terms for
$H,L,B$, with respective integer denominators $270,540,60$. In each list,
the base-256 digit at position $i$ is the exponent of input $i$ in
`FifthValues.point`. The polynomial for $L$ uses $\omega^{-1}$.

Run `swarm/sw run X325 lean-pressure/gen/conic_fifth.py` from the repository
root. The [generator](gen/conic_fifth.py) applies
[X313's three linear functionals](../swarm/X313/projection.py) to the lower
shapes, then decodes and checks every coefficient against the
[scaled Frenet calculation](../swarm/X313/review/disk.py) with the full
fifth solve. Both allow the upper inputs.

[`ConicFifthSlots.proof`](QS/Proofs/ConicFifthSlots.lean) identifies these
polynomials with the fifth rows of 19's recursion on both lower waves
(X333, route (b); of compatibility only b₀₃ = 0 is used).
The [linear step](QS/Proofs/FifthLinear.lean) isolates the unknown fifth
homogeneous displacement. [FifthResponse](QS/Proofs/FifthResponse.lean)
solves this linear step in the signed powers of k and b = −η. Transposing
on arbitrary arrays gives three weights in
[FifthStencil](QS/Data/FifthStencil.lean). [FifthTransfer](QS/Proofs/FifthTransfer.lean)
relates them to H, L and B in the statement, including the sign of the
odd coefficient.
1. [conic_shapes.py](gen/conic_shapes.py) produces the two cumulative
   displacement tables. The checks in FifthShapeFull and FifthShapeHalf
   compare them to the shared [recurrence](QS/Lib/ConicRecurrence.lean)
   through order four, with the free coefficients. 23H's degree-four
   columns read the half-speed table too.
2. [fifth_kinematics.py](gen/fifth_kinematics.py) derives the velocity and
   disk derivatives from the input factors. The two FifthKinematics files
   reduce the physical identification to the twelve homogeneous parts of
   displacement and five scalar sources.
3. [fifth_projection.py](gen/fifth_projection.py) generates the weights,
   the common homogeneous identities (FifthEntries and FifthActual), and
   the two banks of physical factors (FifthInputs). A numerator that recurs
   with another denominator refers to its first factor (`⟨den, facN.p⟩`,
   M332), which cuts the two banks from 2.44 and 3.55 MB to 1.71 and 2.46 MB
   and their Lake times from 42 and 58 s to 36 and 46 s (M332/build). The
   FifthSlots checks take the same time (322 and 246 s).
   FifthSlots checks all
   grades and evaluates the slots reached by the weights using
   [FifthProducts](QS/Proofs/FifthProducts.lean). FifthSumH, FifthSumL and
   FifthSumB contract these slots against the weights, recovering the three
   frozen polynomials before the pressure pivots. These checks include the
   upper coefficients and transported quartic amplitudes as indeterminates.
4. [fifth_bridge.py](gen/fifth_bridge.py) generates the two FifthScalars
   and two FifthBridge files. [FifthSources](QS/Proofs/FifthSources.lean)
   extends the conic scalar sources as far as the fifth response needs.
   [FifthRecode](QS/Proofs/FifthRecode.lean) checks the change of variables
   for all seventeen lower fields, using the conic relation and b₀₃ = 0.
   The quotients are computed in Lean and the original polynomial of each
   column is checked against the sum of products that they specify.
   [FifthApply](QS/Proofs/FifthApply.lean) combines the results.

## 26C. [Third speed](statements/ThirdSpeedExclusion.md)
The [lower rows](QS/Data/ThirdSpeedLowerJets.lean) check all six P5
entries with both phases of the high cubic. The [recurrence](QS/Lib/ConicRecurrence.lean)
starts at the pressure sources and performs the degree-two, three and
four solves. In [columnCheck](QS/Lib/ConicColumns.lean) a polynomial
in K, η represents a positive integer times K¹⁰ times a row. Substitution
of K = k² and η = kz with z = −Dk/ω gives the terminal coefficient
modulo k² + k⁻² + z² − 2A and the k, ω reciprocal relations. The
[generator](gen/conic_lower.py) supplies one quotient per entry.
Replay with `swarm/sw run X328 lean-pressure/gen/conic_lower.py`.
[Coefficient extraction](QS/Lib/ConicSlots.lean) reads shift 10 as
the constant term, and `p5Rows` there turns the three column checks
into the six rows, as for 23F and 23H. The [pivots](QS/Data/ThirdSpeedPivots.lean)
give the four inputs of the terminal certificate by checked integer
linear combinations. The [application](QS/Proofs/ThirdSpeedExclusion.lean)
uses j₂ = 0 and seven pivots from P4, through B₃₀. Then Q₂[−1] and
Q₃[−1] are rawQ2/243 and rawQ/3645. With Cᵢ = C₄₂[i] and r = C₄₃[0,1],
Q₄[−1] − 4AωC₂ − 2ωr − (4/3)ωC₁ and
Q₄[0] + (20A² + 16/3)ωC₂ + 18Aωr − 4ωC₀ + 4AωC₁ (X328 review) are
rawR/7873200 and rawS/492075. These weights cancel every quartic
coefficient, so nothing is solved for at degree four, nor U, B₂₁ or B₀₃.
The [generator](gen/conic_pivots.py) first checks all sixteen pivots of
X158 C with B₀₃ free. It then repeats the seven pivots and asserts that
each weighted sum of slots reduces to its input. Replay with
`swarm/sw run M332 lean-pressure/gen/conic_pivots.py` using the
committed ThirdSpeedExclusionConvert inputs. Lake took 8.6 s for the
pivots, against 10 s with eleven (M332/build, job 33952899, one Lean
thread, the same node and cache for both).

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
The argument uses
[companion 22](QS/Proofs/ParticularConics.lean), which uses 20 and 21.

## 25. [Ordinary curvature poles](statements/ClockCurveExclusion.md)

The [local comparisons](QS/Proofs/ClockCurveExclusionLocal.lean) share
the [leading balance](QS/Lib/ClockOrdinaryPoleComparison.lean).
For `ordinary_partner`, the divergent spin case requires a joint test of
the existing [Q₂](QS/Data/RowLiftJetQ2.lean), [C](QS/Data/RowLiftJetC.lean),
[M](QS/Data/RowLiftJetM.lean) and [N](QS/Data/RowLiftJetN.lean) rows
from [the row generator](gen/rowlift_cert.py). The [kernel checks](QS/Lib/ClockOrdinaryPoleDivergentCheck.lean)
verify the fractional coefficient equations and the [elimination](QS/Lib/ClockOrdinaryPoleDivergentPlan.lean)
through orders six in M and three in N. The two polynomials in $\Delta$
of degrees 8 and 11 reduce to a nonzero constant.
[`Divergent.exclude`](QS/Lib/ClockOrdinaryPoleDivergent.lean) applies
the [vanishing argument](QS/Lib/ClockOrdinaryPoleDivergentSound.lean)
to the actual jets. Lean computes the intermediate coefficients directly.

## 13. [Transverse kernel](statements/TransverseKernelRigidity.md)

The [periodic proof](QS/Proofs/TransverseKernelRigidity.lean) uses
[invariants](QS/Proofs/RankTransverseOpen.lean) obtained from Taylor series
at each center.

The [generator](gen/transverse.py) builds all three families from
[the disk, multipliers and chart inputs](gen/transverse/README.md).

**Corrected equations.** The [gauge V recurrence](gen/transverse/gen.py)
and [triangular solves](gen/transverse/reduce.py) give
[six raw rows](QS/Proofs/TransverseInvSystem.lean).
At degree four the [tangent](QS/Data/TransverseInvRawTangent.lean),
[normal](QS/Data/TransverseInvRawNormal.lean) and
[area](QS/Data/TransverseInvRawArea.lean) coefficients feed the single
comparison [`Flow.val_R43`](QS/Data/TransverseInvRawR43.lean).
For $K=k^2$, $Kr=1$ and $G=p^2+T^2\ne0$,
[`Flow.correct`](QS/Proofs/TransverseInvCorrect.lean) uses
[the first three corrections](QS/Data/TransverseInvCorrections.lean)
and [`Flow.identity_N`](QS/Data/TransverseInvN.lean) to turn
$R_{20},R_{32},R_{30},R_{43}$ into $Q,C,M,N$.
The [four polynomials](QS/Data/TransverseInvEquations.lean) and
[conditions on a jet](QS/Proofs/TransverseInvConditions.lean) are also
inputs to [20](statements/ParticularAlgebraicity.md). The polynomials use only the jet. Only 13 imports the derivation from the raw rows.
The [differential subtraction](gen/transverse/correct.py) uses $Q$ through
its third derivative and $C,M$ through their first. The bounded case
retains $R_{40},R_{42}$.

**Pole tests.** For constant $K$, [`AtPole.equations`](QS/Proofs/TransverseInvConstant.lean)
uses [scaled jets](QS/Data/TransverseInvScaledJets.lean) and
[five substitution identities](QS/Data/TransverseInvScaledRows.lean) to
obtain the [pole equations](QS/Data/TransverseInvPole.lean).
[`Correct.constant`](QS/Proofs/TransverseInvConstant.lean) excludes a pole
of $T$ by applying [`Equations.impossible`](QS/Proofs/TransverseInvLocal.lean)
at the [origin](QS/Data/TransverseInvOrigin.lean) and the
[isotropic points](QS/Data/TransverseInvIsotropic.lean).

For moving $K$,
[`Sample.laws`](QS/Proofs/TransverseAlgSignedRows.lean) uses
[the signed leading coefficients](QS/Data/TransverseAlgSignedHeads.lean)
for each choice of square root of $-1$. At the fast point,
[`Rows.moments`](QS/Proofs/TransverseAlgTableRows.lean) extracts
[twenty Laurent coefficients](QS/Data/TransverseAlgTaylorRows.lean).
The [triangular solve](QS/Data/TransverseAlgTaylorSolve.lean) keeps the
full input table. At order seven only the angular coefficient enters
the later solves and residuals.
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
the unit case. [Ordinary weights](QS/Data/TransverseInvWeights.lean)
enter the [decay argument](QS/Proofs/TransverseInvDecay.lean).
[`Resonant.absurd`](QS/Proofs/TransverseInvTerminal.lean) uses the
[signed cancellations](QS/Data/TransverseInvSignedForms.lean) through
[their applications](QS/Proofs/TransverseInvSignedLaws.lean) and the
[initial coefficients](QS/Data/TransverseInvResonance.lean).
For the other five, [the ordinary](QS/Proofs/TransverseEndLayers.lean)
and [signed](QS/Proofs/TransverseEndSignedLayers.lean) decompositions
apply the [weight calculations](gen/transverse/ends/rows.py).
For bounded decay, [the slice generator](gen/transverse/ends/matched.py)
works backwards from the two raw rows. It retains a weight bound when
a product estimate or a change of cutoff uses it. The exact coefficient
identities still cover every retained weight.

| Local lemma | Argument | Checked calculation |
| --- | --- | --- |
| `Path.zero_bounds` | [Zero curvature](QS/Proofs/TransverseEndSlowFinal.lean) | [Slow substitution](QS/Data/TransverseEndSlowRules.lean) |
| `Path.bounded_decay` | [Bounded decay](QS/Proofs/TransverseEndBounded.lean) | [Fourth-degree slices](QS/Data/TransverseEndSliceFour.lean) |
| `Path.fast_test` | [Fast pole](QS/Proofs/TransverseEndFastLocal.lean) | [Speed defects](QS/Data/TransverseEndForceElimination.lean) |
| `Path.linear_test` | [Linear end](QS/Proofs/TransverseEndLinear.lean) | [Mixed profile](QS/Data/TransverseEndMixRemove.lean) |
| `Path.lift_test` | [Lift](QS/Proofs/TransverseEndLift.lean) | [Second-order terms](QS/Data/TransverseEndSecond.lean) |

**Projective directions.** [`Fast.Projective.curves`](QS/Proofs/TransverseAlgFamilies.lean)
classifies the directions used in [`Path.norm_algebraic`](QS/Proofs/TransverseInvPath.lean).
The [large tilt calculation](QS/Proofs/TransverseLargeTiltRowsInputs.lean)
reads $Q,DQ,C,M$ in polar coordinates. The [small conic](QS/Proofs/TransverseSmallConicRows.lean),
[vertical line](QS/Proofs/TransverseVerticalLineRows.lean) and
[isolated point](QS/Proofs/TransverseIsolatedRows.lean) tests use $C,M$
directly, including the [isolated pressure row](QS/Proofs/TransverseIsolatedPressure.lean).

The angular argument uses [weights for $C$](QS/Proofs/TransverseCenterWeight.lean),
[homogeneous parts of $M$](QS/Proofs/TransverseCenterM.lean) and
[one further weight for both](QS/Proofs/AngularHOneVBand.lean).
[`Read.corrected`](QS/Proofs/TransverseSeventhRead.lean) reads $360N$ and
checks the signed weight bounds. The [tangent rows at the fast point](QS/Proofs/TransverseGradingRows.lean)
use $C$ in the grading argument.

## 14. [Binormal kernel with mixed cubic](statements/BinormalMixedRigidity.md)

**From the disk to the rows.** Start at
[`row32_identity` and `reduced_rows`](QS/Proofs/RankMixedRows.lean).
The [disk generator](gen/rank_mixed_disk.py) supplies
[coefficients of the sources](QS/Data/RankRowsSources.lean) and
[smooth representatives of the triangular solves](QS/Data/RankMixedCubic.lean).
Lean extracts each coefficient from the recurrence and uses `Rep.deriv`
on earlier solves. The two cubic rows still have free derivatives of $f_2$.
This also gives [the three scaled rows of 15](QS/Proofs/RankMixedLowSlice.lean)
at $e=d_3=0$, with factors $w,3w,6w$ for $w=k^2$.

For $e\ne0$, [`row32_exact`](QS/Proofs/RankMixedLowThree.lean)
keeps the correction $(w/6)D^2 R_{20}$ until $R_{20}=0$ is imposed
on the arc. Together with $R_{21}=R_{32}=0$ it gives $Da=\varphi$,
even at $G=x^2+y^2=0$. The pivots $2w,3w$ prescribe
[$Df_2$](QS/Proofs/RankMixedLowThreeOne.lean) and
[$Df_3$](QS/Proofs/RankMixedFourPivot.lean) on the open set.
The latter uses [the initial curl](QS/Data/RankMixedInitial.lean).
[`row31_point`](QS/Proofs/RankMixedLowThreeOne.lean) and
[`eqR42`, `eqR43`](QS/Data/RankMixedQuartic.lean) identify the actual
rows with [polynomials on jets](QS/Data/RankMixedRowData.lean) from
[`rank_mixed_rows.py`](gen/rank_mixed_rows.py).

**Moving arcs.** [`MixedArc.formal`](QS/Proofs/MixedArcFinish.lean)
uses [curve expansions](QS/Data/MixedArcCurveRows.lean),
[orders at poles](QS/Data/MixedArcOrders.lean) and
[two simultaneous weights](QS/Data/MixedArcWeights.lean).
[One generator](gen/rank_mixed_orders.py) checks each comparison
against the complete row, using the pole hypotheses for its factors.

**High projection.** The leading poles of $x^2$ and $y^2$ cancel in $G$.
For independent $w/G,G/m^2$, the [pullback](QS/Data/MixedArcPullback.lean)
and [differentiated equation](QS/Data/MixedArcCompatibility.lean)
give the [angular equation](QS/Proofs/MixedArcFrame.lean).
The [leading equations](QS/Data/MixedArcFace.lean)
from [pseudo-division](gen/rank_mixed_face.py) leave
[three roots](QS/Proofs/MixedArcRoots.lean).
[`Point.impossible`](QS/Proofs/MixedArcHigh.lean) uses the common
[Taylor comparison](QS/Data/MixedArcAngularJets.lean) and the obstructions
at [root zero](QS/Data/MixedArcObstruction0.lean),
[one](QS/Data/MixedArcObstruction1.lean) and
[two](QS/Data/MixedArcObstruction2.lean). The
[projection generator](gen/rank_mixed_projection.py) supplies the
pullback, compatibility equation, Taylor coefficients and branch checks.
For instance, [branch zero](QS/Proofs/MixedArcBranch0.lean) uses
`row_eq`, `turn_eq`, `torque_eq` and `obstruction` at the first deviation.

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
differentiation. At the star in 20 that equation leaves the resonant
coefficient of index ten free.

The two [mixed products](QS/Proofs/AlgStarMixed.lean) come from
[integer linear combinations](QS/Data/AlgStarMixed.lean) of these rows,
with the additional pole condition in the second identity. The
[common check](QS/Lib/AlgStarMixedCheck.lean) uses the original
coefficients. The [generator](gen/alg_star_mixed.py) supplies the
multipliers and clearing factors for the two identities.
Run `swarm/sw run X275 lean-pressure/gen/alg_star_mixed.py`.

The [direct check](QS/Proofs/AlgStarDirect.lean) substitutes the six
[recursively computed series](QS/Proofs/AlgStarCompute.lean) in the field
and pressure equations through degree 22 and checks the pole condition
at degree 12. The [axis argument](QS/Proofs/AlgStarAxes.lean) uses
[integer multipliers](QS/Data/AlgStarAxes.lean) from
[the generator](gen/alg_star_axes.py). The [common tests](QS/Proofs/AlgStarTests.lean)
supply [the products in 13](QS/Proofs/TransverseCenterProducts.lean)
and [the two signed tests in 20](QS/Proofs/AlgFastBranchStarTests.lean).

At the right site, [the solver](QS/Proofs/TransverseCenterSolver.lean)
supplies six even coefficients for [the direct comparison](QS/Proofs/TransverseCenterRightDirect.lean).
In 13 the residual N vanishes. In 20 [the transport equations](QS/Proofs/AlgSecondaryTransport.lean)
leave the coefficient of N at order eight free, so the proof also checks
[three additional relations](QS/Proofs/AlgSecondaryExtra.lean).
The [isotropic check](QS/Proofs/AlgIsotropicCheck.lean) uses a separate
series through degree 18.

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

## 25. Fifth-order inputs and bounded comparisons

[Particular places](statements/ParticularPlaces.md) and
[clock curve exclusion](statements/ClockCurveExclusion.md)
share the [unrestricted C₄₂ column](QS/Proofs/ClockDiskInput.lean)
from [the C₄₂ generator](gen/clock_disk_input.py).
For 25, [Q₄](gen/clock_disk_q4.py) retains the fourth free
solve. Lean [checks four changes](QS/Lib/ClockDiskInputFiveShape.lean)
to the [common shape](gen/clock_disk_shape.py), then
[compares two curl coefficients](QS/Lib/ClockDiskInputFiveCompare.lean)
against [C₅₂ and C₅₄](gen/clock_disk_five.py).
[Omitting the fourth modes](QS/Lib/ClockDiskInputBaseFive.lean)
recovers the two sine combinations for bounded spin. The
[register](STATEMENTS.md) gives commands and hashes.

* [ClockBoundedCode](QS/Lib/ClockBoundedCode.lean)
  defines the projections and five tests for the four cases.
  [ClockBoundedCheck](QS/Lib/ClockBoundedCheck.lean)
  proves `width` and `tests` by direct kernel reduction on six existing
  disk rows. The calculation uses no generated X270 data.
* [Frame.rows](QS/Lib/ClockBoundedRows.lean) transfers
  the rows to the actual curve, including X257's
  [five_identity](QS/Proofs/ClockDiskInputFive.lean)
  via `u.base_five`. [Frame.valid](QS/Lib/ClockBoundedRules.lean)
  proves that the elimination rules hold there.
  [ClockBoundedRead](QS/Lib/ClockBoundedRead.lean)
  restores the scales. [ClockBoundedApply](QS/Lib/ClockBoundedApply.lean)
  derives the four results used by `ClockEndBalanceBounded`.

## 25. Mixed poles

Starting with the [order-six equations](QS/Lib/ClockMixedJetEight.lean),
[Steps](QS/Proofs/ClockProfileSteps.lean) checks the
[current and five pairs of increments](gen/clock_profile_steps.py)
for each profile. [Identity](QS/Proofs/ClockProfileIdentity.lean)
checks both pivots and identifies the [seven projected polynomials](gen/clock_profile_shared.py)
used by both applications. [Column replacements](gen/clock_profile.py)
certify the [three minor bounds and exceptional factors](QS/Lib/ClockProfileBounds.lean).
The [modular tests](QS/Data/ClockSylvesterTests.lean)
check [Sylvester witnesses](gen/clock_sylvester.py)
and [exclude a common zero](QS/Lib/ClockSylvesterApplication.lean),
giving both [mixed exclusions](QS/Lib/ClockMixedPoleProjection.lean).

## 25. [Half and matched harmonic filters](statements/ClockCurveExclusion.md)

The [two filters](QS/Proofs/ClockCurveExclusionFilters.lean) exclude
the conics with waves $Uz$ and $Uz^2$. [Reflection](QS/Lib/ClockHarmonicReflection.lean)
separates the two coefficient lists. The [row substitutions](QS/Lib/ClockHarmonicRows.lean)
retain both phases of each allowed pair. At matched speed the
[solved fifth row](QS/Lib/ClockHarmonicReduced.lean) uses equality of
Taylor series before and after solving the free coefficient.

The [generator](gen/clock_harmonic.py) supplies the [half](QS/Data/ClockHarmonicHalf.lean)
and [matched](QS/Data/ClockHarmonicMatched.lean) coefficients and Laurent
identities. [Lean checks](QS/Lib/ClockHarmonicCheck.lean) the projections
and derives 1 from each system in [the final argument](QS/Lib/ClockHarmonicFinish.lean).
Replay from the repository root in a disposable copy with
`swarm/sw run X245 lean-pressure/gen/clock_harmonic.py`.

## X313's ending: the final arithmetic of 23F, 23H and 26C

These calculations serve the shorter ending of X313 ([plan](../rounds/R25/X313_ending/plan.md)). The
names of their four statements are frozen: 23F `FullSpeedTest`, 23H `HalfSpeedTest`, 26C
`ThirdSpeedExclusion` and 19π `ConicFifthSlots`. Each entry starts at the theorem a proof writer
applies. M279 built and measured them (ACCEPTED, `swarm/M279/REVIEW.md` item 8, on branch `M279`).
M330 harvested them (ACCEPTED, `swarm/M330/REVIEW_1.md`) and then applied that review's items 2 and 4–6. Every polynomial is a `CPoly` in packed codes, and every identity is a
`decide +kernel` check of a sum of products, modulo A·A⁻¹ = ω·ω⁻¹ = 1 where those variables occur.

- **23F, full speed.** [`FullSpeed.regular_tests_excluded`](QS/Proofs/FullSpeedTestChain.lean): for
  A > 1, ω ≠ 0 and V = 0 or 4V = ω(1 − 2AI²), X312's regular r₃ residue F and C₄₂[0] = D and 19's
  fifth-level tests with the fourth pole restored, H and L₈₃, cannot all vanish.
  - The [pole step](gen/projected_pole.py) (`FullSpeedTestPole`) checks H = −8ω²I²J/3 and
    L₈₃ = L + q·J, so H = 0 gives J = 0 and then L = 0, in X313's order of deletions.
  - The [conversion](gen/projected_convert.py) (`FullSpeedTestConvert`, X312 eliminate.py) maps F,
    D, J and `Lreg` = 172800·L to R = A², v = ω/(AI), u = AI² ([`Step.sound`](QS/Lib/CertStep.lean)).
    F involves no V, so a single step `cF` converts it before the split on V. On each branch D, J
    and `Lreg` then take a V step (sharing their V quotients `hV{X}`) and a conversion: 13 `Step`s.
  - X313's [certificates](gen/projected_cert.py) full-0 and full-1 (`FullSpeedTestCert`, 4,787 products
    each) give a nonzero constant.
- **23H, half speed.** [`HalfSpeed.half_B_excluded`](QS/Proofs/HalfSpeedTestChain.lean): for A > 1,
  ω ≠ 0, the regular test `Breg` = 1440·B and X313's inputs Q₃[0], 3ωC₄₂[0] − 2AQ₄[−1] and
  j₂Q₄[−1]\|_{V=0} cannot all vanish. One [conversion](gen/projected_half_convert.py) `Step` per input
  (r = I/ω − A, ω²S = 2), then the certificate half (`HalfSpeedTestCert`, target
  A²(A²−1)²(36A²+25)). Its elimination, [shared with 26C](gen/projected_bivar.py), multiplies the raw
  input by a single monomial N = A^{−a}ω^{−b}(λω^{−2})^m in place of the expanded S^m.
- **26C.** [`ThirdSpeed.third_excluded`](QS/Proofs/ThirdSpeedExclusionChain.lean): for A > 1, ω ≠ 0,
  X313's `Third` inputs Q₂[−1], Q₃[−1], Q₄[−1], Q₄[0] cannot all vanish. Q₂[−1] = 0 is
  ω²(9Ar² + A − 18r) = 27/4 with r = I/ω − A/3. One [conversion](gen/projected_third_convert.py)
  `Step` per input (the same elimination as 23H), then the certificate third
  (`ThirdSpeedExclusionCert`, target A⁷(A²−1)²).
- **Retired.** X313's regular evaluators of `Lreg` and `Breg` (`ConicFifthSlotsFull`, `Half`,
  `Proofs/ConicFifthSlotsEval` and `gen/projected_eval.py`, last at 4f6e39f) were removed by M332:
  no proof used them, since 19π gives H, L and B directly.
- **Not in these files.** That 19's frozen recursion on the conic with its lower wave gives these
  inputs: the lower jets and pivots of 23F, 23H and 26C, and 19π.

**Replay.** From the repository root, in this order (each generator replays X312 and X313 in Python and
asserts equality with their outputs; the register gives the sha256 of each output):
`swarm/sw run M330 -u swarm/X313/certificates.py --json > scratch/M330/certificates.json`
(sha256 `736e4158…d5f9d`, asserted by the generators), then `gen/projected_cert.py`,
`projected_convert.py`, `projected_half_convert.py` and `projected_third_convert.py` with that JSON as
argument, then `projected_pole.py`. They share
[`projected_common.py`](gen/projected_common.py) (Laurent polynomials, codes, Lean literals, X313's
`lower` and `project`), and the 23H and 26C conversions share [`projected_bivar.py`](gen/projected_bivar.py).
The generators write into `QS/Data/` directly, so replay in a disposable copy and compare
(`swarm/M332/replay.sh` does this for every generator of 19π, 23F, 23H and 26C and checks the register).

**Cost** (workstation, cached Lake build of one module at a time, M330, `swarm/M330/build_times.txt`):
the 23F chain 15.3 s (certificate 5.8 s, conversion 4.0 s, pole 1.2 s, proofs 4.3 s), the 23H chain
10.1 s, the 26C chain 7.1 s, each module below 1.8 GB, plus 4.7 s for the two Lib modules. Two later
changes cut these costs. `prodO` puts the shorter operand outer, and the generated files set
`linter.all false` (the linters check nothing in generated tables). Measured in CPU time by alternating
builds (`swarm/M330/ab_runs.txt`), they make the conversions about 10–20 % cheaper. The review's items then cut the integer literals of the conversions from
2,081 to 713 (23H), 996 to 396 (26C) and 2,740 to 2,647 (23F). Measured in CPU time with `lake lean`
against the same imports, the conversions took 2.5 s instead of 5.4 s (23H, peak 1.30 GB instead of
1.53 GB), 1.8 s instead of 2.8 s (26C) and 4.3 s instead of 5.3 s (23F). The layout lemmas moved to
[`CertLayout`](QS/Lib/CertLayout.lean), which does not import `CertProducts`.

## Examples for the companion statements

**20 and 26, witnesses.** The [generator](gen/cubic_example.py) supplies only [profiles and a
polynomial](QS/Data/CubicExample.lean) in $n^4$ for the half-speed conic
with $n=2w$. To compare these inputs byte for byte run
`swarm/sw run X299 lean-pressure/gen/cubic_example.py`.
[The root bounds](QS/Proofs/CubicExampleRoot.lean) give positive frequency,
pressure slope and cubic amplitude, with $A>1$.
[The grouped recurrence](QS/Proofs/QuarticExampleLower.lean) gives the
[six formulas](QS/Proofs/CubicExampleLower.lean) before P5 is imposed.
[Direct substitution](QS/Proofs/CubicExampleRows.lean) leaves $K,\eta$
free and includes [19’s cubic increments](QS/Proofs/CubicExampleTransport.lean).
In [the application](QS/Proofs/CubicExampleMoving.lean), `assignment` and `identify`
connect those coefficients to the six equations proved in `target`.
[The moving example](QS/Proofs/CubicExample.lean) has nonconstant
particular residual $a_{31}/5$. [Changing the four late pairs](QS/Proofs/CubicExampleModes.lean)
preserves P4. The other witnesses reuse the full-speed conic and helix of 23.

**21(a) and 22(b).** The [half-speed conic](QS/Proofs/HalfSpeedExample.lean)
uses the three integer polynomials in the
[half-speed tests](QS/Data/QuarticRigidityHalfTests.lean).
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

## The quartic input shared by the pole tests

For `F = beforeFree d 4 (shape d 3)`, `PressureQuartic.five_C43` expresses
the last pivot using two coefficients before the free correction.
The checked identity is `72 ([u v³] Pv(F) − 4 [v⁴] Pu(F)) = 360 C₄₃`.
Follow `PressureInput.c43_input` to
[the coefficient checks](QS/Lib/PressureQuarticKeyChecks.lean).
The [quartic tables](gen/pressure_quartic_tables.py) group the longitudinal
correction, Jacobian correction, vector components and dot products.
The [key products](gen/pressure_quartic_keys.py) give the needed entries
of the vector, longitudinal correction and Jacobian minors.
[Projected row differences](gen/place_projection.py) feed
`PressurePlace.Quartic.c43_identity`.

## 23F. [Full speed with a quadratic wave](statements/FullSpeedTest.md)

Run `swarm/sw run X329 lean-pressure/gen/full_speed.py` from the repository root.
The [lower jets](QS/Data/FullSpeedLowerJets.lean) check all six P5 columns
with both phases of the quadratic wave. Each degree shares one kernel
reduction of the [recurrence](QS/Lib/ConicRecurrence.lean). The
[generator](gen/conic_lower.py) supplies the reduced row in $K,η$ and
the quotient by the conic equation. The rows retain the factor $K^{10}$
and clear an integer denominator, so slot $(e,b)$ tests $K^{e-10}η^b$.

Run `swarm/sw run X329 lean-pressure/gen/full_speed_pivots.py` after the jets,
[19π's values](QS/Defs/ConicFifthValues.lean) and the [conversion](QS/Data/FullSpeedTestConvert.lean)
and [pole tests](QS/Data/FullSpeedTestPole.lean) of the final arithmetic.
The [pivot checks](QS/Data/FullSpeedPivots.lean) express fourteen solves
and five consequences as integer combinations. The [generator](gen/full_speed_pivots.py)
uses only earlier equations, the reciprocal relations, $B_{03}=0$, the
specified row slots and, for the second wave branch, $j_2=0$.
The ten early solves include $U=0$. Four later solves suffice because
the terms involving $B_{13}$ or $B_{31}$ vanish once $U=B_{11}=0$.

The [application](QS/Proofs/FullSpeedTest.lean) uses $6F=(2Q_4[-1]-A Q_4[-2])/ω^2$.
Modulo $F$, the remaining inputs `rawD`, `Hreg`, `L83` are $30C_{42}[0]$,
$9H$, $360L$. The kernel [changes the indices](QS/Lib/ConicFifth.lean)
of the original numerators, so these checks refer directly to the
polynomials of 19π. The [arithmetic exclusion](QS/Proofs/FullSpeedTestChain.lean)
uses $H=0$ to eliminate the fourth pole before passing to the regular $L$.

On the cluster, with cached imports and one Lean thread, Lake reported
300 s for `FullSpeedLowerJets` and 14 s for `FullSpeedPivots`. The peak
resident sizes of the two build commands were 22.5 GiB and 1.63 GiB.
Separate profiler runs spent 295 s and 5.85 s in type checking.
See [X329's measurements](../swarm/X329/result.md) for the revisions,
commands and total times.
## 23H. [Half-speed test](statements/HalfSpeedTest.md)
The [lower jets](QS/Data/HalfSpeedLowerJets.lean) check all six P5
rows with both phases of the (3,1) wave. The [conic recurrence](QS/Lib/ConicRecurrence.lean)
starts at the pressure sources. The degree-four columns read X333's
checked shape `HalfShape.displacement` ([FifthShapeHalf](QS/Data/FifthShapeHalf.lean),
which 19π needs anyway). `p5Rows` takes it through
`repT_eqv (env h).guards (four_ok h) HalfShape.check` instead of
recomputing the degree-four advance. 26C and 23F pass `four_ok h`.
For each column [columnCheck](QS/Lib/ConicColumns.lean)
checks a positive integer multiple of K¹⁰ times the row in K = k² and
η = kz, z = −Dk/ω. The [generator](gen/conic_lower.py) supplies the
quotient by k² + k⁻² + z² − 2A. Generate with
`swarm/sw run M332 lean-pressure/gen/half_speed_test.py`.
The [pivots](QS/Data/HalfSpeedPivots.lean) give the four inputs of
[half_B_excluded](QS/Proofs/HalfSpeedTestChain.lean) by integer linear
combinations of [slots](QS/Lib/ConicSlots.lean) and earlier equations.
Seven pivots through B₃₀ suffice (X330 review). Write q = Q₄[−1],
c = C₄₂[0], r = C₄₃[0,1], s = C₄₂[1], t = Q₄[1], u = Q₄[0] and N = 60B
for the numerator of 19π. The inputs are Q₃[0] − 4ωC₃₂[0] (I₄ cancels),
10(3ωc − 2Aq) − 30Aωr + 40Aωs − 5u, 5j₂(q − 6ωr − 4ωs) + 8ω(j₂V)
and 24N + 480ω(t + 3ωr + 2ωs). The weights on r, s, t, u eliminate
B₀₄, B₂₂, B₄₀ and pp₂, which 23F solves from the same four slots
(`LATE` in [conic_pivots.py](gen/conic_pivots.py)).
The [application](QS/Proofs/HalfSpeedTest.lean) uses compatibility
for j₂V = 0 and [ConicFifth](QS/Lib/ConicFifth.lean) for the variable
order and uniqueness. Neither phase is solved for. Replay the
[generator](gen/half_speed_pivots.py) with
`swarm/sw run M332 lean-pressure/gen/half_speed_pivots.py` using the
committed ConicFifthValues and HalfSpeedTestConvert.

On the cluster (M332/build, job 33952899, one Lean thread, the same node
and cache for both), Lake took 246 s for the lower jets with the shared
shape, against 798 s with the degree-four recurrence; the build peaks were
21.5 and 82.2 GB. The shape itself (707 s, 73 GB in X333/shape) is built
for 19π anyway. The pivots took 10 s, against 12 s with twelve.
