# C6 Lemma 2: if the flow of u is an isometry of each flux torus, u is Killing

Notation of `normal_form.md`: coordinates (ψ,s,t), u = ∂_s, B = ∂_t, U = |u|², b = |B|², Δ = Ub − C² = |∇ψ|²,
x_ψ = Δ^{-1/2} n + α u + β B, V = αU + βC, W = αC + βb.

**Hypotheses.** (B,p) a quasisymmetric equilibrium (one-system form) on a toroidal shell foliated by compact
flux tori; |B| not constant on the surfaces; and on an open set of surfaces

    u·∇|∇p| = 0     (⟺ U_s = 0 ⟺ S(X,Y) = 0 for X,Y tangent to the surface ⟺ L_u(induced metric) = 0).

**Claim.** There u = k(ψ) ξ with ξ a Euclidean Killing field. (No non-symmetric solution in the class U_s = 0.)

## Proof

0. *Closed orbits, lattice.* u and B commute, are tangent and independent, so each torus is one orbit of the
   R²-action, torus = R²/Γ in (s,t). b non-constant with u·∇b = 0 gives a closed u-orbit (regular level of b);
   the B-flow carries it to closed u-orbits of the same period, so (T,0) ∈ Γ, Γ = Z(T,0) + Z(s₁,t₁), t₁ ≠ 0.
   Functions of t alone on the torus are t₁-periodic. Choose the label ψ with T constant; then W_s = 0
   (Lemma 1: W(s+T) − W(s) = −T'C and W_s = C' − D is constant in s; if C ≡ 0 use D = 0 from periodicity of W),
   W_t = b_ψ + P, P = dp/dψ, and x_ψ, hence α, β, V, are T-periodic in s.
1. *Second fundamental form.* (L,M,N) = (√Δ/2)(l,m,n), l = 2V_s − U_ψ − αU_s + βU_t, m = V_t − αU_t − D,
   n = 2P + b_ψ − βb_t. With U_s = 0 on an open set of ψ, U_ψ is s-independent too, so the s-dependence of
   (l,m,n) comes only from α, β, constrained by Cα + bβ = W(ψ,t).
2. *Case C ≠ 0.* α = (W − bβ)/C. Differentiate the two Codazzi equations in s and put Λ := Δβ_s. Exact identities
   (`branchA_linear.py`, symbolic):

       (A2)  Λ_tt = (b U_tt/Δ) Λ,            (A1)  (Δ Λ_s)_t = C U_tt Λ.

   Fourier modes Λ = Σ_k φ_k(t) e^{iκ_k s}, κ_k = 2πk/T. For k ≠ 0, (A1) gives iκ(Δφ)' = C U''φ, hence
   (|Δφ|²)' = 0: Δφ = A e^{iθ}, θ' = −C U''/(κΔ). If A ≠ 0, the imaginary part of (A2) gives θ'' = 2θ'Δ'/Δ,
   θ' = c₀Δ², so U'' = −(κc₀/C) Δ³. U is t₁-periodic and Δ > 0, so c₀ = 0, U'' = 0, U constant; the real part
   of (A2) is then (1/Δ)'' = 0, Δ constant, b = (Δ + C²)/U constant on the surface: excluded. So φ_k = 0 for
   k ≠ 0, β_s = φ₀(t)/Δ, and periodicity of β in s gives β_s = 0, then α_s = 0.
3. *Case C ≡ 0 (then D = 0, J·B = 0).* β = W/b is s-independent; put λ := α_s. Exact identities (same script):

       (U² λ_t)_t = 0,        (U² b λ_s)_t = 0.

   For k ≠ 0: φ_k = A_k/(U²b), U²φ_k' = F_k, so (ln U²b)' = −(F_k/A_k) b; integrating over a period (b > 0)
   F_k = 0 and U²b is constant on the surface, α = ã(s) + α₀(t). Then m = Uα_t and n are s-independent and the
   Gauss equation l n − m² = 4K_G with l = 2Uã_s + (s-independent) forces n(t) ã_ss(s) = 0. If ã_ss ≢ 0 then n ≡ 0
   and K_G = −m²/4 ≤ 0 on the whole compact torus, impossible in R³ (there is an elliptic point). So ã_ss = 0,
   ã_s = 0 by periodicity. If U²b is not constant, φ_k = 0 for k ≠ 0 directly. Either way α_s = 0.
4. α_s = β_s = 0 gives V_s = 0; with U_s = 0 and det g = 1 the whole metric is s-independent, so ∂_s = ũ is a
   Killing field of the flat metric, i.e. Euclidean Killing, and u = P(ψ) ũ. ∎

