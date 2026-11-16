# M28 NOTES (a new route for the general case)

**STATUS (16 Nov, round 2):** routes assessed (Section 1). R5 gives results (hand proofs, being written in theorem.md
and machine-checked): (i) Newton form X_tt = DX x X_theta of the normal form; (ii) Theorem P: u perpendicular to a
fixed direction e => axisymmetric (no finite-mode assumption); (iii) finite trigonometric degree K: a global fixed
leading frame; K <= 2 => axisymmetric (K = 2 impossible). General K open. R2: no reverse inequality found.

**RESUME HERE:** Section 3 (work log) says what is running / next. Scripts: `swarm/M28/*.py`, run with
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

(to be filled as they are verified)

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
