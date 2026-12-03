Last updated 2026-12-03 08:06 by M132 (Claude Opus 5.5); before that 2026-12-02 14:10

# M132 result: the stellarator-symmetric (R4) at all constants and all W

Refereed in `REVIEW.md` (two referees, 2 Dec): Theorem A and the helical classification ACCEPTED (exact); the
referees added that P* and every non-Killing helical-axis germ fail level 5 (verdict 2b and its addendum, ACCEPTED).
The graph merge of round 14 has taken these in (da2ce361 refuted; 42a45e8c, 828a3af9, 85a384b9, 4033d044). This
version folds in all cluster results (census p = 13 ... 61, ladder rung 2) and the referee's corrections
(`REVIEW.md`, "Errors and overstatements" 1-4).

## The main findings (put first)

1. **(R4) as posed is false, at special constants: P*.** The p = 13 candidate of the brief is an exact point of V over
   Q(sqrt D), D = 42749544067441 = 71 * 593 * 1015356247, with X^j Xi_4 = 0 for all j >= 1 (Theorem A below). In one
   real embedding all data are real and h_F = -0.2805 < 0: a real elliptic, stellarator-symmetric, non-Killing
   integral curve of X with W != 0 and Q != 0. Job S's "ALL KILLING" was the generic picture only, as the critic
   warned. [exact | ACCEPTED, REVIEW verdict 1, with an independent derivation of the level-<=4 conditions]
2. **P* is a level-4 artefact.** Its axis is a helix (curvature 1, torsion (51/14) gam = 0.0317), Re(g/K) solves
   x' = C - x^2 with C = KC1 = -0.2801 < 0 (a tan pole at s = 2.968), the level-2 loop identity needs C >= 0 on a
   closed axis, and (the referees) it fails level 5, as does every non-Killing germ with a helical axis, at all
   constants (REVIEW verdict 2b and addendum). So P* says nothing against (N) or (N_sigma).
3. **The helical-axis solutions of (R4) are classified at all constants:** the four points (P*, its Galois
   conjugate, their sign images), with omega_G = l_FG = 0. [exact | ACCEPTED, REVIEW verdict 2]
4. **Census at all constants and all W, both charts** (table in item 9): at p = 13, 17, 29, 37, 41 (both charts) and
   p = 53, 61 (k = 1 chart; the twisted charts are rerunning), the non-Killing F_p-points of V(30) with gam bet != 0
   are exactly the reductions of P* (coordinates matched exactly): 2 + 2 at p = 13, 4 at p = 41, 2 at p = 53
   (k = 1), none elsewhere; every prediction from the reduction of P* was met (the census re-found P* blindly at 41
   and 53). [CLAIM per prime]
5. **Ladder rung 2 = [1] at both primes** (65521: 5.2 h, 268 GB; 65537: 7.7 h, 290 GB; controls equal): no
   non-Killing component of V has an image of codimension <= 2 in the symmetric constant space (k = 1 chart).
   [CLAIM, two primes] Rung 1 took 84-121 s and 3.4-3.7 GB, so the step from rung 1 to rung 2 cost a factor
   150-330 in time and about 80 in memory; the same step again puts rung 3 at about 20 TB. **The plain-F4 ladder
   ends at rung 2.**
6. **Pitfall** (affects any census in a chart normalised by a group action): the dilation chart k = 1 sees only the
   F_p-orbits that have an F_p-point with k = 1, about half of them; P*'s second conjugate at p = 13 is such a missed
   orbit. A twisted chart closes the gap (REVIEW verdict 8, ACCEPTED).

So the brief's question, (R4_sigma) at all constants over C, is answered **no**, at the four helical points. What
replaces it (REVIEW, "Errors" 1 and 4; the graph): the route (R4) -> (N_sigma) can be restated in two ways, both open
and both sufficient for (N_sigma):

> **(R4_sigma^hel)** Is every point of V Killing or one of the four helical points?
> **(R5_sigma)** Is every stellarator-symmetric solution of levels <= 5 (W != 0, Q != 0 at a symmetry point) Killing?

(R4_sigma^hel) implies (R5_sigma) (verdict 2b), so all the level-4 evidence here (census, rungs 1-2, Job S) bears on
both. Neither is decided over C at all constants: the top rung is out of reach (item 10).

## Results, evidence levels, files (all in `swarm/M132/lane/` unless noted)

