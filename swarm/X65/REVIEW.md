Last updated 2026-12-01 by the referee of X65 (Claude Opus 5.5)

# X65 review: where positivity enters (N): a planar moment test, an area excess, a curved Bochner model

Refereed: `BRIEF.md` (= `lane/BRIEF.md` with the setup lines), `lane/result.md` (214 lines), `lane/check_moments.py`,
`lane/NOTES.md` (one status line), `lane/INBOX.md` (empty), the attachments (`lane/X60_BRIEF.md`, `lane/X60_result.md`,
`lane/M126_Thm2_and_failed_attempts.md`, byte-identical to `attach/`). Compared with `statements/N_closed_axis.md` and
its dictionary, `swarm/X60/REVIEW.md`, `swarm/X59/REVIEW.md`, `swarm/X62/REVIEW.md`, and the graph facts 2f15dd88,
7f470209, 545314ce, ec46046f, 9379e94a, bb2e13e1, 15799ba1, 1120cdc4 (`swarm/sw facts show`; the graph files themselves
were not touched).

Every computation ran through `SW_CORES=8-11 SW_MEM_GB=2 swarm/sw run X65`, peak 132 MB. My files are in `review/`;
`rerun.sh` regenerates `rerun.log` (about 3 min). Nothing there imports the lane's code.
- The lane's `check_moments.py` on a scratch copy whose sha256 sums match `lane/SHA256SUMS.txt`: "Moment matrix
  invertible. c0 > 9/10. Mean of y^2 = 11517/8192", 0.5 s.
