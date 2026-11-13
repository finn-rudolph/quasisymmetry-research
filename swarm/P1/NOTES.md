# P1 NOTES (local rigidity by prolongation)

STATUS, SECOND INSTANCE (13 Nov, 07:20-08:30; sections R17-R34 at the end). Theorem A accepted by P2 (23:30).
(1) Referee log, everything on the orchestrator's list is now read. ACCEPTED: C3 Theorem B (analytic case; R17);
    C6 Lemma 2, 2b, 3a, 3b (R18, R22; 3b's t-contact step made rigorous by differentiating T itself); C7
    toroidal_seed_rigidity (step (i) corrected; R20), resonant_vacuum_lemma (hand parts + certificate rerun; R31),
    harmonic_morphism_class (R32); P2 Lemma R, Lemma E (R23); C2 axis proof Step 6 (R26); C1 zero_axis_rigidity (logic
    and kernel lemma; CAS not rerun; R28); C4 lemmas L1, L2, L6, L7 (R29); C8 junction lemma (R30).
(2) Class (b), new facts: the sheared theta-pinch family (only known exact non-symmetric QS solutions) is
    infinitesimally rigid inside QS-MHS (R21, R27; float64, N = 10); at the unsheared theta-pinch the first-order QS
    deformations are known in closed form (R34, by hand, matches the jet counts): for C != 0 none is non-isodynamic,
    for C = 0 exactly one (uniform taper = the "+1"); translation-symmetric seeds are rigid, d_QS = d_sym (R33).
    Form of the hidden condition: square obstruction, O_2(J) d_s(E,F) = 0 (R25).
(3) Class (c): nonlinear rigidity near seeds reduced to one missing structural rank bound (R24).
Open: class (b) in general (no proof, no candidate); second-order analysis at the theta-pinch (R34, "mixed
component"); class (c) nonlinear; C^k below 9.  Scripts of this instance: ref_theoremB.py, pinch_deform.py (+ env
PINCH_F, PINCH_K), pinch_diag.py, transl_seed.py, mixed_probe.py.

STATUS (00:50, 13 Nov): Theorem A proved (swarm/P1/theoremA.md): nonlinear local rigidity near generic
Solov'ev seeds, with an explicit Zariski-open rigid set and an explicit list of what a counterexample must
satisfy. No global nonexistence proof. Not yet refereed by P2 (asked 23:50).

Summary of results (details in sections R1-R15 below)
 1. Normal form reduced to two functions: g = beta^2/b + gamma, unknowns E = |grad psi|^2, F = grad psi.grad s
    (R1-R3). Ricci tensor symbolic; Raychaudhuri component is first order (R4).
 2. Theorem A (R7-R9, theoremA.md): for C != 0 and the label with L_u B^flat = 0, v = d_s(E,F) solves its own
    linearisation with (b,w,C,p') fixed; kernel = V(B)/Killing, V(B) = {zeta: div zeta = 0, (sym grad zeta)B = 0}.
    Exact rank mod p at N = 6 + symbol lemma (dim 5 always) => every QS equilibrium jet-close at one point to
    one of six Solov'ev seeds is Killing-symmetric there. Counterexample classes (a)-(e) listed in the file.
 3. Poloidal seeds (C = 0): kernel = gauge alpha(psi)u + exactly one more element, identified in closed form
    (zeta = phi d_Z + f d_phi, multivalued around closed poloidal lines) (R11, R13).
 4. C = 0 on tori forces D = 0 (R12); branch C = 0, D != 0 has no symmetric members (R10) but is empty on tori.
 5. No flexible member found in Solov'ev families scanned over whole small prime fields (R14).
 6. Class (c) (C, D per line): linearised weak-QS deformations of seed A are only relabellings, exact mod p,
    needs N >= 9 (R15); nonlinear statement open.
 7. Referee: C3 resonant lemma, C1 I/T lemma, C4 non-Killing example, C2 axis proof Steps 1-5: correct.

How to reproduce: swarm/sw run P1 swarm/P1/ricci_kk.py; linop_build.py; seed.py (checks Ricci = 0 on the seed);
test_matrix.py; rigid_rank.py 9 A C D; kernel_proj.py 9 A; symbol_kernel.py; kernel_pol.py 8;
P1_PRIME=31 scan_family.py f0; ext_kernel.py 10 A.

Next steps for a successor
 a. (done, R16) helical seeds.
 b. Class (b): extract the obstruction at N = 6 (the 2-dim kernel at N = 5 is killed by a 2 x m matrix O(J));
    its 2x2 minors are the PDEs every non-symmetric solution must satisfy; test solvability of {Phi = 0, rank O <= 1}.
 c. J.B = 0: exact second-order obstruction of the "+1" element; openness of "dE = 0 on the kernel".
 d. A structural bound for the high-degree block of the extended kernel (would make R15 rigorous over Q).
 e. Global use of Theorem A: an analytic solution with ONE jet in R is symmetric everywhere; find such a jet
    from near-axis data (P2) or show jets on a regular axis are generically in R.

## Conventions
Adapted coordinates (psi, s, t): u = d_s, B = d_t, unit Jacobian. psi is any flux label, p = p(psi),
pp := p'(psi). B^flat = beta = W dpsi + C ds + b dt, b = |B|^2 = b(psi,t), C = u.B = C(psi),
W = w(psi,t) + lam(psi) s, w_t = b_psi + pp, lam = W_s (lam = C' - D for psi = p). All hand-derived with
differential forms (d beta = i_J mu; i_B d beta = -dp) and agreeing with C6's verified LEMMA.

## Done

### R1. Kaluza-Klein split along B (hand proof, evidence: proved; code check ricci_kk.py asserts)
g = beta^2 / b + gamma,  gamma = gamma_ab dy^a dy^b, y = (psi, s), det gamma = 1/b.
Equivalently the inverse metric is the Gram matrix of (grad psi, grad s, grad t):
  g^{psi psi} = E = |grad psi|^2, g^{psi s} = F = grad psi . grad s, g^{ss} = H = (b + F^2)/E  (since
  |grad psi x grad s|^2 = |B|^2 = b), g^{ta} = -(W g^{psi a} + C g^{sa})/b, g^{tt} = (1 + beta_a beta_b g^{ab}/b)/b.
So the ONLY unknowns of 3 variables are E, F (a map into the hyperbolic plane SL2/SO2, tau = (F + i sqrt b)/E).
Eulerian form of the whole problem (lam = 0):  grad psi x grad s = w grad psi + C grad s + b grad t,
grad psi . (grad s x grad t) = 1.

### R2. What "Euclidean symmetry" means here (proved by hand)
L_u g = d_s g_ij. If u = k(psi) xi, xi Killing: U_s = 0, V_s = kappa U, G_s = 2 kappa V, lam = kappa C,
kappa = k'/k. If C != 0 one can relabel psi so that lam = 0 (C6 has the same). Then
  S = (1/2) L_u g = (1/2) d_s gamma  (traceless, kernel B), and  u Killing  <=>  E_s = F_s = 0.
In an orthonormal frame e0 = B/|B|, e1 = grad psi/|grad psi|, e2 = e0 x e1:
  S = sigma1 (e1e1 - e2e2) + sigma2 (e1e2 + e2e1),  sigma1 = -u.grad ln|grad psi|.
For C != 0: Killing <=> |grad psi|^2 and grad psi . grad B are u-invariant (Gram matrix of grad psi, grad t).
If C == 0 on an interval and D != 0 there, NO Euclidean-symmetric solution has this u (lam = -D != kappa C = 0).

### R3. Lagrangian / Newton form (proved by hand)
x_tt = grad P, P = p + b/2 = P(psi,t): x_tt.x_psi = P_psi, x_tt.x_s = 0, x_tt.x_t = P_t, det(x_psi,x_s,x_t) = -1.
Field lines are Newtonian trajectories in the potential -P, with energy -p. Consequences: geodesic curvature
of field lines in the flux surface kappa_g = -C b_t /(2 b^{3/2} |grad psi|); C = 0 <=> field lines are
geodesics of the flux surfaces.
Remark (loophole for closed-line lanes): the "symmetry field" definition (div u = 0, B x u = grad p,
u.grad B = 0) only gives B.grad(u.B) = 0 locally; u.B = c(psi, s) may vary from line to line if all lines
are closed. Then g_st = c(psi,s), W = w(psi,t) + Lambda(psi,s). The swarm's two-term form assumes C = C(p).

### R4. Ricci tensor (symbolic, ricci_kk.py -> ricci_kk.pkl; ricci_struct.py, show_rtt.py)
Numerator sizes: R_psipsi 481 terms, R_psis 318, R_psit 195, R_ss 188, R_st 112, R_tt 72.
Key structural fact: R_tt = Ric(B,B) contains NO second derivatives of E, F. It is the Raychaudhuri equation
tr((grad B)^2) = Laplace(P), a first-order PDE:
  -b^2 [ (F E_t - E F_t)^2 + b E_t^2 ] + (linear in E_psi,E_s,E_t,F_psi,F_s,F_t) + algebraic = 0,
the quadratic part being -(hyperbolic norm)^2 of d_t tau (shear of B).
E_ss, F_ss occur only in R_psipsi, R_psis, R_ss.

### R5. s-derivative of Raychaudhuri (hand derivation, not yet machine-checked)
For lam = 0, M = grad B, S = sym grad u:  (R1)  B.grad(tr(M S)) + tr(M M^T S) + (div S).(B.grad)B = 0,
a first-order linear equation for S. With the Saint-Venant equations inc(S) = 0 (whose characteristic
covectors are all xi perp B, kernel S = xi a + a xi, a = e0 x xi) the joint characteristic variety is the
single direction xi || curvature vector of the field line.

### R6. Why brute force is deep (count, heuristic)
Slice formulation at s = const: unknowns (E,F,E_s,F_s)(psi,t), b, w, profiles; constraints C1..C4 plus the
tower d_s^k(Raychaudhuri). Unknown jets at weight n: 5n+7; equations 5n-4+(n-1)(n-2)/2. Equations overtake
unknowns only at n ~ 6-7, i.e. ~5 s-derivatives of Raychaudhuri. Consistent with the report (N=12 needed).
A closed-form compatibility condition by brute force is out of reach by hand; needs machine algebra or an idea.

## Dead ends
- Cheap integral identities: all reduce to int d_s(...) = 0 (no sign-definite term found).
- Linear rigidity at a seed does NOT imply nonlinear local rigidity by semicontinuity alone (junk directions:
  rank of the high-order block can jump at non-symmetric backgrounds). Written down so nobody claims it.

## Next steps
1. Referee the lemmas/claims listed by the orchestrator (C1, C2, C3, C4).
2. Exact (rational / modular) rank certification of infinitesimal rigidity at a rational Solov'ev seed.
3. Probe the nonlinear jet variety in the (E,F) formulation with E_s(0) != 0 imposed (far from symmetry).
4. Sub-branches: C = 0 (field lines geodesic), E_s = 0 (u intrinsic isometry of flux surfaces).

## R7. KEY IDEA (22:45): nonlinear local rigidity from one exact rank computation
Normalised label (C != 0, lam = 0): the flatness system Phi[y; pi] = 0 for y = (E,F) has coefficients
pi = (b, w, C, p') that do not depend on s, and no explicit s. Hence for ANY solution, v = d_s y solves the
linearised system L_{y,pi} v = 0 with delta pi = 0 EXACTLY. Taylor-expand at a point: M_N(J) vhat = 0, with
M_N polynomial in the jet J of (y, pi). "ker M_N(J) = 0" is an open condition on J. So:
  Theorem A (scheme). If ker M_N(J0) = 0 at the jet J0 of a symmetric seed, every QS-MHS solution whose jet at
  some point is close to J0 has d_s y = 0 near that point, i.e. u is Killing there. No analyticity needed.
  Corollary: every non-symmetric solution (C != 0) has all its jets in the proper subvariety rank M_N < full.
No junk problem: full column rank of the whole truncated matrix is itself open. A full-rank certificate mod a
prime p is rigorous over Q (rank over Q >= rank mod p). There is no gauge kernel when C != 0 and b_t != 0
(s -> s + alpha(psi) changes w by -C alpha'; t -> t + beta(psi) changes b).
Plan: (a) exact seed series in adapted coordinates from a Solov'ev equilibrium (flow of B in power series,
arithmetic mod p); (b) linearised Ricci operator from ricci_kk.pkl; (c) rank of M_N mod p.

## R8. RESULT (23:10): exact kernel computation at Solov'ev seeds (serp.py, seed.py, linop_build.py,
## rigid_rank.py, kernel_proj.py; arithmetic mod p = 67108859, rigorous for full-rank claims)
- seed.py builds the adapted-coordinate jets of a Solov'ev equilibrium exactly (flow of B in power series);
  the six symbolic Ricci numerators vanish identically on it (exact check of normal form + Ricci code).
- M_N = linearised flatness operator on v = (dE, dF), delta(b,w,C,p') = 0, Taylor degree <= N.
  Generic seeds A, C, D (c2 != 0, C != 0, b_t != 0): dim of the projection of ker M_N to K-jets:
    N=4: [2,6,7,7,12]   N=5: [2,2,2,2,2,7]   N>=6 (checked to 9 for A): 0 for all K <= N-1, 5 at K = N.
  So the (N-1)-jet of any kernel element vanishes for N >= 6; the 5 remaining dimensions are the kernel of the
  principal symbol at top degree (characteristic covectors: xi || grad_perp P, and the isotropic pair
  e1 +- i e2 with multiplicity 2; hand computation gives dim g_N = 5 for every background with curvature != 0).
- Control seed B (c2 = c4 = 0: Psi = Psi(R), cylindrical, isodynamic): kernel grows with N (not rigid), as it must.
- Consequence (Theorem A, to be written in theoremA.md): every QS-MHS solution whose 8-jet (adapted coords,
  normalised label) at some point is close to that of seed A/C/D has d_s(E,F) = 0 near that point: u Killing.
  Openness needs the symbol rank to be locally constant: dim g_N <= 5 nearby by semicontinuity, >= 5 by the
  structural computation (to be double-checked at random principal data).

## R9. Theorem A written (theoremA.md) (23:35)
Lemma S (symbol kernel has dim >= 5 for every jet, by hand; = 5 at random data, symbol_kernel.py) closes the
openness gap. test_matrix.py verifies the matrix builder. Theorem A: nonlinear local rigidity near Solov'ev
seeds A, C, D; generic axisymmetric equilibria by Zariski-openness; explicit necessary condition for any
non-symmetric solution with C != 0 (rank M_6(J) deficient at every point).

## R10. Branch C == 0, D != 0 is symmetry-free (hand proof)
If (B,p) is invariant under a Killing field xi and |B| is not constant on surfaces, then xi is tangent to the
surfaces and xi.grad|B| = 0, so xi = k u, and curl(B x xi) = 0 gives k = k(p); then L_u B^flat = (k'/k) C dp.
With C == 0 this forces C' - D = -D = 0. Hence: a QS equilibrium with u.B == 0 and J.B = -D(p) B^2, D != 0,
non-isodynamic, has NO Euclidean symmetry. Either this branch is empty (a lemma to prove) or it contains the
answer. Boozer meaning of C = 0: N I + M G = 0 (e.g. quasi-poloidal with zero net toroidal current).
Normal form there: beta = (w + lam s) dpsi + b dt, lam = -D: explicit s, Theorem A does not apply.
TODO: test formal solvability of this branch (nonlinear jet solve).

## R11. More exact kernels (kernel_pol.py, mod p, N = 5..8) (23:30)
- Three more generic Solov'ev seeds E, F, G (G has c2 = 0, f0 != 0): same as A, C, D: kernel projection on
  jets of degree <= N-1 is 0 for N >= 6. So six generic seeds are rigid (Theorem A applies to each).
- Purely poloidal seeds Pol1, Pol2 (f0 = 0: C = 0 = D, J.B = 0): projection dims on K-jets are
  [1, 3, 4, 5, 6, 7, ...] for all N = 5..8, i.e. (K+1) + 1 for K >= 1: the gauge kernel dF = alpha'(psi) E
  (zeta = alpha(psi) u is in V(B) iff C = 0) plus EXACTLY ONE extra element with zero 0-jet and non-zero
  1-jet. This is the report's "+1" deformation (quadratic in the toroidal angle), now exact and with
  delta(b, w, p') = 0. It persists to N = 8, so it is not killed at the linear level.
- Reformulation (agrees with C4): kernel of L_{y,pi} = V(B)/Killing, V(B) = {zeta: div zeta = 0,
  (sym grad zeta) B = 0}; it depends only on the direction field B/|B|. For a QS equilibrium in the normalised
  label u is in V(B), [u, B/|B|] = 0, and u preserves the 1-form (B/|B|)^flat, hence also the vector kappa*b
  (binormal times curvature) and the 1-form kappa*n^flat. In the Frenet frame S = sig_b (bb - nn) +
  sig_nb (nb + bn) with sig_b = u.grad ln(kappa): rigidity <=> field-line curvature u-invariant and sig_nb = 0.

## R12. Torus lemma for C = 0 (hand proof)
If the u-orbits are closed with period T(psi): x(psi, s+T, t) = x(psi, s, t); d/dpsi and dot with x_t give
W(s+T) - W(s) = -T' C, i.e. lam T = -T' C. On a compact flux torus with |B| not constant the u-orbits are closed
(else dense, |B| constant). Hence C == 0 implies lam = 0, D = 0: on tori the branch "C = 0, D != 0" (R10) is
empty, and C = 0 means J.B == 0 (lane C2). Meaning of C = 0: zero geodesic curvature, no Pfirsch-Schlueter
current (J_par/B = -D(p)), any such equilibrium satisfies the two-term form trivially.

## R13. Scope update + scans (23:55)
- theoremA.md now has "Exactly what is covered" (R = {rank M_6(J) = 163}, six seeds) and "What a counterexample
  must satisfy" (classes a-e). P2 asked to referee.
- Class (c) (closed lines, C or D per line) is NOT reachable by the Theorem A mechanism: W = w(psi,t) +
  Lambda(psi,s) makes the equation for v = d_s y inhomogeneous, and in the extended linearisation (with
  delta W, delta C functions of (psi,s)) the element zeta = u itself is always in the kernel, so nothing follows.
- Explicit form of the "+1" at poloidal seeds: zeta = phi d_Z + f(R,Z) d_phi with B.grad f = -B_Z/R^2
  (h = L_zeta g = 2 R^2 nu d psi . d phi, d nu ^ d psi = -2 R^-3 dR ^ dZ); f is multivalued around a closed
  poloidal line (oint dZ/R^2 != 0), so this element is local only. All kernel elements at a poloidal seed have
  delta E = 0. Openness of "delta E = 0 on the kernel" is NOT proved (the extra element may tilt), so no
  Theorem A' for J.B = 0 from this alone.
- scan_family.py (serp.py now takes the prime from env P1_PRIME): scan a one-parameter Solov'ev family over
  ALL values in a small prime field. First run p = 31, parameter f0: 30 seeds, all have zero kernel on jets of
  degree <= N-2 at N = 6; at f0 = +-15 one extra kernel vector sits at degree N-1 for every N = 6..9 (symbol-type
  accident, still rigid: one_seed.py). More primes/parameters running -> scan_family.txt.

## R14. Small-field scans for flexible Solov'ev equilibria (scan_family.py -> scan_family.txt; one_seed.py,
## artefact_check.py) (00:20)
Parameters f0, c2, Z0 of seed A over ALL values in F_31, F_37, F_41 (about 300 seeds), N = 6.
- Every seed is rigid (kernel of M_6 has zero projection on jets of degree <= N-3; mostly <= N-1) EXCEPT seeds
  with a massive kernel (29+42 or 21+26 dimensions), which are finite-field artefacts: in each of the four
  cases checked b = |B|^2 = 0 or E = |grad psi|^2 = 0 mod p, impossible over R.
- A few seeds have 1-2 extra kernel vectors at degrees N-1, N-2 for every N (e.g. p=31, f0=+-15; p=37, c2=17):
  symbol-type accidents on a codimension-1 set of jets; low-order jets of v are still forced to vanish. They are
  outside R = {rank 163} but any solution through such a jet has generic jets at neighbouring points.
- So: no flexible member (bifurcation candidate) of the Solov'ev family with C != 0 was found; a codimension-1
  flexibility locus in these one-parameter families is ruled out with good probability (a non-constant
  discriminant has a root mod p for a positive fraction of primes; 9 scans, none). Evidence, not proof.
- REFEREE done: C2 proof_axis_rigidity.md Steps 1-5 correct (Step 6 not certified); C3 resonant lemma, C1 I/T
  lemma, C4 non-Killing u example: correct.

## Guidance for jet searches (from Theorem A's depth)
Formal non-symmetric deformations with fixed (b,w,C,p') exist up to degree 5 in v = d_s(E,F) (2-parameter
family at N = 5), and die at degree 6 = 8-jet of the metric = about the 9-10-jet of (B,p). Any nonlinear jet
search truncated below order ~10 in B will find spurious non-symmetric jets; residual floors only appear beyond.

## R15. Extended kernel (class (c): C and D per line) at generic seeds (ext_kernel.py, exact mod p) (00:40)
Columns: v = (dE,dF)(psi,s,t) plus dLambda(psi,s) (= d g_psi,t, D per line) and dc(psi,s) (= d g_st, C per
line). Trivial family zeta = alpha(psi) u: K+1 dims on K-jets. Seeds A, C, projection dims on K-jets:
 N=5: [4,13,21,27,36,49]  N=6: [4,13,20,23,29,39,53]  N=7: [4,13,18,19,21,27,38,53]  N=8: [4,10,11,12,13,14,20,32,48]
Not yet stabilised at N = 8 (deeper than the flux-function case); N = 9, 10 running.
Result (N = 9, 10, seed A): projection dims = [1,2,3,4,5,6,7,(8),...] = K+1 for all K <= N-3: the extended
kernel is exactly the trivial family zeta = alpha(psi) u on low jets. Consequence (linear, "Lemma C"): for any
one-parameter family of local weak-QS solutions through seed A, even with C and D varying from line to line,
the first-order deformation ydot has d_s(dc) = 0, d_s(dLambda) = alpha'(psi) C, d_s dE = 0, d_s dF = -alpha' E:
symmetric up to relabelling. Evidence level: exact mod p = 67108859. NOT a rigorous statement over Q: unlike
Theorem A there is no structural bound for the rank of the high-degree block here, so the one-sided
inequality rank_Q >= rank_p does not certify a projection dimension. And it is only linear: the nonlinear
d_s-trick fails in class (c) (zeta = u is always in the extended kernel at the solution itself).
Depth: the extended problem stabilises only at N = 9 (flux-function case: N = 6).

## R16. Helical seeds (seed_helical.py, exact mod p) (01:05)
psi_h = a(r) + delta (h(r) cos m xi + g(r) sin m xi), xi = theta - k z, a, h, g series solutions of the helical
GS ODEs about r0 with rational Cauchy data; B = (u_h x grad psi_h + Ch u_h)/(1+k^2r^2). All asserts pass (flow,
det g = 1, C and p' independent of t = QS + force balance). Four seeds (m = 2, 3; two at a stellarator-symmetric
base point with b_t(x0) = 0, two with generic phase): ker M_N has zero projection on jets <= N-1 for N = 6, 7
(N = 5: [2,2,2,2,2,7] generic phase, [1,3,3,3,3,8] symmetric point). So Theorem A holds near helical equilibria
too; theoremA.md updated (ten certified seeds: six axisymmetric, four helical).

# ===== SECOND P1 INSTANCE (from 13 Nov 07:20) =====

## R17. Referee: C3 Theorem B (theorem_closed_line_symmetric.md): ACCEPTED (analytic case)
Read line by line. Re-derived by hand: kappa n = grad P/b^2; Schief reduction r_T = r_s x r_ss; the linearised LIE
in the Frenet frame (all three components, with t_T = -kappa tau n + kappa_s bn, n_T.bn = kappa_ss/kappa - tau^2);
h_s, h_T formulas; Galilean shift giving (3); Step 5 (I, II in (s,T)); Step 6 stacking incl. type B (plane/sphere/
cylinder). Independent sympy (ref_theoremB.py, not using C3's pickle): compatibility (2) holds; on (3) with c'=0,
W_s = 0 determines x_ss (denominator 4y^2) and then D_s v = 0, (ln kappa)_T = -v x, y_T = -v y_s (travelling wave).
Remaining gaps (smooth non-analytic only, partly flagged by C3): lines with y = tau - Omega/2 == 0 or kappa_s == 0
on a sub-interval only; accumulating interfaces between leaf types A/B. H3 is automatic for closed lines.

## R18. Referee: C6 Lemma 2, 2b (lemma2_branchA.md) and Lemma 3a (lemma3_branchB.md): ACCEPTED
- Re-derived by hand the second fundamental form (l, m, n) of the flux surfaces from the normal form; Lemma 2 steps
  0-4 (Fourier argument in s on the torus, both cases C != 0 and C == 0) and Lemma 2b (local, J.B = 0: coefficient 3/4
  of d_s(alpha_t^2) re-derived; straight-line sub-case with parallel surfaces, d^6 and d^3 coefficients) checked line by
  line. Reran branchA_linear.py: identities (A1), (A2) and the two C = 0 identities hold (exact symbolic).
- Lemma 3a: Bezout argument checked; reran branchB_C0_show.py: R (conic in (U, g=U_t/U), leading coefficients
  2ab^2n, 6a^3b^3n: ellipse) and R' (U^2 g term 16a^2b^4n, no g^3, no U^3) are as stated. Not re-derived by me: the
  five single-surface equations themselves (C6 checks them against the 3D Riemann tensor in branchB_surface.py).
- Net: a non-symmetric solution needs U_s != 0 (on tori for C != 0; locally for J.B = 0), and for J.B = 0 also
  alpha_s != 0.

## R19. Class (b) probe at the sheared theta-pinch (pinch_deform.py, float64) -- in progress
Seed: the report's sheared theta-pinch (exact, isodynamic, non-symmetric, Killing defect 8e-2). Linearised full QS
system at the seed (N=6, C0=0): a first-order deformation with B.grad b != 0 exists (non-isodynamic functional has one
non-zero singular value on the kernel). Nonlinear: freeze the 1-jet of (B,psi) with B.grad b = 2 d2 b at x0, LM on the
rest. N=6: converges quadratically (spurious, expected). N=8: crawls (d2=.05: 1.5e-7 after 200 its; d2=.1: 1.9e-8
after 400 its), Killing defect stays 9e-2. Undecided; N=10 and a better solver needed.

## R20. Referee: C7 toroidal_seed_rigidity.md (formal rigidity of grad(phi)): ACCEPTED with one correction
All formulas re-derived (b_n, the order-n triple product -R^-3 d_Z psi0 d_phi b_n, the mode analysis c(Z) R^{-m^2},
m = +-1, c'' = 0; 4 real parameters = 2 translations + 2 tilts). Step (i) as written is wrong in its justification:
grad chibar_n . grad psi0 = 0 makes chibar_n constant along the GRADIENT lines of psi0, not along its level curves, so
"constant on level curves + maximum principle" does not apply. Correct argument (same conclusion): grad chibar_n is an
axisymmetric divergence-free poloidal field tangent to the nested closed curves, hence = A'(psi0) grad(phi) x grad(psi0)
(Stokes stream function A = A(psi0)), of one sign along each closed curve, and its circulation vanishes (chibar_n
single valued), so A' = 0, chibar_n = const. Lower-order psi_j (j < n) are axisymmetric, so they do not enter.

## R21. RESULT (float64): the sheared theta-pinch family is infinitesimally rigid inside QS-MHS (pinch_deform.py)
Linearisation of the full one-system QS-MHS jet system (C, D free profiles) at the sheared theta-pinch
(f generic cubic in (x,w), a = 0.8 x, x0 = (.4,.25,.1); C0 = 0, 0.3, 0.5):
  N=6:  d_QS(K=1..5) = [10,17,21,27,38], non-isodynamic functional d(grad b x grad psi)(x0) != 0 on the kernel (spurious);
  N=8:  d_QS(K=1..7) = [7,10,14,19,25,33,46], functional = 1e-12 on the 85-dim kernel;
  N=10: d_QS(K=1..7) = [7,10,14,19,25,32,40], functional = 1e-12 on the 112-dim kernel (sv gap 8e-7 / 3e-15).
(K+1)(K+2)/2 + 4 = 7,10,14,19,25,32,40 is exactly the K-jet tangent dimension of the family itself: delta f(x,w), the
shear k, the phase a0 (= rotation about e_x), and the two rotations not absorbed in f.  So every first-order QS
deformation of the sheared pinch stays in the family: none is non-isodynamic, none has curved lines.
Nonlinear check: LM + truncated-SVD Gauss-Newton with a frozen non-isodynamic 1-jet (B.grad b = 2 d2 b at x0,
d2 = .05,.1,.2): converges at N=6 (spurious), does not converge at N=8 (crawl at 1e-7..1e-8; the residual sits on one
singular direction with sigma ~ 2e-5 and the Gauss-Newton step is rejected by the quadratic terms).
Meaning for class (b): the only known exact non-symmetric QS solutions are not limits of non-isodynamic ones;
like the symmetric component (Theorem A) the isodynamic one is isolated at jet level.  Evidence: numerical.
Dead end noted: LM/GN crawl diagnostics alone cannot separate a floor from a slow valley; use the linear count.

## R22. Referee: C6 Lemma 3b (lemma3_branchB.md, C != 0, shift s-independent => Killing): ACCEPTED
Logic checked: s-orbit at fixed (psi,t) in the curve {R1=R2=0}; non-constant U => branch at U = infinity; Newton
polygon of T (points (j, deg_U) = (3,3),(2,6),(1,7),(0,10)) has exactly the edges p=3 (c*) and p=2 (c^2=-3a^2 b), all
three edge roots simple; s-contact condition is rigorous as written. t-contact (the delicate step 4): rigorous if one
differentiates T itself (coefficients smooth in t, no factorisation needed): Q := T_U U_t + T_{U_t} F2 + T_t vanishes
on the orbit, hence on Gamma, hence on the branch, giving F2 = G'G - T_t/T_{U_t} with T_t/T_{U_t} = O(U^p) because the
edge roots are simple. Reran branchB_branches2.py: top forms as stated (p=3: e_st -> -14 a^3 b^7 n/(C b_t) at c*,
uses only the s-contact; p=2: cod_b -> 8 a b^3 b_t c^2). Not re-derived: the polynomials e_tt, e_st, gauss, cod_b, T.
Open sub-cases (C6): alpha_t == 0, n == 0.

## R23. Referee: P2 lemma_ellipse.md (Lemma R, Lemma E): ACCEPTED
Lemma R (u = Killing xi_psi on each compact flux torus, C != 0 => xi_psi independent of psi): every line checked
(div u = grad psi.eta, 2SB = grad psi (eta.B), closed subgroup of O(3) of dim 1, lambda C = 0). Correct.
Lemma E (u-orbits harmonically traversed ellipses => coaxial circles => axisymmetric): Fourier modes of (1),(2)
re-derived (a_t.a_t = a_t.a = x0_t.a_t = x0_t.a = 0); null-vector fact re-derived with nu_t = c nu + d e3,
e3_t.nu = -d: beta d = 0, beta_t = -A d => d = 0; case I elimination alpha^2 zeta (|zeta|^2/|a|^4 - 1) = 0; case II
mod-2 degree argument and the intersection of the two cosine graphs. Correct as written.

## R24. Class (c) (closed lines, D per line; C3's open step): conditional reduction, NOT a theorem yet
System (B): W = w(psi,t) + Lambda(psi,s), unknowns (E,F)(psi,s,t) and Lambda(psi,s), data pi = (b,w,C,p').
No explicit s, and the group s -> s + alpha(psi) acts on solutions with pi fixed: (E,F,Lambda)(psi,s,t) ->
(E, F + alpha' E, Lambda - alpha' C)(psi, s - alpha, t). Hence at ANY solution the extended linearisation contains
Rel = { alpha d_s(y,Lambda) + alpha' (0, E, -C) }, and v = d_s(y,Lambda) is its alpha = 1 member. At a symmetric seed
the alpha = const member vanishes (Rel has K+1 dims on K-jets, R15); at a non-symmetric solution it has one more.
IF (i) ker M_N^ext(J0) = Rel(J0) + junk with zero (N-3)-jet (R15: exact mod p at seed A, N = 9, 10) and
(ii) dim ker of the top block (columns of degree > N-3) is >= its value at J0 for every nearby solution jet,
THEN for every solution jet-close to J0, at every nearby point: (E_s, F_s, Lambda_s) = a (0, E, -C), and from the
1-jets d_s of this vector vanishes: Lambda_ss = 0, so D is a flux function, the label can be normalised, and Theorem A
gives a Killing u. So nonlinear class-(c) rigidity near certified seeds reduces to (ii), a structural rank bound on
the top three degree blocks of the extended operator ("Lemma S_ext"). Not proved; (ii) cannot be obtained from mod p
ranks (an upper bound on a rank over Q is needed). ext_lin.pkl is built with a symmetric background (bgrel), so
testing (ii) at non-symmetric 2-jets needs a rebuild without bgrel.

## R25. Structure of the hidden compatibility condition (counts exact mod p at seed A; interpretation partly inferred)
rigid_rank.py, seed A: N=5: 135 x 112, rank 105 (kernel 7 = 2 low + 5 top);  N=6: 231 x 168, rank 163 (kernel 5 = g_6);
N=7: 364 x 240, rank 235 (kernel 5 = g_7).  Rank increments: 5->6: +58 = (56 new columns - 5) + 7;  6->7: +72 = (72 - 5) + 5.
So, modulo the row syzygies (68 at N=6), the step N-1 -> N puts EXACTLY as many effective conditions on ker M_{N-1} as
its dimension: a square obstruction matrix.  N=6: 7 x 7 on ker M_5 = (v0-family, dim 2) + g_5 (dim 5);  N>=7: 5 x 5 on
g_{N-1} (a sub-principal symbol, depends on low jets only).  The codimension-1 "accidents" of the F_p scans (R14: one
extra kernel vector at degree N-1 for every N, low jets still zero) are the zeros of the 5 x 5 determinant, with the
2 x 2 block for the v0-family still invertible: the 7 x 7 matrix is block triangular.
Consequence (form of the hidden condition): every solution (C != 0, normalised label) satisfies two extra equations
    O_2(J) (E_s, F_s)^T = 0,     O_2 a 2 x 2 matrix, entries functions of the 8-jet J of (E,F,b,w,C,p'),
with det O_2 != 0 at the ten certified seeds.  A non-symmetric solution must satisfy det O_2(J) = 0 at every point (one
scalar PDE of order 8) and (E_s,F_s) in ker O_2, and then two more conditions at each further order.  Evidence for
"det O_2 has no zeros on symmetric jets other than b = 0, E = 0, C = 0, isodynamic": the F_p scans (R14).  NOT shown:
that the syzygy count (hence squareness) persists at non-symmetric solution jets; O_2 was not extracted symbolically.
A successor wanting the explicit condition: take the left kernel of M_6 restricted to the columns of degree 6 and of
g_5, apply it to the two v0-columns extended to degree 5 by the N=5 kernel; do it per Fourier mode e^{iks} at a symmetric
background first (2D jets in (psi,t), k a parameter), where det O_2 becomes a polynomial in k.

## R26. Referee: C2 proof_axis_rigidity.md Step 6 (induction to all orders): ACCEPTED
With Steps 1-5 (accepted by the first instance) this completes the referee of C2's axis-rigidity lemma: one-system
QS + nondegenerate zero-field axis => round circular axis, u~ - d/dphi flat on it, axisymmetric if analytic.
Checked by hand: the order bookkeeping in cylindrical coordinates (which strain components enter at orders n-1, n,
n+1; uses B_phi = O(r^2)), (4) (planar Killing field of degree >= 2 vanishes; invariants of the elliptic flow are
polynomials in P), the period normalisation oint c = 0, eq. (5), the reduction modulo Q = |grad P|^2 (two of the
three entries are equivalent mod Q; the cubic y^2 (linear form) = 0 mod Q gives exactly (6)), the circular case, and
the conclusion c' = k(phi) c, oint c = 0 => c = 0.  No gap found.

## R27. More linear counts at isodynamic seeds (pinch_deform.py with env PINCH_F, PINCH_K; float64)
Sheared pinch, k = 0.8, special cross-sections f (PINCH_F = ellipse: quadratic; circle; ellipse4: function of a
quadratic form), N = 8: same as generic f, d_QS(K=1..5) = 7,10,14,19,25, non-isodynamic functional 1e-12: rigid.
Unsheared theta-pinch (k = 0, B = f(x,y) e_z, generic or elliptic f), N = 10, K = 1..7:
  C0 = 0:        d_QS = 9,15,22,30,39,49,60 = (K+1)(K+2)/2 + 3K + 3, non-isodynamic functional 3.5 (non-zero);
  C0 = 0.3, 0.6: d_QS = 8,14,21,29,38,48,59 = (K+1)(K+2)/2 + 3K + 2, non-isodynamic functional 1e-12.
So at the theta-pinch (where the symmetric z-invariant family and the sheared-pinch family meet) the kernel is larger
(3 functions of one variable more than at k != 0), but for C != 0 every first-order QS deformation is still
isodynamic to first order; the single non-isodynamic one exists only for C0 = 0 (the J.B = 0 class, the "+1" again,
exactly one dimension for every K).  Not done: second-order (tangent cone) analysis at the theta-pinch, which would
decide whether a mixed component (shear and in-plane field both non-zero, necessarily non-symmetric and non-isodynamic
at second order) is attached there.  Away from k = 0 and away from in-plane field 0 such a component is excluded at
first order by R21 and by Theorem A-type rigidity of translation-symmetric seeds (C4, not certified by P1).

## R28. Referee: C1 zero_axis_rigidity.md (weakest QS, zero-field axis, closed poloidal lines): ACCEPTED at the
## level "logic and hand parts verified, CAS output not rerun"
Verified by hand: Section 0 (div B, (J x B)_zeta, (J x B)_rho in closed-line coordinates; lam = -2 pi p'/I', so lam
is a flux function); the kernel lemma of Section 4 in full (P' = h (cos, a sin) using only cos^2 + sin^2 = 1; the
formula for P; c1 = c2 = 0 by degree count against Delta; h' (sin, -a cos) = (n-1) h (cos, a sin) => h = 0); the
deduction "all four pairs (a_i, b_i) = 0 => K1 = K2 = 0" and "periodic solution of an autonomous first-order ODE is
constant"; the coefficients a_3, a_4, b_3, b_4 quoted in the note agree with run4sym.txt. Not verified: nae.py itself
(order-2 and order-4 solvability conditions; the order-4 run takes 34 min) beyond C1's own check_series.py.
C3's stacking lemma is the same argument as P2's Lemma R (R23) and was checked inline in R17 (step 6).

## R29. Referee: C4 lemmas.md: L1, L2, L6, L7 ACCEPTED (re-derived line by line); D1/D4 accepted as sketches
L1 (S B = (C'-D)/2 grad p), L2 (relabelling k = exp int (D-C')/C dp gives L_u~ B^flat = 0, dC~/dpsi = D,
J = -(dp/dpsi) u~ - (dC~/dpsi) B), L6 (closed orbits: (CT)' = DT, also for C = 0), L7 (u = (C J + B x grad C)/(J.B),
strict contact field of the Hamiltonian C): all identities checked. D1/D4 (leafwise Killing u and u = xi + w zeta are
not toroidal): arguments correct where written out (same mechanism as P2 Lemma R / C3 stacking); the final case
lists for non-compact leaves are stated, not proved in detail (not needed for tori).

## R30. Referee: C8 LEMMA_junction.md: ACCEPTED (statement with finitely many shells of pure type, B of class C^1)
Steps 0-4 checked line by line: xi.grad p constant and zero by the flux of xi through S_t (the lambda variant when
P' = 0); tangent Killing field on a compact torus is a rotation; two rotations with different axes cannot share an
invariant torus; adjacent Beltrami shells with different constants force B = 0 on the interface and then, by
zero-extension + analyticity, B = 0 in the shell; unique continuation of L_xi B across a C^1 interface; doubly
symmetric Beltrami fields (so(3): c/r^2 rhat; e(2): b zhat; e(3): 0) vanish by tangency to S_1. No gap found.
The remarks (continuous piecewise C^1, weak solutions, transversal junctions) are sketches and were not checked.

## R31. Referee: C7 resonant_vacuum_lemma.md: ACCEPTED at the level "hand parts + logic verified, certificate rerun"
By hand: Section 0 (div n = 0, (n.grad)n = grad ln B, planar-leaf case with Delta chi = -(d'' - n''.x)/D^3 and
n'' = -omega^2 n, Bochner for beta == 0); the case logic of Sections 4 and 6 (analytic factor alternatives, finitely
many values of (b1/k, b2/k) => constant => Lemma R => X = 0, uniqueness on W1 by the frame ODE). Reran ph_proof.py:
26 PASS lines, nothing else. Not audited: that each PASS line of ph_proof.py encodes the stated identity (script not
read). Independent support: C3 proves the same statement by a different route (leaf constraint + stacking).

## R32. Referee: C7 harmonic_morphism_class.md: ACCEPTED (formulas for E, kappa, A_n taken from C7's checks)
By hand: N.N = 0, grad zeta = N/D, Delta zeta = 0, N'.n = -2 so D = E + 2t, |B|^2 = |F'|^2 (1+|zeta|^2)^2/|D|^2,
a = conformal factor of the round metric; Section 2 (P_n(psi) relations, leading-coefficient rule incl. the even
leading power, a = a0(u) h(chi - chi1(u))); Section 3 (Liouville equation, the two averages, h == 1, d_chi Killing on
the round sphere); Section 4 (P_n linear in beta for n != 0, a |A_n|^2 = K_n, degree count: c_{n+1} = c_{1-n} = 0 for
|n| >= 2, n = 1: c_2 = -conj(c_0), g = N.x*). Not re-derived: E = g' - 2 conj(zeta) g/(1+|zeta|^2), d kappa, and the
closed form of A_n (C7: mpmath 1e-40 and sympy). With this the referee backlog listed by the orchestrator is complete.

## R33. Translation-symmetric seed (transl_seed.py, float64, N = 10)
B = grad A x e_z + B_z(A) e_z, A = .5x^2 + .9y^2 + .15(x^3 - 3xy^2), B_z^2 = 1.3 + .8A (generic cross-section, C0 = 3.8,
non-isodynamic): d_MHS = 11,23,39,59,83,111,143; d_QS = d_sym = 11,16,20,24,28,32,36 (K = 1..7), gap 3e-5 / 3e-16.
So translation-symmetric QS equilibria are infinitesimally rigid like the axisymmetric and helical ones (4K+8).

## R34. First-order QS deformations of a theta-pinch, by hand (explains the counts of R27 exactly)
Seed B0 = f(x,y) e_z, p0 = P0 - f^2/2. Linearised MHS for dB = (b_perp, b_z), dP = dp + f b_z (total pressure):
  f d_z b_perp = grad_perp dP,   div dB = 0,   d_z dp = b_perp.grad f,   hence
  (*)  d_z^2 dP + f^2 div_perp( f^-2 grad_perp dP ) = 0     (elliptic; functions of two variables = d_MHS).
Lagrangian variation of b on surfaces: beta_1 = db - b0'(psi) dpsi = 2 dP.  First-order QS (two-term form at an
isodynamic seed): u0.grad dP = 0, u0 = (C0/f) e_z + e_z x grad f.  For generic f the only u0-invariant solutions of
(*) are:  C0 != 0: dP = const;   C0 = 0: dP = c0 + c1 z  (the single extra, non-isodynamic deformation = uniform
taper; this is the "+1").  With dP = const: b_perp = f grad(sigma) x e_z with sigma(x,y), b_z = -z {f,sigma} + e(x,y),
and the parallel-current condition (J.B = -C(psi) - D(psi) b, first order) gives  f^2 Laplace(sigma) = h(f).
So the kernel is {e(x,y)} + {sigma : Laplace sigma = H(f)}: one function of two variables and three of one variable
(H and a harmonic function), as counted: (K+1)(K+2)/2 + 3K + 2.  Identified members: sigma linear = tilt;
sigma = -k (n.x)^2/2 = shear (sheared pinch, exact); sigma = -kappa r^2/2 = helical twist.  All are isodynamic to first
order and keep the lines straight to first order.  The symmetric non-isodynamic families (z-invariant, helical) reach
the theta-pinch only with C -> infinity (u -> parallel to B), so they are not in this finite-C sector.
OPEN (the precise form of the "mixed component" question): second order.  P2 solves (*) with a source quadratic in
sigma, and QS requires u0.grad P2 = 0 for some profile C0(f).  A sigma with Laplace sigma = H(f), not a rank-one
quadratic, for which this has a solution with grad P2 x grad f != 0 would give a second-order non-symmetric,
non-isodynamic QS deformation.  Not computed.  (mixed_probe.py: LM from a twisted z-symmetric start at N=8 crawls at
8e-8 with Killing defect 3e-2, i.e. undecided, like every N=8 run.)

## R35. Second order at the theta-pinch reduced to a 2D problem (hand derivation, not machine-checked)
Notation of R34, s := grad(sigma) x e_z, first order B1 = (f s, -z s.grad f) (the e(x,y) piece dropped), dP1 = 0.
Order eps^2 of (B.grad)B = grad P with div B = 0 gives, for the second-order total pressure P2,
    L[P2] := d_z^2 P2 + f^2 div_perp(f^-2 grad_perp P2) = S2[sigma],
    S2 = f^2 div_perp(f^-2 N) - f s.grad(s.grad f) + (s.grad f)^2,   N = f (s.grad f) s + f^2 (s.grad) s,
and S2 does not depend on z.  Check: shear sigma = -k x^2/2 gives S2 = 0 (sheared pinch, straight lines).
Exact straight-line (P = const) fields near the theta-pinch are exactly those with det Hess(sigma) = 0 (flux
conservation along the lines x0 + z (e_z + s(x0)) needs det(1 + z grad s) = 1); with Laplace sigma = H(f) and generic f
this leaves only linear shear: consistent with the rigidity of the sheared pinch (R21).
Second-order QS: u0.grad P2 = 0 for a profile C0(f).  For generic f the u0-invariant candidates are
P2 = G0(f) + c1 (z - C0(f) tau), (e_z x grad f).grad tau = 1, so the condition is the single 2D equation
    S2[sigma] = f^2 div_perp( f^-2 grad_perp [ G0(f) - c1 C0(f) tau ] ),   Laplace sigma = H(f),
with unknowns sigma and the one-variable functions H, G0, C0 and the constant c1.  Non-isodynamic at second order
iff c1 != 0.  On tubes with closed cross-sections tau is multivalued, so c1 C0 = 0: for C != 0 the deformation stays
isodynamic through second order there; c1 != 0 is possible only on a local piece (open cross-section).  Whether the
2D equation has solutions with c1 != 0 and sigma not a rank-one quadratic was not decided: a well-posed small problem
(overdetermined: orders 2 and 3 in sigma) for symbolic prolongation in two variables.

## R36. Monge-Ampere form of the second-order source (hand derivation + exact sympy, check_S2.py)
In R35:  S2[sigma] = -2 f^2 det Hess(sigma)  identically (sympy, general f(x,y), sigma(x,y)).  So for a deformation of
the theta-pinch B0 = f e_z with first-order field B1 = (f grad(sigma) x e_z, -z {f,sigma} + e):
    d_z^2 P2 + f^2 div_perp( f^-2 grad_perp P2 ) = -2 f^2 det Hess(sigma).
Check on the screw pinch: sigma = -kappa r^2/2, f = f(r): P2' = -kappa^2 r f^2, both sides = -2 kappa^2 f^2.
Consequences: (i) the field lines stay straight (P = const) through second order iff sigma is developable, in agreement
with the exact criterion det(1 + z grad s) = 1; (ii) second-order QS at finite C != 0 on closed cross-sections,
generic f: P2 = G0(f), i.e. sigma must satisfy the pair  Laplace sigma = H(f),  det Hess sigma = -(1/2) div(gamma(f)
grad f): both eigenvalue functions of Hess(sigma) prescribed by one-variable functions of f, an overdetermined problem
whose known solutions are the shears (det Hess = 0, gamma = 0, H const); and in every case the deformation is still
isodynamic at second order (beta_2 = 2 P2 is a flux function).  (iii) Helical twist of a non-circular theta-pinch
(sigma = -kappa r^2/2) violates (ii): the helical family is not in the finite-C sector (C -> infinity at the pinch).
Evidence: (i) and the equation: proved (hand + symbolic); (ii): "generic f" is used for the list of u0-invariant
solutions, not proved.

## Next steps for a successor (after the second instance)
 1. Class (c), nonlinear ("Theorem C"): prove the structural rank bound of R24 (ii) for the top three degree blocks of
    the extended operator (weighted principal symbol with the extra unknown Lambda(psi,s)); then the orbit-dimension
    argument gives E_s = 0, Lambda_ss = 0 near the seeds and Theorem A finishes. Needs ext_lin rebuilt without bgrel.
 2. Class (b): extract O_2 (R25) per Fourier mode e^{ks} at a symmetric background (2D jets in (psi,t)); det O_2 is
    independent of k; try to factor it into obvious non-vanishing quantities (would make every non-isodynamic
    symmetric equilibrium with C != 0 a certified seed). Then study {det O_2 = 0} at non-symmetric jets.
 3. Theta-pinch, local pieces: decide the 2D equation of R35/R36 with c1 != 0 (symbolic prolongation in two
    variables; unknowns sigma and one-variable functions H, G0, C0). A solution would be a second-order local
    non-symmetric, non-isodynamic deformation; none is expected for generic f.
 4. Make R21/R27/R33 exact (mod p): needs a mod-p version of the Cartesian jet system (serp.py has the series algebra).
 5. Regular axis: P2's 4th-order near-axis count is the natural place for a global statement; Theorem A cannot see
    the axis (adapted coordinates are singular there, and the blow-up limit at the axis is isodynamic, i.e. in Z).
  (R27 addendum) sheared pinch, C0 = 0.3, N = 8: k = 0.2 and 0.05 give the same d_QS = 7,10,14,19,25 and functional 1e-11; singular-value gap 4e-7 and 1e-7 (2.6e-5 at k = 0.8): rigidity degenerates smoothly as k -> 0.
  (R34 addendum) Dimension check: on K-jets, e(x,y) gives (K+1)(K+2)/2; sigma with Laplace sigma = H(f) gives 2(K+1) (harmonic polynomials of degree 1..K+1) + K (H = 1, f, .., f^(K-1)) = 3K + 2: exactly the measured d_QS = (K+1)(K+2)/2 + 3K + 2 for C0 != 0, and +1 (dP = c1 z) for C0 = 0. Hand analysis and float jets agree for K = 1..7.

## R37. mixed_probe.py: LM from a twisted z-symmetric start (float64) -- N = 8 is spurious, N = 10 running
Start: exact z-symmetric QS equilibrium (in-plane amplitude eps = .3, C0 = 3.8) pushed forward by the twist
(x,Y,Z) -> (x, R_{kx}(Y,Z)), k = .3: div B = 0 exactly, |F| = .29, Killing defect 2.7e-2, not isodynamic (0.6 -> 0.2).
N = 8, free minimum-norm LM, chunks of 200 its: |F| = 7.5e-8, 5.5e-8, 4.0e-8, 2.9e-8, 1.9e-8, 1.1e-8 while the Killing
defect only goes 2.8e-2 -> 2.4e-2 and the isodynamic defect stays 0.20: the residual heads to zero at a finite
distance from symmetry, i.e. the degree-8 truncated system has a non-symmetric, non-isodynamic solution jet here.
This is the expected truncation artefact (Theorem A: obstruction only at ~10-jet of B; C2/C5 saw the same at N <= 8).
Decisive only at N >= 10: first N = 10 run stalled at 2.1e-7 after 70 its (defect 2.8e-2); long run in
mixed_probe_N10_long.txt (resume: last argument = swarm/P1/mixed_N10.npy).
  (R27 addendum 2) theta-pinch with circular f, C0 = 0.3 (constant profile), N = 8: d_QS = 9,15,22,30,39 (one more than generic f), functional still 1e-11; elliptic f: same as generic (8,14,21,29,38). Helical first-order modes need the matched profile C0(f) = m f f'/(kappa r), not a constant.

## R38. Reproducibility of Theorem A's computations (second instance)
Reran test_matrix.py (0 mismatches of 2772), symbol_kernel.py (dim g_N = 5), kernel_proj.py 7 A ([2,2,2,2,2,7] at N=5,
zeros below top degree at N=6,7), rigid_rank.py at a second prime p = 33554393 (same ranks 105, 163).
Warning: serp.py needs P1_PRIME < 2^26 (int64 products); P1_PRIME=998244353 overflows and trips "det g != 1".
  (R24 addendum) ext_kernel.py 9 A reproduced: N=9 projection dims [1,2,3,4,5,6,7,13,26,43]; junk = 5, 17, 33 dims at degrees <= 7, 8, 9 beyond the relabelling family; kernel of the top block (zero 6-jet) has dim 36 = 3 + 33. N=8: [4,10,11,12,13,14,20,32,48] (not yet stabilised).

## R37 (correction after the long run, mixed_probe_N8_long2.txt): no solution at N = 8 either
Twelve chunks of 200 LM iterations at N = 8: |F| = 7.5e-8, 5.5, 4.0, 2.9, 1.9, 1.1e-8, 5.3e-9, 1.7e-9, 1.46e-9, 1.41e-9,
1.35e-9, 1.31e-9: the fast decrease stops at about 1.4e-9 and turns into a creep of a few percent per 200 iterations,
with the Killing defect drifting down (2.8e-2 -> 2.3e-2) and the isodynamic defect at 0.20.  So the twisted
z-symmetric start does not lead to a solution of the degree-8 truncation: it leads to a very accurate non-solution
(relative residual 5e-9 at Killing defect 2.4e-2), the same picture as the far-from-symmetry runs of the report.
My earlier reading "heads to zero at finite defect" was wrong.  No promotion test was needed (promote.py is ready for
any future converged low-degree jet).  Evidence: numerical.  Conclusion for R34-R36: no sign of a mixed component.
