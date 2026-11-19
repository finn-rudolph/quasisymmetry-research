Last updated 2026-11-19 00:29 by the prior-art checker of M45 (Claude Opus 5.5)

# M45 prior-art check: Boozer quasisymmetry as a circle action

**In one line.** The circle-action picture is correct apart from the axis and QH remarks (corrections 1-2). It is
not new: the action, its period normalisation, the averaged metric, "u Killing iff the metric is theta-independent"
and Fourier modes in the symmetry time have been the project's normal form since round 1, and they are the published
framework of Burby-Kallinikos-MacKay (BKM). The proposed first test, a single mode k != 0 at an invariant
configuration, is the computation X25 and X26 already did. Do not launch as written.

## Is the claim right?

- **Closure.** With B = B(psi, M theta_B - N phi_B), u = k(psi)(N d_theta + M d_phi) in Boozer angles, where
  k = p'/(iota M - N) (then B x u = grad p). The orbits are straight lines of a fixed rational direction, so they close
  on every surface that carries Boozer angles, irrational or not. In symmetry-field form: P2 `identities.md` I1(c)
  (closed wherever |B| varies, constant period in the label with L_u B^flat = 0); BKM 2019
  (`refs/quasisymmetry_mathematics.tex` l. 571-604). Exception: the surface iota = N/M (correction 7).
