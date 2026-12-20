module

public import QS.Proofs.FlatFrontierRowModel

/-! R. The leading source symbol on the closed semicircle, including its two ends.
The first six normalized homogeneous rows are tested only at zero spectral parameter. -/

@[expose] public section

namespace QS.FrontierRows

open Set FlatCollar FrontierStrip

noncomputable section

def slopeT (d : FlatCollar) (θ γ : Plane → ℝ) (p y : Plane) :=
  p.1 * d.chartT θ y - p.2 * d.chartT γ y

def slopeC (d : FlatCollar) (θ γ : Plane → ℝ) (p y : Plane) :=
  slopeT d θ γ p y - p.2 * d.omega y

def slopeG (d : FlatCollar) (θ γ : Plane → ℝ) (p y : Plane) :=
  d.frame.ℓ (d.base y) ^ 2 *
    ((d.frame.ρ (d.base y) ^ 2)⁻¹ * p.2 ^ 2 + slopeT d θ γ p y ^ 2)

def slopeQ (d : FlatCollar) (y : Plane) :=
  (1 + d.frame.η (d.base y)) / (2 * d.frame.ℓ (d.base y))

def principal (d : FlatCollar) (θ γ : Plane → ℝ) (i : Fin 7) (z : Plane × Plane) : RowV :=
  let α : ℂ := ((-slopeC d θ γ z.1 z.2) ^ i.val * slopeQ d z.2 : ℝ)
  ![α * slopeG d θ γ z.1 z.2,0,α]

end

/-- R in the chart, after six iterations of meridional transport on the reduced constraint.
The pivot assertion is conditional since it alone needs the geometry theorem J1. -/
theorem exists_model (_hC : FlatFrontierEstimates) (_hJ2 : IsodynamicJoinShear)
    {d : FlatCollar} (_hv : d.Valid) (_hjet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n)
    {ε₀ : ℝ} {G : E3 → E3} (_hG : d.IsLevelMap ε₀ G) {k : ℤ × ℤ} (_hk : d.IsComplement k)
    {θ γ : Plane → ℝ} (_hθ : d.IsAngleLift ε₀ G k θ γ) :
    ∃ ε W, Valid W d ε₀ ε G k θ γ ∧ W.lead = principal d θ γ ∧
      (IsodynamicJoinGeometry → Pivot W d) := sorry

end QS.FrontierRows
