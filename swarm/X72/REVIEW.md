Last updated 2026-12-02 by the referee of X72 (Claude Opus 5.5)

# X72 review: functional-analytic tools for the vacuum and pressure questions

Refereed: `lane/BRIEF.md` (the user's one-line question, start 12:47, limit 4 h), `lane/RULES.md`,
`lane/PROBLEM_STATEMENT.md` (identical to the repository's), `lane/INBOX.md` (one message: refs and web search),
`lane/NOTES.md` (status line and two sentences), `lane/result.md` (736 lines, 13 sections) and
`lane/check_identities.py`. The sha256 sums of all files match `lane/SHA256SUMS.txt`. There is no statement or
dictionary: the lane received `PROBLEM_STATEMENT.md` and `refs/` only, and knew nothing of the graph. The lane's
words translate as follows: "weak generator" is the graph's (W) symmetry field (B x u = grad s, div u = 0,
u.grad|B| = 0); "finite two-term condition" is the two-term form with C = B.u a flux function; "QS" in Sections 9-13
means a Boozer helical generator or a weak generator u != 0; H = |B|^2 throughout (not the H = Q + |B|^2/2 of the
Landreman and Issan papers).

Every computation ran through `swarm/sw run X72` on cores 8-11, at most 3 GB. My scripts and logs are in `review/`:
- `lane_check_identities_copy.py`: the lane's script on a copy. Output "Eleven polynomial identities verified over
  the rationals.", 0.2 s. It runs Singular directly, not through `qslib.singular.run`, but fails closed (it demands
  exactly eleven lines "0" and an empty stderr).
- `sec12_formulas.py`, `sec12_formulas.log` (2.5 s): my own derivation, from the full nonlinear H, LH, L2H of
  B = grad(phi + eps u) in cylindrical coordinates, of every formula behind Sections 9-13: the first variations
  K = -2R^-3 u_R + 2R^-4 u_phiphi and L0 K; the interior limit three-form -2R^-5 (K_phi K_phiz - K_z K_phiphi); the
  phi-integral identity giving -T_z; the boundary two-form -2R^-3 R_s K_phi; the separated modes R^(-n^2) a(z) and
  R^2 a'' + (n^4 - n^2) a = 0; the four rigid modes; identity (22) (as rhs - 2(n^4-n^2)u_n = (D + n^2 - 2) L_n u_n);
  the n = 1 relations v_R = g_1, v_zz = -d_R g_1 + g_1/R; Section 11's helical modes (the interior limit form
  vanishes identically); Section 13's mean-azimuthal relation. All pass.
- `sec5_sec10_orders.py`, `sec5_sec10_orders.log` (2.5 s): the Section 5 witness from the full nonlinear field,
  order by order (orders eps^0, eps^1 vanish, eps^2 is -32 z R^-11) and its full value at (2, 0, 1) for eps = 1/100
  and -1/1000 (ratio to the leading term 0.978 and 0.99978); and Section 10's order count in case B with l = 1, k = 2
  and generic axisymmetric lower coefficients: the t^3 coefficient of the three-form is exactly
  dH0 ^ dK_l ^ d(L0(K_k - mean K_k)). All pass.
- `sec6/`, `sec8/`: sub-agents I started checked Sections 6 and 8 against the papers' own formulas, briefed with the
  claims and the paper locations, told to derive from the papers. I reran every one of their scripts (logs `*.log`
  beside them, 1-28 s each, all pass). Commands under verdicts 15 and 16.
- Citation: Plunk and Helander, J. Plasma Phys. 84 (2018) 905840205 (arXiv:1801.02990), Appendix F
  ("Non-existence of global QAS magnetic fields"), eqs. (82)-(84): at first order, global quasi-axisymmetry of a
  vacuum perturbation of the toroidal field allows only shifts and tilts. X72 cites it correctly. The same paper finds
  QA on a single surface solvable at every order; that does not conflict with Section 12, which needs QS on a collar.

## Summary

- **The headline vacuum theorem holds (Section 12).** Around every solid torus of revolution Omega_0 there is a
  C^80-neighbourhood of embeddings in which the only vacuum fields satisfying the two QS identities (15) are the
  azimuthal fields c grad(phi) about a line, on rotationally symmetric domains. QS on an inner collar of one regular
  flux torus suffices. **accepted in outline.**
  - I read the proof line by line and re-derived every identity it uses from the full nonlinear expressions.
  - The mechanism is new to the project: a superlinear bound A <= C delta^(6/5) of the L^2 deviation by its C^8 norm,
    closed by Sobolev interpolation delta <= C A^(5/6) M^(1/6). This beats the loss of compactness that M126 named as
    the obstacle to a neighbourhood version (M126 `lane/result.md` Theorem 8, Remark 1).
  - Missing for ACCEPTED: written uniform constants (Dirichlet, Neumann and div-curl estimates, extension and
    interpolation on the family Omega_*), and the H^63 convergence of the Neumann field under C^80 convergence of the
    embedding. These are standard facts, asserted but not written.
