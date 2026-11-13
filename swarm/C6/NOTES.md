# C6 NOTES (flat metric first)

Status (after restart, 22:25): R1 normal form verified; R2 branch U_s = 0 closed on tori (Lemma 2).
Now R3: general case (U_s ≠ 0): s-derivative of Gauss–Codazzi / full flatness equations, look for a global
(torus) obstruction or an exceptional branch. Sync every 10 min.

## Done
- R1 (LEMMA, posted). Normal form of MISSION.md correct, orientation (p,t,s) right-handed: det g = 1,
  g_tt = b(p,t), g_st = C(p), W = g_pt, W_s = C' − D, W_t = b_p + 1. Coordinate-free: L_u B♭ = (C'−D)dp
  (S B = ½(C'−D)∇p), L_B B♭ = d(p+B²). For u = k(p)ξ, ξ Killing (helical too): D = k(C/k)'. If C ≠ 0 a relabel
  ψ(p) gives W_s = 0 (then W_t = b_ψ + P, P = dp/dψ). If C ≡ 0, D ≠ 0: W unbounded in s, no closed u-orbits.
  Files: `normal_form.md`, `check_normal_form.py/.txt` (50 digits, Solov'ev with F' ≠ 0 and helical).
- Second fundamental form of flux surfaces: (L,M,N) = (√Δ/2)(l,m,n),
  l = 2V_s − U_p − αU_s + βU_t, m = V_t − αU_t − D, n = 2P + b_p − βb_t; Δ = Ub − C² = |∇p|²,
  x_p = n̂/√Δ + αu + βB, α = (bV − CW)/Δ, β = (UW − CV)/Δ. Exact check: `check_II.py`.
  Flatness = Gauss + 2 Codazzi on each surface + evolution ∂_p II = L_shift II + DD N₀ − N₀ II², N₀ = Δ^{-1/2}.
  Shift is algebraic in surface data when C ≠ 0, b_t ≠ 0 (β from n, α from W); m-formula is then an extra
  constraint Q₀ on each surface; its p-derivatives give the tower.
- R2 (Lemma 2, `lemma2_branchA.md`, proved): on compact flux tori with |B| non-constant, U_s = 0 on an open
  set of surfaces (u·∇|∇p| = 0, i.e. u-flow is an intrinsic isometry of the flux surfaces, i.e. strain S
  vanishes on tangent vectors) ⇒ u = k(ψ)·Killing. Key exact identities (`branchA_linear.py`):
  C ≠ 0: Λ := Δβ_s obeys Λ_tt = (bU_tt/Δ)Λ and (ΔΛ_s)_t = C U_tt Λ; Fourier in s + periodicity in t kill all
  modes. C = 0 = D: λ := α_s obeys (U²λ_t)_t = 0, (U²bλ_s)_t = 0; exceptional case U²b = const killed by
  Gauss + "compact surface has an elliptic point". Local (non-periodic) exotic profiles NOT excluded.
- Useful parametrisation (also P1): g = (B♭)²/b + |ds + τ dp|²/(√b Im τ), τ = α + i√b/Δ ∈ upper half plane,
  B♭ = W dp + C ds + b dt s-independent in the normalised label. Killing iff τ_s = 0.

## Dead ends
- Brute-force differential elimination of the U_s = 0 single-surface system with generic profile jets
  (`branchA_elim.py`): expressions explode (R1 cubic in β_t, thousands of terms). Replaced by the linear
  s-derivative trick above. Do not print these expressions.

## Next
- R3: general case. Ideas: (i) L_u of Gauss–Codazzi is linear in (U_s, β_s, l_s) with s-dependent
  coefficients; look for conservation laws / integral identities on the torus; (ii) strain picture:
  S = sym∇ũ has SB = 0, tr S = 0; Lemma 2 says S|_{T(surface)} ≠ 0 is necessary; (iii) full Ricci equations
  in τ-variables, linearise about symmetric solutions mode by mode analytically.

## R3 notes (22:40) — structure, no new theorem yet
- General per-surface count (C ≠ 0, b_t ≠ 0): unknowns (U, β, l)(s,t) [l ↔ U_ψ], Gauss + 2 Codazzi: determined,
  no single-surface rigidity in general. Overdetermination enters via ψ-evolution: N-evolution gives β_ψ,
  M-evolution must agree ⇒ constraint Q (3rd order in U on the surface), then Q_ψ, ... (P1's s-tower).
  Lemma 2 worked because U_s = 0 removes two unknown functions (3 eqs for β alone).
- Strain of ũ in frame (n̂, q̂ = n̂×b̂, b̂): S = σ₁(q̂q̂ − n̂n̂) + σ₂ sym(n̂q̂), σ₁ ∝ U_s, σ₂ ∝ β_s (= −Λ√b/C).
  Branch A = σ₁ ≡ 0 (dead on tori). Branch B = σ₂ ≡ 0 ⟺ [u, ∇ψ/|∇ψ|²] = 0 (not analysed: 2 PDEs for U).
  Also U_s = 0 ⟺ u·∇|J| = 0 (|J|² = U + 2DC + D²b).
- u = ∇p×∇b/(B·∇b) (b = B²), so x_s = 𝒰[x] is an explicit flow of the (ψ,t)-surface s = const:
  x_s = [C (x_ψ×x_t)×x_tt + x_t×x_tt]/(x_t·((x_ψ×x_t)×x_tt)); symmetric solutions = relative equilibria;
  only extra constraint ∂_s(x_ψ·x_t) = 0. For C = 0 this is a binormal-type flow (cf. C3's filament equation).
- C = D = 0 (J·B = 0) in the normal form: β = W/b and n = 2P + b_ψ − βb_t are s-independent; (s,t) orthogonal,
  field lines are geodesics of the flux surfaces (h = U ds² + dτ², τ = ∫√b dt). B = g(ψ,h)∇h with ∇ψ·∇h = 0,
  |∇h|² = −P/(g g_ψ), so: normal flow of surfaces Σ_h (⊥ B) with speed N(ψ,h), ψ transported along normals,
  and the only real condition is "mean curvature of Σ_h constant along ψ-level curves (= u-lines)" plus one
  2-variable relation ∂_ψ[N² e^{2c(ψ) − 4∫HN dh}] = −2P N².
- Local Branch A (non-periodic): not settled; brute force explodes.

## R4 (22:55) — the s-evolution is a binormal-type flow with u-invariant coefficients (derived by hand)
In the normalised label (W_s = 0): u is fixed by u·x_t = C, u·x_tt = 0 (u ⊥ ∇(p + b/2)), u·(x_ψ×x_t) = 1, and
x_ψ·x_t = W, x_ψ·x_tt = W_t − b_ψ/2 = b_ψ/2 + P, x_t·x_tt = b_t/2 are profile functions. Hence, with
n₀ := 2P + b_ψ − (W/b) b_t (profile function of (ψ,t)):

    x_s = u = (2/(b n₀)) [ x_tt × x_t + C ( (b_ψ/2 + P) x_t − (b_t/2) x_ψ ) ].

So a QS equilibrium is a family of curves t ↦ x(ψ,s,t) (the field lines) moving in "time" s by a binormal
flow with coefficient depending only on (ψ,t), plus (for C ≠ 0) a drift along x_t and x_ψ with profile
coefficients; T-periodic in s; symmetric solutions are the relative equilibria (rigid motions).
Constraints to keep: |x_t|² = b (automatic, flow is inextensible), unit Jacobian (automatic),
∂_s(x_ψ·x_t) = 0 (the one genuine extra condition: V_t + C' = 2 u·x_ψt).
- C = 0: pure inhomogeneous binormal flow x_s = (2/(b n₀)) x_tt × x_t, |u| = 2κ√b/|n₀| (κ = field-line
  curvature), geodesic torsion of the line = ±Uα_t/2, and Codazzi 2 is the da Rios curvature law
  U_s = ∓(2/n₀)(U²α_t)_t. Lemma 2 for C = 0 reads: field-line curvature κ constant along u ⇒ symmetric.
- b_t = 0 (C3's lane) gives the homogeneous LIA + tangential drift (Schief).
- Sanity: u·x_t = C[(b_ψ+2P)b − b_t W]/(b n₀) = C. Lagrange identity gives the denominator.

## R5 (23:10) — Lemma 2b (local, J·B = 0): U_s = 0 ⇒ Killing, no torus needed
- File: `lemma2_branchA.md` (second half), checks `check_evolution.py`: (a) evolution identity
  ∂_ψ II = L_shift II + DD N₀ − N₀ II h⁻¹ II exact on a random polynomial map (40 digits, residual 0);
  (b) for C = D = 0, U_s = 0: ∂_s of the tt-evolution equation is (3/4)√(Ub) U ∂_s(α_t²) = 0 (symbolic).
  Then α = ã(s) + a₀(t); Gauss_s gives n ã_ss = 0; n ≡ 0 means straight field lines ⇒ parallel surfaces ⇒ plane
  ⇒ b_t = 0 (excluded); so α = k₂(ψ)s + a₀: pure relabelling ⇒ Killing.
- Open: local version for C ≠ 0 (would need the constraint Q from tt+st evolution; brute force is heavy).
- Open: general case U_s ≠ 0 (P1's s-tower). Branch B (β_s = 0, [u, ∇ψ/|∇ψ|²] = 0) not analysed.
