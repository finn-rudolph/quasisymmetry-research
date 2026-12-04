# M141 result: the stellarator-symmetric pressure census at level 4, with a level-5 filter

Lane M141, 4 Dec 13:28-18:45 (limit extended for a network outage 14:35-15:45). Code in `swarm/M141/lane/`, evidence
outputs in `lane/runs/`, cluster requests in `cluster/README.md`. Regenerable data in `lane/scratch/`. Evidence
levels as in `rules/COMMON.md`; "internally checked" means my own checks, no referee yet.

## Most important

1. **Characteristic-p saturation: a pitfall for every mod-p jet census.** Mod p the conditions
   N_2m = X^(2m) Xi-hat(s0) stop being independent beyond order about 2p.
   - At p = 7 the Jacobian rank of (N_0, N_2, ..., N_30) in the 12 census coordinates is 7 = p at every non-Killing
     survivor of a slice. It is also 7 at X31's points, whose true codimension is 9 (rank 9 there at p = 11, 13).
   - The rank grows by one per condition, from 1 at N_0 to p at N_(2p-2), and then stays flat to N_30: the
     conditions of order >= 2p add nothing. The same happens in vacuum: the 24 artefacts on the vacuum slice
     I2 = pp = I4 = 0 at p = 7 have rank 7 also in the 9 vacuum coordinates (`runs/jac_p7_vac_other.txt`).
     M132's vacuum census used p >= 13, so it is not affected; any census at a prime below its number of
     coordinates is.
   - So a census in d coordinates decides only for p comfortably above d. With pressure (12 coordinates) p = 7
     cannot decide: its full census leaves 10,212 survivors outside the known families, a 5-dimensional set of
     characteristic-7 artefacts.
   - At p = 11 and 13 the complete cluster censuses (C11b, C13b) also leave survivors outside the families: 1,008
     (tangent dimension 3) and 704 (tangent dimension 2, at 54 of 60 sampled). Their ranks stall at 9 and 10, below
     p. Empirically the final rank is (p + 7)/2 at p = 7, 11, 13 (7, 9, 10), and the leftover dimension is
     12 - (p + 7)/2. That predicts dimension 0 at p = 17 [heuristic, three primes].
   - Whether these sets are characteristic-p artefacts or genuine families is open until C17b (running) is read.
     A genuine family over Q would keep its dimension from prime to prime; these do not (5, 3, 2).
   - Every one tested fails level 5: 18 at p = 7 and 10 at p = 13 (5 with T constant, 5 with T varying).
   - Evidence: the ranks are exact mod p; the mechanism is heuristic (X^p acts as a derivation in characteristic p;
     the Hurwitz series ring over F_p is F_p[t_0, t_1, ...]/(t_i^p)).
