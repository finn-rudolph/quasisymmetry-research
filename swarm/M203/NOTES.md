STATUS 06:55 | now: attacking the open tangency lemma (flow of Z_F near the core) | since last: 04 assembled, check PASS; open: X72 v5 (two-term), tangency of fields to small leaves | next: split the tangency lemma, prove pieces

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
  `field_strength_eq_zero_of_two_term`); pairing: OPEN `cross_field_eq_zero_of_tangent_leaves`
  (smooth Z tangent to arbitrarily small leaves ⇒ Z ∥ B on Γ), then the curved point argument (proved).

## Uses of estimates on small leaves (brief asks to track)
- pressure_critical: `two_rays` on leaves below `min t t₁`; only leaf constancy of p.
- case a = 0: `exists_leaf_near` + continuity of G.
- open lemmas: see docstrings.
