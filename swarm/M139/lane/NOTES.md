STATUS 12:51 | now: direct expansion of (E23g), (E32g), (E11g) at a pole m = s^-k (the relations Z_a, Z_b lose information there): by hand, simple poles with c regular are impossible when dF^dG != 0; writing the exact check poleF.py, then Theorem F in result.md | since last: resumed after the suspension (INBOX read 12:51: one more hour, limit 13:44); result.md unchanged since 11:37, checks passed 11:36 | next: poleF.py, result.md (Theorem F, Fourier corollary sharpened), run_checks.sh, final status before 13:44

## Log
- 08:47 no sympy/pip; wrote lp.py (exact Laurent-polynomial jet algebra), Singular available for factorization.
- 08:51 zero-shift chart for B: hypothesis (L_u g)(u,grad psi)=0 <=> d_chi(b/m)=0 <=> [u,N]=0, N=grad psi/|grad psi|^2.
  metric g = dx^2/F + (m/F)(dx - f dy)^2 + dz^2/m, F(y,z), f(y,z), m(x,y,z). L_u g = (m_x/m)(e2^2 - e3^2).
- frame Ricci (frameB.py), hand forms verified (torusB.py):
  E11 first order; E23 first order; E13: D k = ...; E12: v_y = ...; E33-E22: D v = ... (ODE along B-lines).
  D = d_y + f d_x, v = D r, w = r_y, k = r_z, m = e^{2r}.
- E11,E23 linear in (w,k) -> w = Wn/Delta, k = Kn/Delta, Delta = 2 m^2 q pz^2 - 2 py^2 (q = f^2/F).
  Z_a = Delta^2 E13, Z_b = Delta^2 E12: polynomials in (v,m), cubic in v. Irreducible for generic jets.
- Newton polygon at m -> infinity (needs py pz sz != 0): Z_a roots orders {2,2,<=0}; Z_b roots orders {2,1,1}
  => common factor has v-degree 1 => v = V(m) on the x-circle => m_x = g(m) => m_x = 0.
- degenerate sigma = s_z = 0 <=> [N, B/F] = 0 <=> (chi, xi, psi) triply orthogonal, metric diag(1/F, m/F, 1/m).
  then E12 is LINEAR in n = 1/m: (D n)_Y + p_Y (D n + n_Y) = 0, E23: p_Y n_z - p_z n_Y = -2 n p_Yz.
  mean mode: <n> = nbar(z); p_Y^2 nbar(z) = c(Y)^2; nonzero mode n_k = a(p) nbar; at max of p over Y: a'(p)=0 => a=0.

