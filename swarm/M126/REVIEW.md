Last updated 2026-12-01 by the referee of M126 (Claude Opus 5.5)

# M126 review: an independent geometric lane on (N) and (N_sigma)

Refereed: `lane/BRIEF.md`, `lane/INBOX.md` (message of 30 Nov 22:11), `lane/result.md` (2836 lines), `lane/NOTES.md`,
the attached notes and the scripts in `lane/code/`. There is no dictionary file. The brief states (N_sigma) as the
elliptic-axis Theorem 1 of `reports/guide.tex` without (AX), and (N) as the same without stellarator symmetry. I
checked this against `reports/guide.tex` l. 175-191: items 1-4 of the brief are (i)-(iv) of Theorem 1, with u in
C^2 (near the axis W != 0 makes u analytic, graph note of [c288533e]). The dictionary is right.

Every computation ran through `swarm/sw run M126` on cores 0-7, at most 6 GB in all. My scripts and logs are in
`review/`:
- `rerun.sh`, `rerun.log`: all 65 exact and validation commands of the lane's Section 9, on a scratch copy of
  `lane/code/`. All 65 exit 0 with the printed results of `result.md`. The floating-point searches `r4_chain.py` and
  `r4_fast.py` were not rerun. Total about 15 min.
- `lanepolys/`: the lane's base polynomials c, C3, O, w11, e03, e12, w0, exported from `level4.py`.
- `A_hierarchy/`: an independent re-derivation of the near-axis hierarchy. It uses sympy in real coordinates, its own
  Laplace solver and its own derivation ring, and does not read the lane's code. It is compared with `lanepolys/` and
  tested exactly on a one-parameter family of exact helical fields.
- `A2_ranks/`: the Jacobian ranks of Theorems 5 and 7 and the second-order obstruction of Theorem 7, by own code
  (truncated series in (s, t) over Q(i), flint; ranks twice, flint and own Gauss-Jordan).
- `B_prop76/`: an independent derivation of the linearised problem of Proposition 7.6 from the four QS conditions,
  and its own elimination.
- `C_thin/`: an independent check of the identities of Propositions 7.12-7.15 from `lanepolys/`.
- `thm2/`, `hand/`: my own checks of Theorem 2, of formula (M) of Theorem 1, of Lemma 7.2(a), and of the derivative
  identities behind (S4.1) and (LM).
The checks in `A_hierarchy/`, `A2_ranks/`, `B_prop76/` and `C_thin/` were done by sub-agents I started, briefed with
the statements only and told not to read `lane/code/`.

## Summary

- **The foundation holds.** The level-2, 3 and 4 polynomials (c, C3, O, w11, e03, e12) agree exactly, term by term,
  with an independent derivation, and vanish identically on exact helical fields. Every exact claim that I reran
  reproduces.
- **The loop identity (S4.1) is right and proved** (verdict 6). It is a level-2 (first-order near-axis) identity: the
  arclength integral of the derivative of Re(conj(K) g). The equivalence "(N) <=> the inequality" is a restatement of
  "h_F >= 0", not a reduction. The first-order relations behind it are the sigma equation of Garren-Boozer and
  Landreman-Sengupta. The plain mean of that equation is the torsion note's identity, and its tau = 0 case is in
  Landreman-Sengupta (2018). (S4.1) is the curvature-squared-weighted mean, which I did not find in print. S4 items
  2-4 and S5 are not a realistic route to the inequality as they stand (Section "The loop identity").
- **Local rigidity is proved.** Theorem 5 (near nondegenerate Killing axis jets, (N) on an open class) and Theorem 7
  (near symmetric helical Killing jets, (N_sigma) on an open class): ACCEPTED, both reproduced by independent code.
  Theorem 6 (Q = 0): ACCEPTED. These re-derive, in a different formulation, results of M23 (round 3) that are not
  in the graph.
- **Families through axisymmetric fields.** Theorems 8 (toroidal field) and 8'' are ACCEPTED (by hand). Theorem 8'
  and Corollary 7.7 rest on Proposition 7.6, which an independent derivation and elimination confirm, its degree-5
  step in a stronger form (no real root at all). So Theorem 8' and Corollary 7.7 are ACCEPTED: no analytic family of
  pairs on a fixed solid torus that starts at an axisymmetric vacuum field contains a pair as in (N).
- **Near the circle** (Theorems 9-13). All exact inputs (Propositions 7.10, 7.12, 7.14, 7.15 and the symbol facts used
  in Theorem 13) are confirmed by independent code; three statements need a precise reading (Errors 3-5). Theorem 13
  is the lane's headline: no pair as in (N) whose field is a bounded vacuum field on a tube of fixed radius and whose
  axis is H^8-close to a circle. Its logical chain reads correctly; its analytic step quotes standard facts that are
  not written out. Grade: accepted in outline for Theorems 9-13 (12 and 13 do not use 9-11); their exact inputs are
  ACCEPTED.
- **Theorem 2** (a solution of 1-4 with Killing u in R^{2,1}, equivalently a complex one): ACCEPTED. A proof of (N)
  must use the definiteness of the metric.
- No result contradicts the graph. Nothing in the graph needs correction.

## Verdicts

Grades as in `rules/COMMON.md`. "Lane engine" means the lane's own exact differential algebra (`lane/code/dalg.py`,
`nearaxis.py`, `level4.py`), whose output polynomials are now independently confirmed (verdict 4).

