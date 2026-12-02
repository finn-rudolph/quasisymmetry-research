# M132: the stellarator-symmetric (R4) at all symmetric constants and all W

Brief by the brief writer of the R14 panel lanes. The user chose this lane on 2 Dec from the round-14 strategy panel
(`rounds/R14/strategy/fable.md` P2), after the result of Job S and the ladder its referee proposed
(`swarm/M128/REVIEW_JOBS.md`, Tools).

## The problem

M126 reduced the vacuum QS germs through level 4 (W != 0, Q != 0 on the axis) to the integral curves of a vector field
X on 9 dimensions with 7 constants, along which one function Xi_4 is constant [7f4c1a9f]. (R4) [da2ce361] asks whether
every such curve is Killing; a Killing elliptic germ has a helical axis, which cannot close (M126 Cor. 3.1).

In the stellarator-symmetric class omega_G = l_FG = 0, and every symmetric solution passes a symmetry point, where the
state lies in the 4-dimensional set Fix = (k, gam, bet, rho) (K = Kb = k, g = i gam, Q = i bet, Q' = rho, J = 0;
W = 4 k gam is free) and the odd X^j Xi_4 vanish (M128 REVIEW verdict 2, ACCEPTED). Let

  V = { (k, gam, bet, rho; h_F, h_FF, omega_F, l_FF, l_GG) : k gam bet != 0,  X^(2m) Xi_4 = 0 for all m >= 1 }.

**(R4_sigma) at all constants:** is every point of V a symmetric Killing point (KC1 = ... = KC4 = 0, M128
`gen_jobS.py`; M128 REVIEW verdict 3, ACCEPTED)? Or: where in the constants does it fail, and with which states?

Job S decided this at one random constant point (ALL KILLING, CLAIM; `swarm/M128/REVIEW_JOBS.md`). That excludes
only non-Killing components that dominate the constants. By the dimension count (M128 REVIEW, "What it answers") any
genuine non-Killing component lies over a proper subset of the constants, where Job S is blind by design. This lane
is about that subset: **no constant and no value of W may be fixed in the final statement.**

## What is known (pointers)

- **The reduction and its symmetries** (all ACCEPTED in `swarm/M128/REVIEW.md`, verdicts 1-3): Fix, the vanishing of
  the odd orders for every order, the sign group G of order 4 and the quotient chart (X, B, Z, rho) =
  (k^2, bet^2, k gam bet, rho), the Killing conditions and the Rabinowitsch read-out. Tools: `swarm/M128/gen_jobS.py`,
  `readout.py`, `review/field_symmetries.py`, `review/series_fix_check.py`, `review/hyperplane_probe.py`; model
  `swarm/X64/lane/r4_mod.py` with `r4_exact.json` (read-only; ACCEPTED as input, `swarm/X64/REVIEW.md` verdict 1).
- **Job S** (one constant point, W free): unit ideal at both primes in about 5 min, 12-13 GB, 32 cores. At fixed
  constants V is zero-dimensional (CLAIM, hyperplane probe). Statement and scope: `swarm/M128/REVIEW_JOBS.md`.
- **The ladder** (`swarm/M128/REVIEW_JOBS.md`, Tools): constants on a random d-plane, truncation K >= 2d + 10; a unit
  ideal at rung d excludes every non-Killing component whose image in constant space has codimension <= d.
- **M126 Theorem 7** (`swarm/M126/lane/result.md` Sec. 7d): a symmetric Killing germ has a first-order non-Killing
  deformation through level 4, obstructed only at second order from jet order 12. Expect non-reduced structure at the
  Killing points for small K.
- **The census at fixed constants** (X64, general (R4), p = 13, 17): the counts follow the random-condition model;
  what an F_p-census can and cannot see is in `swarm/X64/REVIEW.md`, "What it answers" item 3.