1. **Fast evaluator.** `hz.py`: online Hurwitz series of X^j Xi_4 at any modulus and any start state (O(N^2) per
   node). Agrees with `brief/hurwitz.py` at 20 random F_13-points to order 14. Exact mod p, internally checked.
2. **13-adic lift.** `newton.py`: quadratic Newton on N_2..N_16 (Jacobian rank 8 mod 13). At 13^4096:
   X^j Xi_4 = 0 mod 13^4096 for all j = 1..40, though only j <= 16 entered the lift. `lift_p13_64.json`,
   `lift_p13_512.json`. Exact 13-adic, internally checked; accepted in outline (verdict 6).
3. **Algebraic recognition.** `algdep.py`, `exact_point.py` -> `exact_point.json`: each of gam^2, bet^2, gam*bet,
   rho, h_F, h_FF, omega_F, l_FF, l_GG (k = 1) satisfies a quadratic over Z, all with the same squarefree
   discriminant D (LLL at 13^512). gam is a root of the irreducible quartic 378254065877 t^4 + 7952080297 t^2 - 605052
   (REVIEW addendum): the four points form one orbit of Galois and the sign group. Exact once checked (item 4).
4. **Exact check over the number field.** `exact_check.py` (`exact_check_N30.txt`): fmpq_poly arithmetic in
   Q(sqrt D, i)(gam), no prime, no rounding: X^j Xi_4 = 0 for j = 1..30 in both conjugates; Xi_4 != 0. **Exact**
   (reproduced by the referee).
5. **Structure: the orbit ideal.** `orbit_ideal.py` (orbit to order 80, mod p = 10^15 + 37): 15 independent
   polynomials of degree <= 2 vanish on the orbit; K Kb and K gb - Kb g are constant; Q = K(g - i tau K)/2.
   This is where the helical axis was read off. Exact mod one large prime; superseded by 6-7.
6. **The helical ansatz and the all-orders proof.** `helical_flint.py` -> `helical_system.json`; Theorem A below.
   The ansatz is the general level-2 solution on a helical axis, not a restriction (verdict 1). **Exact, ACCEPTED.**
