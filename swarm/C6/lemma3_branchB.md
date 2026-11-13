# Lemma 3 (Branch B): shift independent of the symmetry coordinate

Setting (Lemma 1, `normal_form.md`): quasisymmetric equilibrium, ∇p ≠ 0, adapted coordinates (ψ,s,t), u = ∂_s,
B = ∂_t, normalised label; metric entries g_ss = U, g_st = C(ψ), g_tt = b(ψ,t), g_ψs = V, g_ψt = W(ψ,t),
W_t = b_ψ + P, P = p'(ψ). Shift: x_ψ = n̂/√Δ + α u + β B, Δ = Ub − C² = |∇ψ|², i.e. N := ∇ψ/|∇ψ|² = ∂_ψ − α∂_s − β∂_t.

**Branch B** := α_s = β_s = 0, equivalently [u, N] = 0 (the u-flow maps normal lines of the flux surfaces to
normal lines, with the natural parameter ψ). For C ≠ 0, b_t ≠ 0 this is the same as n_s = 0 (normal curvature of
the field lines is u-invariant), because n = 2P + b_ψ − βb_t and αC + βb = W. For C = 0, β = W/b is always
s-independent and Branch B is α_s = 0. In Branch B: U_s = 0 ⟹ the whole metric is s-independent ⟹ u Killing.

## Single-surface form
Frame (N, u, B): [u,B] = [u,N] = 0, [B,N] = −a u − c B, a := α_t, c := β_t (functions of (ψ,t)).
g(N,N) = 1/Δ, g(u,u) = U, g(u,B) = C, g(B,B) = b, N ⟂ u, B. Second fundamental form of the flux surface
II = −(√Δ/2) L_N g |_{tangent} = (√Δ/2)(l, m, n):

    l = −N(U),   m = aU + cC − C',   n = P + aC + cb  (= 2P + N(b)).

Flatness = Gauss, Cod_a, Cod_b on each surface + evolution L_N II = Hess N₀ − N₀ II h⁻¹ II (N₀ = Δ^{-1/2}); its tt
and st components (E_tt, E_st) contain N-derivatives only of profile functions and of U (through l), because
N(m) = N(a)U − a l + …, N(n) = profile. So Gauss, Cod_a, Cod_b, E_tt, E_st are five PDEs in (s,t) for the two
unknowns U, l with coefficients depending on t only (a, b, c, N(a), N(c) and the constants C, C', C'', P, P').
Script `branchB_surface.py` builds them and checks each against the Riemann tensor of the 3D metric (exact).

## Lemma 3a (C ≡ 0, i.e. J·B = 0; local)
*Hypotheses:* QS equilibrium of class C⁴ on an open set, ∇p ≠ 0, J·B ≡ 0, field lines not straight on any open
set, and [u, ∇ψ/|∇ψ|²] = 0 (α_s = 0). *Conclusion:* u is a Killing field (Euclidean symmetry), locally.

*Proof.* (`branchB_C0.py`, `branchB_C0_show.py`, exact symbolic.) With C = C' = 0:
(i) Cod_a:  n U_s = 2 (a U²)_t.
(ii) Gauss gives l = (a²U² + 4K_G)/n; inserted in E_tt:  U_tt = U_t²/U + (b_t/b) U_t + a² b U³ + κ U² + ω U
     (κ, ω profile functions).
(iii) E_st, with l, U_s, U_st = D_t(i), U_tt eliminated, is U·R = 0 with, for g := U_t/U,
      R = 2ab²n g² + A₁ g + 6a³b³n U² + A₄₃ U + A₄₂   (A_i profile functions of t).
(iv) Cod_b, reduced in the same way, is U·R' = 0 with R' a cubic in (U,g) containing 16a²b⁴n U²g, no g³, no U³.
Fix (ψ,t) with a n ≠ 0 and suppose U_s ≠ 0 there. Then s ↦ (U, g) takes infinitely many values in the real
algebraic set {R = 0} ∩ {R' = 0}. The conic R has A₂A₄₄ = 12 a⁴b⁵n² > 0 and no Ug term, so its real locus is an
ellipse, a point or empty. A point or the empty set cannot contain infinitely many points. An ellipse is
irreducible, so by Bézout R divides R': R' = (λ + μU + νg)R; the g³ coefficient gives ν = 0, the U³ coefficient
gives μ = 0, and then R' = λR has no U²g term, contradicting 16a²b⁴n ≠ 0. Hence U_s = 0 wherever a n ≠ 0.
Where a = 0 on an open set, (i) gives U_s = 0 (n ≠ 0). n ≡ 0 on an open set means the field lines (geodesics of
the flux surfaces for C = 0) have zero normal curvature, i.e. are straight: excluded. So U_s = 0 on a dense open
set, hence everywhere, and the metric does not depend on s. ∎
