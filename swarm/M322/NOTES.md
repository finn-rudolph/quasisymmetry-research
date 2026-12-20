STATUS 14:48 | now: profile_row_middle | since last: meridian_closure PROVED (axioms propext, choice, Quot.sound; J1 meridian_curve made public) | next: L0 + Step A + B decomposition

# M322 notes

## Plan
* meridian_closure: expose J1's meridian curve (x' = 2q, q' = c'(x), z' = -U, bounded z) as a public
  lemma in `IsodynamicJoinGeometry.lean`; planar_arc + planar_close give an arc t₁ < t₂ from a to b with
  z(t₁) = z(t₂); on the arc θ(t) = arccos((2x - a - b)/(b - a)) has θ' = -|P|√(x - x₀); change of
  variables (`integral_comp_mul_deriv''`) turns ∫ U(x(t)) dt = z(t₁) - z(t₂) = 0 into closureIntegral = 0.
* profile_row_middle: split into the pointwise algebra (B.2, B.3, proved) and the geometric 1-jet facts
  (L0, A) as named lemmas.
