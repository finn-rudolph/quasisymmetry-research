module

public import QS.Proofs.FlatFrontierTrackBundle
public import QS.Proofs.FlatFrontierKernelPivot

/-! R. Inputs before iterating either constraint. -/

public section

namespace QS.FrontierRows

open Set FlatCollar FrontierStrip FrontierSeq

theorem primitive_rows (_hC : FlatFrontierEstimates) (_hJ2 : IsodynamicJoinShear)
    {d : FlatCollar} (_hv : d.Valid) (_hj : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n)
    {ε : ℝ} {G : E3 → E3} (_hG : d.IsLevelMap ε G) {k : ℤ × ℤ} (_hk : d.IsComplement k)
    {θ γ : Plane → ℝ} (_hθ : d.IsAngleLift ε G k θ γ) :
    ∃ R I s u, Regular R d ε ∧ Leading R d ε s u ∧ Cancellation R ε ∧ Bounded I d ε ∧
      I.Transports d ε G k θ γ ∧ ReducedBase I R d ε G k θ γ ∧
      (Gain d (d.sigmaMode G) → Gain d (d.sourceMode G) → ∃ N a, 1 < a ∧ FullBase R d G N a) :=
  sorry

end QS.FrontierRows