7. **Helical classification at all constants.** `helical_solve.py` (msolve), `certify_helical.py` (Singular,
   `qslib.singular.check_basis`, both inclusions); inputs and char-0 bases in `runs/` (the `*.ms.out` files are in
   git: force-added at the referee's merge, a457e4b; the referee's independent basis is
   `review/runs/hel_indep_0_basis.txt`):
   - symmetric system, guards C (non-Killing), y = gam, y - w = 2 bet: vdim 4 at p = 65521, 1073741789 and in char 0;
     char-0 basis `runs/helical_0_sym.ms.out`: 14 w = 51 y (so bet = -37 gam/28), h_F, h_FF, omega_F, l_FF linear in
     l_GG, 296551187647568 l_GG^2 - 5637080828074962 l_GG + 23792348353223299 = 0,
     20595391 y^2 + 68600 l_GG - 435512 = 0: exactly the candidate (both conjugates, both signs). Certified.
   - Every x-coefficient of the symmetric identities is purely real or purely imaginary, so the real/imaginary
     split is valid over C; the complex form (re + ii im, ii^2 = -1) gives vdim 8 = 4 x 2. Certified.
   - general (R4): `helical_flint_general.py` -> `helical_system_general.json` (omega_G, l_FG symbolic; complex form
     required, since mixed coefficients occur): vdim 8, omega_G = l_FG = 0, the same 4 points. Certified
     (`runs/helical_gen_cx_0.ms`).
   - C = 0 with x non-constant (general, complex form): unit ideal, certified. x constant gives Killing; y = w gives
     Q = 0 at x = 0 (the referee: no solution has y = w at all, so the guard Q != 0 is not needed).
   **Exact, ACCEPTED** (verdict 2; the referee's own derivation gives the same basis element by element).
   The derivation was also tested against the full field (`helical_family_test.py`, p = 101): 8 random points of the
   {L3b, L4} family give orbits that are helical to order 20 under hz.py, and Xi_4, X Xi_4, X^2 Xi_4 agree with the XI
   rational function at all 8.
8. **The real solution** (`solution_data.py`, `solution_data.txt`). Embedding sigma+ (k = 1, gam > 0):
   gam = 0.0087071, bet = -0.0115058, rho = -0.139305, h_F = -0.280547, h_FF = -0.808435, omega_F = 3.961015,
   l_FF = -2.878916, l_GG = 6.325810; W = 0.0348285; tau = 0.0317188; C = -0.280070; first pole of g/K at
   s = 2.96815; J = -x (0.0202129 x^2 + 0.0056610). In sigma- gam^2 < 0: not real. h_F < 0 in both.
   Solution along s: K = e^{i tau s}, g = K (x + i gam), x = -sqrt(-C) tan(sqrt(-C) s), Q = K^2 (x + i gam -
   i tau)/2, Q' = K^2 q1(x), J = j(x). Numerical to 1e-12 (from the exact values); a float64 integration of the
   export (`real_orbit.py`, `real_orbit_2.5.txt`) keeps Xi_4 constant to 6e-11 and matches the closed
   form to 1e-13. ACCEPTED (verdict 4).
9. **Census at all constants and all W, both charts.** Code: `census_slice.py` (the brief's census, sliced, int16
   storage; `--twist` for the twisted chart, `--fast` solves N_2 for l_GG), `../cluster/census.sh`,
   `census_merge.py`. Each census enumerates all F_p-points (gam, bet, rho, h_F, h_FF, omega_F, l_FF, l_GG) with
   gam bet != 0 (constants including 0), filters by N_2..N_12, then tests every non-Killing survivor by Hurwitz
   series to order 30. Table (`census_table.py` reads the committed merge outputs; `census_table.txt`):

   | p | chart | Killing control | non-Killing after N_12 (model (p-1)^2) | pass N_14 (model) | random pass N_16 (model) | survive to 30 (not helical) |
   |---|---|---|---|---|---|---|
   | 13 | k = 1 | 24,336 all survive | 130 (144) | 14 (10.0) | 2 (0.92) | 2 (0) |
   | 13 | twisted | 24,336 all survive | 128 (144) | 26 (9.8) | 0 (1.85) | 2 (0) |
   | 17 | k = 1 | 73,984 all survive | 258 (256) | 12 (15.2) | 0 (0.71) | 0 |
   | 17 | twisted | 73,984 all survive | 256 (256) | 10 (15.1) | 0 (0.59) | 0 |
   | 29 | k = 1 | 659,344 all survive | 850 (784) | 34 (29.3) | 4 (1.17) | 0 |
   | 29 | twisted | 659,344 all survive | 758 (784) | 16 (26.1) | 0 (0.55) | 0 |
   | 37 | k = 1 | 1,774,224 all survive | 1,316 (1,296) | 24 (35.6) | 0 (0.65) | 0 |
   | 37 | twisted | 1,774,224 all survive | 1,378 (1,296) | 30 (37.2) | 0 (0.81) | 0 |
   | 41 | k = 1 | 2,689,600 all survive | 1,584 (1,600) | 36 (38.6) | 0 (0.78) | 4 (0) |
   | 41 | twisted | 2,689,600 all survive | 1,550 (1,600) | 42 (37.8) | 0 (1.02) | 0 |
   | 53 | k = 1 | 7,595,536 all survive | 2,650 (2,704) | 34 (50.0) | 0 (0.60) | 2 (0) |
   | 61 | k = 1 | 13,395,600 all survive | 3,516 (3,600) | 48 (57.6) | 0 (0.79) | 0 |

   Sources: p = 13 `review/census/merge_p13.txt` (the referee's rerun; identical to the lane's and the brief's);
   p = 17 `brief/census_p17_K12_H30.txt` and `census_out/census_p17_twisted.txt`; p >= 29 the cluster logs
   `rounds/R14/cluster_out/M132_{C29,C29t,C37,C37t,C41,C53}/` and `rounds/R15/cluster_out/M132_{C41t,C61}/`.
   - **Survivors.** p = 13: (gam, bet, rho) = (4, 4, 9), (9, 9, 9) at c = (2, 2, 6, 1, 8) (k = 1); (1, 1, 5),
     (12, 12, 5) at c = (8, 0, 10, 4, 10) (twisted, nu = 2; `twist_test.txt`). p = 41 (k = 1, both conjugates):
     (11, 25, 10), (30, 16, 10) at c = (10, 40, 33, 20, 32); (18, 26, 39), (23, 15, 39) at c = (17, 10, 3, 5, 4).
     p = 53 (k = 1, one conjugate): (12, 22, 9), (41, 31, 9) at c = (22, 41, 18, 28, 19). All flagged helical
     (the census tests |K|^2 constant to order 12 along each survivor's orbit), and, stronger, **every survivor is
     exactly a reduction of P***: its (gam^2, gam bet, bet^2, rho, c) equals that of P* mod p under one square root
     of D (`census_match.py`, `census_match.txt`; exact mod p). Both conjugates are seen at p = 13 (one per chart)
     and p = 41 (both in k = 1); at p = 53 the other conjugate has gam^2 = 3, a non-square, and must appear in the
     twisted chart (C53t, running) as (g, b, rho) = (9, 43, 1), (44, 10, 1) at c = (33, 35, 2, 43, 4).
   - **Predictions met.** D is a residue mod 13, 37, 41, 53 and a non-residue mod 17, 29, 61; mod 37 gam bet = 0
     (bet = 0 there: outside the census domain); mod 41 gam^2 is a square in both conjugates (4 points in k = 1, 0
     twisted); mod 53 in one conjugate (2 in k = 1, 2 expected in the twisted chart). Every complete run matches.
   - **The random model holds roughly** (each even order one condition mod p): over the twelve runs, 316 random
     points pass N_14 (model 362) and 6 pass N_16 (model 10.4); the one excess (p = 13 twisted, 26 vs 9.8 at N_14)
     dies at N_16. A non-Killing family of dimension e >= 1 with F_p-points would add about p^e survivors to every
     order (at p = 61, 61 or more); beyond N_16 there are at most 4 random survivors in any run, none beyond N_18.
   - **Grade:** each condition exact mod p; the code is the lane's (the referee reran p = 13); "the non-Killing
     F_p-points of V(30) with gam bet != 0 are exactly the reductions of P*" is a CLAIM per prime.
10. **Ladder rungs 1 and 2** (k = 1 chart, the five symmetric constants on a random integer d-plane, seed 7;
    `gen_rung.py`, `../cluster/rung.sh`; unknowns gam, bet, rho, t_1..t_d; N_2..N_K with K = 2d + 10; guard gam bet
    of weight 4; target sum c_i KC_i).
    - **Rung 1** (d = 1, K = 12; inputs at most 6,732 terms, degree <= 32): `rab` = [1] at 65537 (84 s, 3.7 GB, 32
      cores) and 65521 (120 s, 3.4 GB); `kill` and `ctl` the same 15-element basis at each prime.
      `rounds/R14/cluster_out/M132_R1/`. CLAIM (two primes), REVIEW verdict 9.
    - **Rung 2** (d = 2, K = 14; N_14 has 43,673 terms, degree 36; inputs 2.7 MB, sha256 in
      `../cluster/SHA256SUMS_rung2.txt`, checked by the job; lint OK): `rab` = [1] (UNIT, `-g 1 -l 44`) at 65521
      (18,567 s = 5.2 h elapsed, 259,091 s cpu, 268 GB peak) and at 65537 (27,674 s = 7.7 h, 417,893 s cpu, 290 GB;
      preempted twice before); `kill` and `ctl` both BASIS with 27 elements at each prime.
      `rounds/R14/cluster_out/M132_R2/R2_31363497.txt` (65521), `rounds/R15/cluster_out/M132_R2/R2_31363490.txt`
      (65537). **CLAIM (two primes): every point of V over a random 2-plane of symmetric constants is Killing; so no
      non-Killing component of V has an image of codimension <= 2 in the 5-dimensional constant space** (with the
      usual deg/10^6 caveat for a random plane). Any non-Killing component lies over a constant set of dimension
      <= 2; the helical points (dimension 0) are consistent with this.
    - **Cost per rung** (32 cores): fixed constants (d = 0, K = 12) 1.3 s on 4 threads; d = 1: 84-120 s, 3.4-3.7 GB;
      d = 2: 5.2-7.7 h, 268-290 GB. From d = 1 to d = 2 the time grows by 155-330 and the memory by about 78. The
      same factors give rung 3 (6 unknowns, K = 16) about 800-2,500 h and about 20 TB: beyond the nodes (1.5 TB)
      and the 48 h limit by an order of magnitude each. R3 and R4 were therefore not submitted (orchestrator, with
      the lane's rule "stop if R2 takes over 6 h"). Heuristic extrapolation from two points.
11. **Positive control of the decisive read-out** (`gen_rung.py --d 0 --consts`, p = 65537): at the helical constants
    (one conjugate reduced mod p; k = 1 chart; unknowns gam, bet, rho; N_2..N_12) the main system has vdim 2 (the
    helical pair: rho = 18167, gam = -21256 bet, bet^2 = -45901; `fixed_helical_p65537_main.txt`), there is no
    Killing point, and the Rabinowitsch run with target sum c_i KC_i is NOT unit. So the rung pipeline does detect
    such points when they lie on its plane. Exact mod p; accepted (verdict 10).

## Proof that the candidate lies in V (all orders)

**Theorem A.** Let P* be the candidate (k = 1; gam with gam^2, bet = (gam*bet)/gam, rho and the five constants as in
`lane/exact_point.json`, in either embedding of Q(sqrt D)). Then X^j Xi_4(P*) = 0 for every j >= 1, and P* is not
Killing.

*Setting.* X is M126's field (Prop. 7.1) as exported by X64 (`swarm/X64/lane/r4_exact.json`): K' = g - 2 Kb Q,
Kb' = gb - 2 K Qb, g' = h_F K - 2 gb Q, gb' = h_F Kb - 2 g Qb, Q' = Q1, Qb' = Qb1, Q1' = Q2, Qb1' = Qb2,
J' = (Q2 Qb1 - Qb2 Q1)/(2i) + ImQQ3, all in the complexified sense (barred variables independent), with
omega_G = l_FG = 0. For mu in C^* let R_mu multiply K, g by mu, Kb, gb by 1/mu, Q, Q1 by mu^2, Qb, Qb1 by mu^-2 and fix
J. Every monomial of Q2, Qb2, ImQQ3, Xi_4 has U(1)-weight 2, -2, 0, 0 (`lane/u1_weights.py`, exact), so R_mu maps
integral curves to integral curves and Xi_4 o R_mu = Xi_4.

*The curve.* Put C = h_F - y^2 + 2 w y and, for x in C, u = x + i y, ub = x - i y, q = (u - i w)/2,
qb = (ub + i w)/2, q1 = i w u + w^2 + (C - x^2)/2, qb1 = -i w ub + w^2 + (C - x^2)/2. Q2 is affine in J with
J-coefficient i/Qb, so there is a unique rational j(x) with Q2(1, 1, u, ub, q, qb, q1, qb1, j) =
2 i w q1 + (i w - x)(C - x^2) (identity L3). Let Phi(x) = (1, 1, u, ub, q, qb, q1, qb1, j(x)).

*Lemma.* If the identities in x
  L3b: Qb2(Phi(x)) = -2 i w qb1 + (-i w - x)(C - x^2),
  L4 : J'(Phi(x)) = j'(x)(C - x^2)
hold, then for every solution x(s) of x' = C - x^2 with q, qb != 0 the curve gamma(s) = R_{e^{iws}} Phi(x(s)) is an
integral curve of X.
*Proof.* Componentwise, using the equivariance (the right-hand sides at gamma(s) are R-images of those at Phi(x)):
K = e^{iws}: K' = i w K and g - 2 Kb Q = e^{iws}(u - 2q) = i w K. Kb likewise. g = e^{iws} u:
g' = e^{iws}(i w u + x') and h_F K - 2 gb Q = e^{iws}(h_F - 2 ub q), with 2 ub q = (x - i y)(x + i y - i w) =
x^2 + y^2 - i w x - w y, so h_F - 2 ub q = C - x^2 + i w u: equal since x' = C - x^2. gb likewise (ub' = x').
Q = e^{2iws} q: Q' = e^{2iws}(2 i w q + x'/2) = e^{2iws} q1.
Q1 = e^{2iws} q1: Q1' = e^{2iws}(2 i w q1 + (i w - x) x') = e^{2iws} Q2(Phi(x)) = Q2(gamma) by L3; Qb1 by L3b;
J = j(x): J' = j'(x) x' = J'(Phi(x)) = J'(gamma) by L4 and weight 0. QED.

*Proof of Theorem A.* `lane/helical_check_candidate.py` verifies exactly, in Q(sqrt D, i)(gam) and for both
conjugates, with w = gam - 2 bet and y = gam: all x-coefficients of L3b (4), L4 (8) and of the numerator of
d/dx Xi_4(Phi(x)) (11) vanish; rho = q1(0); j(0) = 0. So Phi(0) is P* (g = i gam, Q = q(0) = i bet, Q1 = rho, J = 0),
and by the Lemma and uniqueness of integral curves the curve of X through P* is gamma, with x(s) the solution of
x' = C - x^2, x(0) = 0. Along it Xi_4(gamma(s)) = Xi_4(Phi(x(s))) is constant (XI). Hence X^j Xi_4(P*) = 0 for
j >= 1. P* is not Killing: KC1 = C != 0 (exact); also x is not constant (verdict 1). QED.

Independent confirmations: X^j Xi_4(P*) = 0 exactly for j = 1..30 by direct Hurwitz series over the number field
(`exact_check.py`); mod 13^4096 for j <= 40 (`newton.py`); M126's pre-reduction residuals vanish along the orbit
(`m126_check.py`); float64 integration (`real_orbit.py`); and, decisively, the referee's derivation of the level-<=4
conditions from the definitions, sharing no code with M126, X64 or this lane (REVIEW verdict 1).

## What this says about the structure (graded)

- **Exact:** level 4 is not rigid in the stellarator-symmetric class: there is an isolated (Jacobian rank 8) real
  elliptic non-Killing solution at special constants, far from any Killing solution (C = -0.28).
- **Exact:** its mechanism is a one-parameter reduction: helical axis + Riccati equation for Re(g/K); the level-3
  and level-4 equations and Xi_4 become polynomial identities in x; that system has exactly these solutions. On the
  helical family the layers cut 5, 2, 0 dimensions (`helical_layers.py`; verdict 3): level 4 without M126's (III)
  (constancy of Xi_4) has a 2-parameter family of helical solutions; (III) makes them isolated.
- **Exact (referees):** at level 5 the field obstructs them. The leading Laurent coefficient at the pole of the
  Riccati solution depends on the constants at level 4 (so a sporadic solution, 14 w = 51 y, can exist) but is a
  nonzero number at level 5, so no non-Killing helical germ satisfies level 5 at any constants (REVIEW addendum).
  This corrects my earlier "the obstruction at level 4 is the axis, not the field" (REVIEW, "Errors" 2): at level 4
  the field does not obstruct P*; at level 5 it does. P* is a truncation artefact.
- **CLAIM, combined (census + ladder):** after rung 2 and the census, a non-Killing point of V other than the helical
  four can only lie (a) over a constant set of dimension <= 2 (rung 2), and (b) on a component without F_p-points
  with gam bet != 0 at the tested primes (census). A component of positive dimension geometrically irreducible over
  Q has about p^e points, so (b) leaves mainly isolated orbits over number fields, or components defined over a
  number field without degree-1 primes at the tested primes. The census counts (item 9) show no sign of an extra
  family at any order.
- **Heuristic:** P*'s field Q(sqrt D) with large discriminant and heights about 10^13-10^25 looks like a random
  quadratic point of an overdetermined system; the structure is in the ansatz (7 unknowns, 23 equations), not in
  the numbers.
- **Exact, a closure obstruction at level 2:** M126's level-2 loop identity on a helical axis (kappa = 1, tau = w,
  omega_0 = y) is the mean of the Riccati equation, C = <x^2> >= 0; P* has C < 0. On a closed helical axis C > 0
  gives x = sqrt(C) tanh(...), not periodic, so the helical family collapses to C = 0, x = 0: Killing (verdict 5).

