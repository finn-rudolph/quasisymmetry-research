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

## Lemma 3b (C ≠ 0, main case; local)
*Hypotheses:* QS equilibrium (class C⁴) on an open set, normalised label, Branch B ([u, ∇ψ/|∇ψ|²] = 0), and on that
set C ≠ 0, b_t ≠ 0 (B·∇|B| ≠ 0), a = α_t ≠ 0, n = P + aC + cb ≠ 0 (normal curvature of the field lines ≠ 0).
*Conclusion:* U_s = 0, so u is Killing.  (Open sub-cases: a ≡ 0 or n ≡ 0 on an open set.)

*Proof.* All polynomial identities below are exact (sympy): `branchB_rel.py`, `branchB_R1.py`, `branchB_Tsym.py`,
`branchB_edges.py`, `branchB_branches2.py`.
1. Cod_a gives l (first order in U; needs C b_t ≠ 0). Then E_tt, E_st, Gauss, Cod_b become polynomial relations
   e_tt, e_st, gauss, cod_b in (U, U_s, U_t, U_st, U_tt), linear in U_st, U_tt, with no U_ss; e_tt and e_st have the
   same leading coefficient −2Cb b_t Δ² in U_tt resp. U_st (so U_tt = F2, U_st = F3 rational in (U,U_s,U_t)).
2. R1 := (b·gauss − e_tt)/Δ = ρ₁(U) U_s − 2Cb²b_t U_t² + ρ₃(U)U_t + ρ₄(U), ρ₁ = −2b²n²Δ² + 2C²b b_t² ≢ 0.
   R2 := cod_b with U_st = F3, U_tt = F2. T := Res_{U_s}(R1,R2) ∈ R[U,U_t] is cubic in U_t; its top U-degrees per
   power of U_t are (U_t³: 3, U_t²: 6, U_t: 7, U_t⁰: 10) with leading coefficients 16C²b⁸b_t³n, 16Cab¹⁰b_t²n²,
   (irrelevant), 48Ca³b¹¹b_t²n². Hence (Newton polygon at U = ∞) the three roots U_t(U) of T behave as
   U_t ~ c U^p with either p = 3, c = c* := −a b² n/(C b_t), or p = 2, c² = −3a²b; nothing else.
3. Suppose U_s ≠ 0 at a point; fix (ψ,t) nearby. The orbit s ↦ (U,U_s,U_t) is an infinite subset of the algebraic
   set {R1 = R2 = 0}, which has dimension ≤ 1 (T ≢ 0, ρ₁ ≢ 0); after shrinking the s-interval it lies on one
   irreducible curve Γ, on which U is not constant. Let F(U,U_t) be the irreducible factor of T vanishing on the
   projection of Γ. Since U is a non-constant regular function on Γ, Γ has a branch at U = ∞; along it
   U_t = G(U) ~ c U^p as in step 2 and, from R1, U_s = S(U) ~ c' U^{p+1} with
   c' = 4ac/n (p = 2),  c' = −c(C b_t c − 4ab²n)/(b²n²) (p = 3).
4. Contact conditions. On the orbit dU_t/ds = U_st, so F_U U_s + F_{U_t} F3 = 0 on the orbit, hence on Γ, hence on
   the branch U_st := F3 = G'(U)S(U) ~ p c c' U^{2p}. For t: on an open dense set of t the factorisation type of T
   is locally constant and F depends differentiably on t (its factors are coprime: the three branches are
   distinct); differentiating F(U,U_t;t) = 0 along the solution gives F_U U_t + F_{U_t}F2 + F_t = 0 on Γ, hence on
   the branch U_tt := F2 = G_U G − F_t/F_{U_t} = p c² U^{2p−1}(1 + o(1)) (F_t has its monomials in the Newton
   polygon of F, so F_t/F_{U_t} = O(U^p)).
5. p = 3: insert in e_st (weights U:1, U_t:3, U_s:4, U_st:6): its top weighted form on the branch is
   2Cb b_t c²(C b_t c − 6ab²n)/n², which at c = c* equals −14 a³b⁷n/(C b_t) ≠ 0, while e_st ≡ 0 on Γ. Contradiction.
   (Also e_tt: −4Cb³b_t c² ≠ 0.)
   p = 2: insert in cod_b (weights U:1, U_t:2, U_s:3, U_st:4, U_tt:3): top weighted form 8 a b³ b_t c² ≠ 0 since
   c² = −3a²b ≠ 0, while cod_b ≡ 0 on Γ. Contradiction.
So no branch at infinity exists, U is constant on the orbit: U_s = 0, and in Branch B the metric is then
s-independent. ∎

Remarks. (i) Generic check: at random rational profile jets gcd(T,T4) = 1 and Res_{U_t}(T,T4) has degree 22 in U
(`branchB_T.py`); T4 (from D_t R1) has the same leading branches as T, so the contact conditions are needed.
(ii) Sub-case a ≡ 0 (`branchB_a0.py`): T has branches p = 2 (one) and p = 3/2 (pair) with longer coefficients; not
finished. Sub-case n ≡ 0 not examined.
