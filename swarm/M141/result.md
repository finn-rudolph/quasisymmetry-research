# M141 result: the stellarator-symmetric pressure census at level 4, with a level-5 filter

Lane M141, 4 Dec 13:28-17:28. Files in `swarm/M141/lane/` (code), `lane/runs/` (evidence outputs), `cluster/` (C13,
C17, C11). Regenerable data in `lane/scratch/` (not in git). Evidence levels as in `rules/COMMON.md`; "internally
checked" means my own checks only, no referee.

## Most important

1. **Characteristic-p saturation, a pitfall for every mod-p jet census.** Mod p the conditions
   N_2m = X^(2m) Xi-hat(s0) stop being independent beyond order about 2p. At p = 7 the Jacobian rank of
   (N_0, N_2, ..., N_30) in the 12 census coordinates is 7 = p at every non-Killing survivor of a slice, and also
   7 at X31's points, whose true codimension is 9 (rank 9 there at p = 11 and 13). A census in d coordinates decides
   only for p comfortably above d. With pressure (12 coordinates) p = 7 cannot decide: it leaves a 5-dimensional set
   of characteristic-7 artefacts (about 200 non-Killing survivors of all orders <= 30 per (b20, b02) slice, all
   failing level 5). p = 13 is the first decisive prime (cluster C13). [ranks: exact mod p; the mechanism
   (p-curvature: X^p acts as a derivation; the Hurwitz series ring over F_p is F_p[t_0, t_1, ...]/(t_i^p)):
   heuristic]
2. **A new 3-dimensional family of non-Killing level-4 germs with pressure: helical axes.** kappa = k0 and T = T0
   constant, P = sqrt(C) tan(sqrt(C)(s - s0)) with C = nu^2 - nu^2/k0^4 + 2 T0 nu/k0^2 != 0. The family is
   {R0 = R3 = 0, pp free}, with
   R0 = 13 I2 k0^2 - 14 T0 k0^2 - 37 nu,
   R3 = -36 I2^2 k0^4 - 30 I2 T0 k0^4 + 171 I2 k0^2 nu + 78 T0^2 k0^4 + 52 T0 k0^2 nu + 7 k0^6 - 25 k0^4 nu^2
        - 227 nu^2,
   and b20, b02, c30, c12, j2, I4 determined rationally. Free parameters: (k0, nu, pp), with T0 from a quadratic.
   - Its vacuum slice (I2 = pp = I4 = 0) is exactly M132's P* and its conjugates: the torsion is -(51/14) nu/k0^2,
     and k0^2 solves a quartic whose discriminant is 98^2 D, with M132's D = 71 * 593 * 1015356247.
   - Every member tested fails level 5, also with the odd level-5 constants e31, e13 left free.
   - The p = 11 census sub-slice found exactly this family's points and nothing else.
   [family and vacuum slice: exact over Q; level 5: CLAIM, see Results 5]

## Results

(PENDING)

## The user's question: is decisive evidence as easy with pressure as in vacuum?

**No, but it is within reach: one cluster job per prime instead of minutes on the workstation, primes from 13 on
instead of any prime, and level 5 always.** Numbers (measured unless marked):

| | vacuum (M132) | pressure (this lane) |
|---|---|---|
| census coordinates | 8 | 12 (9 enumerated, 4 constants and P5 solved affinely) |
| smallest prime used | 13 | 13 (p = 7: no, saturation; p = 11: borderline) |
| grid points at p = 13 | 7e8 | 8.4e9 |
| time at p = 13 | 3 min, workstation | estimate 20 core-h (cluster C13, 32 cores) |
| p = 7 | - | 2.5e7 grid points, (PENDING) core-min on 1 core |
| p = 17 | done (both charts) | 9.9e10 grid points, estimate 190 core-h (C17) |
| non-Killing level-4 solutions | four helical points (P*) | at least two 3-dim families (X31, helical) |
| level 5 needed | for P* only | for every decisive statement |
| level 5 per census point | - | 20 s (EngineP numeric, `lane/level5.py`) |
| level 5 on a family | - | 2 s for the equations (EngineHel) + msolve |

