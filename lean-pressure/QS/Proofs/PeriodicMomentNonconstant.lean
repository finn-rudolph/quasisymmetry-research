module

public import QS.Proofs.PeriodicMomentIdentities

/-! Companion 10 for a nonconstant forcing polynomial, `(p₁, p₂, p₃) ≠ 0`
(X156/rigidity §§2–5, local rigidity). -/

namespace QS

/-- X156/rigidity §§2–5 (graph 68049543, first assertion), used on the whole line: a
nonconstant forcing polynomial excludes motion. Open: the source proof bounds the
transcendence degree of the differential field of germs (§2), excludes algebraically
independent shear and curvature by Puiseux expansions (§3), shows that `S` has no pole on the
compact algebraic curve (§4) and excludes the remaining mixed arc and other directions (§5). -/
public theorem IsPeriodicMomentSolution.rigid_of_nonconst
    {L E g lam C α β p₀ p₁ p₂ p₃ : ℝ} {w x y m : ℝ → ℝ}
    (h : IsPeriodicMomentSolution L E g lam C α β p₀ p₁ p₂ p₃ w x y m)
    (hp : ¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0)) : ∀ s, x s = 0 ∧ y s = 0 := sorry

end QS