- `check_moments_indep.py` (120 s): the example curve built as a space curve from its support function; curvature,
  Frenet normal, E and A_* = 2(yE')' by symbolic differentiation of gamma (not from the radius of curvature, no
  integration by parts); arclength moments by the trapezoidal rule at 40 digits with N = 192 and 384 (difference
  6e-41). Result: c0 = 0.98965559233297180738798, mean y^2 = 11517/8192 to 25 digits, det[C0 C1 C2] = 0.018856, all
  six table entries of the lane inside its intervals, odd entry -1/32. PASS.
- `scan_planar.py` (1.3 s, float64, spectral): the test on families of planar curves (see verdict 3 and Open questions).
- `check_bochner_model.py` (37 s, exact over Q): the model of the insufficiency theorem (verdict 7).
- `check_complex_axis.py` (0.5 s, exact): the lane's claim on M126's complex potential (verdict 9).

## Summary

- **Main result (the planar moment test): correct, ACCEPTED.** Let Gamma_0 be a closed planar curve with kappa > 0,
  and let C0, C1, C2 be the three closure moments of the lane's (1). If they are independent and 3 c0 > mean(y^2),
  then Gamma_0 has an H^4 neighbourhood in which every solution of levels 2 and 3 along a closed axis with
  W|_Gamma != 0 has h_F > 0. There is no bound on the field, the multipoles or the constants. The explicit curve with
  radius of curvature 1 + cos(2 theta)/4 + cos(3 theta)/8 passes the test, by the lane's exact enclosure and my
  independent 40-digit computation: c0 = 0.9897, mean(y^2) = 1.4059. The neighbourhood contains nonplanar axes on which
  level 2 alone allows ellipticity. These axes can be taken stellarator-symmetric (my observation).
- **What is new is closure, not positivity.** X60's planar theorem needed a sextupole bound because at a planar
  reference the diverging level-3 coefficient multiplies a basis function that tends to zero (4 y tau). X65 controls
  it with three exact identities, mean(tau n.e) = mean(tau n.gamma) = 0 on every closed curve. These are exactly the
  linear conditions for a torsion profile to come from a closed curve (Tools). **Positivity enters only through the
  mean of the level-2 Riccati equation**, |b| + mean(p^2) + w^2 mean(y^2) = 2w mean(y tau) with b <= 0. That is the
  known reality input (LM) / X60 (12), now evaluated at order w^2. No new positivity mechanism is found.
- **"An explicit curve" is a criterion for a class.** The proof is a criterion; one curve is certified, and the
  criterion is open in H^4. My scan:
  - In the family 1 + a cos 2t + b cos 3t, every full-rank curve with rho_min >= 0.5 passes (858 of 858).
  - Of 800 random curves of moderate amplitude, all pass.
  - Strongly elongated curves fail (mean(y^2) > 3c0, about 3).
  - **Rank is lost on every planar curve with a rotational symmetry of order >= 2** (ellipses, every N-fold
    field-period shape) **and on every curve of constant width** (C1 = 0). The lane mentions only central symmetry.
    So the planar shapes with field-period symmetry, the natural stellarator shapes, are not covered.
  - Near the circle the test passes with margin 2, but the conditioning degenerates like eps^2. So the neighbourhoods
    degenerate as in X60.
- **The area excess (2) is correct but adds nothing beyond level 2** (ACCEPTED, no new content). The limit ratio is a
  functional of the axis Gram matrices, that is of the level-2 curve of metrics z(s), and it equals 1 iff z is
  constant. "Constant Euclidean speed of the orbits" forces z constant, which forces a circle and h_F > 0 by the
  Riccati equation in one line. The class is not natural, and the area inequality uses no QS beyond level 2.
- **The insufficiency theorem (3) is correct** (ACCEPTED; all identities checked exactly, existence by
  Cauchy-Kovalevskaya). It is a positive-definite analytic tube with:
  - the full strong-QS structure and h_F < 0;
  - Ric(B,B) = 0 throughout, hence the exact scalar Bochner identity Delta F = 2|Hess chi|^2;
  - the metric, connection, curvature, torsion and M of any prescribed elliptic level-2 datum on a closed embedded
    Euclidean curve along its core.

  This rules out the scalar-Bochner, quotient-maximum-principle and orbit-averaging lines that the brief suggested,
  unless they use curvature beyond Ric(B,B). It does not block arguments that use Euclidean level 3 (the moment test
  does), and its hypothesis 3 is vacuous on the model.
  - My addition: with s-independent data the same construction gives a *Killing* u with h_F < 0, a positive-definite
    metric and Ric(B,B) = 0. So even in the Killing case positivity alone is not enough. The Euclidean input is that
    u^flat/|u|^2 is closed (a rotation).
- **The pointwise inequality (10)** is correct and elementary (ACCEPTED). On the axis it says |M|^2 >= 0, which is
  M126's observation "Q conj(Q) < 0" for the complex example. Not new in content.
- **Candid verdict.**
  - Real progress: about 80 lines (the closure identities and the limit argument), a clean idea that removes X60's
    sextupole bound off a rank-loss set.
  - As a result it is one more neighbourhood patch near Sigma = {mean(y tau) = 0}, the corner where (LM) forces
    W -> 0. Like X59/X60/X62 it says nothing where |W| is not small.
  - The negative (3) is useful as a filter for future attempts.
  - Decorative: (2) and (10).
- **No accepted fact is contradicted.** 2f15dd88's "Missing" line becomes slightly outdated (Relation to the graph).

## Verdicts

1. **Closure identities** (l. 33-37): on every closed curve with kappa > 0, mean(tau n.e) = 0 for constant e and
   mean(tau n.gamma) = 0. **ACCEPTED.** They follow from b' = -tau n and (b.gamma)' = -tau n.gamma, since b.T = 0. I
   add the meaning: on a planar curve the linearised torsion of a height perturbation z is L z = (z''/kappa)' +
   kappa z'. Its adjoint is L* f = -[(f'/kappa)' + kappa f]', whose kernel is span{n.e1, n.e2, n.gamma}. So (3) are
   exactly the cokernel conditions; closure gives no further linear constraint on a first-order torsion profile.

