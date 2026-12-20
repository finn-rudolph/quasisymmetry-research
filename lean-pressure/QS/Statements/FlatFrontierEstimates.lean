module

public import QS.Defs.FrontierErrors

@[expose] public section

namespace QS

/-- C, M280 proofs/B4.5 §§1–3, X186 §2 (2) [cb833b77].
On each shorter slab the departure controls the fields and sources
with a quadratic rotating mean. The six error rules hold uniformly. -/
def FlatFrontierEstimates : Prop :=
  ∀ d : FlatCollar, d.Valid → (∀ n, HasFluxStrengthJet d.B d.X d.t₀ n) →
    (∀ M : ℕ, ∃ C : ℝ, 0 < C ∧ ∀ τ ∈ Set.Ioc 0 d.ε, d.F τ ≤ C * τ ^ M) ∧
    d.VectorBound 1 d.departure ∧
    d.ScalarBound 1 (d.Ψ - d.mean) ∧ d.VectorBound 1 (d.B - d.star) ∧
    d.ScalarBound 1 (translationSigma d.B d.Z) ∧ d.ScalarBound 1 d.source ∧
    d.ClosureRules ∧
    ∀ γ ∈ Set.Ioo (0 : ℝ) 1, ∃ C : ℝ, 0 < C ∧ ∃ η ∈ Set.Ioc 0 d.ε,
      ∀ τ ∈ Set.Ioc 0 η, ∀ x ∈ d.slab τ, ‖d.rotatingMean x‖ ≤ C * d.F τ ^ (2 - γ)

end QS
