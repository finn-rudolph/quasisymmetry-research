module

public import QS.Proofs.MomentFieldDimension

/-!
# X156 §3: shear and curvature are dependent on a mixed arc (lane M212)

`IsMixedArcState.not_algebraicIndependent_mw`: with a nonconstant forcing polynomial, `m` and `w`
are algebraically dependent. Its inputs from §2 are exactly the two conclusions of
`MomentFieldDimension` (the state is algebraic over `ℝ(i, w, m)` if `m, w` are independent).
-/

@[expose] public section

namespace QS.PeriodicMoment

open QS.MomentField

variable {K : Type*} [Field K] [Algebra ℝ K] {D : K → K} {I : K}
  {E g lam Cc α β p₀ p₁ p₂ p₃ : ℝ} {w x y m h : K}

/-- X156 §3 (graph 68049543, ACCEPTED; X156 REVIEW §4): `m` and `w` are algebraically dependent
over `ℝ`.

Open. Source: if `m, w` were independent, the state is algebraic over `ℂ(m, w)` by §2 (inputs
`hdim`, `halg`). At a place over `m = ∞` with coefficient field `\overline{ℂ(r)}`, `Y = 2wy`
has positive degree and `Y ~ D(r) ζ^ℓ`, `ζ = m - i/w`; the chart equations (7)–(8) and the
leading coefficients (9) leave `D = d, dr, d√r`, excluded at `r = ∞` by (10), (12) and (15). -/
theorem IsMixedArcState.not_algebraicIndependent_mw [hK : CharZero K]
    (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h) (hC : IsComplexConstants D I)
    (hE : 0 < E) (hx : x ≠ 0) (hy : y ≠ 0) (hr : x ^ 2 + y ^ 2 ≠ 0)
    (hp : ¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0))
    (hdim : ¬AlgebraicIndependent ℝ ![w, x + I * y, m])
    (halg : IsAlgebraic (IntermediateField.adjoin ℝ {I, w, x + I * y, m}) h) :
    ¬AlgebraicIndependent ℝ ![m, w] := sorry

end QS.PeriodicMoment
