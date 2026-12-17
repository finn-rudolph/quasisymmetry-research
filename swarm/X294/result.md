# X294 · Fixed vertical directions in 20 and 13

The [targeted checks](checks.txt) passed at `748f7ed`. No new open
lemmas, mathematical gaps, frozen changes or proposed changes to
statements. No generated algebra is needed.

## Status and integration

* **20.** [`Vertical.axis` and `Vertical.fixed`](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean)
  are proved except for the inherited `Isotropic.tilt`. That lemma
  excludes a tilted isotropic point on a component through the axis.
  Its proof awaits the common isotropic test from X292. When a proof
  `r : QS.Isotropic.Rigid` is available, the body of `Isotropic.tilt`
  can be `hx (g.limit f r)` with an import of `QS.Proofs.AlgIsotropicLimit`.
  The separate [`Conic20.Fixed.of_rigid`](../../lean-pressure/QS/Proofs/AlgFixedVertical.lean)
  already proves the exclusion under precisely this premise. The proof
  of the axis needs only nonvanishing of the residue of β/α. The
  supplied angular acceleration residue `hs` is redundant.
* **13.** [`Fast.vertical_fixed`](../../lean-pressure/QS/Proofs/TransverseFixedVertical.lean)
  is proved under the same explicit `Rigid` premise, using
  `Fast.Angle.limit`. It excludes **any** bounded chart with nonzero
  pivot and nonvanishing radial residue. After unpacking `Fast.Other`,
  the call is `Fast.vertical_fixed h hj r q hw hd ha` where `ha` says
  that the radial coordinate is not small. See [the application
  example](Axioms.lean). Neither transcendence, the surface bound,
  nor a condition on the derivation of the starting place is used.
  Assembly of the other cases of `Path.no_other` remains with ORCH.

## Isolation on the image closure

Use the [same chart](../../lean-pressure/QS/Proofs/AlgFixedVerticalFrame.lean)
for both systems. Write a prime for arclength derivative, set
`c = 1/α`, `m = 1/G` and take the subalgebra of the Laurent field
generated over the curvature field by
`c, m, x = cX, u = cp, t = cT, b = cβ, s = c²β′`.
The curvature parameter is k in 20 and K in 13. This subalgebra
incorporates all relations on the image. Let P be the centre of the
given place, and Q any minimal prime above (m) inside P.

1. [`component_order`](../../lean-pressure/QS/Lib/AlgFixedVerticalOrder.lean)
   realizes Q itself as the centre of another rational order on the
   ambient field, normalized by ord(m) = 1. The principal ideal theorem
   bounds its height. Under Noether normalization the contracted prime
   is nonzero and has height one by going down. In the polynomial ring
   a prime element generates it. A valuation dominating the local ring
   at Q therefore measures all polynomial values in powers of one value.
   Algebraicity gives rational orders on the fraction field, which extend
   by the existing order extension theorem. This step permits testing the
   generic point of a component even if the original centre is smaller
   as a closed set.
2. The new place is trivial on the curvature field. The generators
   are bounded, `c² = m(u²+t²)` forces c small, and b survives because
   Q lies in P. Apply the existing principal and moving tests at this
   new place. Any other dominant pivot has bounded ratio to α, so α
   survives in its chart. In 20 stationarity forces b small. The
   isotropic limit and the other nonvertical cases force the radial
   coordinate to vanish. In 13 the compact list is obtained directly
   from the three polar estimates, before `Path.no_other`. The vertical
   case leaves `x=u=t=0`, `s+2b=0` and `s²+4=0` in the residue field.
   Thus every generator has residue in the curvature field. This
   proves Q = P by specialization (`Through.same`).
3. [`localize`](../../lean-pressure/QS/Proofs/AlgFixedVerticalLocal.lean)
   uses minimality twice. The chart is stable under δ = c d/ds₀,
   with s₀ the arclength variable. Since δm = −2m, the existing
   differential subprime lemma makes P stable. Curvature has zero
   derivative modulo P, so all chart derivatives vanish modulo P.
   In the localization inside the Laurent field, the quotient rule
   preserves both properties. The radical of (m) there is the extended
   ideal P, hence some power of P lies in (m) by Noetherianity.
4. The shortcut is to read `δb = s + c′b` modulo P. As b survives,
   `c′ = 2` modulo P. Thus δc has rate +2 modulo P while δm has rate −2.
   The existing `Opposite.impossible` finishes both applications. No
   derivation on the valuation ring or on its whole residue field
   is assumed.

## Verification

The initial cluster check 33400019 of `1de1056` failed when rewriting
the argument of a multiplicity on both sides. Restricting that rewrite
to the left side fixed it. After ORCH reopened the shared slot, the
cached checks ran locally with one thread and the prescribed lock.
[Selected output and exact commands](checks.txt) cover all new modules,
the pole tests, the principal assembly, three interface tests and the
[axiom checks](Axioms.lean). The shared lemmas, both explicit reductions
in 20 and the result for 13 use only `propext`, `Classical.choice` and
`Quot.sound`. Of the ten roots inspected, only `Isotropic.tilt`,
`Vertical.axis` and `Vertical.fixed` use `sorryAx`. The other inherited
holes in the pole-test file are `Angle.axis`, `LargeTilt.exclude` and
`Vertical.beta`. The standard concrete-instance warnings in 13 refer
to the existing `[CharZero LField]` convention. The combined audit is
reserved for ORCH.
