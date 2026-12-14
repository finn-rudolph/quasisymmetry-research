module

public import QS.Proofs.MomentFieldState
public import Mathlib.RingTheory.AlgebraicIndependent.Basic

/-!
# X156 §4: the scalar moment has no pole (lane M212)

`IsMixedArcState.dS_eq_zero_of_dependent`: if `m` and `w` are algebraically dependent, the first
moment is constant, `D S = 0`.
-/

@[expose] public section

namespace QS.PeriodicMoment

open QS.MomentField

variable {K : Type*} [Field K] [Algebra ℝ K] {D : K → K} {I : K}
  {E g lam Cc α β p₀ p₁ p₂ p₃ : ℝ} {w x y m h : K}

/-- X156 §4 (graph 68049543, ACCEPTED; X156 REVIEW §5): algebraic dependence of `m, w` makes the
first moment constant.

Open. Source: `w` is not constant (`w' = 2wx ≠ 0`), so `m` is algebraic over `ℂ(ν)`, `ν = 1/w`,
and `(ν')² = (4Eν² - ν)/(1 + m_ν²)` with `1 + m_ν² = r/x² ≠ 0`. All state variables lie in the
function field `ℂ(ν, m, ν')` of one variable, with derivation `d/ω`, `ω = dν/ν'`. At every place
`S` has no pole: where `ω` is regular, `w → W ≠ 0`, `w ~ Wt^{-j}` and `w ~ Wt^j` are excluded
using both rows; at a simple pole of `ω` `m` is bounded; at a higher pole (16)–(17) force
`j = 10/9`, against `j > 2`. An element without poles is constant, hence `D S = 0`. -/
theorem IsMixedArcState.dS_eq_zero_of_dependent [hK : CharZero K]
    (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h) (hC : IsComplexConstants D I)
    (hE : 0 < E) (hx : x ≠ 0) (hy : y ≠ 0) (hr : x ^ 2 + y ^ 2 ≠ 0)
    (hp : ¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0)) (hdep : ¬AlgebraicIndependent ℝ ![m, w]) :
    D (fS D E x y) = 0 := sorry

end QS.PeriodicMoment
