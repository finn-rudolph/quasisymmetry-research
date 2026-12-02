# M132 brief notes (brief writer, 2 Dec): brief written, launch recommended

**Closest earlier work.**
- X64 (`swarm/X64/lane/result.md`, `REVIEW.md`): the general (R4) by elimination, stopped at its gate; an F_13 and
  F_17 census at one fixed constant point. Its referee designed Job S, the stellarator-symmetric form at one constant
  point with W free.
- M128 (`swarm/M128/result.md`, `REVIEW.md`): packaged Job S. It found the sign-group quotient (ACCEPTED), and its
  referee found V zero-dimensional at fixed constants (CLAIM).
- Job S (`swarm/M128/REVIEW_JOBS.md`): ALL KILLING at one random symmetric constant point, both primes, CLAIM; about
  5 min and 13 GB on 32 cores. Its referee proposed the ladder in constant space (rung d: constants on a random
  d-plane, K >= 2d + 10).
- fable.md P2: the census with the constants as unknowns (no measurement).

**What is new.** All five symmetric constants and W are free at once. Neither Job S nor any ladder rung below the top
does this.

**First test** (cores 16-19, under 3 GB; scripts and outputs in `brief/`; exact mod p, internally checked).
1. `weights.py`: the field is weighted-homogeneous, with a one-dimensional dilation besides the U(1) rotation. The
   weights:
   - state: k 1, gam 2, bet 1, rho 2;
   - constants: h_F 2, h_FF 2, omega_F 0, l_FF 0, l_GG -2.

   On k != 0 one can set k = 1. The top rung is then 8 unknowns with K >= 18, instead of 9 unknowns with K >= 20.
   Intermediate rungs gain nothing from this for components that are rigid over their constants (a d-plane in the
   chart k = 1 then covers what rung d + 1 covers with k free, with the same number of unknowns).
2. `symconst_sizes.py` (`symconst_sizes_K12.txt`): N_2..N_12 with all constants symbolic, in the chart k = 1:
   - terms 515, 1,916, 5,810, 15,302, 36,219, 78,788 (factor about 2.2 per step at the end);
   - total degree 12, 16, ..., 32; joint degree in the constants 4 to 12;
   - extrapolated: N_18 about 5e5 terms, total degree 44;
   - the N_j are invariant under i -> -i (hash check), so they are defined over Q.

   Raw prolongation with symbolic constants needs 0.65 GB at order 12 and 1.5 GB at 14. At order 16 it was killed at
   3 GB. Higher orders are therefore taken pointwise.
3. `hurwitz.py`: X^j Xi_4 at single points by derivative sequences, valid mod 13 at orders above 13 (no factorials),
   0.18 s per point to order 20.
   - Self-test against the symbolic N_j at 80 random points: zero pattern, unit ratio and odd orders all agree.
   - Killing points give 0 at orders 1-20 (one point tested by the self-test; all 24,336 Killing grid points survive
     the symbolic N_2..N_12 in the census).
4. `census.py`: all F_13-points with gam bet != 0 and all constants, 1,872 x 371,293 = 6.95e8, in about 3 min
   (`census_p13_K12_H22.txt`, `census_p13_K12_H30.txt`).
   - Full grid: the non-Killing survivors after N_2, N_4, N_6, N_8 are 53.4M, 4.11M, 316k and 24.6k, against the
     random model's 53.5M, 4.11M, 316k and 24.3k. After N_10, N_12: 1,918 and 130 (model 1,870 and 144).
   - Killing points: 24,336. All survive.
   - Hurwitz on the 130, to order 30: 116 fail at N_14, 10 at N_16, 2 at N_18 (the random model). **2 survive every
     even order to 30.**