2. **A new 3-dimensional family of non-Killing level-4 germs with pressure, with helical axes, and it dies at
   level 5.**
   - The germs: kappa = k0 and T = T0 constant, P = sqrt(C) tan(sqrt(C)(s - s0)), with
     C = nu^2 - nu^2/k0^4 + 2 T0 nu/k0^2 != 0.
   - The family is {R0 = R3 = 0, pp free}, with
     R0 = 13 I2 k0^2 - 14 T0 k0^2 - 37 nu and
     R3 = -36 I2^2 k0^4 - 30 I2 T0 k0^4 + 171 I2 k0^2 nu + 78 T0^2 k0^4 + 52 T0 k0^2 nu + 7 k0^6 - 25 k0^4 nu^2
     - 227 nu^2.
     b20, b02, c30, c12, j2, I4 are then determined rationally. Free parameters: (k0, nu, pp); T0 from a quadratic.
   - Its vacuum slice (I2 = pp = I4 = 0) is exactly M132's P* and its conjugates. The torsion is -(51/14) nu/k0^2,
     and k0^2 solves a quartic whose discriminant is 98^2 D, with M132's D = 71 * 593 * 1015356247.
   - **Level 5 kills all of it, by two lines.** The top coefficient (x^6, x = P) of the level-5 condition Q4 along
     the orbit contains no level-5 constant, and (5/108) nu^3 [Q4]_x^6 + 7 R0 = -320 nu. So on the family level 5
     forces nu = 0. This holds whatever the level-5 constants, e31 and e13 included.
   - Evidence: family and vacuum slice exact over Q (sympy and python-flint). Level 5 exact over Q, with one engine
     (M23's EngineP and the level-5 sources of `swarm/M23/engine_g0.py`). Internally checked: Killing positive
     control, msolve [1] at two primes, and point tests by a second specialisation of the engine.
   - Reading: the pressure analogue of M132's verdict 2b ("every non-Killing germ with a helical axis fails level 5").
     With pressure, the four helical points of vacuum open up into a 3-dimensional family, and level 5 still kills
     it.
3. **The complete p = 13 census (C13b) and the open candidate.**
   - Controls: every Killing point (35,644,128), every F_13-point of X31 (1,232) and every F_13-point of the
     helical family (1,456) survives.
   - It also leaves 704 non-Killing survivors outside both families: 392 with kappa and T varying, and 312 with
     kappa varying and T constant. None is on the vacuum slice.
   - Their tangent dimension is 2 at 54 of 60 sampled (3 at 6). All 10 tested fail level 5.
   - So at p = 13 nothing outside the two families survives level 5 among those tested. The status of the 704 at
     level 4 (artefact or a new 2-dimensional set) waits for C17b (p = 17, running, about 2 h of 12 at 18:04).
     The last slice of the first, failed C17 run had none.

## Results

1. **The census, code and controls** (`lane/jets.py`, `lane/field.py`, `lane/census.py`, `lane/merge.py`).
   - P-coordinates: the odd jets P1, P3, P5, ... at s0 are coordinates. Then every N_2m and C_2m = D^2m C3hat is
     affine in lam = (c30, c12, j2, I4), and C_2m = T0 P_(2m+3) + lower.
   - Stage 1 enumerates the 9 grid coordinates (k0, T0, nu, P1, P3, b20, b02, I2, pp) with float32 matrix products
     (exact). It solves N_0, C_0, N_2, C_2 for (lam, P5); all ranks are enumerated, so lower rank gives a plane etc.
     It imposes N_4 on every F_p-point of the solution set, then N_6 and N_8 symbolically.
   - The non-Killing survivors are then followed by online Hurwitz series to order 30-40. Asserts check that the two
     code paths agree (P3, P5, P7, P9 and N_0..N_8).
   - The Hurwitz evaluator agrees with the brief's `controls_p.py` at 6 random points to order 9
     (`lane/test_field.py`).
   - Positive control in every slice: the Killing points, counted independently, all survive. [exact mod p]
2. **p = 7, complete** (`runs/p7_merge.txt`).
   - 49 slices, 2,632 s on one core, 25,412,184 grid points.
   - Killing control: 403,368 expected, 403,368 found.
   - Non-Killing alive after N8, N10, ..., N18: 526,016, 84,148, 20,904, 11,924, 10,712, 10,536; then 10,516 from
     N20 to N30.
   - The survivors:
     - all 168 F_7-points of the helical family;
     - all 136 F_7-points of X31's family (both found exactly, by membership tests);
     - 10,212 others: 10,132 with kappa and T varying, 36 with P = 0, 24 with kappa constant, 20 with T constant.
   - The others are characteristic-7 artefacts: tangent dimension 5 at all 224 of one slice (`lane/jac.py`), and all
     18 of a sample fail level 5 (`runs/level5_p7_sample.txt`). [exact mod 7; "artefact" heuristic]
3. **p = 11, sub-slice** (b20, b02, I2) = (0, 3, 6) at all other coordinates (`runs/p11_sub39_census.txt`).
   - Alive after N6, ..., N16: 121,396, 11,044, 1,020, 96, 22, 4; then 2 from N18 to N40. Each step to N12 cuts by
     about 1/11.
   - The 2 survivors are exactly the 2 helical points of the sub-slice (`lane/helical_enum.py`). Jacobian rank 9, so
     tangent dimension 3, the family's.
   - Level 5 fails at both. [exact mod 11]
4. **The helical family** (`lane/helical_p.py`, `helical_solve.py`, `helical_exact.py`, `helical_vacuum.py`,
   `helical_enum.py`; outputs `runs/helical_*_out.txt`).
   - On kappa, T constant, (K) gives P' = P^2 + C, and KPP vanishes identically.
   - T2expr, C3hat and Xi-hat along the orbit are even polynomials in x = P, giving 2 + 3 + 4 coefficient equations.
   - T2 gives (b20, b02) (determinant 12 k0^16 nu^2). The C3 and Xi-hat coefficients are affine in lam; a 4 x 4
     minor has determinant -2^20 3^9 T0^8 k0^94 nu^18, never 0 for p > 3.
   - The bordered 5 x 5 minors are T0^2 nu^2 k0^8 R0 times a monomial, a monomial times R3, and a third one. The
     third is divisible by R3 after substituting I2 from R0 (flint, exact).
   - A second derivation of levels <= 4, EngineHel (`lane/engine_hel.py`, EngineP on the helix), vanishes at the
     family's points and not at nearby non-members.
   - F_p-points of the family: 168 (p = 7), 880 (p = 11), 1,456 (p = 13), 4,216 (p = 17; 3,944 non-Killing).
     Hurwitz checks of samples: Xi-hat jets vanish to order 30, and kappa and T are constant. [exact]
   - P*'s reductions (the brief's second control) are not F_p-rational in this chart at p = 7, 11, 13, 17: no family
     point lies on the vacuum slice there. At 11 and 17, D is a non-square; at 7 and 13 the further roots
     (k0^2 = a, then k0) are not rational. So that control is replaced by the exact statement that the family's
     vacuum slice is P*. [exact mod p]
