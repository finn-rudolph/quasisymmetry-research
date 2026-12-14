module

public import QS.Defs.SingularOrbit
public import QS.Defs.NormalJets
public import QS.Defs.Filling

/-! Lane M215, companion 07. A product with nowhere-zero longitudinal speed and square-zero
linearized disk velocity at a critical point of rank at most one. -/

public section

namespace QS.SingularDefect

open Set
open scoped ContDiff

/-- At a critical point of rank at most one there is an orbit product with `q ≠ 0` and
`D(Z/q)(0)² = 0`. -/
theorem nilpotent_product {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ}
    (hF : IsAngularFilling U Γ B p s I) (hX : IsExtendedAngularAction U Γ B s I Φ K Ψ A a)
    {x : E3} (hx : x ∈ U) (hcrit : fderiv ℝ Ψ x = 0) (hrank : primitiveRank Ψ x ≤ 1) :
    HasNilpotentProjection U B Φ K Ψ x := sorry

end QS.SingularDefect
