Last updated 2026-12-01 by the referee of X59 (Claude Opus 5.5)

# X59 review: closed solutions of the degenerate-axis system

Refereed: `lane/BRIEF.md` (= `BRIEF.md` plus the setup lines), `BRIEF_NOTES.md`, `statements/degenerate_axis.md` and its
dictionary, `lane/result.md` (191 lines), `lane/NOTES.md` (one status line), `lane/INBOX.md` (empty), `lane/check.py`.
Compared with `swarm/X60/REVIEW.md` and X60's `lane/result.md` Section 2, with `swarm/M126/REVIEW.md` (verdicts 21-22,
open questions 2-3), with the proof of M126's Theorem 12 (`swarm/M126/lane/result.md` l. 2387-2450), and with the graph
index (no node yet for M126, X60 or the limit system; the related node is Q8 [4b1dee36]).

Every computation ran through `swarm/sw run X59` on cores 0-7; peak 1.7 GB (one distance matrix), otherwise under
100 MB. My files are in `review/`; `rerun.log` has all outputs and times, and `rerun.sh` regenerates it (about 100 s).
Nothing there imports the lane's `check.py`.
- The lane's `check.py`, rerun on a scratch copy of `lane/` whose sha256 sums match `lane/SHA256SUMS.txt`: its three
  asserted identities pass, 1.1 s.
- `brief/check_statement.py` (the dictionary's own route: M126's `thin_tube4.py` against the statement on an explicit
  curve, 50 digits): ALL CHECKS PASSED, 28 s. The dictionary is right.
- `common.py`, `tps.py`: my own loader of the printed polynomial (read from `statements/degenerate_axis.md`) and exact
  truncated power series over Q.
- `check_flux.py` (0.9 s), the flux identity (5) by a second route:
  - the first equation is solved for kappa as an ODE by exact power series at random rational data;
  - on these solutions, w Im(Phat) - 8J' = 0 through s^8, in 4 trials;
  - off-shell, the lane's H-combination holds in 3 trials on random polynomial curves;
  - negative control: 11 -> 12 in J fails.

  It also checks the jet structure behind (1).
- `check_geometry.py` (0.9 s): (6), S = Rb + g(K,v)/4, the general form of S' and of the drift identity (8), and the
  Killing fields K, D and C. All of it comes from the Christoffel symbols of (dm^2 + du^2)/u^2. Negative controls
  fail, as they should.
- `check_cases.py` (28 s):
  - the reflection parity;
  - the parity of P_0 under stellarator symmetry;
  - on a geodesic: w Im P_0 = sinh t/(4r^2), by direct evaluation on the explicit curve (not through (5)), and the
    even part of w Im(Phat) with the constants;
  - constant speed: Im(Phat) vanishes identically exactly for the lane's d_FG, d_GG.
- `check_speed.py` (6 s): the constant-speed case by my own parametrisation, T = tan(theta/2). A(Y) has degree 4, and
  its [Y^4] and [Y^2] coefficients equal the lane's.
- `check_stellsym.py`, `check_shift.py` (under 1 s each): the system under the stellarator involution and under the
  shift m -> m + c.
- `ilaw_families.py` (31 s, float64): two families of noncircular periodic solutions of the first equation alone, and
  closed space curves among them (Comparison with X60).
  - The scan's zeros at angle/2pi = 0.5 are artefacts: at angle pi the screw axis is undefined. The script says so.

## Summary