2. **Planar moment criterion** (l. 11-90). Hypotheses: Gamma_0 closed, planar, kappa > 0. C0 = M(1/y),
   C1 = M((y^2)'/y), C2 = M(A_*/y) are independent, with M(f) = (mean(f n), mean(f n.gamma)) in P + R, y = kappa^-2,
   E = (kappa'/kappa)^2 + kappa^2/4 and A_* = 2(yE')'. Conclusion: if Gamma_0 is an H^4 limit (arclength, length
   normalised) of closed axes with W|_Gamma != 0, levels 2 and 3 and h_F <= 0, then 3 c0 <= mean(y^2). Hence a strict
   reverse inequality gives an H^4 neighbourhood with h_F > 0. **ACCEPTED.**
   - I read the proof line by line and re-derived every algebraic step by hand:
     - (5) from X60's (9) with q = w y. The regularised U, V, and the coefficients a = h_FF + omega_F P0^2 +
       2b P0 omega_G, c = w(omega_F + P0 omega_G), d = w^2 omega_G.
     - The mean identity (b - P0^2)/w = w mean(v^2 + y^2) - 2 mean(y tau).
     - The transport equation for cv: v' = [U/2 + w y^2/2 - 3P0 v - (3/2) w v^2]_0.
     - The absorption giving (6) (Poincare inequality in H^-1; P0, w, |v|_inf -> 0).
     - The limit (7).
     - r = 0 is impossible under independence, and alpha = 3 r c0 by uniqueness of the decomposition.
     - mean(y tau)/w -> (3 mean(y^2) - 3 c0)/4, since mean A_* = mean (y^2)' = 0.
     - (|b| + mean p^2)/w^2 -> (mean(y^2) - 3 c0)/2.
   - Two steps are stronger than in X60, and both are correct:
     - v -> 0 uniformly, not only bounded, since the variation of p is O(|w| |tau|_inf) and tau -> 0;
     - the pairing of the H^-1 limit of c tau/N with n.e and n.gamma, which converge in H^2.
   - The proof rests on X60's identities (9), (10) and on the convergence A -> A_* in H^-1 at w, b -> 0 (bb2e13e1,
     ACCEPTED; X60 REVIEW verdicts 2-4). Here p -> 0 in H^2 and M converges in H^1, as there.
   - Scope:
     - real data;
     - the reference planar, closed, kappa > 0. Analyticity is not used; as far as I can see H^4 suffices (A_* is in
       H^-1 and is paired with n/y in H^2);
     - any |W| on the approximating axes, since (4) itself forces w -> 0 at a planar reference;
     - only levels 2 and 3. Embeddedness is not used.
   - Consequence noted for the record: under independence every nonpositive sequence would need r != 0, i.e.
     c ~ N/w. A bounded sextupole is then impossible, consistent with X60's theorem (ec46046f).

3. **The example curve passes** (l. 92-121). The curve with rho = 1 + cos 2t/4 + cos 3t/8 (normal angle) and support
   function 1 - cos 2t/12 - cos 3t/64. **exact | ACCEPTED.**
   - The lane's script reruns in 0.5 s. I checked its integration-by-parts formula
     <Z A_*/rho> = 2<E d_t(rho d_t(Z/rho^2))> and its polynomial enclosure: rho I = 1 - (1 - rho)^32 with
     |1 - rho| <= 3/8, error <= m (3/8)^32 (8/5)^m sum|coeffs|.
   - My independent computation from the space curve agrees to 25 digits: c0 = 0.989656, mean(y^2) = 11517/8192, so
     3c0 - mean(y^2) = 1.563.
   - Strict convexity, closure and length 2 pi are immediate (rho has no first harmonic, rho >= 5/8).

4. **The neighbourhood contains axes that level 2 allows to be elliptic** (l. 122). **ACCEPTED** for the variation
   statement:
   - C = rho + 2 rho_tt at t = 0, pi is -23/8 and 11/8. With f' = C - mean C, the derivative of the integral of
     y tau is the integral of (C - mean C)^2 > 0.
   - "Admit elliptic level-2 data" rests on X60 brief known result 3 (graded outline there).
   - My addition: C is even in arclength from t = 0, so f is odd. The perturbed curves (x, y, eps f) are invariant
     under the rotation by pi about the in-plane symmetry line. They are **stellarator-symmetric nonplanar axes** with
     mean(y tau) != 0 (X60 REVIEW noted that stellarator symmetry does not force mean(y tau) = 0).

5. **Strict area excess on shrinking elliptic flux tori, and the constant-speed class** (l. 124-143). **ACCEPTED**;
   no new content.
   - The proof is correct:
     - X = +-m^-1 d_theta;
     - the densities m sqrt(P) and m sqrt(mean_s P), with P = F|u|^2 - 1 = |grad psi|^2 = r^2 e^T L_s(q) e;
     - Jensen, and the equality case L_s(0) constant.
   - The limit ratio is a functional of L_s(0), which is a fixed linear image of the Gram matrix of (k, Dk), i.e. of
     the level-2 curve of metrics z(s) (and of h_F, W_0 through the Morse normalisation). It is > 1 iff z is
     nonconstant.
   - "Elliptic => z nonconstant" is level 2: with z constant, kappa, p and q are constant, the Riccati equation makes
     tau constant, closure makes tau = 0, and b = p^2 + q^2 > 0. That is X60 brief known result 2.
   - Hence the area inequality uses **no QS beyond level 2**.
   - The class "u runs at constant Euclidean speed on each orbit" forces P orbitwise constant, hence (at second order)
     L_s(0) constant, hence z constant, i.e. sym grad u = 0 on Gamma. That class is already trivial. **It is not a
     natural class and not a new case of (N).**

