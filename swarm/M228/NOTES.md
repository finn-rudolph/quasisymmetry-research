STATUS 13:21 | now: full check.sh of lean-pressure | since last: all four open lemmas proved (meridian_*, rotChart_*); 06, 07 witnesses use only the 3 standard axioms (#print axioms) | next: check.sh, result.md
# M228 notes

Done (commits 3d2ec26, 9096c3c):
- `CoreControlInverse`: smooth inverse of an injective smooth map of ℝ×ℝ with bijective derivative (Mathlib IFT,
  `HasStrictFDerivAt.localInverse_unique`).
- `CoreControlMeridian`: `Axi.exists_meridianChart`. F(p) = (p-c)/√(|p-c|²+b-g) maps the meridian section onto the
  unit disk (reviewer's construction); its inverse is the chart.
- `CoreControlLevel`: `Axi.isLevelRadius`, the smooth periodic polar radius ρ(α) of each level
  (`CoreAction.exists_implicit_root` of M208 + uniqueness on rays).
- `CoreControlLeaf`: `Axi.exists_rotChart`. Chart `frame (φ + G θ) √(m₁(a θ)) 0 (m₂(a θ))`, a = M192's `reparam w`,
  w = -μ(N+1)/N, G θ = βθ - ∫₀^{aθ} μ. Rows (β, β+κ), immersion from `injective_of_boozer` with the toroidal row.
- `CoreExampleControlsGeo`: the four lemmas now one-line applications.

Note: one rebuild of CoreControlLeaf took 840 s wall (45 s user, 4.6 min sys) — machine memory pressure, not Lean.
