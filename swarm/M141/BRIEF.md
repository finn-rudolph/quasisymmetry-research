# M141: the stellarator-symmetric pressure census at level 4, with a level-5 filter

Brief by the brief writer (4 Dec). Problem agreed with the user (4 Dec): small-scale mod-p evidence for the pressure
case, so that we know we are trying to prove the right thing. The user's own question: **is decisive evidence as easy
to get with pressure as in vacuum, or not?** Origin: the proposal at the end of `swarm/M133/BRIEF_NOTES.md`, with the
corrections of `swarm/M133/REVIEW.md` (Alternative route); `swarm/M134/REVIEW.md`, Next steps; candidate 4 and P5 of
`rounds/R16/STRATEGY.md`.

## The problem

**Setting.** X28's near-axis hierarchy with pressure and current (X28 Theorem B, on the phi-independent particular
beta branch), in M23's variables: arclength s, eta = B0 = 1, nu != 0 the helical on-axis transform per unit length,
quadrupole variables P = kappa'/kappa - nu sigma and T = tau - I2 + nu/kappa^2 (`swarm/M23/theorem.md` Sec. 0-3 and 6;
engine `swarm/M23/engine_p.py`). X28/M23 order n is level n + 1 (`swarm/X71/REVIEW.md` verdict 1). Levels <= 4 are
the Riccati equation (K) and the conditions Q2 (level 3), C3 and Q3 (level 4).

