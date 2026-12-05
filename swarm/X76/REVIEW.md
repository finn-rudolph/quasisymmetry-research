Last updated 2026-12-04 by a referee of X76 (Claude Opus 5.5): addendum, verdict 12

# X76 review: the quotient of the toroidal domain by the symmetry field u

Refereed: `BRIEF.md` (the user's question and `PROBLEM_STATEMENT.md`; the copy in the brief is identical to the
repository's up to header levels, checked by diff), `lane/BRIEF.md` (the same plus the setup lines), `lane/RULES.md`,
`lane/INBOX.md` (empty), `lane/NOTES.md` (status line only) and `lane/result.md` (188 lines, 5 sections). The sha256
sums match `lane/SHA256SUMS.txt`. The lane wrote no code: every argument is by hand. It ran 16 minutes, alone, with
no graph and no known results (the user's choice). There is no `statements/` file and no dictionary; the lane's
words translate directly: "weak equations" = the graph's (W) generator with B x u = grad p; "two-term" = (W) plus
B.u = C(p); "full current equation" / "full profile branch" = the brief's one system with a profile D(p); "Boozer
symmetry field" = a (W) generator that is two-term; H = |B| (not |B|^2).

My scripts and logs are in `review/` (run through `swarm/sw run X76`, cores 12-15, at most 2 GB):
- `axisym_family.py`, `axisym_family.log` (12 s, ALL PASS): Section 3's family rederived in Cartesian coordinates
  (B = grad phi x grad q + F(q) grad phi, h kept as an unknown function and h'' eliminated by the ODE), the full one
  system, the axis Hessian, d|B|^2/dR at the axis, the strain of u, and identity (5) with D != C'(p); then the
  lane's integral for h checked by 30-digit quadrature and a numerical force residual (1e-26).
- `landreman_axis_x72.py`, `landreman_axis_x72.log` (4 s, ALL PASS): X72's referee script `X72/review/sec8/
  landreman_axis.py` copied unchanged (sha256 5f4a0567...) and rerun. It derives the axis data of Landreman's
  sheared family and of the complex-phase family of Issan et al. from the papers' Cartesian formulas, independently
  of X76.
- Citations read: Burby, Duignan, Meiss, arXiv:2103.02888, Theorem 2.2 and its definition (1) of an integrable field
  (pdf text, pp. 2-6); Burby, Kallinikos, MacKay (`refs/quasisymmetry_mathematics.tex`): the circle-action theorem of
  Section 8 (l. 568-610, the lane's "Theorem 8.2(i)") and the current decomposition `thm:qmBJ` (l. 668-678, the lane's
  "Theorem 9.4"); Landreman (`refs/analytic_3d_equilibrium.tex` l. 260, 296-362) for the iota = 2 family's axis.
  Not checked: Landreman's thesis Section 2.7 (only quoted for context), arXiv:2403.03352 and 2005.13664 (only
  compared with), arXiv:2004.11431 (not load-bearing).

## Summary

The answer to the user's question is yes, after one normalization, and the lane's mathematics is sound: I found no
error. On a shell of pressure tori on which |B| is not constant (on a dense set), every u-orbit closes with a common
period T(p); K = (T/2 pi) u generates a free circle action; the quotient is an annulus, and a disk when the shell
reaches a nondegenerate elliptic axis with B != 0 and a smooth generator. The raw quotient by the flow of u can be
non-Hausdorff (degenerate axis) or not even T1 (an isodynamic torus with irrational u-direction). The equilibrium
descends to planar data (area form, flux, a Hamiltonian field, a fibre twist), and the whole question "is K Killing"
becomes: is the Euclidean metric independent of the fibre angle? Only two metric components (the conformal class on
ker B^flat) can depend on it.

Most of this is known in substance to the graph or the literature: the circle action (BKM Section 8), |B| constant
on the axis and the quasi-poloidal exclusion (L4, X10 Theorem 3, X72 Section 8), Euclidean symmetry iff K Killing (X7
Lemma 2, M14 Lemma F), averaging is not a proof (X65). New to the graph, and correct: (a) no exceptional (Seifert)
fibre at a nondegenerate axis, |M| = 1, and the axis curvature vanishes nowhere; (b) the profile identity (5), which
fixes the period of u by the profiles and makes K a strong quasisymmetry; (c) the (W) exclusion of Landreman's
sheared family near its axis (and, by the referee, of the complex-phase family of Issan et al.). The lane's main
proposal for what to pursue (linearized flatness at an axisymmetric solution, fibre Fourier modes) is the V(B) problem
at symmetric seeds, which X25/X26 solved; the lane could not know this.

## Verdicts

1. **Regular quotient (Section 1; result.md l. 13-34).** Hypotheses: (W) with B x u = grad p on a shell of compact
   regular tori T_s = {p = s} (dp != 0), smooth fields, the solid torus with invariant boundary. Statement: on each T_s
   the pair (B, u) is a commuting frame, T_s = R^2/Lambda_s; if H|T_s is nonconstant, all u-lines on T_s are
   essential circles of one least period T(s); the u-direction is a smooth function of s, hence constant on the shell
   once nonconstant-H tori are dense, and T(s) is smooth; K = tau u (tau = T/2 pi) is a free circle action with
   B x K = grad Psi, d Psi = tau dp; the quotient is I x S^1 (an annulus), the bundle is trivial; an isodynamic torus
   with irrational u-direction makes the raw quotient non-T1. **ACCEPTED** (proof read line by line; the period
   matrix argument L(s)(n,m)^t = (0, T(s))^t is right and also covers isodynamic tori between dense nonconstant ones).
   BKM's Section 8 theorem gives the common period across surfaces under their stronger hypotheses (L_u B^flat = 0,
   u.B != 0); the lane gets it for (W) by the rational-direction argument. Nothing missing.

2. **Extension to the axis (Section 2, l. 38-45).** Hypotheses as in 1, the shell reaching a closed curve A with
   B != 0 on A and dp = 0 on A, nonconstant H on a dense set of tori near A. (1) If u != 0 on A, K extends smoothly to
   A. (2) If moreover A is Morse-Bott elliptic (normal Hessian of p definite), then in BDM's near-axis Hamada
   coordinates u = f(s)(n E + m d_phi) with f(0) != 0, so K extends smoothly with the orbits of u, for (W) alone.
   Topology: transitive axis with stabilizer Z_q, q = |m| (a cone point of order q in the quotient disk), or a fixed
   axis (m = 0, |n| = 1, quotient an annulus with a boundary circle of fixed points). **ACCEPTED.** I checked BDM
   Theorem 2.2: its hypotheses are a smooth nonvanishing divergence-free B, a divergence-free J commuting with it,
   J x B = grad p with grad p != 0 a.e., and an elliptic axis (closed B-line, grad p = 0, definite normal Hessian);
   with J = -u these are the (W) equations near A. The computation p'(s) = rho(s) (B^E u^phi - B^phi u^E), hence
   f(0) != 0, I redid in forms.

3. **Force balance at the axis: |M| = 1 and nowhere-zero curvature (Section 2, l. 47-56).** Hypotheses: those of 2,
   force balance, a smooth action K as in 2. (i) Transitive axis: H is constant on A, a stabilizer of order q > 1
   would kill dH on A, and then grad_perp H = H kappa (eq. (2)) makes A straight; so q = 1, and kappa vanishes
   nowhere on A. (ii) Fixed axis with the two-term condition: F = B.K = tau C is invariant and vanishes on A, so
   dF = 0 on A, L_K B^flat = 0 on A, the linear isotropy preserves B^perp, dH|B^perp = 0, and kappa = 0 on all of A.
   Conclusion: under the two-term condition |m| = 1 (primitive Boozer |M| = 1), the action is free, the quotient is
   a smooth disk. **ACCEPTED** (each step re-derived; eq. (2) from grad_B B = grad(p + H^2/2) with grad p = 0 on A;
   the formula (L_K alpha)(w) = alpha(grad_w K) at a zero of K). Scope remark: part (i), the exclusion of cone points
   and kappa != 0, does not use the two-term condition; it holds for (W) (result.md states it only "in the smooth
   two-term case", l. 47). Referee's addition, proved by the same lines: kappa != 0 everywhere on A needs no circle
   action at all, only a C^1 generator u that is nonzero and tangent on A with u(H) = 0, and eq. (2): the flow of u
   preserves H and moves any axis point to any other, so the zero set of dH on A is empty or all of A, and
   dH = 0 <=> kappa = 0 there because H is constant along A. This applies verbatim to the vacuum (N) setting
   (u.B = 1, u || B on Gamma).

4. **Weak axis filter (l. 58).** Hypotheses: A Morse-Bott elliptic, B != 0 on A, force balance, a C^1 (W) generator
   u near A. Statement: u = cB on A with c constant; if H|A varies then u = 0 on A, and kappa = 0 at every critical
   point of H|A. **ACCEPTED** (re-derived: [B, u] = B(c) B on A; at a zero of u, w -> B x Du[w] is the Hessian of p,
   rank 2, so im Du + RB = R^3, and dH o Du = 0). Corollary (referee): if H|A is constant and u = 0 on A, every point
   is critical and A would be straight; so the (W) axis dichotomy is: u != 0 on A (then H constant on A, kappa > 0
   everywhere) or u = 0 on A (then H|A nonconstant and kappa = 0 at all its critical points). This is the "(W)
   screen" already listed in the notes of [2e5d241d] (attributed to L4); the lane gives the proof without L4's
   hypothesis C = 0 near the axis.

5. **Landreman's families fail the weak filter (l. 60-63).** **ACCEPTED**, scope: no (W) generator that is C^1 up to
   the axis. Integer-transform (iota = 2) family: B = d_zeta r (paper l. 260), axis gamma (l. 352-359),
   |B|^2 = 1 - eps^2 + eps^2 cos^2 2zeta on A, (gamma' x gamma'')_z = 1 - eps^2 > 0, p = p_a - 2 psi (l. 146) with
   psi = (u + eps/2)^2 + v^2 in the labels (u, v, zeta) (l. 308-315), whose Jacobian is constant (l. 364); checked by
   hand. This family is already
   excluded from (W) on every open pressure shell ([2e5d241d], X72 Section 6), a stronger statement. Sheared family:
   the axis data are exactly those of `review/landreman_axis_x72.log` (ellipse, B tangent and nonzero, |B|^2(0) =
   1/(4b^2) != 1/(4a^2) = |B|^2(pi/2), definite transverse Hessian, grad p = -grad psi/lambda^2); an ellipse has
   kappa > 0. New: the graph lists this family as tested in the Boozer form only. The same script covers the
   complex-phase family of Issan et al. (tau1 != 0): |B|^2(pi/2) - |B|^2(0) = eps cosh^2(tau1)/(4 S^2) > 0, ellipse
   axis, definite Hessian; so it fails the filter too (referee's addition, exact).

6. **Section 3 family (l. 65-94).** Statement (3): the explicit Grad-Shafranov family with q = h(x) + z^2 cosh(x - x0)
   solves the full one system with C = p'(q) F(q), D = F'(q), u = p'(q) R0; nondegenerate minimum of q on the
   circle (R, z) = (sqrt(2 x0), 0); |B| varies on small tori; c = 1: the least u-period 2 pi/(1+q) varies and u is not
   Killing; c = 0: degenerate pressure axis, u = -q R0 fixes the axis, the raw quotient is non-Hausdorff, C is not
   differentiable in p at the axis. **ACCEPTED** (exact: `review/axisym_family.py`, checks A1-A9, B1-B3; the
   non-Hausdorff argument read). Known in substance: with pressure, the one-system u is a(p) times a Killing field in
   every symmetric solution (Theorem A_p [190c9e49] concludes "u_o = a(p) K"; X7 Lemma 2 [71397e8e] "u = f(psi) K").

7. **Profile identity (5) (Section 4, l. 115-131).** Hypotheses: the one system on a shell as in 1. Statement:
   L_K B^flat = 0, and D = dF/dPsi with F = tau C, i.e. D = (1/tau) d(tau C)/dp = C'(p) + C (log tau)'(p);
   J = -P'(Psi) K - F'(Psi) B. **ACCEPTED** (re-derived: L_K alpha = -D dPsi + dF is basic, and its integral over a
   period is phi_2pi^* alpha - alpha = 0; exact check on the c = 1 family, A9). It agrees with BKM's
   J = -p'(psi) u - C'(psi) B for strong quasisymmetries (`thm:qmBJ`), after K -> u, Psi -> psi, F -> C.

8. **Reduction to the quotient (l. 96-156).** (4): i_K mu = pi^* omega, i_b omega = -dPsi, volume = 2 pi x base area;
   the fibre return angle Delta; (6) da = -(P' + F' v) omega; (7) vol_g = dt ^ omega, g(B, .) = a + F dt; converse:
   base data with (6) and any positive metric with (7) give an exact solution of the one system for that metric.
   **ACCEPTED** (re-derived in forms: i_B mu = v omega + dt ^ dPsi, d(a + F dt) = -P' i_K mu - F' i_B mu, section
   change). (8), the closed-line qualification (averaged B^flat satisfies (6); the remainder is h dPsi with
   B(h) = 0, mean zero, zero on dense tori): **accepted in outline** (read; incidental).

9. **Strain and averaging (Section 5, l. 160-168).** S = (1/2) L_K g has S(B, .) = 0, tr S = 0 (eigenvalues 0, l, -l),
   only the metric on ker alpha (fixed determinant in an invariant frame) can vary along the fibre, and
   K(g(K,K)) = K(g(K,Y)) = 0 would suffice; vol of the averaged metric >= mu with equality iff K is Killing.
   **ACCEPTED** (read; S(B, .) = 0 is the graph's strong-QS condition S_u B = 0).

10. **Euclidean symmetry iff K Killing (l. 170).** On a connected shell of nonconstant-H tori, a Euclidean Killing
    field preserving B and p is a constant multiple of K. **ACCEPTED** (read). Known in substance: [71397e8e],
    [46c1e2cb].

11. **Hamada test (10) (l. 172-180).** Necessity and sufficiency of the Fourier condition kn + lm = 0 plus
    transversality and g(B, K) a flux function for the one system on a shell. **ACCEPTED** (read; the sufficiency
    computation J = aB - K/sigma redone). Classical in substance (quasisymmetry in Hamada angles).

## Errors and overstatements

No error found. Scope corrections:
- result.md l. 47 ("Force balance excludes both a cone point and a fixed axis in the smooth two-term case"): the
  cone-point exclusion and kappa != 0 (first bullet, l. 53) hold for (W) with force balance; only the fixed-axis
  bullet (l. 54) uses B.u = C(p). Correct statement: verdict 3, and the (W) dichotomy of verdict 4.
- l. 60 ("fail this weak test on any solid torus containing their axis"): add "for a (W) generator C^1 up to the
  axis"; the filter says nothing about (W) on shells away from the axis.
- l. 185 (next step 2) is presented as open; it is the V(B) problem at symmetric seeds (V(B) = {v : div v = 0,
  (sym Dv) B = 0}, X25), solved for Solov'ev seeds c > 0 [fc7022a9] and generic tokamak-like seeds [2abeef12]; see
  "What it answers".
- l. 34, l. 131: the theorem numbers 8.2(i) and 9.4 are those of an arXiv version; in `refs/` they are the
  unnumbered circle-action theorem of Section 8 and `thm:qmBJ`. Content cited correctly.

## Relation to the graph

- Verdict 1: known in substance (BKM Section 8; the graph has no orbit-space fact). Proposed note only, under Q5 or
  with [46c1e2cb]: "On a shell of pressure tori with |B| nonconstant on a dense set, a (W) generator u has closed
  orbits of a common period T(p) on each torus and a constant rational direction; K = (T/2 pi) u generates a free
  circle action and the u-quotient is an annulus (X76 Section 1; ACCEPTED, X76 REVIEW verdict 1). The raw quotient by
  the flow of u is not T1 on an isodynamic torus with irrational u-direction and can be non-Hausdorff at a degenerate
  pressure axis (X76 Section 3, c = 0)."
- Verdicts 2-4: new fact, side results near [7a162f01], [950a3d5f]. Proposed text:
  **"Axis dichotomy for a smooth (W) generator at a nondegenerate elliptic axis (X76 Section 2)"**, proved | ACCEPTED.
  Let B, p be C^infinity with (curl B) x B = grad p near a closed curve A on which B != 0, grad p = 0 and the normal
  Hessian of p is definite, and let u be a C^1 field with B x u = grad p, div u = 0, u.grad|B| = 0. Then u = cB on A
  with c constant, and either (i) c != 0: |B| is constant on A and the curvature of A vanishes nowhere; if moreover
  u is C^infinity and |B| is nonconstant on a dense set of the tori near A, then K = tau(p) u extends to a free
  smooth circle action on a tube about A, |M| = 1 (no exceptional fibre), and the quotient of the tube is a disk;
  or (ii) c = 0: |B| is nonconstant on A and the curvature of A vanishes at every critical point of |B| on A. Under
  the two-term condition B.u = C(p), (ii) is excluded (also X10 Theorem 3, [7a162f01]). Evidence: X76 result.md
  l. 38-58 with BDM arXiv:2103.02888 Theorem 2.2; X76 REVIEW verdicts 2-4 (the (W) scope of (i) and the
  circle-free proof of kappa != 0 are the referee's). Notes: the curvature statement in (i) needs only u != 0
  tangent on A and u(|B|) = 0, so it holds for every (N)-pair [2f15dd88] (vacuum, u.B = 1): the hypothesis kappa > 0
  of the near-axis hierarchies ([5b666e97] and others) is automatic for actual QS fields with a closed elliptic
  axis. It is the exact form of the near-axis statements "QS needs kappa != 0" and "only M = 1 near the axis"
  (Garren-Boozer; [5cedd853] derives M = 1 from kappa(x0) != 0 at a crossing).
- Verdict 5: new evidence for [2e5d241d] (and its note on [796115d9]). Proposed evidence line: "[proved | ACCEPTED]
  X76 Section 2 (weak filter) and X76 REVIEW verdict 5: Landreman's sheared family and the complex-phase family of
  Issan et al. have no (W) generator C^1 up to their magnetic axis: the axis is an ellipse (kappa > 0), B != 0, the
  pressure axis is elliptic, and |B| is nonconstant along it for eps > 0, so the axis dichotomy forces kappa = 0
  somewhere. Axis data: `swarm/X72/review/sec8/landreman_axis.py` (rerun as `swarm/X76/review/landreman_axis_x72.py`).
  Scope: near the axis only; (W) on shells away from the axis is not excluded for these two families." The note
  "tested in the Boozer form only" then applies to shells, not to the axis.
- Verdict 6: known in substance ([190c9e49], [71397e8e]); no new fact. Could be cited as the explicit example that the
  brief's u (normalized by grad p) is non-Killing in a symmetric equilibrium.
- Verdict 7: new fact. Proposed text: **"Period normalization: the profile identity D = (1/tau) d(tau C)/dp (X76
  Section 4, eq. (5))"**, proved | ACCEPTED. For a solution of the one system on a shell of pressure tori with |B|
  nonconstant on a dense set, let T(p) be the common period of the u-orbits, tau = T/2 pi, K = tau u. Then
  L_K B^flat = 0 (K is a strong quasisymmetry in BKM's sense), and D = C'(p) + C (log tau)'(p); so where C != 0 the
  period is fixed by the profiles, (log T)' = (D - C')/C, and D = C'(p) holds only if C T' = 0. In the (AX_p)
  normalization of `statements/AXp.md` (u.B = 1, curl B = -P(psi) u - l(psi) B) the same computation gives
  l = (log T)'(psi): the Killing candidate is exp(int l dpsi) u. For the one-system u_o = C u of Theorem A_p
  (`swarm/M134/theorem_Ap.md` l. 9-15, 28) this predicts u_o = a(p) K with a(p) = C(p) exp(-int D/C dp) up to a
  constant factor, consistent with its "u_o = a(p) K".
  Evidence: X76 result.md l. 115-131; X76 REVIEW verdict 7; exact check on an explicit Grad-Shafranov family,
  `swarm/X76/review/axisym_family.py` (A9).
- Verdicts 8-9: new formulation, no graph fact contradicts it. Proposed note under (N) [2f15dd88] or Q4: "Bundle
  form (X76 Section 4, (6)-(7)): on the full-profile branch, an equilibrium is planar data (omega, Psi, a, v, P, F) on
  the quotient with da = -(P' + F' v) omega, plus a fibre-periodic metric g with vol_g = dt ^ omega and
  g(B, .) = a + F dt; any such positive metric gives an exact solution for g, so all of the problem beyond the
  quotient is that g be Euclidean (flat, embedded). K is Killing iff g is t-independent; only the conformal class of
  g on ker B^flat can depend on t. ACCEPTED (X76 REVIEW verdicts 8-9). The pressure analogue of the Riemannian
  strong-QS model of X65 [3ce08a68]."
- Verdicts 10-11: known in substance; no new fact.

## Open questions

1. In the bundle form (6)-(7), the t-dependence of g is, at each base point, a closed loop in the hyperbolic plane
   (the conformal class on ker B^flat at fixed determinant). Which components of Riem(g) = 0 control the t-derivative
   of this loop, and does some integrated identity over the fibre force it constant? (X65 [3ce08a68] shows Ric(B, B)
   alone does not; this sharpens X65's open question 4.)
2. Does verdict 3(i) (no exceptional fibre, |M| = 1) hold without the hypothesis that |B| is nonconstant on a dense
   set of tori near the axis, or at a degenerate (non-Morse-Bott) pressure axis (Q9 [06d4c149])?
3. Case (ii) of the (W) dichotomy (u = 0 on a regular closed axis, |B| varying on it, kappa = 0 at its critical
   points): is it realized by an exact (W) field on a solid torus? This is the regular-axis (W) branch whose jets
   [60a25b24] and corner [90e8ff87] the graph already tracks; X76 adds only the curvature condition.

## What it answers

The question (the user's) is well posed and the brief is faithful. The lane answers its first two parts completely:
the quotient makes sense after period normalization on non-isodynamic shells (annulus; disk at a nondegenerate axis
with B != 0), and it lists the structure that descends. On the third part (insight into the main questions) the
results are modest. The open questions of the project are (AX), (AX0), (AX_p) (finite jet statements at a crossing)
and (N) (near-axis rigidity); the quotient adds no leverage on the jet statements, and for (N) it re-expresses
"u Killing" as fibre-independence of a flat metric, which is where M126, X63, X65 already stand ("any proof must use
definiteness and flatness beyond the scalar Bochner identity", [2f15dd88] notes). The project already uses the circle
action and the quotient equation (X65 REVIEW verdicts 6-7). The new exact facts (|M| = 1 and kappa > 0 at the axis,
identity (5), the (W) exclusion of two more published families near the axis) are side results. The lane's main
proposal (linearized flatness at an axisymmetric solution in fibre modes, with variations g' = L_W g this is
W in V(B) with a nonzero fibre mode) is near-symmetry rigidity, done in X15/X18/X25/X26 and, in the flux-torus
topology near the toroidal vacuum, X72 Section 12; its pressure analogue near axisymmetric equilibria with
poloidal field is open as [0b1d2410].

## Tools and techniques

- The isotropy argument at an exceptional or fixed orbit (slice theorem): an invariant function has zero
  differential on the normal quotient at a cone point, and, at a fixed circle, on the Euclidean normal plane once
  the action preserves B^flat. A clean coordinate-free replacement for the near-axis order counting that gives
  "M = 1" and "kappa != 0"; usable wherever a circle action meets the axis.
- Period normalization K = tau u and identity (5): a two-line way to pass between the project's normalizations
  (B x u = grad p in the problem statement, u.B = 1 in (AX_p), B x u = grad psi with Killing u in the symmetric
  solutions) and to predict the factor a(p) in Theorem A_p.
- The bundle form (6)-(7) with its converse: separates the planar (quotient) data, which are unconstrained, from the
  metric condition; it is the setting for open question 1.

## Important

Nothing in the graph is shown wrong. Two small things for the graph merge: (i) [2e5d241d] can take the new
evidence of verdict 5 (two more published families excluded from (W) near the axis, scope as stated); (ii) the
hypothesis kappa > 0 in the near-axis hierarchies is automatic for an actual QS field with a closed axis on which
u != 0 (verdict 3, referee's remark), worth a note at (N) [2f15dd88] or [5b666e97]. For the user (only the user edits
`PROBLEM_STATEMENT.md`): its question "whether u can be non-Killing" is meant for u rescaled by a flux function; with
the one system's normalization B x u = grad p, u = p'(psi) K is non-Killing in every axisymmetric equilibrium with
p'' != 0 (verdict 6). The graph already states the conclusions as "u = a(p) K, K Killing", so nothing is affected.

## Next steps

- No new lane on the quotient itself: its useful content is recorded above, and the obvious follow-up (linearized
  rigidity at symmetric seeds) is done.
- If (N) or (AX_p) work continues on the geometric route, open question 1 is the form in which the quotient could
  still help: a lane on the full curvature equations of the bundle form, asked which component of Riem(g) = 0, with
  definiteness, forces the fibre loop constant; compare with X65's open question 4 first.
- Cheap check for the next (AX_p) lane or referee: the factor a(p) in Theorem A_p's conclusion should be
  C(p) exp(-int D(p)/C(p) dp) up to a constant factor (verdict 7).

## Addendum 4 Dec 2026: the factor a(p) in Theorem A_p (the cheap check of Next steps)

By a referee of X76 (Claude Opus 5.5), cores 8-11. Read: `swarm/M134/theorem_Ap.md` l. 9-15 (statement), l. 28-30
(step 1), l. 36 (normal form), l. 48 (step 7); `swarm/M134/line_formulas.md` l. 23-25 (c = exp int l dpsi);
`swarm/M134/m26_transfers.md` l. 21, 40-45 (v = u_o/a(p) in T1, T3); `swarm/M26/stellarator_vacuum.tex` l. 1719-1737
(Lemma P1); `statements/AXp.md` l. 84-92 (4.2). All in git. Script: `review/ap_factor.py`, `review/ap_factor.txt`
(`swarm/sw run X76`, 1.2 s, ALL PASS); `review/axisym_family.py` rerun (12.6 s, ALL PASS, output identical to
`review/axisym_family.log`; its check A5a, u_o = p'(q) R0, is used by B1-B2 below).

**Verdict 12 (the factor a(p)). ACCEPTED (hand, and exact: `ap_factor.py` A1-A5, B1-B3).** The prediction of
verdict 7 holds exactly, and with the constant fixed. In Theorem A_p, a(p) is not a free function: the proof defines the
Killing field as v = u_o/a(p) with a from M26 Lemma P1, a'/a = (C' - D)/C (tex l. 1723; m26_transfers T1, T3), and
equivalently as v = c(psi) u with u = u_o/C, psi = Psi(p), Psi' = 1/C, l(psi(p)) = D(p), c = exp(int l dpsi)
(theorem_Ap.md steps 1 and 7: a = C/c(psi)). Since d log c/dp = l Psi' = D/C, both give

    a(p) = C(p) exp( - int_{p(x0)}^{p} D(s)/C(s) ds ),

where the constant is fixed by the normal form c(psi(x0)) = 1 (step 3). A1 checks Lemma P1's ODE for generic C, D;
A2 that S_v B = 0 exactly for that ODE (Lemma P1's strain line); A3 the change of variables through psi on concrete
profiles (C = 1 + p^2, D = p^3 + 2: Psi = atan p inverted, c computed in psi); A4 that this v is the field
v = c(psi) u of `statements/AXp.md` 4.2; B1 that on the explicit family of verdict 6 the formula gives
a = F0 p'(q), so v = R0/F0 is Killing.

What identity (5) adds (A5, an identity for any positive tau): (log tau a)' = ((1/tau) d(tau C)/dp - D)/C. So, where
C != 0, identity (5) is equivalent to tau a = constant, i.e. v = u_o/a(p) is a constant multiple of X76's
period-normalized K = tau u_o (B2 on the family: tau a = -F0). Consequences:
- On every regular shell of a one-system solution with C != 0 and |B| nonconstant on a dense set of tori, the field
  that Theorem A_p and (AX_p) test for the Killing property (v of AXp.md 4.2) already has a constant period on the
  shell, with no (AX_p) and no symmetry assumed; equivalently, in the (AX_p) normalization, l = (log T_u)'(psi) with
  T_u the period of u (the note of [cd3e43ce]).
- A_p's conclusion "u_o/a(p) is Killing" and X76's "K is Killing" (the target of X77's criterion [6628b8e7]) are the
  same condition on such shells, exactly and not up to a flux-function factor (a nonconstant flux-function multiple
  of a nonzero Killing field is not Killing). So [6628b8e7]'s note "the first reformulation of the conclusion of
  Theorem A_p" is exact.
- Conversely, where A_p's corollary applies, v is a rotation field, so it has a constant period, and (5) follows:
  a second derivation of (5) in the symmetric case (A9 and B3 are instances).
- Outside A_p's scope (C with zeros on a regular shell): (5) at a zero of C gives D = C' there, and the normalization
  that stays smooth through zeros of C is a = const/tau; C exp(-int D/C) is its form where C != 0.

Nothing in the graph is shown wrong, no status changes, and (AX_p) is not affected: its statement already uses this v.

**Proposed graph text.**
- [190c9e49] (Theorem A_p), the statement and the first evidence line: "Then u_o = a(p) K with K a Killing field" ->
  "Then K := u_o/a(p) is a Killing field, with a'/a = (C' - D)/C, i.e. a(p) = C(p) exp(-int_{p(x0)}^p D/C)
  (M26 Lemma P1; theorem_Ap.md step 7, a = C/c(psi)); K is the field v = c(psi) u of `statements/AXp.md` 4.2". In
  its notes, replace "The profile identity of [cd3e43ce] predicts a(p) = C(p) exp(-int D/C dp) up to a constant
  factor." by: "The profile identity of [cd3e43ce] is equivalent, where C != 0, to tau a = constant: on regular shells
  with |B| nonconstant on a dense set of tori, A_p's K = u_o/a(p) is a constant multiple of the period-normalized
  K = tau u_o of [cd3e43ce], so the two Killing conditions coincide exactly (X76 REVIEW, addendum 4 Dec, verdict 12,
  ACCEPTED; `swarm/X76/review/ap_factor.py`)."
- [cd3e43ce], first note: replace "it predicts u_o = a(p) K with a(p) = C(p) exp(-int D/C dp) up to a constant factor,
  consistent with its conclusion (a cheap check for the next (AX_p) lane or referee; X76 REVIEW, Next steps)" by "the
  factor is a(p) = C(p) exp(-int D/C dp), exactly the a of M26 Lemma P1 that the proof of A_p uses, and identity (5)
  is equivalent to tau a = constant: A_p's Killing field u_o/a(p) is a constant multiple of K, so it has a constant
  period on every such shell without (AX_p) (X76 REVIEW, addendum 4 Dec, verdict 12, ACCEPTED). At a zero of C,
  (5) gives D = C'." Add `swarm/X76/review/ap_factor.py` and `ap_factor.txt` to its files.
- [6628b8e7], the note "The first reformulation of the conclusion of Theorem A_p (u = a(p) K, K Killing)": append
  "exactly: A_p's u_o/a(p) is a constant multiple of this K (X76 REVIEW, addendum 4 Dec, verdict 12)".

The Next steps item "Cheap check for the next (AX_p) lane or referee" is done.
