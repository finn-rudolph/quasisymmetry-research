Last updated 2026-12-02 by the referee of X67 (Claude Opus 5.5)

# X67 review: closure of the axis in R^3 at finite W

Refereed: `BRIEF.md`, `BRIEF_NOTES.md`, `brief/` (the brief writer's first test), `result.md`, `NOTES.md`, the five
proof files (`closed_axes.md`, `endpoint_test.md`, `mean_and_endpoint.md`, `projection.md`, `stress.md`), all six
scripts and their transcripts. Compared with `statements/N_closed_axis.md`, M126 `result.md` Sec. 4.2, 7, 7c,
`swarm/X64/REVIEW.md`, `swarm/X65/REVIEW.md`, `rounds/R14/critic.md`, `rounds/R14/strategy/astra.md` proposal 2 and
`opus.md` P3, and the graph facts 2f15dd88, da2ce361, 7f4c1a9f, 4b1dee36, 5b666e97, 999338b7 (`swarm/sw facts show`;
the graph files were not touched). No INBOX file.

All runs on cores 0-3 (`SW_CORES=0-3 SW_MEM_GB=2 swarm/sw run X67 ...`), peak well under 1 GB. My files are in
`review/`; nothing there imports the lane's code or X64's reduced export `r4_exact.json`.
- `rerun_lane.txt`: the lane's five reproduction commands on a scratch copy: all exit 0 in 0-3 s each, and every
  output is byte-identical to the committed `.txt`. Input hashes as in `result.md` (r4_exact.json 79cc4a24...,
  mean_witness.txt 0aa3b766...). Every file cited as evidence is in git.
- `engine.py` (+ `linalg_util.py`, `float_engine.py`): **my own level-<=4 engine.** Input: only the unreduced Bishop
  polynomials C3, w11, e03, e12 of `swarm/X64/lane/polys/` (confirmed term by term by the M126 referee's independent
  hierarchy, M126 REVIEW verdict 4) and (L2). Own derivation D, own elimination of Q'' (C3 = 0 and J), Q''' (DC3 = 0,
  w11 = 0), Q'''' (D^2 C3 = 0, Dw11 = 0), Xi4 = 6 e03|_{hFFF=0}/K^3, own reduced field in the lane's coordinates
  (k, p, c, d, m, n, J); formal conjugates, so it runs exactly over Q(i), over GF(p), in mpmath and in floats.
  Consistency: at a random state e12 = 3 e03 (Prop. 7.1) to 1e-14, and Im(g/K) = w/k^2 is preserved.
- `check_projection.py` (2 s), `check_closed_flow.py` (10 s), `check_reversibility.py` (3 s): exact.
- `numeric_main.py` (2.7 min per run, 30 digits; `numeric_main_lane_root.txt`, `numeric_main_other_root.txt`),
  `m10_roots.py`, `numeric_endpoint.py` (2 min), `modp_second_harmonic.py` (5 s): the nonsymmetric controls.
- `hessian_check.py` (10 s): formula (1) of `mean_and_endpoint.md` by pure Frenet geometry.
- `reversible_closed.py 20 8` (6 min; `reversible_closed_N20.txt`): an actual closed axis with 20 field periods.

## Summary

- **No proof of (N), and the lane says so.** What it proves is a family of constructions that kill proposed
  mechanisms, plus a reusable way to close near-helical orbits in R^3. All exact ingredients reproduce with my
  independent engine (exactly at rational points, to 27+ digits at the degree-10 algebraic point, and exactly mod p
  against the lane's unreduced second-harmonic check). No mathematical error found.
- **Main robust result (`closed_axes.md`): ACCEPTED.** For all large N there are closed embedded elliptic axes in R^3
  (W0 = 6, h_F = -3/4, Q != 0, N field periods) carrying actual vacuum potentials that satisfy (L2), (I) and (II) of
  M126 Prop. 7.1, i.e. level 2, all of level 3 and both W-equations of level 4, with Xi4 nonconstant. So level <= 3,
  the W-part of level 4 and closure in R^3 together do not give h_F >= 0: **a proof of (N) through level 4 must use
  (III), Xi4 = h_FFF, pointwise.** I built one such axis numerically with my engine (N = 20): closure to 2e-7 after
  length 88, embedded (ring of radius 10.4), min |q| = 0.29, Xi4 varying between 60.0 and 81.8.
- **The stronger tests (`endpoint_test.md`, `mean_and_endpoint.md`): accepted in outline.** The same kind of axes can
  in addition satisfy h_FFF = <Xi4>, h_FFF > Xi4^min pointwise, and the six closure functionals of the level-4
  residual for one prescribed insertion (alpha r, beta r), or the six pairings with the Killing fields along n. Xi4
  still has a nonzero second harmonic. This refutes the natural linear form of opus P3 (pair the level residual with
  the six closure functionals).
- **Astra's projection P.T = A (`projection.md`): ACCEPTED (exact).** Not implied by Xi4 = const and six prolongations
  at a point (real states, X64's rational control), and not a first-power C^1 consequence of the constraint and any
  finite number of prolongations near a spatially resonant helical Killing jet.
- **Maxwell stress (`stress.md`): leakage identity ACCEPTED; finite-order tuning theorem accepted in outline.**
- **What this does not show.** It does not produce a closed solution of the full level 4 (Xi4 is never constant on
  the examples), so opus P3's "decisive negative" (level 4 cannot prove (N); stop (R4)) does **not** follow. The
  lesson is the opposite: at level 4 closure in R^3 is a weak lever (two scalar conditions per field period, angle
  and pitch, tunable by amplitude), so (N) through level 4 is essentially (R4) restricted to periodic orbits.

## Verdicts

1. **Closed axes passing (I), (II) with nonconstant Xi4 (`closed_axes.md`; `closed_flow.py`, `resonant_symbol.py`).**
   Statement: for every sufficiently large N, a real-analytic closed embedded curve with N-fold rotational symmetry,
   kappa near 1, tau near 1, a real-analytic Euclidean harmonic potential along it with |B| = 1 on the axis, W0 = 6,
   h_F = -3/4, omega_F = omega_G = ell_FG = 0, Q nowhere zero, satisfying (L2), (I), (II) everywhere; Xi4 nonconstant;
   the bound h_FFF >= Xi4^min holds for h_FFF large (trivially). **ACCEPTED.**
   Checked: (a) the exact linear data with my engine, not the lane's export: the equilibrium constants
   hFF = -111/16, lFF = 10469/5248 at ell* = -119693/11808, charpoly(BA) = z(256z^3 - 16336z^2 + 52440z + 531351 +
   (-3456z + 28512) ell)/256, its value z(z+2)(2624z^2 - 172692z + 1241973)/2624 at ell*, the slope -1107/4,
   det B|_E = 9/32, the mode (41/13, -67/104, 1, 0, 0), bending -589/52, Xi4 amplitude -110912365/136448: all
   identical (`check_closed_flow.txt`). (b) The time reversal (k, d, m even; p, c, n, J odd; Xi4 even) holds exactly at
   a random rational state when omega_G = ell_FG = 0 and fails for omega_G != 0 (`check_reversibility.txt`). (c) The
   shooting argument (D_x F = f(BA) B|_E, zeros of f at -j^2 sigma^2, Lyapunov-Schmidt in ell), the half-turn
   symmetries, the cell rotation as a product of two half-turns about intersecting normal lines, the azimuth
   embedding argument and the Cauchy-Kovalevskaya realisation: read line by line, correct. (d) An actual example:
   `reversible_closed.py` (multiple shooting with 8 segments, my float engine) converges quadratically to residual
   2e-13 for N = 20 (hFF = -8.233, lFF = 3.541, lGG = -9.768, half period 2.2074); kappa in [0.896, 1.000], tau in
   [0.922, 1.237]; the full curve, integrated from kappa, tau over 2NH = 88.3, closes to 1.7e-7 (frame 2e-8); Xi4
   ranges over [59.98, 81.85]. File: `closed_axes.md`.

2. **Six closure functionals and the ordinary mean (`endpoint_test.md`, `mean_and_endpoint.md`; `endpoint_witness.py`,
   `mean_witness.py`, `second_harmonic.py`).** Statement: for all large N, closed embedded axes with W0 = 6, h_F =
   -191/256, inf|Q| > 0, carrying (L2), (I), (II), with h_FFF = <Xi4>, h_FFF > Xi4^min(s) for all s, and, for one
   prescribed (alpha, beta) != 0, all six components of D H_Gamma[alpha r, beta r] = 0 (r = Xi4 - h_FFF); or instead
   the six pairings of r with xi(gamma).n. Xi4 has a nonzero second harmonic at order eps^2. Dilation and reflection
   give every nonzero W0. **Accepted in outline.** Checked: (a) with my engine at 30 digits, Newton on the two
   first-harmonic coefficients of dXi4 on the resonant eigenvector, starting near the lane's interval, converges to
   omega_F = 3.88575498521363419907380442226, omega_G = 0.23672735498563447935, which is the lane's root of m(u) to
   all 30 printed digits; a second start converges to the other real root of m (3.9237295441993730994): both real
   roots are common zeros. At the lane's root: the Jacobian of the two coefficients in (omega_F, omega_G) has
   determinant 1069.4; spectrum +-1.41421356237 i simple, the others -4.598, -0.232 +- 1.719 i, 0.325, 4.861; bending
   coefficient -2.790 + 0.183 i (sine part nonzero, so delta kappa, delta tau are independent harmonics); dXi4/dJ =
   34.2 (strict slack); second-harmonic coefficient of Xi4 on the nonlinear branch c2 = 54.21 - 63.53 i
   (`numeric_main_lane_root.txt`). (b) Exactly mod 65521 at the lane's reduced constants, my engine gives the
   equilibrium, Xi4 = 23961, rank(i sigma - L) = 6, dXi4.v = 0 and the e03 second-harmonic coefficient **783**, the
   lane's value from the unreduced series (`modp_second_harmonic.txt`); two different computations from the confirmed
   polynomials meet exactly. (c) The endpoint_test control: my engine's zero of the moment M(a) is
   2.7605819468721540148, the lane's root of P(a); the lane's formulas for lFG, lGG, hFF agree to 15+ digits; dXi4/dJ
   = 9; spectrum as claimed (`numeric_endpoint.txt`). (d) Formula (1) (Hessians of J1 = |log R|^2/2 and J2 = log R . D
   at a helical turn) agrees with finite differences of the actual endpoint to the stencil error (1e-5) at random
   first harmonics, at kappa = tau = 1 and at (1.3, 0.7) (`hessian_check.txt`). (e) The reduction of the six rows to
   delta J1 = delta J2 = 0 at zero pitch and angle 2 pi/N, the order count (DJ1 = 0 and DJ2 kills mean-zero insertions
   at the helix), the invertibility of f -> (D^2 J1, D^2 J2) when k beta != tau alpha, and the integration by parts
   for the normal pairings: re-derived. (f) The certificate logic of `mean_witness.py` (common zero exact in Q[u]/(m);
   nonvanishing via a good reduction of the irreducible m): correct. Missing for ACCEPTED: the Lyapunov-Schmidt step
   with (a, g) as extra parameters and the uniformity of the divided moment equations are only sketched ("as in
   endpoint_test.md"); a written version, or a numerical construction of one closed example satisfying the mean and
   the six rows, would close it.

3. **Rank six of the closure differential (`endpoint_test.md`, "The six rows").** On every closed curve with
   kappa > 0 the map (delta kappa, delta tau) -> se(3), (int U, int gamma x U), U = delta kappa b + delta tau T, is
   onto: an annihilating Killing field is f n, and (xi.T)' = kappa xi.n forces f = 0. **ACCEPTED** (re-derived).

4. **Projection, finite jets (`projection.md`, `projection_rank.py`).** At X64's rational Killing control
   (h_F = -4/5, w = 7/5, all constants fixed) the rows dXi4 L^j (j = 1..6) and dR are independent; with dXi4 and
   j <= 5 likewise; the next prolongation isolates the control. Hence real elliptic states with X^j Xi4 = 0 (j <= 6)
   and R != 0. **ACCEPTED (exact).** My engine reproduces dR = (52/25, 169/35, -818/25, 284/25, 24/5, 58/5, -8) and all
   four determinants digit for digit (`check_projection.txt`).

5. **Projection, all prolongation orders (`projection.md`, second part).** At the resonant nonsymmetric control of
   verdict 2, no identity R = c0 (Xi4 - h_FFF) + sum_{j<=m} c_j X^j Xi4 with C^1 coefficients near the jet, for any m.
   **ACCEPTED.** The mode has dXi4 L^j v = 0 for all j (F = 0), and at the spatial frequency the linearisation of R
   is A(tau dk' - k dtau') (I re-derived it), equal to -B_s != 0 (verdict 2a). Scope: ideal membership with regular
   coefficients; R could still vanish on the solution set (it does, trivially, if (R4) holds). The quantitative
   corollary on the closed family (||Xi4 - <Xi4>||_{C^m} = O(eps^2), ||R|| >= c|eps|): accepted in outline (follows
   from verdict 2).

6. **Maxwell stress (`stress.md`).** (a) Identity (1): (1/2) int F xi.n dA = int dchi oint (B.xi/W)(H - h) dF on the
   model tori |psi| = rho^2, for every Killing xi; and (2): H - h = (Xi4 - h_FFF)(F-1)^3/6 + O(4) when (L2), (I), (II)
   hold. **ACCEPTED** (re-derived: div sigma = 0, iota_B vol on the torus, e12 = 3(K-bar/K) e03 with E4 real gives
   (H - h)_3 = (e03/K^3) F1^3). Consequence: the six pressure moments vanish through rho^4 for any such field
   (oint x^3 dx = 0; odd orders vanish by disk analyticity), so they cannot see h_FFF at leading order.
   (b) For every finite M, higher even multipoles can be chosen so that all six moments vanish through rho^M on the
   axes of verdict 2. **Accepted in outline** (the degree-m change of G, the binomial mean formula and the rank of the
   two axial weights checked; the inductive bookkeeping sketched). (c) The cap-torque remark (D x K_S) and the QS
   current flux: CLAIM (correct as far as read; incidental).

7. **Incidental.** The symmetry group of the examples is exactly C_N, no reversing half-turn: CLAIM (argument read,
   plausible). X31's Q = 0 axis needs h_FFF = 11 h_F + W0^2/(16 kappa^4): CLAIM (not checked). "A nonnegative weight
   with zero mean vanishes": trivial.

## Errors and overstatements

None of substance. Precisions:
- `mean_and_endpoint.md` ("Take its unique real root in (136/35, 35/9)"): m(u) has two real roots, 3.885755... and
  3.923730..., and both are common zeros of the two mode numerators (my engine). Harmless; the other root works too
  (c2 = 57.19 - 48.20 i, all guards nonzero, `numeric_main_other_root.txt`).
- `result.md` item 1 calls the analytic proof "complete"; the Lyapunov-Schmidt step with the extra parameters (a, g) is
  written by reference to `endpoint_test.md`. Correct, but at the level of an outline.
- `result.md` does not say what the negative leaves open in the brief's terms: the examples fail (III), so they do not
  show that level 4 cannot prove (N) (opus P3's decisive negative needs a closed solution of all of level 4).

## Relation to the graph

Proposed texts for the merge (new facts; none contradicts a fact):

- **New, proved (proof | ACCEPTED): "Closed embedded elliptic axes carry the level-<=4 flow X without (III) (X67)".**
  For every sufficiently large N there is a real-analytic closed embedded axis in R^3 with N field periods (C_N
  rotational symmetry, stellarator-symmetric cells), kappa, tau > 0, and a real-analytic Euclidean vacuum potential
  along it with |B| = 1 on the axis, W0 = 6, h_F = -3/4 (elliptic), Q nowhere zero, constants omega_F = omega_G =
  ell_FG = 0 and h_FF, ell_FF, ell_GG tending to -111/16, 10469/5248, -119693/11808 as N grows, that satisfies (L2),
  (I), (II) of Levels <= 4: a flow on 9 dimensions [7f4c1a9f]: level 2, all of level 3 and both W-equations of level
  4. Xi4 is nonconstant, so (III) fails: H - h(F,G) = (Xi4 - h_FFF)(F-1)^3/6 + O(4). Hence (L2), (I), (II), closure in
  R^3 and the reality bound h_FFF >= Xi4^min do not imply h_F >= 0; a proof of (N) through level 4 must use (III)
  pointwise. Mechanism: a helical equilibrium of X whose linearisation has the eigenvalue +- i sigma, sigma =
  sqrt(kappa^2 + tau^2) the helix's spatial frequency (a "spatial resonance"), a bifurcating periodic orbit with
  nonzero bending (k dtau - tau dk), and zero screw pitch with cell angle 2 pi/N. Files: `swarm/X67/closed_axes.md`,
  `closed_flow.py`. Verdict: X67 REVIEW verdict 1 (exact data reproduced by an independent engine; a numerical
  example, N = 20, built independently).
- **New, proved (proof | accepted in outline): "The closure functionals and the mean do not detect (III) (X67)".** For
  all large N, closed embedded axes as above with W0 = 6, h_F = -191/256 (non-reversible helical control, a
  degree-10 real algebraic point of (omega_F, omega_G)), h_FFF = <Xi4> > Xi4^min(s) for all s, and, for one
  prescribed (alpha, beta) != 0, all six closure functionals D H_Gamma[alpha r, beta r] = 0, r = Xi4 - h_FFF (or
  instead int r xi(gamma).n ds = 0 for the six Euclidean Killing fields); Xi4 has a nonzero second harmonic. Also: on
  the model tori |psi| = rho^2 the six Maxwell pressure moments vanish through rho^4 for every field satisfying (L2),
  (I), (II) (ACCEPTED), and through any finite order after choosing higher multipoles (in outline). Not covered:
  several insertions at once, data-dependent weights. Files: `mean_and_endpoint.md`, `endpoint_test.md`, `stress.md`.
  Verdict: X67 REVIEW verdicts 2, 6.
- **New, proved (exact | ACCEPTED): "The signed tangent projection is not a first-power consequence of level 4
  (X67)".** Astra's R = tau U' - tau' U + tau^3 A'/kappa (R = 0 iff a constant P has P.T = A, A = Omega cosh d): at
  X64's rational Killing control there are real elliptic states with X^j Xi4 = 0 (j = 1..6) and R != 0; at a
  spatially resonant helical Killing jet no identity R = c0 (Xi4 - h_FFF) + sum_j c_j X^j Xi4 with C^1 coefficients
  holds near the jet, for any number of prolongations. (R = 0 on solutions is not excluded.) Files: `projection.md`,
  `projection_rank.py`. Verdict: X67 REVIEW verdicts 4, 5.
- **Tool, proved (proof | ACCEPTED): closure differential of rank six** on every closed curve with kappa > 0
  (verdict 3); on C_N-symmetric variations it reduces to the derivatives of the cell's rotation angle and pitch.
  Could be a note under (N) [2f15dd88] rather than a fact.
- **Notes on existing facts.** (N) [2f15dd88]: add "what a proof through level 4 must use: (III) pointwise (X67)".
  (R4) [da2ce361]: add the spatially resonant helical Killing jets (degenerate: the resonant mode solves the whole
  linearised level-4 system), the second-order obstruction c2 != 0 at X67's two degree-10 controls, and that a
  periodic (R4) orbit near such a jet with nonzero bending would close in R^3 for all large N (X67's mechanism).
  Q8 [4b1dee36]: X67 gives closed orbits of the 7-number flow *off* the hypersurface Xi-hat = const; Q8 (orbits in
  it) stays open.

## Open questions

1. **(R4) near spatially resonant helical Killing jets.** Does X have a non-Killing periodic orbit along which Xi4 is
   constant, bifurcating from a helical equilibrium with eigenvalue +- i sigma and nonzero bending? If yes with
   h_F < 0, X67's zero-pitch mechanism gives closed embedded elliptic axes through all of level 4, for all large N
   (then level >= 5 is needed for (N)). Count (heuristic): after scaling, the resonant jets with F = 0 form a
   3-parameter family (tau/kappa, q), all seven constants fixed by stationarity (2), resonance (2) and F = 0 (2); the
   second harmonic c2 = 0 is two real conditions, each further order two more (harmonic n), the lower harmonics being
   absorbed by parameter shifts. So a curve of candidates at order 2, generically none at order 3. Known: c2 != 0 at
   both degree-10 controls of X67.
2. **Other spatial resonances.** Eigenvalues +- i m sigma / n (cells of n helical turns) give the same closing
   mechanism; are any of them compatible with constant Xi4 at second order?
3. **Several insertions at once.** Can the six functionals for two independent insertions (alpha, beta), i.e. twelve
   conditions, be met together with the mean on a non-solution? (The lane's parameter count does not reach it.)

## What it answers

- **The brief's question** ("an identity from levels <= 4 and closure forcing h_F >= 0, or why not"): answered
  negatively for every mechanism that uses (III) only through finitely many linear integrals (the mean, one set of
  six closure functionals, the pressure moments, the reality bound), and for astra's projection as a first-power
  consequence. Not answered in general. Structural reason, made explicit by the constructions: if (R4) holds, (N)
  follows without closure (M126 Cor. 3.1); if (R4) fails on a periodic orbit, closure in R^3 adds only two scalar
  conditions per field period (rotation angle 2 pi/N and zero pitch), tunable by amplitude and constants. So at
  level 4 closure is not an independent lever; (N) through level 4 is essentially (R4) on periodic orbits.
- **Critic's test.** The lane names where a level-4 counterexample to (N) would have to live if one exists near
  helices: a non-Killing periodic (R4) orbit at a spatial resonance, closed by bending into a ring with many field
  periods. That is a precise answer, and it is constructive: the closing step is done.
- **Premise.** The brief asked what the panel needed, and its "filter" (the helix in the screw quotient) was the right
  one; the lane passed it by producing genuinely closed examples. Opus P3's expectation that a negative would mean
  "level 4 cannot prove (N); stop (R4)" was too strong: the negative X67 could reach (fail only (III)) points the other
  way, to (R4).
- **Hypotheses of (N) used** (as the brief asked): Euclidean metric, vacuum, closed embedded axis, W0 != 0, analytic
  profiles h, w with the stated jets; not used: exact functional dependence H = h(F,G) at transverse degree 3.

## Tools and techniques

- **Spatial resonance plus zero-pitch closing.** A periodic orbit of the quotient flow near a helical equilibrium with
  linear frequency equal to the helix's spatial frequency sigma, with nonzero bending, closes in R^3 for every large
  N after imposing zero pitch (one condition, solved for the period) and cell angle 2 pi/N (solved for the amplitude).
  In the reversible (stellarator-symmetric) case: half-period shooting, coplanar principal-normal lines (C = 0), cell
  motion = product of two half-turns. Reusable for any near-axis flow (pressure, higher levels) and the natural way to
  turn a local (R4) solution into a closed axis.
- **Two conjugacy invariants of a cell,** J1 = |log R|^2/2, J2 = log R . D, with explicit Hessians at a helical turn
  (formula (1), checked numerically): on C_N-symmetric curves they replace the six closure rows by two scalars.
- **A resonant kernel mode as a non-membership certificate:** a vector annihilated by d(X^j Xi4) for all j at an
  equilibrium, on which dR != 0, excludes R from the C^1 ideal generated by the constraint and all prolongations.
- **Leakage identity** (`stress.md` (1)): Maxwell force and torque on model QS tori in terms of the QS residual H - h.
- **Referee engine** (`review/engine.py`): levels <= 4 from the confirmed Bishop polynomials, exact over Q(i), GF(p),
  mpmath or floats, with first and second directional jets. Independent of X64's export; useful for the next lane.

## Important

- No accepted fact is shown wrong or incomplete.
- For the orchestrator: do **not** read X67 as opus P3's decisive negative. X67 shows that closure is a weak lever at
  level 4 and that (N) through level 4 reduces to (R4) on periodic orbits; (R4) work (M132's level-4 problem) stays
  the core, now with a concrete regime for a counterexample (spatially resonant helices bent into many-period rings).

## Next steps

1. **(Lane proposal, about 4 h, exact computer algebra at seconds per point) (R4) at spatial resonances.** On the
   3-parameter family of resonant nonsymmetric helical jets with F = 0, compute c2 (complex) and locate its zero set;
   on it compute the third-harmonic coefficient c3. Outcomes: c3 != 0 on {c2 = 0} (with the other resonances
   +- i m sigma/n treated the same way) gives (R4) near all spatially resonant helical Killing jets, hence no closed
   level-4 elliptic axis near helices at large N; a formal solution to all orders would, with X67's closing step,
   give closed elliptic axes through level 4, i.e. level >= 5 is needed for (N). My engine (`review/engine.py`,
   second-order jets) and the lane's `endpoint_witness.py` already give c2 in seconds at a point.
2. Stop closure-functional and pressure-moment arguments at level 4 (no further lanes on opus P3's first half).
3. Optional: a numerical construction of one example of verdict 2 (mean and six rows), to lift it to ACCEPTED;
   multiple shooting as in `review/reversible_closed.py` with (omega_F, omega_G, ell_FG, ell_GG) free, about an hour.
