STATUS 07:04 | now: 05 reduced to H1a (ρ) and H1b (extension); slice theorem H2 proved | since last: glue + slice proved, check PASS | next: decompose H1b (V = K/A, smooth A, flow) and prove what is elementary

# M208 notes

Target: `QS.CoreActionExtension.proof` in `lean-pressure/QS/Proofs/CoreActionExtension.lean`.

## Plan (route)

Open lemmas (named, `sorry`), everything else proved from them:

- **H1a** `CoreAction.exists_core_ratio_primitive` — smooth ρ on an open N ⊇ Γ with
  dρ = (a/A)(s) ds on N \ Γ (X162 §2 para 2; REVIEW 2a bullet 2).
- **H1b** `CoreAction.exists_core_extension` — the *given* action, generator and primitive
  (ε = 1) extend smoothly to U with a free 2π action and a primitive (X162 §2 para 3: V, |M| = 1,
  return map, A smooth). ε = 1 loses nothing: reversal is smooth.
- **H2** slice theorem — PROVED as `CoreAction.exists_orbitProduct'` in `CoreActionSlice.lean`
  (IFT at (0,0) via a complement L of K x, compactness of the orbit, freeness).

Glue (proved here):
- sign: A₀ = B·K' constant on Γ and nonzero; flip (Φ(-v), -K, -Ψ) when negative (ρ unchanged).
- regular data of the new triple from congruence on U\Γ + M202's `IsRegularAngularAction.reverse`.
- invariances on U by density of U\Γ (M203 `dense_compl_core`) and continuity.
- dΨ' = 0 on Γ by M203 `fderiv_eq_zero_of_leafwise`; then B × K' = 0, K' = (A₀/F₀) B.
- orbit = Γ by ODE uniqueness (M198 `eqOn_Ioo_of_ode`) against the reparametrized axis.
- curvature > 0 everywhere: transport ∇F ≠ 0 from a curved point by the action.
- products: H2 inside N ∩ {A > 0}; ρ normalized; trajectory clause from freeness + invariance of A.
