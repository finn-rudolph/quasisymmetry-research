# M14 NOTES (C4's Conjecture T: twisted, curved strong QS is Killing)

## SUMMARY (14 Nov ~21:00; lane handed back, context)
1. CONJECTURE T IS FALSE AS STATED (exact, 2 primes; counterexample.md, zfam.py, zfam2.py, zjet.py): translation-
   invariant pairs (n, u) (z-independent) with twist, curvature, div n, n(u.n) all != 0 and S_u != 0; a finite-dim
   Riccati family (3 regular ODEs) and a sub-family with an ARBITRARY function F(s) (|nbar| const).  B = Phi(psi) n/j
   is a strong-QS field with J.B != 0 and |B| varying on the surfaces.  Flux surfaces are graphs; force balance
   impossible on the arbitrary-F branch (B.grad C != 0), not settled on the Riccati branch (irrelevant: not tori).
2. LEMMA F (lemma_tori.md, proved): on nested flux tori (solid torus, dense irrational), div n and u.n not identically
   zero on tori: every global frame symmetry of n (preserving n, n^flat, volume) is const*u; for analytic n there is
   no Killing symmetry of n even locally.  So class (b) needs only the rank-2 refinement T'' (frame symmetry algebra
   = R u), up to local non-Killing second symmetries with monodromy.
3. Jet structure of F1 = {|n|=1, S_u n=0, div u=0, [u,n]=0} (tj.py, exact mod p): symbol kernel 2l+8 per level, one
   genuine 3rd-order integrability condition from level 3 (C(l-1,2) conditions at level l); completed symbol shrinks
   with lookahead (11, 4, 3, 2 per level at generic consistent data); random greedy data die at level 5-6 (expected:
   the solution variety is low-dimensional, NOT evidence for T'').
4. At a point of the Riccati family (M = 11, 12 lookahead, exact): formal tangent space of 5-jets = 17; frame symmetry
   algebra 2-dim (u, d_z); V(n) = Killing + u + structural junk; 14 directions keep a (Killing = frame) symmetry of n,
   3 do not: z-LINEAR drift modes (family parameters varying along z).  Second order: unobstructed inside W_11
   (W.Q(v,v) = 0 identically, second.py) at M = 11 AND M = 12 (second_ns_M12.txt: 5-jet tangent 17, junk 58,
   cokernel 397, W.Q(v,v) = 0): the truncated varieties are smooth at the point, the non-symmetric directions stable.
   rank2.py (M=12): the first-order variation of dtau ^ d(div n) at the base point is non-zero exactly off the
   symmetric subspace (rank 1 over T, 0 on T_sym): these directions make the invariants FUNCTIONALLY INDEPENDENT.
   => strong formal evidence that RANK-2 deformations branch off the counterexample family: T'' is doubtful, and the
   twisted case of class (b) is unlikely to close without force balance.  Second prime 33554393 (M=11 chain,
   *_p2.txt): identical (T 17, T_sym 14, u-only 2, kernel 73, cokernel 294, W.Q = 0, omega1 rank 1 / 0 on T_sym).
   Not proved: obstructions beyond second order or beyond level 12.
Next steps: (a) M=12/13 second-order (and higher-order) tests; (b) the admissible drift space D(P) in family
parameters (dual-number derivatives of zjet) and a modulation ansatz P(z); (c) if a rank-2 family exists: force balance
on it (M9/M15 chart); (d) homogeneous case: Lie algebra R x_M R^2, M = [[0,a],[-1,c]], c = -div n != 0 (non-unimodular,
no left-invariant flat metric by Milnor) - is there a non-invariant compatible flat metric?
Files: tj.py (exact jets), tjf.py (float jets), explore1/2.py, symb2.py, families.py, test_families.py, zfam.py,
zfam2.py, zjet.py, zjetf.py, tangent.py, symtest.py, symtest2.py, zmodes.py, vtest.py, second.py, contin.py, gn.py.