**From the brief writer's first test** (scripts and outputs in `swarm/M132/brief/`; exact mod p, internally checked):
1. **The dilation** (`weights.py`, from the exact export): X is weighted-homogeneous with weights k 1, gam 2, bet 1,
   rho 2 (W 3) and h_F 2, h_FF 2, omega_F 0, l_FF 0, l_GG -2 (plus the U(1) rotation). On k != 0 the dilation
   normalises k = 1 with no stratum lost. So the top of the ladder is **8 unknowns (gam, bet, rho and the five
   constants), K >= 18**, not 9 unknowns and K >= 20. Two constants (omega_F, l_FF) are dilation-invariant.
2. **Sizes with all five constants symbolic**, chart k = 1 (`symconst_sizes.py`, `symconst_sizes_K12.txt`): N_2..N_12
   have 515, 1,916, 5,810, 15,302, 36,219, 78,788 terms, total degrees 12 + 4(m - 1), joint degree in the constants
   4-12. The N_j on Fix are free of i, so they are defined over Q (denominators are powers of 2 only). Raw
   prolongation with symbolic constants needs 0.65 GB at order 12, 1.5 GB at 14, and more than 3 GB at 16.
3. **The census works at the top rung.** `census.py` enumerates all F_13-points of the 8-dimensional space
   (6.95e8 points, gam bet != 0, all constants including 0), filters by matrix products, and checks the survivors to
   high order by Hurwitz series (`hurwitz.py`: derivative sequences, no factorials, valid mod small p; checked against
   the symbolic N_j). About 3 min at p = 13. Positive control: all 24,336 Killing grid points survive every
   condition. The non-Killing survivors follow the random model: 130 after N_12 (model 144), 14 after N_14 (11);
   after N_16 two random ones (0.85), which fail at N_18, and the two of item 4.
4. **A candidate.** Two non-Killing survivors do not follow the model: they survive every even order to 30
   (`census_p13_K12_H30.txt`). They are one orbit of the sign group, at
   (gam, bet, rho) = (4, 4, 9), (h_F, h_FF, omega_F, l_FF, l_GG) = (2, 2, 6, 1, 8) mod 13, with KC1..KC4 = (6, 3, 12, 0).
   - X64's quotient model, a different prolongation code, agrees: X^j Xi_4 = 0 there for 1 <= j <= 16
     (`check_candidate.py`).
   - It lifts 13-adically (`lift.py`, `lift_candidate_p13.txt`, `lift_candidate_p13_j36_e16.txt`): the Jacobian of
     the 18-24 conditions has rank 8 of 8 at every step, and the overdetermined linear system is consistent at each
     of 15 steps, up to 13^16. So it is an isolated nonsingular point of V(36) over Q_13, hence an algebraic point over
     Q-bar.
   - At the lift mod 13^5, X^j Xi_4 vanishes mod 13^5 for all 1 <= j <= 80 (`high_order.py`, `high_order_80.txt`),
     although the lift used only j <= 48. Xi_4 itself has valuation 1.
   - Its coordinates are not small rationals (rational reconstruction mod 13^16 fails), so the point is defined over
     a number field of degree > 1.
   - At p = 17 the census (6.18e9 points, 15 min, `census_p17_K12_H30.txt`) finds no non-Killing survivor beyond
     order 16. The random model holds there (258 after N_12, model 256), and all 73,984 Killing points survive.

   **Read with care**: exact mod 13 and 13-adic, internally checked only, not refereed. If it holds in
   characteristic 0 and at all orders, it is a rigid non-Killing stellarator-symmetric solution of levels <= 4 at
   special constants: (R4_sigma) at all constants is then false over C. That is exactly the place Job S could not see.
   Whether it is real, and whether h_F < 0 there, is unknown.

## What is wanted

0. **First, the candidate** (item 4 above).
   - Is it a genuine point of V in characteristic 0, at all orders? To find out, recognise it algebraically, for
     example by 13-adic lifting to high precision and lattice reduction on a weight-0 invariant such as omega_F or
     l_FF. Find it again at other primes where it reduces, and verify it exactly over its number field.
   - Then explain why every order vanishes. A rigid point satisfying 40 conditions in 8 unknowns needs a reason:
     find the structure (an invariant set of the flow, a symmetry, a conserved quantity).
   - Is it real (real k, gam, bet, rho and constants under some embedding)? If so, what is the sign of h_F, and what
     is the solution: its axis curve, |K|, the data along s?
   - How many such orbits exist? The census at further primes counts them.
   - Report it at once in the status line if it holds, and also if it falls.