- **The first target is proved in outline, and it was soft** (verdict 2).
  - The C^11 bound makes the fourth-order term 8u^2 conj(p) p'''' a bounded multiple of conj(p), so it is of lower
    order. A periodic derivative estimate then gives ||p||_{H^9} <= C ||p||_{L^2} (ACCEPTED). This is the frequency
    bound of known result 3.
  - The singular perturbation that the brief notes expected (wavenumbers ~ 1/|p|) cannot occur in a C^k ball with
    k >= 11.
  - The isolation inherits the grade of known result 3: M126's Theorem 12 at W = 0, accepted in outline.
- **Global rigidity for a_F = a_G = d_FG = d_GG = 0** (any eta, a_FF, a_FFF; all seven zero included): **ACCEPTED.**
  - In the hyperbolic plane, mu moves as a charged particle in the potential w/2 = kappa^2/2 under a magnetic field b.
    E and S say that b is constant.
  - The dilation moment then drifts at rate w/2 > 0, which no closed loop allows.
  - The proof is short, geometric and correct. The decisive exact input, the flux identity (5), is confirmed by my
    own derivation. Only "I constant" and Im(Phat) are used.
- **Rigid classes, all ACCEPTED:**
  - from the first equation alone: constant curvature, and m = f(u), which is the same as tau = (Phi(kappa))'. This
    includes planar curves and spherical curves whose geodesic curvature has one sign;
  - for the full system: mu on a hyperbolic geodesic, mirror-symmetric curves (kappa even, tau odd), and constant
    hyperbolic speed.

  Every global argument uses only periodicity of kappa, tau and m, never that the space curve closes.
- **Comparison with X60.**
  - The two lanes are consistent and overlap on planar curves and on spherical curves whose geodesic curvature has one
    sign.
  - Together they give bound-free (N_h) neighbourhoods of every noncircular closed curve with tau = (Phi(kappa))' that
    does not lie on a hyperbolic geodesic. Neither lane has this alone.
  - New here (my computation): **the first equation alone has noncircular closed solutions.** There are two explicit
    families, one on the rank-loss locus of X60 and one off it, with closed space curves (numerical, gap 1e-13). So
    X60's level-3 criterion cannot settle the question, and Phat (level 4) is needed. X59 shows that Phat excludes
    both families.
- **Stellarator symmetry.**
  - The reflection theorem is about mirror symmetry and does not apply. I add that the system is covariant under the
    stellarator involution together with (a_G, d_FG, I) -> -(a_G, d_FG, I). So the symmetric limit system has
    a_G = d_FG = 0.
  - From X59: a stellarator-symmetric closed solution is a circle if a_G != 0, or if a_G = 0 and a_F = d_GG = 0.
  - Open: a_G = d_FG = 0 with (a_F, d_GG) != 0.
- **Resume X59: yes, briefly,** on the case a_F = a_G = 0 with d_FG, d_GG arbitrary (Next steps).

## Verdicts

1. **Jet structure and the periodic derivative estimate (2)-(3)** (`result.md` l. 13-37).
   - Statement: on the set {L = 2 pi N, 1/2 <= kappa <= 2, ||kappa - 1||_{C^11} + ||tau||_{C^11} <= 1, sup|m| and the
     constants <= M}, every closed solution has ||p||_{H^9} <= C(N, M) ||p||_{L^2}.
   - **ACCEPTED.** I read it line by line.
   - The structure it needs: Phat = 2u p''' + 8u^2 conj(p) p'''' + (jet-free) + (monomials each with a factor p^(j) or
     conj p^(j), j <= 2), and no conj(p)''''. My own parse confirms it (`check_flux.py`).
   - Dividing by 2u and differentiating six times gives (2):
     - the coefficients are bounded in C^6 because p is bounded in C^10, and p'''' counts as a coefficient;
     - the inhomogeneity has derivative -2u f_u Re p + 2u f_m Im p.
   - The log-convexity D_j^2 <= D_{j-1} D_{j+1} and the case split give (3).
   - Scope: only boundedness in C^11 is used, not smallness.
2. **First target** (l. 3, 39-46).
   - Statement: for N >= 1 and M > 0 there is delta > 0 such that every closed solution with L = 2 pi N,
     ||kappa - 1||_{C^11} + ||tau||_{C^11} <= delta and the M-bounds is a circle.
   - **Accepted in outline.** The step from (3) to known result 3 is correct. Lambda is fixed on the C^11 unit ball
     before delta is chosen, and C^11 smallness makes the mean-curvature error and the H^8 size small.
   - It inherits the grade of known result 3. That result is M126's Theorem 12 at W = 0, c1 = 0, which M126's review
     accepted in outline for small W != 0 (verdict 21).
   - I read that proof. Its compactness argument applies verbatim to the limit map (I - <I>, Phat), with known
     results 1 and 2 as its exact inputs. The total torsion is O(delta^2), here from the periodicity of m.
   - Missing for ACCEPTED: what verdict 21 of M126's review lists, a written analytic part. For the limit map it is
     simpler: the map is polynomial in the jets.
   - Interpolation gives slightly more: "C^0-small and C^11-bounded" suffices.
3. **E and the virial for m = f(u)** (l. 49-61).
   - Statement: if mu lies on a smooth graph m = f(u), a periodic solution of the first equation alone, with any
     constants, is a circle.
   - **ACCEPTED.** Multiply (4) by r' (r = hyperbolic arclength along the graph). Then the integral of w_r (r')^2 is
     0, and w_r < 0.
   - The class equals {tau = (Phi(kappa))' for a smooth Phi}, since m' = 2u tau = f'(u) u'.
   - It contains:
     - the planar curves (Phi = 0);
     - the spherical curves whose geodesic curvature has one sign. On a sphere of radius R these have
       tau = (arccos(1/(R kappa)))'; in X60's terms, d has one sign.
4. **Constant curvature** (l. 63). **ACCEPTED.** It uses the first equation alone: (m')^3 = 6u ∫P(m) dm + c makes m'
   a single-valued function of m, which no nonconstant periodic m allows.
5. **Second first integral J at a_G = 0, identity (5)** (l. 65-85). **exact | ACCEPTED.**
   - Evidence: the lane's symbolic check, and my own route (`check_flux.py`).
   - My route solves the first equation as an ODE for kappa and checks w Im(Phat) = 8J' on its solutions. This is
     independent of the lane's H-combination, which I also confirm off-shell.
   - Only a_F, d_FG, d_GG enter Im(Phat) at a_G = 0. eta and a_FF occur only with a_G, and a_FFF only in Re(Phat).
6. **(6)-(8) and global rigidity for a_F = a_G = d_FG = d_GG = 0** (l. 87-126). **ACCEPTED.**
   - (6): `check_geometry.py`, from the Christoffel symbols.
   - (7) and S' = Rb': I checked the general forms. With a = E'/(2R),
     - S' = Rb' + a(2bR + g(K,v)/4);
     - (g(D,v) - b m/u)' = w/2 + a g(D,v) - b' m/u.
   - The gluing across zeros of v is correct:
     - at an endpoint of a regular arc, nabla_s v = -grad w/2 != 0, so the zeros are simple and finite in number;
     - differentiating (7) gives nabla_s^2 v = -(b/2) J grad w at the endpoint, which fixes b on both sides.
   - Scope: any eta, a_FF, a_FFF. It uses the first equation and Im(Phat), and periodicity of kappa, tau, m only.
7. **Mirror symmetry** (kappa even, tau odd; l. 128-153). **ACCEPTED.**
   - The parity facts are exact (`check_cases.py`):
     - P_0 is entirely even;
     - the imaginary parts of the constant-dependent jet terms are odd;
     - w Im(jet-free part) = 4a_G[a_FF - 2a_F eta + a_F(3m^2 - u^2) + 2a_G m|mu|^2].
   - w Im P_0 = sinh t/(4r^2) on the geodesic is confirmed by direct evaluation, without (5).
   - With a_F = -a_G c, the even part of w Im(Phat) is sinh t/(4r^2) + 8a_G^2 r^3 tanh t + const. It is strictly
     increasing in t.
8. **Geodesics** (l. 155). **ACCEPTED.**
   - Steps:
     - the affine function of m vanishes at both turning points, so E is constant;
     - t'' = -sinh t/(2r) holds everywhere, because the endpoints have cosh t = 4Er > 1;
     - uniqueness makes t even about a turning point, which reduces the case to verdict 7.
   - Vertical geodesics are the planar case.
9. **Constant hyperbolic speed** (l. 157-180). **ACCEPTED.**
   - Steps: a_G = 0 at an extremum of m; a_F != 0; y = c - beta u; p' = 2i beta u p; mu runs on a hyperbolic circle;
     c^2 > Q.
   - By my own route (`check_cases.py`, `check_speed.py`):
     - Im(Phat) = 0 identically exactly when d_FG = -m_0 d_GG and d_GG = beta^2(2c^2 + Q/4)/c;
     - the X-even part A(Y) of Re(Phat) has degree 4;
     - [Y^4] and [Y^2] are the lane's;
     - Q^2 + 26Q delta + 32 delta^2 > 0 for c^2 = Q + delta.
10. **The obstruction for d_FG, d_GG != 0** (l. 182-191). Correct: with variable b, (8) acquires -b' m/u (general form
    in verdict 6).

## Errors and overstatements

No mathematical error found. Points to state precisely:

1. l. 3, "The first target holds": it holds given known result 3, which is accepted in outline and was not refereed
   separately at W = 0. l. 186 says so; the headline should too. Scope: the W = 0, c1 = 0 limit system only.
2. l. 6 and l. 11, omission: the classes "constant curvature" and "m = f(u)" use only the first equation, neither part
   of Phat. Geodesics and mirror symmetry use I and Im(Phat); constant speed uses both parts of Phat. This matters for
   the comparison with X60.
3. l. 9 and l. 130: the reflection class is mirror symmetry. It does not contain stellarator-symmetric axes (a
   rotation, tau even). See "Stellarator symmetry".
4. In the headline and the abstract, "closed solutions": all global results hold for periodic kappa, tau, m (l. 186).
   That is stronger and worth stating in the theorems.

## Comparison with X60

X60 (ACCEPTED) has two parts:
- its limit criterion (11) is X59's first equation, "I constant";
- it proved that (11) has no noncircular closed solution that is embedded spherical or planar.

Its referee found:
- the rank-loss locus of the criterion is "mu on a geodesic";
- spherical curves run on a cycloid arch.

X59 did not know this.

**Overlap and consistency.**
- Planar curves:
  - X59 uses the virial, X60 the two extrema;
  - both use the first equation alone;
  - they agree.
- Spherical curves:
  - X59's class m = f(u) contains those whose geodesic curvature has one sign. These are the arcs of the cycloid arch
    away from its top, where u is monotone.
  - X60 already covers them without embeddedness, since E is not constant there.
- Constant curvature:
  - X59 verdict 4;
  - X60 l. 160 has a second sufficient test that covers it (y = Y(v) with v^2 + Y^2 convex and E not constant; for
    constant kappa with mean of tau zero, E = tau^2 + kappa^2/4 is not constant). That test was not graded in X60's
    review.
- Mirror symmetry:
  - X60's corollary needs E nonconstant;
  - X59 shows that the first equation forces E constant on mirror-symmetric curves, then removes them with Phat.
- No contradiction anywhere.

**What combines (new; neither lane has it alone).**

1. **Bound-free (N_h) neighbourhoods off geodesics.** Let Gamma_0 be a smooth noncircular closed curve with
   kappa > 0 and tau = (Phi(kappa))' for a smooth Phi (then the integral of tau/kappa^2 is 0 automatically). Suppose
   its mu does not lie on a hyperbolic geodesic.
   - Then 1, v', (v^2 + y^2)' are independent (X60's referee), and y E' is not in span{1, v, v^2 + y^2}. Otherwise
     Gamma_0 would solve the first equation with some constants, against verdict 3.
   - X60's criterion with mean(y tau) = 0 then gives an H^4 neighbourhood in which every level-2-3 solution with
     W|_Gamma != 0 has h_F > 0. No bound on the field, the multipoles or the constants is needed.
   - The same holds for noncircular closed curves of constant curvature with zero total torsion (verdict 4).
   - The excluded geodesic members are the planar curves and the curves with tau = ±((1/2) arcsec(r kappa^2))'.
2. **Spherical solutions of the full system.**
   - X60 shows that E is constant for every closed spherical solution of the first equation; that step does not use
     embeddedness. So:
     - if a_G != 0, mu lies on a geodesic, and verdict 8 applies;
     - if a_G = 0 and a_F != 0, m is constant, so the curve is planar;
     - if a_F = a_G = d_FG = d_GG = 0, verdict 6 applies.
   - So every closed spherical solution of the full limit system is a circle, embedded or not, except possibly a
     non-embedded one with a_F = a_G = 0 and (d_FG, d_GG) != 0. The embedded ones are excluded by X60 alone. This is
     modest.
3. **The first equation alone has noncircular closed solutions** (mine; `ilaw_families.py`). This answers part of
   X60's open question 1.
   - **(a) On the rank-loss locus.** mu oscillates on a semicircle: m = c + r tanh t, u = r sech t,
     t'' = -sinh t/(2r), with a_G != 0, a_F = -a_G c, I = -a_G(r^2 - c^2)/2.
     - kappa^2 = cosh t/r and tau = t' sech t/2.
     - The curve is mirror-symmetric about both turning points, so the monodromy is a pure rotation.
     - Its angle decreases continuously from 0.475 to 0.075 turns as E goes from 0.3 to 4 (r = 1). Every rational
       angle in that range gives a closed curve.
     - Example: r = 1, E = 0.6092767028 closes after 3 periods, gap 3e-13.
   - **(b) Off the rank-loss locus.** mu runs around a hyperbolic circle at constant speed: p = q e^{i theta},
     theta' = 2(c - q sin theta), with a_G = 0, a_F = -beta/2.
     - kappa^2 = beta/(c - q sin theta) and tau = q sin theta.
     - The axial drift vanishes on a curve in (c, beta), along which the angle varies (0.25 to 0.32 turns for q = 1,
       1.5 <= c <= 2).
     - Example: q = 1, c = 1.718285067, beta = 14.48442934 closes after 7 periods, gap 5e-13.
   - Grades:
     - both families solve the first equation identically (exact);
     - closure is numerical, to 1e-12;
     - for (a), existence follows from the intermediate value theorem on the computed angle, which is robust but not
       a certificate.
   - Embeddedness (sampled distances):
     - (a) appears to cross itself (the minimum nonlocal distance falls with refinement);
     - (b) has minimum nonlocal distance 0.007 at length 15.7, stable under refinement. It is not established.
   - Consequences:
     - (11) alone cannot exclude these reference curves. (b) is off the geodesic locus, so there X60's criterion is
       silent because (11) holds, not because of rank loss.
     - In the limit system X59's verdicts 8 and 9 exclude both families. This uses Phat.
     - So a level-3 argument cannot be complete, and the level-4 equation is where X59's work enters.
4. **A program** (X60's open questions 2-3). X60's rank-loss locus is exactly X59's geodesic class, where X59 settles
   the full system (verdict 8).
   - A level-4 version of X60's regularised limit would give Phat = 0 in the limit without bounds. With X59 this
     would make the geodesic references bound-free, including all planar curves. X60 needs a sextupole bound there.
   - It would do the same for the families above, for mirror-symmetric curves with E constant, and for the case
     a_F = a_G = d_FG = d_GG = 0.

## Stellarator symmetry

- **The reflection theorem does not apply.**
  - Stellarator symmetry is a rotation by pi that reverses the axis. It makes kappa and tau even, so p(-s) = -conj p(s).
    In the hyperbolic plane, mu(-s) is the reflection of mu(s) in the vertical geodesic Re mu = m(0).
  - X59's class has tau odd, so mu(-s) = mu(s): mu retraces itself.
- **Physically, mirror symmetry is excluded anyway** (elementary; my remark, not graded).
  - W = det(grad F, grad G, B) is a pseudoscalar. Under an isometry rho with B∘rho = ±rho_* B, one gets
    W∘rho = det(rho) W.
  - An orientation-reversing symmetry preserving Gamma would therefore force w(1,0) = W|_Gamma = 0, against item 2 of
    `statements/N_closed_axis.md`.
  - So mirror-symmetric curves enter only as axis shapes; the relevant symmetry is stellarator symmetry.
- **Covariance** (exact, `check_stellsym.py`). Phat(sigma jets; a_G -> -a_G, d_FG -> -d_FG) = conj(Phat) when m is odd
  about the symmetry point, and the first equation maps with I -> -I.
  - Here sigma is p_j -> (-1)^{j+1} q_j and q_j -> (-1)^{j+1} p_j, with u even and m -> -m.
  - This is the reversal B -> -B, G -> -G. For a stellarator-symmetric field, h and w are even in G, so the
    symmetric limit system has a_G = d_FG = 0 and I = 0.
  - This assumes that a_G and d_FG are the limits of omega_G and l_FG, as their names and X60's regularised
    coefficient w^2 omega_G suggest. I did not check it against M126's definitions.
  - P_0(-s) = conj P_0(s): Re P_0 is even and Im P_0 is odd.
- **What X59 gives for stellarator-symmetric closed solutions** (my corollaries, short proofs):
  - (i) **a_G != 0: a circle.**
    - E is even, so the first equation makes h + a_F m + a_G(m^2 + u^2)/2 odd.
    - With m = m_0 + n, n odd, its even part vanishes, which gives n^2 + u^2 = const.
    - So mu lies on a semicircle, and verdict 8 applies.
  - (ii) **a_G = 0.**
    - The shift m -> m + c is a symmetry on solutions: it maps I -> I + a_F c, d_FG -> d_FG + c d_GG,
      a_FFF -> a_FFF + 6a_F c I - 3a_F^2 c^2. I checked this by hand; at a_F = a_G = 0 the m-dependence of Phat is
      exactly -16 d_GG u^2 conj(p), which `check_shift.py` confirms.
    - So m is odd without loss. Then I = 0, and either d_FG = 0 or the curve is a circle: Phat(-s) - conj Phat(s)
      = 32 d_FG u^2 p must vanish.
    - The curve is a circle also when a_F = d_GG = 0 (verdict 6).
  - (iii) The near-circle theorem and the classes of verdicts 3, 4, 8, 9 apply unchanged.
- **Open for the symmetric limit system:** a_G = d_FG = 0 with (a_F, d_GG) != (0, 0). There
  E' = a_F m/u with m odd, and S'' = w(J - d_GG |mu|^2/2) (at a_F = 0).
- **For (N_sigma) itself:**
  - Nothing direct. These are statements about the W -> 0 limit system with bounded constants (M126's scaling).
  - They become statements about QS fields only through a compactness theorem (Theorem 12) or a regularised limit
    (X60).

## Relation to the graph

The graph has no node for the limit system, for M126's (N) facts or for X60's facts. They are proposed and not merged.
Q8 [4b1dee36] is the related open node. Every X59 result is new, and none contradicts a fact. The dictionary is right:
I reran its independent check.

Proposed entries, to sit with M126's and X60's (N) facts under Q8. "The limit system" means
`statements/degenerate_axis.md`, M126's small-W limit (dictionary).

1. **Isolation of the circle in the limit system without a frequency bound (X59).**
   - Statement: for N >= 1 and M > 0 there is delta > 0 such that every closed solution with L = 2 pi N,
     ||kappa - 1||_{C^11} + ||tau||_{C^11} <= delta, and sup|m| and the seven constants <= M, is a circle.
   - Ingredient (ACCEPTED): on the C^11 unit ball, ||p||_{H^9} <= C(N, M) ||p||_{L^2}.
   - Scope: the limit system (W = 0, c1 = 0) only. Not M126's Theorem 12 at W != 0 (open question 5).
   - Grade: proved | accepted in outline (inherits known result 3 = M126 Theorem 12 at W = 0).
   - Evidence: `swarm/X59/lane/result.md` l. 13-46; this review, verdicts 1-2.
2. **The first equation alone: rigid classes (X59).**
   - Statement: "I constant" with any real constants has no periodic solution (kappa > 0, tau, m periodic) other than
     circles in two classes:
     - kappa constant;
     - m a smooth function of u, equivalently tau = (Phi(kappa))' for a smooth Phi. This includes planar curves and
       spherical curves whose geodesic curvature has one sign.
   - Grade: proved | ACCEPTED.
   - Evidence: `result.md` l. 49-63; verdicts 3-4.
   - Complements X60's proposed fact 4 (spherical embedded, planar).
3. **Second first integral at a_G = 0 (X59, identity (5)).**
   - Statement: put p = x + iy, R = |p|^2, E = R + kappa^2/4, Z = Im(conj p p'), S = Z + (E + R)y, V = I + a_F m,
     w = kappa^2, H = E' - wV. Then
     w Im(Phat) = 8J' + u[-16yH'' + 32(xy - y')H' + (16Z - 24y'')H], with
     J = uS'' - 3V(y' + 2xy) + a_F u(3x' + (x^2 - 11y^2)/2) + d_FG m + d_GG(m^2 + u^2)/2.
   - So J is constant on solutions.
   - Geometric form: E = (|v|^2 + w)/4 and S = g(Jv, nabla_s v)/4 + g(d_m, v)/8, with v = mu'.
   - Grade: exact | ACCEPTED.
   - Evidence: `lane/check.py`; `review/check_flux.py` and `check_geometry.py` (second derivation).
4. **Global rigidity at a_F = a_G = d_FG = d_GG = 0 (X59).**
   - Statement: every solution with periodic kappa, tau, m is a circle, for any eta, a_FF, a_FFF. This includes all
     seven constants zero, where helices still solve the equations locally.
   - Proof: magnetic motion nabla_s v = -grad w/2 + bJv with constant b, and the dilation drift
     (g(D,v) - b m/u)' = w/2.
   - Grade: proved | ACCEPTED.
   - Evidence: `result.md` l. 87-126; verdict 6.
5. **Rigid classes of the full system (X59).**
   - Statement: for any constants, every closed solution of the following kinds is a circle:
     - mu on a hyperbolic geodesic;
     - kappa even and tau odd about one point (mirror-symmetric curves);
     - constant hyperbolic speed 2|p|.
   - Grade: proved | ACCEPTED.
   - Evidence: `result.md` l. 128-180; verdicts 7-9; `review/check_cases.py`, `check_speed.py`.
6. **Stellarator-symmetric limit system (X59 referee).**
   - Statement:
     - the system is covariant under s -> -s, p -> -conj p, m -> -m together with
       (a_G, d_FG, I) -> -(a_G, d_FG, I) (exact);
     - a closed solution with kappa and tau even about one point is a circle if a_G != 0;
     - if a_G = 0, after a shift of m (a symmetry of the a_G = 0 system on solutions) it has m odd, I = 0 and
       d_FG = 0, or it is a circle;
     - it is a circle if moreover a_F = d_GG = 0.
   - Open: a_G = d_FG = 0, (a_F, d_GG) != 0.
   - Grade:
     - covariance: exact | ACCEPTED (`review/check_stellsym.py`);
     - corollaries: proved | accepted in outline (my derivation from facts 4-5; a second reader is missing).
7. **Corollary with X60: bound-free neighbourhoods (X59 + X60, referee).**
   - Statement: every smooth noncircular closed curve with kappa > 0 and tau = (Phi(kappa))', or with kappa constant
     and zero total torsion, has an H^4 neighbourhood in which every level-2-3 solution with W|_Gamma != 0 has
     h_F > 0, provided mu does not lie on a hyperbolic geodesic. No bound on the field, the multipoles or the
     constants.
   - Grade: proved | accepted in outline. It composes X60's criterion (ACCEPTED) with fact 2 (ACCEPTED). The
     composition is mine and has had no second reader.
   - Evidence: this review, "Comparison with X60", item 1.
8. **Noncircular closed solutions of the first equation alone (X59 referee).**
   - Statement:
     - the families (a) (oscillation on a semicircular geodesic) and (b) (uniform motion on a hyperbolic circle) of
       "Comparison with X60", item 3, solve "I constant" identically;
     - they contain closed space curves, e.g. r = 1, E = 0.6092767028 (3 periods), and q = 1, c = 1.718285067,
       beta = 14.48442934 (7 periods).
   - So X60's level-3 limit criterion alone does not decide closed curves, even off its rank-loss locus.
   - Grade: exact (the equation); numerical, closure to 1e-12. Embeddedness is not established.
   - Evidence: `review/ilaw_families.py`, `rerun.log`.

## Open questions

1. **a_F = a_G = 0 with (d_FG, d_GG) != (0, 0).** Is every closed solution a circle?
   - By the shift m -> m + c, take d_FG = 0 or d_GG = 0.
   - What is known: E is constant, b' = S'/R, and S'' = w(J - d_FG m - d_GG |mu|^2/2) is a Killing moment. Re(Phat)
     has not been used.
   - The obstruction is the integral of b' m/u.
2. **a_G = 0 in general** (J is available). It contains the stellarator-symmetric limit system a_G = d_FG = 0.
3. **a_G != 0 off geodesics.** No second integral is known.
4. **Near the circle in weak norms.** With closeness only in C^0, or in any norm that does not bound p'''', the
   singular perturbation of the brief notes is not excluded by hypothesis. That is the genuinely open near-circle
   question for the limit system.
