STATUS 14:08 | now: proving QS.CK.normalCoordinates (QS/Lib/CauchyKovalevskayaCurve.lean) | since last: scope change at 13:58 (orchestrator), merged origin/swarm (X320) | next: scratch checks of Mathlib names, then the four clauses

## Task (from the 13:58 orchestrator message)
Prove `QS.CK.normalCoordinates` unchanged. M312 proves `QS.CauchyKovalevskaya`.

## Plan
1. `Data`: periodicity of normalRHS (γ, ν, deriv γ, deriv ν periodic; fderiv of an s-periodic w), analyticity at
   initial jets by composition (AnalyticAt.fderiv, AnalyticAt.deriv, div by w>0).
2. Laplacian identity (forward chain rule): for φ C² at X q, with X = tube, d₁X = ν, d₂X = T,
   Δφ(Xq) = v_tt + w_t v_t/(2w) + v_ss/w − w_s v_s/(2w²), v = φ∘X, and ∇φ = v_t ν + (v_s/w) T.
3. Uniform tube: w>0 and injectivity mod L on strip ε (compactness, sequences, IFT local injectivity).
4. Analytic local inverse: OpenPartialHomeomorph.hasFPowerSeriesAt_symm (as in Mathlib's 1-D analyticAt_localInverse).
5. Clause 4: HasStrictFDerivAt.map_nhds_eq_of_equiv.
