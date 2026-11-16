# M28 NOTES (a new route for the general case)

**STATUS (16 Nov, FINAL; lane ended, nothing running):** routes assessed (Section 1). Proved (theorem.md, hand proofs + exact checks): Lemma N
(Newton form), Theorem Q (symmetry orbits on parallel planes or concentric spheres => axisymmetric), Corollary Q1,
Lemma F (finite trigonometric degree: constant leading frame), Theorem K2 (degree <= 2 => axisymmetric), Lemma T
(two-harmonic families excluded by Newton's equation). General degree K: conjecture; the one-torus mechanism of K = 2
fails at K = 3 (float64 experiment `torus_ode.py`, analysed exactly). R2 (global identities): no reverse inequality;
reasons in Section 2. result.md written.

**RESUME HERE:** see the last block of this file (end of Section 3). Scripts: `swarm/M28/*.py`, run with
`SW_MEM_GB=2 swarm/sw run M28 swarm/M28/<script>`.

## 0. Setting used throughout (normal form NF; C6 / P2, accepted)

QS equilibrium, nested tori, flux label normalised so that the symmetry field has 2 pi-periodic flow and L_u B^flat = 0.
Coordinates (psi, theta, t), unit Jacobian, X_theta = u, X_t = B:

    (E1) X_t.X_t = b(psi,t)   (E2) X_t.X_theta = c(psi)   (E3) X_t.X_psi = W(psi,t)   (E4) det(X_psi, X_theta, X_t) = 1,

W_t = b_psi + p'(psi) (vacuum: c' = 0, W_t = b_psi). Four first-order equations for the three components of X; the
data (mu, B, alpha = B^flat) are theta-independent; u is Killing iff X(psi, theta, t) = R_theta X(psi, 0, t).
Equivalent: the metric g = E^T E of the invariant frame E = (X_psi, X_theta, X_t) has t-row (W, c, b) and det 1; the
only freedom is a conformal structure on B-perp (a point of the hyperbolic plane H^2); u Killing iff it is
theta-independent. Vacuum version with u = d_chi: M20 Lemma 1.

## 1. Assessment of candidate routes

**R1. Restriction to a curve.**
- (a) Magnetic axis = the near-axis tower. What it would prove: no smooth QS field with a regular closed axis (the
  problem as posed). State: vacuum third order is a flow of 7 numbers in one hypersurface with 8 constants (M23
  Thm 3); closure of the axis undecided; with pressure closed axes pass order 3 (M23), order 4/5 kill the two known
  families (X31). Why not closed by earlier lanes: the invariant set needs the tower X^k(Xi-hat), k up to ~15, each
  huge; float search degenerate (rank 12 of 15). Kill test: a Lyapunov function or an exact rank computation of the
  tower's Jacobian at random rational points (Taylor arithmetic along the flow, no symbolic derivatives). Verdict:
  decidable in principle for vacuum only, heavy, evidence-level at best in this lane. Not pursued first.
- (b) A closed u-orbit. All magnetic invariants (F, G, p, ...) are constant on it, the frame E obeys E_theta =
  (grad u) E with trivial monodromy; by finite type (M21 Cor. D, X24) the 5-jet obeys a closed ODE along the orbit.
  But the ODE is the recentring flow of the unknown finite-dimensional solution variety: it needs the same algebraic
  core. Kill: no closed system without the core. Dead as a shortcut.
