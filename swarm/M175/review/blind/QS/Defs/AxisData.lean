module

public import QS.Defs.Frames
public import QS.Defs.FieldFunctions
public import QS.Defs.TStarChart

@[expose] public section

namespace QS

open TStar

noncomputable section

structure IsAxisArc (γ : ℝ → E3) (B : E3 → E3) (σ : ℝ → E3) (I : Set ℝ) : Prop where
  mem_range : ∀ s ∈ I, σ s ∈ Set.range γ
  hasDerivAt : ∀ s ∈ I, HasDerivAt σ (B (σ s)) s
  norm_B : ∀ s ∈ I, ‖B (σ s)‖ = 1

def quadrupole (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (s : ℝ) : ℂ :=
  ⟨(inner ℝ (fderiv ℝ B (σ s) (e₁ s)) (e₁ s) - inner ℝ (fderiv ℝ B (σ s) (e₂ s)) (e₂ s)) / 4,
    (inner ℝ (fderiv ℝ B (σ s) (e₁ s)) (e₂ s) + inner ℝ (fderiv ℝ B (σ s) (e₂ s)) (e₁ s)) / 4⟩

def axisG (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (s : ℝ) : ℂ :=
  deriv (complexCurvature σ e₁ e₂) s
    + 2 * (starRingEnd ℂ) (complexCurvature σ e₁ e₂ s) * quadrupole B σ e₁ e₂ s

def chartPoint (K Kb g Q Qb Q₁ Qb₁ Q₂ Qb₂ : ℂ) : Coord → ℂ
  | .t => 1 / (K * Kb)
  | .c => Q * Kb / K
  | .d => Qb * K / Kb
  | .a => g / K
  | .u => Q₁ / Q
  | .v => Qb₁ / Qb
  | .eta => (Q₂ / Q - Qb₂ / Qb) / 2

def frameQuotient (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (s : ℝ) : Coord → ℂ :=
  chartPoint (complexCurvature σ e₁ e₂ s) ((starRingEnd ℂ) (complexCurvature σ e₁ e₂ s)) (axisG B σ e₁ e₂ s)
    (quadrupole B σ e₁ e₂ s) ((starRingEnd ℂ) (quadrupole B σ e₁ e₂ s))
    (deriv (quadrupole B σ e₁ e₂) s) ((starRingEnd ℂ) (deriv (quadrupole B σ e₁ e₂) s))
    (deriv (deriv (quadrupole B σ e₁ e₂)) s) ((starRingEnd ℂ) (deriv (deriv (quadrupole B σ e₁ e₂)) s))

def IsChartPoint (φ : ChartRing →ₐ[ℂ] ℂ) (p : Coord → ℂ) : Prop := ∀ i, φ (coord i) = p i

end

end QS