- 09:46 flatcheck.py: explicit flat Killing example (R^3, chi=phi+h(R,Z)) satisfies Lemma 3-5 exactly. run_checks.sh: ALL CHECKS PASSED.
- 09:50 shells: branch N(F)=0 also excluded by Newton polygons (checkB part 4) -> Theorem B'.
- 09:53 general chart with c = c0 + t e^{-p}/m (beta' = t alpha, u(t)=0): Z_a, Z_b again polynomial in (v,m); t=0 reproduces Lemma 5 data.
- 09:58 for t != 0 the m->infinity edge polynomials q_a, q_b are coprime (t q_b - (2Tt mu+5t^2+3) q_a = 12 T mu): no common root -> Theorem C, local.
- 10:02 flatcheckC.py exact on flat Killing example; all checks pass.
- 10:07 Theorem C: branch N_t(F)=0 also coprime (q_a', q_b'); only sigma_t=0 left open for t != 0.
- 10:14 cubic strain curve c0 + tE/m + c2/m^2 + c3/m^3 (constant t): upper edges identical to Theorem C (checkD.py).

- 10:22 angleD_sym.py 2 done (82368/124332 terms); checkD.py 2 True -> Theorem D (Section 3.6): c = Phi(1/m,y,z), Phi analytic at 0, t P S != 0 => Killing.
- 10:27 Delta for general Phi has no v: 2(1+Fm^2 phi1^2)[Fm^2(P1-py phi1)^2 - py^2(1+Fm^2 phi1^2)], phi1 = n Phi_n (checkD.py).
- 10:31 run_checks.sh ALL CHECKS PASSED (with numcheckC).
- 10:34 Singular reads an undeclared name t00 as t^0 when t is a ring parameter: renamed in poleD.py (first factorization output was wrong by factors of t; redone).
- 10:36 direct substitution v = lambda m + O(1) at a simple pole replaces the resultant argument; t_* = 0 is not exceptional there (q_b(0) = 3).
- 10:38 branch P = 0 for the cubic: same edge data as Theorem C case P = 0 (poleP.py). 10:39 branch S = 0: degrees [2,3,4,4]/[4,4,5,5], lambda = 0 forced; compatibility polynomial 2410 terms, not analysed.
- 10:42 run_checks.sh ALL CHECKS PASSED (now also checkD 2, poleP, poleS, poleD when the pickles are present; 9 s).
- 10:44 flatcheckD.py: cubic relations exact on the flat Killing example with c2, c3 != 0; checkD: cubic at c2=c3=0 == Theorem C relations.
- 10:46 Addendum to Theorem C: branch sigma_t = 0 on closed orbits: root orders {1,1,<=0} vs {1/2,1/2,<=0} => common factor of degree <= 1 => Step 3 of 3.1; needs P, 2N_t(P)-P^2, P N_t(t) - t(4N_t(P)-P^2) not identically 0 (poleS.py).
- 10:50 run_checks.sh ALL CHECKS PASSED (16 s), INBOX empty.
- 10:53 substD.py: reduction lemma of Theorem D (general Phi -> cubic at re-expanded Taylor jets) confirmed exactly on a quartic, seeds 1, 2, 5.
- 10:54 poleQ.py: on a quartic strain curve the Newton data of Theorems D, D' (generic, t = +-i, P = 0, S = 0) are unchanged by c4 (exact, seeds 1, 3).
- 10:57 m -> 0 at t = +-i for the straight strain curve: Delta = 2T(...) vanishes identically, elimination degenerate; exploration dropped (noted in Section 6).
- 11:00 poles of order k = 2, 3, 4 with c regular (c = g0 + g1 n^(1/k) + ...): leading polynomials of Z_a, Z_b share the double root lam = k S/(2 g1), i.e. sigma_1 = 0 at the pole: leading order consistent (poleK.py); next order not done.
- 11:05 Corollary (finite Fourier series): at s = e^{-i kappa chi} = 0 the pole has lambda = 0; K = 1: T P S = 0 etc.; K = 2,3,4: gamma_1 P S = 0 (leading coefficient of Z_a at lambda = 0 is a multiple of S^3 gamma_1^3 P^3).
- 11:07 pointCD.py: eliminations of Theorems C and D redone pointwise (2x2 solves over Q at random rational points): agree with the stored relations.
- 11:18 Proposition E replaces the 'poles of higher order' paragraph: with theta = j/k, eps = 1/k, a monomial of Z^(3) has exponent a - b theta + d eps <= a* - b* theta, equality iff in TOP and (d = 0 or j = 1); leading coefficients Delta: 2 th^2 g^2 P^2/E^4, Z_a: -4 th^3 g^3 P^3 S (S - 2 th lam g)^2/E^8, Z_b: 2 th^4 g^4 P^3 (5S + th(3th-1) lam g)(S - 2 th lam g)^2/E^10 (poleTh.py; asserted). j >= 2: P S = 0. j = 1: sigma_1 = 0 at the pole, or S = 0 and (k-3) lam = 0. Fourier corollary, K >= 2: P_* S_* = 0 or b_l m_K = b_K m_l (l = 1..K-1). poleK.py generalised to (k, j) as cross-check.
- 11:24 Proposition E, case j >= k (c = g0 + c1 n + O(n^(1+1/k))): omega <= (a-b+d) - eps(b2+b3) - (1-eps)d <= q* = 2, 6, 7; leading coefficients = the v^0 m^(q*) terms of Step 3: Delta 2TP^2/E^2, Z_a -4tTP^3S^3/E^5, Z_b 2(5t^2+3)TP^3S^3/E^6 (poleTh.py Part 4, asserted; exact rational test (k,j') = (2,1),(3,2),(4,1)). Hence (1+t_*^2) P_* S_* = 0. Fourier corollary, K >= 2: P_*S_* = 0, or (b_l m_K = b_K m_l, l = 1..K-1, and 1 + F (b_0 - g0 m_0)^2 = 0).
- 11:36 poleN.py: Z s^W = L + sA + s^2 B at a pole of order k with c - g0 of order 1 (v = lam/s + v0 + v1 s, c up to g3 s^3). On sigma_* = 0 (d_y g0 = (2/k) lam g1 - 2P and derivatives): L = A = 0. k = 2: B_a = -(1/4) lam g1^4 P^3 (2X^2 - 4E^2 lam^2 - P^2)/E^8, B_b = (1/32) g1^5 P^3 (21 lam X^2 + 4(P N0 lam - lam N0 P - lam P^2))/E^10, X = g1(v0 - 2p_y) + 2 g2 lam - d_y g1; so 84 lam^3/F + 13 lam P^2 + 8(P N0 lam - lam N0 P) = 0. k = 3: B_a = -(8/729) lam g1^4 P^3 X3^2/E^8, B_b = (20/2187) lam g1^5 P^3 X3^2/E^10. Exact rational test of L + sA + s^2 B passed (k = 2, 3).
- 12:42 poleN.py 4 num (wall-clock 63 min, CPU 2 min: machine stalled): on sigma_* = 0, L = A = 0, B_a = -(1/128) lam g1^4 P^3 X4^2/E^8, B_b = (39/8192) lam g1^5 P^3 X4^2/E^10 with X4 = g1(v0 - 4p_y) + 2 g2 lam - 2 d_y g1 (Singular factorization, not asserted in code, not in result.md).
- 12:51 direct expansion at a pole (m = s^-k, a = Ds, b = d_y s, e = Ns): v = -(k/2)a/s, w = -(k/2)b/s, k_N = -(k/2)e/s. (E23g): coefficient of s^(r-k-1) is (r/2-k) a0 sigma^(r) (r = order of sigma_1, r < k) => a0 sigma^(r) = 0. (E32g): k=1: a0^2 = F sigma_*^2; k>=2: sigma_1 = O(s^ceil(k/2)). (E11g): e0 P_* = 0. k = 1: a0 = sigma_* = 0, then (E23g) at s^-1: p_y e0 = P_* b0 => P_* = 0 (else a0 = b0 = 0, d_x s = 0) => d_y gamma_0 = 0, gamma_0 = -p_z/p_y => J = 0 => dF^dG = 0: contradiction. Cross-check with poleN (k=2): X = 0 forces P_*^2 = -4 lam^2/F and then 84 - 52 - 32 = 0.