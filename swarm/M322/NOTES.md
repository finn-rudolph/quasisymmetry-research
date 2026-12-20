STATUS 15:54 | now: Step A narrowed; considering A.1 (vertical force balance) | since last: A.3+A.6 proved (first_integral_jet_of_flat from kappa_normal_const); open: kappa_normal_const (A.1–A.5, Xκ constant on join) | next: final checks, result.md

# M322 notes

## Plan
* meridian_closure: expose J1's meridian curve (x' = 2q, q' = c'(x), z' = -U, bounded z) as a public
  lemma in `IsodynamicJoinGeometry.lean`; planar_arc + planar_close give an arc t₁ < t₂ from a to b with
  z(t₁) = z(t₂); on the arc θ(t) = arccos((2x - a - b)/(b - a)) has θ' = -|P|√(x - x₀); change of
  variables (`integral_comp_mul_deriv''`) turns ∫ U(x(t)) dt = z(t₁) - z(t₂) = 0 into closureIntegral = 0.
* profile_row_middle: split into the pointwise algebra (B.2, B.3, proved) and the geometric 1-jet facts
  (L0, A) as named lemmas.

## 15:55 Step A split
* `kappa B Z s o e Q y = f/x + Q(s) x/2` (M286 κ, with P(Ψ) = Q(s)).
* OPEN `kappa_normal_const`: ∃ Q, Q t₀ = P ∧ DifferentiableAt Q t₀ ∧ ∃ K₁, on S₀ ⟨∇κ, G⟩ = K₁ |G|² (A.5: Xκ = K₁).
* PROVED `first_integral_jet_of_flat` from it: A.3 (κ = K on S₀ from J1's ⟨G,∇ρ⟩ = ρU), ∇κ = K₁ w ∇s via
  `gradient_eq_smul_of_const`, A.6 by differentiating x κ = f + Q(s) x²/2 near y. K₁ as is, P₁ = Q'(t₀)/w.
