STATUS 07:20 | now: 05 open only in H1a (ρ) and H1b-core (smooth A, |M|=1) | since last: H1b-psi proved in general (CoreActionPrimitive, extension across a C¹ curve); check PASS; committed 8f7b735 | next: study H1a/H1b-core sources; result.md

# M208 notes

Target: `QS.CoreActionExtension.proof` in `lean-pressure/QS/Proofs/CoreActionExtension.lean`.

## Plan (route)

Open lemmas (named, `sorry`), everything else proved from them:

- **H1a** `CoreAction.exists_core_ratio_primitive` — smooth ρ on an open N ⊇ Γ with
  dρ = (a/A)(s) ds on N \ Γ (X162 §2 para 2; REVIEW 2a bullet 2).
- **H1b** `CoreAction.exists_core_extension` — PROVED in `CoreActionExtend.lean` from:
  - **H1b-core** `exists_core_pairing_extension` (open): Ã smooth near Γ, Ã = A(s) off Γ, and
    2π|Ã| = L·F on Γ (one turn on the axis; |M| = 1).
  - **H1b-psi** `exists_label_function_extension` — PROVED in `CoreActionPrimitive.lean`, in
    general (no label hypothesis): f smooth off a closed C¹ curve with df extending smoothly
    extends smoothly. Mean value inequality on segments avoiding the curve (dense, since the bad
    endpoints are the image of a C¹ map of ℝ², Mathlib `dense_compl_range_of_finrank_lt_finrank`),
    then Cauchy limits along the complement, then HasFDerivAt at every point.
  - proved: V = (B + ∇ρ×B)/F smooth, K = A(s)V; K' = ÃV glued with K; action = Φ off Γ and
    reparametrized axis on Γ, smooth by M198 `contDiffOn_infty_of_isFlow`; Ψ' gradient by density.
- H1a restated as ρ = R(s), R' = a/A (source form); dρ form derived (`ratio_fderiv`).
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
