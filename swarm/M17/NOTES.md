# M17 NOTES (second referee, round 3)

STATUS (14 Nov ~23:15): item 1 (Theorem C) CONFIRMED (hand re-derivation + independent Cartesian rank code).
Item 2 (X10) hand-checked: Thm 1, Cor 2, Thm 3, Thm 4, Lemma 5, Thm 6, Cor 7, Cor 8 all re-derived, no gap found.
Items 3-4 (X7 L1-2, X4 Lemma R, M14 Lemma F + counterexample reduction) re-derived by hand: no gap.
Next: item 5 (X6), item 6 (X3 certificate).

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

## Item 3 (X7 Lemmas 1-2, X4 Lemma R): re-derived by hand
- X7 L1: L_K dp = d(Kp) = 0 so K(p) = a; a=0: dp, db independent (B(p)=0, B(b)=G!=0) so K = h u, B(h)=0 from the
  bracket, u(h)=0 from div; strong: L_K B^flat = h L_u B^flat + C h' dp = C h' dp -> h'=0. a!=0: K(J.B) = 0 gives
  C'+D'b = 0, B(.) gives D'G = 0. Correct.
- X7 L2: u(G) = [u,B](b) + B(u(b)) = 0; two independent annihilators -> db^dG = 0; at rank two u = fK,
  [fK,B] = -B(f)K, 2 S_{fK} B = B(f) K + (B.K) grad f, B.K = C/f != 0. Correct (local, where K != 0).
- X4 Sec 1 (1): i_B d(beta alpha) with alpha = dt + c ds + q dpsi re-derived; ds-part -> G = k b; dpsi-part
  p' = Phi^2 R - Phi Phi' H. Correct.
- X4 Lemma R: re-derived Acal w^2 - Bcal w + Ccal = 0, w_v = w(Bcal/Acal - 2w), (K-Delta) w = N (via
  (Bcal - 2 Acal w)^2 = Delta), the N=0 argument (D | Acal, w = f/Acal, ae = 0, d = 0, a C0 = 0), T = -a, Bcal = a,
  Ccal = 0, the g'=0 exclusion via twist, Phi' = 0 from H' != 0. Correct, complete (not only "in outline").
  Re-derived M14's ingredients it uses: X_st = X_ts conditions, j = -b/h, a = Fg + G, alpha_i, separation of the
  F' identity into Riccati + ODEs (1)-(3), twist tau = -n3^2 (G/g)'/j via n^flat ^ dn^flat. Correct.
## Item 4 (M14 Lemma F): re-derived by hand
- Steps 1-5 correct (closure of a dense line; invariance of domain; volume of the enclosed solid torus needs xi
  defined on all of Omega incl. the axis, as assumed; [u,n] = 0 needs u(|B|) = 0; L_{au} alpha = a L_u alpha +
  alpha(u) da with L_u alpha = 0 for strong QS). Killing K preserving n is a frame symmetry. CONFIRMED.
- Remark (not an error): for WEAK QS, steps 1-4 still hold and step 5 gives (C a)' = a D, i.e. xi = a(psi) u with a
  determined by an ODE: a magnetic Killing K then gives u = K/a(psi) (flux multiple of Killing), still Euclidean
  symmetric B. The report states Lemma F for strong QS only, which is correct as written.

## Log
