# M28 result: routes for the general case; what the Newton form gives

16 Nov 2026. **No non-symmetric field and no non-existence theorem for the general case.** The lane assessed six
routes (Section 1), proved five statements about restricted classes of fields with one new tool (Section 2,
`theorem.md`), and documents why the global-identity route stops (Section 3). Everything proved concerns actual
analytic fields on compact tori, not jets; all of it is about RESTRICTED classes. Finite jets and formal solutions are
not used anywhere.

## 1. Routes assessed (details: NOTES.md Section 1)

| Route | Verdict | Decisive reason |
|---|---|---|
| R1a restriction to the magnetic axis (near-axis tower) | not pursued | vacuum only (with pressure closed axes pass order 3: M23); needs the tower X^k(Xi-hat), k ~ 15, of M23's 7-number flow; evidence-level at best here |
| R1b restriction to a closed u-orbit | dead as a shortcut | the ODE along the orbit is the recentring flow of the unknown finite-dimensional solution variety: same algebraic core |
| R1c curves forced by topology (extrema of |B| on a torus, G = 0) | dead | a germ at G = 0 is a germ at nearby points of U; no parity to decouple the transverse jets (M25's mechanism) |
| R2 global identities on a torus / on the orbit space | no identity found | every kinematic inequality bounds the non-symmetry from below (Section 3); flatness enters only five generations deep |
| R3 exterior differential systems | dead as a shortcut | finite type after two generations (M21, X24): Cartan-Kaehler = torsion of a Frobenius system = the same core |
| R4 special strata / construction | dead | a solution on tori is rank two and non-umbilic on an open dense set (X10, X23): it passes through the overdetermined stratum |
| R5 Fourier modes in the u-time (new) | **results** | Section 2 |
| R6 vacuum as a Serrin-type overdetermined problem (new) | no traction | no direction for moving planes, no comparison principle for (chi, psi); Rellich identities with invariant fields are trivial |

## 2. What is proved (LEMMA level: complete hand proofs in `theorem.md`; algebra machine-checked)

Hypotheses throughout: real-analytic quasisymmetric equilibrium in the normal form (vacuum and force-free included),
C = u.B != 0, |B| not constant along field lines, compact embedded flux tori; (D) = a dense set of tori carries a
dense field line.

1. **Lemma N (Newton form).** In the adapted coordinates (psi, theta, t) the whole system is: unit Jacobian and
   X_tt = grad P = DX x X_theta, P = p + |B|^2/2 a function of (psi, t), D = P_t d_psi - P_psi d_t. Field lines are
   Newtonian trajectories in the potential -P; quasisymmetry = "P along the trajectories of a surface is one function
   of t". In null coordinates of a fixed frame the equations are Poisson brackets on the level surfaces of P.
2. **Theorem Q.** If the symmetry orbits lie in planes perpendicular to a fixed direction e (u.e = 0), or on spheres
   about a fixed point x0 (u.(x - x0) = 0; with (D)), then the equilibrium is axisymmetric. Without u:
   det(grad p, grad|B|, e) = 0, resp. det(grad p, grad|B|, x - x0) = 0. No assumption on Fourier modes. Mechanism: on the
   leaves |B_T| and the angle between u and B_T are constant along u (first integrals + the tangential part of Newton's
   equation), so the projected orbit map is a holomorphic function of theta + Lambda(t) whose pulled-back leaf metric
   depends on one variable: a one-parameter group of rotations; then P2's Lemma R.
   **Corollary Q1.** If B.e is constant along the symmetry orbits for a fixed e (with (D)): axisymmetric.
3. **Lemma F.** If the symmetry orbits are trigonometric curves of degree K in the u-time (finitely many harmonics),
   there is a constant frame (nu0, e3) such that the top harmonic of B along the orbits is a null vector parallel to
   nu0 and the top harmonic of X lies in span(nu0, e3): along every complexified u-orbit the direction of B tends
   to one and the same point of the absolute conic at infinity.
4. **Theorem K2.** With (D): symmetry orbits of trigonometric degree K <= 2 imply axisymmetry; exact degree 2 is
   impossible (it would force planar field lines). K = 1 is P2's Lemma E, reproved independently.
5. **Lemma T.** With (D): no equilibrium has, in a fixed frame, x + iy with two harmonics and z with the harmonics
   0, +-m (m >= 1, non-trivial) along the symmetry orbits. (The vertical component of Newton's equation has no
   harmonic m on its right-hand side.) These are the non-planar one-torus solutions found numerically for K = 3.

Checks: `k2_check.py` (all reductions of Theorem K2, the mode formulas, the null-coordinate algebra: ALL OK),
`k2_caseA.py` (an independent exact elimination of the last K = 2 family), `modes.py` (mode equations for any K);
the identities of Theorem Q verified by hand on the general axisymmetric equilibrium (NOTES work log).

## 3. Why the global-identity route stops (NOTES.md Section 2, G1-G6)

New exact structures: the two orbit-averaged invariant metrics <g> >= <g^-1>^-1 (equality iff Killing; <g> is induced
by an equivariant embedding into L^2(S^1; R^3)); the vector area of the u-orbits as a potential for <grad psi>,
<grad t>, with the isoperimetric inequality oint |u|^2 >= 2 |A| (equality iff uniformly traversed circles); the
Jacobi equation E_tt = Hess P E for the invariant frame. Every inequality obtained is a LOWER bound on the
non-symmetry, sharp at symmetric solutions. A proof needs one upper bound, i.e. an extremal characterisation of u or
psi; none exists for non-Killing u (the quasisymmetric Grad-Shafranov equation is not variational then), and flatness
enters the kinematic identities only through the stage-10 / 11 integrability conditions. This agrees with M4, M20 and
M23 and adds the reason.

## 4. Conjectured / open

- **Conjecture (finite degree).** Symmetry orbits with finitely many harmonics (any K) force axisymmetry. Proved for
  K <= 2 (Theorem K2), for every K when B.e3 is constant on the orbits (Corollary Q1), and for the two-harmonic
  families of Lemma T. The proof of K = 2 works on ONE torus ((E1), (E2) force planar field lines); this mechanism
  fails for K = 3 (Section 5), where Newton's equation is needed. A proof for all K would need a classification of
  the per-torus solutions (or a Newton-polygon induction on the harmonics using zeta_tt = [zeta, z], z_tt = [zetabar,
  zeta]/2, whose supports are sum sets).
- Theorem Q for smooth non-analytic fields; other u-invariant foliations (the method needs totally umbilic parallel
  leaves).
- The general case (infinitely many harmonics, far from symmetry) is untouched by these results: none of them uses the
  integrability conditions.

## 5. Numerical experiment (CLAIM, float64): `torus_ode.py`, `torus_probe.py`

Taylor jets of degree 7 in t of the per-torus system (E1), (E2) at fixed psi, in the leading frame of Lemma F;
Levenberg-Marquardt with an analytic Jacobian from random starts; guards: exact degree K, a harmonic with index not
divisible by K (minimal period), size 1, c = 1, and a non-planarity guard. "Converged" = all residuals < 1e-10.
Finite jets in t are not solutions; a failed search is weak evidence.

Chain 1 (guard: normalised torsion >= 0.05 at one point; `run_torus.sh`, logs `runs/torus_ode_K*_np.txt`,
`*_planar_ok.txt`):
- K = 1 (control): 22/60 starts converge (residual 1e-16) to non-planar jets; the harmonics of B span exactly 3 real
  dimensions.
- K = 2: 9/80 converge, all with a ONE-dimensional span (straight field lines; they pass the torsion guard through
  round-off only); with planarity allowed 11/30, all planar. No non-planar K = 2 jet, in agreement with Theorem K2.
- K = 3: 4/80 converge: three straight-line jets and one NON-PLANAR jet (residual 6e-15) with harmonics zeta {-3, 1},
  z {+-2}; with planarity allowed 3/30: two straight-line jets and one with harmonics zeta {-3, -1}, z {+-1}.

Analysis (exact, by hand). For zeta = conj(a) w^-p + b1 w^q, z = h w^m + c.c. with p + q = 2m, the system (E1), (E2) is
b1' a' + h'^2 = 0, q a' b1 + p b1' a + 2m h' h = 0 and "c constant": 5 real ODEs for 6 real functions of t. For
(p, q, m) = (2, 0, 1) (the K = 2 case A) they force h/a constant, hence planar field lines; for (3, 1, 2) and (3, -1, 1)
they do not. So the one-torus mechanism of Theorem K2 stops at K = 2. Lemma T (theorem.md Section 4b) excludes every
such two-harmonic family by the e3-component of Newton's equation.

Chain 2 (rank guard: third singular value of the Taylor matrix of the harmonics of B >= 0.05 of the first;
`run_torus2.sh`, logs `runs/torus_ode_K*_rk.txt`): K = 1 (control): 15/40 starts converge to non-planar
jets. K = 2: 0/80 (best residual + guard 1e-6): no non-planar jet, as Theorem K2 says. K = 3: 2/100 converge, both
non-planar and both with harmonics zeta {-3, 1}, z {+-2}, i.e. the family (p, q, m) = (3, 1, 2) of Lemma T; no other
type of non-planar K = 3 jet was found (evidence only: 100 starts, degree 7 in t).

## 6. Most promising next steps

1. The finite-degree conjecture: K = 3 exactly (classify the solutions of the ODE system (E1), (E2) at fixed psi,
   19 functions of t, then Lemma T-type support arguments with Newton's equation); for all K a Newton-polygon
   induction on the harmonics.
2. The flux torus as a Cauchy surface in the Lagrangian form (NOTES G7): the first-order neighbourhood of a torus is
   the determined system {(E1), (E2), (C2)} for X(theta, t) on T^2, with (C2) explicit. Decide numerically (spectral
   collocation, symmetric solutions deflated) whether it has doubly periodic non-symmetric solutions: "no" would be a
   rigidity statement on ONE torus (then prove it: the system is a transport system along B with dense
   characteristics); "yes" kills every argument that uses only one torus and its first neighbourhood.
2b. The Newton form as a jet engine (untested): det DX = 1 and "X_tt.dX is closed and annihilates d_theta" has no
   profile functions and is at most cubic; it may give a smaller model of the stage-10 / 11 core.
3. One-condition theorems by the conformal method of Theorem Q on the natural leaves (level sets of P): they need the
   u-invariance of |grad P| and of the angle between u and B_T; decide whether u(|grad P|) = 0 alone forces symmetry.
4. R1a: M23's vacuum third-order flow by Taylor arithmetic along the flow (exact ranks of the tower at random rational
   points), if a vacuum-only statement is wanted.

## Files (swarm/M28/)
`theorem.md` (Lemma N, Theorem Q, Corollary Q1, Lemma F, Theorem K2, Lemma T), `NOTES.md` (route assessment, exact
global structures G0-G7, work log), `modes.py`, `k2_check.py`, `k2_caseA.py`, `torus_ode.py`, `torus_probe.py`,
`run_torus.sh`, `run_torus2.sh`, logs in `runs/`.
