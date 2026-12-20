STATUS 15:43 | now: Step A (first_integral_jet_of_flat) scoping, then result | since last: L0 PROVED (IsodynamicJoinShearFlux); first_integral_jet = first_integral_jet_of_flat + L0 | next: roadmap for Step A, final checks, result.md

# M322 notes

## Plan
* meridian_closure: expose J1's meridian curve (x' = 2q, q' = c'(x), z' = -U, bounded z) as a public
  lemma in `IsodynamicJoinGeometry.lean`; planar_arc + planar_close give an arc t₁ < t₂ from a to b with
  z(t₁) = z(t₂); on the arc θ(t) = arccos((2x - a - b)/(b - a)) has θ' = -|P|√(x - x₀); change of
  variables (`integral_comp_mul_deriv''`) turns ∫ U(x(t)) dt = z(t₁) - z(t₂) = 0 into closureIntegral = 0.
* profile_row_middle: split into the pointwise algebra (B.2, B.3, proved) and the geometric 1-jet facts
  (L0, A) as named lemmas.
