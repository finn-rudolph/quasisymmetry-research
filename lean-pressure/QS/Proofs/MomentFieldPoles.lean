module

public import QS.Proofs.MomentFieldState
public import QS.Lib.MomentFieldPlace
public import Mathlib.RingTheory.AlgebraicIndependent.Basic

/-!
# X156 §4: the scalar moment has no pole (lane M212)

`IsMixedArcState.dS_eq_zero_of_dependent`: if `m` and `w` are algebraically dependent, the first
moment is constant, `D S = 0`. It is proved from

* `IsMixedArcState.ordGe_S_of_dependent` (open): `S` has no pole for any order of `K` trivial on
  `ℝ(i)` (X156 §4, "We show `S` is holomorphic");
* `IsComplexConstants.deriv_eq_zero_of_ordGe` (`MomentFieldPlace`): no poles, constant (X156 §4,
  "Compactness implies `S` is constant"), from the general open `exists_order_pole`.
-/

@[expose] public section

namespace QS.PeriodicMoment

open QS.MomentField

variable {K : Type*} [Field K] [Algebra ℝ K] {D : K → K} {I : K}
  {E g lam Cc α β p₀ p₁ p₂ p₃ : ℝ} {w x y m h : K}

/-- X156 §4, "We show `S` is holomorphic" (graph 68049543, ACCEPTED; X156 REVIEW §5): if `m, w`
are algebraically dependent, `S` has no pole for any order of `K` trivial on `ℝ(i)`.

Open. Such an order restricts to `L = ℂ(ν, m, ν')`, `ν = 1/w`, either trivially or as a place of
this function field of one variable (`w` is not constant since `w' = 2wx ≠ 0`, `m` is algebraic
over `ℂ(ν)`, and `(ν')² = (4Eν² - ν)/(1 + m_ν²)` with `1 + m_ν² = r/x² ≠ 0`; `L` contains the
state and is closed under `D = d/ω`, `ω = dν/ν'`). Needed beyond Mathlib: at a place of `L`, a
local parameter, residue field `ℂ`, and the power rule `f' ~ (ord f/ord v) f v'/v` for leading
terms. Then X156 §4: where `ω` is regular, `w → W ≠ 0`, `w ~ Wt^{-j}` and `w ~ Wt^j` are excluded
using both rows; at a simple pole of `ω`, `m` is bounded; at a higher pole (16)–(17) force
`j = 10/9`, against `j > 2`. -/
theorem IsMixedArcState.ordGe_S_of_dependent [hK : CharZero K]
    (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h) (hC : IsComplexConstants D I)
    (hE : 0 < E) (hx : x ≠ 0) (hy : y ≠ 0) (hr : x ^ 2 + y ^ 2 ≠ 0)
    (hp : ¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0)) (hdep : ¬AlgebraicIndependent ℝ ![m, w])
    {ord : K → ℚ} (ho : IsOrder ord)
    (hk : ∀ c ∈ IntermediateField.adjoin ℝ ({I} : Set K), c ≠ 0 → ord c = 0) :
    OrdGe ord (fS D E x y) 0 := sorry

/-- X156 §4 (graph 68049543, ACCEPTED; X156 REVIEW §5): algebraic dependence of `m, w` makes the
first moment constant: `S` has no poles (`ordGe_S_of_dependent`), hence is constant
(`deriv_eq_zero_of_ordGe`). -/
theorem IsMixedArcState.dS_eq_zero_of_dependent [hK : CharZero K]
    (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h) (hC : IsComplexConstants D I)
    (hE : 0 < E) (hx : x ≠ 0) (hy : y ≠ 0) (hr : x ^ 2 + y ^ 2 ≠ 0)
    (hp : ¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0)) (hdep : ¬AlgebraicIndependent ℝ ![m, w]) :
    D (fS D E x y) = 0 :=
  hC.deriv_eq_zero_of_ordGe fun _ ho hk => hs.ordGe_S_of_dependent hC hE hx hy hr hp hdep ho hk

end QS.PeriodicMoment
