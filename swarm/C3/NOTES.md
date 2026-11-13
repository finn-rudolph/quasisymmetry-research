# C3 NOTES (|B| constant along closed field lines; then: closed lines with B.grad B != 0)

## SUMMARY (00:35, 11-13) -- read this first
RESONANT LANE: CLOSED BY PROOF.
 1. Lemma 1 / Thm 3 (`lemma_resonant_isodynamic.md`, refereed by P1, P2): closed lines + B.grad|B| = 0 =>
    dL = -(L/B^2) dP on the space of lines => isodynamic if grad p != 0; no regular axis.
 2. Theorem B (`theorem_closed_line_symmetric.md`, NOT yet refereed): MHS (grad p = 0 allowed), B.grad|B| = 0,
    closed (or complete) curved lines => each P-leaf is a travelling wave of the vortex-filament equation =>
    leafwise Killing => Euclidean symmetric. Exact sympy steps: `verify_theoremB.py`, `leaf_prolong*.py`,
    `leaf_c1_branch*.py`, `check_linearised_lie.py` (40 digits), `check_screw_pinch.py`. Re-derives Palumbo.
    Local corollary without closed lines when Omega = t.curl t is constant on leaves (vacuum; agrees with C7's
    independent lemma). Jet check at a screw pinch agrees (`iso_screw_extra.py`).
 3. Stacking lemma (`lemma_stacking.md`): leafwise-Killing divergence-free field => k(psi) * Killing.
 4. Tool for C2: J.B = 0 class in filament form (`jb0_leaf.py`).
