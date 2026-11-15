# M17 NOTES (second referee, round 3)

STATUS (14 Nov ~23:15): item 1 (Theorem C) CONFIRMED (hand re-derivation + independent Cartesian rank code).
Item 2 (X10) hand-checked: Thm 1, Cor 2, Thm 3, Thm 4, Lemma 5, Thm 6, Cor 7, Cor 8 all re-derived, no gap found.
Items 3-4 (X7 L1-2, X4 Lemma R, M14 Lemma F + counterexample reduction) re-derived by hand: no gap.
Item 5 (X6): X6.1-X6.4 logic re-derived, X6.6 jet independently verified (x6_gs_check.py), rational_pencil.py
logic read: no error. Item 6 (X3 certify9.py) audited line by line: CONFIRMED (outward bounds OK).
Item 7a (M11 (A3) Sec 1-2): CONFIRMED (typo P_{m-3} -> P_{m-2} in Lemma 2). audit.md drafted (all items).
Extra cart_kernel runs done: random B top-3 = 2N+18 for N=7..11; seeds C, D = M12's values. M6 B' (7b) CONFIRMED.
result.md and audit.md (incl. report-sentence list, Sec 9) written. All items CONFIRMED, no error.
Afterwards read X6 reduced_top.py, saturate_top.py, shear_saturation.py and M11 pwave.py: they implement the stated
identities in full symbolic generality (18 resp. 17 background coefficients); no issue.
FINAL STATUS: audit finished; audit.md, result.md written and committed. No ERROR, no substantive GAP.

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

## Item 5 (X6)
- X6.1: im T in {(rho, z^0 rows free, eta, F_R rho + F_H eta)}: dim 5+6+5 = 16; analytic where s2 != 0. Logic OK given
  the symbolic identity (rerun by ORCH). X6.2 same with the 4-row annihilator (kernel 14-4 = 10, +6). X6.3: limits of
  subspaces of a continuous constant-rank bundle stay in the fibre: OK. X6.4: re-derived (low part maps into Ehat;
  independence of the 162 non-Killing low columns from Ehat kills it; Killing + top part have zero strain at 0). OK.
- Structural upper bounds: rank Q = 294 + rank T, ker T >= 11 (critical: 9 terminal modes with R(k1)=0 since R at
  a=b=0 is -2 Hess(f):M, on harmonic f multiplication by 30(u+iv) on (x+iy)^4, iso iff s2 != 0; +2 harmonic chi
  modes) -> rank Q <= 304; shear: >= 7 -> <= 308. Mod-p ranks give the reverse inequality. OK.
- Transfer of the augmented 472-minor (Sec 4 table): needs the mod-p E-basis to be the reduction of a rational
  E-basis. For the curve-defect construction this is asserted (rational functions of the jet, denominators checked),
  not shown line by line; for X6.6 it is avoided (explicit rational W). Plausible; not audited at script level.
- X6.6: independent sympy check (x6_gs_check.py): B0 = (-1,2,2), grad P = 0 at (R,Z)=(1,0),
  Hess P = [[361/5,96],[96,-323/5]], det -347003/25 (saddle): CONFIRMED. rational_pencil.py read: uses only Phi to
  total degree 4 (higher Cauchy data in theorem.md only enter the mod-19 step 5); A5 k in col span [Q,W] (left
  kernel of [Q,W] annihilates it) and not in im Q (36-dim left kernel of Q does not): correct test; the degree-<=4
  equations of the nine modes vanish by construction (ker L0, harmonic f). Step 5 (R1 and dim = 1) re-derived:
  rank A8 <= 495 - 23 - 6 = 466 structurally, modular 466-minor gives equality; 5854950 not divisible by 19. OK.

## Item 6 (X3 stage-9 certificate): read stage9_certificate.md, certify9.py, mp_polish.py assembly
- System: 594 unknowns (99 harmonic chi coefficients deg 1..9 + 495 u coefficients deg 0..8), 645 rows (div 120, br 360,
  dot 165): checked by instantiating M16's Stage(9) (row 0 = ('dot',1,0,0) carries the -1 constant: correct).
  Harmonic continuation formula re-derived (sum_k (-1)^k z^(2k+c)/(2k+c)! Delta^k f, telescoping). Bracket and dot
  assembly read: (u.grad)B - (B.grad)u with the right coefficients.
- 645 -> 561: div[u,B] = -B.grad(div u) for div B = 0 (re-derived); keep-filter drops exactly the 84 z-bracket rows
  with z-exponent >= 1 (C(10,3) - C(9,2) = 84). Correct.
- Outward bounds: f(x0) by mpmath iv at 110 digits; quadratic coefficients Fractions entered as iv(num)/den (outward),
  linear coefficients are integers (exponents), centres iv from decimal strings: enclosure correct. E = |A0 - A|
  via mp then float + nextafter: upper bound. Z: |I-P| + gamma/(1-gamma) fl(|C||A|) + eps(I+|P|) + fl(|C|E)/(1-gamma),
  row sums x 1.00000001: valid for standard dot-product BLAS (no Strassen). Cnorm x 1.00000001, Hnorm = nextafter up
  of the exact Fraction max, H counts 2|q| per quadratic term (also for squares): valid. Kantorovich/Krawczyk
  inequalities and invertibility of C from ||I - C A0|| < 1: correct. Fmax over ALL 645 rows (conservative).
- Degeneracy tests: G0 and grad F x grad G formulas re-derived (grad G = 4 H H b + 2 T b b). Strain test uses the 9
  degree-1 u coefficients (c[1]==2 checked). Killing minor: [K, grad chi] = grad(K chi) for Killing K; rows = degrees
  1..4 of K.chi, i.e. [K,B] = 0 through degree 3 uses chi through degree 5; 720-term interval determinant. Correct.
- Not rerun by M17: certify9.py and mp_polish.py write into swarm/X3/runs (protocol: own directory only); ORCH reran it.
- VERDICT: CONFIRMED as a computer-assisted proof (IEEE754 round-to-nearest, standard BLAS dot products).

## Item 5 addendum (scripts read after the audit draft)
- reduced_top.py: K, E, ker L0 basis (n+2 chi-modes, 2 f-modes), pseudo-lift with symbolic asserts
  E(ell, e_z) = -E(k, B1), div ell = -z^2 R(k)/2; T columns = 10 degree-6 modes + 11 degree-7 modes; matches the text.
- saturate_top.py: asserts ss (Z - F_R R - F_H H) = 0 as rational functions in all 18 symbols (equivalently
  (Z - F_H H)(I - Ri R) = 0) and that ss F is polynomial. shear_saturation.py: D [R;H;Z] = 0, minors a^2/4, b^2/4.
- M11 pwave.py: same framework, 17 symbolic coefficients (B1 with a = (al, 0), B2 full).

## Log
- 14 Nov ~22:35 start; ~23:00 item 1 hand checks; ~23:10 cart_kernel.py seed/random runs (all match);
  ~23:20 items 2-4; ~23:35 items 5-6; ~23:45 item 7 (M11, M6); audit.md, result.md; extra N runs.
