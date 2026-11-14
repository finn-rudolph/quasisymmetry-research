# Referee report, round 2 (L1-L5), by the orchestrator, 14 Nov 2026

Every written proof of round 2 was read line by line; the steps were redone by hand where they are short. Exact
scripts rerun here (all reproduce the recorded output):
`swarm/L4/check_identity.py` (residuals 0, with and without div B = 0), `swarm/L2/reform_check.py` (all checks OK,
twisted pinch included), `swarm/L4/vac_seeds_rational.py 6` (rank M_6 = 163/168 at V1-V3, kernel only in degree 6),
`swarm/L3/gs_random.py 6 2 turn jb0` (rank 163 at two turning-point and two J.B = 0 jets).
Not rerun: the long float runs of L1 and L5, L2's Galerkin ranks, L3's accident scans, L4's 3D kernel counts.

## L1, `local_weak_qs.md`: ACCEPTED (local statement)
Checked: unit Jacobian of the Clebsch-time coordinates; u.grad psi = 0 and u^alpha = -1 from B x u = grad psi;
[u, B] = 0 from curl(B x u) = 0 with both fields divergence-free, hence u^t = k(psi, alpha); the characteristics
argument and the converse. Elementary; it is the local form of known statements. The paragraph "on irrational tori
local weak QS is Boozer QS" is a sketch (global coordinates are glossed over), consistent with the literature; the
small-divisor reading of the surface-free test is heuristic, the supporting numbers are float runs.

## L4, `lemma1_test_structure.md`: ACCEPTED
(a) L_B(dF^dG^dH) = dF^dG^dK and L_B(T vol) = (B(T) + T div B) vol: correct; the induction (every B^j F a function
of (F, G) where T = 0 and dF^dG != 0) is correct on open sets. (b) "If": correct without dF^dG != 0. "Only if":
i_e vol = dF^dG, [e, B] = mu e with mu = -b, the two first-order equations for l = ln|lambda| on the leaves of
span(B, e), and their compatibility condition, which holds identically by div[X, Y] = X(div Y) - Y(div X): all
checked. (c) analyticity: correct. Consequence: on the stratum dF^dG != 0, G != 0, local weak quasisymmetry of a
divergence-free field is the single scalar equation T = 0; the higher determinants are B-derivatives of T.

## L4, `lemma2_class_a_axis.md`: ACCEPTED, with one hypothesis made explicit
All three steps checked (first-order expansion at the axis; |B| J L_perp = Q; kappa = grad_perp ln|B| on the axis
for vacuum and for equilibria with p = p(psi)). Hypothesis to state: u is C^2 up to and including the axis, with
the normalisation B x u = grad psi for a label psi whose transverse Hessian on the axis is non-degenerate. The
remark "C != 0 implies |B| constant along a regular axis" follows from (i) and is correct.

## L4, `vacuum_theorem.md`
- V0: = Lemma 1. ACCEPTED.
- V1: exact computations at specific rational seeds. Status CLAIM (as the file says); not rerun here.
- V2 (Theorem A for vacuum): the new steps 1-3 are correct. Checked: B(C) = u(F) = 0; the rescaling u/c(psi) keeps
  all weak-QS conditions and gives L_u B^flat = d(1) = 0; in P1's normal form with data (b, w, C, p') one has
  d beta = C' dpsi^ds - p' dpsi^dt, so J = p' u + C' B (unit Jacobian, up to orientation), which vanishes exactly for
  p' = 0 and constant C: P1's normal form with p' = 0, D = C' = 0 is the vacuum normal form. The rest is P1's
  refereed Theorem A applied to such data; the rank certificates were rerun (V1-V3). ACCEPTED as a transfer, resting
  on Theorem A. Note: the printed "JB = -C" in the seed scripts is the one-system formula, not the current (which is
  zero); harmless.
- Lemma 3 (no Euclidean-symmetric vacuum field with nested tori, dense lines, around a closed axis): ACCEPTED. One
  step is skipped: that each torus (not only the family) is invariant. It follows because the flow induces a
  1-parameter group of homeomorphisms of the label interval, which is periodic for a rotation and hence trivial.
  The maximum principle can then be applied on each meridional disc, whose boundary is a level curve of Psi.
- V3 (global): the logic is correct given V2, Lemma 2 (with its hypothesis on u) and Lemma 3: a weakly QS vacuum field
  with nested tori around a regular closed axis has C = c(psi), c not identically 0 near the axis, and on every shell
  with c != 0 every adapted 8-jet lies in Z. ACCEPTED as stated (class (b) remains open).

## L3, `theorem_all_seeds.md`
- Lemma 1 (limits of symmetric jets): the vanishing of s-derivatives at boundary points and the formal Killing field
  (agreement with a Euclidean Killing field to order 9 because sym grad u = O(r^9) and grad grad u = O(r^8)) are
  correct. The final step (a formally symmetric jet is the jet of an analytic symmetric equilibrium, via
  Cauchy-Kovalevskaya for the reduced equation) is sketched; plausible, accepted at that level.
- Lemma 2 (non-separation): correct; one trivial step is implicit (Omega minus closure(U1) is open and lies in S, so
  it is empty).
- Lemma 3: correct.
- Theorem B: correct. Boundary points of the symmetric region have formally symmetric jets that are not locally
  regular; with the exceptional set inside a closed set of empty interior and connected complement, u is Killing
  on all of Omega.
- Corollary B1: correct. Corollary B2: correct on compact sets inside the locally regular set of the limit. The
  last sentence (Killing on all of Omega for small eps) does NOT follow as written: Theorem B applied to y_eps needs
  the exceptional set of y_eps itself in such a set S, not that of y_0. Open.
- Proposition C: correct under its hypotheses (Sol a smooth manifold near J, (i), (ii)); the local Smith-form step
  and the "A = H = Z near J" step (two smooth hypersurfaces through J, one closed in the other) are fine.
- Section 3 (exceptional set at symmetric jets): exact computations mod p and float evidence; the turning-point and
  J.B = 0 ranks were rerun. That grad P = 0 is the only real degenerate direction for C != 0 (grad P orthogonal to K,
  B.K = C != 0) is correct. G1 (completeness of the exceptional set) and G2(i) remain unproved, as stated.

## L2, `closed_line_near_axis.md`
- Section 1 (closed-line form of MHS + (W)): ACCEPTED. Redone directly: (J x B)_i = lam F_{theta i};
  F_{theta z} = lam (d_th g_thz - d_z E); and d_z Q4 = lam^2 d_th d_z g_rho,th once d_z E = 0 (the Bianchi identity is
  not even needed). The period lam(rho) common to all lines of a surface follows from L1's lemma (same |B| profile in
  field-line time).
- Top-harmonic identity of Phi_n: the cancellation under m -> n - m is correct for the stated Phi_n; the derivation
  of Phi_n itself was not redone here.
- Section 2 (branches at a regular closed axis) and the count: by hand, not rechecked; the conclusion "no symmetric
  member when B0 varies" also follows directly: a Euclidean symmetry of a configuration with a closed axis is a
  rotation with the axis a circle (Lemma 3's argument), so B0 is constant.

## L5, `chart_system.md`
Derivation checked by L5 numerically (5e-15 against Cartesian calculus, 2e-13 on a Solov'ev equilibrium); not
redone here. The Raychaudhuri consequence tr((grad B)^2) = Laplace(p + B^2/2) is the divergence of
(B.grad)B = grad(p + B^2/2) and holds for every equilibrium.
