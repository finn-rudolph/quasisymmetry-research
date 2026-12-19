# X273 · The two mixed profile matrices in statement 25

**PAUSED for the full kernel reductions and X274.** No mathematical GAP
found, no change to frozen statements proposed, no new `sorry`. All
checks here are internal. The two original admissions remain in
[ClockMixedPoleProjection](../../lean-pressure/QS/Lib/ClockMixedPoleProjection.lean).

| Assigned target in `QS.ClockCurve.Curve.Mixed.Jet` | Lean reduction proved | Left to supply |
|---|---|---|
| `exclude_fast` | `Kind.fast_exclusion` | `Kind.fast.Checked` and `Kind.fast.Projection` |
| `exclude_linear` | `Kind.linear_exclusion` | `Kind.linear.Checked` and `Kind.linear.Projection` |

The reductions are in namespace `QS.ClockProfile`. They take exactly the
two original hypotheses after those two proofs. When both are available,
apply `Kind.fast_exclusion Kind.fast_checked fast_projection hg h` and its
linear counterpart at the two original sites, using the names supplied
by X274. X274 has the [interface and exact residue inputs](interface.md)
and [Application](../../lean-pressure/QS/Lib/ClockProfileApplication.lean).
The four callers can stay as they are.

## What Lean checked

The cached build of `QS.Lib.ClockProfileApplication` passed (7533 jobs,
including dependencies) on the pressure files committed in `cb35808`.
It imports the generated hints at the digest in [REGISTER](REGISTER.md).
[Core axiom results](core.txt) for [these 14 declarations](core.in)
contain only `propext`, `Quot.sound` and `Classical.choice`. This includes
both conditional reductions. They have no inherited open lemma.
The pressure workflow leaves the combined audit to ORCH.
The [wrapper check](DirectShape.lean) for the arithmetic predicate in
`1ab9c7a` also passed with the same axiom list for `Kind.verified`.
It assumes each Boolean result in the two examples. It does not
run either large closed computation.

* [Order](../../lean-pressure/QS/Lib/ClockProfileOrder.lean) embeds
  ℤ[G] into ℂ for either root by the nonsquare discriminant. It also
  gives the two prime maps. The coefficient arithmetic uses the same
  basis over ℚ before clearing denominators. No rational components
  of an equation at a complex point are equated separately.
* [Rows](../../lean-pressure/QS/Lib/ClockProfileRows.lean) reads the
  actual three encoded term lists. [Solve](../../lean-pressure/QS/Lib/ClockProfileSolve.lean)
  checks the order-dependent pivot inverses on both profiles.
  [Eight](../../lean-pressure/QS/Lib/ClockProfileEight.lean) identifies
  the resulting sparse polynomials with the eight scalar residuals.
  This includes the solved current and the U² correction in step four.
* [Reduction](../../lean-pressure/QS/Lib/ClockProfileReduction.lean)
  uses E = τ + R/2. With the tested constant pivot, solve for R for every
  D. In the original coordinates subtract M₃ times the quotient by Rc
  from each residual multiplied by [Rc]M₃, twice for M₆,H₆. This step
  propagates zeros even without proving the multiplier nonzero.
  Then substitute E and R. Neither the amplitude nor c is restricted.
* [Cells](../../lean-pressure/QS/Lib/ClockProfileCells.lean) uses D′ = dD
  where d clears α and β in the integral basis. This makes both factors
  monic. Each row, multiplied by its coefficient denominator and d⁶,
  must equal the recombination of its twenty columns. The F³ column
  carries D′ − dβ. [Matrix](../../lean-pressure/QS/Lib/ClockProfileMatrix.lean)
  applies `moveColumn` to shift this factor to the corresponding vector
  coordinate before taking determinants. Its constant coordinate is
  still one. All three specified minors vanish even at dα and dβ.

## Short certificates instead of expanding six determinants

[Generator](../../lean-pressure/gen/clock_profile.py) and
[output](leading.txt) use one to four elementary column replacements
on each of four versions of each square matrix, sometimes transposed.
A modular nullspace chooses candidate supports only. The generator
re-solves the restricted equations over the integral quadratic order
and rechecks every weighted entry bound exactly. The generated list
stores the combinations and weights, with no table of jets, matrix
entries, determinant values or interpolants.

For each replacement the determinant is multiplied by the entry of
the combination at the replaced column. A nonzero coefficient witnesses
a lower bound on its degree. At the end each nonzero entry has outer
degree at most its row weight minus its column weight. Every permutation
term has degree bounded by the difference of the sums. Deduct the
degrees witnessed along the way. This is proved in
[Degree](../../lean-pressure/QS/Lib/ClockProfileDegree.lean) and
[Replace](../../lean-pressure/QS/Lib/ClockProfileReplace.lean).
The entry test checks every coefficient above the bound, allowing
cancellations between repeated monomials.

[Bounds](../../lean-pressure/QS/Lib/ClockProfileBounds.lean) first
substitutes (D′,W) = (D′X,X) to measure total degree. It then measures
W-degree directly and again after each exceptional specialization.
The last two bounds are smaller by one, so the top W coefficient is
divisible by (D′ − dα)(D′ − dβ). The resulting bounds for f,h,k are
(37,25), (38,25), (36,24). No characteristic-zero second Sylvester
degree is needed. This shortcut certifies the required properties of
the exact determinants without computing all their coefficients.

## What is pending

[Check](../../lean-pressure/QS/Lib/ClockProfileCheck.lean) specifies
the finite input `Kind.Checked` per profile. Its tested implications
do not by themselves certify that the Boolean values are true.
[Direct](../../lean-pressure/QS/Proofs/ClockProfileDirect.lean) at
`1ab9c7a` supplies the two proposed `decide +kernel` proofs. The local
[pivot pilot](Pivot.lean) on just fast Q₃ and M₃ was OOM-killed
(exit 137, wrapper 3, 5 GiB scope). It gave no Lean verdict. ORCH
submitted [the full test](cluster/README.md) as **33331043** with
256 GiB and two hours, and requested a pause. Await its build and
axiom results before declaring either profile checked. No split of
the computation was made for local memory. X274 owns `Kind.Projection`
including the finite-field specializations.

## Reproduction

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X273 lake build QS.Lib.ClockProfileApplication
SW_MEM_GB=5 swarm/sw lean-pressure X273 lake lean ../swarm/X273/DirectShape.lean
SW_MEM_GB=5 swarm/sw run X273 swarm/X273/first.py
SW_MEM_GB=2 swarm/sw run X273 lean-pressure/gen/clock_profile.py
SW_MEM_GB=2 swarm/sw run X273 swarm/X273/modular.py
```

[First fast minor](first.txt) reproduces the original exact interpolation
and both top factors with the X242 normalization. [Modular checks](modular.txt)
use the scaled integral matrices of this lane. Both pairs gave degrees
1248 and 1184 with gcd 1. These Python results supply exact evidence
for the intended reductions only.