- **In vacuum it covers every symmetric reference.** A vacuum field tangent to the boundary of
  a solid torus with a continuous Euclidean symmetry is c grad(phi) on a torus of revolution (Neumann uniqueness), so
  Section 12 covers every symmetric vacuum reference. The neighbourhood depends on the reference and is not uniform
  as the cross-section thins.
- **Pressure is covered only near the toroidal vacuum.**
  - Section 10: a jointly real-analytic branch of QS equilibria starting at c grad(phi) is axisymmetric for small t,
    and a smooth branch is axisymmetric to all orders. **accepted in outline.**
  - Section 13: a single QS equilibrium close in high norms to (c grad(phi), Omega_0) has its deviation dominated by
    the axisymmetric poloidal part, estimate (23). **accepted in outline.**
  - Neither touches references with a poloidal field (tokamaks), which is where the pressure question lives. The
    lane says so.
- **Two short axis theorems are complete (Section 8). ACCEPTED.**
  - Under the finite two-term condition with any flux function C (no regularity of u or C at the axis, C may vanish),
    |B| is constant along a regular closed axis. This strengthens [7a162f01].
  - An MHS equilibrium with J.B = 0 and nested regular pressure tori around a closed curve with B != 0 does not exist.
    This needs no QS at all. It closes the regular-axis part of the J.B = 0 gap noted in Q9 [06d4c149].
- **Published families.** Section 8's applications are exact and correct: |B| varies along the axis of Landreman's
  sheared family, its complex-phase generalization (Issan et al.) and both Sengupta geometries. Section 6's
  Fourier-power exclusions are exact and correct as well: Landreman's iota = 2 family, its vertically asymmetric
  extension and all three arbitrary-field-period families of Issan et al. fail even (W) on every open pressure shell.
  GLT's straight seed is (W) with a non-Killing generator and fails the finite two-term form unless its twist is
  uniform. These upgrade two CLAIM entries of [2e5d241d] to exact proofs.
- **About a third of the report re-derives known results.** The lane did not have the graph. Section 3 (Lopez) and
  Section 7 (harmonic conjugate) are C7's Weierstrass class (part of [2e5d241d]). The test (9) is L4's T
  [3d5d4760]. Section 9's analytic families are C7 (ii) and M126 Theorem 8'' [eb26a91d]. The proofs are independent
  and consistent with the known ones.
- **No accepted fact is contradicted.** No error found in a decisive claim. The overstatements are notational or of
  scope (below).

## Verdicts

Numbering follows `lane/result.md`. Decisive results first.

1. **Section 12, Theorem (vacuum, neighbourhood of every torus of revolution).** Let Omega_0 be the solid torus swept
   by a smooth closed disk D in {R > 0}. There is a C^80-neighbourhood U of the inclusion among embeddings of
   closed(Omega_0) such that for every F in U: if the vacuum field B tangent to the boundary of Omega = F(Omega_0)
   (normalized circulation 2 pi) satisfies dH ^ d(LH) ^ d(L^2 H) = 0 in Omega and d_bdy H ^ d_bdy(LH) = 0 on the
   boundary (H = |B|^2, L = B.grad), then B is the azimuthal field about a straight line and Omega is rotationally
   symmetric about it. The identities hold if B has a Boozer helical generator or a weak generator, nonzero and
   tangent, throughout Omega (or on an inner collar, by analyticity) with the boundary a regular leaf.
   **accepted in outline.**
   - Checked line by line: the fit (four rigid parameters, IFT); the axisymmetric/nonaxisymmetric split of the
     boundary graph and (18) (from tangency, B^phi f_phi = b_mer.(grad d - f_y grad y), C^9 bound on f); the harmonic
     comparison u = h - e (Delta h = O(delta^2) in H^5 from DF DF^T - I and Delta F); the expansions before (19) and
     the O(delta^3), O(delta^2) bounds of the two pulled-back forms; the chord integration with the 1-D coarea
     formula and Cauchy-Schwarz, giving (20); the angular Poincare step, the H^3 interpolation (21) (theta = 3/5,
     exponents 2/5 * 3/2 + 3/5 = 6/5); the mode inversion (22) for |n| >= 2; the n = 1 reduction to the four rigid
     modes and the O(delta^2) transfer of the fit from Omega to Omega_*; the mean mode via an axisymmetric test
     function (O(delta^3)); the closing step (H^10 into C^8 in 3-D, theta = 1/6 between L^2 and H^60). The formulas
     are re-derived in `review/sec12_formulas.py`.
   - The single-flux-torus corollary is right: the interior form is real-analytic (vacuum), so its vanishing on a
     collar propagates to the solid subtorus; the field there is a nonzero multiple of its Neumann field.
   - Missing for ACCEPTED: the uniform constants listed in the Summary, written out; in particular uniform
     Sobolev extension and interpolation on the family Omega_* and the analytic dependence of the Neumann field in
     H^63 (the lane proves it in H^7 in Section 5 and says "with H^64 in place of H^7").
   - Scope: the neighbourhood depends on Omega_0 (aspect ratio, curvature of the cross-section). The hypothesis is on
     the domain bounded by a flux torus, not on the field: a field C^k-close to c grad(phi) on a fixed solid torus
     whose flux tori are not close to a torus of revolution (for instance thin tubes round an axis) is not covered.
