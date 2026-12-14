module

public import QS.Defs.CurvaturePlaces

@[expose] public section

namespace QS

open scoped WithZero
open PressurePlace

/-- The half-speed test in statements/ParticularPlaces.md, X31 C and X87 controls.
One field has a pole, a finite nonzero place and both signs at curvature zeros. -/
def ParticularPlaces_witness : Prop :=
  ∃ d : PressureData, d.RegularOn Set.univ ∧ d.AnalyticOn Set.univ ∧
    d.MovesOn Set.univ ∧ d.ParticularThrough Set.univ 3 ∧ Pressure.P5 d Set.univ ∧
    (∀ l, 0 < d.Gc l) ∧ d.LowerAlgebraicAt 0 ∧
    let k := d.coord 0 0
    let x := d.germX 0
    let n := (d.profiles.n : ℂ)
    ∃ v₁ v₂ v₃ v₄ : Valuation (d.germField 0) ℤᵐ⁰,
      IsPlace v₁ ∧ IsPlace v₂ ∧ IsPlace v₃ ∧ IsPlace v₄ ∧
      1 < v₁ k ∧ v₂ k = 1 ∧ v₃ k < 1 ∧ v₄ k < 1 ∧
      HasLimit v₃ (k ^ 2 * x) (Complex.I * n) ∧
      HasLimit v₄ (k ^ 2 * x) (-Complex.I * n)

end QS
