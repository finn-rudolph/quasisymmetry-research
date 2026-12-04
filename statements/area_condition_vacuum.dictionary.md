Last updated 2026-12-04 by the brief writer of M139 and X80 (Claude Opus 5.5)

# Dictionary for `area_condition_vacuum.md`

## What it states

The vacuum form of the area condition, P1 of `rounds/R16/STRATEGY.md` ("in vacuum first"):
- Question A is the vacuum analogue of [5c4e1065] (the area condition with pressure; X77 REVIEW, open question 1 and
  Next steps 1). No graph fact states the vacuum form yet.
- Question B is the vacuum analogue of [2f603818] (does the off-diagonal strain alone force Killing; X77 REVIEW, open
  question 2), posed on the same filled tube (the graph poses it on a shell; a proof on the filled tube is weaker).
- With the torus-area criterion [6628b8e7] (any metric with Ric(nu, T) = 0, so every flat one), a yes to A makes u
  Killing on the tube; this is the strategy's statement (S) in vacuum (STRATEGY Sec. 2.1).

## Form chosen

- **Flat, not Euclidean.** The problem says "flatness" (as [5c4e1065] and (S) do), so holonomy around the core is
  allowed. This matters in vacuum:
  - Euclidean case: a yes to A on a tube in R^3 gives u Killing ([6628b8e7]), hence a rotation (the orbit Gamma is
    closed and curved), hence no elliptic extremum of psi (KNOWN_THEOREMS Sec. 3). So for tubes in R^3, A is
    equivalent to (N) with W != 0 [2f15dd88]; X65's (8) even gives a strictly positive limiting area excess for every
    such tube (`swarm/X65/lane/result.md`, "A strict area inequality").
  - Flat case: Killing examples exist (statement item 7; checked below), so A asks whether they are the only ones.
    A yes to A makes every analytic flat elliptic tube with W != 0 Killing, hence its core a helix (constant
    curvature and torsion; W != 0 forces curvature != 0). At the core this is the analytic all-level form of the
    conclusion of (R5) [4033d044] ("(R5) holds iff every solution of levels <= 5 has constant curvature",
    [90f798f4]).
- **W != 0 on Gamma** added: the strategy states P1 in vacuum on W != 0, where the planar data (h, w) are explicit.
  Rank one is then excluded near Gamma, and |B| is nonconstant on every flux torus near Gamma (F constant on a torus
  forces G = 0 there and W = 0), so [6628b8e7] applies on every torus near Gamma.
- **Closed fibres** kept as a hypothesis, as the problem lists it; near a nondegenerate elliptic axis it follows
  from [cd3e43ce] and X76 (the action is free, |M| = 1).
- Everything real-analytic: for flat g, B and chi are analytic in Euclidean charts; a C^1 normalised witness is then
  analytic where W is not the zero germ ([e3a277c0]).

## Conventions, mapped to the graph

- u is the normalised witness of KNOWN_THEOREMS (vacuum: div u = 0, [u, B] = 0, u.B = 1). The bundle form
  [bfb4fc4c] in vacuum: K = (2 pi/T) u with T the common period of the u-orbits near Gamma (the chi-period of
  Gamma), fibre angle t = 2 pi chi/T, F_bundle = g(B, K) = 2 pi/T constant, P' = 0, B^flat = d chi. The
  statement's F = |B|^2 is the graph's F (KNOWN_THEOREMS Conventions), not the bundle form's F = g(B, K).
- K(|K|^2) = 0 <=> u(|u|^2) = 0 (K is a constant multiple of u). Area excess A(I) = 0 on every torus <=> u(|u|^2) = 0
  (Jensen; X77 REVIEW verdict 6; X65's P = F|u|^2 - 1 = |grad psi|^2).
- psi: d psi = mu(B, u, .) is the graph's B x u = grad psi up to sign. Elliptic <=> h_F < 0 at the core (with
  |B| = 1 there), as in `N_closed_axis.md`.
- (L_u g)(u, grad psi) is [2f603818]'s (L_K g)(K, grad Psi) up to a positive constant.

## Checks (scripts in `swarm/M139/brief/`; run with `swarm/sw run M139 <script>`)

- `chart_check.py` (exact, sympy, general functions; 2 s; ALL PASS, `chart_check.txt`): the statement's
  definitions against the vacuum bundle chart (chi, F, G) of STRATEGY Sec. 2.1 and X65's (9): inverse metric with
  first row (F, G, h(F, G)) and determinant w^2, two free entries: |B|^2 = F, B(F) = G, B(G) = h, g(u, B) = 1,
  [u, B] = 0, div u = 0, div B = w (d_F(G/w) + d_G(h/w)), W = w, mu(B, u, .) = (h dF - G dG)/w (closed iff div B = 0),
  Hessian of psi at the core (1/w0) diag(h_F, -1), the induced torus metric
  lam dchi^2 + 2(1 - F lam) dchi dtau + F(F lam - 1) dtau^2 (STRATEGY P1, by hand there), area density
  sqrt(F lam - 1), u(|u|^2) = d_chi lam. Also the shell chart (chi, tau, psi) used in M139's angle: inverse metric
  [[F, 1, 0], [1, (lam + b^2)/(F lam - 1), b], [0, b, F lam - 1]], det 1, g_chichi = lam, all witness identities,
  positivity <=> F > 0 and F lam > 1.
- `helical_check.py` (exact in Q[rho], truncated Taylor polynomials; under 1 s; ALL PASS, `helical_check.txt`): the
  Killing example of item 7, the helically symmetric harmonic field of M126's referee test
  (`swarm/M126/review/A_hierarchy/helical.py`, the project's engine for this check; its log gives
  h_F = 3 rho (75 rho - 128)/400 and w0 = 432 rho/625). From the statement's definitions: chi harmonic at the base
  point, g(u, B) = 1 for u = (4/5)(d_z + d_phi), B = u = the unit helix tangent there, W = 432 rho/625, and the
  normal Hessian of psi is diag((75 rho - 128)/100, -3 rho/4) with determinant -h_F, so the axis is elliptic iff
  0 < rho < 128/75. The member regular on the z-axis, U = I_1(r)/I_1(3/4), has rho = 1.5166 (h_F = -0.162,
  W = 1.048): an elliptic helical axis with W != 0. In R^3/(z -> z + 2 pi) the helix closes after one turn, every
  u-orbit is closed with one period, and u is Killing: items 1-7 hold with trivial linear holonomy and a translation
  as holonomy. So the flat question is not vacuous.
- Not a finite-stage statement: there are no stage-L conditions to compare with `qslib`'s jet engine.
