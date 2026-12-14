module

public import QS.Defs.MagneticTime
public import QS.Lib.MagneticTimeTaylor

/-! Lane M210. The analytic core of companion 31: factorial bounds for the time coefficients
`bₙ = (B·∇)ⁿ⁻¹B` of a smooth scalar MHD equilibrium and for their spatial derivatives, uniformly
near each point (S6 lines 628–644; plan, "Magnetic time without Schauder estimates"). -/

public section

namespace QS.MagneticTime

open Metric
open scoped Nat

/-- **Analytic core of 31.** Near every point of `U`, `‖bₙ‖` and `‖D bₙ‖` are at most `C n! ρⁿ`
(`n ≥ 1`), where `bₙ = lieCoeff B n = (B·∇)ⁿ⁻¹B`. Equivalently the Taylor coefficients
`aₙ = bₙ / n!` and `Aₙ = D aₙ` of S6 grow at most exponentially on a ball. -/
theorem lieCoeff_bound {U : Set E3} {B : E3 → E3} {p : E3 → ℝ} (h : IsScalarMHD U B p)
    {x₀ : E3} (hx₀ : x₀ ∈ U) :
    ∃ r C ρ : ℝ, 0 < r ∧ 0 < ρ ∧ ∀ n : ℕ, ∀ y ∈ ball x₀ r,
      ‖lieCoeff B (n + 1) y‖ ≤ C * (n + 1)! * ρ ^ (n + 1) ∧
      ‖fderiv ℝ (lieCoeff B (n + 1)) y‖ ≤ C * (n + 1)! * ρ ^ (n + 1) := sorry

end QS.MagneticTime
