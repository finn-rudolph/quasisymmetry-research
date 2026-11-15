# M17 NOTES (second referee, round 3)

STATUS (14 Nov ~23:15): item 1 (Theorem C) CONFIRMED (hand re-derivation + independent Cartesian rank code).
Item 2 (X10) hand-checked: Thm 1, Cor 2, Thm 3, Thm 4, Lemma 5, Thm 6, Cor 7, Cor 8 all re-derived, no gap found.
Next: item 3 (X7 Lemmas 1-2, X4 Lemma R).

## Plan (mission order)
1. Theorem C (X2 theorem.md + M12 theorem.md Sec 1-5): curvature-lift lemma, symbolic_high.py, count, over-Q, Sec. 2 of M12, m12lib rows.
2. X10 theorem.md: Thm 1, 3, 4, Lemma 5/Thm 6, Cor 8.
3. X7 Lemmas 1-2, X4 Lemma R.
4. M14 Lemma F + counterexample.
5. X6 Lemmas X6.1-X6.4, Prop X6.6.
6. X3 certify9.py.
7. M11 (A3), M6 B'.

## Item 1 so far
- M12 Sec 2 (from (H) to Killing): re-derived by hand. Sound. Note: the proof only needs dim ker M_N(J) <= 17/43
  (mod-p rank at J0 + semicontinuity, right direction) and top-block kernel >= 11/36 at solution jets; the over-Q
  equality at J0 is not needed. Relabelling identity L_{alpha u} g = alpha v - alpha' r re-derived (r=(0,E,-c,0)).
- (5.1) block-triangular formula: correct. Lemma S_ext counts (3N+7, 2N+6, N+5; z-affine image 2N-1): re-derived.
- M12 Sec 5 (D2): re-derived (5.2), the z^2 coefficient of div zeta_{N+1}, the z^2 part of Res = -b.div w_2 = 0.
- X2 curvature-lift lemma: re-derived (k = -(T/2) delta_perp; dRic_zz(k) = d_z^2 div zeta2 = Ray residual of the
  q-jet). Sound.
- X2 symbolic_high.py: read line by line. Implements h(B,B)=0 at deg m+2 (T), L_B sigma = 0 at deg m+1 with true
  2-jet of B (minus H(r)); dropped terms (H(r), a_2.div S0, (b2.grad S0):M, (b1.grad S0):grad b2, cross(S0,..),
  h:grad a, z^<=1 of T, z^0 of vp2second, integration constants) all only reach z-degree <= 2 of Res: checked by
  hand. Parametrisation of zeta1 = general allowed first lift (re-derived U, V_z, div V_perp = f_x).
- ext_sym.pkl: Raychaudhuri row (eq 5) has only first-order keys -> truncation at degree N-1 consistent.
- Count (6.1) 2m+22 re-derived.
- INDEPENDENT RERUN (cart_kernel.py, own code, Cartesian formulation: flat metric, allowed h = {h(B,B)=0, tr h=0,
  L_B(hB)=0} [+ hB x grad psi = 0 for Boozer], rows dRic(h_r)=0 for r<=N and Ray at degree N-1 via an auxiliary
  allowed h_{N+1}; new prime p=50331653; no use of (5.4), m12lib, P1 code):
  * Boozer, seed A, N=7: top-k nullities [7,11,12,13,14,15,16,17] = M12's (rank 259/276, projection [1..6,10,17]).
  * general, seed A, N=9: [17,30,36,37,38,39,40,41,42,43] = M12/X2's (rank 507/550, projection [1..7,13,26,43]).
  * general, RANDOM Clebsch div-free B (not an equilibrium), N=9: [17,30,36,36]: D3's bound 2N+18 = 36 holds and is
    sharp at a generic B (consistent with X2's proof, which only uses div B = 0 and flatness).
  * Boozer, random Clebsch B with psi, N=7: [7,11,11]: D2's top-2 bound 11 holds generically.
  Files: runs/cart_*.txt. This independently validates (i) the identification of m12lib's matrix with the stated
  equations (kernel dimensions agree in a different coordinate system and code), (ii) the seed ranks, (iii) D2/D3.
- VERDICT item 1: CONFIRMED (Boozer and general form, as stated, with the hypotheses listed in the report).

## Item 2 (X10) so far: all proofs re-derived by hand
- Thm 1: ODE uniqueness needs g C^1: G=B(F) is C^1 for B in C^2, and in coordinates (F,y,z) on a cube G_y=G_z=0 gives
  G=g(F) with g C^1. Maximizer set E: B-invariant (ODE with g(M)=0), u-invariant (u(F)=u(psi)=0), open by the
  (t,r)-flow map, closed -> E=T. Envelopes Lipschitz, a.e. derivative zero, absolutely continuous -> constants;
  {A>0} open-closed in the base interval. Correct.
- Cor 2, Thm 3 (L_perp = -JQ/b; t.Lr = 0 from dC = 0; grad_perp F = 0; F kappa = grad_perp F/2 = 0), dense-line
  version (B(C) = u(F) + u(p) = 0; linear form constant on an ellipse), Thm 4 (Delta F = 2|grad B|^2, strong max
  principle), Lemma 5 (pullback f_s f_tt - f_t f_st = 0; analytic continuation in t; T'=0 via f_s(s,t+T) =
  f_s(s,t) - f_t T'; A' = -T P' by Cartan), Thm 6 (collar of rational tori; rotation number constant), Cor 7
  (i_u d beta = (J x u)^flat = lambda dpsi), Cor 8 (u = fK, B(f)=K(f)=0, 2 S_{fK}B = (B.K) grad f). All correct.

## Log