**The reduced system** (the brief writer's first test, below; exact, one engine). On kappa != 0 and T != 0, levels
<= 4 are equivalent to the following. The state y = (kappa, kappa', P, P', P'', T, T') is an orbit of a vector field
X, given by kappa'' from (K), T'' from Q2 and P''' = -C_b/S from C3, with S = (P^2 + T^2)/T. Along the orbit one
polynomial Xi-hat vanishes. This is M23 Thm 3 with pressure.
- The constants are nu; b20, b11, b02, I2, pp (level 3); and lam = (c30, c12, j2, I4) together with c21 - c03
  (level 4).
- C_b and Xi-hat are affine in the level-4 constants; T'' contains only the level-3 constants.
- The polynomials are in `brief/runs/reduced_p.txt`.

**Stellarator symmetry.** kappa and T are even about a symmetry point s0, and P is odd. Then b11 = 0 and c21 = c03
(set to 0 by the gauge). The fixed set is Fix = (k0, P1, T0) = (kappa, P', T)(s0); there kappa' = P = P'' = T' = 0.
Xi-hat is even, so the odd derivatives vanish on Fix, and the conditions are

    N_2m := (X^(2m) Xi-hat)(s0) = 0,   m = 0, 1, 2, ...

The census space is Fix times the nine symmetric constants (nu, b20, b02, I2, pp, c30, c12, j2, I4): 12 coordinates,
with the guards k0 nu T0 != 0. A point is Killing iff it is a fixed point of X: the data are constant along s, and the
axis is a helix.

**Question.** At small primes p, at every symmetric constant:
1. Are the non-Killing F_p-points of V = {N_2m = 0 for all m} exactly the reductions of the known non-Killing
   families?
2. Does the level-5 filter (X28 order 4) leave anything beyond the known level-5 sets, and does level 6 kill what is
   left?
3. The user's question: how decisive is this evidence with pressure, compared with the vacuum census (M132), and at
   what cost per prime?

## What is known

- **Known non-Killing level-4 families with pressure.** Both are stellarator-symmetric, and both die at level 6
  [1c5c866f].
  - **X31's H = 0 component** (`swarm/X31/pressure_new_family.md` Sec. 1-2; constants in
    `swarm/X31/runs/pressure_frequency_solutions.json`).
    - Its axes are kappa^2 = A + sqrt(A^2 - 1) cos 2 omega (s - s0), with parameters (A, J, omega, nu) and one equation
      H = 0. So it is a 3-dimensional family.
    - T != 0 at both symmetry points, so the family lies on this chart. It is the positive control, and it passes
      (first test, item 4).
    - Level 5 forces nu = 2 omega and leaves a zero-dimensional set: an exact quotient over Q of dimension 58, with one
      physical point. That point fails level 6 (`swarm/X31/result.md` Sec. 3).
  - **M23's zero-quadrupole class** (Thm 6: P = T = 0 identically, 3 parameters). It lies off this chart: T0 = 0, where
    X is singular (`swarm/X71/REVIEW.md`, Errors). At level 5 it is cut to the curves F4 = D4 = 0 (Thm 7), and at
    level 6 it fails over Q.
- **The Killing points on Fix.**
  - They have P1 = 0 and T0 = nu (1/k0^2 - k0^2)/2.
  - Three conditions remain, all affine: T'' = 0 (solve for pp), and P''' = 0 and Xi-hat = 0 (solve for c30 and j2).
  - This leaves a 7-dimensional family, with k0, nu, b20, b02, I2, c12 and I4 free.
- **The vacuum analogue.** M132's census [4033d044] found P* [42a45e8c], a non-Killing point at level 4 that fails
  level 5.
  - Tools: `swarm/M132/lane/hz.py` (online Hurwitz series mod small p, with no factorials); `census_slice.py` (a
    filter by matrix products, sliced); `swarm/M132/cluster/census.sh`.
  - Its pitfall: a chart normalised by a group action misses F_p-orbits (`swarm/M132/result.md` item 6). The
    normalisations eta = B0 = 1 here are rational scalings; confirm that this pitfall does not apply.
  - The vacuum slice I2 = pp = I4 = 0 of this census is M132's problem in another chart. P*'s reductions should appear
    there wherever its coordinates in M23's chart are F_p-rational (unchecked). That would be a second control, and
    one that must fail the level-5 filter.
- **Level 5 with pressure** is X28 order 4.
  - EngineP fully symbolic at order 4 was killed at 2 GB (`swarm/X71/brief/sep_p_order4.txt`).
  - X31's fourth-order system on its family is affine in (e40, e31, e22, e13, e04, pp2); with symmetry presumably
    e31 = e13 = 0 (to be checked).
  - Bad primes come from EngineP's recurrence: f_n = (n + 1) c1/(n (n - 1) nu d), and V_n is divided by n. So p = 5
    degenerates from level 5 on, and p = 7 from level 7 on.

## The brief writer's first test (M133's gate), exact

Scripts in `swarm/M141/brief/`, outputs in `brief/runs/*_out.txt`. Each run takes under 4 s.

1. **The reduction holds with pressure** (`reduce_p.py`), on EngineP's output.
   - C3 becomes linear in P''' with coefficient S = (P^2 + T^2)/T; the P'''' terms cancel.
   - Xi = Q3 - 2 sigma D(C3) has P-order 3; the P'''' and P^(5) terms cancel.
   - Xi-hat has 3439 terms (vacuum: 1698) and P-order 2.
   - Degrees in the constants: Xi-hat is affine in lam and in c21 - c03, quadratic in b20, b02 and pp, and quartic
     in I2.
   - This turns X71's heuristic (a flow on M23's seven numbers with one constraint) into an exact reduction.
2. **Parity.** Every component of X and Xi-hat is even under the reflection (b11, c21, c03 odd). N_1 = 0 on Fix
   identically.
3. **Denominators** (`denoms.py`): powers of 2 only. Unlike M132's chart, which needs sqrt(-1) and so p = 1 mod 4, M23's
   chart is real: p = 7, 11, 13, 17, 19, ... are all usable through level 6 (p = 5 at level 4 only).
4. **Controls** (`controls_p.py`: Taylor series along X mod 1e9+7, to order 13).
   - X31's family, at three random F_p-points of H = 0 and at both symmetry points: Xi-hat vanishes to order 13.
   - Changing P1, T0, I4 or c12 by one breaks N_0.
   - Helices with pressure: X(y0) = 0, and every order vanishes.
   - Random symmetric points: every even order is nonzero, every odd order zero.
5. **Sizes** (`sizes_p.py`; cross-checked against the series at 5 points by `check_n2.py`). On Fix, with the constants
   symbolic:
   - N_0 has 415 terms and degree 1 in lam;
   - N_2 has 3843 terms and degree 2 in lam (15 lam-monomials);
   - on the vacuum slice they have 147 and 977 terms (`vac_slice.py`).
6. **No continuous dilation** (by hand). The normalisation eta = B0 = 1 uses both scalings, and Q2 contains terms of
   incompatible weights.

**Cost** (heuristic, from the structure above).
- **Size of the census space.** Solving N_0 for one constant of lam leaves 11 coordinates. In vacuum, in the same
  chart, it leaves 8, which is M132's count. The difference is the three profile constants I2, pp, I4.
- **Points, (p - 1)^3 p^8:**

  | p | points |
  |---|---|
  | 7 | 1.2e9 |
  | 11 | 2.1e11 |
  | 13 | 1.4e12 |
  | 17 | 2.9e13 |

- **Against M132** (vacuum):
  - p = 13: 7e8 points, 3 min on the workstation;
  - p = 41: 1.9e11 points, two 32-core jobs of 7-9 h;
  - p = 61 (fast mode): 3.1e12 points, two 32-core jobs of 6 h, 123 GB.
- **What follows.** p = 7 fits the workstation. p = 11 and 13 are cluster jobs at M132's p = 41 to 61 scale, with
  conditions 3-4 times larger. p = 17 is out of reach in this form.
- **A possible saving** (by hand, unchecked). lam enters X only through P''' = -C_b/S. Take P'''(s0) and P^(5)(s0) as
  coordinates. Then N_0, N_2, C3(s0) and C3''(s0) are four equations affine in lam, so lam can be solved for, and the
  census has 10 coordinates.
  - Check first that the 4x4 matrix has full rank.
  - Its zero locus is a stratum of its own.
- **At level 4 the non-Killing survivors are not finite.** X31's family gives about p^3 of them. A decisive count
  therefore needs level 5.

## What is wanted

1. **The census at all symmetric constants on this chart.**
   - Primes: p = 7 first, with every control. Then p = 11 and 13 (cluster). Further primes only if you find a
     formulation that makes them cheap.
   - Classify every survivor: Killing, X31's family, P* (vacuum slice), or other.
   - A membership test for X31's family follows from its formulas (by hand): A = (k0^4 + 1)/(2 k0^2), omega from T0,
     J from I2; then check P1, the other seven constants and H = 0.
   - Count against the random model, and X31's points against about p^3.
   - Every other non-Killing survivor is a candidate: take it to high order, look for it at other primes, and lift it.
   - Report a candidate at once in the status line, and also if it falls.
2. **The level-5 filter** on the non-Killing survivors, then level 6 on what passes. Build the filter pointwise or
   symbolically, as you see fit. Check it on X31's survivors (expected: only reductions of the 58-point level-5 set)
   and on P* (expected: it fails).
3. **The scope.** For each excluded stratum, say what it needs, and close T(s0) = 0 if that is cheap. The strata:
   - T(s0) = 0, zero quadrupole at the symmetry point (M23's class lies there);
   - k0 = 0, nu = 0, eta = 0;
   - the particular beta branch.
4. **The user's question, with numbers:**
   - the cost per prime and per level;
   - the primes reached;
   - what is decided;
   - how this compares with vacuum.

**Early test of failure** (first 1.5 h): the census at p = 7, complete, with the controls.
- Every Killing point must survive.
- X31's points must appear in about the expected number.
- If a control fails, the system or the code is wrong: say so and stop.
- If p = 7 cannot be finished, report the measured cost; that is already an answer to the user's question.

**If it succeeds as hoped.** At p = 7, 11 and 13, only Killing points, X31's family and P*'s reductions appear, and
levels 5-6 leave nothing beyond the known sets.
- This is the first evidence with pressure at all constants, with no exceptional set in the constants. (AX_p)
  [5120c321] has evidence on slices only.
- It supports, at CLAIM per prime: every stellarator-symmetric pressure germ of levels <= 6 with eta, kappa, nu and T
  nonzero at a symmetry point is Killing. Its axis is then a helix, and a closed one is a circle. That is the pressure
  analogue of M126 Cor. 3.1, which is not written down; say whether it is immediate.
- A counterexample could then still live:
  - on components with no F_p-points at the tested primes (isolated points such as P* are seen only at some primes;
    quantify this);
  - at T(s0) = 0, at eta = 0 or nu = 0, or off the particular beta branch;
  - near circular axes (Q6: X81, X72);
  - without stellarator symmetry;
  - for non-analytic fields, or where the near-axis series diverges.

**If a new non-Killing component passes level 5:** it is the first new candidate with pressure since M23 and X31.
Test it at level 6, for reality, and for closure.

**If it fails on cost:** the measured scaling per prime and per level answers the user's question, in the negative.

## Angle

None beyond the census itself. M133's gate (the system with symbolic constants, the fixed set and its parity, the
weights, the dimension) is passed by the first test above.

## Setup

In the repository, with the cluster; Opus, effort xhigh; cores 8-11, 3 GB on the workstation (`swarm/sw run`); time
limit 4 h from the start time the orchestrator adds below.

Start: 4 Dec 13:28. Memory share: 3 GB (X80 and, when resumed, X81 run beside you).

## Reading

- `rules/LANE.md`.
- `swarm/M23/theorem.md` Sec. 0-3 and 6, with `engine_p.py`.
- `swarm/X31/pressure_new_family.md` Sec. 1-2, and `swarm/X31/result.md` Sec. 3.
- `swarm/X71/REVIEW.md`: verdicts 1-5 and Errors.
- `swarm/M132/result.md`, items 1, 6 and 9, with its census code.
- The graph facts [1c5c866f], [e9ddaa30], [4033d044] and [42a45e8c] (`swarm/sw facts show <id>`).
- This lane's `brief/`.
