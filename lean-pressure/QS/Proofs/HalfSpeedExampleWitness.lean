module

public import QS.Statements.ParticularPlaces_witness
import QS.Proofs.HalfSpeedExample
import QS.Proofs.HalfSpeedExamplePlaces

namespace QS.HalfSpeedExample

open PressurePlace
open scoped WithZero

/-- First clause of ParticularPlaces_witness. The same data as in the
second clause of 22 give both signs at k = 0 in the germ field of the turn. -/
public theorem places :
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
        HasLimit v₄ (k ^ 2 * x) (-Complex.I * n) := by
  obtain ⟨d, A, w, hr, ha, hm, hp, h5, hc, _, hg⟩ := halfSpeed
  have alg := conicAlgebraic hr hc (Set.mem_univ 0)
  exact ⟨d, hr, ha, hm, hp, h5, hg, alg,
    fourPlaces isPreconnected_univ hr hm ha hc (Set.mem_univ 0) alg⟩

end QS.HalfSpeedExample
