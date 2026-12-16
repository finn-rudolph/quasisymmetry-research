# X243 · P, Q and the shared fractional lift

**All three assignments are proved in Lean** at
`4e5c76fe5df389ae7dd2721ccd837041b5f8b41a`. Each uses only
`propext`, `Classical.choice` and `Quot.sound`. No new admission,
mathematical GAP or proposed change to a frozen statement. The two
exceptional comparisons in this file remain open as assigned.

Names below are relative to `QS.ClockCurve.Curve`. The applications
are in [ClockCurveExclusionBranch](../../lean-pressure/QS/Proofs/ClockCurveExclusionBranch.lean).
[Branch.checks](../../lean-pressure/QS/Lib/ClockCurveBranchEnd.lean)
supplies the four row guards and the P, M and N identities.

## Results

* **`Full.resonant_poly` proved.** The same constant `Branch.offset u`
  works at every end. On the scaled Q, C, M, N rows with multipliers
  3, 24, 12, 360, `Check.combo` uses coefficients 1016, −56, 4, −i.
  Dividing by 24 yields the [P quadratic](../X152/branch.md#degree-at-most-two)
  in L. The argument works at each given `FullAt`, so the outer
  `Full` and first-pair presence hypotheses are unused. The caller
  `Full.two_values` also has only the three standard axioms.
* **`Expansion.half_rows` proved.** M and N hold before the Laurent
  hypothesis on the sum. In [the unforced application](../../lean-pressure/QS/Proofs/ClockCurveExclusionSpin.lean#L46),
  d₀ = 25/12 and L = 7/6. Subtracting nine times M from N gives
  200 = 0. In [the exceptional application](../../lean-pressure/QS/Proofs/ClockCurveExclusionBranch.lean#L178),
  the Laurent coefficient and M give 37d₀ = 119, contradicting
  `IrregularAt.guard` on both exceptional branches.
* **`Common.rational_A` proved.** Of the ordinary-place hypotheses
  only B = 0 from `IrregularAt` enters the proof. Given common end
  data, d₀ = 3 and Laurent K,G, the result holds without specifying
  an actual ordinary pole of F. The unused arguments in both this
  theorem and the P theorem retain the original signatures.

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

## Inherited obligations at this revision

The existing `FullAt.half_test` and `FullAt.unforced_integral`
still reach `sorryAx` through the old `FullAt.expand` in Mixed.
Its three obligations are `EndPlace.bounded_parameters`,
`EndPlace.divergent_rates` and `EndPlace.three_fifths`.
The assigned proofs avoid that dependency. ORCH has shared
`Branch.expand` with X242.

`Common.clean` still uses the local and mixed results in
[X211 review, items 1–13](../X211/REVIEW.md#review-of-the-24-open-lemmas).
Besides the three above, these are `finite_zero`, `finite_unit`,
`first_zero`, `first_unit`, `ordinary_table`, `ordinary_partner`,
`fast_mixed`, `linear_mixed`, `fast_first` and `linear_first`.
It also uses the two unchanged whole-body admissions in Branch.

* `Common.multiple` takes the Laurent form of A at d₀ = 33/16. It
  needs the count of multiple zeros of K and the comparison using
  the local shifted Riccati equation.
* `Common.residue` now receives rational A from `Common.rational_A`
  at d₀ = 3. It needs the one-pair and two-pair contradictions over
  K = 4I₂². See [X211 items 17–18](../X211/REVIEW.md#branch--5) for
  the extra ordinary coefficients needed in these comparisons.
  Reusable inputs include `Branch.rational_KG`, `Branch.Second.scalars`
  and `Branch.Second.equations`.

## Targeted verification

The first local Test build at `67c51f8` exited 137 at the 5 GiB
cap. After correcting the substitution of order two for higher
powers of s, ORCH job 33278170 at `ead2967` built the direct
`QS.Lib.ClockCurveBranchTest`, `QS.Lib.ClockCurveBranchLate` and
`QS.Lib.ClockCurveBranchShort` modules and
checked all 13 declarations successfully. Their sources and
dependencies are unchanged at `4e5c76f`.

On December 16 I used their private cache with the exact pressure
tree of `4e5c76f`. Both affected application modules built successfully
(7,949 Lake jobs). The [targeted checks](checks.txt) give the commands,
Lean inputs and results. Of 35 declarations inspected with
`#print axioms`, 31 use only permitted axioms, including the three
assignments, all 13 direct checks, `Branch.checks` and `Branch.expand`.
The four with `sorryAx` are the existing `FullAt.expand`,
`FullAt.half_test`, `FullAt.unforced_integral` and `Common.clean`
described above.

I also replayed the two 5/2 applications in a scratch module with
the actual `Expansion.half_rows` and the direct `Branch.expand`.
The shared lift and both deductions of `IntegralTop` used only the
three standard axioms. The exceptional replay assumes the Laurent
identity as supplied at that point in `Common.clean`. It checks that
deduction only. The original callers have been preserved.

No changes to frozen modules, witnesses, generators, the vacuum tree
or the main JOBS register. I ran only targeted checks. The combined
package audit remains with ORCH.