5. **The derivative estimate at small W != 0.**
   - In M126's full sheared X1, the coefficient of Q'''' is exactly -8i|K|^2 conj(Q) (M126 review, verdict 22). For
     elliptic axes, |W| + |c1| <= C sup|tau| (Corollary 11.1).
   - So the same argument should give Theorem 12 without its frequency hypothesis for C^k-close axes with bounded
     sextupole and octupole. Not checked.
6. **The level-4 regularised limit** (X60 open question 3). Does Phat = 0 follow without bounds? With facts 4-5 it
   would give bound-free neighbourhoods at the geodesic references (all planar curves) and at the families of fact 8.
7. Do the families of fact 8 contain embedded closed curves?

## What it answers

- **Against the brief.**
  - Outcome 1 (the first target): achieved, in outline, as far as the target goes.
  - Outcome 2 (natural special cases): achieved for a_F = a_G = d_FG = d_GG = 0, which contains "all seven constants
    0", and for planar curves. Five further classes come with it.
  - Outcome 3 (structure): a second first integral J, the geometric meaning of E and S, and magnetic motion in the
    hyperbolic plane. A conserved quantity with a sign ends the argument. This is the geometric, short kind of proof
    the user asked for.
  - The general question stays open, including a_G = 0 with arbitrary remaining constants.
- **Was the first target soft? Yes.**
  - A C^k hypothesis with k >= 11 bounds p'''' and its derivatives a priori. Then 8u^2 conj(p) p'''' is a bounded
    multiple of conj(p), the equation is a regular third-order linear equation for p, and the frequency bound of known
    result 3 follows. Lambda depends only on (N, M).
  - The modes the brief notes feared need |p'''' p| comparable to |p'''|, that is wavenumber ~ 1/|p| and unbounded
    higher derivatives. No C^k ball with k >= 11 contains them.
  - So the target as posed tests nothing beyond known result 3. The lane's k = 11 is set by the norms of known result
    3, and with that result in lower norms a smaller k would do.
  - The genuinely hard versions are weak-norm closeness (open question 4) and, for the project, W != 0 (open
    question 5).
