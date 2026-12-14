STATUS 07:12 | now: 05 open only in H1a (ρ), H1b-core (smooth A, |M|=1), H1b-psi (label-function extension) | since last: H1b reduced; V, K', extended action (M198 flows) proved; check PASS | next: attack H1b-psi or H1a; result.md

# M208 notes

Target: `QS.CoreActionExtension.proof` in `lean-pressure/QS/Proofs/CoreActionExtension.lean`.

## Plan (route)

Open lemmas (named, `sorry`), everything else proved from them:

- **H1a** `CoreAction.exists_core_ratio_primitive` — smooth ρ on an open N ⊇ Γ with
  dρ = (a/A)(s) ds on N \ Γ (X162 §2 para 2; REVIEW 2a bullet 2).
- **H1b** `CoreAction.exists_core_extension` — PROVED in `CoreActionExtend.lean` from:
  - **H1b-core** `exists_core_pairing_extension` (open): Ã smooth near Γ, Ã = A(s) off Γ, and
    2π|Ã| = L·F on Γ (one turn on the axis; |M| = 1).
  - **H1b-psi** `exists_label_function_extension` (open, elementary): f = g(s) smooth off Γ with
    df extending smoothly near Γ extends smoothly.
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
