STATUS 07:32 | now: X72 v5 (strength constant on the axis when the speed has no zeros near the core), the last open lemma | since last: pairing part proved by a Lagrange maximum principle (no flows), tangent cone of the axis proved; check PASS | next: try a flow-free route for X72

# M203 notes

Lane: prove frozen companion 04 `QS.AxialStrength` in `lean-pressure/QS/Proofs/AxialStrength.lean`.
Helper modules `lean-pressure/QS/Proofs/AxialStrength*.lean`, namespace `QS.Axial`.

## Proof tree (commit after 06:50)

- `AxialStrength.proof` = `field_strength_eq_zero_on_axis` (G = B·∇F = 0 on Γ)
  + `hasAxialStrength_of_field_strength_eq_zero` (sorry-free) + `pairing_eventually_ne_zero`.
- `AxialStrengthLeaves` (sorry-free): frontier of `inside t` ⊆ leaf; two rays; leaves near every core
  point (Γᶜ dense, Sard-type lemma of Mathlib); `fderiv_eq_zero_of_leafwise` (dp = 0 on Γ).
- `AxialStrengthAxis` (sorry-free): constancy along the axis orbit, B·∇p = 0, DT(B) = |B| c,
  c = DB B / F where G = 0, ∇F = 2 DB B where dp = 0, a closed field line has a curved point.
- `AxialStrengthCore`: undivided identity A G + a Z_F s = 0 (no division); case a has zeros on small
  leaves (proved); case a ≠ 0 below t₁ → X72 v5 with C = -A/a (OPEN:
  `field_strength_eq_zero_of_two_term`); pairing: `cross_field_eq_zero_of_tangent_leaves`
  (PROVED in `AxialStrengthTangent`: continuous Z tangent to arbitrarily small leaves ⇒ Z ∥ B on Γ),
  then the curved point argument (proved).
- `AxialStrengthCurve` (sorry-free): closed curve values equal ⇒ parameters differ by kL; tangent cone
  `|⟨y - x₀, e⟩| ≤ ε|y - x₀|` near x₀ on Γ for e ⊥ B(x₀).
- `AxialStrengthTangent` (sorry-free): maximum principle with φ = ⟨w, y-x₀⟩ - M|y-x₀|² on a small
  tangent leaf in a ball; Lagrange multipliers (Mathlib `exists_multipliers_of_hasStrictFDerivAt_1d`).
  Replaces the Z_F-flow argument of X162 §2.

## Uses of estimates on small leaves (brief asks to track)
- pressure_critical: `two_rays` on leaves below `min t t₁`; only leaf constancy of p.
- case a = 0: `exists_leaf_near` + continuity of G.
- open lemmas: see docstrings.
