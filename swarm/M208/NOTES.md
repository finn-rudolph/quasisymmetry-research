STATUS 08:00 | now: 05 open only in H1b-lim `period_tendsto` (period T(y) → T₀ at one point of the orbit, i.e. |M| = 1) | since last: H1b-dyn `exists_smooth_period` proved from it (CoreActionReturn: IFT return time to a plane, transport around the orbit, glue); check PASS | next: attack H1b-lim (section, F-level arcs, monotone return map); result.md by 11:10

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
  - **H1b-core** `exists_core_pairing_extension` — PROVED in `CoreActionPeriod.lean` from
    **H1b-dyn** `exists_smooth_period` (PROVED, CoreActionReturn, from the open H1b-lim): near
    a periodic orbit c (least period T₀) of smooth V with a V-invariant F noncritical somewhere
    on c, if all orbits off c are periodic with continuous least period T and orbits near c stay
    near c, then T extends smoothly with T = T₀ on c. Proof: at x₀ the return time τ(y) to the
    plane y + V(x₀)^⊥ is smooth (IFT, ∂ₜ = |V(x₀)|² > 0); τ = T near x₀ once T → T₀ there
    (uniqueness of the root in a box); T is constant along orbits (least periods agree), so
    the flow transports τ to every point of c; local extensions glue by limits along cᶜ (dense).
    **H1b-lim** `period_tendsto` (OPEN, CoreActionOpen): same hypotheses ⇒ ∃ x₀ ∈ range c,
    T(y) → T₀ as y → x₀ off c (|M| = 1).
    Applied with V = (B+∇ρ×B)/F, orbits t ↦ Φ(t/A(s y)) y, T = 2π|A(s)|, c(t) = γ(t/F₀),
    T₀ = L F₀; sign of A constant near the core (IVT).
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
