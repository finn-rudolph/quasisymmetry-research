STATUS 07:35 | now: 05 open only in H1b-core (smooth A across Γ, |M|=1) | since last: H1a proved (CoreActionRatio: Z_F-drift local extension at a curved point, B-transport, glue); check PASS; committed 1cadde6 | next: analyse H1b-core (return map), split into named lemmas, prove pieces; result.md

# M208 notes

Target: `QS.CoreActionExtension.proof` in `lean-pressure/QS/Proofs/CoreActionExtension.lean`.

## Plan (route)

Open lemmas (named, `sorry`), everything else proved from them:

- **H1a** `CoreAction.exists_core_ratio_primitive` — PROVED in `CoreActionRatio.lean`
  (X162 geometry §2 L66): M203 `action_potential` gives A ≠ 0 near the core, R' = a/A and
  BF = -(a/A)(s)·Z_F s. At a curved axis point Z_F ≠ 0 lies outside the tangent cone of Γ, so its
  flow leaves Γ; g(z) = g(P_t z) + ∫ G along the flow is smooth (M196 parametric integral) and
  equals ρ off a 2-dim sweep (dimH), hence off Γ by continuity. Then the flow of -B carries the
  extension to every axis point, and local extensions glue by limits along Γᶜ.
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