5. **The candidate.** The two survivors are one orbit of the sign group: (gam, bet, rho) = (4, 4, 9) and (9, 9, 9),
   constants (2, 2, 6, 1, 8) mod 13, KC1..KC4 = (6, 3, 12, 0), so not Killing.
   - `check_candidate.py`: X64's quotient model (r4_mod in 'quotient' mode, a different code path) gives
     X^j Xi_4 = 0 at the point for j = 1..16. A control with rho changed is nonzero.
   - `lift.py` (`lift_candidate_p13.txt`, `lift_candidate_p13_j36_e16.txt`), Hensel lifting:
     - the Jacobian of the 18 (or 24) conditions has rank 8 at every step;
     - the overdetermined system is consistent at each of 15 steps to 13^16, where chance would give 13^-10 per step;
     - so it is an isolated nonsingular point of V(36) over Q_13, hence algebraic.
   - `high_order.py` (`high_order_80.txt`): at the lift mod 13^5, X^j Xi_4 = 0 mod 13^5 for all j = 1..80, though the
     lift used only j <= 48. Xi_4 has valuation 1, so it is nonzero.
   - Rational reconstruction at 13^16 fails, so the point is not rational.
   - Evidence: exact mod 13 and 13-adic, internally checked, not refereed. Reality and the sign of h_F are unknown.
6. p = 17 census (`census_p17_K12_H30.txt`, 15 min, 1.1 GB): 4,352 x 1,419,857 = 6.18e9 points.
   - All 73,984 Killing grid points survive N_2..N_12.
   - The non-Killing survivors follow the random model: 4,446 after N_10, 258 after N_12 (model 4,350 and 256). All
     of them fail at N_14 (246) or N_16 (12).
   - **No non-Killing survivor at p = 17.** This is consistent with the p = 13 point being defined over a number field
     in which 17 has no prime of degree 1. It also bounds what else is there: no non-Killing component of positive
     dimension has many F_17-points.

**Likely failure point.** The top rung over C.
- Plain F4 there has 10 variables with the guard and the target, and inputs of degree about 40. Job S had 6 variables
  and degree 39.
- Counting monomials up to the F4 degree gives a factor of about 10^3-10^4 over Job S's 13 GB (heuristic; F4 matrices
  are far smaller than the full monomial count, but the factor is what grows). On that estimate the top rung is not
  feasible without a reformulation.
- Rung d = 1 is plausibly feasible on the cluster. Its cost is not measured: it needs more than the workstation's
  memory, as Job S did.
- So the lane risks ending with the census plus a rung or two. The census has no exceptional set in the data, but it
  sees only F_p-rational points.

**What the brief changed against the problem as given.**
- The candidate (item 5) comes first.
- The top rung uses the dilation: 8 unknowns, K >= 18.
- The census at the top rung comes first. It is measured, cheap, and has no exceptional set in the constants or W.
- The ladder's intermediate rungs are measurements towards the top, not the deliverable. Alone they repeat Job S's
  pattern: the exceptional set shrinks and stays unknown.
- The critic's test is written into the brief for each outcome.
- The scope strata (Q = 0 or W = 0 at both symmetry points) are named.

**Recommendation: launch, with the candidate first.**
- The census answers the critic's test better than any (R4) computation so far: every constant and every W, at the
  cost of rationality.
- At p = 13 it already produced its informative outcome: a non-Killing point at special constants that survives to
  order 80 and lifts 13-adically. If it holds in characteristic 0, (R4_sigma) is false at special constants over C.
  Level 4 is then not rigid in the symmetric class, and Job S's "ALL KILLING" was the generic picture only, as the
  critic warned.
- The brief now puts confirming or refuting this first (algebraic recognition, exact check, reality, sign of h_F, the
  structure that makes all orders vanish). Then come mapping the exceptional set at more primes, and the top rung
  over C.
- For the orchestrator:
  - X67 (closure at finite W) may want to know this. Its target identity must survive any real elliptic level-4
    solution of this kind.
  - The finding is unrefereed. A referee re-derivation of the candidate, with an independent code and another
    13-adic or exact check, is worth starting as soon as M132 confirms or characterises it.