PIVOT (closed lines, rational iota, B.grad B != 0, regular axis or shell): `closed_line_boozer.md`.
 5. Boozer form (B) <=> MHS + B.grad D = 0, D := -(J.B + C(p))/B^2; the one-system form adds D = D(p).
    New freedom on closed lines: W_s = C' - D(psi, line) (one function of two variables).
 6. NUMERICAL: the weaker local system (two-term only) is still formally rigid at axisymmetric seeds
    (d_TT = d_sym = 4K+8 at N = 10, Solov'ev and iota = 2 seeds; N = 8 is under-prolonged).
 7. NUMERICAL: doubly periodic finite-Fourier maps with closed lines and line-dependent D: only Killing
    solutions so far (`dp_closed.py`, sizes 3 and 4 of J = K = 2, degree 2 in r).
OPEN: exact/nonlinear version of 6 (P1's d_s trick fails here); weakest form (W) at N >= 12; branch
Omega_T != 0 of the isodynamic class with open lines (2 first-order deformations at screw pinches).
No FOUND. Details below in chronological order.

Status (11-12 23:30, third start): resonant lane CLOSED BY PROOF (Lemma 1, Theorem B, stacking lemma; refereed
Lemma 1). PIVOT (orchestrator, 23:25): closed lines, constant rational iota, B.grad B != 0 (zero shear,
non-resonant), regular axis or shell; QS forms (W) < (B) < (S) differ there (C1 sec. 0). See section PIVOT below.
Earlier status: LANE CLOSED BY PROOF, including the force-free survivor.
(1) grad p != 0: resonant QS on nested pressure tori is isodynamic (Lemma 1/Thm 3, `lemma_resonant_isodynamic.md`;
    C1 has an independent Stokes proof).
(2) Any field B = b(phi) t with B.grad|B| = 0, b constant on the surfaces P = const (all isodynamic equilibria and
    all force-free fields with B.grad|B| = 0), with closed lines and kappa != 0: every P-leaf is swept by a rigidly
    moving closed curve (travelling wave of Da Rios/NLS), hence invariant under a Killing field xi_phi; then
    div(curl t + lambda(phi) t) = 0 forces xi_phi = k(phi) xi_0 or coaxial cylinders: Euclidean symmetric.
    Machine-verified steps: `check_linearised_lie.py`, `leaf_prolong*.py`, `verify_theoremB.py`.
    Full proof written: `theorem_closed_line_symmetric.md` (Theorem B). End-to-end exact check of the reduced
    coordinates and h-equations on the screw pinch: `check_screw_pinch.py`.
Next: pivot (non-resonant closed lines, or the leaf method for the provers).

## Reduced equations (derived by hand; agree with the abstract of Schief 2003; linearisation machine-checked)
B = b t, t.grad b = 0  =>  div t = 0, kappa n = grad P / b^2, P = p + b^2/2; b, P, p constant on lines.
Lines are geodesics of the P-surfaces. Coordinates (s, beta, P), B = grad beta x grad P, s = arclength,
gauge r_beta perp t (possible: d_s(r_beta . t) = 0). Then r_beta = -/+ b kappa binormal: with dT = b dbeta at fixed P,
    r_T = r_s x r_ss   (vortex filament eq. = potential Heisenberg spin eq.; each P-surface is a Hasimoto surface)
    r_ss . r_P = 1/b(T,P)^2 =: w   independent of s   (Jacobian condition).
4 equations for 3 unknowns. Freedom P -> Ptilde(P), i.e. B -> f(P) B (Gavrilov), ptilde = int f^2 dP - f^2 b^2/2.
Isodynamic / force-free case: w = w(P); with dphi = dP/b^2 (phi = ln b if force-free) w = 1, and t is a
unit-speed steady Euler flow: div t = 0, (t.grad)t = grad phi. So "isodynamic" <=> "unit-speed Euler flow".
r_P = alpha t + beta n + gamma binormal with kappa beta = w, alpha = w s + alpha0(T), and Omega := t.curl t = -alpha0'(T)
(constant along lines since [curl t, t] = 0).
Linearised LIE in the Frenet frame (CHECKED to 40 digits on the Hasimoto soliton, `check_linearised_lie.py`):
    alpha_s = kappa beta
    alpha_T = -2 kappa tau beta - kappa gamma_s + kappa_s gamma
    beta_T  = -gamma_ss - 2 tau beta_s - tau_s beta + (kappa_ss/kappa) gamma
    gamma_T = beta_ss + kappa^2 beta - (kappa_ss/kappa) beta - 2 tau gamma_s - tau_s gamma
With beta = w/kappa, gamma = kappa h (sympy, `verify_theoremB.py` (i)):
    h_s = -(w_T s + alpha0' + 2 w tau)/kappa^2,   h_T + 2 tau h_s = w [1 - 2 kappa_ss/kappa^3 + 2 kappa_s^2/kappa^4].
Cross-differentiation (sympy) = LEAF CONSTRAINT, an exact s-derivative:
    d_s [ w G - 2 Omega tau + 2 w_T s tau + w_TT s^2/4 - Omega_T s/2 ] = 0,
    G := kappa^2/2 + 2 tau^2 + 2 (kappa_s/kappa)^2.
Isodynamic (w = 1):  G - 2 Omega tau - Omega_T s/2 = c(T) on every line.

## Done
1. LEMMA 1 / THEOREM 3 (proved, `lemma_resonant_isodynamic.md`): closed lines + B.grad b = 0 =>
   dL = -(L/b^2) dP on the space of lines => b = b(P), p = p(P): isodynamic where grad p != 0; b L = const if
   grad p = 0. Nested pressure tori + B.grad b = 0 => isodynamic; no regular axis possible.
   Remark: axisymmetric members of the class are isodynamic anyway.
2. Literature: Schief, J. Plasma Phys. 69 (2003) 465 abstract confirms the reduction (constrained potential
   Heisenberg spin eq. + Jacobian condition; Palumbo retrieved). Nothing found on non-symmetric members.
3. LEAF ANALYSIS for w = 1 (isodynamic / force-free), closed lines of length L, kappa > 0:
   a. periodicity in s of the leaf constraint => Omega_T = 0 (Omega = Omega(phi)).
   b. Galilean frame y = tau - Omega/2: G~ = kappa^2/2 + 2y^2 + 2x^2 = c(T), x = kappa_s/kappa.
      Identity (sympy, `verify_theoremB.py` (ii)): G_T = D_s W + 4 y G_s,
      W = -2Gy - 4y(x^2+y^2) + 4(y x_s - x y_s). So c'(T) = D_s W, and closed lines => c' = 0.
   c. With c' = 0 the constraint and its T-derivative (K1, K2 in `leaf_prolong.py`) are closed under the flow
      (K3 = 0 identically) and (`verify_theoremB.py` (iii)) v := 2y + y_s/x and n := x_s + x^2 - y^2 + kappa^2/2 + v y
      are constant in s (n = c/2), kappa_T = -v kappa_s, y_T = -v y_s: TRAVELLING WAVE. So first and second
      fundamental forms of the leaf are invariant under d_T + v d_s: by Bonnet the leaf and t on it are invariant
      under a Euclidean Killing field xi_phi = r_T + v_lab r_s = curl t + lambda(phi) t on the leaf.
   d. c' != 0 (open lines only): K3 gives x1 = X1(x0,y), then R9(x0,y) = 0; D_s R9 has no common factor with R9
      for generic constants and for c'' = 2c'^2/c only the factor kappa^2 (`leaf_prolong3.py`, `leaf_prolong4.py`).
      Not needed for closed lines. Not a proof for all constants.
   e. Stacking (by hand): X := curl t + lambda(phi) t equals xi_phi = a(phi) + b(phi) x r on each leaf;
      div X = 0 => xi'_phi is tangent to the leaf. Either xi' || xi on a phi-interval (then xi_phi = k(phi) xi_0 and
      [xi_0, t] = 0: Euclidean symmetry), or the leaf is tangent to two independent Killing fields: plane (kappa = 0,
      excluded), sphere (great circles intersect, excluded), circular cylinder (lines are circles; |grad phi| = 1/R
      constant on the leaf => parallel surfaces => coaxial => t = e_theta, symmetric).
   Side remarks: (i) the same works for ergodic lines on compact leaves with kappa >= kmin > 0 (boundedness instead
   of periodicity), which re-derives Palumbo's "isodynamic tori are axisymmetric"; (ii) self-similar LIE solutions
   kappa = a/sqrt(T), tau = s/(2T) satisfy the general leaf constraint with w = T^-1 or T^-2: local members of the
   Schief class with b varying across lines on a P-surface (open lines; not checked further).

4. STACKING LEMMA (proved, `lemma_stacking.md`): X divergence-free, tangent to a foliation, equal to a Killing
   field xi_c on each leaf => xi'_c tangent to the leaf => X = k(psi) xi_0 unless leaves are planes/spheres/
   cylinders (never for compact tori). For QS: enough to prove L_u I = L_u II = 0 on each flux surface.

5. OPEN LINES, branch Omega_T = 0 (always the case for vacuum, where Omega = 0, and for force-free with mu = mu(|B|)):
   c' = 0 ALWAYS, also locally. Exact algebra: with c1 = 1 (scaling), Res_y(R9, D_s R9) at x0 = 1/2, 2/3, 1 has
   only the common factors c, c2, c c2 - 2; on these lines gcd(R9, D_s R9) = 1, x0^2+y^2, kappa^4 (no real
   component with kappa != 0); the remaining degree-24 factors have a common zero only at c = 0
   (`leaf_c1_branch.py`, `leaf_c1_branch2.py`, outputs in the .txt files). Hence (x, y) would be constant,
   which gives c' = 0. So every such leaf is a travelling wave => leafwise Killing => (stacking) symmetric.
   Corollary (local, no closed lines needed): a vacuum field with B.grad|B| = 0 and curved lines is Euclidean
   symmetric (type A) or a screw pinch (type B cylinders; spheres carry no divergence-free geodesic field).
6. Branch Omega_T != 0 (open lines, non-vacuum): first prolongation step only (`iso_open_prolong.py`: K2 gives
   x3 on a 5D phase space). NOT finished (expression swell; low value). But it is empty for COMPLETE lines:
   the constraint reads Q := kappa^2 + 4x^2 + 4y^2 = 2c~(T) + Omega_T s, and Q > 0 cannot be affine and
   non-constant on a whole line. So on any compact domain with B tangent to the boundary Omega_T = 0.
   Neat form of the leaf equations: zeta := 1/kappa^2 + i h satisfies
   zeta_T + Omega zeta_s = i (zeta_ss - zeta_s^2/Re zeta + 1),  |zeta_s|^2 + Re zeta = Q (Re zeta)^2.

7. J.B = 0 CLASS IN FILAMENT FORM (for C2; hand-derived geometry, sympy for the rest: `jb0_leaf.py`, pickle
   `jb0_leaf.pkl` with h_l, h_s, constraint). Coordinates (l, s, p): l = arclength on B-lines (geodesics of the
   flux surface, J-lines are l = const), x_s = u = -J, |B| = b(l,p).  B^flat = b dl + A dp, A_l = 1/b + b_p.
       x_l = t,  x_s = f kappa bn,  1/f = Lambda = (b_l A - 1 - b b_p)/b,
       x_p = a t + beta n + gamma bn,  a = A/b (a_l = -1/(b f)),  beta = -1/(b f kappa),  gamma = f kappa h.
   Inhomogeneous Da Rios (K = f kappa): kappa_s = -2K_l tau - K tau_l, tau_s = ((K_ll - K tau^2)/kappa)_l + kappa K_l
   (= inhomogeneous Heisenberg chain S_s = (f S x S_l)_l, integrable only for f linear in l).
   Conserved: oint f kappa^2 dl.  Stacking: h_l = 2 tau/(b K^2), h_s = Phi(kappa, tau; b, f, a, f_p) (in the script),
   so the leaf constraint is a conservation law  d_s[2 tau/(b K^2)] = d_l Phi; its b,f = const limit is
   d_l[kappa^2/2 + 2 tau^2 + 2(kappa_l/kappa)^2] = 0 (the resonant constraint, check passed).
   Symmetric <=> kappa_s = tau_s = 0. NOT pursued further: the local problem is not rigid (secular mode of the
   report), so a proof needs s-periodicity; unknown coefficient functions make the prolongation heavy.

8. NUMERICAL (float64 ranks, jets; `iso_screw_rigidity.py`, outputs iso_screw_rigidity_*.txt): first-order
   ISODYNAMIC deformations of screw-pinch seeds (curved lines): d_iso = 2K+8 against 2K+6 for the span of
   helically symmetric ones (8 pitches), K = 2..7, identical for N = 8, 9, 10 and for two seeds (uniform
   current; non-uniform current and shear). So there are exactly 2 extra first-order isodynamic deformations
   that are not symmetric. Not identified. Consistent with Theorem B only if they have Omega_T != 0 (the open
   local branch, item 6) or are obstructed at second order. They cannot survive on complete lines.
   UPDATE 00:30 (`iso_screw_extra.py`, iso_screw_extra_N8.txt): G := (curl t).grad(t.curl t) (zero iff Omega is
   constant on the leaves, i.e. branch I). dG restricted to the kernel of the linearised isodynamic system has
   rank exactly 2 (singular values 0.57, 0.31, then 1e-11). So the 2 extra deformations are exactly the
   directions that switch on Omega_T, and every first-order isodynamic deformation with delta Omega_T = 0 is
   symmetric: consistent with Theorem B / branch I at a non-vacuum seed, and branch II (Omega_T != 0, open
   lines only) is non-empty at first order (2-dimensional). Whether it integrates to exact local non-symmetric
   isodynamic equilibria with curved lines is OPEN (cannot exist on complete lines).

## Dead ends
- Non-isodynamic resonant QS with grad p != 0 (solid torus or shell): dead (Lemma 1).
- Force-free / isodynamic resonant QS with closed lines: Euclidean symmetric (item 3). Smooth non-analytic
  gluing of type-A and type-B phi-intervals still gives one common Killing field (argument sketched; the
  write-up states the analytic case and the single-type case as the theorem).
- First symbolic check script was too slow (sympy subs on the soliton); replaced by lambdify + mpmath.

## Next
1. (done 22:40) Theorem B written; verify_theoremB.txt, check_screw_pinch.txt saved.
2. Tell C7: force-free with B.grad|B| = 0 and closed lines is done (symmetric); vacuum sub-case included.
3. (23:20) Open-line classification: branch Omega_T = 0 done (item 5); branch Omega_T != 0 left open locally
   (item 6), not needed on compact domains.
4. Pivot options: (a) non-resonant closed-line QS (rational iota, B.grad B != 0); (b) apply the leaf/length
   method to general closed-line QS; (c) open-line Schief class (not toroidal, low value).

## PIVOT (from 23:30): closed lines, rational iota, B.grad B != 0
Setting (C1 `zero_axis_rigidity.md` sec. 0): closed-line coords X(rho,theta,zeta), B = lam(rho) X_theta,
E = |X_theta|^2. (W): E = E(rho, theta + H(rho,zeta)); (B) Boozer = (W) + C = u.B a flux function;
(S) one-system = (B) + D flux function. The provers' tools assume (S). Target: (B) around a regular axis or in
a shell, without Euclidean symmetry; or a proof that (B) [or (W)] forces symmetry.
(work log below)

P1. Key observation (hand): for an equilibrium, Boozer QS (B) <=> two-term form with C(p) <=> MHS + B.grad D = 0
    with D := -(J.B + C(p))/B^2. The one-system form (S) adds (B x grad p).grad D = 0. So (S) is a strictly
    stronger LOCAL system; the earlier rigidity counts and P1's Theorem A are for (S). In adapted coordinates
    (psi,s,t), u = d_s, B = d_t: g_tt = b(psi,t), g_st = C(psi), g_psi,t = W with W_t = b_psi + 1,
    W_s = C' - D(psi,s); periodicity of u-orbits (period S_u) gives mean_s D = (C S_u)'/S_u. In Boozer language
    the freedom is the homogeneous part K_h(psi, theta - iota phi) of B_psi, allowed only on closed lines.
P2. NUMERICAL (float64 jets, `two_term_rigidity.py`, outputs two_term_rigidity_*.txt): first-order deformations
    of the generic Solov'ev seed in the WEAKER system TT = {div B = 0, J x B = grad psi, two-term with C(psi)}:
    N = 8: d_TT = 4K+17 (under-prolonged); N = 10: d_TT = d_sym = 4K+8 for K = 2..8 (gaps 1e-3 vs 1e-8).
    So the standard Boozer/two-term QS is formally rigid at this seed WITHOUT assuming D = D(psi): the closed-line
    loophole for (B) is closed at first order near generic axisymmetric seeds. Next: seed iota=2 (closed lines),
    and the weakest form (W) = triple product.
P3. NUMERICAL: TT at the closed-line seed 'iota2' (Landreman iota=2), N = 10: d_TT = d_sym = 4K+8, K = 2..8
    (two_term_rigidity_iota2_N10.txt). Weakest form (W) = MHS + triple product at Solov'ev, N = 10:
    d_W - d_sym = 6,8,8,8,9,9 for K = 2..7 with unclean gaps (weak_rigidity_solovev_N10.txt): under-prolonged
    (second-order equation), INCONCLUSIVE; (W) is not the target definition, not pursued (needs N >= 12, > 6 GB).
P4. Running (23:55): `dp_closed.py` = C5's doubly periodic finite-Fourier solver with closed lines (tau = 0,
    B = omega(r) x_c) and the weaker Boozer condition W = Wbar(r,c) + omega(r,s) (only mixed (s,c) modes of
    W = x_r.bh vanish). C5's enumeration imposed W_s = 0 (one-system form), so its 'all Killing' result does not
    cover closed-line Boozer QS. Output dpc_J2K2_n2_s3.txt (+ _log.txt). Columns: nconv, nonk (Killing defect
    > 1e-6), nws (# solutions with s-dependent W, i.e. genuinely outside the one-system form).
    ASK posted to C5/P1/P2 to rerun their tools with the extra unknown omega(psi, line).
P5. (00:15) dp_closed.py, J=K=2, Taylor degree 2 in r, size-3 mode subsets, 6 LM starts each: 120 subsets,
    2 with solutions ({(0,2),(1,+-1)}, {(0,2),(2,+-1)}), 10 converged solutions, ALL Killing (defect < 1e-6),
    none with s-dependent W. Size 4 running (dpc_J2K2_n2_s4.txt). Write-up of the pivot so far:
    `closed_line_boozer.md` (characterisation (B) <=> B.grad D = 0, adapted coordinates, evidence table).
P6. (00:50) dp_closed.py size-4 subsets (J=K=2, degree 2 in r, 6 starts): 263 subsets, 12 with solutions,
    62 converged solutions, ALL Killing, none with s-dependent W (dpc_J2K2_n2_s4.txt). Sizes 3+4 together:
    383 subsets, 72 solutions, 0 non-Killing. Size 5 not run (C5 is running its own closed-line relaxation).
P7. P1 (bulletin 23:42) confirms P2 above in exact arithmetic mod p and for the weak form too: at the generic
    Solov'ev seed, with C and D free per line, the s-dependent first-order deformations are only relabellings
    zeta = alpha(psi) u (needs N >= 9). Nonlinear class (c) remains open: v = d_s(solution) solves the
    linearisation only with a coefficient variation dW0 = omega_s(psi, s0) (inhomogeneous); a mean-zero gauge
    for omega is not a jet condition. Idea not carried out: count the relabelling orbit L_{alpha(psi)u} g,
    which has one more dimension at a non-symmetric solution than at a symmetric one.
FINAL STATE: no job running. Hand-back at 00:55.
