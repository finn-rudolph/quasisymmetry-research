Last updated 2026-12-01 by the referee of X60 (Claude Opus 5.5)

# X60 review: a sign theorem for h_F near noncircular spherical axes

Refereed: `lane/BRIEF.md` (= `BRIEF.md`), `BRIEF_NOTES.md`, `statements/N_closed_axis.md` and its dictionary,
`lane/result.md` (305 lines), `lane/NOTES.md` (one status line), `lane/INBOX.md` (empty), `lane/check_levels.py`,
`lane/near_circle.md`, `lane/polys/`. Compared with `swarm/M126/REVIEW.md` (Theorem 13 and the open questions), with
the graph index, and with X59's statement `statements/degenerate_axis.md` (read only; X59's lane not touched).

Every computation ran through `swarm/sw run X60` on cores 8-15, well under 1 GB. My files are in `review/`:
- `rerun.log`: all outputs and times below.
- The lane's `check_levels.py`, rerun on a scratch copy of `lane/` whose sha256 sums match `lane/SHA256SUMS.txt`:
  "Exact comparisons passed for all seven attachments and (9), (10a), (15), (18)", 1.5 s.
- `check_loop_limit.py` (0.5 s): my own loader and derivation rule, against M126's C3
  (`swarm/M126/review/lanepolys/C3.txt`, byte-identical to `lane/polys/C3.txt`; ACCEPTED in M126's review, verdict 4,
  by two independent derivations). It does not import the lane's code. Checks (8), (9), (10), (10a), the general form
  of (16)-(17) with the constants, the way Q'' enters A, and the algebra of the regularised basis. Negative controls
  (a wrong coefficient in (8), in E, a wrong factor in (10)) fail, as they should.