- **Premise.**
  - The brief asked what M126's review named first (next step 1). But it posed it in a norm that removes the
    difficulty the brief notes themselves identified. A sharper brief would have asked for C^0 closeness, or for the
    transfer to W != 0.
  - The question itself ("is every closed solution a circle?") is the right one.
  - The dictionary is correct (rerun).
- **What follows for the equilibrium problem.**
  - Directly, nothing about QS fields: everything is about the W -> 0 limit system with bounded constants.
  - Through M126's Theorem 12 or a regularised limit (X60), X59's results would give neighbourhoods free of elliptic
    QS axes near the classes above.
  - With X60's criterion, fact 7 already gives such neighbourhoods, bound-free, for the curves with
    tau = (Phi(kappa))' off geodesics.

## Tools and techniques

- **Hyperbolic mechanics of the axis.**
  - mu = m + iu is a particle in H^2 with kinetic energy |v|^2/4 = |p|^2 and potential w/4 = kappa^2/4. Here w = 1/u
    is the exponential of a horofunction, the moment of the parabolic Killing field d_m.
  - The first equation says that E changes at the rate of a Killing moment: X60's hyperboloid reading. In
    hyperboloid coordinates the three moments are w = X0 + X1, |mu|^2/u = X0 - X1 and m/u = X2.
  - At a_F = a_G = 0, identity (5) has the same form: S'' is a Killing moment.
  - Noether for each Killing field, wherever E is constant (checked componentwise in `check_geometry.py`):
    - (g(d_m, v) - b w)' = -b' w;
    - (g(D, v) - b m/u)' = w/2 - b' m/u;
    - (g(C, v) - b |mu|^2/u)' = m/u - b' |mu|^2/u, with C = (m^2 - u^2) d_m + 2mu d_u.
  - Integrated over the loop, these are three constraints on the integrals of b' times the moments. For constant b
    the D-component alone is the contradiction (8).
  - This is the natural frame for open questions 1-2.
