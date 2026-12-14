module

public import QS.Defs.CurvaturePlaces

@[expose] public section

namespace QS

open scoped WithZero
open PressurePlace

/-- X31 C, X87 controls and X151 B in statements/ParticularPlaces.md.
One P5 field has a pole, a finite nonzero place and both signs at curvature zeros.
At P4 the tilt and logarithmic rate can still have poles at infinity. -/
def ParticularPlaces_witness : Prop :=
  (∃ d : PressureData, d.RegularOn Set.univ ∧ d.AnalyticOn Set.univ ∧
    d.MovesOn Set.univ ∧ d.ParticularThrough Set.univ 3 ∧ Pressure.P5 d Set.univ ∧
    (∀ l, 0 < d.Gc l) ∧ d.LowerAlgebraicAt 0 ∧
    let k := d.coord 0 0
    let x := d.germX 0
    let n := (d.profiles.n : ℂ)
    ∃ v₁ v₂ v₃ v₄ : Valuation (d.germField 0) ℤᵐ⁰,
      IsPlace v₁ ∧ IsPlace v₂ ∧ IsPlace v₃ ∧ IsPlace v₄ ∧
      1 < v₁ k ∧ v₂ k = 1 ∧ v₃ k < 1 ∧ v₄ k < 1 ∧
      HasLimit v₃ (k ^ 2 * x) (Complex.I * n) ∧
      HasLimit v₄ (k ^ 2 * x) (-Complex.I * n)) ∧
  (∃ (d : PressureData) (J : Set ℝ) (t : ℝ), 0 ∈ J ∧ IsPreconnected J ∧
    d.RegularOn J ∧ d.AnalyticOn J ∧ d.MovesOn J ∧ d.ParticularThrough J 3 ∧
    Pressure.P4 d J ∧ d.LowerAlgebraicAt 0 ∧ t ≠ 0 ∧ (∀ l ∈ J, d.Yc l = t) ∧ d.pD 0 = 0 ∧
    ∃ v : Valuation (d.germField 0) ℤᵐ⁰, IsPlace v ∧ 1 < v (d.coord 0 0) ∧
      1 < v (d.germX 0) ∧ 1 < v (d.coord 0 2 - d.germX 0) ∧ v (d.coord 0 3) ≤ 1)

end QS
