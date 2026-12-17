# X293 proof review · Large tilt in 20 and 13

**ACCEPTED as conditional reductions** at `e4e1ba6069d394c3b772efdf4d9a3a4507a0fc0a`.
All five new named inputs are legitimate smaller obligations. Both applications
are valid given their inputs. I found no circular use of dimension or closure,
no additional mathematical gap and no change or proposed change to a frozen file.
Both application roots still depend on `sorryAx`.

## Five open inputs

Each root uses the [three shared lemmas](../../lean-pressure/QS/Proofs/AlgLargeTiltInputs.lean)
and exactly one chart lemma. I compared their statements with the [handoff](interfaces.md),
[X153 H](../X153/horizon.md), [X153 L](../X153/lifts.md), [X157](../X157/algebraic.md)
and [X158 §2](../X158/algebraicity.md#2-principal-directions-and-the-algebraic-norm-case).

| Input | Verdict and remaining work |
|---|---|
| `Inputs.signed` · X292 | The inherited [rigidity problem](../../lean-pressure/QS/Proofs/AlgIsotropicArc.lean#L107) asks for the fourth coefficient of Y and sixth of t to vanish for signed Euler solutions at x = −2 over any characteristic-zero field. It assumes the field and pressure equations. X292's `Check.rigid Check.direct` has the right type at `298b5e3`. Both signed prime exclusions already take this premise explicitly. |
| `Inputs.origin` · X305 | [Classification](../../lean-pressure/QS/Lib/AlgLargeTiltFrame.lean) asks only for H1 or H2 on a single ordinary series through zero over any field extension of ℂ. [Site.eqs and Site.at_origin](../../lean-pressure/QS/Proofs/AlgLargeTiltArc.lean) supply the product constraint and the factors 8 and 32 in the Euler laws. H2 allows the constant solution and d = 0. X305 must connect the finite tests and recurrence to the full classification. |
| `Inputs.endpoint` · X306 | [EdgeClassification](../../lean-pressure/QS/Lib/AlgLargeTiltEdge.lean) concerns d ≠ 0 with initial values dy = −12, a = −1, b = s = −j and u = v = w = 0. It allows B = 0. The proposed angular form gives −384B² − 12w in the pressure row, consistent with w = −32B². [Site.angular](../../lean-pressure/QS/Proofs/AlgLargeTiltAngular.lean#L115) supplies every initial value and uses movement proved separately. The full classification for both signs and all profiles remains open. |
| [`LargeTilt.prepared`](../../lean-pressure/QS/Proofs/AlgLargeTiltTest.lean#L15) · X304, 20 | Requires only `Chart` and X ≠ 0. The raw chart uses K = k², the polar rates and Dβ/X². The regular chart supplies kG ≠ 0. X304 owes the actual scaled equations and correction terms. |
| [`PureX.prepared`](../../lean-pressure/QS/Proofs/TransverseLargeTiltEnd.lean#L17) · X304, 13 | Requires only `Path` and X ≠ 0. The raw chart uses K directly, DG/(2G) and β = (p DT − T Dp)/G. The unit and spin hypotheses supply KG ≠ 0. The missing KX correction in 13 is compatible with g = 0. |

Both [Prepared](../../lean-pressure/QS/Lib/AlgLargeTiltZero.lean) obligations require
a derivation and w **in the eight-generator ring**. The linear coefficient −12
of w permits recovery from the full pressure row without inverting the pole
profile. The pole law allows w = 0. At d = 0 the same witnesses must satisfy
`ZeroLaws`, including the factors in `offSlots` and the higher-order remainder.
The three correction constants are unrestricted. A proof of `Ready` alone
would leave this precision open. The shared Frame, Chart and Zero sources
match X304 at `a45adc9`, and Frame matches X305 at `acffd05`.

## Applications and dependency order

* **20.** [The existing target](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean#L52)
  keeps its statement and discharges the tilt case of [principal](../../lean-pressure/QS/Proofs/AlgFastBranchPrincipal.lean#L49).
  [The conditional application](../../lean-pressure/QS/Proofs/AlgLargeTiltParticular.lean)
  gets the five small ratios and reciprocal X from the face, small k²/G
  from the place, and transcendental k⁻² from moving curvature. It never
  needs `Principal.surface`. The inherited `Angle.axis`, `Isotropic.tilt`,
  `Vertical.axis` and `Vertical.beta` remain open separately in the pole tests.
* **13.** [PureX.which and conditional](../../lean-pressure/QS/Proofs/TransverseLargeTilt.lean#L96)
  consume precisely the third [exceptional alternative](../../lean-pressure/QS/Proofs/TransverseAlgProjective.lean#L58)
  together with the common small u. Each other possible pivot would make
  W/W small. Genericity makes the order trivial on ℂ(K) for either choice of J,
  and `changeK` gives transcendence of K. [Path.closed](../../lean-pressure/QS/Proofs/TransverseInvPathBase.lean)
  is differential stability, available from [Flow.orbit](../../lean-pressure/QS/Proofs/TransverseInvOrbit.lean#L79).
  The algebraic closure bound comes **after** `no_other` via `Fast.limits`
  and `Fast.surface` in [Path.norm_algebraic](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L126).
  This branch uses none of those results, the boundedness tuple, hg or a
  derivative rule on residues. X307 still has to connect the five inputs
  and assemble this case with the conic, vertical and isolated cases in
  `Path.no_other`.

## Why the common exclusion works before the surface bound

The [axis](../../lean-pressure/QS/Proofs/AlgLargeTiltAxis.lean) gives a polynomial
quotient in ℓ by killing the small coordinates. Genericity rules out any
polynomial relation on ℓ. [Poly.line](../../lean-pressure/QS/Proofs/AlgLargeTiltLine.lean)
therefore permits specialization at zero. At both stationary points the
nonzero c has positive logarithmic rate for −2δ. The [tangent calculation](../../lean-pressure/QS/Proofs/AlgLargeTiltTangent.lean)
bounds positive tangent rates by seven. The [maximal slope argument](../../lean-pressure/QS/Lib/AlgLargeTiltSlope.lean)
maximizes logarithmic degree divided by weight over a finite range containing
those rates and a surviving coefficient. At the first violating higher weight,
the top logarithmic coefficient would vanish on the square of the maximal
ideal and yield an excluded tangent eigenvector. The attained slope gives a nonconstant
[Euler arc](../../lean-pressure/QS/Lib/AlgLargeTiltEuler.lean#L158). Here
`Fixed.closed` is an intersection of jet kernels. No surface bound enters.

* On H1, the image of u is nonzero. [Clearing powers of u](../../lean-pressure/QS/Proofs/AlgLargeTiltOverlap.lean#L91)
  transports a prime to the signed chart for either sign. The signed result
  puts x in that prime, contradicting ux = 1. No inversion of a series
  with zero constant term in the power series ring is required.
* On H2, movement forces transcendental y. All generators modulo the arc
  kernel are polynomials in y, so [specialization](../../lean-pressure/QS/Proofs/AlgLargeTiltBoundary.lean#L74)
  reaches −12/d or 1. For d ≠ 0 the second arc gives transcendental
  t = (jb − 1)/2. Saturating the square of its prime makes nonzero
  polynomials in t cancellable. The [two leading coefficient pairs](../../lean-pressure/QS/Proofs/AlgLargeTiltRank.lean)
  give a nonzero determinant independently of the profiles. The resulting
  vanishing of every normal direction contradicts Nakayama because the
  prime contains nonzero c.
* At d = 0 the [Rees fibre](../../lean-pressure/QS/Lib/AlgLargeTiltInitial.lean)
  gives a nonzero normal direction without any smoothness or codimension
  assumption. [Nonvanishing of its norm](../../lean-pressure/QS/Proofs/AlgLargeTiltQuadraticEnd.lean)
  forces w = 0 before weight 10 is used. Combining weights 12 and 18
  gives 6558u² = 9735v² with u ≠ 0. Then Jv = 0 and
  35J² + 47u² + 20v² = 0 are incompatible with that equality.

## Checks and scope

I distinguished the shared X292 sources at `827043f` from X293's changes.
The writer's cached builds of `QS.Proofs.AlgFastBranchPoleTests` and
`QS.Proofs.TransverseLargeTiltEnd` succeeded. The [eight axiom results](axioms.txt)
match the logs. The writer's `cbf4ace` and the review pin have identical
pressure tree `ec7659d08a7caa02f9e60b2873f5c29d95dfe7bd`.

I ran one locked, single-threaded, 4 GB cached `lake lean` scratch check.
It elaborated both proposed chart signatures against the conditional
applications, `g.exclude` in 20 and `h.pure_x hj q hw nw pole hu ht ha hb hs`
after unpacking `Other` in 13. I repeated `#print axioms` on the common
exclusion, both conditional applications and both wrappers. Only the
wrappers add `sorryAx` to `propext`, `Classical.choice` and `Quot.sound`.
The writer also reports just these three standard axioms for
`Fixed.euler_arc`, `endpoint_excluded` and `zero_excluded`.

X293 uses direct Lean identities and spectral projections. It introduces
no generated certificate family or new trusted checker. I did not verify
the other lanes' large computations or X306 experiments. ORCH retains
the combined revision check. No package audit or comparator was run.

### Targeted evidence for the conditional theorems

`Lean: QS.LargeTilt.exclude, commit e4e1ba6069d394c3b772efdf4d9a3a4507a0fc0a, check passed`

`Lean: QS.ParticularAlg.Fast.Branch.LargeTilt.conditional, commit e4e1ba6069d394c3b772efdf4d9a3a4507a0fc0a, check passed`

`Lean: QS.RankTransverse.V.PureX.conditional, commit e4e1ba6069d394c3b772efdf4d9a3a4507a0fc0a, check passed`