1. **Theorem 1 (flat-metric form, converse, embedding system (E), Boozer-type form (E'), metric (M))** (`result.md`
   l. 155-219). **ACCEPTED.** Read line by line; the converse uses only the divergence condition (D) and the
   developing map. I checked (M) symbolically (`review/thm2/check_thm1_metric.py`: inverse of the Gram matrix with
   F(pr - q^2) - p = 1, and the flux-surface metric). (M) is the normal form of M20 (round 3, ACCEPTED), which the lane
   could not know.
   Proposition 2.2 (B(W) = det(grad F, grad H, B) for every vacuum field): **ACCEPTED** (three lines, checked).

2. **Theorem 2 (the signature must enter)** (l. 234-282). In R^{2,1} the pair chi = phi + (R^2 - R0^2) z/2 + z^3/3,
   u = d_phi satisfies 1-4 with Killing u, a closed axis and h_F = -R0^2 < 0; equivalently a complex-valued solution on
   a real Euclidean tube. **ACCEPTED.** My sympy check (`review/thm2/check_thm2.py`): div B = 0, u.B = 1, [u,B] = 0,
   d psi as stated, Hessian of psi on Gamma = R0^2 (dR^2 + dz^2), W = 4/R0^6 on Gamma (the lane has -4/R0^6: an
   orientation convention), and h(F,0) = -(F-1) + (3/4)(F-1)^2 - ... for R0 = 1, so h_F = -1, h_FF = 3/2, as the lane
   states; h_F = -9/4 for R0 = 3/2. Consequence 1 ("no argument using only identities can prove (N)") is a correct
   meta-remark, not a theorem: any proof must use something false in signature (2,1), i.e. the definiteness of the
   metric.

3. **Theorem 3 (level 2 in closed form)** (l. 335-403), Corollaries 3.1, 3.2. (a) and (L2): **ACCEPTED**, re-derived
   independently (verdict 4). (b), the Riccati equation for z = a + iy, y = kappa^-2: **ACCEPTED** (I re-derived it
   from (L2) by hand and symbolically, `review/hand/loop_identity.py`). It is the vacuum sigma equation of the
   near-axis literature in other variables (see the section on the loop identity). (c) strain |S|^2 = |z'|^2/(2y^2),
   (d) Delta psi = -2 Omega cosh d, (e) the Floquet form: **accepted in outline** (read; checked numerically by the
   lane; |S|^2 re-derived by hand). Corollary 3.1 (S = 0 on an arc of an elliptic axis => circular helix with
   tau = Omega cosh d != 0; so a closed elliptic axis is never Killing): **ACCEPTED**; it re-proves the Killing case
   of the brief on the axis alone.

4. **Theorem 4 and Proposition 5.1 (levels 3 and 4)** (l. 433-492). C is algebraic (coefficient -12 i conj(K)^2), the
   formula for c, the single real level-3 constraint C3 (35 terms) with the zeta^2, zeta zetab, zetab^2 coefficients
   C3/(2K^2), C3/|K|^2, C3/(2 conj(K)^2); the octupole (coefficient -24 i conj(K)^2); w11, e03, e12.
   **ACCEPTED (exact).** `review/A_hierarchy/`: an independent derivation in real coordinates (own Laplace solver for
   P_3, P_4; h and w Taylor coefficients with own (D)-relations) gives every one of c, C3, O, w11, e03, e12 equal to
   the lane's polynomial, difference exactly 0, with no normalisation factor; Lemma 4.1 (P_3), (L2), W on the axis and
   the five derivative relations of h agree; and on the exact helically symmetric fields
   chi = (5/4)[z + (9/25) Im(e^{i(phi - z)} u(r))] (u any solution of the order-1 modified Bessel equation with
   u(3/4) = 1, u'(3/4) free) the Taylor series of chi, F, G, H, W agree with the formulas and C3 = w11 = e03 = e12 = 0
   identically (`hier.py`, `compare.py`, `helical.py`; 2.6 s, 5 s, 17 s). Item 3 (solutions of levels <= 3 depend on
   an arbitrary function; the explicit non-Killing two-mode family with Q = 0, and its failure at level 4):
   **ACCEPTED** (exact, `theorem4_check.py` rerun; the C3-at-Q = 0 formula independently confirmed).

5. **Theorem 6 (quadrupole-free axes: Q = 0 on an arc of an elliptic germ => u Killing; (N), (N_sigma) for such
   pairs)** (l. 494-515). **ACCEPTED.** The two polynomial identities used are confirmed with the independent
   polynomials and with the lane's (`A_hierarchy/compare.log`); I checked the hand argument (independence of 1, R, R'
   forces l_FG = 0, 8 + 2 l_FF = 2 Omega^2 l_GG; then e12 = 0 forces |K|^4 constant, i.e. alpha beta = 0).

6. **The loop identity (S4.1) and the loop identity (LM)** (l. 836-846; l. 2083-2100). (S4.1):
   -h_F oint kappa^2 = oint (kappa'^2 + kappa^2 tau^2 - 4 kappa^2 |Q~|^2) for every QS germ along a closed axis
   (b = 1). (LM): h_F = c1^2 + <rho^2> + omega0^2 <kappa^-4> - 2 omega0 <tau kappa^-2>, with c1 = <Re(g/K)>,
   rho = Re(g/K) - c1, omega0 = W|_Gamma/4. **Both ACCEPTED.** Hand derivation re-done; the two derivative identities
   checked symbolically from (L2) alone (`review/hand/loop_identity.py`), and (L2) is independently confirmed (verdict
   4). Consequences of (LM), checked by hand: a planar closed axis is never elliptic; for an elliptic closed axis
   Omega^2 <= <tau kappa^-2>^2 / <kappa^-4> <= <tau^2>, |W|_Gamma| < 8 sup|tau| sup kappa^2 and |c1| < 2 sup|tau|.
   Details, literature and the route question: section "The loop identity".

7. **Lemma 6.1 (Killing germs: constant Frenet data; conversely constant kappa, tau, Q~ on an arc => Killing;
   existence for all data)** (l. 521-550). **ACCEPTED.** (ii) by induction with Lemma 4.2; (iii) by
   Cauchy-Kovalevskaya.

8. **Theorem 5 and Corollary 5.1 (local rigidity at third order near nondegenerate Killing axis jets; (N) on the
   open set of tubes C^12-close at one axis point to such a germ)** (l. 565-640). **ACCEPTED (exact + proof).**
   `review/A2_ranks/` recomputed with own code (series in (s, t) over Q(i), no symbolic prolongation; ranks twice):
   F_13 vanishes at p0; ranks for m = 5..13 are 9, 12, 15, 18, 21, 24, 27, 29, 31; the kernel at m = 11, 12, 13 is
   exactly the 9-dimensional Killing tangent space (from the differentiated Killing parametrisation); the complex rank
   equals the real rank, checked directly at m = 11. The lane's `rigidity_cert.py` reruns give the same at p0, p1,
   hyp, axi, cx-cx4 and `rigidity_random.py 12` (12 random rational Killing jets, all nondegenerate). The argument of
   (b) (constant-rank zero set, then tau0' = 0) is correct. Scope: the four named jets and the open subset of the
   Killing family where the two rank conditions hold; it is not all Killing jets (c): Q = 0 jets have rank dim - 11
   (`q0_kernel.py` rerun), stellarator-symmetric ones dim - 10.
   Small overstatement: see Errors 2.

9. **Proposition 7.1 (levels <= 4 are three real ODEs; the reduced problem (R4))** (l. 665-708). **ACCEPTED
   (exact, lane engine on confirmed polynomials; `reduce4.py` rerun).** (R4) itself is an open question (below).

10. **Section 7b, the test of 22:11.** T1, T2, T5: evidence (numerical, inconclusive, as stated). T3 (complex Killing
    jets with closed axis are nondegenerate) and T4 (symmetric Killing jets have rank dim - 10 at m = 11..19):
    **exact, reproduced** (`rigidity_cert.py 11 cx*`, `sym_cert.py`); `A2_ranks` confirms dim - rank = 10 at p_B for
    m = 10..13 and = 9 after breaking the symmetry in four different ways.

11. **Lemma 7.1, Lemma 7.2 (symmetric germs have symmetric jets; the detuned direction makes every symmetric Killing
    jet degenerate)** (l. 892-957). **ACCEPTED.** Lemma 7.1(i) confirmed in `A2_ranks` with own code; 7.1(ii), (iii) read;
    7.2(a) checked symbolically (`review/hand/lemma72.py`: the family solves (L2) and is symmetric); 7.2(b) read (the
    parity argument is correct) and the rank-3 statement on T_det reproduced in `A2_ranks` at p_B.

12. **Theorem 7 and Corollary 7.3 (in the stellarator-symmetric class the symmetric helical Killing germs are
    isolated; (N_sigma) on the corresponding open class)** (l. 959-1057). **ACCEPTED (exact + proof).** `A2_ranks`,
    own code: rank dF_12(p_B) = 28 = dim - 10; kernel = Killing (5 even + 4 odd) + R v_e with v_e sigma-fixed, in
    T_det; D^2F_12[v_e, v_e] not in Im dF_12; for m = 11 it is in the image (so jet order 12 is needed, (e)); sanity
    checks D^2F[k,k] in Im for Killing k. Lane reruns at A, B, C, D, E, H, T (`sym_rigidity.py`) reproduce. The proof
    of (c) (Steps 1-4: constant rank along the symmetric Killing family by Lemma 7.2 and semicontinuity, then a
    one-variable reduction phi = a^2 phi_2 with phi_2(0) != 0, then ODE uniqueness through Proposition 7.1) is correct.
    Remark 7.4 is confirmed as well: rank [dF | B(v_e, k)] over all 9 Killing k is 29 and 30 with D^2F[v_e, v_e]
    appended, so no kernel vector lambda v_e + k with lambda != 0 passes the second-order test even among
    non-symmetric jets (`A2_ranks` also found: adding an odd Killing vector to v_e changes the class; Theorem 7's statement
    is restricted to the symmetric class, so this does not matter there).

13. **Lemma 7.5, Theorem 8 (an analytic family of pairs on a fixed solid torus starting at c grad(phi) consists of
    symmetric fields)** (l. 1084-1160). **ACCEPTED.** Read line by line: the mode equation eta = d_R chi + n^2 chi/R
    with (in + b(R) d_z) eta = 0, the infinite-order vanishing at a zero of b, chi^n = c(z) R^{-n^2} and
    c'' + n^2(n^2 - 1) c/R^2 = 0, the rigid-motion removal, the induction, and the convergence step (the solution
    module over R{eps} is saturated, hence a direct summand; flatness of R[[eps]]). The first-order step is Plunk and
    Helander, J. Plasma Phys. 84 (2018) 905840205, arXiv:1801.02990, eqs. (34), (82), (83), with the weak form of
    quasisymmetry (checked on the paper: (82) P1 = P1(Z0) R0^{1 - N^2}, (83) P1''/P1 = N^2(1 - N^2)/R0^2); the
    citation is accurate.

14. **Theorem 8'' (toroidal field: hypotheses on B_eps only, with non-collapsing tubes)** (l. 1216-1260).
    **ACCEPTED.** The no-pole step and the b = 0 step via closed orbits of period -> 2 pi are correct.

15. **Proposition 7.6 (linearised rigidity at chi0 = phi + f, f = O(dist^3))** (l. 1276-1338). **ACCEPTED (exact +
    proof).** `review/B_prop76/` derived the linearised system from the four linearised conditions (Laplace, div u,
    [u, grad chi], u.grad chi) in cylindrical coordinates: the lane's (Xi) is the same system up to unit factors, and
    Laplace follows from the rest. Then its own elimination: the form of f (4-dimensional, (alpha, beta, gamma,
    delta)); (a) by its own argument at every degree (and the lane's hand proof checked); (b) the rigid motions fill
    the 2-dimensional space at n = +-1; the first constraint, X_n and Y_n identically equal to the lane's; the
    exceptional set, the identities used, and the kernel vector (12 i beta, -n^3); terms of f of degree >= 5 do not
    enter at degree 4. Degree 5 on the exceptional set: row 4 + row 6 on the kernel vector is -4 i beta (m^2 + 1) T /
    m^2 (m = i n), and the resultant is 20736 n^6 (16 n^6 + 725 n^4 - 2214 n^2 + 1664), whose sextic factor has no
    real root (as a cubic in n^2 its minimum on n^2 > 0 is about 26.8; I checked this): rank 2 for every real |n| >=
    4, stronger than the lane's integer check up to its Cauchy bound 428 (which B could not reproduce with its
    normalisation; immaterial). Independently, exact ranks of the whole truncated matrices over Q(i)[beta]/(min.
    poly.) at the exceptional points n = 4, 5, 6, 7, 8, 12 with random quintic-septic parts: admissible (c0, c1) of
    dimension 1, 1, 0, 0 for d = 3..6; at generic parameters 2, 1, 0, 0, 0 for d = 2..6 and every tested |n| >= 2 (up
    to 100), 2 at n = +-1. The truncation argument (the d-jet of a formal solution satisfies T_d exactly; projections
    decrease with d) is right.

16. **Theorem 8', Corollary 7.7 (no analytic family of counterexamples starts at an axisymmetric vacuum field)** (l.
    1340-1412). **ACCEPTED** (proof read; Proposition 7.6 accepted). The proof of Corollary 7.7 is terse at one point:
    "c != 0" holds because u0.B0 = 1 on N (the family satisfies items 1-2 on N for all eps), so B0 has no zero, and a
    gradient field without zeros has no closed field line. Remark (vi) (three X-point axes): exact by the lane
    (`xpoint_sym.py`, `xpoint_lin.py` rerun), CLAIM until checked independently.

17. **Propositions 7.8-7.11 (scaling (T) near a circle: leading orders; case II; the conservation law J; the
    sub-case a_G = 0)** (l. 1481-1676). Proposition 7.10(a), (b) (C3 = 2|K|^4 D0 I3 + O(eps^2); the leading parts of
    w11, e12, e03, O; the sextupole): **ACCEPTED (exact)**, confirmed by `review/C_thin/` as polynomial identities.
    Propositions 7.8, 7.9, 7.11: **CLAIM** (exact by the lane engine on confirmed polynomials, all reruns pass, with the
    lane's floating-point validations; not re-derived). They are consistent with the confirmed Proposition 7.12 (7.11
    is its a_G = 0 case), and nothing downstream needs them beyond 7.12. Proposition 7.8(d) (the ellipticity formula
    with the second-order total torsion theta_2, corrected by the lane during the session) was read, not re-derived.

18. **Propositions 7.12-7.15 (the J-eliminated level-4 equations E_1, E_2, E_3; the two first-order certificates
    -Gamma a_G P_nu and Q_nu; the second-order obstruction Phi with R(x) > 0; the shear)** (l. 1678-2062). **ACCEPTED
    (exact).** `review/C_thin/`, own Laurent-polynomial code on flint, from the confirmed base polynomials:
    Proposition 7.15(a), (b), (c) with (c1)-(c3), for every power of c1 (E1, E2, E3 have 139, 140, 120 terms as
    stated; d_FF does not occur); Proposition 7.12(b): fifteen real equations, the kernel direction, the E3 pair with
    determinant proportional to b, the two constant-free combinations -Gamma a_G P_nu and the second displayed
    expression, sufficiency for a_G = 0 modulo Q_nu, and the dictionary P_n = n^2 P / 8, Q_n(9t) = n^2 q_n(t)/2 with
    Proposition 7.6 (so the near-axis and the Cartesian computations, each now re-derived independently, meet in the
    same three polynomials); Proposition 7.14: the six second-order rows are the first-order rows at 2 nu, the minors
    are -4 nu^8 Phi, 4 nu^8 Phi, (2i/3) nu^8 k0^-3 Phi (twice) modulo Q_nu(a^2), the resultant D^2 Q_nu(k0^2 N/D) =
    nu^6 k0^14 R(nu^2/k0^2), R(1+u) with positive coefficients; at the exceptional point k0 = 1, nu = 4: Phi =
    -2688152 +- 1401368 sqrt 3 != 0 and the 6 x 3 matrix has rank 3 (60 digits). Fact (B) of Theorem 9' holds
    identically. Proposition 7.13 (the same obstruction from the raw polynomials in the scaling (T)): CLAIM
    (lane engine, rerun; not re-derived, and not needed given 7.14).

19. **Theorems 9, 9', 9'', Corollary 9.1, Theorem 10, Corollary 10.1 (formal families of closed axes near a circle
    with bounded sextupole and octupole: the axis is hyperbolic; with W|_Gamma -> 0 it is a circle to all orders)**
    (l. 1769-2282). **Accepted in outline.** I read the proofs of Theorems 9 and 10 completely and those of 9', 9''
    for their structure, and checked by hand the algebra of Theorem 9'' Step 3 (how (c1)-(c3) of Proposition 7.15
    turn the singular terms into a shift of x). The argument is sound in outline: first order gives a_G = 0 and
    Q_nu = 0 at every frequency, the frequencies are at most two and rational multiples of k0, the second harmonic of
    the largest one is not resonant (Q_nu and Q_2nu have no common root at rational nu/k0), and Phi != 0 kills its
    amplitude. Missing for ACCEPTED: a line-by-line check of the order and frequency bookkeeping (Theorem 10, steps
    (3)-(4); Theorem 9', Steps 0-1, the size of c3; Theorem 9'', Steps 1-2). The lane itself asks for this check.

20. **Theorem 11 and Corollaries 11.1, 11.2 (in every finite-dimensional real-analytic family of closed curves the
    circle has a neighbourhood free of axes of pairs as in (N) with bounded sextupole and octupole)** (l. 2284-2384).
    **Accepted in outline.** The reduction to a semianalytic set in bounded variables, the uniqueness of the periodic
    solution of (R), the bounds on theta from C and O, and curve selection (Lojasiewicz 1965; Milnor 1968, Section 3)
    are correct. It rests on Theorem 10 (verdict 19).

21. **Theorem 12 (the circle is isolated among axes with ||dev||_H9 <= Lambda ||dev||_H8)** (l. 2387-2440). **Accepted
    in outline**, independent of Theorems 9-11. I read the compactness argument completely: the normalised
    deformations converge in H^8; the non-constant part of the linearisation at the limit circle gives the fifteen
    equations of Proposition 7.12(b) for every mode, hence a_G = 0 and at most two frequencies; the frequency-2 nu0
    part of the second-order expansion gives L(2 nu0) a + t^2 S = 0 with L(2 nu0) injective; Phi != 0 gives t = 0. The
    exact inputs are Propositions 7.12(b), 7.14, 7.15 (all confirmed independently, verdict 18). Missing for ACCEPTED:
    a written proof that the map frakF of Theorem 11's proof is analytic from H^8 x H^8 (and the constants) to H^1
    with bounded second derivative, and of its equivalence with levels <= 4 for e > 0.

22. **Theorem 13 ((N) near the circle for fields that are bounded vacuum fields on a tube of fixed radius)**
    (l. 2453-2516). **Accepted in outline.** The proof adds to Theorem 12: (1) bounds on the sextupole
    and octupole by interior estimates; (2) holomorphic extension of the axis to a strip, so that the Fourier
    coefficients of dev decay like exp(-c|nu|) and the part above nu_delta ~ log(1/d) is O(d^4); (3) on
    nu_* <= |nu| <= nu_delta the linearisation of X1^reg at the circle is L(nu) = nu^4 P0 + nu^5 P1 + R(nu), with P0
    invertible and free of constants and |P1| <= C(|Q| + |c1| + |eta~| + e), so the middle frequencies are
    quadratically small; (4) hence ||dev||_9 <= (nu_* + 2) ||dev||_8 and Theorem 12 applies. Steps (1)-(4) are correct
    in outline. The two exact facts behind (3) are confirmed by `review/C_thin/`: the principal symbol
    nu^4 [[-(i/2) k0^3, (1/2) k0^4], [(i/2) k0^3, (1/2) k0^4]] (determinant -(i/2) k0^7 nu^8; rows: the e^{i nu s}
    parts of E1 and of conj(E1)), and, in the full sheared X1 for all c1 and e, the coefficient of the fourth
    derivative of Q is exactly -8 i |K|^2 conj(Q) and that of the fourth derivative of conj(Q) is 0 (stronger than
    needed: P1 = O(|Q|)). For elliptic axes the smallness (|c1| + e) nu_delta -> 0 follows from (LM) (verdict 6).
    Missing for ACCEPTED: written proofs of the quoted analytic facts (analyticity of X1^reg from H^10 x H^9 to H^5
    with a uniform remainder bound; the solution operators of the two scalar ODEs; the bound on R(nu) including the
    terms from y1, y2 and the implicit function of (R)). This is routine but not on paper. Scope: delta depends on
    (N, r0, Bmax) and is not explicit; the axis has length 2 pi N and |B| = 1 on it; nothing is assumed about the
    region where u exists. Remark (4) (sup-norm closeness suffices, by interpolation with the analytic bounds) is
    correct.

23. **Sections 7c S1-S3, S4 items 2-4, S5; Corollary 3.2; Section 8.** S1 (natural variables, the winding formula),
    S2 (the detuned family), S3 (the hyperbolic form of level 3, checked numerically by the lane), Corollary 3.2 (a
    Mercier-type formula: the integral of tau splits into Omega times the integral of cosh d and the hyperbolic area
    swept by z~): accepted in outline. S4 items 2-4: correct as identities (short); see the loop-identity section for
    what they give. Section 8 (failed attempts, open problems) is an honest account; nothing in it is graded.


## The loop identity (S4.1): the coordinator's three questions

The statement (`result.md` Sec. 7c, S4 item 1, l. 836-846; units b = |B| on the axis = 1): for every QS germ along
a closed axis,

    -h_F oint kappa^2 ds = oint (kappa'^2 + kappa^2 tau^2 - 4 kappa^2 |Q~|^2) ds,              (S4.1)

and "(N) <=> oint (kappa'^2 + kappa^2 tau^2) <= 4 oint kappa^2 |Q~|^2 for every QS germ along a closed axis".

**(1) Check. Correct; ACCEPTED (proved).**
- *Definitions.* K = kappa e^{i Theta} (Theta' = tau) is the curvature in a parallel frame, so |K'|^2 = kappa'^2 +
  kappa^2 tau^2. Q is the quadrupole of the potential in that frame, chi_2 = (Q conj(zeta)^2 + conj(Q) zeta^2)/2, and
  Q~ = Q conj(K)/K is the same in the Frenet frame: Q~ = (chi_nn + i chi_nm)/2. I re-derived this; the normal Hessian
  of chi on the axis is trace-free, so 4|Q~|^2 = chi_nn^2 + chi_nm^2 = -det Hess_perp(chi), and |Q| = |Q~|. h_F = d_F
  h at (F, G) = (1, 0), where H = h(F, G). In the basis (X, Y) of unit area, Hess_perp(psi) = diag(h_F/omega0,
  -omega0) (Theorem 3(d)), so det Hess_perp(psi) = -h_F. Elliptic <=> h_F < 0, and Omega = sqrt(-h_F) = 2 pi |iota -
  N|/L is the rotation rate of the linearised field-line flow.
- *Proof.* (L2) is K' = g - 2 conj(K) Q, g' = h_F K - 2 conj(g) Q. The second equation is the first-order part of
  H = h(F, G), and the sub-agent derived it independently (`review/A_hierarchy/`). From (L2),
  d/ds Re(conj(K) g) = |K'|^2 + h_F |K|^2 - 4|K|^2 |Q|^2. I checked this by hand and symbolically from (L2) alone
  (`review/hand/loop_identity.py`). conj(K) g has weight 0, so it is periodic along a closed axis, and the integral
  of its derivative vanishes.
- *Signs.* The signs are consistent. For Killing germs (S4.1) gives h_F = 4|Q~|^2 - tau0^2, which is Lemma 6.1. On the
  complex solution of Theorem 2 (a circle, so K' = 0) it gives h_F = 4 Q conj(Q) = -1, the value computed there.
  Because the identity is algebraic in (L2), it holds verbatim over C. There Q conj(Q) can be negative, which is
  exactly how Theorem 2 escapes.
- *My reading.* Let k = T' = kappa n be the curvature vector (a periodic normal field) and M = Hess_perp(chi) on the
  axis. Put D = nabla^perp_s + M, the adjoint of the linearised field-line flow. Then F1 = 2<k, x_perp>,
  G1 = 2<Dk, x_perp> and H1 = 2<D^2 k, x_perp>, so level 2 says D^2 k = h_F k: *on a QS axis the curvature vector is an
  eigenvector of D^2 with a constant eigenvalue, and h_F < 0 means it oscillates.* Since M is symmetric and
  trace-free, |Mk|^2 = 4|Q|^2 |k|^2, and (S4.1) is the energy identity
  h_F oint |k|^2 = oint <k, D^2 k> = -oint (|k'|^2 - |Mk|^2). Torsion and the rotation of the curvature direction
  push towards ellipticity; the strain of the field-line flow (the quadrupole) pushes towards hyperbolicity.
- *The equivalence with (N)* is correct, but it is a restatement, not a reduction. Every pair as in (N) is a QS germ
  along its axis: W != 0 on Gamma by the last section of the torsion note, and the germ is analytic near the axis.
  Conversely, a QS germ along a closed axis with h_F < 0 is a pair as in (N) on a thin tube: d psi is closed with
  oint_Gamma d psi = 0, and definiteness is equivalent to h_F < 0. So (N) <=> "h_F >= 0 for every QS germ along a
  closed axis", and (S4.1) only rewrites h_F.
- *Everything in (N) lies beyond level 2.* (S4.1) is an identity of level 2 (first order in the distance), and level 2
  alone allows elliptic closed axes on every closed curve with <tau kappa^-2> != 0. In the Riccati form (R) of
  Theorem 11's proof, with c1 = 0 and e = |omega0| small, h_F = -2 sigma e <tau kappa^-2> + O(e^2). This is the
  first-order near-axis construction of QS configurations. So the inequality is false for solutions of level 2, and
  a proof must use levels >= 3.

**(2) Known? The ingredients are known; (S4.1) itself I did not find in print.**
- *The Riccati equation is the sigma equation.* In the elliptic case, the Riccati equation of Theorem 3(b) in the
  variables of (d), a~' = Omega(1 + a~^2 + y~^2) - 2 y~ tau, is the vacuum sigma equation of first-order near-axis QS
  theory, up to the orientation sign s_psi. That equation is Garren-Boozer (1991). In Landreman and Sengupta, J.
  Plasma Phys. 84 (2018) 905840616, arXiv:1809.10233, eqs. (5.68)-(5.69) it reads
  sigma' + (iota0 - N)(etabar^4/kappa^4 + 1 + sigma^2) - 2(I2/B0 - s_psi tau) G0 etabar^2/(B0 kappa^2) = 0.
  The dictionary is sigma <-> -a~, etabar^2/kappa^2 <-> y~ = omega0/(Omega kappa^2), iota0 - N <-> (G0/B0) Omega,
  I2 = 0. Also cosh d = (1 + a~^2 + y~^2)/(2 y~) is the usual near-axis elongation formula. The lane says, in
  Theorem 9'', that it did not make this comparison; this is the comparison.
- *Unweighted mean.* The plain mean of the sigma equation (f = a in S4 item 1) is the torsion note's identity
  oint (Delta psi + 2 tau)/kappa^2 = 0. In sharp form it is oint (tau - Omega cosh d) kappa^-2 = 0, and also (LM).
  Its case tau = I2 = 0 is Landreman-Sengupta eq. (5.71): a planar axis has no rotational transform on the axis.
- *Weighted mean.* (S4.1) is the mean weighted by kappa^2 (f = a/y, i.e. the integral of (a kappa^2)'). The only
  integral of the sigma equation in Landreman-Sengupta (2018) is (5.71). I did not check Garren-Boozer directly.
- *Relation to the torsion note.* (S4.1) is not in the torsion note. It follows from the note's construction
  (X = n/kappa + aY, Y = kappa m, with a periodic) by integrating (kappa^2 a)' instead of a'.
- *Verdict.* (S4.1) is an immediate consequence of first-order QS theory: new in form, including the energy-identity
  reading, not in substance.
- *Uniqueness.* The uniqueness of the periodic solution of (R), given the curve and two constants (Theorem 11's
  proof), matches Landreman-Sengupta's statement that sigma and iota0 are unique.
- *Bound on the rotational transform.* (LM) gives Omega^2 <= <tau kappa^-2>^2/<kappa^-4> <= <tau^2>, which bounds the
  rotational transform on the axis by the torsion. It follows in two lines from the same mean; I did not find it
  stated.

**(3) Do S4 items 2-4 and S5 give a realistic route? Not as they stand.**
- *Items 2 and 3 have no usable sign.* Both are correct.
  - Item 2 (level 3): oint phi(rho) rho'' = -oint phi'(rho) rho'^2 <= 0.
  - Item 3 (level 4): oint J = 0, oint phi(L) J' <= 0, and the pointwise bound h_FFF >= Xi_4^min(s). This last one is a
    genuine inequality that uses reality.
  But each is affine in constants that have no sign: h_FF, omega_F, omega_G at level 3, and h_FFF, l_FF, l_FG, l_GG at
  level 4. To reach the inequality one would have to eliminate seven constants and arrive at a definite combination.
  The lane found none. M23 (round 3, the same third-order vacuum system in Garren-Boozer form) found no Lyapunov
  function and no sign either.
- *Near the circle the lane's own analysis shows why a coarse identity cannot work.*
  - In the small-W scaling (T), levels 3 and 4 collapse at their leading orders to one conservation law, J = 0
    (Proposition 7.10).
  - That law admits closed axes with h_F < 0 at the leading order (Propositions 7.8(d), 7.9(c), for a large enough
    deformation).
  - They are excluded only by a subleading coefficient of the level-4 equations, through the sign certificate
    P_nu > 0 and Q_nu.
  - On the exceptional set (modes |n| >= 4 at two hexapole strengths), all level-<= 4 conditions hold to first order
    in the deformation. There only the second-order obstruction Phi != 0 excludes them.
  So an integral identity that proves the inequality would have to see these subleading and second-order terms. Items
  2-3 do not.
- *Item 4 is speculative.* Item 4 (subharmonicity of F = |B|^2) involves all orders and the unknown metric functions
  p, q. It is the one global place where definiteness enters (Theorem 2 shows that definiteness must enter), but no
  route from it is given.
- *Where (S4.1) and (LM) are useful.* They turn rigidity into (N). Once the axis is forced to be a circle, or to have
  small torsion, (LM) gives hyperbolicity. Conversely, ellipticity forces W|_Gamma and <Re(g/K)> to be small. The lane
  uses them in exactly this way in Corollary 11.1 and Theorems 12-13. I would not brief a lane on S4 items 2-4 alone.
  A natural extension is to write levels 3 and 4 in the same operator form: the quadratic forms F2, G2, H2 satisfy
  D-type equations with sources. Then look there for an energy identity that eliminates the constants. It would have
  to use reality at the subleading orders (see above).

## Errors and overstatements

1. `result.md` l. 2813 (Section 9 table) and `lane/code/nbhd_symbol.py` l. 3 say that `nbhd_symbol.py` is "not used
   in a/any proof". But the proof of Theorem 13 (l. 2489-2490) uses its items (1) and (2): P0 is invertible and free
   of constants, and the top-order coefficients vanish with Q. Correct: they are inputs of Theorem 13. Both are now
   confirmed independently (verdict 22).
2. `result.md` l. 585-586 (Theorem 5(c)(ii)) says the rank is dim J_m - 10 at stellarator-symmetric Killing jets,
   "proved for all symmetric elliptic Killing jets with Q != 0 in Lemma 7.2". Lemma 7.2 proves rank <= dim - 10 for
   all of them. Equality is computed at the tested jets, and by semicontinuity it holds on an open subset of the
   symmetric Killing family.
3. Fact (C) in the proof of Theorem 9' (l. ~1925-1935). The displayed C3 and X1 formulas hold when the large part of
   the constants lies along eta v, i.e. h_FF = eps'^2 c2 + 2 a_F eta~ and h_FFF = c3 + 3 alpha0 eta~/eps'^2. A literal
   reading with h_FF/eps'^2 and h_FFF bounded fails three of the identities (`review/C_thin/sheared_plainC.log`).
   The proof (Step 0) actually uses Proposition 7.15(b) at c1 = 0, which holds. Correct: state (C) in that
   parametrisation.
4. Remark (2) after Theorem 11 and `nbhd_symbol.py` item (1): "rows: the e^{i nu s} and e^{-i nu s} parts of E1".
   Read literally, the two rows are equal and the determinant is 0. Correct: the e^{i nu s} parts of E1 and of
   conj(E1).
5. Proposition 7.14 (l. ~1890): the minors "formed with the rows of D0 I3, ..." have the stated values with the row
   of M3 = 2|K|^4 D0 I3. With D0 I3 itself they are 1/(2 k0^4) times these values. Harmless.
6. Proposition 7.6 (l. ~1318), two harmless points.
   - "Only for |n| >= 4 ((n^2 - 4)^2 >= 6 n^2)": the inequality also holds at n = +-1, where both roots of q_1 are
     negative. Positive roots need n^2 > 4 as well.
   - The "Cauchy bound 428" depends on the normalisation of the resultant. The normalised degree-12 resultant,
     20736 n^6 (16 n^6 + 725 n^4 - 2214 n^2 + 1664), has no real root at all (verdict 15).
7. `result.md` Theorem 3(b) and Theorem 9'' do not identify the Riccati equation as the sigma equation of
   Garren-Boozer and Landreman-Sengupta (see "The loop identity", (2)). This is an omission of a citation, not an
   error.

## Relation to the graph

**Dictionary.** (N_sigma) is the conclusion of Theorem 1 [c288533e] without (AX). (N) is the closed-axis conclusion of
Theorem G [6493f896] / G* [d9e8e3c6] without (AXG'_L) / (A*_L). None of the lane's results uses a finite statement of
the graph. They are unconditional partial cases.

**Overlap with round 3 (not in the graph).** The round-3 near-axis lanes M23, X28, X30 and X31 were refereed in
`swarm/ORCH/referee_round3.md` (l. 1155-1340). They appear in the graph only through Q8 [4b1dee36]. M126
re-derived several of their results independently, in another formulation (strong QS, the potential's multipoles
along the axis, instead of Garren-Boozer with prescribed |B|):
- Theorem 4 corresponds to M23 Thm 2: one condition at second order.
- Proposition 7.1 corresponds to M23 Thm 3: third order is a flow inside a hypersurface.
- Theorem 5 corresponds to M23 Lemma 4: helices are isolated third-order solutions, ACCEPTED there. M126 adds the
  germ statement and the open class.
- Theorem 6 corresponds to M23 Lemma 5: P = T = 0 never passes third order unless it is a helix (accepted in outline
  there; ACCEPTED here, with an independent check).
- Proposition 7.8(d) and Theorem 9(i) correspond to X28: nearly circular vacuum axes have nu = O(eps^2), with an
  indefinite quadratic coefficient.
New relative to round 3 and to the graph: Theorems 2, 7, 8-8'', 9-13, the loop identities, and Proposition 7.6.

**Graph facts touched.**
- Near-symmetry rigidity [795c032a] (X15) works at points of U, which have G(0) != 0. Theorem 5 is its analogue at
  axis points (G = 0), which X15 does not cover.
- Local rigidity at symmetric crossing jets in the (AX) programme: [5dcb6653], [a43ac028], [812095de]. Stage 11 is
  injective at the symmetric jets off Gamma11. Theorem 7 is an independent, axis-hierarchy version at sample jets
  and on open sets of them. It corroborates those facts and covers less. Lemma 7.2 adds an explanation: within
  levels <= 4 every symmetric Killing jet has one first-order deformation, so the stage-11 injectivity must use
  higher levels. There is no contradiction: the truncations differ.
- Q8 [4b1dee36] (near-axis closed non-planar curves at third order): Theorems 9-13 answer it near the circle, in
  vacuum. Q8 stays open far from the circle, and with pressure (M23: third order does not obstruct closed axes with
  pressure).
- Theorem G's conclusion ("the axis is a round circle, Hess psi indefinite") is proved by Theorems 10-13 near
  circles, without (AXG').
- Exact QS fields that are not answers [fd225ecb]: Theorem 2 adds a solution in the wrong signature.

**Proposed facts** (texts for the graph merge; every file cited is in git under `swarm/M126/lane/`, and my checks
are in `swarm/M126/review/`; I did not commit anything):

1. *Loop identities on a closed QS axis (M126, (S4.1) and (LM)).*
   - Statement: for every QS germ along a closed axis, with b = 1,
     -h_F oint kappa^2 = oint (kappa'^2 + kappa^2 tau^2 - 4 kappa^2 |Q~|^2), and
     h_F = <Re(g/K)>^2 + <rho^2> + omega0^2 <kappa^-4> - 2 omega0 <tau kappa^-2>.
   - Consequences: a planar closed axis is never elliptic. An elliptic closed axis has
     Omega^2 <= <tau kappa^-2>^2/<kappa^-4> <= <tau^2>, |W|_Gamma| < 8 sup|tau| sup kappa^2 and
     |<Re(g/K)>| < 2 sup|tau|.
   - Scope: these are level-2 (first-order) identities. (N) <=> h_F >= 0 for every QS germ along a closed axis, and
     this is only a reformulation. The underlying equation is the vacuum sigma equation (Landreman-Sengupta 2018,
     (5.69)).
   - Grade: proved | ACCEPTED.
   - Evidence: `lane/result.md` l. 836-846, 2083-2100; `review/hand/loop_identity.py`; (L2) by
     `review/A_hierarchy/`.
2. *Signature (M126 Theorem 2).*
   - Statement: in R^{2,1} (equivalently, complex-valued on a Euclidean tube) there is a pair satisfying 1-4 with
     Killing u, a closed axis and h_F < 0. So a proof of (N) must use the definiteness of the metric.
   - Grade: proved | ACCEPTED.
   - Evidence: `lane/result.md` l. 234-282; `review/thm2/check_thm2.py`.
3. *Rigidity at nondegenerate Killing axis jets (M126 Theorem 5, Corollary 5.1).*
   - Statement: a QS germ whose 11-jet of axis data at one axis point is near a nondegenerate Killing jet has u
     Killing. Hence no pair as in (N) has an axis point at which the 12-jet of B is that close to such a germ.
   - Scope: the nondegenerate Killing jets are an open subset of the Killing family. It contains the four exact jets
     (elliptic helices p0 and p1, a hyperbolic helix, and a hyperbolic axisymmetric circle without up-down symmetry),
     but not the Q = 0 jets or the stellarator-symmetric ones.
   - Grade: exact | ACCEPTED.
   - Evidence: `lane/code/rigidity_cert.py`; `review/A2_ranks/thm5.py`; base polynomials `review/A_hierarchy/`.
4. *Quadrupole-free axes (M126 Theorem 6).*
   - Statement: an elliptic QS germ with Q = 0 on an arc has u Killing. So (N) and (N_sigma) hold for pairs whose
     potential has vanishing normal Hessian along an arc of the axis.
   - Grade: proved | ACCEPTED.
   - Evidence: `lane/code/theorem4_check.py`; `review/A_hierarchy/compare.log`.
5. *Rigidity at symmetric helical Killing jets in the symmetric class (M126 Theorem 7, Corollary 7.3).*
   - Statement: a stellarator-symmetric QS germ whose 12-jet of axis data at a symmetric axis point is near the jets
     A, B, C, D (elliptic), E or H (hyperbolic), or near an open set of symmetric Killing jets around them, has u
     Killing. Hence (N_sigma) holds on that open class.
   - Scope: jet order 11 is not enough.
   - Grade: exact | ACCEPTED.
   - Evidence: `lane/code/sym_rigidity.py`; `review/A2_ranks/thm7.py`.
6. *No analytic family of counterexamples starts at an axisymmetric vacuum field (M126 Theorems 8, 8', 8'',
   Corollary 7.7).*
   - Statement: if (B_eps, u_eps) satisfy 1-2 on a fixed solid torus, real-analytic in (x, eps), and B_0 is
     axisymmetric, then no sequence eps_j -> 0 gives pairs as in (N) with axes converging in the torus.
   - Scope: for B_0 = c grad(phi) the hypotheses may be put on B_eps alone (non-collapsing QS tubes). For the limit
     fields with a hexapole or higher multipole (f = O(dist^3)) it rests on Proposition 7.6.
   - Grade: proved | ACCEPTED (Theorem 8, 8''); exact | ACCEPTED (Proposition 7.6, Theorem 8', Corollary 7.7).
   - Evidence: `lane/result.md` l. 1084-1412; `lane/code/multipole_sym.py`, `multipole_sym5.py`;
     `review/B_prop76/`.
7. *(N) near the circle for fields bounded on a fixed tube (M126 Theorem 13, with Theorem 12).*
   - Statement: for N, r0, Bmax there is delta > 0 such that no pair as in (N), with |B| = 1 on an axis of length
     2 pi N and B a vacuum field with |B| <= Bmax on the r0-tube around the axis, has
     ||kappa - 1||_H8 + ||tau||_H8 <= delta (equivalently, sup-norm closeness with another delta).
   - Grade: proved | accepted in outline.
   - Missing for ACCEPTED: written proofs of the quoted analytic facts (verdict 22).
   - Evidence: `lane/result.md` l. 2387-2516; `lane/code/thin_tube4.py`, `thin_tube6.py`, `shear_exact.py`,
     `nbhd_symbol.py`; `review/C_thin/`.
8. *Formal and finite-dimensional versions near the circle (M126 Corollary 9.1, Theorems 10, 11).*
   - Statement: formal families of closed axes converging to a circle, with W|_Gamma not identically 0 and bounded
     sextupole and octupole, have h_F > 0. If W|_Gamma -> 0 they are circles with constant data to all orders. In
     every finite-dimensional real-analytic family of closed curves, a neighbourhood of a circle contains no axis of
     a pair as in (N) with bounded sextupole and octupole.
   - Grade: proved | accepted in outline (verdicts 19-20).
9. *Engine: M126's near-axis hierarchy, levels <= 4 (`lane/code/level4.py`; base polynomials c, C3, O, w11, e03,
   e12).*
   - Grade: proved | ACCEPTED.
   - Evidence: independent re-derivation, identical polynomials; exact helical test (`review/A_hierarchy/`).

## Open questions

1. **(R4)** (`result.md` Proposition 7.1): does the reduced system of levels <= 4 have real solutions other than the
   Killing ones? It is three real ODEs for the curve z(s) in the hyperbolic plane, plus one conserved function. If
   it has none, (N) follows, together with every QS-germ rigidity. Over C the question is also open.
2. **The degenerate-axis problem** (`result.md` Sec. 7f, "What this says" 6(iii)). Is every closed solution of the
   small-W limit equations a circle? The limit equations are: K' = -2 conj(K) Q, G' = -2 conj(G) Q,
   Im(conj(K) G) != 0, D0 I3 = 0, J = 0, E1 = E2 = E3 = 0, with real constants. This is the simplest global form of
   (N) the lane found: polynomial in two real functions (kappa, tau). Proposition 7.14 proves it for formal families
   through the circle.
3. **Theorem 13 without the tube bound.** Equivalently, Theorem 12 without the frequency bound: unbounded sextupole
   or octupole, a degenerate quasilinear system with real characteristics near nu ~ 1/|Q|. Also Theorem 13(b)
   without its logarithmic condition (a possible resonance at nu = +-kappa^2/W|_Gamma).
4. **Non-symmetric germs near a symmetric Killing jet** (Remark 7.4). The second-order cone is exactly T K_12, which
   the lane states and the sub-agent confirmed, so only curves tangent to the Killing family remain. A third-order
   computation would decide them.
5. **A neighbourhood version of Theorems 8 and 8'.** Is there a C^k- or analytic neighbourhood of the toroidal field,
   or of the hexapole fields, free of pairs as in (N), without assuming an analytic family?
6. **Theorem 8' at every axisymmetric field with an X-point circle.** Only three sample fields are done (Remark
   (vi)), and those only by the lane's engine.

## What it answers

- **The premise is right.** The brief asks for what the project needs after the user's turn away from (AX): an
  unconditional, geometric or global argument for (N) or (N_sigma), and the dictionary to Theorem 1 is correct. The
  INBOX message of 22:11 was followed: one test (Section 7b), then structure and global arguments (7c, 7e, 7f). The
  lane did use its own exact algebra beyond "a few orders at a point": jets along the axis prolonged to order 12-13
  (Theorems 5, 7) and a Cartesian elimination to degree 5-6 (Proposition 7.6). Each runs in seconds, which is within
  "identities a reader can rerun in minutes", and none is a Groebner computation.
- **Against the brief's list of what is wanted:**
  1. A proof of (N) or (N_sigma): not achieved.
  2. Proofs on open classes: achieved.
     - Near nondegenerate Killing axis jets: Theorem 5.
     - Near symmetric helical Killing jets, in the symmetric class: Theorem 7.
     - For Q = 0 axes: Theorem 6.
     - For analytic families through any axisymmetric vacuum field: Corollary 7.7.
     - For axes near a circle when the field is bounded on a fixed tube: Theorem 13, in outline.
  3. Reductions: (R4) and the degenerate-axis problem are sufficient conditions. They are not shown to be equivalent
     to (N).
  4. A precise negative: Theorem 2. No argument of identity type can work.
- **What follows for the equilibrium problem.** Exactly quasisymmetric vacuum fields with a closed elliptic axis,
  with or without stellarator symmetry, cannot be:
  - near a nondegenerate helical or axisymmetric Killing germ at any axis point;
  - quadrupole-free along an arc of the axis;
  - reached analytically from an axisymmetric vacuum field;
  - (in outline) close to a circle while the field stays bounded on a tube of fixed radius.
  A counterexample would have to be far from every symmetric germ along the whole axis, or degenerate (thin tubes).
- **What remains open.** The generic case: axes far from circles and from Killing jets. Thin tubes. Pressure, which
  the lane did not touch; there, third order does not obstruct (M23).

## Tools and techniques

- **The near-axis hierarchy in strong-QS form.** Levels <= 4 written as ODEs for (K, g, Q) along the axis, with the
  multipoles of order >= 3 algebraic (Lemma 4.2). It is independently confirmed, small (polynomials of at most 363
  terms), and runs in seconds. It is reusable for any near-axis question in vacuum. A pressure version would need
  the MHS analogue of Lemma 4.2.
- **The level-2 geometry.** The axis data form a curve in the hyperbolic plane. Killing germs are fixed points, and
  the strain of u is the hyperbolic speed (Theorem 3). With (LM) and (S4.1) this converts "the axis is a circle" or
  "the torsion is small" into hyperbolicity. My operator form, D^2 (kappa n) = h_F kappa n with
  D = nabla^perp + Hess_perp chi, may help to organise the higher levels.
- **The shear and the elimination of the conservation law** (Propositions 7.12(a), 7.15). The small-W limit gets
  bounded limit equations E1, E2, E3. Together with the compactness argument (Theorem 12) and analyticity of the
  axis confining the deviation to frequencies of order log(1/delta) (Theorem 13), this is a template for other
  neighbourhood theorems near symmetric fields. That includes the near-symmetry questions of the graph (X25, X26)
  for MHS.
- **Fourier modes around the closed axis for analytic families** (Theorem 8). Integrality of the mode number turns
  first-order rigidity into all-order rigidity, with a Smith-normal-form convergence step. Compare the global-mode
  arguments of X25 and X26 for MHS ([fc7022a9], [2abeef12]); I did not compare them in detail.

## Important

- **No accepted fact of the graph is shown wrong or incomplete.**
- **Theorem 13 is a new, unconditional partial result for (N).** It is accepted in outline and its exact inputs are
  ACCEPTED. It should enter the graph with its scope: delta not explicit; the field must be a bounded vacuum field
  on a tube of fixed radius around the axis.
- **The round-3 near-axis results (M23, X28, X30, X31) are not in the graph.** They are referenced only through Q8.
  The merge should enter M126's facts under Q8, with the cross-references in "Relation to the graph", so that the
  two formulations are linked.
- **Loop identity (the coordinator's question).** (S4.1) is correct and ACCEPTED. It is a level-2 identity, a weighted
  mean of the known sigma equation, and the equivalence with (N) is a reformulation. S4 items 2-4 and S5 do not give
  a realistic route to the inequality. Details: section "The loop identity".

## Next steps

1. **A lane on the degenerate-axis problem** (open question 2). It is the global form of the near-circle mechanism.
   It is polynomial ODEs on a closed curve, fits the user's geometric direction, and its linear and quadratic
   analysis at the circle is already done and ACCEPTED (Propositions 7.12, 7.14).
   Worth deciding first: whether its closed solutions near a circle are circles without the frequency bound. That is
   the step from Theorem 12 to a full neighbourhood, and the same step that removes the tube in Theorem 13.
2. **A short writing lane, or a second referee reading,** to bring Theorems 12 and 13 to ACCEPTED. Write out the
   analytic part: the analyticity of frakF and X1^reg between Sobolev spaces, the remainder bounds, and the bound on
   R(nu). The bookkeeping of Theorems 9', 9'' and 10 is lower priority, because Theorems 12 and 13 do not use it.
3. **Thin tubes** (open question 3): the regime of unbounded multipoles. The lane identified the obstacle: a
   degenerate quasilinear system with real characteristics at nu ~ 1/|Q|.
4. **My suggestion for the inequality route.** Write levels 3 and 4 in the operator form of level 2: D^2 k = h_F k
   for the curvature vector, and D-equations with sources for the quadratic forms F2, G2, H2. Then look for an
   energy identity that eliminates the constants. It must use reality at the subleading orders, as the near-circle
   analysis shows. This is speculative; at most a side question in lane 1.
5. **Lower priority.**
   - Theorem 8' for all X-point axisymmetric fields: a symbolic elimination with the pivots depending on (q1, q2).
   - Non-symmetric germs near symmetric Killing jets: a third-order computation (Remark 7.4).