1. **Decide (R4_sigma) at all constants over C** (mod two primes: CLAIM), or find where it fails. The top rung is the
   target. Plain F4 there (10 variables with guard and target, inputs of degree about 40) is, by a crude extrapolation
   from Job S, several orders of magnitude beyond Job S; the brief writer did not measure it. Look for structure that
   makes it small (the dilation, the sign group, the low degree in the constants, coordinates in which the Killing
   family is linear, eliminating the constants first, a fibration over Fix). If the top rung stays out of reach,
   measure the highest rung of the ladder that is in reach (Job S pipeline, cluster requests) and state the cost of
   the next one.
2. **The census at all constants**, at several primes p = 1 mod 4 (13, 17, 29, ...: the generator needs sqrt(-1)
   mod p) and to an order where random survivors are negligible. Every non-Killing survivor is a candidate: test it
   to high order, at other primes where it reduces, and try to lift it (its constants are explicit).
3. **The scope.** The statement needs W != 0 and Q != 0 at a symmetry point. Say what the strata Q = 0 and W = 0 at
   both symmetry points need (the field has 1/Q; another chart), and close them if it is cheap.

## The critic's test (`rounds/R14/critic.md`), answered in advance

- **Top rung over C succeeds:** every stellarator-symmetric level-<=4 germ with W != 0 and Q != 0 at a symmetry point
  is Killing, at every constant (mod two primes). A symmetric counterexample could then live only at W = 0 or Q = 0
  at both symmetry points, or in characteristic 0 where both primes reduce badly. These are explicit hypotheses, not
  data. It is a second route to (N_sigma) [7f470209], independent of Theorem 1's crossing conditions, and the first
  evidence that level 4 is rigid at every constant.
- **Census only:** no exceptional set in the constants or in W, by construction. A non-Killing component can hide
  only if it has no F_p-points at every tested prime: unlikely for a component of positive dimension (about p^dim
  points), possible for isolated dilation orbits (at least about 1/degree chance per prime to be seen; quantify it).
  Say which of these remains, explicitly.
- **Ladder rungs only:** the exceptional set shrinks to codimension > d and stays unknown. This alone does not answer
  the test; report it as a measurement towards the top.
- **A non-Killing candidate (the first test found one, item 4):** explicit special constants and states. It is the
  first concrete object where the (R4) route to (N_sigma) fails at level 4. Then:
  - level 4 is not rigid in the symmetric class, and the near-axis route needs level 5 or closure;
  - such an object, if real and elliptic, must fail at level 5, at closure, or at Theorem 1's crossing conditions,
    since (N_sigma) is at CLAIM by that route (`swarm/ORCH/review_R14_composed_claim.md`);
  - where a counterexample could live is then no longer an unknown subset of constants. It is a list of explicit
    points: those the census and the lift find, and those without rational points at the tested primes.

## Setup

- Agent: Claude Opus 5.5, effort xhigh, in the repository. Rules: `rules/LANE.md` and `rules/COMMON.md`.
- Cores 4-7 (`swarm/sw run M132 ...` pins them). Memory 3 GB (`SW_MEM_GB=3`); X67 runs on cores 0-3.
- Time limit: 4 hours from the start: 2 Dec 12:37 (2 Dec).
- The cluster through `swarm/sw ask` (`rules/LANE.md`, Cluster); the orchestrator submits your requests at once (the user, 2 Dec).
- `result.md`: what was decided at which rung and which primes, with commands and outputs; the census tables; the
  critic's test answered as above.

## Reading

`rounds/R14/critic.md`; `swarm/M128/REVIEW_JOBS.md` (the statement, its scope, the ladder); `swarm/M128/REVIEW.md`
verdicts 1-3 and 6 and "What it answers"; `swarm/M128/gen_jobS.py`; `swarm/X64/REVIEW.md` "What it answers" item 3;
this lane's `brief/` scripts. M126 `lane/result.md` Sec. 7 and 7d only as needed.