2. **Section 12, (22a): I + J^2 >= c E^(10/3) M^(-8/3)** for exact normalized vacuum fields in that neighbourhood
   (I, J the integrated squared interior and boundary forms, E the squared distance to the fitted azimuthal field,
   M the H^60 norm of the deviation); c E^(5/2) M^(-1) for a strictly convex reference cross-section.
   **accepted in outline** for the first (I rechecked the exponent algebra: the two alternatives give
   I >= c A^5/M and J^2 >= c A^(20/3) M^(-8/3), and A <= M makes the second the weaker); **CLAIM** for the convex
   improvement (the chord-length bound by |R_s| at the two extremal points was not checked).
3. **Section 10, analytic pressure branches.** (B, p) jointly real-analytic on a neighbourhood of {0} x
   closed(Omega_0), magnetostatic equilibria tangent to smooth solid tori Omega_t -> Omega_0, B(0) = c grad(phi), QS
   as in 1 throughout Omega_t with regular boundary leaf for a sequence t_j -> 0. Then, after a t-dependent rigid
   motion, B(t) and p(t) are axisymmetric for all small t. **accepted in outline.**
   - Checked: the order-k nonaxisymmetric force equation makes b_k - mean(b_k) curl- and divergence-free with zero
     period, hence a harmonic gradient; case A (no earlier poloidal field) reduces to Section 9's limit equations;
     case B: the earlier poloidal coefficient has a stream function constant on the boundary, so K_l has z-derivative
     somewhere, and the order-(l+k) identity is dH0 ^ dK_l ^ d(L0(K_k - mean)) = 0. I checked this order count
     symbolically with generic lower coefficients for l = 1, k = 2 (`review/sec5_sec10_orders.py`).
   - Smooth branches: all Taylor coefficients axisymmetric (the finite-order argument), defect O(|t|^N) for all N.
     accepted in outline.
   - Fixed axisymmetric domain: every smooth family of equilibria through c grad(phi) has axisymmetric Taylor
     coefficients, without QS. accepted in outline (short; uses Neumann uniqueness).
   - The finite-dimensional curve-selection version and (15a) for pressure: CLAIM (not checked in detail).
4. **Section 13, estimate (23).** For a smooth QS equilibrium close in high norms to (c grad(phi), Omega_0) with a
   regular pressure boundary, after fitting four rigid parameters and the amplitude,
   ||b - (mean b_R e_R + mean b_z e_z)||_2 <= C A M^(1/5). **accepted in outline.** Checked: the force equation gives
   P - mean P and j - mean j of order delta^2; the Neumann potential of the nonaxisymmetric part and the div-curl
   estimate; the comparison field in the expansions; the mean azimuthal part through I = R mean(b_phi), with
   (curl(b_phi e_phi) x B0)_mer = -R^-2 grad I (re-derived), the pressure boundary value and interpolation to
   delta^(9/5). Missing as in verdict 1.
5. **Section 8, axis theorem.** A smooth label s with nested compact regular tori collapsing to a closed curve Gamma
   with B != 0 on Gamma; vacuum, or MHS with p constant on the leaves; the finite two-term condition
   (B x grad s).grad H = C(s) LH on the punctured tube with any function C. Then H is constant along Gamma.
   Moreover C cannot vanish on a sequence of leaves shrinking to Gamma. **ACCEPTED** (proof read line by line).
   Identity (14) is coarea plus the divergence theorem; the B-invariance of dA/q and the finite-time average give
   |C(s)| V'(s) <= 2 K V(s)/eta; then |Z v| <= K1 v makes Gamma invariant under Z = grad H x B, so Z = 0 on Gamma,
   grad H || B there, and force balance (grad p = 0 on the core) gives zero curvature.
