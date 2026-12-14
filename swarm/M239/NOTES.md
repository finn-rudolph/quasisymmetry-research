STATUS 16:50 | now: done, result.md written | since last: check.sh PASS on da85ff8 (43: sorry only via 41; 44: via 41, 42), no warnings | next: nothing; optional polish only

## Plan (route for 43, conditional on the rotation of 41)

Given an angular filling and o, e (‖e‖ = 1) with `IsRotationSymmetry U Γ B s I o e`, any μ with
curl B = μ B on U satisfies μ = L ∘ s on V = U \ Γ with L smooth on I. Steps:

1. μ' := ⟨curl B, B⟩ / |B|² is smooth on U and equals μ on U (B ≠ 0).
2. div curl B = 0 and div(μ' B) = dμ'(B) + μ' div B give dμ'(B) = 0 on U.
3. Rotation: B ∘ T_v = Q_v ∘ B on U, chain rule, Q_v preserves ⟨,⟩ and ×, so curl B(T_v x) = Q_v curl B(x),
   μ'(T_v x) = μ'(x); differentiate at v = 0: dμ'(K) = 0 with K = e × (x − o). Leaves invariant gives
   s ∘ T_v = s on V and ds(K) = 0.
4. Where B × K ≠ 0: ∇μ', ∇s ⊥ B, K, so ∇μ' × ∇s = 0.
   On an open set where B × K = 0 and K ≠ 0: ⟨B,e⟩ = ⟨B,x−o⟩ = 0 there; differentiate; curl identity gives
   ⟨curl B, K⟩ = 0, so μ' = 0 there (zero-speed / resonant band). By contradiction, F = ∇μ' × ∇s = 0 on all of V
   (boundaries of resonant bands included by continuity).
5. On each leaf, the joint chart X (C¹, range = leaf) gives d(μ' ∘ X) = 0, so μ' is constant on the leaf.
6. L t := μ'(invFunOn s V t); smooth at each t₀ ∈ I by the 1-D inverse function theorem along x₀ + τ ∇s(x₀).

No use of force balance, pressure or the primitive phase. 43 depends on 41 only through the rotation.

## Files (lean-pressure/QS/Proofs/)

- `ProfileForceFreeRotation.lean`: Rodrigues algebra (inner and cross preserved for ‖e‖ = 1), rotL, derivatives,
  `fderiv_generator_eq_zero`.
- `ProfileForceFreeCurl.lean`: `mult B = ⟨curl B,B⟩/|B|²`, `mult_eq`, `contDiffOn_mult`, `fderiv_mult_field` (div curl),
  `fderiv_field_rotate`, `inner_curl_rotate`, `mult_rotate`, `inner_curl_self_eq_zero` (azimuthal open set).
- `ProfileForceFreeLeaf.lean`: `cross_gradient_eq_zero` (density/contradiction), `eq_on_chart`, `contDiffOn_profile` (IFT).
- `ProfileForceFreeAssembly.lean`: `of_rotation`, `ForceFreeProfile_of_angularRigidity`.
- `ForceFreeProfile.lean`: proof := implication applied to `AngularRigidity.proof`.
- `PressureRigidity.lean`: `PressureRigidity_of` (41, 42, 43 explicit) applied to the three proofs.

Circularity: M237's AngularRigidity proof (branch M237, 925ccba) imports no 43 file.