## Formulations (by hand, to be checked)
Data: Euclidean R^3, unit n, alpha = n^flat, tau = n.curl n != 0 (alpha contact), Reeb R = curl n/tau,
nu = n - R = -(n x kappa)/tau (in xi = ker alpha; nonzero iff kappa != 0), w = [n, nu] = [R, nu] (in xi).
Strong QS without |B|: u with L_u n = 0, L_u alpha = 0 (<=> S_u n = 0 given [u,n]=0), div u = 0.
(F1) Cartesian, polynomial, first order: unknowns (u, n):  |n|^2 = 1, S_u n = 0, div u = 0, [u, n] = 0
     (7 independent equations, 6 unknowns; gauge = Euclidean motions + u -> const u).
(F2) Burby: tr S = 0, det S = 0, (L_u S) adj(S) = 0 (u alone; n = ker S).
(F3) normal form x(p,s,t): u = x_s, n = x_t; |x_t| = 1 and x_t.x_p, x_t.x_s, det(x_p,x_s,x_t) independent of s
     (4 eqs, 3 unknowns); Killing <=> all x_i.x_j independent of s.  p = flux label (span(u,n) integrable).
(F4) frame (n, nu, w): structure functions metric-free and u-invariant; c_12^3 = 1, c_13^1 = c_23^1 (Reeb);
     metric g = alpha^2 + P b^2 + 2Q b e + W e^2, PW - Q^2 = m^2 (m invariant): only P = |nu|^2 = k^2/tau^2 and Q
     can depend on s.  u(P) = 0 <=> kappa.S.kappa = 0.

## Frenet frame identities (by hand)
e3 = n, e1 = kappa/k, e2 = n x e1.  Then L_u e3 = 0, L_u e2 = -l e2, L_u e1 = l e1 + b e2 with l = u(ln k), and
S = [[-l, -b/2, 0], [-b/2, l, 0], [0, 0, 0]] in (e1, e2, e3).  Killing <=> l = b = 0.

## Plan
E1 homogeneous test: n with a 2-dim Euclidean symmetry (n(x), n(r)) and all frame invariants constant -> 3-dim
   symmetry algebra -> candidate non-Killing u.  (sympy)