- **The virial along a monotone-height arc** (verdict 3). Multiply the energy law by r'. It applies whenever mu stays
  on an arc along which u is monotone.
- **The soft derivative estimate** (verdict 1). In a degenerate quasilinear problem, an a priori C^k bound makes the
  degenerate top-order term lower order, so a compactness theorem's frequency hypothesis comes for free.
- **Parity bookkeeping.**
  - A dimension count makes P_0 even under mirror parity.
  - P_0(-s) = conj P_0(s) under stellarator parity.
  - The covariance with (a_G, d_FG, I) -> -(a_G, d_FG, I) tells at once which constants a symmetric problem allows.
- **The monodromy test for closure** (`ilaw_families.py`). For periodic Frenet data the curve closes iff the screw
  motion over one period has zero axial drift and a rational angle. Mirror-symmetric data have zero drift
  automatically.

## Important

- **No accepted fact of the graph is shown wrong or incomplete.** Every X59 result is new.
- **The first target was soft.** It is proved in outline, but it does not touch the high-frequency problem behind
  M126's open question 3 (Theorem 13 without the tube). That needs W != 0 (open question 5) or weak norms.
- **The first equation alone ("I constant", X60's (11)) has noncircular closed solutions** (fact 8, numerical
  closure). Any approach through level 3 alone, X60's included, is incomplete; the level-4 equation Phat is needed.
  X59 shows it excludes these families.