6. **The Killing case under hypotheses 1-3** (l. 153). With alpha = u^flat/|u|^2 closed (hypothesis 3), the
   horizontal form d chi - alpha descends to X^flat on the quotient, d psi = +-l *_Q X^flat, and
   d(l^-1 *_Q d psi) = 0 is a divergence-form elliptic equation. **ACCEPTED** (a clean form of the classical argument).

7. **Insufficiency theorem** (l. 145-197). For every real-analytic elliptic level-2 datum (h_F = b < 0, W_0 != 0) on
   a closed embedded Euclidean curve there are:
   - a positive-definite analytic metric on a tube about a circle;
   - a harmonic s, B = grad s, u = d_s with the full strong-QS structure and H = b(F - 1), W = w0;
   - Ric(B,B) = 0 throughout.

   The core carries the same curvature, torsion, normal connection and M as the datum, and the metric and
   Levi-Civita connection agree with the Euclidean ones along the core (Fermi coordinates). u is not Killing, and no
   Killing field preserves B. **ACCEPTED.**
   - Evidence: `check_bochner_model.py`, exact.
     - Part 1, for arbitrary functions A, C: det g = 1/w0^2; g(B, .) = ds; the inverse metric as stated;
       div B = 0; [u, B] = 0; G = y; H = bx; W = w0; Delta F = A_x + C_y + bx/F - y^2/F^2.
     - Part 2: the first derivatives of A enter 2|Hess s|^2 only through B(A) = F A_s + y A_x + bx A_y. The A_x
       coefficient of the equation is 1 on the core, so the equation is noncharacteristic for x = 0.
     - Part 3: the Bochner identity Delta F = 2|Hess s|^2 + 2 Ric(B,B) at three rational points (a control on my
       metric and curvature code).
     - Part 4, for three different normal extensions of A: on the core, grad_T T = grad F/2. Curvature^2 = A0/4.
       The Frenet torsion in g equals (p' - b + p^2 + q^2)/(2q) with p = C0/A0 and q = w0/A0. The normal Hessian of s
       equals the Euclidean M = [[p - kappa'/kappa, q - tau], [q - tau, -(p - kappa'/kappa)]]. So the lane's
       intertwining argument (unique splitting into a metric connection and a self-adjoint part) is confirmed, and the
       matching does not depend on how A is continued off the core.
   - The rest is standard:
     - the analytic implicit function theorem;
     - Cauchy-Kovalevskaya with gluing by uniqueness and periodicity;
     - Fermi coordinates, in which the metric 1-jet along a curve is fixed by kappa and tau.
   - The non-Killing argument is correct: a Killing K preserving B preserves F and G, so K = f u, and L_K d chi = df
     = 0.
   - Scope of the meta-statement:
     - it blocks arguments whose inputs are only hypotheses 1-3: the Riemannian strong-QS equations, Ric(B,B) = 0,
       the axis 1-jet and the rigid-motion conclusion for an isometric symmetry;
     - hypothesis 3 is vacuous on the model; it is there so that the class contains the Killing proof;
     - the model does not satisfy Euclidean level 3 (its metric 2-jet on the core is free), so the theorem does not
       touch the moment test or any argument using levels >= 3.
   - My addition (by inspection; not in the lane):
     - Take A0 and C0 constant. The Cauchy-Kovalevskaya solution is then s-independent, and u = d_s is Killing.
     - This gives a positive-definite analytic tube with a Killing u, a closed axis, h_F = b < 0 and Ric(B,B) = 0.
       It is a Riemannian analogue of M126's Theorem 2 (1120cdc4).
     - So the definiteness of the metric is not sufficient even for Killing u. The Killing proof uses positivity
       (ellipticity) and flatness (closed u^flat/|u|^2, i.e. a rotation) together.

8. **"The model must be curved near the core over the excluded axes"** (l. 195). If it were flat, the developing map
   would be a Euclidean QS germ on an axis excluded by verdict 2. **Accepted in outline**: the holonomy around the core
   is the Euclidean one, which is trivial. Incidental.

