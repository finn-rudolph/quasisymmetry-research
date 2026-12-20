module

public import QS.Lib.CauchyKovalevskayaDefs

/-! The two local theorems behind `QS.CauchyKovalevskaya`: existence of an analytic solution
on a box about one initial point, and uniqueness of analytic solution germs there. The
periodic theorem is assembled from them in `QS/Lib/CauchyKovalevskayaGlue.lean`. -/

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

/-- Uniqueness of analytic solution germs at one initial point. F need only be analytic at the
initial jet. The proof (`swarm/M312/proof.md` §3) shows by induction that all time derivatives
of the two solutions agree on the initial line near s, and concludes by analyticity. -/
theorem germUniqueness {F : Args → ℝ} {g h : ℝ → ℝ} {s : ℝ} {u v : ℝ × ℝ → ℝ}
    (hF : AnalyticAt ℝ F (initialJet g h s)) (hu : SolutionAt F g h s u)
    (hv : SolutionAt F g h s v) : u =ᶠ[𝓝 ((0, s) : ℝ × ℝ)] v := sorry

end CK

end QS
