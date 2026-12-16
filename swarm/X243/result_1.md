# X243 · P, Q and the shared fractional lift

**PAUSED at ORCH's request.** The three proofs are written at
`4e5c76fe5df389ae7dd2721ccd837041b5f8b41a`. Verification still needs
the large direct checks in ORCH job 33278170 and the final cached
build with those checks. No mathematical GAP found. No new `sorry`
or proposed change to a frozen statement.

## Per statement

Names are relative to `QS.ClockCurve.Curve`. The three applications
are in [ClockCurveExclusionBranch](../../lean-pressure/QS/Proofs/ClockCurveExclusionBranch.lean).
Their proofs check locally with `Branch.Check.EndTests` as an explicit
hypothesis. This hypothesis is supplied in the source by
[Branch.checks](../../lean-pressure/QS/Lib/ClockCurveBranchEnd.lean).
Its seven closed kernel checks are the outstanding verification.

* `Full.resonant_poly` uses `Branch.resonant` and the common constant
  `Branch.offset u`. The normalized rows are multiplied by 3, 24, 12
  and 360 in Q, C, M, N order. The combination in `Check.combo` uses
  multipliers 1016, −56, 4 and −i on these rows. Dividing by 24 gives
  the P identity of [X152](../X152/branch.md#degree-at-most-two).
  The direct proof works place by place. The outer `Full` and the
  presence of the first pair are unused. Pending `Check.P` and guards.
* `Expansion.half_rows` uses `Branch.half_result`. Both equations
  follow before assuming the Laurent form for the sum. In the
  no-early case `FullAt.unforced_integral` specializes them to
  d₀ = 25/12 and L = 7/6. Subtracting nine times the first equation
  from the second yields 200 = 0. For `Common.clean`, the Laurent
  constraint and the first equation give 37d₀ = 119, contradicting
  `IrregularAt.guard` on both exceptional branches.
  Pending `Check.halfM`, `Check.halfN` and guards.
* `Common.rational_A` uses `Branch.rational_A`. Of the ordinary-place
  data only B = 0 is used. The result holds with the same common end
  data, d₀ = 3 and Laurent K,G irrespective of an actual pole of F.
  The two pivots passed locally. Pending the guards.

## Proof map and shortcuts

All new modules are in `lean-pressure/QS/Lib/ClockCurveBranch*.lean`.

1. [Expand](../../lean-pressure/QS/Lib/ClockCurveBranchExpand.lean)
   proves the same statement as `FullAt.expand` from the principal
   parts alone. The partner product bounds the conjugate of scaled
   V, so V + V* = 2(K − F) in scaled variables gives the leading
   two terms of K with error o(z). Factor the square after division
   by z². The factor opposite the chosen root is a unit. Dividing
   the o(1) first correction by that unit gives the signed k expansion.
   The identity for scaled A gives the required Riccati bound.
   This extends the square-root argument of `ClockSpinIntegral` to
   the fractional case. `Branch.expand` is reusable independently of
   every new row check and of the local classification.
2. [Layer](../../lean-pressure/QS/Lib/ClockCurveBranchLayer.lean)
   and Arithmetic track 1, h = −1/(rz), the 3/2 eigenfunction m and
   the tested term e at index s. Above 2 the error may contain an
   arbitrary h² term. Thus one multiplication and derivative calculus
   covers both integer and fractional tests. For e = h² keep the
   product h·h. For e = hm keep the two cross products. Code, Row,
   Model, Jets, Modes and Input transport the original four pressure
   rows into this calculus with U = nkh/t, V = nYh/g, X = x/(−in).
   Opposite phase terms are retained at order two.
   [Checks](../../lean-pressure/QS/Lib/ClockCurveBranchChecks.lean),
   Goals, Short, Test and Late express direct kernel identities on
   those rows. Rules, Apply and Use prove their evaluation at the
   actual coefficients, including all substitutions. No new generated
   tables or external certificate assumptions are needed.
3. [HalfSeed](../../lean-pressure/QS/Lib/ClockCurveBranchHalfSeed.lean)
   fixes m using the nonzero residue of the given 3/2 term against η.
   The coefficients of U,V,X at m are 1,4,0. In Middle, choose the
   least order of three remainders. Away from order two the Riccati
   equation forces the X variation to vanish for 3/2 < s < 5/2.
   The Q factor (2s−3)(s−3) forces equal U and V variations. The C
   factor 9s(3−2s) then forces zero. Apply this twice, subtracting
   the order-two residues between the steps. At 5/2 Riccati gives
   −8 for X and Q,C determine U,V as in [X152 Q](../X152/exception.md).
   `Has.late_rows` uses M,N. Only `Has.sum` in Laurent uses LaurentH.
4. [Compare](../../lean-pressure/QS/Lib/ClockCurveBranchCompare.lean)
   fixes the order-two coefficients of U,V from the Laurent constants.
   In `Second.unique` the X pivots −36g(4g+1) and −6g²(38g+11)
   cannot both vanish. Approx and Induct advance a single pair of
   rational approximations to x and Yh at all ends normalized by
   ord z = −1. Rational functions have the same integral order at
   those ends. The factor 1/(hK) gains one order in Riccati, and
   D − 2(−in) preserves the order of every nonzero error past two.
   The equation for G gives the correction for Yh.
   [Descent](../../lean-pressure/QS/Lib/ClockCurveBranchDescent.lean)
   proves a reusable criterion. Pull a single order back along any
   embedding of ℂ(z)(x) into an algebraic closure, then extend to
   the ambient field. At every order the images of x have the same
   rational approximant, so their differences vanish. Separability
   gives degree one. This avoids constructing Puiseux expansions.

## Remaining comparisons and dependencies

The only whole-body admissions in the edited proof file are unchanged.
`Common.multiple` still needs the d₀ = 33/16 count of multiple zeros
of K with Laurent A and the local shifted Riccati comparison.
`Common.residue` needs the one-pair and two-pair contradictions
over K = 4I₂² using rational A when d₀ = 3. See [X211 review, items
17–18](../X211/REVIEW.md#branch--5) for the extra ordinary coefficients
needed. The reusable `Branch.rational_KG`, `Second.scalars` and
`Second.equations` are available for this work.

The unchanged `FullAt.half_test` uses the old `FullAt.expand`, which
inherits `EndPlace.bounded_parameters`, `EndPlace.divergent_rates` and
`EndPlace.three_fifths` in this checkout. `Common.clean` also depends
on ordinary classification and the two comparisons above. ORCH can
reuse `Branch.expand` in Mixed. Existing proof bodies, other lanes,
frozen modules, generators, witnesses and the vacuum tree were left intact.

## Internal checks and resumption

* The first direct build of Test at `67c51f8` exited 137 after 76 s
  at the local 5 GiB cap. At `ead2967` the substitution of order two
  handles all powers of s. ORCH submitted the unsplit Test, Late and
  Short at that revision. Their sources and dependencies are unchanged
  at `4e5c76f`. Short passed locally, including `rQ`, `rC`, `midQ`,
  `midC`, `halfQ` and `halfC`. Test contains `vq`, `vc`, `vm`, `vn`
  for row validity and `P`. Late contains `halfM` and `halfN`.
* Local cached builds of `QS.Lib.ClockCurveBranchRational` and
  `QS.Lib.ClockCurveBranchExpand` passed. With `swarm/sw lean-pressure
  X243 lake lean`, scratch checks of `Branch.expand`, `Branch.resonant`,
  `Branch.half_result`, `Branch.rational_A`, `Branch.Second.unique`,
  `Branch.descend`, `Branch.Data.rational_A`, `Branch.lift_seed`,
  `Branch.Has.fifth`, `Branch.Has.riccati` and `Branch.Has.middle_zero`
  printed only propext, Classical.choice and Quot.sound. The
  `Check.EndTests` or `Check.Guards` arguments remain explicit where
  needed. The three assigned bodies with the additional EndTests
  parameter, the assembly of EndTests from the seven tests and both
  5/2 applications using the direct expansion were checked likewise.
* After ORCH supplies the cache, use the commands and roots in
  [NOTES](NOTES.md). Record the real build and axiom results here.
  The combined package audit belongs to ORCH.