9. **Pointwise inequality (10)** (l. 199-208): Delta log F + G^2/(4F^3) = (2/F)|M°|^2 >= 0 for real vacuum fields.
   **ACCEPTED** (re-derived from |Hess|^2 = 3t^2/2 + 2|v|^2 + |M°|^2 and |grad F|^2 = 4F(t^2 + |v|^2)).
   - The complex claim is confirmed by `check_complex_axis.py`: F = 1, G = 0, transverse Hessian [[0, -i], [-i, 0]],
     bilinear |M°|^2 = -2, |grad F|^2 = 4, Delta F = 0, left side -4.
   - On the axis (G = 0, F = 1) (10) reads Delta F - |grad F|^2 = 2|M|^2 >= 0, i.e. |M|^2 = -2 det M >= 0. M126 already
     located the failure of the complex example there ("Q conj(Q) = -R0^4/4 < 0", Theorem 2, consequence 3). Not new.

10. **Scope statements** (l. 210-214). Correct, but understated (Errors 3).

## Errors and overstatements

No mathematical error found.

1. **l. 3.** "There are noncircular planar reference curves ...": proved for one curve, hence (unquantified) for a
   planar neighbourhood of it. The headline should state the criterion (independence plus 3c0 > mean(y^2)) and its
   exclusions. Numerically the criterion holds on most moderately deformed asymmetric planar curves (verdict 3,
   `scan_planar.py`), but that is numerical.
2. **l. 132.** "In particular (N) holds for germs in which u runs at constant Euclidean speed on each of its orbits."
   Correct, but this class lies inside {sym grad u = 0 on Gamma} = {z constant}, where h_F > 0 follows from the level-2
   Riccati equation in one line (verdict 5). It is not a new case of (N), and the area inequality uses no QS input
   beyond level 2.
