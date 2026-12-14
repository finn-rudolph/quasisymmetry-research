module

public import QS.Proofs.MomentFieldDimension
public import QS.Lib.MomentFieldPlace
public import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
public import Mathlib.RingTheory.AlgebraicIndependent.Transcendental

/-!
# X156 §3: shear and curvature are dependent on a mixed arc (lane M212)

`IsMixedArcState.not_algebraicIndependent_mw`: with a nonconstant forcing polynomial, `m` and `w`
are algebraically dependent. Its inputs from §2 are exactly the two conclusions of
`MomentFieldDimension` (the state is algebraic over `ℝ(i, w, m)` if `m, w` are independent).
It is proved from

* `exists_order_pole` (`MomentFieldPlace`, general, open): if `m` is transcendental over `ℝ(w)`
  there is a place over `m = ∞` trivial on `ℝ(w)`;
* `IsMixedArcState.false_of_place_mw` (open): no such place exists (X156 §3).
-/

@[expose] public section

namespace QS.PeriodicMoment

open QS.MomentField

variable {K : Type*} [Field K] [Algebra ℝ K] {D : K → K} {I : K}
  {E g lam Cc α β p₀ p₁ p₂ p₃ : ℝ} {w x y m h : K}

/-- X156 §3 (graph 68049543, ACCEPTED; X156 REVIEW §4): there is no place over `m = ∞` trivial
on `ℝ(w)` (an order `ord` of `K` with `ord m = -1`, trivial on `ℝ(w)`, hence on `ℝ(i, w)`).

Open. Source: the state is algebraic over `ℂ(m, w)` by §2 (inputs `hdim`, `halg`), so `ord`
restricts to a place of a function field over `ℂ(r)`, `r = E - w/4`, over `m = ∞`. Needed beyond
Mathlib: Puiseux expansions in `ζ = m - i/w` with coefficients in the algebraic closure of
`ℂ(r)`, on which `d/dr` acts by `∂_r + e ∂_ζ` and, at the top degree, by differentiation of
coefficients; and facts on algebraic functions of `r` (no algebraic solution of
`D D_rr = c/r`, `c ≠ 0`, other than `D ∝ √r`; no algebraic `f` with `f_r = c/r`; no algebraic
kernel of `𝓛 B = (rB + r²B_r)_r - B/2`). Then X156 §3: `Y = 2wy` has positive degree,
`Y ~ D(r) ζ^ℓ`, the chart equations (7)–(8) and the leading coefficients (9) leave
`D = d, dr, d√r`, excluded at `r = ∞` by (10), (12) and (15). -/
theorem IsMixedArcState.false_of_place_mw [hK : CharZero K]
    (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h) (hC : IsComplexConstants D I)
    (hE : 0 < E) (hx : x ≠ 0) (hy : y ≠ 0) (hr : x ^ 2 + y ^ 2 ≠ 0)
    (hp : ¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0))
    (hdim : ¬AlgebraicIndependent ℝ ![w, x + I * y, m])
    (halg : IsAlgebraic (IntermediateField.adjoin ℝ {I, w, x + I * y, m}) h)
    {ord : K → ℚ} (ho : IsOrder ord)
    (hk : ∀ c ∈ IntermediateField.adjoin ℝ ({w} : Set K), c ≠ 0 → ord c = 0)
    (hm : ord m = -1) : False := sorry

/-- X156 §3 (graph 68049543, ACCEPTED; X156 REVIEW §4): `m` and `w` are algebraically dependent
over `ℝ`: otherwise `m` is transcendental over `ℝ(w)`, has a pole at a place trivial on `ℝ(w)`
(`exists_order_pole`), and `false_of_place_mw` applies. -/
theorem IsMixedArcState.not_algebraicIndependent_mw [hK : CharZero K]
    (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h) (hC : IsComplexConstants D I)
    (hE : 0 < E) (hx : x ≠ 0) (hy : y ≠ 0) (hr : x ^ 2 + y ^ 2 ≠ 0)
    (hp : ¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0))
    (hdim : ¬AlgebraicIndependent ℝ ![w, x + I * y, m])
    (halg : IsAlgebraic (IntermediateField.adjoin ℝ {I, w, x + I * y, m}) h) :
    ¬AlgebraicIndependent ℝ ![m, w] := by
  intro hind
  have h1 := hind.transcendental_adjoin (s := ({1} : Set (Fin 2))) (i := 0) (by simp)
  rw [Set.image_singleton] at h1
  simp only [Matrix.cons_val_one, Matrix.cons_val_zero] at h1
  obtain ⟨ord, ho, hk, hm⟩ :=
    exists_order_pole (IntermediateField.transcendental_adjoin_iff.mpr h1)
  exact hs.false_of_place_mw hC hE hx hy hr hp hdim halg ho hk hm

end QS.PeriodicMoment