- **The action.** f(psi) u with f = 2 pi/T preserves B, psi, |B| and volume, and in the normalised label also B^flat
  and J (C4 `lemmas.md` L6: the period argument forces (CT)' = DT). Correct.
- **Axis and Seifert type.** At a regular axis the first-order variation of |B| is proportional to kappa cos(theta),
  which forces M = 1 (P2 I1(d); quasi-poloidal symmetry is impossible at first order:
  `refs/near_axis_quasisymmetry.tex` l. 1598). So the action is free and the axis is an ordinary fibre
  (u = C B/B^2 on it). The fibration is the product D^2 x S^1, in QA and QH alike, with no exceptional fibre.
  Exceptional fibres (M >= 2) or a fixed circle (M = 0) need a degenerate axis or no axis at all (the Q9 gaps).
  BKM 2019 l. 618 already contains the Seifert remark.
- **QA against QH** is a property of the embedding, not of the fibration. The invariant is
  l = lk(u-orbit, axis), the number of turns of the axis normal (Landreman-Sengupta l. 495). A Euclidean Killing
  field with closed orbits is a rotation, and coaxial circles are unlinked, so l = 0. For QH (l != 0) the endpoint
  "all modes vanish, so u is Killing" cannot occur on compact tori: the target is non-existence. There is also no
  invariant QH configuration to linearise about (helical seeds are non-compact; X15/X18 treat them only locally).
- **Not specific to QS.** Every smooth equilibrium with tori nested about an elliptic axis has volume-preserving circle
  actions commuting with B and J, one for each integer pair (BKM 2020, `refs/generalized_grad_shafranov.tex` l. 326;
  guide l. 318). The averaged metric g-bar is their Definition (l. 160). Averaging force balance gives the GGS
  equation, and the fluctuating part is everything else (l. 523-560). Exact non-symmetric equilibria with nested tori
  exist (Landreman, Issan et al., Gomez-Serrano-Liehr-Taylor main theorem, `refs/grad_conjecture_counterexamples.tex` l. 548). So circle action + force balance + flatness
  forces nothing; QS enters only through the theta-invariance of g(B,B) and g(B,u) (M28 G1's t-row). The only
  theta-dependent unknown is then a loop of conformal structures tau in the hyperbolic plane on B-perp, two functions
  (C6 `NOTES.md` R2, P1 `NOTES.md` R1, P2 I4, M28 G1).

## Closest earlier attempts

- **C6** (`normal_form.md`, `lemma2_branchA.md`): flat metric in (p, s, t) with u = d_s; Killing iff U_s = V_s = 0
  (iff tau_s = 0). Lemma 2: U_s = 0 (|u| constant on the orbits) implies Killing on tori, by Fourier modes in s.
  The s-averaged metric was already listed as a source of inequalities.
- **P1** R1-R4: Kaluza-Klein split along B, unknowns (E, F) in H^2; full Ricci tensor symbolic; R_tt is first order.
- **P2** I1-I5: closed orbits; M = 1 gives a free action; the loop picture in H^2; topology (zero count of S): no
  contradiction. **C2**: rigidity at a zero-field axis via the circle action.
- **M28**: Newton form; R5 = Fourier modes of X in theta (Theorems Q and K2, Lemma T; K = 3 is open, this is Q7).
  G2 = the averaged metrics <g> >= <g^-1>^-1, which give lower bounds only. G5 explains why identities stop.
  R1b: the ODE along a closed u-orbit is the recentring flow on the finite-dimensional solution variety. G7, the
  one-torus Cauchy system, is untested.
- **M20** Lemma 6: first-order deformations at fixed data are V(B) = {div v = 0, S_v B = 0}. **M14** Lemma F: on
  nested tori the frame symmetries are R u.
- **X25/X26**: angular modes of V(B) at axisymmetric equilibria. For the Solov'ev family (every c) every global
  element of V(B) is Killing, and every |n| >= 2 is excluded. At any elliptic axis n = +-1 gives only Killing fields.
  Generic tokamaks: the exceptional set lies in E113 = 0. X26 Thm C: an analytic QS equilibrium that is stage-9-close
  at one regular centre is axisymmetric.

## What is new

Little.
- (i) The single-mode linear test. For k != 0 the theta-independent data drop out, and the linearised (E1)-(E4) of
  M28 Sec. 0 says exactly v in V(B), times e^{ik phi}. That is X25/X26 (via M20 Lemma 6), and K1 says this
  settles nothing far from symmetry.
- (ii) "Metrics close to invariant ones in a norm" is near-symmetry rigidity. X26 Thm C covers it near every seed
  outside E113 = 0, though not uniformly. A uniform version (X25 open item 4) and the exceptional set (Q6) are the
  real content, and both are K1 questions, not global ones.
- (iii) Bounded mode number. For X this is Q7. For the metric it is a genuinely different class: finite degree in g
  does not imply finite degree in X. The only result there is C6 Lemma 2 (degree 0 in g_ss). This class is untouched,
  but a theorem there would be a restricted-class theorem of the K2 kind.
- (iv) Special Seifert types are vacuous at a regular axis.
- (v) The QH remark (l != 0 leaves no symmetric target) has not been written down before, but it is elementary.

## Expected failure mode

Return to the core (K4) along one of the known roads:
- (a) Finite type (M21 Cor. D, X24) fixes the theta-modes near a point by a 5-jet. "The action is periodic" then
  means "the recentring flow along u on the stage-L variety has period 2 pi" (M28 R1b): the stage-10/11 core again.
- (b) The nonlinear mode hierarchy does not close (Q7: the one-torus mechanism stops at K = 3).
- (c) Averaging gives only Jensen-type lower bounds (M28 G2/G5, K15).

Scratch check for (c), outside the repository (`prior_M45/avg_metric*.py` under the session scratchpad, sympy, under
1 min). Conjugate the rotation by the volume-preserving shear (x, y, z + eps h). Exactly, and up to a diffeomorphism,
g-bar = flat + eps^2 Cov_theta(d h_theta). For one angular mode a(r) cos 2 phi, the eps^2 term of scal(g-bar) is
r^-1 d/dr[a'^2/2 - (2a^2/r)'], checked against the direct curvature. For a = r^2(1 - r^2)^2 it takes both signs, and
its integral is 0. So averaging alone carries no sign. Any sign must come from MHS + QS at the depth where flatness
enters (5 generations: M21, K4). The global inputs the brief offers (closed orbits, a regular axis, compact tori) are
the ones K34 says the earlier decisive steps already used.

## Cheapest decisive first test

For the brief as written, the decisive test was a desk check, and it is done here: step 1 coincides with M28 Sec. 0,
C6 Lemma 1 and P1 R1, and test 2a with X25's V(B) mode problem. Nothing remains to test before re-targeting.

If the slot stays on this line, the one global item that is listed as untested (K4) is M28 G7. The first-order
neighbourhood of ONE flux torus is the determined system {(E1), (E2), (C2)} for X(theta, t) on T^2.
- One-hour gate: linearise at a Solov'ev torus (X25, c = 2), Fourier in theta, and compute the kernel for |k| = 2, 3 by
  collocation in t on the torus lattice (exact or 30 digits).
- Kernel inside the Killing fields for every k: a one-torus rigidity conjecture worth a lane.
- A non-Killing kernel: arguments that use one torus and its first neighbourhood are dead (a KNOWLEDGE entry), and
  the lane stops.
- Expected outcome: a non-Killing kernel, since X25 needed the axis (a mode is fixed by its value on the axis). That
  would be a cheap negative.

## Recommendation

**Do not launch as written.** The formulation is C6/P1/P2/M28 plus BKM 2020, and the first test is X25/X26.

If B2 is to be run anyway, launch it re-targeted, with corrections 1-7, on one named deliverable with its stop
criterion (K34). Either:
- (G7) the one-torus test with the gate above; or
- (Q7') finite degree in the Euclidean-invariant metric modes: extend C6 Lemma 2 from degree 0 to degree 1 in
  g_ss (or in tau).

## Corrections to the brief

1. "Axis as a (possibly exceptional) fibre": at a regular axis M = 1, the action is free, the axis is an ordinary fibre
   and the fibration is a product. Drop the Seifert language, or restrict it to degenerate axes and shells (Q9).
2. "u Killing, hence a continuous Euclidean symmetry": a Killing field with closed orbits is a rotation, which means
   axisymmetry and QA (l = 0). For QH the conclusion must be non-existence, and there is no invariant QH torus to
   linearise about.
3. Cite as prior art: BKM 2019 "Circle action" (l. 558-618); BKM 2020 (hidden symmetry l. 326, averaged metric
   l. 160, fluctuating force balance l. 523-560); P2 I1, I4, I5; C4 L6; P1 R1, R4; C6 Lemma 2; M20 Lemma 6; M28 G1, G2,
   G5, G7, R1b, R5.
4. Step 2's linear single-mode test is X25/X26 (Solov'ev settled for every c; the general tokamak is Q6). Remove it,
   or replace it by G7.
5. The circle action exists for every non-degenerate equilibrium. A mechanism that does not use the theta-invariance of
   g(B,B) and g(B,u) would also apply to the known non-symmetric non-QS equilibria, so it must fail. Calibrate any
   claimed mechanism on one of them (K24).
6. "Fourier modes of the metric": only tau in H^2 depends on theta, and its modes depend on the model chosen for H^2.
   Say whether the modes are those of X (linear, M28) or of the components g_ss, g_s psi (C6).
7. "Orbits close on every surface": except at iota = N/M. With p' != 0 that surface is excluded (C has the factor
   1/(iota M - N)); in vacuum u is parallel to B there.
