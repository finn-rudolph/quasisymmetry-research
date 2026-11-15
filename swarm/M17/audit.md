# M17: second referee audit of the round-3 results stated as proved

Auditor: M17 (Claude), 14 Nov 2026, late evening. Brief: `swarm/M17/MISSION.md`. Working notes: `swarm/M17/NOTES.md`.
Evidence labels: **re-derived** = redone by hand by M17; **rerun (independent)** = new code written by M17 sharing no
code with the audited lane; **read** = code or text read line by line, not rerun; **trusted** = taken from the lane or
the orchestrator's rerun without further check.

Summary: no ERROR found. Every item listed in the brief is CONFIRMED as stated in `reports/quasisymmetry.tex`
Section `sec:round3`, with two small presentational points (M11 Lemma 2 degree label; X6 Section 4 transfer
asserted rather than shown at script level) and three upgrades (X4 Lemma R and X10 Lemma 5 / Theorem 6 can be
recorded as fully checked; Theorem C's ranks and structural bounds are reproduced by an independent formulation).

---------------------------------------------------------------------------------------------------------------

## 1. Theorem C (M12 Boozer form; X2 general form, Lemma D3)

**Verdict: CONFIRMED** (both forms, with the hypotheses as stated in the report).

Re-derived by hand:
- M12 Sec. 2 (from the kernel bounds to the Killing field). The relabelling identity
  L_{alpha u} g = alpha v - alpha' r with r = (0, E, -c, 0) (via delta g^{-1} = -(grad psi (x) u + u (x) grad psi)),
  so Rel(J) is in ker M_N(J) at the jets of actual solutions; the kernel/projection identity
  dim pi_K ker M_N = dim ker M_N - dim ker M_N^{>K}; the order argument excluding alpha(0) = 0 (needs E > 0); the
  0-jet/1-jet argument (d_t A = d_s A = 0 from F_s = A E and E_s = 0 at every point of a box); L_{ku} g = (kA - k') r.
  Airtight. Remark: the proof only needs dim ker M_N(J) <= 17 resp. 43 (mod-p rank at J0 plus lower semicontinuity:
  the right direction) and the structural lower bound for the top blocks at J; the over-Q equality at J0 itself is
  not needed.
- Block-triangular formula (5.1); Lemma S_ext counts (frozen kernel {S(zeta)}, dimensions 3N+7, 2N+6, N+5; image
  of the frozen Raychaudhuri map in the 2N-1 z-affine polynomials); the five second-order rows carry the whole frozen
  curvature symbol because the frozen dRic_zz vanishes on frozen-allowed h (dRic_zz = d_z div(h e_z)).
- M12 Sec. 5 (Lemma D2): the forced lift (5.2), the z^2 coefficient of div zeta_{N+1} (= -(1/2) b.Lap zeta_N), the
  z^2 part of the Raychaudhuri residual (= -b.div_perp w_2 = (1/2)(b.grad)(b.Lap zeta_N) = 0), the Boozer condition
  by 2D Helmholtz, independence of the relabelling element (C0 != 0).
- X2 curvature-lift lemma (Sec. 3): with k = -(T/2) delta_perp the extension is allowed through degree q+1, its
  Raychaudhuri coefficient at degree q-1 depends only on the q-jet, and equals the exact constant-coefficient value
  dRic_zz(k) = d_z^2 div zeta_{q+2}. Correct. X0 (Sec. 4): a0.zeta0 = 0 makes the leading Raychaudhuri symbol
  -a0.Lap zeta0 vanish; U = -(1/2) d_x zeta0. Count (6.1): (m+3)+(m+9)-m+(m+10) = 2m+22.
- Over-Q argument (X2 Sec. 7) and Sec. 8 (= M12 Sec. 2 with K = 6). Correct.

Read line by line:
- `swarm/X2/symbolic_high.py`: implements h(B,B) = 0 at degree m+2 (T = d_z zeta2_z) and L_B sigma = 0 at degree
  m+1 with the true 2-jet of B (B2 = z Q r + z^2 e; H(r) omitted). Every omitted contribution (H(r), the z^0 term of
  T, the z^0 term of d_z^2 zeta2_perp, integration constants, a_2.div S0, (b2.grad S0):M, (b1.grad S0):grad b2 (note
  grad b2 has z-degree <= 1), cross(S0, ...), h:grad a) only reaches z-degree <= 2 of the residual: checked by
  degree counting. The parametrisation of zeta1 (U forced, V_z = -g.Kr, div V_perp = f_x, W free) is the general
  allowed first lift (re-derived from h(B,B) = 0 and L_B sigma = 0 at degree m+1). The residual uses exactly (5.4).
- `swarm/X2/operator_identity.py`: verifies div(L_B sigma) - Lap(h(B,B))/2 = dRic(B,B) + Hess(tr h)(B,B)/2 + (5.4)
  terms for arbitrary B, h; on allowed trace-free h this is (5.4). The application to the truncated jet is valid
  because (5.4) is first order and the exactly allowed jet agrees with S(zeta) through degree m+2.
- `swarm/M12/ext_sym.pkl`: the Raychaudhuri row (eq. 5) contains only first-order keys, so truncating it at degree
  N-1 with columns of degree <= N is consistent (a hidden second-order term would have made M_N wrong).

Rerun (independent), `swarm/M17/cart_kernel.py`, new prime p = 50331653, no code from M12, X2 or P1, and no use of
(5.4) or of the curvature-lift lemma. Formulation: flat metric, Cartesian coordinates, background B (and psi for the
Boozer form); unknowns are homogeneous Cartesian h_r; constraints h(B,B) = 0, tr h = 0, L_B(hB) = 0 [Boozer:
hB x grad psi = 0]; rows dRic(h_r) = 0 for every r <= N (constant coefficients) and the Raychaudhuri row at degree N-1
evaluated through an auxiliary allowed h_{N+1} (its free part, (N+3)(N+2)+2(N+2), is subtracted; verified).
| background | form | N | top-k nullities (k = 1, 2, ...) | lane's values |
|---|---|---|---|---|
| Solov'ev seed A | Boozer | 7 | 7, 11, 12, 13, 14, 15, 16, 17 | rank 259/276, projection [1..6, 10, 17]: identical |
| Solov'ev seed A | general | 9 | 17, 30, 36, 37, 38, 39, 40, 41, 42, 43 | rank 507/550, projection [1..7, 13, 26, 43]: identical |
| random Clebsch div-free B (no equilibrium) | general | 9 | 17, 30, 36, 36 | D3 bound 2N+18 = 36: holds, sharp |
| random Clebsch B with psi | Boozer | 7 | 7, 11, 11 | D2 bound 11: holds |
| random Clebsch B | general | 7, 8, 10, 11 | [15,26,32], [16,28,34], [18,32,38], [19,34,40] | N+8, 2N+12, 2N+18 at every N |
| Solov'ev seeds C, D | general | 9 | 17, 30, 36, 37 (both) | identical to M12/X2 |
| seeds C, D / random B | Boozer | 7 / 9 | [7, 11] (both seeds) / [7, 11, 11] | identical / D2 holds |
This validates, in a different coordinate
system and code, (i) the identification of m12lib's matrix with the stated equations, (ii) the seed ranks on which the
upper bound rests, (iii) the structural lower bounds D2 and D3 at generic backgrounds (Monte Carlo, not a proof; the
proof is the symbolic identity).

Report sentences: accurate. Optional addition: "The seed ranks and the bounds D2, D3 were reproduced by an independent
Cartesian computation (M17)."

## 2. X10 (rank-one stratum on nested QS tori)

**Verdict: CONFIRMED**: Theorem 1, Corollary 2, Theorem 3 (both versions), Theorem 4, Lemma 5, Theorem 6,
Corollary 7, Corollary 8, all re-derived by hand. Lemma 5 / Theorem 6 can be upgraded from "in outline" to "checked".

Specific points asked in the brief:
- ODE uniqueness: B in C^2 gives G = B(F) in C^1; at a point with dF != 0, in C^2 coordinates (F, y, z) on a cube,
  dF ^ dG = 0 gives G_y = G_z = 0, so G = g(F) with g in C^1 (locally Lipschitz): uniqueness for f' = g(f) holds.
  "G = g(F) locally" is justified exactly in this form (different sheets may carry different g; the proof only uses
  one cube around each maximiser).
- Envelopes: M(s) = max_q f(s, q) is Lipschitz with the bound of |f_s| (f in C^1 on a compact parameter set),
  differentiable a.e., absolutely continuous; at a differentiability point every maximiser has dF = M' dpsi.
- Maximiser set E: B-invariant by uniqueness (g(M) = 0), u-invariant (u(F) = u(psi) = 0, global flow on the compact
  torus), open via the local diffeomorphism (t, r) -> flow_u^r flow_B^t (x), closed: E = T, contradiction.
- Theorem 3: L_perp = -J Q / b (Q r is normal since psi and dpsi vanish along the axis), t.Lr = 0 from dC = 0,
  grad_perp F = 0, F kappa N = (1/2) grad_perp F from (B.grad)B = grad(p + F/2) with grad p = 0 on the axis.
  Dense-line version: B(C) = u(F) + u(p) = 0 (uses [u,B] = 0); the antipodal-v argument gives d_perp C = 0.
- Lemma 5: pull-back f_s f_tt - f_t f_st = 0; f_s(s, .) and f_t(s, .) are analytic in t (flow of an analytic field);
  T' = 0 follows from f_s(s, t+T) = f_s(s, t) - f_t(s, t) T' together with f_s = a f_t; A' = 0; A' = -T P' by Cartan
  (d beta(Y, B) = -dp(Y), dpsi(Y) = 1).
- Theorem 6: collar without dense-line tori (contrapositive of the dense-line argument); linear flow on the torus from
  the commuting pair, rotation number continuous and rational, hence constant; F non-constant on each line (else
  constant on the torus by u-translation); Lemma 5 gives P' = 0 on the collar.
- Corollary 8: u = fK at rank-two points, B(f) = K(f) = 0 (bracket, divergence), u(f) = 0; strong case
  2 S_{fK} B = (B.K) grad f with B.K = C/f != 0.
No report sentence exists yet for X10 in `sec:round3` (the section predates X10's end); the orchestrator's accepted
wording in `referee_round3.md` (X10) is accurate.

## 3. X7 Lemmas 1-2 and X4 Lemma R

**Verdict: CONFIRMED** (all three re-derived by hand; Lemma R in full, not only in outline).
- X7 Lemma 1: L_K dp = d(Kp) = 0; a = 0: dp, db independent (B(p) = 0, B(b) = G != 0) so K = h u, B(h) = 0, u(h) = 0;
  strong: L_K B^flat = h L_u B^flat + C h' dp gives h' = 0. a != 0: K(J.B) = 0 gives C' + D'b = 0, then D'G = 0.
- X7 Lemma 2: u(G) = [u,B](b) + B(u(b)) = 0, same for K; two independent annihilators force db ^ dG = 0; at rank two
  u = fK (where K != 0), B(f) = 0 from [fK, B] = -B(f) K, f constant by the strain identity. Local statement.
- X4 Section 1 force identity (1) and the reduction p' = Phi^2 R - Phi Phi' H: re-derived (i_{d_t} d(beta alpha) with
  alpha = dt + c ds + q dpsi; ds-part gives G = k b).
- X4 Lemma R: re-derived Acal w^2 - Bcal w + Ccal = 0, w_v = w(Bcal/Acal - 2w), (Bcal - 2 Acal w)^2 = Delta,
  (K - Delta) w = N, the N = 0 argument (D | Acal; w = f/Acal; ae = 0; d = 0; a C0 = 0), T = -a, Bcal = a, Ccal = 0,
  hence b' = 0, h g' = a, c1 = c0 = 0; the exclusion of g' = 0 via the twist; Phi' = 0 from H' != 0.
  Ingredients from M14 re-derived: X_st = X_ts conditions, j = -b/h, a = Fg + G, the alpha_i, the separation of
  F'g'/b = sum alpha_i' F^i into Riccati + ODEs (1)-(3), and the twist tau = -n3^2 (G/g)'/j.
Report: "(accepted, checked in outline)" for Lemma R can become "(checked by two referees)".

## 4. M14 Lemma F and the counterexample to Conjecture T

**Verdict: CONFIRMED.**
- Lemma F steps 1-5 re-derived: closure of a dense line and invariance of domain give Phi_e(T) = T'; equal enclosed
  volume needs the flow on the solid torus including the axis (hypothesis: frame symmetries defined on all of Omega);
  [u, n] = 0 needs u(|B|) = 0; L_u alpha = 0 for strong QS; L_{au} alpha = a L_u alpha + c a' dpsi. A Killing field
  preserving n is a frame symmetry (L_K g = 0). Analytic continuation for a local Killing symmetry: correct.
- Remark, not an error: for weak QS, steps 1-4 hold unchanged and step 5 gives (C a)' = a D, i.e. a frame symmetry is
  a(psi) u with a fixed by an ODE; a magnetic Killing K then gives u = K/a(psi), a flux multiple of a Killing field
  (B still Euclidean-symmetric). The report states Lemma F for strong QS, which is correct.
- Counterexample reduction (counterexample.md): re-derived the chart equations (X_st = X_ts, j, |X_t|^2 = e(t),
  a = Fg + G, theta_st = theta_ts, the Riccati separation) and n^flat ^ dn^flat = -n3^2 (G/g)' ds dt dz. Trusted: the
  exact mod-p Cartesian verification `zfam.py` (rerun by ORCH).

## 5. X6 (Lemmas X6.1-X6.4, Proposition X6.6)

**Verdict: CONFIRMED** for X6.1-X6.4 (logic, given the symbolic identities) and X6.6.
- X6.1: im T lies in {(rho, free z^0 rows, eta, F_R rho + F_H eta)}, dimension 5+6+5 = 16, analytic where s2 != 0;
  X6.2: kernel of the rank-4 annihilator, 14-4 = 10, plus 6. Logic correct given the symbolic identities (trusted:
  rerun by ORCH). X6.3: limits of subspaces of a continuous constant-rank bundle lie in its fibre. X6.4: re-derived
  (the non-Killing low part maps into Ehat, independence of the 162 low columns from Ehat kills it; Killing and top
  parts have zero strain at 0).
- Structural rank upper bounds: rank Q = 294 + rank T; at curvature zero R = -2 Hess(f):M, which on harmonic f is
  multiplication by 30(u + iv) on (x+iy)^4 (iso iff s2 != 0), giving ker T >= 9 + 2; at shear zero >= 7. Correct.
- Transfer of the augmented 472-minors (Sec. 4 table): needs the mod-p basis of E (from curve defects) to span the
  reduction of the rational fibre Ehat_Q(n0). Re-derived why this holds: the containment im Q(n) in Ehat(n) is a
  polynomial identity (after clearing s2), so curve defects computed mod p lie in the mod-p fibre; the fibre is the
  kernel of the rational annihilator D(n0) (rank 4 over Q and mod p when s2 or the minors a^2/4, b^2/4 are non-zero
  mod p), so a p-integral rational basis reduces to a basis of the mod-p fibre; hence a non-zero modular 472-minor
  lifts to a non-zero rational one. Correct in principle; the script-level details (that the chart denominators are
  indeed checked non-zero at the four samples) were not audited by M17. X6.6 avoids the issue by an explicit W.
- X6.6, rerun (independent), `swarm/M17/x6_gs_check.py` (sympy, exact, full Cauchy data): base field (-1, 2, 2),
  grad P = 0 at (R, Z) = (1, 0), Hess P = [[361/5, 96], [96, -323/5]], det = -347003/25: confirmed (a saddle).
  `rational_pencil.py` read: uses Phi through total degree 4 only (the higher Cauchy data of theorem.md only enter
  the mod-19 step 5), the test "A5 k in col span [Q, W] and not in im Q" via the two left kernels is the right test,
  and the degree <= 4 equations of the nine modes vanish by construction (ker L0, harmonic f). Step 5: rank A8 <=
  495 - 23 - 6 = 466 structurally, the modular minor gives equality; 5854950 is not divisible by 19.

## 6. X3 stage-9 certificate

**Verdict: CONFIRMED** as a computer-assisted proof (assumptions: IEEE754 round-to-nearest, BLAS with ordinary dot
products, i.e. no Strassen-type algorithm). Read line by line: `stage9_certificate.md`, `certify9.py`, the system
assembly in `mp_polish.py`; instantiated M16's `Stage(9)`.
- System: 594 unknowns (99 harmonic chi coefficients of degrees 1..9, 495 u coefficients of degrees 0..8) and 645 rows
  (div 120, bracket 360, dot 165); row 0 is ('dot', 1, 0, 0), the one carrying the constant -1. Harmonic continuation
  formula and bracket/dot assembly re-derived.
- 645 -> 561: div[u, B] = -B.grad(div u) whenever div B = 0 (re-derived); the filter drops exactly the 84 z-bracket rows
  with z-exponent >= 1; the jet argument (d_z [u,B]_z = 0 through degree 6) is correct.
- Outward bounds: f(x0) in mpmath intervals at 110 digits, quadratic coefficients as iv(num)/den, linear coefficients
  are integers, centres from decimal strings: a true enclosure. E = |A0 - A| bound (mp, then float and nextafter up).
  Z bound |I-P| + gamma/(1-gamma) fl(|C||A|) + eps(I + |P|) + fl(|C| E)/(1-gamma), row sums times 1.00000001: valid.
  ||C|| and the Hessian bound (2|q| per quadratic term, Fraction max rounded up): valid. Y uses max |f_i| over all 645
  rows (conservative). Contraction and self-map inequalities, invertibility of C from ||I - C A0|| < 1: correct.
- Degeneracy and symmetry: G0 and grad F x grad G formulas re-derived (grad G = 4 H H b + 2 T b b); the strain test
  uses the 9 degree-1 u coefficients (descriptor c[1] == 2 checked); the Killing minor uses [K, grad chi] =
  grad(K chi), rows = degrees 1..4 of K chi, i.e. [K, B] = 0 through degree 3, which uses chi through degree 5. Correct.
- Not rerun by M17 (the script writes into `swarm/X3/runs/`); the orchestrator reran it.

## 7. M11 (A3) (Sections 1-2) and M6 Theorem B'

**Verdict (M11 Sec. 1-2): CONFIRMED**, with a degree-label typo.
- Lemma 1 re-derived: ker L0 (dimension m+4), K L0 = 0 by substitution, dimension count
  4 C(d+2,2) - 3 C(d+3,2) + (d+5) = C(d,2), so K is the complete compatibility.
- Lemma 2: on chi-modes Ray = al d_y Lap chi re-derived (K(L1 k) = d_z div_perp(S_perp k B^1_perp) = al Lap k_x).
  TYPO: with chi of degree m+1 (Lemma 1(a)) the image is P_{m-2}(x, y), not P_{m-3}; the proof's "Lap maps P_m onto
  P_{m-2}" uses chi of degree m. The kernel dimension 5 is right with the consistent label ((m+4) - (m-1) = 5).
- Invariant form re-derived: kappa = al, N = e_x, b = e_y, kappa tau = y'''(0) = al q_x + 2 Q_zz, <N, grad_b n> = p_y,
  so mu = kappa (tau + <N, grad_b n>).
- Prop. 4(b) re-derived: D2 enters Theta only through beta <D2(B,B), B x V>; third derivatives of Psi enter only via
  (1/R) T(v, v, w^); GS fixes the traces, T = T0 + Re(c zeta^3), and Re(c zeta_v^2 zeta_w^) is a non-zero functional
  of c iff v != 0 (grad p != 0) and w^ != 0 (else w toroidal, B_phi = 0, C = 0). Correct.
- Trusted: the polynomial identities (i), (ii) of Prop. 3 (pwave.py, pwave3.py), rerun by ORCH via gsmu.py.

**Verdict (M6 Theorem B', Prop. C*, Cor. B2'): CONFIRMED** (re-derived by hand; Section 4's computations trusted).
- Lemma 1': two Killing fields agreeing in their 1-jet coincide; the reduced equation is solved for one second
  derivative, so finite-order symmetric jets are truncations of formal solutions. Lemma D: index count correct.
- Prop. C*: step (0) (rank Lambda = 1 forced by T(A cap N) in ker Lambda and A4), step (1) (semialgebraic failure set,
  curve selection, rank exactly 162 along the curve, analytic kernel bundle with fibre ker M(J0)), the induction H_n
  (s-dependence of y_k only in degrees >= 6 so the s-free 5-jet stays on N to order n; case (i) via the constant-rank
  kernel along a curve in A cap N, M0 b_n = -Q0 e(0) and ker M0 = ker Q0; case (ii) Lambda(delta) = 0 forces
  d mu(delta) = 0 = c): correct.
- Theorem B': boundary jets lie in Sym (Lemma 1') and are not locally regular; Sym cap R and A* are locally regular, so
  Bad is in {grad P = 0} u (A \ A*) u G. Correct. Transfer "one F_p point of A where a polynomial is non-zero implies
  it is non-zero on A over Q" is correct for points on the reduction of the rational graph A (now a proved graph by
  M11).
- Cor. B2': (b) forces grad P_eps = 0 at boundary points in the tube; the invertible transverse Hessian and the IFT put
  the critical set in finitely many C^1 curves. Correct.

## 8. Reproduction (M17)

    swarm/sw run M17 swarm/M17/cart_kernel.py 7 boozer seedA 8
    swarm/sw run M17 swarm/M17/cart_kernel.py 9 general seedA 10
    swarm/sw run M17 swarm/M17/cart_kernel.py 9 general random:1 4
    swarm/sw run M17 swarm/M17/cart_kernel.py 7 boozer random:2 3
    swarm/sw run M17 swarm/M17/x6_gs_check.py
    (and: cart_kernel.py N general random:S 3 for N = 7, 8, 10, 11; 9 general seedC|seedD 4; 9 boozer random:7 3;
     7 boozer seedC|seedD 2)
Outputs in `swarm/M17/runs/`.

## 9. Sentences of `reports/quasisymmetry.tex`, Section `sec:round3`, that need changing

No sentence states something the audit found false. Changes are upgrades, scope updates, or optional precision:
1. "The magnetically symmetric class-(b) germ", sentence "Lemma R classifies the MHS members of M14's regular,
   twisted, non-Killing Riccati chart with u(p)=0 as this family (accepted, checked in outline); ..." -> replace
   "(accepted, checked in outline)" by "(checked in full by a second referee, M17)".
2. "Proved and refereed" lacks X10 and X7 (both ended after the section was drafted): add X10's Theorem 1 (smooth
   constant-range alternative), Theorems 3-4, Lemma 5 / Theorem 6 (analytic, P' != 0) and Corollary 8, and X7's
   Lemma 2 (a magnetic symmetry at a rank-two point forces u = fK with f constant in the strong case, f(p) in the weak
   MHS case). M17 re-derived all of them; Lemma 5 / Theorem 6 need not carry "in outline".
3. "Open after round 3": the bullets "X7, running at the time of writing" (and X8) are out of date; X7 and X10 have
   ended (X10's open cases: weak force-free with u = 0 on the axis and C not a flux function with all nearby lines
   closed; general MHS / force-free shells without an axis).
4. Theorem C item, optional: after "Symbolic cubic cancellations and a third-prime certificate were reproduced." add
   "A second referee reproduced the seed ranks and the bounds of Lemmas D2 and D3 (top-three kernel 2N+18 for
   N = 7..11 at generic backgrounds) in an independent Cartesian formulation and code."
5. X6 item, optional precision: "Exact certificates then prove local regularity ..." -> "Modular certificates at
   rational lifts, transferred to Q by structural rank bounds, then prove local regularity ...".
6. Theorem B item: no change. (Typo to fix in M11's file only: Lemma 2's image space is P_{m-2}, not P_{m-3}.)
