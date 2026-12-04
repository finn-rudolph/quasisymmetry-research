Last updated 2026-12-04 by the brief writer of M139 and X80 (Claude Opus 5.5)

# M139: brief notes (for the user and the referee)

One statement serves M139 and X80: `statements/area_condition_vacuum.md` (dictionary:
`statements/area_condition_vacuum.dictionary.md`). M139's brief adds KNOWN_THEOREMS, X77's result with its tables
(referee grades added, file pointers removed) and the strategy's first step for P1; X80's adds KNOWN_THEOREMS only.

- **Closest earlier work:**
  - X77 (`swarm/X77/result.md`, `REVIEW.md`): the torus-area criterion [6628b8e7] (area preservation + the two
    flux-normal Codazzi equations force Killing, any metric); the component map; open questions 1-2 are this
    problem's [5c4e1065] and [2f603818] (with pressure); its "ideas not pursued" is P1's first step. Its "original
    pair" identities have a boundary shear flux of no sign (verdict 21); the sign of the Hessian work in (7) is open
    (REVIEW open question 6).
  - X65 (`swarm/X65/lane/result.md`, "A strict area inequality"): for every QS vacuum germ along a closed embedded
    elliptic axis the limiting area excess is > 0; the curved model (9).
  - X76: the bundle form [bfb4fc4c]. M126, X73, M132, M136: the near-axis levels and (R5) [4033d044] (the core limit of
    this problem, below).
- **What is new in the problem:** nothing as a problem; the formulation and angle are new.
  - For tubes in R^3, a yes to A is (N) with W != 0 [2f15dd88]: A + [6628b8e7] give u Killing, a closed curved orbit
    makes it a rotation, and an axisymmetric vacuum field has no elliptic axis. X65's (8) already shows the area
    excess is > 0 at the core of every such tube, so in R^3 the area condition can only hold vacuously.
  - The statement takes "flatness" literally (holonomy allowed). Then Killing examples exist (helical, checked below),
    and A says that every analytic flat elliptic tube with W != 0 is Killing, so its core is a helix: the analytic
    all-level form of (R5)'s conclusion (constant curvature, [90f798f4]). The (N) results that use closure in R^3
    (spherical, planar, near-circle axes) do not transfer; the jet-local ones ([07a01a20]) do.
  - Question B (vacuum [2f603818]) is posed on the same filled tube; a yes to A gives a yes to B.
- **First test** (`swarm/M139/brief/`, exact, internally checked, unrefereed; 2 s and under 1 s):
  - `chart_check.py`: the statement's definitions agree with the vacuum bundle chart (chi, F, G) of STRATEGY Sec. 2.1
    and X65's (9) (first row (F, G, h), det w^2, div B, W = w, d psi, Hess psi at the core = diag(h_F, -1)/w0), with
    the strategy's torus metric lam dchi^2 + 2(1 - F lam) dchi dtau + F(F lam - 1) dtau^2 (area density
    sqrt(F lam - 1), u(|u|^2) = d_chi lam), and with the shell chart (chi, tau, psi) of M139's angle (unknowns lam, b;
    det 1; positivity iff F lam > 1).
  - `helical_check.py`: the statement's hypotheses hold, from its own definitions, on the helically symmetric harmonic
    fields of M126's referee test (the project's engine for this): W = 432 rho/625 and det Hess_N psi = -h_F with
    h_F = 3 rho (75 rho - 128)/400, both as in that test's log. The member regular on the z-axis, U = I_1, has
    rho = 1.5166, h_F = -0.162: an elliptic helical axis with W != 0; in R^3/(z -> z + 2 pi) it is a flat QS vacuum
    tube with u Killing. So the flat question is not vacuous and not trivially false.
  - What it shows: no computable stage decides A. Its leading order at the core is "the core Gram matrix of
    (grad F, grad G) is constant" (X65's limit), i.e. (R5)'s constant curvature, open (M140 works on it this round).
    Its pointwise form at points of U is the far-from-symmetry question [b4e9106f] (no real stage-10 vacuum jet with
    S_u != 0 found in 370000 runs; numerical, open). So the problem is within reach only through a new whole-torus
    mechanism.
- **Likely failure point:** the sign. On whole tori the identities found so far (X77's (7), the original pair) carry
  a boundary shear flux or a lapse-Hessian work with no sign; P* shows that levels <= 4 do not force a constant core
  loop, so any identity must use level >= 5 information or the closed directions on whole tori. In content the
  problem is (N) (R^3) or analytic (T) (flat), which many lanes have not closed.
- **Recommendation:** launch, as agreed (STRATEGY P1, first priority; cheap: no cluster, 2 GB). Expect identities and
  a record of which components fail to give a sign rather than a proof (the strategy's odds: 10-15 % within two
  rounds). Against the problem as given, the brief (i) allows nontrivial holonomy (the problem says "flatness"; in
  R^3 the question is vacuous-or-(N)); (ii) adds W != 0 on the axis (the strategy's vacuum setting, where the planar
  data are explicit); (iii) poses B on the filled tube rather than on a shell; (iv) assumes analyticity (automatic for
  flat metrics). M139's angle gives the two charts, P1's first step, the P* filter and the early test of failure; it
  leaves out X67's closed axes (not in M139's inputs).
