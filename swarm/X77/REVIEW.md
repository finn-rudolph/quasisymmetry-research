Last updated 2026-12-03 by the referee of X77 (Claude Opus 5.5)

# X77 review: flatness in the bundle form; a torus-area criterion for the pressure problem

Refereed: `BRIEF.md` (with the user's widening), `BRIEF_NOTES.md`, `NOTES.md`, `result.md` and the eleven proof files
(`flux_tori.md`, `one_component.md`, `pressure_core.md`, `smooth_core.md`, `propagation.md`, `cauchy.md`,
`evolution.md`, `codazzi.md`, `pressure.md`, `shear.md`, `original_pair.md`), the three check scripts and their
outputs. All files cited by `result.md` are in git. The lane ran 105 min of its 4 h and stopped by itself; no cluster
request.

My scripts and logs are in `review/` (run with `swarm/sw run X77`, cores 4-7):
- `rerun_check_models.txt`, `rerun_check_flux.txt`, `rerun_check_flux_3d.txt`: the lane's three scripts rerun
  unchanged (1 s, 0.5 s, 4 s; ALL CHECKS PASSED, the same output as the committed `.txt` files apart from an
  appended timing line).
- `ref_fourier.py`, `ref_fourier.txt` (1.4 s, PASS): an independent derivation of the Fourier reduction of the
  shell theorem. The strain H = N^-1 sym nabla W^flat is built from Christoffel symbols (the lane used the Lie
  derivative formula), and the Codazzi defect is the general tensor nabla_u H_tk - nabla_t H_uk (the lane used its
  reduced equations (3)).
- `ref_ricci3d.py`, `ref_ricci3d.txt` (11 s, PASS): full three-dimensional Ricci tensors (my own Christoffel
  routine, 60-digit mpmath at random points) of the four sharpness models, with the free functions (mean shift e,
  amplitude, and for `pressure_core.md` the functions l, j) replaced by arbitrary ones where the lane's claim holds
  for every choice.
- `ref_models.py`, `ref_models.txt` (26 s, PASS): exact Ricci (sympy) for the Cauchy determinant of `cauchy.md` on
  X65's metric (9) with polynomial normal data, the evolution tube and the Codazzi shell.
- Citations read: Burby, Kallinikos, MacKay (`refs/quasisymmetry_mathematics.tex`, `thm:Lug` l. 457-516 and
  `thm:killingqs` l. 520-523); X76 `lane/result.md` Sections 4-5 and REVIEW verdicts 7-9; X65 REVIEW verdicts 5-7.

## Summary

The lane's central result is correct and new: **on the full-profile bundle of X76, if the circle action preserves
the area of every flux torus, the two flux-normal Codazzi equations force K to be Killing** (on tori with
F = g(B, K) != 0 and nonconstant |B|). For a Euclidean (flat) equilibrium this makes "K Killing" equivalent to one
scalar condition, K(|K|^2) = 0, equivalently (P' != 0) |J| constant along the K-orbits. This sharpens X76 Section 5
and Burby-Kallinikos-MacKay's `thm:killingqs` (Killing iff L_u u^flat = 0, two scalar conditions) to one condition
in flat space. The area condition itself is open, so neither (AX_p) nor (N) moves; the lane says so.

The main question of the brief (which curvature subsystems force the fibre loop constant) gets a mostly negative and
structural answer: no curvature-only forcing subsystem was found; with the Bianchi identities five suitable
components already imply full flatness (so there is no shortcut there either); several smaller subsystems have curved
non-Killing models. I found no mathematical error. The decisive statements are graded ACCEPTED or accepted in outline
below; the long tail of side results is graded CLAIM where I only read it.

## Verdicts

Notation: E = |B|^2, n = B/|B|, alpha = B^flat, F = alpha(K), nu the unit normal of a flux torus, U the unit
meridian of the torus perpendicular to K. Blocks relative to B: A = Ric(n,n) (Raychaudhuri), C = Ric(n, n^perp)
(2 components), D = traceless part of Ric on n^perp (2), R = scalar curvature, T = trace of Ric on n^perp.

### The pressure area criterion (decisive)

1. **Shell theorem** (`flux_tori.md` l. 5-10, proof l. 21-84). Hypotheses: a shell of regular compact flux tori,
   [K, B] = 0, L_K mu = L_B mu = 0, K a free circle action of period 2 pi, B and K spanning the tori, L_K alpha = 0,
   F a flux function; K preserves the induced area of every torus of the shell; Ric(nu, T) = 0 for every T tangent
   to the tori. Conclusion: L_K g = 0 on every torus with F != 0 on which |B| is nonconstant; for F = 0 the same if
   in addition the ambient sectional curvature of the torus tangent planes vanishes. **ACCEPTED.**
   - Evidence: I re-derived every step by hand: area preservation <=> K(|K|^2) = 0 <=> L_K q = 0 (frame B, K);
     K(N) = 0 from mu = N dI ^ vol_q; L_K L = -N^-1 sym nabla W^flat with W = [K, A] (the chart V = d_I with
     [K, V] = 0 makes (L_V g)|_TT = d_I q invariant); q(B, W) = 0, <W>_K = 0; in dimension two Ric(nu, .)|_T = 0 is
     the full Codazzi equation; K is an intrinsic isometry, so H = -L_K L is Codazzi; the mode equations (3) (I redid
     the Christoffel computation and checked which Ricci component each equation is: the first is Ric(nu, K), the
     second Ric(nu, U)); the scalar ODE w' = (3n - p - iM) w from the second; the imaginary part
     d' + (4n - 2p) d = 0 of the first, the periodicity argument c = 0, l' = 0, then N'' = 0, N, b, E constant; the
     F = 0 case with Gauss. `review/ref_fourier.py` confirms the mode algebra from an independent formulation:
     Im(circle equation) = (d' + (4n - 2p) d)/(k N), Re at l' = 0 is -L0 c N''/N^3, and the F = 0 circle equation
     is (l^3 w'/N)' = 0.
   - Scope: smooth; any metric (curved allowed); per torus it needs area preservation on a neighbourhood of the
     torus and (1) on the torus. No shear, axis or embedding hypothesis.
2. **Euclidean corollary** (`flux_tori.md` l. 12-19, `result.md` l. 3). For an embedded Euclidean full-profile
   equilibrium with F != 0 and |B| nonconstant on a dense set of tori: K Killing iff K preserves torus area iff
   K(|K|^2) = 0 iff (P' != 0) K(|J|^2) = 0 iff K(|grad p|^2) = 0, by K(|J|^2) = P'^2 K(|K|^2) and
   K(|grad p|^2) = P'^2 E K(|K|^2). **ACCEPTED** (follows from 1; the identities re-derived from J = -P'K - F'B,
   |grad Psi|^2 = E|K|^2 - F^2). The conditions are orbitwise.
3. **Sharpness of each flux-normal equation on shells** (`flux_tori.md` l. 86-111). Two analytic rank-two
   pressure shells (F = 1, P' != 0, closed magnetic lines, area-preserving non-Killing K), one satisfying only
   Ric(nu, K) = 0, the other only Ric(nu, U) = 0. **ACCEPTED.** I checked by hand the full system (alpha = b du + dt +
   e dI, d alpha = -P' i_K mu, N l b = 1, P' from the zero period of e), the mode equations, and that the mean part
   of L satisfies the retained equation for any e. `review/ref_ricci3d.py`: at 4 random points per case, with e = 0
   and with an arbitrary e(I, u), the retained component is < 1e-59 and the omitted one is O(0.1-0.4).
4. **The mixed pair without the area hypothesis** (`flux_tori.md` l. 113-120): a rank-one vacuum shell with totally
   geodesic tori, Ric(nu, T) = 0 and non-Killing K. **ACCEPTED** (read; L = 0, vol = dt dI dtheta, B^flat = alpha
   closed; curvedness by the lapse argument).
5. **One meridional equation on an analytic filled tube** (`one_component.md`). Hypotheses: real-analytic
   full-profile bundle over a disk with a free analytic circle action through a nondegenerate elliptic core,
   F != 0 on the core, the core not a geodesic (automatic for an embedded closed Euclidean curve), area preserved on
   every regular torus, Ric(nu, U) = 0 on the regular tori. Conclusion: K Killing. **Accepted in outline.**
   - Checked: formula (2) from M = (k^2 + 2d)/(klQ) with Q = c/(FN); the limit (3) from l_theta = r dl(0)(-sin, cos)
     + O(r^2), JN = jv, N = v/r; dl(0) != 0 iff the core has nonzero curvature (on the core (L_K g)(K, .) = 0, so
     nabla_K K = -grad(l^2)/2, and l is basic); the factor-out argument (an analytic r w with finite vanishing order
     has bounded d_theta log w on an arc, while (2)-(3) force |d_theta arg w| ~ 1/r).
   - The one point the text only sketches is that r q(W, U) is analytic on the polar cylinder. It holds: K is
     tangent to the tori and analytic, so K = phi d_theta + K^t d_t with phi analytic (division of
     x K^x + y K^y = 0), hence K and [K, .] do not raise the 1/r pole of A = V - N nu.
   - Missing for ACCEPTED: that bookkeeping written out. Not needed for Euclidean equilibria with |B| varying on
     dense tori (verdict 2 covers them); it matters when only the core curvature is available.
6. **Area excess on small tori** (`one_component.md` l. 46-55). A(I) = area_{<g>}(T_I)/area_g(T_I) - 1 >= 0 with
   equality iff |K| is constant on every K-orbit of T_I (Jensen on sqrt(E|K|^2 - F^2)); on an analytic filled tube
   A extends analytically in r, so an analytic non-Killing Euclidean full-profile equilibrium has A(I) > 0 for all
   small I > 0. **ACCEPTED** when |B| is nonconstant on a dense set of tori (A = 0 near the axis then gives Killing by
   verdict 2); otherwise it rests on verdict 5. No positive lower bound for the limit is claimed in pressure (X65
   gives one in vacuum).
7. **Analytic sharpness at a closed core** (`pressure_core.md`): an analytic, stellarator-symmetric, area-preserving
   non-Killing pressure tube (P'(0) = 5/2, F(0) = 1) with Ric(nu, K) = 0 on all regular tori, metric and connection
   matched to a Euclidean unit circle on the core. **Accepted in outline.** Checked by hand: the pressure equation
   reduces exactly to x L' = p(L) and d_r log j = g_1 l^4 (p(1) = 0, p'(1) = 1; the inversion gives an analytic L
   with L(0) = L'(0) = 1); (m w)' = -i w/l^2 and l/N = r constant on tori give the circle equation; g - g_0 = O(r^2).
   `review/ref_ricci3d.py` confirms Ric(nu, K) = 0 for arbitrary l(r, theta), j(r, theta) with this mode (as the
   argument predicts), with Ric(nu, U) != 0. Read only: the Banach-algebra Picard step for j and the parity of the
   whole construction. All magnetic lines close (advance exactly 2 pi).
8. **Smooth sharpness for the meridional equation** (`smooth_core.md`): a smooth (not analytic) filled pressure tube
   about a matched circle of radius R, rank two, area-preserving, Ric(nu, U) = 0, strain flat to all orders on the
   axis and nonzero on every regular torus. **ACCEPTED.** Checked by hand: d alpha = -P' i_K mu - F' i_B mu with
   P' = -R/(R^2 - 2I)^{3/2} (the zero mean of R/l^2 + P' l), the phase equation of (1), and that the background is
   the flat tubular metric. `review/ref_ricci3d.py` confirms Ric(nu, U) = 0 with arbitrary e and amplitude.

### The component map (relative to B)

9. **{A, R}: curved non-Killing vacuum tubes for every matched elliptic datum** (`cauchy.md`; item 3 of the brief's
   first test, now written out), the sheared variant (J(x) = -a^2 x - d x^3, rotation number T(r)/L strictly
   decreasing), and the pressure analogue (`pressure.md` first section). **Accepted in outline.**
   `review/ref_models.py` recomputes, from the full metric (9) with polynomial normal data and exact Ricci, at two
   core points: dRic(B,B)/dA_y = 0, dRic(B,B)/dC_y = 1/2, Ric(B,B) free of A_yy, C_yy, dR/dA_yy = (C^2 + w^2)/A^2,
   dR/dC_yy = -2C/A, so the prolonged determinant is -(C^2 + w^2)/(2A^2) != 0. The Cauchy-Kovalevskaya step, the
   gluing and the curvature witness (varying A_y by lambda phi(s), only delta A_sy = lambda survives at the marked
   point; I checked that C_xy is unchanged there because phi(s_*) = 0) were read. It extends [3ce08a68] from one to
   two scalar equations.
10. **{D}: the evolution tube** (`evolution.md` l. 1-61). g = N^2 ds^2 + N delta, N = e^f, f = l e^{-sL} q: D = 0,
    C != 0 on the core, h_F = -1, W = 4F^4 det(l, -lL) != 0, closed fibres, nonconstant core loop, central
    (resonant) return. **ACCEPTED** for the curvature and bundle structure (check_models.py with general f, my
    `ref_models.py` at three points; K f = 0, h_F re-derived by hand). The closure of the developed core on finite
    covers and its embeddedness (l. 63-123): **CLAIM** (read; plausible; not checked in detail).
11. **{C}: vacuum shell with nowhere-zero W** (`codazzi.md`). **ACCEPTED** (`ref_models.py`: both mixed components
    exactly zero at two points; K f = 0 by hand). No regular core (infinite transverse area toward the centre),
    resonant return; the lane says so.
12. **{C, D}: Bianchi reduction** (`propagation.md` (1)-(2)): Ric = lambda g + f alpha^2 and
    d rho = f d(E + 2p) + 2B(f) alpha; on a vacuum rank-two chart Ric = c g + h dchi^2 with c, h constants.
    **ACCEPTED** (re-derived: div(f alpha^2) = B(f) alpha + f d(p + E/2); coordinates (s, E, G)).
13. **{C, D} plus one scalar** (`propagation.md` (3)): any of rho = 0, R = 0, Ein(n, n) = 0 (kappa = 0, 2/3, 2) gives
    Ric = 0 where F BE != 0 on a dense set (vacuum rank two; pressure); T = 0 gives Ric = 0 where dE ^ dp != 0 and
    leaves f dchi^2 in vacuum. **ACCEPTED** (re-derived; the periodicity of Kf = c f with K-invariant c is the
    closed-fibre input).
14. **A = R = 0 and D = 0, i.e. Ric = alpha zeta + zeta alpha with zeta(B) = 0** (`propagation.md` l. 62-100): full
    flatness on a filled vacuum tube with nonconstant analytic rotation number; and with Ric(B, K) = 0 added (or
    Ric(K, K) = 0 when F != 0), full flatness on a filled regular elliptic tube, vacuum or pressure, by the Gronwall
    estimate for the absolute flux. **ACCEPTED** (re-derived:
    L_B zeta + i_V d alpha + (div V) alpha = 0, E div V = V(p), the straight-angle averaging, the flux bound
    Phi <= sup|V| area(T_I) -> 0).
15. **Hill return condition (4)** for {C, D} on pressure tori; **{A, R, C}**: NT is the real part of a holomorphic
    quadratic differential on each vacuum equipotential leaf, orthogonal to the traceless second fundamental form.
    **CLAIM** (read; standard computations, plausible).
16. **Pressure shells** (`pressure.md`): the umbilic F = 0 shell with C = 0 (ACCEPTED by hand: shape -f'/4 I,
    constant on leaves); the F != 0 shell with three sectional equations and the centred-ellipse obstruction, the
    cone with five of six curvature-operator entries zero (standard cone curvature), product rigidity and the cone
    pressure obstruction: **CLAIM**, incidental.

### Mechanisms with definiteness and closed fibres

17. **Zero optical shear** (`pressure.md` l. 90-118): on a full-profile shell with F != 0 and |B| varying on dense
    tori, (sym nabla_perp n)° = 0 and C = 0 force K Killing. **Accepted in outline.** I re-derived the structure of
    the optical identity Ric(n, .)_perp = -d_perp k + 2 Omega *a + (*d_perp Omega term): the k a terms cancel, which
    the argument needs; then two K-invariant covectors related by the Hodge star fix the transverse conformal class
    where d_perp k != 0, and L_B G = 2Hk G transports L_K G = 0 along B. Signs of the starred terms not checked (they
    do not matter).
18. **Closed-fibre index identity (6)-(7) and the noncentral-return sign criterion** (`propagation.md` l. 111-149).
    (6) (H^-1 H')' = -2NU: **ACCEPTED** (re-derived from the normal evolution of the shape operator and
    N' = N^2 theta). (7) is the second variation of a curve family in H^2 (curvature -1): **accepted in outline**.
    The geometric step "parallel Y collinear with V forces Y = 0 at noncentral return": **CLAIM** (read). Note the
    identity lives on the core: in a flat metric its source is the core value of (Hess_q N)°, low-order axis data
    of the type X63 already analysed ([db986b4a]); it does not reach levels >= 3 by itself.
19. **U = 0 forces umbilic slices; with C = 0, constant strength** (`shear.md` l. 1-19). **Accepted in outline**
    (read; the exponential-versus-quadratic growth argument and contracted Codazzi for umbilic slices checked).
    The invariant-shear test (l. 21-35): **CLAIM**.
20. **Umbilic classification** (`evolution.md` l. 125-147): umbilic + D = 0 on a regular elliptic rank-two vacuum
    tube gives Killing or the affine evolution type with central return and Ric(n, n) < 0 on the core. **CLAIM**
    (read; the Lie-algebra argument is plausible; not checked line by line).
21. **X65's original pair** (`original_pair.md`): the two equations Ric(B,B) = Ric(B,K) = 0 written in material
    coordinates and integrated over meridional disks; the boundary shear flux has no sign. **CLAIM** (exact identities
    not rechecked); it leaves the pair open, as the lane says.

## Errors and overstatements

No mathematical error found. Scope remarks:
- `result.md` l. 3 "The analytic pressure problem on a filled regular tube reduces to one scalar geometric
  condition": correct as "the conclusion K Killing is equivalent to one scalar condition"; the problem of proving
  that condition is untouched. The text says so two sentences later.
- `result.md` l. 48 and `NOTES.md` l. 5: "the proposed alternative that every proper subsystem has a curved
  non-Killing example is false". True (verdicts 13-14), but these subsystems are equivalent to full flatness, so the
  brief's conclusion for that branch stands in substance: a proof must still use (effectively) the whole flatness
  system or an extra hypothesis such as the area condition.
- `one_component.md` l. 40: the analyticity of r q(W, U) on the polar cylinder is asserted with a short reason; see
  verdict 5 for the missing step (true).
- `propagation.md` l. 147 ("Such data occur among X65's Euclidean-matched examples", noncentral return for
  near-planar axes) rests on X65's mean identity and limits; I did not recheck it; incidental.
- `evolution.md` l. 3 "On suitable finite longitudinal covers ... agree with those of an embedded closed Euclidean
  curve": CLAIM (verdict 10).

## Relation to the graph

The bundle form of X76 (verdicts 7-9 there) is not yet in the graph; the facts below rest on it.

- **Verdicts 1-4: new fact.** Proposed text:
  **"Torus-area criterion for the symmetry of a full-profile equilibrium (X77)"**, proved | ACCEPTED.
  On a shell of regular compact flux tori of the full-profile bundle (X76 Section 4: [K, B] = 0, K preserves mu and
  B^flat, K generates a free circle action of period 2 pi, F = g(B, K) is a flux function), suppose K preserves the
  induced area of every torus, equivalently K(|K|^2) = 0, and Ric(nu, T) = 0 for the unit normal nu of the tori and
  all tangent T (true for every flat metric). Then L_K g = 0 on every torus with F != 0 and |B| nonconstant; for
  F = 0 the same holds if the sectional curvature of the torus tangent planes also vanishes. Hence for a Euclidean
  full-profile equilibrium with F != 0 and |B| nonconstant on a dense set of tori: K is Killing iff K(|K|^2) = 0 iff
  (P' != 0) |J| is constant along every K-orbit (K(|J|^2) = P'^2 K(|K|^2)). It sharpens X76 Section 5 ("K(|K|^2) =
  K(g(K, Y)) = 0 suffices") and Burby-Kallinikos-MacKay `thm:killingqs` (Killing iff L_u u^flat = 0): in flat space
  the (K, K)-entry of the strain controls the (K, grad Psi)-entry. Sharp: each of the two flux-normal components
  alone admits analytic rank-two non-Killing area-preserving pressure shells (F = 1), and without the area
  hypothesis the pair admits a rank-one vacuum shell. Evidence: X77 `flux_tori.md`; X77 REVIEW verdicts 1-4;
  `swarm/X77/review/ref_fourier.py`, `swarm/X77/review/ref_ricci3d.py`. Notes: the area condition is open; it is
  the scalar target for the conclusion of Theorem A_p [190c9e49] on regular shells.
  Place it under Q4 Pressure [4b61b244], referenced from [190c9e49] and [5120c321] (as an alternative target, not a
  part).
- **Verdicts 5-8: new fact or evidence lines on the same fact.** Proposed text: "On an analytic filled tube with a
  free analytic circle action through a nondegenerate elliptic core, F != 0 on the core and nongeodesic core, area
  preservation and the single meridional equation Ric(grad Psi, grad Psi x K) = 0 force K Killing (accepted in
  outline, X77 `one_component.md`, REVIEW verdict 5). Sharp in both directions: the circle component alone admits an
  analytic stellarator-symmetric pressure tube matched to a Euclidean unit circle (verdict 7), and smoothness is not
  enough (a smooth matched tube with strain flat on the axis, verdict 8). Consequently an analytic non-Killing
  Euclidean full-profile counterexample with F(0) != 0 has A(I) > 0 on all small tori (verdict 6, ACCEPTED)."
- **Verdict 9: new evidence for [3ce08a68]** (or a sibling fact). Proposed evidence line: "[proved | accepted in
  outline] Two scalar equations are not enough either (X77 `cauchy.md`, REVIEW verdict 9): for every analytic
  elliptic level-2 datum on a closed embedded Euclidean curve there are positive-definite analytic tubes with the
  full vacuum structure, Ric(B, B) = 0 and R = 0, matched metric and connection on the core, nonconstant core loop
  and nonzero mixed Ricci at a chosen core point; also with magnetic shear (rotation number strictly monotone), and in
  the pressure bundle with arbitrary analytic profiles, P'(0) != 0 (X77 `pressure.md`). Exact: the prolonged
  determinant -(C^2 + w^2)/(2A^2) (`swarm/X77/review/ref_models.py`)." Its open note (X65 open question 4) should
  now read: the pair {Ric(B,B), Ric(B,K)} is still open (X77 `original_pair.md` gives identities only).
- **Verdicts 12-14: new fact** (a tool): **"Bianchi reductions of the flatness system in the bundle form (X77)"**,
  proved | ACCEPTED. With C, D the mixed and traceless transverse blocks relative to B: C = D = 0 iff Ric = lambda g
  + f alpha^2, and then d rho = f d(|B|^2 + 2p) + 2B(f) alpha (rho = Ric(n, n)); on a vacuum rank-two chart
  Ric = c g + h dchi^2 with c, h constants. C = D = 0 and one of Ric(n,n) = 0, R = 0, Ein(n,n) = 0 give Ric = 0 where
  F B(|B|^2) != 0 on a dense set (vacuum and pressure); C = D = 0 and tr_{n^perp} Ric = 0 give Ric = 0 where
  dp ^ d|B|^2 != 0. On a filled regular elliptic tube, Ric(n,n) = R = 0, D = 0 and Ric(B, K) = 0 give Ric = 0 (vacuum
  or pressure; absolute flux and Gronwall); in vacuum Ric(B, K) can be replaced by a nonconstant analytic rotation
  number. These are implications between curvature equations only; they do not make the loop constant.
- **Verdicts 10, 11, 16: evidence for a component-map note** on [2f15dd88] (Notes): "curved non-Killing models exist
  for {Ric(B,B), R} (all matched elliptic data), for D (a matched elliptic tube with resonant return; embedding on
  finite covers CLAIM) and for C (a shell with W nowhere zero, no regular core); open: {C, D} (realization of
  c g + h dchi^2), the pairs {A, C}, {A, D}, {R, C}, {R, D} and X65's pair."
- **Verdicts 17-21:** CLAIM or tools; not to enter as facts. Verdict 17 can be a note on the new area fact: "a
  non-Killing Euclidean counterexample on the full-profile branch must also have nonzero optical shear somewhere".
- Nothing in the graph is contradicted. X65 REVIEW verdict 5 called the constant-speed class "not natural" in vacuum;
  in pressure verdict 2 shows that this class is exactly the Killing class of a flat metric. No change to the vacuum
  statement is needed.

## Open questions

1. **The area condition with pressure.** On the full-profile branch with P' != 0, does flatness (with positivity,
   closed fibres and a filled elliptic tube) force K(|K|^2) = 0, i.e. A(I) = 0? This is now equivalent to the
   conclusion of Theorem A_p on regular shells.
2. **The other half of the strain.** Does flatness together with (L_K g)(K, grad Psi) = 0 (the off-diagonal entry of
   `thm:Lug`) force K Killing? By verdict 1, in flat space the diagonal entry K(|K|^2) = 0 forces the off-diagonal
   one to vanish; the converse is not known.
3. **A formal version of verdict 5.** The 1/r-phase argument looks order by order: does area preservation to all
   orders plus the formal meridional equation force the formal strain to vanish? If yes, the area condition becomes
   a jet statement at the axis that could be tested on (AX_p)'s stage-L solutions.
4. **{C, D} in vacuum:** are there non-Killing QS metrics with Ric = c g + h dchi^2, (c, h) != 0, closed fibres and a
   regular elliptic core?
5. **The pairs {A, C}, {A, D}, {R, C}, {R, D}** and X65's pair {Ric(B,B), Ric(B,K)} at a closed elliptic core.
6. **Sign of the Hessian work in (7)** for a flat metric at noncentral return: is the integral of the phase
   derivative of (Hess_q N)° against Y signed?

## What it answers

- The brief's main question, "which curvature subsystem with definiteness forces d_t z = 0": not answered in the
  sought form. No curvature-only forcing subsystem was found. The lane mapped the subsystems: the scalar pair {A, R},
  {D} and {C} have curved non-Killing models (the latter two with resonant return or no core); {C, D} plus one
  scalar, and {A, R, D} plus Ric(B, K) on a filled tube, are equivalent to full flatness. So the brief's alternative
  "every proper subsystem has a curved model" is false, but in a way that leaves no shortcut: what forces flatness
  does not yet force the loop.
- What it does answer is a different, useful question: with **one extra scalar hypothesis**, area preservation,
  the two flux-normal Codazzi equations force the loop constant. The productive frame is the flux-normal one
  (nu, U, K), not the magnetic one (n, n^perp) of the brief: the same component count gives forcing in one frame and
  curved models in the other.
- Premise check: the brief asked what the project needed (a shortcut past (R5) through the bundle form) and set the
  right exclusions (no axis jets). The lane respected them; (7) is evaluated on the core but uses no hierarchy.
- For (AX_p): the conclusion of Theorem A_p (u_o = a(p) K, K Killing) holds on regular shells of a Euclidean
  full-profile equilibrium iff |J| is constant along the K-orbits. (AX_p) itself is untouched.
- For (N): nothing new beyond X65. In vacuum X65 already shows that a non-Killing (N)-germ has a strictly positive
  limiting area excess, so the area route cannot help (N) unless that excess is shown to vanish, which is (N).
- Remaining counterexample set, as stated by the lane (`result.md` l. 50-65), is correct for its scope: within the
  analytic filled full-profile branch with F(0) != 0, a non-Killing Euclidean counterexample has A(I) > 0 on all
  small tori, K(|J|^2) not identically zero and nonzero optical shear somewhere; outside the bundle form:
  isodynamic accumulations, closed-line plateaus with X76's two-term one-form, (W)-only fields, degenerate axes.

## Tools and techniques

- **Flux-normal Fourier analysis of the shift.** With q and N invariant, all fibre dependence of g sits in the shift
  variation W = [K, A] perpendicular to B; the Codazzi equations of the tori become, per Fourier mode, one complex
  first-order ODE (meridional) and one compatibility equation (circle) whose imaginary part is real and periodic.
  It uses the closed fibres and the Codazzi equations together to kill modes, which the earlier attempts (M126's
  list, [3ce08a68], [dbf359bd]) did not. It should be reused for open question 1: write the Gauss equation of the
  tori and the normal-normal Ricci component for the mode decomposition of q's (K, K) entry.
- **The 1/r phase at a curved core.** At a nongeodesic core the meridional equation forces an angular phase speed
  ~ 1/r for any nonzero mode, which analytic functions cannot sustain. A transferable obstruction for analytic
  objects near a closed axis that uses only the core's first-order geometry.
- **Bianchi propagation with closed-fibre periodicity** (verdicts 12-14): reduces counting of curvature equations to
  five; cheap to apply to any future subsystem.
- The hyperbolic index identity (7) is a clean form of second variation for the fibre loop in H^2, but at the core
  it is low-order data (X63's setting); not recommended for development alone.

## Important

- No graph fact is shown wrong.
- The torus-area criterion (verdicts 1-2, ACCEPTED) should enter the graph now, under Q4 Pressure, with a pointer
  from Theorem A_p [190c9e49]: it is the first reformulation of A_p's conclusion that is a single scalar condition on
  actual (not formal) equilibria. It needs X76's bundle form in the graph (X76 REVIEW, Relation to the graph).

## Next steps

1. **Lane: the pressure area condition** (open question 1). Start from verdict 1's frame: derive the equations the
   flux-normal Gauss equation and the remaining Ricci components impose on the mode decomposition of K(|K|^2) and on
   A(I); an argument must fail on the curved non-Killing models of verdicts 9-11 (they do not preserve area) and
   hold on tokamak seeds. This is the lane's
   own first recommendation (`result.md` l. 79); one to two analyst-days, no cluster. Highest expected value of the
   follow-ups, still moderate.
2. **Short lane: open questions 2 and 3.** Whether the off-diagonal strain alone is also a criterion, and whether the
   one-component argument is formal. If 3 holds, add "K(|K|^2) = 0 at stage L" as a cheap diagnostic on existing
   stage-L pressure solutions (does every non-Killing stage solution violate it at a fixed low order?).
3. **Not recommended:** more curved-model constructions for small subsystems (the map is informative but each new
   model only confirms that subsystems short of flatness do not force the loop), and development of (7) alone.
