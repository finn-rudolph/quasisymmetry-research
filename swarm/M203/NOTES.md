STATUS 06:30 | now: 04 PROVED sorry-free (axioms propext/choice/Quot.sound only); check PASS | since last: straight arcs of the axis by integral curves of Z_F (M198 flows), pairing lemma made independent of G, X72 v5 in potential form G = k(s) Z_F s | next: tidy, record observations, write result.md

# M203 notes

Lane: prove frozen companion 04 `QS.AxialStrength` in `lean-pressure/QS/Proofs/AxialStrength.lean`.
Helper modules `lean-pressure/QS/Proofs/AxialStrength*.lean`, namespace `QS.Axial`.
No INBOX so far.

## Proof tree (06:30, all sorry-free)

- `AxialStrength.proof` = `field_strength_eq_zero_on_axis` (G = B·∇F = 0 on Γ)
  + `hasAxialStrength_of_field_strength_eq_zero` + `pairing_eventually_ne_zero`.
- `AxialStrengthLeaves`: frontier of `inside t` ⊆ leaf; two rays; leaves near every core
  point (Γᶜ dense, Sard-type lemma of Mathlib); `fderiv_eq_zero_of_leafwise` (dp = 0 on Γ).
- `AxialStrengthAxis`: constancy along the axis orbit, B·∇p = 0, DT(B) = |B| c,
  c = DB B / F where G = 0, ∇F = 2 DB B where dp = 0, a closed field line has a curved point,
  Z_F ∦ B at curved points.
- `AxialStrengthCurve`: closed curve values equal ⇒ parameters differ by kL; tangent cone
  `|⟨y - x₀, e⟩| ≤ ε|y - x₀|` near x₀ on Γ for e ⊥ B(x₀).
- `AxialStrengthTangent`: maximum principle with φ = ⟨w, y-x₀⟩ - M|y-x₀|² on a small
  tangent leaf in a ball; Lagrange multipliers (Mathlib `exists_multipliers_of_hasStrictFDerivAt_1d`).
  Replaces the Z_F-flow argument of X162 §2. Two-sign version `exists_leaf_fderiv_pos`.
- `AxialStrengthCore`: undivided identity A G + a Z_F s = 0; regularity; axial data from G = 0;
  `field_strength_eq_zero_of_potential_curved` (G = k(s) Z_F s ⇒ G = 0 at curved points, two-sign
  maximum principle); `pairing_eventually_ne_zero` (A ≠ 0 on small leaves, independent of G: tangency
  lemma + curved point + `cross_drift_field_ne_zero`).
- `AxialStrengthFlow`: with A ≠ 0 below t₀, G = k(s) Z_F s, k = -a/A, R = ∫ k, ρ = R∘s, Z_F ρ = G.
  `potential_cauchy`: integral curve of Z_F from a curved point leaves Γ at once (tangent cone),
  R∘s Lipschitz along it, its labels fill an end of I (IVT) ⇒ R Cauchy at the core end.
  `field_strength_eq_zero_of_potential_straight`: at a straight point Z_F = 0 on the arc; curves from
  nearby points stay near x₀ for time τ (continuous dependence + compactness), avoid Γ (backward
  uniqueness at rest points), ρ changes by τ G(c) ≈ τ G(x₀) but R varies by < τ|G(x₀)|/2 there.
  No coarea, divergence theorem or leaf measure (route departure from X72).

## Uses of estimates on small leaves (brief asks to track)
- pressure_critical: `two_rays` on leaves below `min t t₁`; only leaf constancy of p.
- pairing: tangency lemma uses `eventually_disjoint_inside` + `exists_leaf_near`.
- curved points: `exists_leaf_fderiv_pos` on leaves below min(t₂, t₃, t₁).
- straight points / Cauchy: `inside t` is a neighbourhood of Γ (filling `enclosed`), so small
  neighbourhoods of core points have labels ≤ t'; no estimate on leaves beyond this.