5. **Level 5** (`lane/level5.py` at census points; `lane/helical_level5.py` on the helical family).
   - `level5.py` takes EngineP at level(4) with the level-<=4 constants numeric and the level-5 constants e40..e04,
     j4, pp2 symbolic (sources beta3, bS[3], IS[5] from M23's engine_g0.py). It evaluates C42, C43, Q4 as Hurwitz
     series along the census orbit; a point passes iff the linear system is consistent mod p. About 20 s per point.
   - Controls of `level5.py` (p = 13): EngineP's C3 and Q3 vanish along the census orbits (an independent check of
     the reduced system); 3 Killing points pass; X31 points fail, as X31's theorem predicts.
   - The helical family fails, exactly, by the identity of main finding 2 (`runs/helical_level5_free_out.txt`).
     msolve agrees: [1] mod 65521 and mod 1073741789, guards T0, C, with e31, e13 free.
   - Killing control (`runs/helical_killctl_out.txt`): the helix is then the single point x = 0. At 4 Killing points
     the x^0 rows of levels <= 4 vanish and the level-5 rows are consistent.
   - Point tests: 4 random members mod 10007, the 2 p = 11 survivors and 3 p = 7 helical survivors fail.
   - X31: 30 of its F_13-points fail level 5, with the level-4 control true at all (`runs/level5_x31_p13.txt`).
   - e31 = e13 = 0 (the brief's "to be checked"): not needed. The failure holds with them free.
   - Level 6 is not built: EngineP lacks the order-5 sources. It was not needed for the families.
6. **Cluster p = 11, 13, 17.**
   - First submissions C11, C13, C17: the computations ran, but every slice overwrote one file. The cause was a
     quoting bug in `cluster/census.sh`, now fixed and tested on the workstation.
   - The surviving last slice of each, all with the Killing control True:

     | p | slice grid | non-Killing survivors to order 40 | helical shape | X31 | other |
     |---|---|---|---|---|---|
     | 11 | 8.9e7 | 135 | 54 | 42 | 39 |
     | 13 | 1.7e8 | 94 | 46 | 40 | 8 |
     | 17 | 3.9e8 | 32 | 16 | 16 | 0 |

   - Elapsed for the whole grid on 32 cores: 26 min (p = 11), 65 min (p = 13), 90 min (p = 17).
   - C13b (complete, 1 h 40 on 32 cores; `rounds/R16/cluster_out/M141_C13b/`):
     - grid 8,340,725,952; Killing control 35,644,128 = 35,644,128;
     - non-Killing alive after N8, N10, ..., N20: 49,348,344, 3,803,936, 296,704, 25,584, 5,280, 3,552, 3,408; then
       3,392 from N22 to N40;
     - survivors: 1,456 HEL (all), 1,232 X31 (all), and 704 others (392 kappa-var T-var, 312 kappa-var T-const);
     - Jacobian at 60 of the others: rank 10 at 54, 9 at 6 (`runs/jac_c13b_other.txt`);
     - level 5 at 10 of them: all fail, level-4 control true (`runs/level5_c13b_other.txt`).
   - C11b (complete, 33 min; `rounds/R16/cluster_out/M141_C11b/`):
     - Killing control 12,884,080 = 12,884,080; X31 624 of 624; HEL 792 of 792;
     - 1,008 others (kappa-var T-var), tangent dimension 3 at 40 of 40 sampled (`runs/jac_c11b_other.txt`).
   - C17b (31661490): running at hand-over.

## The user's question: is decisive evidence as easy with pressure as in vacuum?

**No. It costs more in three ways, but each is affordable:**
- one cluster job per prime (1-2 h on 32 cores) instead of minutes on the workstation;
- primes from 17 on, because p = 7, 11 and 13 leave positive-dimensional leftovers;
- level 5 for every decisive statement, because level 4 has positive-dimensional non-Killing families.

The numbers are measured unless marked:

| | vacuum (M132) | pressure (this lane) |
|---|---|---|
| census coordinates | 8 | 12 (9 enumerated; lam and P5 solved affinely) |
| smallest prime that decides | 13 used | 17 or more (7, 11, 13 leave 5-, 3-, 2-dim leftovers) |
| grid points at p = 13 | 7e8 | 8.4e9 |
| census at p = 7 | - | 2.5e7 points, 44 core-min (one core) |
| census at p = 13 | 3 min, workstation | 1 h 40 on 32 cores (C13b; about 53 core-h) |
| census at p = 17 | done | 9.9e10 points; C17b running (the failed C17 took 90 min) |
| non-Killing level-4 solutions | four helical points (P*) | two 3-dim families (X31, helical) and more? |
| level 5 | needed for P* | needed always; 20 s per census point, seconds per family |

Per-stage rates on one core:
- stage 1 (N_0, C_0, N_2, C_2, N_4): about 2.5e5 grid points/s;
- Hurwitz series: about 1.4e3 points/s to order 40.

What is decided, at p = 13 (C13b), for stellarator-symmetric germs with k0 nu T0 != 0 on this chart:
- every non-Killing F_13-point of levels <= 4 (to order 40) lies on X31's family, on the helical family, or in a
  704-point set of tangent dimension 2;
- the helical family fails level 5 (exact); X31's family fails level 5 except a 0-dimensional set (58 points),
  whose one physical point fails level 6 (X31's result);
  and the 10 sampled points of the 704 fail level 5.

What is not decided: the 704. If C17b shows nothing outside the two families, they are characteristic-13 sets, and
p = 17 is the decisive prime. That is two or three cluster jobs per prime, against minutes in vacuum.

## Structure (graded)

- **Why pressure is harder: more coordinates, so a larger prime, and positive-dimensional level-4 families.**
  - The census space has 12 coordinates against 9 in vacuum in the same chart (the profile constants I2, pp, I4).
  - By main finding 1 the smallest decisive prime grows with the number of coordinates. So the cost grows twice:
    p^9 grid points, at a larger p.
  - [heuristic, with exact data at p = 7, 11, 13, 17]
- **Level 4 is not decisive with pressure; level 5 is cheap on families.**
  - On a family with explicit orbits, levels <= 5 become polynomial identities in the orbit variable. Their top
    coefficients are short and free of the new constants: here 3 terms, giving nu = 0 at once.
  - The same mechanism probably decides any family whose orbit is an explicit Riccati or trigonometric curve. X31's
    family (kappa^2 harmonic) is the next candidate for this treatment.
  - [heuristic]
- **The random model holds until the counts reach the families (plus the artefacts).**
  - Each N_2m cuts by about 1/p: p = 11 sub-slice to N12; the p = 13 and p = 17 slices to N14 (N8 to N14:
    1.03e6, 79,639, 6,421, 599 at p = 13; 1.34e6, 78,936, 4,557, 292 at p = 17).
  - Then the counts stall within a few orders at the family points plus, for p <= 13, the artefacts.
  - [exact counts; reading heuristic]

## Failures and scope

- **p = 7, 11, 13 do not decide** (main finding 1): leftovers of tangent dimension 5, 3, 2 outside the families. The p-adic Newton lift
  (`lane/lift.py`) is inconclusive at such degenerate points: it fails also at X31's points, which are genuine.
- **The first cluster runs failed** by my quoting bug (slice names single-quoted inside `sh -c`). Fixed: names
  expanded, JSON written atomically, the merge reads only slice files. Tested on the workstation
  (`lane/test_census_sh.py`).
- **Scope of the census** (brief item 3). It covers stellarator-symmetric germs with k0 nu T0 != 0 at the symmetry
  point, on X28's particular beta branch, with eta = B0 = 1. Not covered:
  - **T(s0) = 0.** Not cheap: T'' = T2expr itself has a 1/T term, not only C3. Its numerator at s0 is a nonzero
    affine function of (b20, b02, pp, P1); the Ti-degrees are T2expr 1, Cb 2, Xi-hat 3.
    - A regular orbit through T(s0) = 0 needs that numerator to vanish at s0 (its derivative vanishes by parity).
      Then T''(s0) solves a quadratic: a regular-singular analysis of the jets [heuristic].
    - M23's zero-quadrupole class lies here.
    - What it needs: the system multiplied by powers of T, the T-jets as extra coordinates, and a census of its own.
      About one lane.
  - **k0 = 0**: an inflection at s0. P = kappa'/kappa and the Frenet frame fail; it needs another chart.
  - **nu = 0**: the recurrence divides by nu.
  - **eta = 0**: excluded by the normalisation.
  - **Other beta branches**: X28 Thm B's phi-dependent ones.
  - **The chart-normalisation pitfall of M132 (item 6) does not apply.** The census fixes no group orbit, all 12
    coordinates are enumerated, and eta = B0 = 1 are rational scalings (the brief, by hand; not rechecked). The
    completeness controls agree: all Killing points, all X31 points and all helical points mod 7 are found.
- **The helical result is restricted to C != 0.** At C = 0 the symmetric orbit is the Killing point.

## Unfinished runs, pending cluster requests

- **C17b (31661490)**: running at hand-over (submitted 15:57, 12 h limit). Read-out: the merge lines in
  slurm.out (Killing control; HEL found / enumerated, expected 3,944; X31 found / enumerated, expected 3,088;
  OTHER count) and `merged_other.json`.
  - No OTHER: the 704 at p = 13 were characteristic-13 sets, and p = 17 decides level 4 up to the two families.
  - OTHER present: run `lane/jac.py 17 40` on them. Tangent dimension 2 would make a new family at level 4. Then
    run `lane/level5.py 17 12` on them.
- C13b and C11b are complete (Results 6).
- What to do with OTHER survivors: `lane/jac.py p 40 merged_other.json` (tangent dimension, ranks by order) and
  `lane/level5.py p 12 merged_other.json [nmax]` (20 s per point).
- Level 6 is not built.

## Ideas not pursued

- **X31's family by the orbit-polynomial method** (as EngineHel for the helix). kappa^2 = A + sqrt(A^2 - 1)
  cos 2 omega (s - s0) is an explicit curve. Levels <= 6 along it become identities in cos, and their top
  coefficients may kill the family at level 5 or 6 in a few lines, as for the helix. About 1-2 h with EngineP.
- **A proof of the saturation bound.** Show that in characteristic p the ideal of {X^n f (y0)}_n is generated by
  the n < c p, for a polynomial vector field X and f. Candidates: the p-curvature, and divided powers in the Hurwitz
  ring. A test case at no cost: vacuum (M132's 8 coordinates) at p = 7, where the bound predicts artefacts. About
  2 h.
- **The T(s0) = 0 stratum**: a census with T multiplied through and the regular-singular condition at s0. About one
  lane.
- **Level 6** (EngineP's order-5 sources). Only needed if a census survivor outside the families passes level 5.
- **Multi-prime cross-check of the p = 13 artefacts.** If C17b shows nothing outside the families, a referee might
  still want p = 19 (about 4e11 points, 3-4 h on 32 cores by the measured rates) as a second decisive prime.
