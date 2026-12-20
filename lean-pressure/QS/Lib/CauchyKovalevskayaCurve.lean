module

public import QS.Lib.CauchyKovalevskaya

/-! Reduction of Δψ = H(y,ψ,∇ψ) along an embedded analytic plane curve to the periodic
normal form. All Euclidean dot products and squared lengths are written in coordinates. -/

@[expose] public section

namespace QS.CK

open Filter Topology

noncomputable section

/-- Position, value and Cartesian gradient. -/
abbrev PlaneArgs := (ℝ × ℝ) × ℝ × (ℝ × ℝ)

def lengthSq (v : ℝ × ℝ) : ℝ := v.1 ^ 2 + v.2 ^ 2

/-- A regular closed analytic curve with a chosen analytic unit normal. -/
structure NormalCurve (L : ℝ) (γ ν : ℝ → ℝ × ℝ) : Prop where
  period_pos : 0 < L
  periodic : Function.Periodic γ L
  analytic : ∀ s, AnalyticAt ℝ γ s
  regular : ∀ s, 0 < lengthSq (deriv γ s)
  embedded : ∀ s r, γ s = γ r → ∃ k : ℤ, s - r = (k : ℝ) * L
  normal_periodic : Function.Periodic ν L
  normal_analytic : ∀ s, AnalyticAt ℝ ν s
  unit : ∀ s, lengthSq (ν s) = 1
  orthogonal : ∀ s, (deriv γ s).1 * (ν s).1 + (deriv γ s).2 * (ν s).2 = 0

/-- Normal displacement t at parameter s. -/
def tube (γ ν : ℝ → ℝ × ℝ) (q : ℝ × ℝ) := γ q.2 + q.1 • ν q.2

/-- Tangent vector Xₛ at fixed t for X = tube γ ν. -/
def tangent (γ ν : ℝ → ℝ × ℝ) (q : ℝ × ℝ) := deriv γ q.2 + q.1 • deriv ν q.2

/-- The diagonal metric coefficient w = Xₛ · Xₛ. -/
def weight (γ ν : ℝ → ℝ × ℝ) (q : ℝ × ℝ) := lengthSq (tangent γ ν q)

/-- Right side for uₜₜ, where u = ψ ∘ X. In the metric diag(1,w) the Laplacian is
uₜₜ + wₜ uₜ/(2w) + uₛₛ/w − wₛ uₛ/(2w²). -/
def normalRHS (γ ν : ℝ → ℝ × ℝ) (H : PlaneArgs → ℝ) (a : Args) : ℝ :=
  let q := a.1
  let w := weight γ ν
  let p := a.2.2.1
  let grad := p.1 • ν q.2 + (p.2 / w q) • tangent γ ν q
  H (tube γ ν q, a.2.1, grad) - d₁ w q * p.1 / (2 * w q) - a.2.2.2.2 / w q +
    d₂ w q * p.2 / (2 * w q ^ 2)

/-- Analytic data on the curve. Only the resulting initial Cartesian jets enter H. -/
structure CurveData (L : ℝ) (γ ν : ℝ → ℝ × ℝ) (H : PlaneArgs → ℝ) (g h : ℝ → ℝ) : Prop where
  curve : NormalCurve L γ ν
  g_periodic : Function.Periodic g L
  h_periodic : Function.Periodic h L
  g_analytic : ∀ s, AnalyticAt ℝ g s
  h_analytic : ∀ s, AnalyticAt ℝ h s
  H_analytic : ∀ s, AnalyticAt ℝ H (γ s, g s,
    h s • ν s + (deriv g s / lengthSq (deriv γ s)) • deriv γ s)

/-- Cartesian problem on an open neighbourhood of the whole curve. -/
structure CurveSolution (γ ν : ℝ → ℝ × ℝ) (H : PlaneArgs → ℝ) (g h : ℝ → ℝ)
    (U : Set (ℝ × ℝ)) (ψ : ℝ × ℝ → ℝ) : Prop where
  isOpen : IsOpen U
  contains : Set.range γ ⊆ U
  analytic : AnalyticOnNhd ℝ ψ U
  equation : ∀ y ∈ U, d₁ (d₁ ψ) y + d₂ (d₂ ψ) y = H (y, ψ y, (d₁ ψ y, d₂ ψ y))
  value : ∀ s, ψ (γ s) = g s
  normal : ∀ s, fderiv ℝ ψ (γ s) (ν s) = h s

/-- For comparison with a solution constructed only along an open arc. -/
def CurveSolutionAt (γ ν : ℝ → ℝ × ℝ) (H : PlaneArgs → ℝ) (g h : ℝ → ℝ)
    (s : ℝ) (φ : ℝ × ℝ → ℝ) : Prop :=
  AnalyticAt ℝ φ (γ s) ∧
  (∀ᶠ y in 𝓝 (γ s), d₁ (d₁ φ) y + d₂ (d₂ φ) y = H (y, φ y, (d₁ φ y, d₂ φ y))) ∧
  ∀ᶠ r in 𝓝 s, φ (γ r) = g r ∧ fderiv ℝ φ (γ r) (ν r) = h r

end

/-- Normal coordinates for the second-order Cauchy problem, as used in M186
review/shell.md (lines 22–30) and X317 REVIEW §4. The normal coefficient is one.
The transformed data satisfy CK. A periodic solution descends on a thinner tube.
The last two clauses transfer germ uniqueness to Cartesian coordinates on an arc. -/
theorem normalCoordinates {L : ℝ} {γ ν : ℝ → ℝ × ℝ} {H : PlaneArgs → ℝ} {g h : ℝ → ℝ}
    (data : CurveData L γ ν H g h) :
    Data L (normalRHS γ ν H) g h ∧
    (∀ δ u, Solution (normalRHS γ ν H) g h δ u → PeriodicOnStrip L δ u →
      ∃ ε ∈ Set.Ioc 0 δ, (∀ q ∈ strip ε, 0 < weight γ ν q) ∧
        ∃ ψ, CurveSolution γ ν H g h (tube γ ν '' strip ε) ψ ∧
          Set.EqOn (ψ ∘ tube γ ν) u (strip ε)) ∧
    (∀ s φ, CurveSolutionAt γ ν H g h s φ →
      SolutionAt (normalRHS γ ν H) g h s (φ ∘ tube γ ν)) ∧
    ∀ s, Filter.map (tube γ ν) (𝓝 (0, s)) = 𝓝 (γ s) := sorry

end QS.CK
