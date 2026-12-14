module

public import QS.Proofs.MomentFieldState
public import Mathlib.RingTheory.AlgebraicIndependent.Basic
public import Mathlib.FieldTheory.IntermediateField.Adjoin.Basic

/-!
# X156 §2: the algebraic dimension of a mixed arc (lane M212)

In a field `K` with a derivation whose constants are `ℝ + ℝi` (`IsComplexConstants`), take the
state of a mixed arc (`IsMixedArcState`) with `x, y, r ≠ 0` and put `p = x + iy`.

* `IsMixedArcState.isAlgebraic_h`: `h` is algebraic over `ℝ(i, w, p, m)` (the `h⁵` coefficient
  `r⁴y` of X156 (5) is nonzero);
* `IsMixedArcState.not_algebraicIndependent_wpm`: with a nonconstant forcing polynomial, `w, p, m`
  are algebraically dependent, so the state has transcendence degree at most two.
-/

@[expose] public section

namespace QS.PeriodicMoment

open QS.MomentField

variable {K : Type*} [Field K] [Algebra ℝ K] {D : K → K} {I : K}
  {E g lam Cc α β p₀ p₁ p₂ p₃ : ℝ} {w x y m h : K}

/-- X156 §2: `h` is algebraic over `ℝ(i, w, p, m)`, `p = x + iy`. Eliminating `h'` from
`eq4` and `eqStar` gives X156 (5), a polynomial in `h` of degree five with leading coefficient
`r⁴ y ≠ 0` and coefficients in `ℝ(i, w, p)[m]` (`x = (p + r/p)/2`, `y = (p - r/p)/(2i)`). -/
theorem IsMixedArcState.isAlgebraic_h [hK : CharZero K]
    (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h) (hI : I ^ 2 = -1)
    (hx : x ≠ 0) (hy : y ≠ 0) (hr : x ^ 2 + y ^ 2 ≠ 0) :
    IsAlgebraic (IntermediateField.adjoin ℝ {I, w, x + I * y, m}) h := sorry

/-- X156 §2: with a nonconstant forcing polynomial the elements `w`, `p = x + iy` and `m` are
algebraically dependent over `ℝ` (equivalently over `ℂ = ℝ(i)`). Source: weights `2n, 5` for
`h, m` in (5), a Puiseux expansion at `m = ∞` over the algebraic closure of `ℂ(w, p)`,
`h ~ B m^{2n/5}` and `VB/B = -x/(5y)` for `V = ip∂_p`, against `deg h' ≤ max(b, n - b)`. -/
theorem IsMixedArcState.not_algebraicIndependent_wpm [hK : CharZero K]
    (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h) (hC : IsComplexConstants D I)
    (hE : 0 < E) (hx : x ≠ 0) (hy : y ≠ 0) (hr : x ^ 2 + y ^ 2 ≠ 0)
    (hp : ¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0)) :
    ¬AlgebraicIndependent ℝ ![w, x + I * y, m] := sorry

end QS.PeriodicMoment
