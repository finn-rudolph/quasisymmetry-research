module

public import QS.Proofs.FlatFrontierPrincipal

/-! R. Input to the high-mode elimination and fixed-mode tests. -/

public section

namespace QS.FrontierRows

open Set FlatCollar FrontierStrip

/-- R in the chart, after six iterations of meridional transport on the reduced constraint.
The pivot assertion is conditional since it alone needs the geometry theorem J1. -/
theorem exists_model (_hC : FlatFrontierEstimates) (_hJ2 : IsodynamicJoinShear)
    {d : FlatCollar} (_hv : d.Valid) (_hjet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n)
    {ε₀ : ℝ} {G : E3 → E3} (_hG : d.IsLevelMap ε₀ G) {k : ℤ × ℤ} (_hk : d.IsComplement k)
    {θ γ : Plane → ℝ} (_hθ : d.IsAngleLift ε₀ G k θ γ) :
    ∃ ε W, Valid W d ε₀ ε G k θ γ ∧ W.lead = principal d θ γ ∧
      (IsodynamicJoinGeometry → Pivot W d) := sorry

end QS.FrontierRows