E2 linearise (F1) at known non-Killing degenerate solutions (screw pinch div n = 0; Beltrami straight field kappa = 0;
   C4's P1/P2 untwisted): do first-order deformations switch on all three invariants?  (jets mod p)
E3 nonlinear formal analysis of (F1) on the twisted, curved, div != 0 branch (order by order, mod p).
Proof attempts in parallel (frame/Cartan, F4).

## R1. Symbol and first integrability condition of F1 (exact mod 67108859; explore1.py, explore2.py)
Level l unknowns X_l = (u_{l+1}, n_l); the linear part at every level is constant-coefficient (only u_0, S_0, n_0).
Symbol kernel 2l + 8 at every level (l = 1, 2, 3: 10, 12, 14), cokernel C(l+1,2) (automatic: n.[u,n] identity) +
C(l-1,2) genuine (1 at level 3, 3 at level 4, ...): ONE scalar integrability condition, third order in u, appears
(by hand: the syzygy d_z(d_x E_x - d_y E_y) of the [u,n]-rows in the eigenbasis of S_0, z = n_0).  Random lower data
violate it (level 3 not solvable).  Lookahead solve (joint affine system levels l..l+H, exact for l > H):
admissible X_l dims 10, 11, 10, 8, 5 (levels 1-5, H = 2), then level 6 NOT SOLVABLE (seed 0); H = 3: 10, 11, 10, 8,
then level 5 not solvable.  Conditions propagate to low levels; low-level data were random, so not yet conclusive.

## R2. Validation on the degenerate non-Killing families (exact mod p; families.py, test_families.py)
Exact jets (residual 0 to level 9): screw pinch (const pitch angle, f = -2r cot, h = r^2; div n = 0), uniformly twisted
Beltrami n = (0, sin qx, cos qx) with u_c, c = c(x, w) (kappa = 0), C4's P1' (untwisted).  With the true lower jets
and lookahead 3 every level is solvable; admissible X_l dims (levels 1-6): pinch 10,11,10,7,7,7; Beltrami
10,11,10,8,9,10 (c is a function of 2 variables); P1' 10,11,10,6,6,6.  Random generic low-order data: 10,11,10,8,
then inconsistent.  So the solver is sound; the open point is whether SPECIAL low-order data with tau, kappa,
div n != 0 survive.

## R3. Completed-symbol fibre dims d_l(h) (exact mod p; symb2.py).  NB symb.py (fully random data) is meaningless:
the joint matrix at level l with lookahead h depends only on X_{<=h}, and only data ON the truncated variety count.
d_l(h) = dim of admissible X_l seen with lookahead h (levels l..l+h), at fixed lower data; stable in l for l > h.
  generic greedy data (seed 0, valid to X_4):  h=1: 11;  h=2: 10,8,5,4;  h=3: 8,3,3,3;  h=4: 2,2,2,2 (l=5..8)
  screw pinch (div n = 0, frame-degenerate D = E3 - A2 = 0):  h=3: 7,7,7,7;  h=4: 7,7,7,7
  P1' (untwisted):                                             h=3: 6,6,6,6;  h=4: 4,4,4,4
So the generic branch shrinks with each lookahead (11 -> 4 -> 3 -> 2): heading to finite type; the degenerate
families keep larger fibres.  Greedy generic data become inconsistent at level 5 (lookahead 3) = where the level-8
conditions on X_4 turn quadratic (X_4 X_4 enters level 8): not yet a proof of emptiness.

## R4. COUNTEREXAMPLE to Conjecture T (exact; counterexample.md, zfam.py)
n, u independent of z: chart ubar = d_s, nbar = d_t, X_t = T/h, X_s = aT + bN, a = F(s)g(t) + G(t), Riccati
F' = c2F^2 + c1F + c0, ODEs (1)-(3) for (h, G, b); u = d_s - F d_z, n = d_t + (g/h) d_z.  tau = -n3^2 (G/g)'/j,
div n = j'/j, c = u.n = G/h.  Cartesian residuals of |n|^2-1, S_u n, div u, [u,n] vanish to degree 7 (p = 67108859)
and 8 (p = 33554393); twist, kappa, div n, S_u non-zero at the base point.  B = Phi(psi) n/j(t) is strong QS with
J.B != 0, |B| non-constant on surfaces; flux surfaces z = U(s) + V(t) + const (graphs, not tori).  n has the Killing
symmetry d_z: irrelevant for nested tori (counterexample.md, Consequence 2), so the class-(b) statement is T'.

## R5. Arbitrary-function sub-family (exact, zfam2.py) and tangent space at a family point (tangent.py)
|nbar| const branch: G = R cos(k1 t + phi) + k0/k1, b = -R sin(..), F(s) ARBITRARY: Cartesian residuals zero to level
7, both primes; tau = n3^2 k1 h/g const != 0, div n = k1 cot(k1 t + phi).  Force balance impossible there (B(C) != 0).
Tangent space of the jet variety at a Riccati-family point (zjet.py: Cartesian jets via series reversion), dims of
L-jets extendable to level M (L = -1, 0, 1, ...):  M=7: 3,10,20,31,41,48,54;  M=8: 3,10,20,31,40,44,49;
M=9: 3,10,20,31,36,36,40,...;  M=10: 3,10,20,26,26,26,26,30;  M=11: 3,10,16,17,17,17,17,17,21 (tangent_zfam.txt).
So the formal variety is finite-dimensional at the family point (<= 17; the family itself: ~13 = 10 ODE/Riccati
constants + 3 rotations; u-scaling, dilation and planar translations are inside the 10).
First-order symmetry test (symtest.py, M=11, L=5): of the 17 tangent directions, 14 keep a Killing symmetry to first
order (d_z delta in span{L_eta(u,n)}), 3 do not.  M=12 (symtest_M12.txt): again 17 and 14, so the 5-jet tangent space
has converged (17).  But that test asks the PAIR (u,n) to stay symmetric; T' only concerns n (directions changing u
alone, e.g. further frame symmetries, are irrelevant).  symtest2.py (M=11, L=5): u-only directions 2 (= span(u, d_z):
the frame symmetry algebra of n is 2-dim there); n keeps a Killing symmetry to first order on 14 of the 17 directions:
3 FIRST-ORDER NON-SYMMETRIC deformations of n exist.  Do they integrate (rank-2 = counterexample to T') or are they
obstructed?  Float continuation contin.py (zjetf.py = float family point, residual 4e-14): LM from x0 + eps*random at
M=11, symmetry breaking of n on <=3-jets measured by the smallest Killing singular value (~eps: unobstructed in W_11;
~eps^2: obstructed).  Running (contin_M11_e2.txt, _e3.txt).
zmodes.py (M=11, L=5): 11 of the 17 directions have d_z dn = 0 (= the family's z-independent directions: 10 ODE/Riccati
constants + rotation about e_z), ALL 17 have d_z^2 dn = 0: the 3 non-symmetric directions are z-LINEAR drift modes
dn = z dn_1 + dn_0 with dn_1 tangent to the family (first-order 'modulation' of the family parameters along z).
If they integrate: 'modulated' configurations with rank-2 invariants = counterexamples to T'.
contin.py results (M=11, Lt=4, 2 trials each; finished during the pause): eps=1e-2: LM stalls at |F| ~1e-5 after 40 it,
|x*-x0|_low 0.12-0.14, smallest Killing sv of n 0.02-0.03;  eps=1e-3: |F| ~1e-7 after 40 it, |x*-x0|_low 5-7e-3, smallest
Killing sv < 5e-3 (printed with 2 digits).  INCONCLUSIVE: not converged, too little precision; slow LM convergence
itself hints at a singular point of W_11.  Rerun with more iterations, full precision, saved x* (next).
Float GN (tjf.py, gn.py; tjf validated: pinch residual 7e-16, Jacobian = FD to 6e-12): from random starts converges
trivially at M=5 (W_5 is huge), does NOT converge at M=8 in 60 LM steps (|F| 5e-2, slowly decreasing).

## R6. Lemma F (proved by hand, lemma_tori.md) and the first-order frame-symmetry test (vtest.py)
Lemma F: on a solid torus of nested flux tori (dense irrational), with div n and c = u.n not identically 0 on any
torus, every (global) frame symmetry xi of n (L_xi n = 0, L_xi n^flat = 0, div xi = 0) is a constant multiple of u.
Proof: volume-preserving line-preserving flows fix each torus; xi = a u + b n, a, b flux functions; div xi = b div n
=> b = 0; L_xi alpha = c a' dpsi => a' = 0.  For analytic n, Killing symmetries are global (e(3)), so in class (b) n has
no Killing symmetry even locally: the counterexample families are irrelevant there.  Local non-Killing second
symmetries (monodromy) not excluded.  Relevant statement: T'' (rank-2 invariants => Killing).
vtest.py (M=11): V(n) at the family point = Killing + u + structural junk (level 8: 24, level 9: 25, generic 23/24);
so 'keeps a frame symmetry to first order' = 'keeps a Killing symmetry': the 3 drift directions keep NO frame symmetry
(if they integrate: rank-2 configurations, i.e. counterexamples to T'').
second.py: exact second-order test along the drift directions at M=11 (F quadratic, junk enters affinely since
Q(junk, junk) lives above level 11 - checked: 0).  Result (second_sym.txt, second_ns.txt): cokernel of J = 294
(= 286 automatic n.[u,n]-identities + 8); for random symmetric AND random generic kernel vectors v,
W.Q(v,v) = 0 identically: second-order condition VACUOUS, W_11 is smooth (to 2nd order) at x0 with 73-dim tangent
space.  So the drift directions are unobstructed at second order within W_11; whether they survive deeper levels
(junk x junk enters from level 12 on) is the open point.  M=12 running (second_ns_M12.txt).
Interpretation if they survive: 'modulated' configurations (family parameters P varying along z, dP/dz in the 6-dim
admissible drift space D(P)) with rank-2 invariants = counterexamples to T''.  Then the twisted case of class (b)
cannot be closed without force balance.