- `check_sphere.py` (2.5 s): exact: (1), (13), the exactness of y tau on spheres, (14), the constant vector V, J0,
  the integrand of (15) and the Jensen identity. Numerical (DOP853, rtol 1e-12): E from the space-curve definition
  vs (1) on an explicit spherical curve (agreement 7e-12); for E = 0.4, 0.7, 0.95, 1, 1.05, 1.6, 4 the azimuth
  increment of a positive lobe vs (15) (agreement 1e-12), and the self-intersection of the lobe (the symmetric pair
  found by the lane's argument coincides to 1e-13; to 4e-9 at E = 1, where the lobe passes through the pole). In the
  E = 1 line the printed "alpha" is alpha_reg - pi mod 2 pi, because the unwrapping jumps at the pole. This agrees
  with the lane's alpha_reg = 3.735 > pi.
- `check_example.py` (0.2 s): the example at the end of Section 4 (spectral, 256 points).
- `check_hyperbolic.py` (0.6 s): my reformulation of the limit criterion in the hyperboloid model (Tools).

## Summary

- **The sign theorem holds.** Every noncircular, real-analytic, closed, embedded curve on a round sphere has an H^4
  neighbourhood in which every solution of levels 2 and 3 with W|_Gamma != 0, in particular every QS germ, has
  h_F > 0. No bound on the field, the multipoles or the Taylor constants. The neighbourhood is not uniform: it
  shrinks as the curve approaches a circle. **ACCEPTED.** The decisive exact inputs, the loop identity (9) and the
  singular limit (10), are confirmed against M126's C3 by my own code. The energy (1), the convexity (13) and the lobe
  self-intersection of Section 4 are confirmed exactly and numerically. I read the limit argument line by line.
- **The general limit criterion (11) is correct** (ACCEPTED). It is more general than the headline. It applies at
  every closed curve with positive curvature. Where it applies, no elliptic level-3 axis with small W|_Gamma comes
  near the curve, for any field strength. On the level-2 boundary Sigma = {integral of tau/kappa^2 = 0}, which
  contains all planar and spherical curves, the restriction to small W|_Gamma can be dropped.
- **(11) is the conservation law "I is constant" of M126's degenerate-axis problem**: near_circle.md (a), and the
  first equation of X59's statement `degenerate_axis.md`, there in the scaling of M126. The lane did not notice this.
  So X60 does two further things:
  - It derives that law as a necessary condition with no assumed scaling of the constants and no multipole bound, as
    long as the independence condition holds.
  - Its Sections 3-4 and the end of Section 2 prove that no noncircular closed embedded spherical curve, and no
    noncircular planar curve, satisfies the law. This is a partial answer to X59's question.
- **The planar version** (any prescribed bound on the sextupole) is accepted in outline. **The operator form of
  levels 3-4** (part (A) of the brief) reproduces all seven M126 polynomials exactly: ACCEPTED.
- **Is "levels 2 and 3" enough?** Yes. A QS germ satisfies every level, so the conclusion holds for QS germs. Level 3
  suffices here because in the limit W|_Gamma -> 0 the level-3 identity becomes a constant-free equation on the
  limit curve, (11), which noncircular spherical curves violate. The theorem is consistent with M126's near-circle
  analysis: at the circle all three functions of the criterion vanish, and the linearisation of (11) is known result
  7(b), which has elliptic closed modes. The lane checks this in Section 6, and I re-derived it.
- **Not achieved:** a proof of (N_h), and a precise negative for a natural class. No accepted fact is contradicted.

## Verdicts

1. **Levels 3 and 4 in tube-operator form** (`result.md` (2)-(6), l. 11-88). This covers:
   - the jets F_n, G_n, H_n through the operators D, L_1, L_2, and W_1, W_2 through brackets;
   - the target equations (6), with the derivatives of h from (D);
   - the elimination of each new multipole by the isomorphism q -> 4 d_{Jk} d_k q;
   - the transport identity (7), B.grad S = h_G S + det(grad F, grad R, B) - w_G R. It shows that once the area
     equations hold, R_{n-1} is a multiple of F_1^{n-1};
   - the list of genuine scalar conditions: R_2(k) at level 3; Delta_v S_2 and R_3(k) at level 4.

   **ACCEPTED (exact).** Evidence: `check_levels.py` reproduces c, C3, O, w11, e03, e12 and w0 exactly from (2)-(6).
   Those polynomials are M126's, confirmed by two independent derivations, so this is a cross-check of two
   formulations. I verified (7) by hand: L_B(W dvol) = L_B(dF dG dchi) = dF dH dchi, with (D) in the form
   G w_F + h w_G = h_G w. The leading part of (7) is D S_{n-2} = [F_1, R_{n-1}], since d_v F_1 = 2k. The counting
   agrees with known results 5 and 6. Level 4 is given in this operator form, not reduced to a closed invariant
   scalar form like that of known result 6. The lane only remarks that the trace and cube equations are the
   commutator and quadratic conditions there. That is enough for what the brief asked.

2. **Loop identity (9), (9a)** (l. 100-113). With y = kappa^-2, p = <k, Dk> y, q = omega_0 y and b = h_F, level 3
   is A = h_FF + omega_F U_0 + omega_G V_0. Here A = A_0/kappa^4 is free of the level-3 constants, U_0 = p^2 - 3q^2 +
   4q tau and V_0 = 2bp + 4pq tau + 2qq'. Hence the Gram determinant (9a) of (1, U_0, V_0, A) vanishes for any test
   functions. **ACCEPTED (exact).**
   - Evidence: `check_loop_limit.py` checks the coefficients of h_FF, omega_F and omega_G in C3 as -kappa^4,
     -kappa^4 U_0 and -kappa^4 V_0. This is independent of the lane's derivation, which substitutes a = -p/omega_0
     into known result 5 and uses (8). I also did that substitution by hand.
   - (9a) is a direct consequence. The useful content is (9) together with the regularised basis of verdict 4.

3. **Singular limit (10), (10a)** (l. 115-131). At Dk = 0, b = 0: A = 2(y E')' with E = |nabla k|^2/kappa^2 +
   kappa^2/4, and beta = y E' = kappa'/(2 kappa) + y (m^2)'. (10a) holds at general level-2 data:
   2 kappa^2 A = t' + 2 tr(M E_G) + b(kappa^2 - 2m^2) - 2<g, Mk> - |g|^2. **ACCEPTED (exact).**
   - Evidence: `check_loop_limit.py`. A is computed from C3 at g = 0, h_F = 0; that set is invariant under the
     derivation, so substituting before or after differentiating gives the same. The lane's script checks (10a),
     not (10) itself; (10) is now checked.
   - I also checked that the second derivative of Q enters A_0 only through 8 kappa^2 (|Q|^2)''. This is what makes
     A converge as a distribution (in H^-1) when the axes converge in H^4. It confirms the lane's convergence step,
     which uses (10a).

4. **Limit criterion (11)** (l. 133-160). The setting: a closed reference curve of positive curvature, and v the
   mean-zero primitive of 2(y tau - mean(y tau)). Suppose 1, v', (v^2 + y^2)' are linearly independent and
   y E' is not in span{1, v, v^2 + y^2}. Then there are a neighbourhood U and w_0 > 0 such that every level-3
   solution along an axis in U with 0 < |W|_Gamma| < w_0 has h_F > 0. If moreover mean(y tau) = 0 on the
   reference, the restriction on W|_Gamma can be dropped. **ACCEPTED.**
   - I read the proof line by line and found it correct and complete in its essentials. The steps:
     - From (12) and b <= 0: |b| + mean(p^2) = O(|w|) and the variation of p is O(|w|).
     - v_w -> v in C^1 (Arzela-Ascoli and uniqueness of the mean-zero primitive). Then p, q, g -> 0 in H^2 and M
       converges in H^1.
     - A_n -> A_lim in H^-1 (verdict 3).
     - The regularised basis 1, X1 = (U_0 - P*^2)/w, X2 = (V_0 - P* U_0 - 2bP* + P*^3)/w^2 converges uniformly to
       1, 4y tau, (v^2 + y^2)'. Its coefficients are w(omega_F + P* omega_G) and w^2 omega_G; I checked the
       algebra exactly.
     - Pairing with the three fixed limit functions gives a matrix converging to their Gram matrix, so the
       coefficients converge, however h_FF, omega_F and omega_G diverge. Integrating once gives (11).
   - The corollary at l. 160 holds: a reference with a symmetry by an orientation-reversing isometry, nonconstant E
     and independence. See Errors 2 for its scope.

5. **Rank loss with a bounded sextupole; planar references** (l. 162-171). If the harmonic sextupole is uniformly
   bounded, (11) is necessary without the independence. Hence every noncircular closed planar axis of positive
   curvature has an H^4 neighbourhood with h_F > 0 for level-2-3 solutions whose sextupole obeys a prescribed bound.
   **Accepted in outline.**
   - Correct: the pairings <W_1, Jk> = 8w^2 omega_G and <W_1, yk> = 8w(omega_F + p omega_G) (checked by hand),
     which bound the two regularised coefficients. Also the planar two-extrema argument: y E' = C_0 + C_2 y^2
     vanishes at both extrema of kappa, so C_0 = C_2 = 0, while E = kappa^2/4 differs there.
   - Missing for ACCEPTED: a written proof that W_1 is bounded in H^-1 (stated in three sentences), with the norm in
     which the sextupole is bounded made explicit.

6. **Sign theorem near spherical curves** (l. 3-9, Sections 3-4). Statement as in the Summary. **ACCEPTED.**
   - Section 3 (on the sphere):
     - r = R(-cos phi n + sin phi t), 1/kappa = R cos phi, tau = phi', d = tan(phi)/R; so y tau =
       R^2 cos^2 phi phi' is exact and mean(y tau) = 0.
     - v is an increasing function of phi with dv/dphi = 2y.
     - (13): dy/dv = -tan phi and (v^2 + y^2)_vv = sec^2 phi > 0, which gives the independence.
     - (1) is the formula for E.

     All of these are checked exactly in `check_sphere.py`, and (1) also numerically on an explicit spherical curve
     from the space-curve definition of E. The sign argument is correct: f(v) = y E' vanishes at both ends of the
     range of v, where phi' = 0; strict convexity would give it a fixed sign, against the zero mean of E'. So E is
     constant.
   - Section 4 (constant E with nonconstant periodic d): the steps are
     - (14);
     - the constant vector V = d x + d'T + (E + 1/2 - d^2/2) e, with |V| = sqrt(E(E+2));
     - the azimuth formula and (15);
     - Jensen with the root mean square z, and the identity (z-1)(6z^2+14z+7)/4;
     - the intermediate-value step for E < 1, E > 1 and the pole case E = 1.

     All of these are checked exactly or read, and confirmed numerically for seven energies: the lobe crosses itself
     at the pair the argument predicts (`rerun.log`). A positive lobe is shorter than the period of d, so the
     crossing contradicts embeddedness.
   - The hypotheses are used as stated: noncircular (otherwise d is constant); embedded (only in Section 4; the
     theorem without "embedded" holds when E is nonconstant, for example when d has one sign); analytic (stronger
     than the proof uses).

7. **The neighbourhoods contain axes that level 2 allows to be elliptic** (l. 229-234). **ACCEPTED.** The first
   variation of the integral of y tau under a vertical displacement f is the integral of C f', with C = y kappa +
   (y'/kappa)'. `check_example.py` confirms C = -5/2, 9/2 at the extrema of u. It also confirms that on the spherical
   graphs of radius 5 and 20 the integral of y tau has derivative 47.5 and 48.2 in the direction f' = C - mean(C),
   tending to the planar value 48.25 (the integral of (C - mean C)^2). So level 3, not level 2, does the work in the
   theorem.

8. **Constant curvature and constant |M|** (Section 5, l. 238-269). A closed level-3 axis with kappa and m constant
   is a circle, with h_F > 0. **Accepted in outline.**
   - My `check_loop_limit.py` confirms the trace identity behind (16)-(17) against C3 in a general-curvature form
     with the constants: E_G Jk = E_F Jg - omega_0 k + 2 omega_0 (omega_F k + omega_G g), and 2 C3/kappa^2 =
     t' + 2 tr(M E_G) + b(kappa^2 - 2m^2) - 2<g, Mk> - |g|^2 - 2h_FF kappa^2 - 4b omega_G kappa^2 p - 2omega_F |g|^2.
     (16)-(17) are its specialisation to constant curvature (I checked the translation by hand).
   - The reduction (18) is checked only by the lane's script (rerun).
   - I read the logic and found it correct: periodicity forces n = 0 somewhere; (p + in)' = i(2q - n)(p + in); the
     phase speed 4q - 3n; the even part on the circle p^2 + n^2 = m^2; r^2 + 2m^2 = 0.
   - Missing for ACCEPTED: an independent check of (18).

9. **Trigonometric torsion** (l. 271-289). A constant-curvature closed level-3 axis has no nonconstant torsion that
   is a trigonometric polynomial. **CLAIM.** I checked the leading term: on a branch with p^2 ~ -2qn, the
   contraction gives 2 tau m^2 q - m^2(nq + p^2) ~ -q n^3. I did not check the remaining O(|n|^{5/2}) bookkeeping
   and the algebraicity step in full. The result is incidental.

10. **Test at the circle** (Section 6). In the small-W scaling, the centred identity (9) linearises to known result
    7(b): kappa_1'' + 4a_G I^2 k_0^-2 kappa_1' = 4 I B_* k_0^-1 tau_1. **ACCEPTED.** I re-derived it from (10) and
    the regularised basis: A = eps kappa_1''/k_0, X1 -> 4 k_0^-2 eps tau_1, X2 -> -4 eps k_0^-5 kappa_1'. As a
    consequence, loop projections of level 3 alone cannot decide near the circle. This is an informal negative, not
    a theorem.

11. **(12) and "every spherical axis has h_F > 0"** (l. 141, 180). Correct, and already a consequence of known
    result 3. Not new.

## Errors and overstatements

No mathematical error found. Points to state precisely:

1. `result.md` l. 3: the neighbourhood depends on the reference curve. It has no lower bound as the curve
   approaches a circle; l. 293 says so. The headline should say it.
2. l. 160: the corollary needs an *orientation-reversing* symmetry gamma(s) -> gamma(-s), under which tau is odd and
   mean(y tau) = 0. Stellarator symmetry is a rotation by pi: orientation-preserving, with tau even and in general
   mean(y tau) != 0. **The corollary does not cover stellarator-symmetric axes.**
3. l. 88: the script checks (10a); (10) itself is derived by hand from (10a). It is now confirmed by
   `review/check_loop_limit.py`.
4. Omission: (11) is near_circle.md (a)'s conservation law I_3, without the small-W scaling (Relation to the
   graph). The lane compares only with 7(b), in Section 6.

## Relation to the graph

The graph has no node for (N_h) and no M126 fact yet: the index shows none. The M126 review proposed them and they
are not merged. The related node is Q8 [4b1dee36], "near-axis closed non-planar curves at third order" (M23, X28,
X30, X31: no sign argument at third order). Through the dictionary, (N_h) is the closed-axis conclusion of Theorems
G [6493f896], G* [d9e8e3c6] and 1 [c288533e] without their (AX)-type hypotheses. I checked the dictionary: the
conventions agree with my own check, where omega_0 = Im(conj(K) g) and W|_Gamma = 4 omega_0 match w0.txt. Every X60
result is new. None contradicts a fact. Proposed entries, to sit with M126's (N) facts under Q8:

1. **(N_h) near noncircular spherical axes (X60 sign theorem).**
   - Statement: let Gamma_0 be a closed, embedded, real-analytic curve on a round sphere, not a circle. There is a
     neighbourhood U of Gamma_0 in H^4 (arclength parametrisations, length normalised to that of Gamma_0) such
     that every solution of levels 2 and 3 along a closed axis in U with W|_Gamma != 0 has h_F > 0. In particular
     no QS germ (statement N_closed_axis) with h_F <= 0 has its axis in U.
   - Scope: nothing is assumed about the field, the multipoles or the constants. U depends on Gamma_0 and
     degenerates as Gamma_0 approaches a circle. U can contain nonspherical axes with nonzero integral of
     tau/kappa^2, on which level 2 alone allows elliptic data. This is shown for the lane's example (verdict 7);
     it is plausible in general but not shown.
   - Grade: proved | ACCEPTED.
   - Evidence: `swarm/X60/lane/result.md` Sections 2-4; `lane/check_levels.py`; `review/check_loop_limit.py`,
     `check_sphere.py`, `check_example.py`, `rerun.log`.
2. **The level-3 loop identity and its W -> 0 limit (X60).**
   - Statement: with y = kappa^-2, p = <k, Dk> y, q = omega_0 y and b = h_F, level 3 (sextupole eliminated) is
     A = h_FF + omega_F (p^2 - 3q^2 + 4q tau) + omega_G (2bp + 4pq tau + 2qq'), with A free of the level-3
     constants. At Dk = 0, b = 0: A = 2(y E')', E = |nabla k|^2/kappa^2 + kappa^2/4.
   - Criterion: let Gamma_0 be closed with kappa > 0, v the mean-zero primitive of 2(y tau - mean y tau). Suppose
     1, v', (v^2 + y^2)' are independent and y E' is not in span{1, v, v^2 + y^2}. Then there are U and w_0 > 0
     with h_F > 0 for every level-3 solution on U with 0 < |W|_Gamma| < w_0. If mean(y tau) = 0 on Gamma_0, the
     bound w_0 is not needed.
   - Grade: exact | ACCEPTED (identities); proved | ACCEPTED (criterion).
   - Evidence: `result.md` Section 2; `review/check_loop_limit.py`.
3. **(N_h) near noncircular planar axes for a bounded sextupole (X60).**
   - Statement: for every noncircular closed planar curve of positive curvature and every Lambda there is an H^4
     neighbourhood in which every level-2-3 solution with |harmonic sextupole| <= Lambda and W|_Gamma != 0 has
     h_F > 0.
   - Grade: proved | accepted in outline.
   - Missing for ACCEPTED: verdict 5.
4. **Spherical and planar closed solutions of the I-law (X60; X59's statement, M126 open question 2).**
   - Statement: the law "I = u(|p|^2)' + Re(p)/2 - a_F m - a_G(m^2 + u^2)/2 is constant", with m' = 2u tau,
     u = kappa^-2 and real constants, equivalently (11), has no closed solution that is a noncircular embedded
     spherical curve or a noncircular planar curve. The other equations of the limit system (P-hat = 0) are not
     used.
   - Grade: proved | ACCEPTED.
   - Evidence: `result.md` l. 171, Sections 3-4; the identification of (11) with I in `check_hyperbolic.py` and
     verdict 4: u(|p|^2)' + Re(p)/2 = y E', and span{1, m, m^2 + u^2} = span{1, v, v^2 + y^2}.
5. **Levels 3-4 in tube-operator form, transport identity (X60).**
   - Grade: exact | ACCEPTED.
   - Evidence: verdict 1.
   - Engine note: this is a second exact formulation of M126's polynomials, small enough to read.
6. **Constant curvature (X60 Section 5).**
   - Statement: a closed level-3 axis with kappa and |M| constant is a circle.
   - Grade: proved | accepted in outline.
   - Not to enter: the trigonometric-torsion statement (CLAIM).

## Open questions

1. **The I-locus on Sigma.** Which closed curves with mean(y tau) = 0 satisfy (11)? This is X59's question with
   only its first equation. Near the circle, 7(b) has closed linear solutions, so (11) alone probably does not force
   circles. The full limit system adds P-hat = 0. Every curve of Sigma outside this locus and outside the rank-loss
   locus of question 2 has the neighbourhood property of fact 1.
2. **Rank loss without a multipole bound.** 1, v', (v^2 + y^2)' are dependent exactly when the limit curve (v, y)
   lies on a hyperbolic geodesic (Tools). That includes all planar curves (v = 0) and other curves of Sigma. Is
   (11), or the sign, still forced there when the sextupole is unbounded?
3. **Level 4 in the same limit.** At level 3, the regularised argument proves the two constant combinations that
   M126's small-W scaling assumed, w(omega_F + P* omega_G) and w^2 omega_G, bounded under independence. Does the same
   argument at level 4 force the remaining scalings and give M126's full limit system (I and P-hat) without bounds?
   Together with an answer from X59, this would give bound-free neighbourhoods of whatever X59 excludes.
4. **Away from small W.** Off Sigma, (12) bounds the elliptic range by |w| <= 2|mean(y tau)|/mean(y^2). For w not
   small, (9) gives no sign. No tool so far.
5. **Uniformity at circles.** Does fact 1 combine with M126's Theorem 13 (bounded fields, near the circle) into a
   neighbourhood of all spherical curves of bounded H^5 norm, for fields bounded on a fixed tube?

## What it answers

- **Against the brief.**
  - (A): achieved, exact.
  - (B): the second outcome in the brief's order of value. It gives an identity that removes the three level-3
    constants: (9) with (9a), and in the limit the regularised basis. It proves h_F > 0 on a new class: bound-free
    neighbourhoods of noncircular spherical curves, and, with a sextupole bound, of noncircular planar curves.
  - No proof of (N_h), no precise negative. Section 6 shows why a level-3 loop projection cannot decide at the
    circle, which is what known result 7 led the brief to expect.
  - The work is geometric (the curve of metrics, convexity, an elastica-type conserved vector, embeddedness), as the
    user's steer asked. It is not a Taylor expansion.
- **Premise.** The brief asked what the project needs after M126 (next step 4 of M126's review). The statement is
  verbatim the brief's problem section, and the dictionary is correct (checked above).
- **Comparison with M126 Theorem 13.**
  - Theorem 13: near the circle (H^8), assumes a bounded vacuum field on a tube of fixed radius, uses levels <= 4 and
    the second-order analysis.
  - X60: near any noncircular spherical curve, with no bound at all, using level 3 only. Its neighbourhoods
    degenerate at the circle, exactly where Theorem 13 applies.
  - The results are complementary; neither contains the other. X60 is also independent of M126's Theorems 5 and 7,
    which constrain the jet at one point (near Killing jets) rather than the axis, and of Theorem 6 (M = 0 on an
    arc). Neither contains X60, nor is contained in it.
  - New relative to the graph and to M126: yes, all of it.
- **What follows for the equilibrium problem.** An exactly quasisymmetric vacuum field with a closed elliptic axis
  (h_F < 0) cannot have its axis H^4-close to a noncircular spherical curve, at any field strength. With a bounded
  sextupole, the same holds near noncircular planar curves. Near curves of Sigma where the criterion applies, it
  holds for every W|_Gamma; near other curves where it applies, for small W|_Gamma. A counterexample must stay away
  from these and, by M126, from circles (bounded fields) and from symmetric jets.

## Tools and techniques

- **The regularised basis.** Take a loop identity that is affine in diverging constants. Change to a basis whose
  members have limits, pair with fixed test functions, and pass to a limit equation free of constants. No a priori
  bound on the constants is needed. Reusable at level 4 (open question 3) and in other degenerate limits; it turns
  M126's assumed small-W scalings into theorems.
- **The transport identity (7)** explains, at every order, why each level has so few scalar conditions. It is
  reusable for the higher levels.
- **My reformulation (checked in `check_hyperbolic.py`).**
  - Let (v, y) be the limit of the curve of metrics: up to the isometry z -> -conj(z) and a horizontal shift, it is
    the brief's z = a + iy, recentred, and it is X59's mu = m + iu.
  - Put X = ((1 + v^2 + y^2)/(2y), (1 - v^2 - y^2)/(2y), v/y) on the hyperboloid in R^{2,1}. Then
    y.span(X) = span{1, v, v^2 + y^2}. So **(11) says: E' is the restriction of a fixed linear function on
    R^{2,1} to the curve X(s).**
  - For mean(y tau) = 0, E = (|X'|^2 + X0 + X1)/4: the hyperbolic speed squared plus kappa^2 = X0 + X1, a linear
    function along a null direction.
  - The rank-loss locus is "X(s) on a geodesic".
  - Spherical axes are exactly those whose (v, y) runs on a cycloid arch, rolled by a circle of radius R^2/2 on the
    ideal boundary. The lane's convexity (13) is the convexity of |z|^2 along that arch.
  - This may help X59 to read the I-law as a mechanical system on H^2.
- **The spherical lobe argument** (the conserved vector V of a constant-energy curve on S^2, azimuth increment by
  Jensen) is specific but clean.

## Important

- **No accepted fact of the graph is shown wrong or incomplete.**
- **The sign theorem is a new, unconditional partial result for (N), ACCEPTED.** It needs no bound on the field. It
  should enter the graph (fact 1, with facts 2-5), together with M126's still unmerged (N) facts.
- **X60 answers part of X59's question.** (11) is the I-law of `statements/degenerate_axis.md`: X59's
  u(|p|^2)' + Re(p)/2 is X60's y E'. X60 proves that no noncircular closed embedded spherical curve, and no
  noncircular planar curve, satisfies it, without using P-hat. The orchestrator should decide whether X59 or its
  referee should know; I did not touch X59.
- The symmetric-curve corollary (l. 160) is about mirror symmetry, not stellarator symmetry (Errors 2).

## Next steps

1. **Resuming X60 for its remaining ~3 h: worthwhile only on one narrow question.** My choice is open question 2,
   stated for the lane as follows:

   > At a closed reference whose limiting curve of metrics lies on a hyperbolic geodesic (all noncircular planar
   > curves of positive curvature, and the curves of Sigma with (v + c)^2 + y^2 constant), prove (11) or h_F > 0 for
   > H^4-nearby level-3/4 solutions with W -> 0 and no bound on the sextupole. Use the level-4 scalars
   > Delta_v S_2 and R_3(k) in the regularised limit to control the coefficient of the basis function that tends
   > to zero.

   - It is the lane's own first further direction, is well posed, and would make the planar statement bound-free.
   - Risk: level 4 is larger (e03, e12 are 8-10 kB each) and could drift into expansion work. A short stop rule
     helps: stop if the controlling combination is not identified within 2 h.
   - If the user prefers not to resume, nothing is lost: the result is complete as stated.
2. **After X59 reports:** a lane on open question 3 (the level-4 regularised limit). With X59's classification, it
   would give bound-free neighbourhoods of the curves of Sigma that X59 excludes.
3. **Graph merge:** facts 1-6 above, with M126's.
4. **A geometric idea for (N_h) itself** (the lane's second direction, with the H^2 reading). For h_F < 0 the form
   g (x) g - h_F k (x) k is D-parallel and positive definite. The one-parameter group generated by the constant
   connection matrix in the frame (k, Dk) is then a rotation of H^2 about a fixed point. (N_h) says the closed curve
   of metrics z(s) cannot coexist with such a centre under levels 3-4. A Bochner- or convexity-type argument for the
   distance to that centre is the natural form of the "energy identity" the brief asked for. This is speculative.
