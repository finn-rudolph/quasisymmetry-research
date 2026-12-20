module

public import QS.Lib.CauchyKovalevskayaDefs

/-! The local existence theorem behind `QS.CauchyKovalevskaya`: an analytic solution on a box
about one initial point. Germ uniqueness is proved in `QS/Lib/CauchyKovalevskayaUnique.lean`;
the periodic theorem is assembled in `QS/Lib/CauchyKovalevskayaGlue.lean`. -/

public section

namespace QS

open Filter Topology

namespace CK

/-- Local Cauchy–Kovalevskaya for uₜₜ = F(t,s,u,uₜ,uₛ,uₜₛ,uₛₛ) about one initial point.
Only analyticity at the point is assumed: of g and h at s₀, and of F at the initial jet.
Source: Dubrovin–Bertola, Istituzioni di Fisica Matematica, Modulo A (2019), §7, Theorem 7.3,
applied to (u, uₛ, uₜ) with data (g, g', h) as in Example 7.2; the majorant proof is in
`swarm/M312/proof.md` §2. -/
theorem localExistence {F : Args → ℝ} {g h : ℝ → ℝ} {s₀ : ℝ}
    (hg : AnalyticAt ℝ g s₀) (hh : AnalyticAt ℝ h s₀) (hF : AnalyticAt ℝ F (initialJet g h s₀)) :
    ∃ ε > 0, ∃ η > 0, ∃ v : ℝ × ℝ → ℝ,
      AnalyticOnNhd ℝ v (Set.Ioo (-ε) ε ×ˢ Set.Ioo (s₀ - η) (s₀ + η)) ∧
      (∀ q ∈ Set.Ioo (-ε) ε ×ˢ Set.Ioo (s₀ - η) (s₀ + η), d₁ (d₁ v) q = F (jet v q)) ∧
      ∀ r ∈ Set.Ioo (s₀ - η) (s₀ + η), v (0, r) = g r ∧ d₁ v (0, r) = h r := sorry

end CK

end QS