3. **l. 212.** "a centrally symmetric planar reference has its first two moment rows zero". The rank loss is wider:
   - **Every rotational symmetry of order m >= 2** kills both vector rows of all four columns (an invariant vector of
     a nontrivial planar rotation is zero). This covers ellipses and every planar shape with N_fp-fold field-period
     symmetry.
   - **Every curve of constant width** (rho - 1 with odd harmonics only) has C1 = M((y^2)'/y) = 0 identically: rho^2
     has no first harmonic and mean(H (rho^2)_t) = 0 term by term.

   Both are confirmed in `scan_planar.py`, sections 1 and 4.
4. **l. 201.** "a strengthening of the scalar subharmonicity test which distinguishes the attached complex solution":
   on the axis (10) is |M|^2 >= 0, the reality condition M126 already identified. Off the axis it is a correct
   pointwise identity for any real vacuum field, with no QS content.
5. **l. 153.** "These hypotheses ... imply the usual sign in the Killing case": only through hypothesis 3. Without it,
   s-independent data give Killing models with h_F < 0 (verdict 7, my addition). Stated correctly, but the reader
   should know that the class contains the Killing proof by fiat.
6. **l. 7 ("Reality bounds that mean from one side").** The answer to the brief's question for the main theorem is
   that positivity enters only through the squares in the mean of the level-2 Riccati equation (LM). This is the
   input X60's (12) already used. The lane does not say plainly that it found no new positivity mechanism.

## Relation to the graph

The round-13 merge (uncommitted in the working tree) has (N) as 2f15dd88 (partial), (N_sigma) as 7f470209 (partial),
X60's spherical sign theorem 545314ce, the planar bounded-sextupole fact ec46046f (accepted in outline), the
tau = (Phi(kappa))' class 9379e94a, which excludes the geodesic members, planar curves included, and the open level-4
step 15799ba1. Through that lens:

- **Verdicts 2-4 are new.** They are the first bound-free (N) neighbourhoods of any planar curve. They use level 3
  only and do not depend on 15799ba1. If 15799ba1 were proved, X59's "geodesic solutions are circles" (dd891620)
  would give all noncircular planar references, the symmetric ones included, and would contain verdicts 2-3.
  Verdict 4 adds stellarator-symmetric nonplanar axes to (N_sigma)'s bound-free region.
- **Verdict 7 is new** and belongs next to 1120cdc4: it is the positive-definite, curved counterpart of the signature
  example.
- **Verdicts 5 and 9 are not new** in content. Notes only.
- **Nothing contradicts a fact.**

Proposed entries (for the next round's merge):

1. **New fact: (N) near noncircular planar axes passing the closure-moment test, bound-free (X65).**
   - kind = "side result", group = "(N)", tags = ["N", "vacuum", "near-axis"], part_of 2f15dd88.
   - Statement: Let Gamma_0 be a closed planar curve of positive curvature, with Frenet normal n, y = kappa^-2,
     E = (kappa'/kappa)^2 + kappa^2/4, A_* = 2(yE')' (primes in arclength) and
     M(f) = (mean(f n), mean(f n.gamma)) in P + R. Suppose C0 = M(1/y), C1 = M((y^2)'/y) and C2 = M(A_*/y) are
     linearly independent, and the coefficient c0 in M(y) = c0 C0 + c1 C1 + c2 C2 satisfies 3 c0 > mean(y^2). Then
     there is an H^4 neighbourhood U of Gamma_0 (arclength parametrisations, length normalised) such that every
     solution of levels 2 and 3 along a closed axis in U with W|_Gamma != 0 has h_F > 0; in particular no pair as in
     [[2f15dd88]] has its axis in U. Nothing is assumed about the field, the multipoles or the constants. The
     hypotheses hold for the curve whose radius of curvature in the normal angle t is 1 + cos(2t)/4 + cos(3t)/8; its
     U contains stellarator-symmetric nonplanar axes with nonzero integral of tau/kappa^2.
   - Evidence: level exact, grade ACCEPTED.
     - verdict: "Planar moment criterion ... ACCEPTED (X65 REVIEW, verdict 2); The example curve passes ... exact |
       ACCEPTED (verdict 3); The neighbourhood contains axes that level 2 allows to be elliptic ... ACCEPTED for the
       variation statement (verdict 4)"
     - verdict_refs ["swarm/X65/REVIEW.md#2-4"]
     - depends_on ["bb2e13e1|Level-3 loop identity and its W -> 0 limit criterion (X60)"]
     - files ["swarm/X65/lane/result.md (l. 11-122)", "swarm/X65/lane/check_moments.py",
       "swarm/X65/review/check_moments_indep.py"]
     - note: "Level exact: the proof rests on the exact identities (9), (10) of bb2e13e1. The closure identities
       mean(tau n.e) = mean(tau n.gamma) = 0 control the coefficient that forced X60's sextupole bound."
   - Body:
     - Rank is lost (hypotheses fail) for every planar curve with a rotational symmetry of order >= 2 (ellipses,
       field-period shapes) and every curve of constant width (X65 REVIEW, Errors 3).
     - Numerically the test holds for most moderately deformed asymmetric curves and fails for strongly elongated
       ones (X65 REVIEW, verdict 3; `swarm/X65/review/scan_planar.py`; numerical).
     - U degenerates as Gamma_0 approaches a circle.
     - Positivity enters only through the mean of the level-2 Riccati equation, as in X60.
   - The orchestrator may prefer to merge the review files `review/check_moments_indep.py` and `review/scan_planar.py`
     into git for the evidence; they are small.

2. **New fact: scalar Bochner is not enough (X65).**
   - kind = "side result", group = "(N)", tags = ["N", "vacuum", "constr"]. No part_of; it sits next to 1120cdc4.
   - Statement: For every closed embedded curve Gamma in R^3 and every real-analytic level-2 datum on it with h_F < 0
     and W|_Gamma != 0, there are a real-analytic positive-definite metric g on a tube about a circle, a g-harmonic
     s and u = d_s with div u = 0, [u, grad s] = 0, g(u, grad s) = 1, H = h(F, G) and W = w(F, G) != 0, such that:
     - h_F < 0;
     - Ric_g(grad s, grad s) = 0 throughout, hence Delta F = 2|Hess s|^2;
     - along the core, the metric, its Levi-Civita connection, the curvature, the torsion and the normal Hessian M
       agree with those of Gamma (Fermi identification);
     - u is not Killing, and no Killing field preserves grad s.

     So no argument whose only inputs are the Riemannian strong-QS equations, the scalar Bochner identity, the axis
     1-jet and the rigid-motion conclusion for isometric symmetries proves [[2f15dd88]]. With s-independent data
     the same construction has a Killing u and h_F < 0: definiteness without flatness does not suffice even for
     Killing u (the Killing proof uses that u^flat/|u|^2 is closed).
   - Evidence: level proved, grade ACCEPTED.
     - verdict: "Insufficiency theorem ... ACCEPTED (X65 REVIEW, verdict 7)"
     - verdict_refs ["swarm/X65/REVIEW.md#7"]
     - files ["swarm/X65/lane/result.md (l. 145-197)", "swarm/X65/review/check_bochner_model.py"]
     - note: "The Killing variant (s-independent data) is the referee's addition, by inspection. The model does not
       satisfy Euclidean level 3; it does not block arguments using levels >= 3."
   - Body: Positive-definite, curved counterpart of [[1120cdc4]]. It rules out maximum principles for |B|^2 on the
     quotient and averaging of the metric over the circle action as complete proofs.

3. **2f15dd88 (N): updates.**
   - Parts: add fact 1.
   - Missing: replace "(near noncircular planar curves only with a sextupole bound, in outline)" by "(near
     noncircular planar curves bound-free only where the closure-moment test holds (fact 1); rotationally symmetric
     planar curves, ellipses and field-period shapes included, and curves of constant width only with a sextupole
     bound, in outline)".
   - Notes:
     - "A proof must use levels >= 3 and the definiteness of the metric" becomes "... the definiteness of the metric
       and Euclidean flatness beyond the scalar Bochner identity (fact 2)".
     - Add to the level-2 sign criteria: "Averaging the metric over the circle action gives a strict area excess on
       shrinking elliptic flux tori, but its limit depends only on the level-2 curve of metrics; it decides nothing
       beyond level 2 (X65 REVIEW, verdict 5)".

4. **7f470209 (N_sigma): note.** "The example curve of fact 1 is stellarator-symmetric (a mirror line in its plane);
   its neighbourhood contains stellarator-symmetric nonplanar axes on which level 2 allows ellipticity (X65 REVIEW,
   verdict 4). Planar references with N_fp-fold field-period symmetry lose rank in fact 1's test."

5. **ec46046f: note (body).** Replace "Without the sextupole bound (planar curves lie on the rank-loss locus): X60
   REVIEW open question 2" by "Without the sextupole bound: fact 1 for planar curves passing the closure-moment test;
   open for rotationally symmetric and constant-width planar curves (X60 REVIEW open question 2; X65 REVIEW, Open
   questions 1)".

6. **15799ba1: note.** "For planar references, level 3 with the closure identities already gives bound-free
   neighbourhoods off the rank-loss set (fact 1); the level-4 step remains needed for rotationally symmetric and
   constant-width planar curves."

7. **1120cdc4: note.** "Positive-definite curved counterpart, Killing variant included: fact 2."

Not to enter as facts: verdict 5 (area excess), verdict 9 ((10)), verdict 8 (incidental).

## Open questions

1. **Rank-loss planar references.** Is there a bound-free (N) neighbourhood of an ellipse, of an N-fold symmetric
   planar curve, or of a curve of constant width?
   - Here two of the three closure rows vanish (or C1 does), and level 3 leaves the limiting torsion profile
     underdetermined.
   - Candidates: the level-4 scalars (15799ba1), or second-order closure information.
   - These are the physically relevant planar shapes.
2. **Is the test sharp at level 3?** For full-rank planar curves that fail it (e.g. rho = 1 - 0.6 cos 2t -
   0.05 cos 3t: c0 = 1.017, mean(y^2) = 3.06), are there closed level-2-3 axes with h_F <= 0 converging to them? The
   proof's limit (|b| + mean p^2)/w^2 -> (mean(y^2) - 3c0)/2 suggests a construction. If so, level 4 must decide there.
3. **Closure moments at nonplanar rank-loss references.** Do the closure identities restore a criterion at the
   geodesic members excluded from 9379e94a (tau = +-((1/2) arcsec(r kappa^2))')? Do they sharpen X60's criterion at
   general references?
4. **How much curvature must a proof use?** In the model family (9) the free data are two functions (A, C). Fact 2
   imposes one curvature equation, Ric(B,B) = 0. Can a second one (Ric(B,u) = 0 or Ric(u,u) = 0, using C) still be
   solved with h_F < 0? If yes, every proof must use the overdetermined part of the flatness system, which is what
   levels >= 3 encode.

## What it answers

- **The brief's three items.**
  1. An inequality using positivity and QS beyond level 2: **partially.**
     - The moment test uses level 3 and closure and proves (N) on a new class: bound-free planar neighbourhoods, off
       the rank-loss set.
     - Its positivity is the old (LM) positivity. No new place where positivity enters was found.
  2. A precise negative: **yes, for a narrow class** (the Riemannian strong-QS equations, scalar Bochner, the axis
     1-jet, rigid motions). It is useful: it disposes of the brief's own suggestions (Delta F >= 0 with u(F) = 0, the
     averaged metric) as complete proofs.
  3. What the complex counterexample violates: (10) on the axis is |M|^2 >= 0, already known.
     - My addition (verdict 7) answers the question more sharply. The real-and-definite input alone is not enough
       even for Killing u. The Killing proof uses definiteness (the ellipticity of the quotient equation) and
       flatness (its divergence form, closed u^flat/|u|^2) together.
     - The complex example fails the first, the curved Killing model the second.
- **Premise.**
  - The brief asked what the project needs: the core obstruction to (N) after M126 and X60.
  - The setting is X60's, through `statements/N_closed_axis.md`, whose dictionary was checked by X60's referee. I
    rechecked the conventions the lane uses (w = W_0/4 = omega_0, q = w y, the Riccati (4)) against X60 (8)-(9).
  - The brief's list of known results is accurate. It omits 9379e94a and ec46046f, which does not matter here.
- **For the equilibrium problem.** No exactly QS vacuum field with a closed elliptic axis has its axis H^4-close to
  the example curve, or to any planar curve passing the test, at any field strength. Stellarator-symmetric fields
  are included. The open cases, as before:
  - |W| not small (X60 open question 4);
  - the circle without a tube bound (9ff16166);
  - the rank-loss planar shapes (now explicitly the field-period-symmetric ones and constant width);
  - the generic axis.

## Tools and techniques

- **Closure identities as the cokernel of linearised torsion.** mean(tau n.e) = mean(tau n.gamma) = 0 hold exactly
  on every closed curve. At a planar curve they span the cokernel of z -> (z''/kappa)' + kappa z' (verdict 1). They
  turn a diverging coefficient times a vanishing basis function (c times tau) into three linear constraints on its
  limit. Reusable at level 4 and at other degenerate references.
- **The curved model (9) as a filter.** Any proposed proof of (N) must fail on this model, Killing variant included,
  unless it uses curvature beyond Ric(B,B), or Euclidean level >= 3. That is a quick test for future briefs and
  lanes. A proof that would also work on the model is wrong.
- **The quotient form of the Killing proof**, d(l^-1 *_Q d psi) = 0, separates its two inputs: ellipticity is
  positivity, divergence form is flatness.

## Important

- **No accepted fact is shown wrong.** 2f15dd88's "Missing" (planar only with a sextupole bound) should be updated as
  in entry 3.
- **The planar bound-free result excludes exactly the field-period-symmetric planar shapes** (rotational symmetry
  kills the closure rows) and the constant-width ones. Anyone citing fact 1 for stellarator design should know this.
- **The scalar-Bochner, quotient-maximum-principle and orbit-averaging lines are closed as complete proofs** by
  fact 2. Briefs should stop suggesting them.

## Next steps

1. **No lane on extending the moment test.** More certified curves, or a perturbative proof near the circle (where
   c0 -> 1 and mean(y^2) -> 1), would only add neighbourhood patches near Sigma that degenerate at the circle. The
   remaining planar cases (open question 1) are the level-4 question already queued as 15799ba1. If that lane runs,
   give it the closure identities.
2. **No lane on the area excess or (10).** Both are level-2 or known content.
3. **Optional, short (<= 2 h), only if the project wants the negative made complete: open question 4.**
   - The task: impose a second curvature equation on the model with C as the second unknown, and decide by
     Cauchy-Kovalevskaya (or by its characteristic determinant) whether elliptic data survive.
   - A positive answer would say precisely that a proof of (N) must use the compatibility (overdetermined part) of
     flatness, i.e. Euclidean levels >= 3. It would still be a negative result. I rank it below any lane that works
     at |W| not small.
4. **The real frontier is untouched.** Every bound-free result so far (X59, X60, X62, X65) lives in the corner where
   (LM) forces W -> 0 near Sigma. A lane on (N) for |W| bounded below (X60 open question 4) would need a genuinely new
   idea. X65 does not supply one. Its negative says the idea must use more of Euclidean flatness than the scalar
   Bochner identity.
5. **Graph merge:** entries 1-7 above.