Per-stage rates (one core): stage 1 (N_0, C_0, N_2, C_2, N_4 by float32 matrix products and batched elimination)
about 2.5e5 grid points/s; Hurwitz series about 1.4e3 points/s to order 40. Per prime the cost is p^9 times the
stage-1 rate, plus N_6, N_8 symbolically on about p^9 survivors of N_4 (p = 11 sub-slice: 6.5 s stage 1, 445 s
Hurwitz from N_6 on when N_6, N_8 are not symbolic).

What is decided (PENDING C13).

## Structure (graded)

- **Why pressure is harder than vacuum, in one line: more coordinates, so a larger prime, and positive-dimensional
  level-4 families.** The census space has 12 coordinates against 9 in vacuum in the same chart (the profile
  constants I2, pp, I4; M132's census had 8 after solving one equation, here 9 grid coordinates after solving four). By item 1 of the main findings the smallest decisive prime grows with the number of
  coordinates, so the cost grows twice: p^9 grid points at a larger p. [heuristic, with exact data at p = 7, 11, 13]
- **Level 4 is not decisive with pressure.** There are at least two 3-dimensional non-Killing families at level 4,
  X31's and the helical one (item 2); in vacuum the helical solutions were four points. Every decisive statement
  needs level 5. On a family with explicit orbits the level-5 test is cheap and exact (EngineHel: the level-5
  conditions are polynomials in P along the orbit; 2 s), at a census point it is 20 s. [internally checked]
- **The helical family is the pressure deformation of P*.** P* (M132) is the vacuum slice; with pressure the four
  points open up to a 3-dimensional family with pp free and (k0, nu) free, T0 and I2 tied by R0 = R3 = 0. Like P*
  it fails level 5, so it says nothing against (N) with pressure. [exact / CLAIM]
- **The random model holds above the saturation order.** p = 11 sub-slice: each N_2m from N_6 to N_12 cuts by about
  1/11 (1.33e6, 121,396, 11,044, 1,020, 96); the cut weakens at N_14 (22), where the order reaches about 2p. [exact
  counts; reading heuristic]

## Failures and scope

- **p = 7 does not decide** (main finding 1). Its survivors (outside the Killing points, X31 and the helical family)
  are characteristic-7 artefacts: tangent dimension 5 at every one tested, all 18 of a sample fail level 5. The
  p-adic Newton lift (`lane/lift.py`) is inconclusive at such degenerate points (it fails also at X31's points,
  which are genuine).
- **Scope of the census** (brief item 3). It covers stellarator-symmetric germs with k0 nu T0 != 0 at the symmetry
  point, on X28's particular beta branch, with eta = B0 = 1. Not covered:
  - T(s0) = 0. Not cheap: the T-equation itself is singular there, not only C3. T'' = T2expr has a 1/T term whose
    numerator at s0 is a nonzero affine function of (b20, b02, pp, P1) (`brief/reduce_p.py`; Ti-degrees: T2expr 1,
    Cb 2, Xi-hat 3). A regular orbit through T(s0) = 0 needs that numerator to vanish at s0 (its first derivative
    vanishes by parity), and then T''(s0) solves a quadratic: a regular-singular analysis of the jets [heuristic]. M23's zero-quadrupole class lies here.
    What it needs: the system multiplied by powers of T, with P- and T-jets as coordinates, and a separate census
    on that stratum; about one lane.
  - k0 = 0 (inflection of the axis at s0: P = kappa'/kappa and the Frenet frame fail; another chart), nu = 0 (the
    recurrence divides by nu), eta = 0 (the normalisation), other beta branches (X28 Thm B's phi-dependent ones).
  - The chart normalisation pitfall of M132 (item 6) does not apply: the census fixes no group orbit, all 12
    coordinates are enumerated, and eta = B0 = 1 are rational scalings (brief, by hand; not rechecked). The
    controls agree: every Killing point and every point of the helical family found where checked.

## Unfinished runs, pending cluster requests

(PENDING)

## Ideas not pursued

(PENDING)