## The critic's test (`rounds/R14/critic.md`)

- **Top rung over C:** not reached. Measured: rung 1 [1] (two primes, 2 min), rung 2 [1] (two primes, 5-8 h,
  270-290 GB). The next rung costs about 20 TB by the measured growth: out of reach by plain F4. The exceptional set
  of (R4_sigma^hel) is pushed to constant sets of dimension <= 2 and stays unknown there; this alone does not answer
  the test.
- **Census:** done at seven primes, five in both charts (13, 17, 29, 37, 41) and two in the k = 1 chart (53, 61; the
  twisted charts rerun). No exceptional set in the constants or in W by construction; the only non-Killing survivors
  are the helical points, each predicted from P*. What can hide:
  - points whose reduction has gam bet = 0 mod p, or bad reduction, at a tested prime (P* itself at p = 37);
  - a component of positive dimension without F_p-points at all seven primes: unlikely if it is geometrically
    irreducible over Q (about p^e points; the counts show no excess); possible for a component defined only over a
    number field F if no tested prime has a degree-1 prime in F;
  - isolated orbits over a field F of degree d: seen at p with probability equal to the Chebotarev density delta of
    Frobenius elements with a fixed point (0.63 for S_d with d large, 1/2 for d = 2, 1/d for a cyclic field). With
    both charts at five primes and the k = 1 chart (about half the orbits) at two, the miss probability per orbit is
    about (1 - delta)^5 (1 - delta/2)^2: 0.003 for S_d-type, 0.02 for quadratic, 0.09 for cyclic cubic, 0.27 for
    cyclic quintic, 0.5 for cyclic of degree 10. Isolated orbits over cyclic fields of moderate degree are not
    excluded by any census. (Heuristic; the C53t and C61t reruns would multiply these by about (1 - delta)^2/(1 -
    delta/2)^2.)