6. **Section 8, J.B = 0.** An MHS equilibrium with J.B = 0 identically, nested regular pressure tori collapsing to a
   closed curve with B != 0: impossible. **ACCEPTED.** J = (B x grad p)/H, div J = 0 and J.grad p = 0 give
   Z.grad p = 0, and the same flow argument applies. No QS hypothesis. (C2 `proof_axis_rigidity.md`, Appendix,
   claimed the QS version, unrefereed; X72's argument is different and stronger.)
7. **Section 8, the finiteness of int ds/|C(s)| when C has a fixed sign.** CLAIM (one line, plausible).
8. **Section 9.** (1) Finite-dimensional real-analytic families of embeddings through Omega_0: QS vacuum fields near
   the reference are azimuthal. (2) Normalized deviations of a QS sequence must have divergent H^5 norms.
   **accepted in outline**; both are superseded by verdict 1 (which excludes such sequences in C^80). The linear
   classification (only the four rigid modes survive the two limit identities, the mean mode by the axisymmetric
   test) is re-derived in `review/sec12_formulas.py`. (15a) in finite-dimensional families: accepted in outline
   (curve selection on a semianalytic graph).
9. **Section 11.** Near any circular torus there are exact Neumann vacuum domains with (I + J^2)/E^2 arbitrarily
   small and E > 0 (helical modes K_m(kR) cos(m phi + kz), k = m^2/R_*): the quadratic gap (15a) has no uniform
   constant. **accepted in outline.** Re-derived: the interior limit form vanishes identically for these modes; the
   Bessel bounds (17) and the boundary estimate B_m <= C m^2 k^(-3/2) were read, not re-derived.
10. **Section 1, inequality (1)**, sqrt(lambda_K(S)) <= ||grad_S log|grad s|||_inf on every regular leaf, for the
    finite two-term condition. **ACCEPTED** (short proof checked: c(u) = 1, b(u) = C, L_u b = L_u c = 0,
    (1/2) L_u h = (u log q) q^2 c (x) c / H, a unit-norm projector). The distance-tube consequences (noncircular core
    gives lambda_K > 0; all leaves distance tubes forces c grad(phi), via the force equation checked by the lane's
    script): **accepted in outline.**
11. **Section 2**, elimination of B on a prescribed foliation by two weighted harmonic forms, the scalar normal
    force (4), the degree-12 binary test. **accepted in outline** (standard Hodge theory).
12. **Section 4**, generic exclusion for prescribed spacing q on a fixed embedded torus; the residual gap (8a) and its
    explicit lower bound; the round-torus example q = 1 + eps cos(2 pi x/L + y). **accepted in outline.** I checked
    (8) by hand (the lane's script checks the stationary-phase algebra), the degree-4 argument at five stationary
    values, and the resultant density argument. Scope: prescribed flux geometry, not equilibria.
13. **Section 5.** The three-form (9) and its necessity: known, it is L4's T [3d5d4760]. The vacuum condition (10)
    W.grad(W.B) = 0 for the finite two-term form, the pressure local test, and the eta-exactness reconstruction:
    **accepted in outline** (logic checked). The generic-domain theorem (open dense set of C^m solid-torus domains,
    m >= 8, every knot type, whose Neumann field has (9) != 0 somewhere, so no QS on any open set): **accepted in
    outline**; the witness Phi = phi + eps R z cos(phi) re-derived from the full nonlinear field
    (`review/sec5_sec10_orders.py`). The reflection-equivariant integrable class and the period-function obstruction:
    **accepted in outline** (read; short).
14. **Section 3** (Lopez's Weierstrass family is weakly QS only if g = c0 + c1 zeta - conj(c0) zeta^2) and **Section
    7** (a single-valued harmonic conjugate as in (12) near the axis forces rotational symmetry): **CLAIM**, not
    re-derived. Both are C7's Weierstrass-class result (part of [2e5d241d], ACCEPTED there through C7 Lemma 3);
    (12) makes zeta = exp(r + i phi) a harmonic morphism, whose fibres are straight lines, which is that class. The
    lane's script checks the L_1 formula.
15. **Section 6, published closed-line pressure families** (sub-agent, `review/sec6/`, each run as
    `SW_CORES=8-11 SW_MEM_GB=2 swarm/sw run X72 swarm/X72/review/sec6/<script>.py`, exact sympy; logs `*.log` beside
    them; I reran all five, 1-28 s each, all pass).
    - Principle (11) (`claim1_principle.py`): **ACCEPTED.** [u, B] = 0 from the curl of B x u = grad p; with
      B = omega d/dzeta the components of u depend on the labels only, and D |hat H_j|^2 = 0. The angle must be
      magnetic time up to a per-line affine change (omega constant along each line; if omega depends on the labels,
      periodicity gives D(omega) = 0); the script has a counterexample when omega varies along a line. All families
      below have constant omega and period 2 pi.
    - Landreman's iota = 2 family and the asymmetric extension of Issan et al. (`claim2_stretched_solovev.py`;
      `refs/analytic_3d_equilibrium.tex` l. 118-151, 237-312; `refs/equilibria_without_stellarator_symmetry.tex`
      l. 114-191): **ACCEPTED (exact).** B = Omega X_zeta, psi = (u - u_a)^2 + v^2 with u_a = -Omega^2 eps/2, force
      balance rechecked; only B_z^2 feeds mode 4, hat H_4 = e^(2 i gamma)(u - iv)^2/Omega^2; on a pressure circle
      d|hat H_4|/dphi = eps r sin(phi). So neither is (W) on any open pressure shell when eps != 0.
    - The three arbitrary-field-period families of Issan et al. (`claim3_field_periods.py`, `claim3b_explicit.py`;
      `refs/equilibria_arbitrary_field_periods.tex` l. 179-251, 935-1082): **ACCEPTED (exact)**, all N, all three
      families, both branches. X72's B_x + i B_y, B_z, a, b > 0, N^2 C5^2/4 = ab, hat H_0 = E (the paper's H(rho,
      eta)), hat H_N, hat H_2N = 0 and |hat H_N|^2 all match the paper; the slope (a + b)^2 of the power in E varies
      with rho because a/b is proportional to rho^(2 m2), m2 != 0. The chart condition eta != 0 is the right one.
    - GLT's straight seed (`claim4_glt_seed.py`; `refs/grad_conjecture_counterexamples.tex` l. 601-664, 978-1072,
      1198-1281): **ACCEPTED (exact).** nu = L a b/2, H = r^2(1 - rho* cos 2t), the seed solves the paper's equations;
      u = (alpha' d_theta + d_zeta)/nu is the unique weak generator where H_theta != 0, divergence-free, with
      B.u = 2 r^2 alpha'/L: (W) with a non-Killing generator, not two-term unless alpha' is constant (consistent with
      C1's straight-axis exception in [fc1ac294]).
    - GLT's bent branch fails the two-term form for large N: **accepted in outline.** The C^2 estimate X72 uses is in
      the paper (l. 659-664, proved at l. 11364-11369), but it bounds tau and v~ in v = (a(tau) iota M + e_y (x) tau) y
      + v~; closeness of v to the seed needs one more line, a(tau) - 1 = O(|tau|^2). Weak QS of the bent branch is not
      decided (X72 says so).
16. **Section 8, published families** (sub-agent, `review/sec8/`, commands
    `SW_CORES=8-11 SW_MEM_GB=2 swarm/sw run X72 swarm/X72/review/sec8/landreman_axis.py` (31 checks, seconds) and
    `... swarm/X72/review/sec8/sengupta_axis.py` (82 checks, 12 s); exact sympy, then mpmath at 30-40 digits; I reran
    both, logs beside them).
    **ACCEPTED** (exact), with the scope note below.
    - Landreman sheared family and Issan et al.'s complex-phase family (`refs/analytic_3d_equilibrium.tex`
      l. 466-500, 586-693; `refs/equilibria_without_stellarator_symmetry.tex` l. 373-440): the axis is the ellipse
      psi = 0, regular (|B| > 0), with positive-definite transverse Hessian of psi; along it
      |B|^2 = cosh^2(eps sin(2 zeta)/2 + tau_1) / (2 (h0 + eps cos 2 zeta)), equal to cosh^2(tau_1)/(4 b_c^2) at
      zeta = 0 and cosh^2(tau_1)/(4 a_c^2) at pi/2, difference eps cosh^2(tau_1)/(4 S^2): nonconstant for every
      member with eps > 0. Cross-checked against the raw Cartesian formulas (64 axis points, 1e-31).
    - Sengupta et al. (`refs/vacuum_nested_surfaces.tex` l. 116-152, 250-334): on the axis |B|^2 = A^2/D; A is
      elliptic in zeta (periods 2K'/kappa and 4iK/kappa); paraboloidal D is a nonconstant entire function, so
      A^2 = cD would be entire and elliptic, hence constant; ellipsoidal D = (mu - nu0)(lambda0 - mu)/4 has a simple
      complex zero, impossible for a meromorphic square. Numerically |B|^2 varies along the axis on five members
      (e.g. 32.0 to 42.67 on the ellipsoidal reference member), and at an explicit simple zero of D, A^2 is finite and
      nonzero.
    - Scope: some paraboloidal members have constant rational iota (e.g. iota = 1/4 at cosh u0 = 4 sech(2 pi/5)),
      every line closed; there the exclusion holds for the displayed foliation only. X72 says "displayed
      foliations", so this is not an error, but its uniqueness remark (dense irrational surfaces) does not apply to
      those members. For ellipsoidal members density of irrational surfaces was not checked member by member.

## Errors and overstatements

- `lane/result.md` l. 450: "H takes the values cosh^2(tau_1)/(4 b_c^2) ...". In X72's notation H = |B|^2 (l. 17) and
  the values are right; in the cited papers H = Q + |B|^2/2, which vanishes on the axis. Should read |B|^2.
- l. 452: the uniqueness sentence ("Where irrational surfaces are dense ...") does not cover the paraboloidal members
  with constant rational iota; for those only the displayed foliation is excluded.
- l. 3-13, 132-139, 248, 380-387, 455-462: presented as new, Sections 3 and 7 (Weierstrass/harmonic-morphism class),
  the three-form test (9) and Section 9's analytic families reproduce C7's results, L4 Lemma 1 and M126 Theorem 8''.
  Not an error of the lane (it had no access to the project's record); the graph merge should not add them as new.
- l. 674 and 690: the improvement to c E^(5/2) M^(-1) for a convex cross-section is asserted with a one-paragraph
  sketch; CLAIM.
- l. 591: "No analyticity ..., Fourier cutoff, prior flux coordinates or a priori bound on a normalized perturbation is
  required." True, but the theorem does need C^80 closeness of the domain bounded by the QS flux torus; it says
  nothing about fields close to c grad(phi) whose flux tori are far from tori of revolution in C^80 (M126's
  formulation).
- l. 365: "The speed is H = ..."; H is the squared speed |B|^2.
- l. 377: "their straight-limit coefficients differ in absolute value by 4 r^2 |delta_*|/L" means |C_1 - C_2|; the
  difference of the absolute values is another number. Also l. 377: the paper's C^2 estimate bounds (tau, v~), and
  the step to C^2 closeness of the bent cell to the seed (a(tau) - 1 = O(|tau|^2)) is not written.
- l. 351: "all real" holds within the paper's admissible domain (radicand of C_2 nonnegative, its l. 993).

## Relation to the graph

Proposed facts (the graph merge copies them). All are new unless marked.

1. **New: vacuum QS rigidity near every torus of revolution (X72 Section 12).** Statement: let Omega_0 be a solid
   torus of revolution (a smooth closed meridional disk in {R > 0} rotated about the z-axis). There is a
   C^80-neighbourhood U of the inclusion among embeddings of closed(Omega_0) into R^3 such that: if Omega = F(Omega_0)
   with F in U carries a vacuum field B (curl B = 0, div B = 0, tangent to the boundary, nonzero) that is
   quasisymmetric on an inner collar of the boundary (a Boozer helical generator or a (W) generator, nonzero and
   tangent, with the boundary a regular leaf), then B = c grad(phi) about a straight line and Omega is a solid of
   revolution about it. Equivalently: a vacuum field harmonic on the solid torus bounded by a regular flux torus T,
   QS on an inner collar of T, with T C^80-close (in this reference-dependent sense) to a torus of revolution, is
   c grad(phi) on its connected vacuum region. No magnetic axis, no nested tori inside the collar, no analyticity in
   parameters. Since every symmetric vacuum field on a solid torus is c grad(phi) on a torus of revolution, this is a
   neighbourhood theorem around all symmetric vacuum solutions, with a neighbourhood that is not uniform in the
   reference (it may shrink as the cross-section thins or approaches the axis). Grade: accepted in outline (X72
   REVIEW verdict 1). Evidence: `swarm/X72/lane/result.md` l. 589-668; formulas re-derived in
   `swarm/X72/review/sec12_formulas.py`. Missing for ACCEPTED: the uniform analytic constants written out.
   Notes: relates to No analytic family of (N)-pairs starts at an axisymmetric field [eb26a91d] (its open note, M126
   open question 5: X72 gives a neighbourhood version in the domain / flux-torus topology for B_0 = c grad(phi); the
   field-topology version, where flux tori need not be close to tori of revolution, stays open) and to (N) near the
   circle for fields bounded on a fixed tube [bebcf961] (different hypotheses: X72 needs no axis and covers (W);
   M126 needs no flux torus near a torus of revolution). Quantitative form (22a): accepted in outline, convex
   improvement CLAIM.
2. **New: pressure branches out of the toroidal vacuum (X72 Section 10).** Statement as in verdict 3, including the
   smooth-branch and fixed-domain versions. Grade: accepted in outline. Evidence: `lane/result.md` l. 507-546;
   `review/sec5_sec10_orders.py`. Note: compare Near-symmetry rigidity: global modes, all Solov'ev c > 0 (X25)
   [fc7022a9] (formal families through Solov'ev seeds); the toroidal vacuum is a degenerate seed (LH = 0) not
   covered there.
3. **New: estimate (23) near the toroidal vacuum (X72 Section 13).** Statement as in verdict 4; corollary: a QS
   equilibrium in that neighbourhood whose fitted deviation has zero mean poloidal part is c grad(phi). Grade:
   accepted in outline.
4. **New, strengthens |B| is constant along a regular axis with C != 0 ... (L4) [7a162f01]: Section 8's axis
   theorem.** Statement as in verdict 5. Grade: ACCEPTED (X72 REVIEW verdict 5). [7a162f01] needs u in C^2 up to the
   axis and C != 0 there; X10 Theorem 3 covers c(0) = 0 with c in C^1 up to the axis; X72 needs only a function C on
   the punctured tube.
5. **New: J.B = 0 excludes a regular closed axis (X72 Section 8).** Statement as in verdict 6. Grade: ACCEPTED. Note
   for Q9. Cases outside every theorem [06d4c149], which says "Zero parallel current (J.B = 0) not pursued": the
   regular-axis case is now closed without a QS hypothesis; open: a null axis (B = 0 on the axis) and constant p.
6. **New evidence for No tested exact non-symmetric equilibrium is QS [796115d9]:** Landreman's sheared family, the
   complex-phase family of Issan et al. and both Sengupta geometries fail the two-term condition (exact, verdict 16),
   with the rational-iota scope note. Grade: ACCEPTED (exact). This upgrades the numerical evidence for these
   families from rounds 1-3.
7. **New evidence for No tested published exact non-symmetric equilibrium is even weakly QS (W) [2e5d241d]:** exact
   proofs (X72 Section 6, Fourier powers, verdict 15) for Landreman's iota = 2 family, the vertically asymmetric
   family of Issan et al. (the entry's "family 1") and the N-period families of Issan et al. (all N, all three
   families). These replace the entry's two CLAIM items (round-1 hand argument; the unrefereed Bmax - Bmin
   argument). Grade: ACCEPTED (exact). For GLT: the bent branch fails the two-term form for large N (accepted in
   outline, from the paper's C^2 estimate); the straight seed is (W) with a non-Killing generator, so a (W) exclusion
   of GLT must use the toroidal bending (as the entry's zero-field-axis argument does).
8. **New: generic vacuum domains are nowhere QS (X72 Section 5).** In C^m (m >= 8) or C^infinity, an open dense set of
   solid-torus embeddings, in every knot type, has Neumann field with T = det(grad F, grad G, grad H) != 0 somewhere
   (F = |B|^2, G = B.grad F, H = B.grad G), hence no local QS on any open set; also open dense relative to a
   reflection-equivariant class in which every field has nested tori and closed lines. Grade: accepted in outline.
   Uses Weak QS forces T = 0 ... (L4 Lemma 1) [3d5d4760].
9. **New tools (if the graph keeps tool facts):** inequality (1) (ACCEPTED); the leaf elimination of Section 2 and the
   prescribed-geometry genericity of Section 4 (accepted in outline); Section 11's no-uniform-gap example (accepted
   in outline).
10. **Known, do not add as new:** Section 3 and Section 7 (C7's Weierstrass class, in [2e5d241d]); the test (9)
    ([3d5d4760]); Section 9's analytic families (C7 (ii), M126 Theorem 8'' in [eb26a91d]). X72's proofs may be added
    as independent cross-checks (CLAIM for Sections 3 and 7, accepted in outline for Section 9).

## Open questions

1. **The field-topology neighbourhood (M126 open question 5).** Is there a C^k-neighbourhood of c grad(phi) on a fixed
   solid torus free of non-symmetric QS vacuum fields with nested tori, when the flux tori are not assumed close to
   tori of revolution? X72's theorem needs one flux torus C^80-close to a torus of revolution.
2. **Uniformity in the reference (X72's open item 2).** How does the neighbourhood of Section 12 depend on the aspect
   ratio of Omega_0? Is it uniform after rescaling the cross-section as the minor radius tends to 0? A uniform thin
   version plus a classification of the rescaled limit would bear on (N) near the circle without a tube bound
   [9ff16166] from the side of flux tori instead of axis jets.
3. **Pressure near tokamaks (X72's open item 1).** Does Section 12's mechanism extend to a neighbourhood of an
   axisymmetric equilibrium with poloidal field (Solov'ev, generic Grad-Shafranov data), in the flux-torus topology?
   The linearized operator on toroidal mode n has the divisor n + m iota(s); the resonant surfaces are the obstacle.
4. **Section 13's leading poloidal perturbation.** Near the toroidal vacuum, (23) leaves room only for a dominant
   axisymmetric poloidal deviation. Does any non-symmetric QS equilibrium exist there at all (that is, does the
   nonaxisymmetric remainder, of relative size M^(1/5), have to vanish)?
5. **The weak (W) side question.** GLT's straight seed with non-uniform twist alpha(zeta) is weakly QS with a
   non-Killing generator (verdict 15), consistent with C1's Salat-Kaiser observation. Does the bent GLT branch stay
   weakly QS for large N? (X72 leaves it open.)

## What it answers

- The brief was the user's open question, with no target statement. The lane answered it with a working portfolio:
  one nonlinear neighbourhood theorem in vacuum, two pressure statements near the toroidal vacuum, two axis theorems,
  exclusions of every published family it tested, and genericity results.
- Against the project's main questions: it does not touch (AX), (AX0) or (AX_p) (finite-stage, stellarator-symmetric,
  at a crossing); it was not shown them. It does not settle existence in either regime.
- Its strongest contribution is to the global picture: in vacuum, the symmetric solutions on solid tori are isolated
  from non-symmetric QS ones in the flux-torus topology, with no axis or analyticity hypotheses. With pressure, the
  analogous isolation is proved only at the degenerate toroidal-vacuum seed.
- Premise: the question was a good one and the lane used it well. Without the graph it spent about a third of the
  report re-proving known results (C7, L4, M126 Theorem 8''). An independent exploration lane of this kind would gain
  from a one-page list of known theorems and open facts attached to its question.

## Tools and techniques

- **Superlinear estimate closed by interpolation** (Section 12). The deviation's L^2 norm A is bounded by
  delta^(6/5), where delta is its C^8 norm; interpolation gives delta <= C A^(5/6) M^(1/6); smallness of the H^60
  norm M closes A = 0. It works because the error terms are quadratic while the linearized identities control the
  deviation with a loss of only a power (3/2 in (20)). It is the tool that turns M126's formal and analytic-family
  rigidity into neighbourhood rigidity, and should transfer to other references with a gap of this type (the
  hexapole fields of M126 Proposition 7.6, tokamak seeds).
- **Chord integration with a boundary identity** (Sections 9, 12). The interior identity makes the angular variance
  T(R, z) of K independent of z; the boundary identity kills T at every boundary point with R_s != 0; the coarea
  formula along vertical chords turns this into an L^2 bound. Simple, and it is where the flux-torus boundary enters.
- **Analytic dependence of the Neumann field on the embedding** (Section 5): a real-analytic functional on immersions
  plus one witness gives open-dense statements in every knot type.
- **Coarea and finite-time averaging at a closed axis** (Section 8): a short, regularity-free way to get axis
  conditions from a flux-surface identity; it applies to any identity of the form Z s = C(s) G.
- **A leaf certificate for prescribed geometry** (Sections 2, 4, (8a)): two scalar elliptic solves, a binary Gram
  determinant and explicit elliptic constants give a computable lower bound on QS residuals for a given flux surface
  and spacing. Potentially useful to certify that a numerical near-QS equilibrium is not exactly QS; not urgent.

## Important

- **Section 12 is the first neighbourhood (not analytic-family) rigidity theorem near c grad(phi) in vacuum** and it
  covers every symmetric vacuum reference on solid tori (flux-torus topology, reference-dependent neighbourhood).
  It partly answers M126's open question 5 [eb26a91d]. Proposed graph fact 1, accepted in outline.
- **[7a162f01] can be strengthened** (fact 4, ACCEPTED) and **Q9's J.B = 0 gap [06d4c149] is closed for a regular
  axis** (fact 5, ACCEPTED, no QS needed).
- No accepted fact is shown wrong or incomplete beyond these.

## Next steps

1. **Lane: the Section 12 mechanism at a tokamak reference** (open question 3). Take Solov'ev c = 2 (where X25's
   local rigidity is ACCEPTED) and prove a flux-torus neighbourhood theorem with pressure, combining X25/X26's
   local rigidity on the regular set with X72's interpolation closing. First target: the linear estimate (the
   analogue of (20)-(22)) with the resonant divisors n + m iota(s), on a shell without rational surfaces. This is the
   pressure question the lane could not reach, and it is global, not stellarator-symmetric.
2. **Lane: uniformity in the aspect ratio** (open question 2), with the explicit inboard boundary layer of Section 11
   as the model difficulty. A thin-torus version connects to [9ff16166].
3. **A writing step to bring Section 12 to ACCEPTED**: the uniform constants on the family Omega_* and the Neumann
   dependence in H^63. Short, and it would make fact 1 ACCEPTED.
4. **The field-topology neighbourhood** (open question 1, M126 open question 5): combine Section 12 with a statement
   that a QS field C^k-close to c grad(phi) on a fixed solid torus has some flux torus C^80-close to a torus of
   revolution, or handle collapsing tubes directly. My guess: the collapsing case is the thin-tube problem again.
5. Lower priority: certify the leaf test (8a) on one numerical near-QA vacuum equilibrium, as a demonstration that
   "exact QS is excluded" can be certified for a given geometry.