- **New with X60:** bound-free (N_h) neighbourhoods of every noncircular closed curve with tau = (Phi(kappa))' off
  hyperbolic geodesics (fact 7).
- For (N_sigma): the symmetric limit system has a_G = d_FG = 0. X59 settles it when a_F = d_GG = 0; open otherwise.

## Next steps

1. **Resume X59: worthwhile, for at most 2 hours, on one question.**

   > For a_F = a_G = 0 and arbitrary d_FG, d_GG, a_FFF: is every closed solution a circle? (By m -> m + c, which
   > changes d_FG to d_FG + c d_GG and nothing else at a_F = a_G = 0, assume d_FG = 0 or d_GG = 0.) Use the
   > real part of Phat, which no global argument except constant speed has used, together with E constant,
   > S' = R b', S'' = w(J - d_FG m - d_GG |mu|^2/2) and the Noether identities of all three Killing fields.

   - Why this question:
     - it is the lane's own stopping point (l. 182-191);
     - it has one essential parameter;
     - it contains the stellarator-symmetric limit system at a_F = 0.
   - Stretch goal: a_G = d_FG = 0 with a_F != 0, the full symmetric limit system.
   - Stop rule: if no identity controlling the integral of b' m/u (or its analogue for the other two Killing fields)
     is found within 90 minutes, write up and stop.
   - Whether the lane may be told about X60 and about this review's fact 8 is the orchestrator's call. The hyperboloid
     reading would help.
   - If the user prefers not to resume, nothing is lost: the results are complete as stated.
2. **A short lane on open question 5.** Transfer the derivative estimate to M126's Theorem 12 at small W != 0 for
   elliptic axes, using M126's sheared X1 and code. This is not independent work.
   - Gain: Theorem 12 without its frequency hypothesis for C^k-close axes. With Theorem 13's steps (1), (3) and (4),
     (N) would hold near the circle with the tube replaced by sextupole and octupole bounds.
   - Also check whether known result 3 holds in lower norms, so that H^8 closeness suffices.
3. **X60's open question 3 (level-4 regularised limit),** now with concrete targets:
   - geodesic references, including all planar curves, where X59's verdict 8 then applies;
   - the families of fact 8;
   - mirror-symmetric curves with E constant.
4. **Graph merge:** facts 1-8 above, with M126's and X60's.
