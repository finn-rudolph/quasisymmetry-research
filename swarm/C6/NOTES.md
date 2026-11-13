# C6 NOTES (flat metric first)

Status (11-13 08:25, second instance): Lemmas 1, 2, 2b (first instance) + Lemma 3a, 3b (Branch B, shift
s-independent, dead locally: J·B = 0 fully; C ≠ 0 in the main case a n b_t ≠ 0). General case (U_s ≠ 0 and shift_s ≠ 0)
OPEN, also for J·B = 0 (compact NLS form + one constraint, R9). Read the SUMMARY at the end of this file first.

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

## R6 (23:25) — J·B = 0: explicit first hidden constraint Q; the problem is 2D on each flux surface
For C = D = 0 the tt-component of the II-evolution equation contains no ψ-derivative of the unknowns
(II_tt = (√(Ub)/2) n(ψ,t) is a profile function), so it is a constraint on every flux surface
(`check_Q_C0.py`, symbolic):

    Q:  n_ψ − βn_t − 2β_t n + n(n−P)/b + n α_s − n l/(2U) = (3/2) U α_t² + (2/√(Ub)) D_tD_t (Ub)^{-1/2}

(β = W/b, n = 2P + b_ψ − βb_t, P = p'(ψ), D_tD_t f = f_tt − (b_t/2b) f_t). Together with
    Gauss:      l n − U²α_t² = 4K_G,   K_G = −U_tt/(2Ub) + b_tU_t/(4Ub²) + U_t²/(4U²b)
    Codazzi 2:  (U²α_t)_t = ½ n U_s                      (da Rios curvature law of the binormal flow)
    Codazzi 1:  l_t + (b_t/2b) l − (Uα_t)_s − n U_t/(2b) = 0
this is 4 PDEs in (s,t) for the 3 unknowns U = |u|², α (shift along u), l (↔ U_ψ), with coefficient
functions of t only (b, β, n, n_ψ). Eliminating l by Gauss: 3 PDEs for (U, α). So for zero parallel current
the whole QS problem is already overdetermined on a single flux surface, in two variables, with
s-independent coefficients (so ∂_s(U,α) solves the linearisation, P1's principle, and Fourier in s applies
to the linearisation about any symmetric surface). Q + Codazzi 2 alone are the intrinsic (curvature,
torsion) dynamics of one field line (3rd order in t, mKdV/NLS-like); Codazzi 1 ∘ Gauss is the coupling to
the neighbouring lines.
Suggested next step (not done, budget): Cartan–Kuranishi / rank computation on this 2D system (cheap: two
independent variables), or Fourier-mode ODE analysis on the torus as in Lemma 2.
For C ≠ 0 the analogous Q needs elimination of β_ψ between the tt and st evolution equations (not done).

## Summary of C6 status at 23:25
- LEMMA 1 normal form (verified, refereed by P2). LEMMA 2 (tori, any C): U_s = 0 ⇒ Killing. LEMMA 2b (local,
  J·B = 0): U_s = 0 ⇒ Killing. Structure: binormal-type flow x_s = u with profile coefficients; explicit II
  formulas; evolution identity; explicit Q for J·B = 0.
- No candidate solution. Every s-dependent branch examined is dead; the general case U_s ≠ 0 is open here
  (P1 has exact local rigidity near generic Solov'ev seeds).
- Untouched ideas: Branch B (β_s = 0 ⟺ [u, ∇ψ/|∇ψ|²] = 0); local Branch A for C ≠ 0; 2D analysis of the
  J·B = 0 surface system above; s-averaged metric ḡ (u Killing for ḡ, det ḡ ≥ 1) as a source of inequalities.

# ===== Second C6 instance (started 23:25) =====
Plan: (1) Branch B (shift s-independent, [u, N] = 0 with N = ∇ψ/|∇ψ|²; for C ≠ 0, b_t ≠ 0 equivalent to n_s = 0,
normal curvature of field lines u-invariant): one unknown U(ψ,s,t), profile functions α, β, b of (ψ,t), C(ψ).
Metric g = dψ²/Δ + U θu² + 2C θu θB + b θB², θu = ds + α dψ, θB = dt + β dψ, Δ = Ub − C².
(2) explicit hidden constraint Q₁ for C ≠ 0. (3) global inequalities.

## R7 (23:50) — Branch B, single-surface form; Lemma 3 (C = 0 part) proved
- Frame (N,u,B), N = ∇ψ/|∇ψ|²: Branch B ⟺ [u,N] = 0; [B,N] = −a u − c B with a = α_t, c = β_t (u-invariant).
  On one surface: I = U ds² + 2C ds dt + b dt², II = (√Δ/2)(l,m,n), l = −N(U), m = aU + cC − C', n = P + aC + cb.
  Five equations for (U,l): Gauss, Cod_a, Cod_b, E_tt, E_st (evolution L_N II = DD N₀ − N₀ II h⁻¹ II); profile
  functions of t: a,b,c,a1 = N(a),c1 = N(c); constants C,C',C'',P,P'. `branchB_surface.py` (validated: each
  equation = ±(√Δ)^k × Riemann component of the 3D metric, exact rational data, 30 digits).
- C = 0 (J·B = 0, α_s = 0), `branchB_C0.py`, `branchB_C0_show.py` (symbolic):
  (i) n U_s = 2(aU²)_t; (ii) U_tt = U_t²/U + (b_t/b)U_t + a²bU³ + κU² + ωU;
  E_st ⇒ R: 2ab²n g² + A₁ g + 6a³b³n U² + A₄₃U + A₄₂ = 0 (g = U_t/U); Cod_b ⇒ R': cubic with U²g-coefficient 16a²b⁴n.
  If U_s ≠ 0 at some t then (U,g) takes infinitely many values on V(R)∩V(R'), so R, R' share a component; R is a
  real ellipse-type conic (A₂A₄₄ = 12a⁴b⁵n² > 0), irreducible or two complex lines g = ±i√(3b)|a|U + μ; R ∤ R'
  (R' has U²g, no g³, no U³). Either way U takes one value: U_s = 0. (a = 0 ⇒ U_s = 0 by (i); n ≡ 0 excluded as
  in Lemma 2b.) Then Lemma 2b ⇒ Killing. LOCAL.

## R8 (00:10) — Branch B with C ≠ 0: structure found, all-profile proof NOT finished
- `branchB_rel.py`: with l from Cod_a (needs C b_t ≠ 0), E_tt → U_tt, E_st → U_st, and no equation contains U_ss.
- First-order relations at fixed t, all linear in U_s: R1 = (b·Gauss − E_tt)/Δ (symbolic, 112 terms, `branchB_R1.py`;
  leading part n U_s = 4aUU_t + 2a_tU² as for C = 0; U_s-coefficient = −2b²n²Δ² + 2C²b b_t², U_t²-coefficient −2Cb²b_t),
  R2 (Cod_b), R4 (D_t R1 with U_st, U_tt inserted). Eliminating U_s: T(U,U_t) (from R2) and T4(U,U_t) (from R4),
  both cubic in U_t. `branchB_T.py` (random rational profile jets, exact): Newton polygons
  T: U_t³, U_t²U³, U_tU⁴, U⁷; T4: U_t³U, U_t²U⁴, U_tU⁵, U⁸ (branches at U = ∞: one U_t ~ cU³, a pair U_t² ~ γU⁴);
  gcd(T,T4) = 1, Res_{U_t}(T,T4) has degree 22 in U. So for generic profile jets U takes finitely many values
  (U_s = 0), but this generic statement is weak (generic profiles admit no solution at all, cf. P1 Theorem A).
- To finish (all profiles): show symbolically that the edge coefficients (c and γ) of T and T4 differ whenever
  a n b_t C ≠ 0; then no common branch at U = ∞, no common factor containing U_t, U_s = 0. Then sub-cases a ≡ 0 etc.
  Coefficients needed: [U_t³], [U_t²U³], [U⁷] of T and [U_t³U], [U_t²U⁴], [U⁸] of T4 as polynomials in profile jets.
- Symbolic edge coefficients (`branchB_Tsym.py`, `branchB_edges.py`, exact): T (2283 terms) and T4 (4288 terms) have
  the SAME branches at U = ∞ to leading order: pair U_t² = −3a²b U⁴ (non-real) and one real branch
  U_t = −(a b² n/(C b_t)) U³ (n = P + aC + cb); T4_top = (b n/b_t) T_top. So leading forms do not separate them; a
  common real factor could be the linear one (large branch) or a quadratic with compact real locus. All-profile
  proof for C ≠ 0 therefore needs subleading Puiseux terms (profile conditions order by order) — NOT done.
  Status Branch B: C = 0 proved (Lemma 3a); C ≠ 0: U_s = 0 unless the profile jets lie in the proper algebraic set
  {Res_{U_t}(T,T4) ≡ 0} at every (ψ,t) (exact at random rational jets; weak statement).
- 07:25 switch (ORCH request): J·B = 0 general branch (U_s ≠ 0, α_s ≠ 0), C2's open step.

## R9 (07:50) — J·B = 0, general branch (U_s ≠ 0, α_s ≠ 0): compact exact form, verified; tower NOT closed
Variables on one flux surface: l = arclength on B-lines, r = |u|, ρ = ln r, R = r², w = II(ê_s,ê_l) (= torsion of the
B-lines, they are geodesics; = Uα_t/2), profile functions of l: λ = n/(2√b) (line curvature κ = λ r), σ = b^{-1/2},
κ₁ = n_ψ − βn_t − 2β_t n + n(n−P)/b; s₁ = σ'/σ, λ₁ = λ'/λ, μ = σ/√λ, y = ρ − ½ ln σ = ln(r b^{1/4}).
`jb0_nls.py` (symbolic, from Gauss, Codazzi and Q of R6):
  (I)   λ R_s = 2 (R w)_l                         i.e. ρ_s = (w_l + 2ρ_l w)/λ
  (II') w_s = ∂_l[(w² − ρ_ll − ρ_l²)/λ] − λ R ρ_l
  (Q)   (2λ/σ) α_s = [8w² − 4ρ_ll − 4 s₁ρ_l + 2σ''/σ]/R − κ₁,     α_l = 2σ w/R
  K₀ := ∂_l α_s − ∂_s α_l = 0  ⟺  ∂_l[ μ(w² + ρ_l² − s₁ρ_l) + (μλ²/4) R ] = (μ/2)(k R + c₀),
        k = ¼(κ₁' + (s₁ − λ₁)κ₁), c₀ = −½(s₁ − λ₁)(s₁' + s₁²) − ½(s₁' + s₁²)'   (= C2's (3); C3's leaf constraint if b_l = 0)
  Jacobian form (on K₀): (λR/σ) ∂(y,α)/∂(s,l) = (λ₁/2 + s₁)(w² + ρ_l² − s₁ρ_l) + ¼(κ₁ − λ²)R_l + (k/2 − s₁κ₁/4)R + c₂(l),
        c₂ = (−λσσ''' + 2λσ'σ'' + λ'σσ'')/(4λσ²). Both sides vanish for symmetric solutions (α_s = 0 gauge).
- (I),(II') are the inhomogeneous NLS  i ψ_s = ψ_ll/λ(l) + (λ(l)/2)|ψ|²ψ  for ψ = r·exp(i∫w dl) (Hasimoto form of the
  flow x_s = (κ/λ) binormal); Hamiltonian for the symplectic weight λ dl; conserved ∫λ|ψ|² dl. K₀ is one extra ODE
  constraint along the line; the s-tower K_j = D_s^j K₀ must hold.
- Why the resultant argument of Lemma 3a does not transfer cheaply (all checked by counting, not by computation):
  (i) K₀ fixes w_l, K₁ is 4th order in ρ: phase space R⁵ at each l (as C2); K₂ needs ρ⁽⁶⁾, i.e. two l-derivatives of
  the 4th-order ODE; ≥ 5 algebraic relations on R⁵ with symbolic profile jets are needed: far beyond sympy here.
  (ii) the top-weight (frozen-coefficient) system has travelling-wave solutions with U_s ≠ 0 (C3's class b_l = 0),
  so no leading-form/definiteness argument can work; the obstruction sits in the terms with profile derivatives.
  (iii) with the profile functions (σ, λ, κ₁) unknown, K₂ can be solved for a new profile derivative; genuine
  constraints start at K₃. A Taylor-jet test of the single-surface system becomes overdetermined only at l-degree
  ≈ 35–40 (each s-order costs 3 l-orders), so low-order jet searches (N ≤ 10) cannot decide it.
  (iv) propagation across surfaces: Q is the tt-evolution equation; N(Q) contains N(α_s), which is known only
  through ∂_t, so the first local N-constraint is 5th order in U: also needs one l-derivative of K₁.
- Torus identities tried (no result): degree-zero identities ∫∫ G(y,α) dy∧dα = 0 with the first-order Jacobian
  expression; ⟨Rα_s⟩ = −⟨R_sα⟩. None isolates the s-dependence (all hold trivially for symmetric solutions).
- State: general J·B = 0 branch OPEN. Proved sub-branches: U_s = 0 (Lemma 2b), α_s = 0 (Lemma 3a), planar lines
  (C2), b_l = 0 (C3). Next step for a successor with a real CAS (Maple/Singular, differential elimination):
  rank the system {(I),(II'),K₀} ∪ {N-constraint} with unknown profile; or prove K₁ ∧ K₂ ∧ N-constraint ⇒ R_s = 0.

## R10 (08:15) — Lemma 3b: Branch B dead for C ≠ 0 in the main case (a n C b_t ≠ 0), local, proved
`lemma3_branchB.md` (second half). Idea: hypothetical orbit curve Γ at fixed (ψ,t) must have a branch at U = ∞;
Newton polygon of T (symbolic vertex coefficients) allows only U_t ~ c*U³ or U_t² ~ −3a²bU⁴; contact conditions
(U_st = G'S from the s-flow, U_tt = G_UG + G_t from t) inserted in e_st (p = 3) resp. cod_b (p = 2) give nonzero
top weighted forms −14a³b⁷n/(C b_t) and 8ab³b_t c²: contradiction. Scripts `branchB_branches.py`,
`branchB_branches2.py` (exact). Open sub-cases: a ≡ 0 (`branchB_a0.py`: branches p = 2 and 3/2, more genericity
conditions), n ≡ 0. The same "branch at infinity + contact condition" method is the cheap way to treat
overdetermined first-order relation systems here; for the general J·B = 0 branch it fails at leading order
because the frozen system has travelling waves (R9).

- a ≡ 0 sub-case of Lemma 3b (`branchB_a0.py 2,2 3/2,3/2`): branch p = 2 excluded by e_st (top form −2C²b²b_t c²);
  the pair U_t² ~ γU³ has vanishing top forms in e_st, e_tt, cod_b: needs the next order. Open.

## SUMMARY of the second instance (11-13 08:25)
Proved (complete written proofs, exact CAS identities):
- Lemma 3a (`lemma3_branchB.md`; refereed and accepted by P1): J·B = 0 and [u, ∇ψ/|∇ψ|²] = 0 ⇒ u Killing (local).
- Lemma 3b (same file; not yet refereed): C ≠ 0, b_t ≠ 0, α_t ≠ 0, n ≠ 0 and [u, ∇ψ/|∇ψ|²] = 0 ⇒ u Killing (local).
  Method: at fixed (ψ,t) the orbit s ↦ (U,U_s,U_t) lies on an algebraic curve; branches at U = ∞ from the Newton
  polygon of T = Res_{U_s}(R1,R2); contact conditions contradict e_st / cod_b at top weighted order.
Tools: `branchB_surface.py` (single-surface Branch-B system, validated against the Riemann tensor), `jets2.py`,
`jb0_nls.py` (general J·B = 0 surface system in NLS form, verified).
Negative / open:
- Branch B sub-cases a ≡ 0 (pair branch p = 3/2 undecided) and n ≡ 0.
- General J·B = 0 branch (C2's open step): NOT closed. Reasons in R9. No candidate solution.
- General C ≠ 0 case: untouched beyond the first instance (explicit Q₁ not derived; P1's Theorem A covers
  neighbourhoods of generic symmetric seeds).
Combined picture: with strain S = σ₁(q̂q̂ − n̂n̂) + σ₂ sym(n̂q̂) of the symmetry field, a non-symmetric QS equilibrium
needs σ₁ ≢ 0 (Lemma 2, tori; Lemma 2b local for J·B = 0) AND σ₂ ≢ 0 (Lemma 3a/3b, local, main case).
Next steps, by value: (1) referee Lemma 3b (step 4, the t-contact condition, is the delicate one);
(2) J·B = 0: K₁, K₂ and the first N-constraint with a differential-elimination CAS, unknown profile included;
(3) the 'branch at infinity + contact' method on any other sub-branch that yields ≥ 2 first-order relations at
fixed (ψ,t) (e.g. n_s = 0 without α_s = 0 does not exist for C ≠ 0; try 'm_s = 0' or 'l_s = 0': II partly u-invariant).