- **A non-Killing candidate:** found, exact, real, elliptic: level 4 is not rigid in the symmetric class. It fails at
  closure (helix; tan pole; loop identity) and at level 5 (referees). So the route needs either (R4_sigma^hel) (with
  "a helix does not close") or (R5_sigma) (REVIEW, "Errors" 1); the latter is weaker and needs no statement about
  axes. Where a counterexample to (R4_sigma^hel) could live: the hiding places of the census item, over constant sets
  of dimension <= 2, and the stratum Q = 0 at both symmetry points (scope).

## The scope (brief item 3)

- W = 0 at a symmetry point: W = 4 Im(Kb g) is a first integral of X, so W = 0 on the whole germ; M126 defines a QS
  germ with W != 0 on the axis. Nothing to close (ACCEPTED, verdict 11).
- Q = 0 at a symmetry point (bet = 0): the symmetric chart Fix needs Q != 0 there (X has 1/Q). A germ with Q not
  identically zero has arcs with Q != 0, where the general (R4^hel) and (R5) apply at a non-symmetric base point; so
  this stratum is a blind spot of the symmetric census and ladder, not of the general statements. Q = Qb = 0 on an
  arc is closed: Killing at level 4 for real data, every sign of h_F; over C at level 5 (X73, graph 8af2d63b; extends
  M126 Thm 6). Not closed here: Q = 0 at both symmetry points with Q not identically zero, inside the symmetric
  class with its own chart.