- (c) Curves forced by topology: on every flux torus |B| has a max and a min along the lines, i.e. u-orbits with
  G = B.grad F = 0 (surfaces Sigma_ext transverse to the tori). Jets there are outside U (M18's stage-10 jets live at
  G = 0). But a germ at a point of Sigma_ext is also a germ at nearby points of U, so no extra freedom for germs;
  and without a reflection symmetry the transverse jets do not decouple (M25's mechanism was parity). Dead.

**R2. Global identities on a flux torus / on the orbit space.** Would prove: nonexistence on tori without the local
core. Earlier: M4 (linear level moot), M20 (no sign), M23 (nothing). New exact structures found here (Section 2):
orbit-averaged metrics g-hat = <g> >= g-check = <g^-1>^-1 with equality iff Killing; the vector area of u-orbits
is a potential on the orbit space for <grad psi>, <grad t>; isoperimetric characterisation; a matrix Riccati equation
along B. Obstacle: every identity obtainable from the kinematics (invariance of the t-row, det = 1, closedness of
orbits) is vacuous; flatness enters non-trivially only through the integrability conditions, which are five
generations deep (M21). Kill test: find one inequality in the reverse direction of the Jensen / isoperimetric ones.
Status: none found after a systematic pass (list in Section 2); to be written as a no-go with reasons.

**R3. Exterior differential systems.** The symbol is known (M21 Lemma B: ideal xi_z (xi.u0, |xi|^2); M2: (xi.u)(xi.B));
after two generations the system is of finite type off the umbilic locus (M21 Cor. D; X24 with pressure), so the
characteristic variety is empty and Cartan-Kaehler reduces to the torsion of a Frobenius system = the same
finite-dimensional algebraic core (14 conditions on 9 parameters). No torus topology enters. Dead as a shortcut.

**R4. Special strata / construction.** Strata where the count is not overdetermined: rank one W = 0 (X7 germs;
excluded on nested tori by X10), S_u = 0 (symmetric), umbilic (no open patch, X23), G = 0 (a surface in space, not an
invariant stratum). A solution on tori is rank-two and non-umbilic on an open dense set, so it must pass through the
overdetermined generic stratum. Dead unless the generic core has a real component (undecidable here).

**R5 (new). Fourier modes in the u-time (equivariant embedding into Hilbert space).** X = sum_k X_k(psi,t) e^{ik theta};
(E1)-(E4) are quadratic / cubic identities among the modes. u Killing iff only k = 0, +-1 occur with circular k = 1
mode. The class "finitely many modes" (u-orbits are trigonometric curves, |k| <= K) is a natural class containing
all symmetric solutions; P2 Lemma E proves K = 1 => axisymmetric and notes the top-mode equations; C5 has numerics
for small K. What a proof for all K gives: a theorem without symmetry assumption (the complexified u-orbits of a
non-symmetric solution are not rational curves; every non-symmetric solution has infinitely many harmonics).
Needs: structure of the top modes (null vectors, absolute conic), an induction down the modes. Kill test: K = 2 by
exact computation. PURSUED FIRST.

**R6 (new). Vacuum as an overdetermined boundary problem.** In vacuum the field in the solid torus bounded by a flux
torus T is THE harmonic field of that domain (unique up to scale), so the problem is a property of the domain:
Neumann data zero plus |grad chi|^2 on T of QS form: a Serrin-type problem. Tools (moving planes, P-functions,
Rellich / Pohozaev identities) were tried on paper: Rellich identities with invariant fields are trivial
(T : grad u = 0 with T the Maxwell stress), moving planes has no direction and no comparison principle for the
(chi, psi) system. No traction; recorded in Section 2.

## 2. Exact structures found (hand-derived; to be machine-checked where marked)

All by hand (short proofs); none is used in theorem.md except G0. They are recorded because they are the natural
raw material for a global argument, and to show where such an argument stops.

- **G0 (Newton form).** X_tt = grad P = DX x X_theta, D = P_t d_psi - P_psi d_t (theorem.md Lemma N). The invariant frame
  E = (X_psi, X_theta, X_t) solves the Jacobi equation E_tt = Hess P(X) E along field lines and E_theta = (grad u) E
  along u-orbits (monodromy 1). In vacuum the Gram matrix g = E^T E obeys g_tt = g_t g^-1 g_t / 2 + Hess F(E_i, E_j).
- **G1 (what the unknown is).** (mu, B, alpha = B^flat) are u-invariant; a compatible metric is a conformal structure
  on B-perp = ker alpha, a section of an H^2-bundle; the t-row slice {g : g e_t = (W, c, b), det g = 1} is totally
  geodesic in SL(3)/SO(3). u Killing <=> the structure is theta-independent <=> (vacuum) the flow of u maps the level
  surfaces of chi conformally onto each other. For J.B != 0, (B-perp, rotation by 90 degrees) is a CR structure and
  u is Killing iff it is an infinitesimal CR automorphism. (M20 has the H^2 picture.)
- **G2 (two averaged metrics).** For theta-averages <.> along a u-orbit of the frame components: g-hat := <g> and
  g-check := <g^-1>^-1 are u-invariant, both have t-row (W, c, b), and g-hat >= g-check (operator convexity of the
  inverse), det g-hat >= 1 >= det g-check, with equality iff g is constant on the orbit, i.e. iff u is Killing there.
  For invariant f: <Laplace f> = d_a(<g^{ab}> d_b f): invariant functions only see g-check. g-hat is the metric induced
  by the equivariant map x -> (theta -> X(phi_theta x)) of the region into L^2(S^1; R^3), where u becomes the
  restriction of the linear Killing field d/dtheta. Joint convexity of (g, V) -> tr(g^-1 V g^-1 V) gives, in vacuum,
  d_a(<g^{ab}> d_b F) >= 2 |Hess_{g-hat} chi|^2_{g-hat}. All these inequalities bound the non-symmetry from BELOW only.
- **G3 (vector area).** A(psi,t) := (1/2) oint X x X_theta dtheta satisfies d_t A = -2 pi <grad psi>, d_psi A = 2 pi <grad t>
  (ribbon formula). Isoperimetric: oint |u|^2 dtheta >= 2 |A|, equality iff the orbit is a uniformly traversed round
  circle. Force and torque balance of a flux torus read, for a QS field, int A d_t P dt = 0 and
  int (oint |X|^2 dX) d_t P dt = 0 over a period of t (because P depends on (psi, t) only).
- **G4 (integral identities tried; all vacuous or sign-indefinite).** Orbit averages of S(V, W) for invariant V, W
  vanish (trivial). Rellich identities for the Maxwell stress T with the invariant fields: T : grad u = 0,
  T : grad(B/|B|^2) = 0 (trivial). Null Lagrangians of v in V(B): int |S|^2 = (1/2) int |omega|^2 - oint II(u,u) and
  int omega.S omega = boundary term (no sign: S has eigenvalues (sigma, -sigma, 0)). The mean-configuration trick
  (two solutions X, X' with the same data: D = X' - X is a field on M = (X + X')/2 with S_D M_t = 0 exactly and
  div D = -(1/16) omega_D . S_D omega_D) has no convexity to feed on. Second derivatives in theta of Bochner's formula
  are theta-derivatives of identities. M20's hyperbolic convexity needs the sign of the forcing a_c, which is not
  available.
- **G5 (why R2 stops).** Every lower bound above is sharp exactly at symmetric solutions; a proof needs ONE upper
  bound on <|u|^2> (or on <g^{tt}>), i.e. an extremal characterisation of u or of psi. The quasisymmetric
  Grad-Shafranov equation (BKM) is variational in psi only for a GIVEN Killing u; for non-Killing u it carries the
  extra terms 2 S(u, grad psi) + C u.curl u. Flatness enters the kinematic identities only through integrability
  conditions that are five generations deep (certified real non-symmetric jets exist through stage 9: X3, X12), so no
  pointwise identity of order <= 8 can give the bound; an integral identity is not excluded by this, but none was
  found, in agreement with M4, M20, M23.
- **G6 (vacuum, R6).** A vacuum field with a flux torus T is the harmonic field of the domain bounded by T (unique up
  to scale): the problem is a Serrin-type overdetermined problem for the domain. F = |B|^2 is subharmonic,
  d_n F = 2 F II_T(b, b) on T. No moving-plane direction, no comparison principle for the (chi, psi) system.

- **G7 (the flux torus as a Cauchy surface, Lagrangian form; hand-derived, checked on chi = a phi + z only).** On one
  torus the data are X(theta, t) with (E1), (E2): two conditions on three functions (one free function of two
  variables: quasisymmetry on a single surface is flexible). With U = X_theta, V = X_t, N = U x V (= grad psi),
  (E3), (E4) give X_psi = N/|N|^2 + alpha U + beta V, alpha c + beta b = W. Then d_psi(E1) is ALGEBRAIC,
      (C1)  beta P_t = P_psi - X_tt.N/|N|^2          (so X_psi is fixed by the torus data and the function P_psi(t)),
  and d_psi(E2) is one scalar PDE on the torus (the first compatibility condition):
      (C2)  -(|N|^2/c) beta_t - (|U|^2 b_t/c) beta + |U|^2 W_t/c + U.d_t(N/|N|^2) + V.d_theta(N/|N|^2) = c'(psi).
  So the first-order neighbourhood of a flux torus is the DETERMINED system {(E1), (E2), (C2)} for X(theta, t) on T^2
  (unknown profiles b(t), P_psi(t), constants p', c'), characteristic along B; the higher psi-derivatives
  overdetermine it (M4's "5 equations for 4 Cauchy functions" is the next level). Whether {(E1), (E2), (C2)} has
  doubly periodic non-symmetric solutions is the cleanest open test of "global arguments on one flux torus"
  (spectral collocation + Newton with the symmetric solutions deflated). Not done here.

## 3. Work log

- Round 2 (R5). Newton form: with D := P_t d_psi - P_psi d_t (derivative along the level curves of P = p + b/2 in the
  orbit space), X_tt = grad P = DX x X_theta. In null coordinates zeta = X.nu0, zetabar, z of a fixed frame:
  zeta_tt = [zeta, z], zetabar_tt = [z, zetabar], z_tt = [zetabar, zeta]/2, [a,b] := Da D_w b - D_w a Db, D_w = w d/dw.
  `modes.py K` prints the mode equations from the top. Results by hand (to be written up):
  * Theorem P: u.e = 0 => zeta_tt = i Omega^2 zeta_theta (Omega^2 = D z), with (E1), (E2): zeta_theta = lambda(psi,t) zeta_t,
    then at most one non-zero Fourier mode: circles; Lemma R (P2) => axisymmetric.
  * finite K: top mode a = X_K, l = top mode of X_t null, l.a = 0; (E1), (E2), Newton mode 2K => the null direction nu0
    and e3 are constant (global leading frame); zeta has modes [-K, K-1].
  * K = 2: d = deg X_t, e = deg z_t. d = 1 or e = 0 => Theorem P. (d,e) = (2,1): case B (Z1, H2 != 0) and case A
    (Z1 = H2 = 0) both force B(theta,t) = L(theta) v(t) with v in a fixed space of dimension <= 2: planar field lines,
    impossible on an irrational torus. `k2_caseA.py`: the explicit case-A family in (psi, theta, P) coordinates also
    fails the remaining equations (b constant along lines).

- 16 Nov, round 1: read brief, report (rounds 2-4), HANDOFF, M20/M21/M23/M25/X24/X33 results, M4, P2 lemma_ellipse.
  Derived Section 1. Next: R5 at K = 2 (exact mode equations, sympy), then general K.

- Round 3. theorem.md written (Sections 0-5). Theorem P generalised to Theorem Q (planes and spheres) by a conformal
  argument: on the leaves u = lambda1 B_T + lambda2 nu x B_T with theta-independent lambda (first integrals + tangential
  Newton), so the projected orbit map is F(theta + Lambda(t)), F holomorphic, with pulled-back leaf metric depending on
  Im only: F = C exp(i a sigma). Identities of Steps 2-4 checked by hand on the general axisymmetric equilibrium
  (reduces to the R- and phi-components of (B.grad)B = grad P) and on chi = a phi + z with Q = z and Q = |x|.
  K = 2: all sub-cases end with planar or straight field lines (k2_check.py ALL OK). Section 2 (G0-G6) written.
- `torus_ode.py K N nstarts seed [planar_ok]`: Taylor jets in t of the per-torus system (E1), (E2), null coordinates,
  guards for exact degree K, minimal period, non-planarity (LM, float64). Positive control K = 1: 3/4 starts converge
  to non-planar solutions (max|eq| 2e-16). K = 2 and K = 3 runs: see result.md Section 5 and runs/torus_ode_*.txt.
- Not done / ideas: (1) general K by the mechanism of K = 2 (modes m > 2e of (E2) have static coefficients);
  for non-planar lines U = X_theta is determined by V = X_t: U = c V_t x (V x V_t)/|V x V_t|^2 + gam V x V_t,
  gam = -(V_t.V_theta + c V_tt.N)/det(V, V_t, V_tt), so finite degree needs the poles in w of this rational
  expression to cancel (zeros of |V x V_t|^2 and of det(V, V_t, V_tt) in C^*); (2) the Newton form as a jet engine
  for the stage-10 / 11 core; (3) u(|grad P|) = 0 => symmetric?
- Check of Theorem Q, Step 3, spherical case, by hand on the general axisymmetric equilibrium with R B_phi constant
  (u = R e_phi, Q = |x|, origin on the axis): both sides equal (R B_z - z B_R)(R P_z - z P_R)/rho^2, using only the
  three components of (B.grad)B = grad P. Planar case likewise (reduces to B_R P_R = B.grad(B_R^2 + B_phi^2)/2).
- G7 added (first compatibility condition (C2) on one torus in Lagrangian form), checked on chi = a phi + z.
- `run_torus.sh`: experiment chain K = 1, 2, 3 (LM, analytic Jacobian; logs runs/torus_ode_K*_*.txt).
- Round 4 (experiment, CLAIM level). `torus_ode.py` rewritten with an analytic Jacobian (self-test 9e-9); chain 1
  (`run_torus.sh`): K = 1 control 22/60 non-planar; K = 2: no non-planar jet (only straight-line jets, which fool the
  normalised-torsion guard through round-off); K = 3: one non-planar jet, harmonics zeta {-3, 1}, z {+-2}, and one with
  zeta {-3, -1}, z {+-1} (`torus_probe.py` prints the mode tables). Exact analysis: two-harmonic families
  zeta = conj(a) w^-p + b1 w^q, z = h w^m + c.c., p + q = 2m: (E1), (E2) <=> b1' a' + h'^2 = 0,
  q a' b1 + p b1' a + 2m h' h = 0, c const (1 free real function unless q = 0, where h/a is constant: planar).
  So my conjectured mechanism ("(E1), (E2) force planar lines for all K >= 2") was WRONG for K = 3; corrected in
  theorem.md Remark 2 and result.md. Lemma T: Newton's e3-equation z_tt = [zetabar, zeta]/2 has harmonics 0, +-(p+q)
  only, so H_{m,tt} = 0 (or H_{m,t} = 0 from (E1) if m = |p+q|), z bounded => H_{m,t} = 0 => Corollary Q1 => H_m = 0.
  Chain 2 (`run_torus2.sh`, rank guard 'rk'): see result.md Section 5.
- Pitfalls met: pkill -f with a pattern that also matches the calling shell (use a script file); cut/tail buffer
  output when redirected; scipy 'lm' with a finite-difference Jacobian counts iterations x (n+1) evaluations; JAX needs
  more than 2 GB of virtual memory (bad_alloc under ulimit -v), so the Jacobian was coded by hand.
- Chain 2 results (rank guard): K = 1: 15/40 non-planar; K = 2: 0/80 (best 1e-6); K = 3: 2/100, both the family
  zeta {-3, 1}, z {+-2} (Lemma T). Logs runs/torus_ode_K*_rk.txt. FINAL: result.md, theorem.md complete.

## RESUME HERE (if the lane is continued)
1. K = 3 exactly: classify the solutions of (E1), (E2) at fixed psi (19 functions of t; `modes.py 3`, `torus_ode.py`
   for numerical guidance), then exclude each family with Newton's equation as in Lemma T (supports of
   zeta_tt = [zeta, z], z_tt = [zetabar, zeta]/2 are sum sets). 2. The one-torus system {(E1), (E2), (C2)} of G7:
   spectral test for doubly periodic non-symmetric solutions. 3. Nothing is running; all logs are in runs/.