## Remarks

- Purely local version fails to be automatic: the ODEs U'' = −(κc₀/C)Δ³, Δ(1/Δ)'' = c₀²Δ⁴ + b U''/Δ admit
  non-periodic profile pairs (U,b)(t), so *local* (non-toroidal, or open-field-line) pieces with U_s = 0 and
  β_s ≠ 0 are not excluded by the single-surface Codazzi equations; their ψ-evolution was not examined.
- Conservation law behind step 2: ∮ (ΔΛ_s)² ds is independent of t.
- Evidence level: proved; the two pairs of identities are verified symbolically (`branchA_linear.py`), the
  second fundamental form formulas of `normal_form.md` are checked exactly (rational arithmetic, random
  polynomial map) in `check_II.py`.

---

# Lemma 2b (purely local, zero parallel current): U_s = 0 forces a Killing u

**Hypotheses.** Local smooth equilibrium with ∇p ≠ 0, J·B ≡ 0 (C = D = 0; quasisymmetric for free, u = −J),
B·∇|B| ≠ 0, and u·∇|∇p| = 0 (U_s = 0) on an open set. No torus, no periodicity, no closed orbits assumed.

**Claim.** u = q(ψ)·ξ with ξ a Euclidean Killing field.

**Proof.** Here β = W/b, n = 2P + b_ψ − βb_t are s-independent, m = Uα_t, l = 2Uα_s − U_ψ + βU_t, and U, U_ψ, b,
N₀ = (Ub)^{-1/2} are s-independent.
1. Evolution of the second fundamental form (flat ambient space, exact; `check_evolution.py` (a)):
   ∂_ψ II_ij = (L_shift II)_ij + D_iD_jN₀ − N₀ (II h⁻¹ II)_ij. Its tt-component has an s-independent left side
   (II_tt = (√(Ub)/2) n), and ∂_s of the right side equals (3/4)√(Ub) U ∂_s(α_t²) (symbolic, same script (b)).
   Hence α_t α_ts = 0; α_ts vanishes on {α_t ≠ 0} and on the interior of {α_t = 0}, a dense open set, so
   α_ts ≡ 0: α = ã(ψ,s) + a₀(ψ,t).
2. Then m, n, K_G are s-independent and ∂_s of the Gauss equation l n − m² = 4K_G gives 2U n ã_ss = 0.
   If ã_ss ≠ 0 somewhere, n ≡ 0 on an open set of surfaces: the field lines (geodesics of the flux surfaces
   because C = 0) have zero normal curvature, so they are straight. With B = g(ψ,h)∇h (J·B = 0), ∇ψ·∇h = 0 and
   −g g_ψ|∇h|² = p'(ψ), straight orthogonal trajectories make the surfaces h = const parallel, h = H(d), and
   B = ĝ∇d with ĝ = G₀/Q, Q = 1 − 2H₀d + K₀d² (flux conservation along the normals of Σ₀; H₀, K₀ its mean and
   Gauss curvature). ĝ depends only on (ψ,d), so G₀, H₀, K₀ are functions of ψ, and force balance
   ∂_ψ(ĝ²) = −2p'(ψ) for all d reads (G₀²)'Q − 2G₀²Q' = −2p'Q³: the d⁶ and d³ coefficients give K₀ = 0, H₀ = 0.
   Σ₀ is a plane, |B| = G₀(ψ) is constant along the lines, contradicting B·∇|B| ≠ 0. So ã_ss ≡ 0:
   α = k₂(ψ)s + a₀(ψ,t) (a shift of s absorbs the constant).
3. Relabel: s̃ = q(ψ)s, dψ̃ = dψ/q with q'/q = k₂. Then ũ = u/q, x_ψ̃ ∝ x_ψ − k₂ s u, the Jacobian stays 1, and every
   metric coefficient is s̃-independent: ũ is a Killing field of the flat metric. ∎

**Consequence.** The single extra first-order deformation found numerically at poloidal axisymmetric seeds
(secular, ∝ φ²; `src/ppoloidal.py`, `src/jet2d_secular.py`) cannot stay in the class U_s = 0: any exact
non-symmetric J·B = 0 solution, local or global, has u·∇|∇p| ≠ 0 (equivalently, since |u| = 2κ√b/|n₀| for
C = 0, the field-line curvature κ must vary along u).

**Not settled:** the purely local statement for C ≠ 0 (Lemma 2 needs the torus there; the single-surface
equations admit non-periodic profile pairs).