## What failed or was not done, with scope

- **Top rung over C** (8 unknowns, K >= 18): not attempted. The measured growth (item 10) puts rung 3 at about
  20 TB; the top rung is further. The structure the brief hoped for (dilation, sign group, low degree in the
  constants) is already used in the rung inputs (k = 1 chart; N_j on Fix are defined over Q and free of i); other
  coordinates (the Killing family linear, eliminating the constants first) were not explored. Any decisive
  top-rung input must guard the helical points: 378254065877 omega_F^2 - 2889266257719 omega_F + 5509756883844
  (their omega_F minimal polynomial), and the slice where it vanishes needs a second run (REVIEW, Next steps 2).
- **Ladder beyond rung 2:** not run (cost above). What might still work: adding the level-5 conditions, which cut V
  further (the referees: they kill the helical points; REVIEW "Next steps" 3; X73's (R5) programme), or a
  structural argument.
- **Structure of V beyond the helical family:** no argument that every point of V has a helical axis.
- **Census statistics:** the N_14 pass counts are on average 13% below the random model (316 vs 362; the p = 13
  twisted chart above it, 26 vs 9.8). Not understood; it does not affect the survivor statement.

## Unfinished runs; pending cluster requests

All earlier requests have finished (C29, C29t, C37, C37t, C41, C41t, C53, C61, R1, R2). Running (resubmitted by the
orchestrator 3 Dec 07:50 with 24 h; they end after this lane; a referee addendum reads them):
- **C53t** (job 31463542; p = 53 twisted chart; 51 of 64 slices done in the first run, the 13 missing ones rerun).
  Expected: Killing control True; exactly **2 survivors**, (g, b, rho) = (9, 43, 1) and (44, 10, 1) at
  c = (33, 35, 2, 43, 4) (the conjugate of P* with gam^2 = 3, a non-square mod 53; `census_match.txt`), none
  other. Meaning: these 2 = p = 53 complete in both charts, as predicted; fewer = a fault in the census or the twist
  (check with `twist_test.py` adapted to p = 53); any other survivor = a new candidate (below).
- **C61t** (jobs 31463544, 31463546, 31463548; p = 61 twisted; 32 of 128 slices done, slices 0-63 and 96-127 rerun).
  Expected: Killing control True, **0 survivors** (D is a non-residue mod 61). Meaning: p = 61 complete in both
  charts; any survivor = a new candidate.
- The merge: `python -B swarm/M132/lane/census_merge.py <OUTDIR> <NSLICES>` (the last line of `cluster/census.sh`);
  slices finished in the first runs are skipped, not repeated.
- **A new candidate** (any survivor of all orders <= 30 that is not a reduction of P*; extend `census_match.py`):
  first test it at level 5 (X73's level-5 rows, graph c0286807; for a helical one the referees' engines; REVIEW
  "Next steps" 1), then lift it (`NEWTON_P=<p> [NEWTON_TWIST=1] lane/newton.py 256 40 g b rho c1..c5`), recognise
  it (`algdep.py`), and find its structure (`orbit_ideal.py`, adapting pick_prime and the point).

## Proposed graph changes (for the merge)

The round-14 merge has taken in Theorem A, the helical classification and the referees' level-5 results. New:
- **Under (R4^hel) [85a384b9], census evidence (CLAIM per prime):** extend the census bullet to p = 37, 41 (both
  charts) and p = 53, 61 (k = 1 chart): the non-Killing F_p-points of V(30) with gam bet != 0 are exactly the
  reductions of P* (4 at p = 41, 2 at p = 53, none at 37, 61; coordinates matched). Files:
  `swarm/M132/lane/census_table.txt`, `swarm/M132/lane/census_match.txt` (with their scripts),
  `rounds/R14/cluster_out/M132_{C37,C37t,C41,C53}/`, `rounds/R15/cluster_out/M132_{C41t,C61}/`.
  Requests M132/C37, C37t, C41, C41t, C53, C61.
- **Under (R4^hel) [85a384b9], ladder rung 2 (CLAIM, two primes):** no non-Killing component of V has an image of
  codimension <= 2 in symmetric constant space (k = 1 chart); `rab` = [1] at 65521 (5.2 h, 268 GB) and 65537
  (7.7 h, 290 GB), controls equal (27 elements). Files: `rounds/R14/cluster_out/M132_R2/`,
  `rounds/R15/cluster_out/M132_R2/`. Request M132/R2. It replaces the rung-1 bullet's role (rung 2 implies rung 1).
  A note: rung 3 is out of reach by plain F4 (about 20 TB by the measured growth).
- Both bear on (R5) [4033d044] through (R4^hel) => (R5).
- **Pitfall** (k = 1 census chart; for COMMON.md, the user's decision): sound (verdict 8).

## Ideas not pursued; next steps

1. **(R5_sigma) with the level-5 conditions in the inputs** (REVIEW, Next steps 3; X73 works on (R5)): at fixed
   level-4 data the level-5 constants enter linearly, so their consistency conditions are polynomials in the level-4
   variables. Added to a rung input they cut V; perhaps enough to make rung 3 or the top feasible, and the helical
   points need no guard there. 2-4 h for the inputs, cluster for the runs.
2. **The census at more primes** with level-5 as a filter after order 30: cheap per survivor. The census costs p^7
   (`--fast`); solving N_2 and N_4 for (l_FF, l_GG) by a resultant would give p^6. Half a day. It sharpens only the
   isolated-orbit estimates above.
3. **Other one-parameter ansaetze**: "|K| constant, tau not constant" is settled at level 5 by X73 (graph
   90f798f4: constant curvature => Killing); "u on a conic" is not: the referees' leading-order test (top
   x-coefficient of each level with all constants symbolic) decides such an ansatz at all constants in minutes.
4. **The N_14 deficit** (item "Census statistics"): a check whether the N_12 survivors are equidistributed in the
   constants; 1 h, from the cluster's slice JSONs or a p = 17 rerun on the workstation (15 min).
5. **Q = 0 at both symmetry points** inside the symmetric class: a chart with Q not inverted (M126 Thm 6's
   variables); 2-3 h.
