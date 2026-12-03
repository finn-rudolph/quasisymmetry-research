Last updated 2026-12-03 14:25 by M136 (Claude Opus 5.5); ST2 (top of stratum 2) and S1R3 still running at the lane's end; ST1 out of memory

# M136 result: the stellarator-symmetric (R5) at all constants, by exact stratified elimination

## The main findings (put first)

1. **The brief's W_n are degenerate on KC1 = 0; L2's non-unit was an artefact.** The 2x2 coefficient minor of the
   pivot rows 0, 1 of the m-system is `2048 * KC1 * gam^3 * bet^16`, and on KC1 = 0 the coefficient parts of rows 0
   and 1 are proportional, so every W_n = det(rows 0, 1, n) equals `+-E1 * mu_n` there (E1 the m-free combination of
   rows 0, 1). Hence {KC1 = 0, E1 = 0} (codimension 2) lies in V(W_2, ..., W_n) for every n: with N_2, N_4, N_6 a
   0-dimensional spurious set at rung 2 (L2: non-unit, 1,692 elements at both primes) and a 3-dimensional one at the
   top, so the brief's top-rung input could never give [1]. The W_n stay necessary conditions: a [1] with them is
   still decisive (the brief writer's rung 0 and rung 1 stand). [exact polynomial identities mod 65537,
   `lane/degenerate.py`]

   **L2 read out exactly** (`lane/l2_readout.py`, `l2_readout.txt`; -l 2, both primes, the same result): by S1R2
   ([1], same plane and equations, target KC1) every non-Killing point of L2 has KC1 = 0, hence lies in
   V(N_2, N_4, N_6, KC1, E1) or has KC2 = 0 as well. On L2's plane cut by KC1 = 0 (4 unknowns):
   (A) {N_2, N_4, N_6, E1} with gam bet T != 0 is zero-dimensional, 4,646 points with multiplicity (vdim 74,336 of
   the weighted Rabinowitsch ideal = 16 x 4,646; 1,410 leading monomials); (A2) none of them has KC2 = 0: [1];
   (B) none satisfies stratum 2's exact conditions D_3..D_7: [1]. So L2's non-unit answer is exactly this spurious
   set, and none of its points lies in V5. [exact at 65537 and 65521 for (A), (A2), (B); "L2's set = (A)" rests on
   S1R2, a CLAIM]
2. **The exact formulation: the Killing conditions peel off four strata.** Put S_j = {KC1 = ... = KC_(j-1) = 0}, with
   KC_i imposed by substituting hF, rho, hFF in turn (each KC_i is affine in its variable with a unit coefficient
   there). On S_j the rows 1..j-1 of the m-system have coefficient parts proportional to row 0 (factor
   c bet^(2r) (gam - 2 bet)^r), giving pure conditions E_1..E_(j-1), and the minor of rows 0, j is KC_j times a unit
   (a constant times gam^a bet^b). On S5 = Killing all rows 0..7 are proportional and every E vanishes. Therefore

   > V5 minus Killing = union over j = 1..4 of (S_j minus {KC_j = 0}), and on S_j minus {KC_j = 0} the consistency
   > of rows 0..7 is EQUIVALENT to E_1 = ... = E_(j-1) = 0 and det(rows 0, j, n) = 0 for j < n <= 7.

   Geometrically: **the strata are the orders of stationarity of the slope a = g/K at the symmetry point.** On S_j,
   D^k a = 0 at Fix for k < j and D^j a = KC_j times a unit, j = 1..4 (`lane/slope_strata.py`, `slope_strata.txt`:
   D^k a computed with the generator's own prolongation, exact mod 65537 and 65521; by hand: Da = KC1,
   `lane/slope.py`). So S_j = {a stationary to order j - 1 at the symmetry point, not to order j}, and Killing =
   D a = ... = D^4 a = 0 there, the case of X73's stationary-slope argument. [exact mod p;
   `lane/chain.py`; `lane/stratum.py` asserts every proportionality and every pivot factorisation symbolically for
   each input it writes; the E_r, D_n agree with the numeric Hurwitz rows of `brief/l5w.py` at random stratum points
   up to units, `lane/xcheck_strata.txt`]
3. **Strata 3 and 4 are decided at ALL symmetric constants:** every point of V5 with gam bet != 0, k = 1 and
   KC1 = KC2 = 0 is Killing. [CLAIM: [1] at 65537 and 65521; S4 on the workstation, 0.1 s (`lane/s4_top.txt`); S3 on
   the cluster, ST3: 358 s / 23.7 GB and 494 s / 22.7 GB (`rounds/R15/cluster_out/M136_ST3/`); controls kill = ctl
   at both primes] On S4 the structure is visible: every equation is KC4 (N, E) or KC4^2 (D) times a small
   cofactor (degree 4-17), and the cofactors alone, with gam bet != 0 and no target, are already [1]
   (`lane/s4_cofactors.py`, `.txt`, -l 2, both primes): V5 meets S4 exactly in its Killing hypersurface KC4 = 0.
   The cofactors are small enough (E1' is affine in Lam = lFF + omF^2 + gam^2 lGG with a constant coefficient) that
   an exact proof over Q looks within reach (not done).
4. **Stratum 2: only isolated non-Killing points can remain.** Stratum 2 (KC1 = 0, KC2 != 0: Da = 0 != D^2 a at
   the symmetry point; 7 unknowns gam, bet, rho, hFF, omF, lFF, lGG) is [1] on rungs 1, 2 and 3 of its free constants
   (hFF, omF, lFF, lGG) and on all seven coordinate slices x = c (S2C, one random integer c per unknown, the same at
   both primes). A positive-dimensional component of V5 in S2 minus Killing has a coordinate that is not constant on
   it, and a generic value of that coordinate meets it; so **every non-Killing point of V5 in stratum 2 is an
   isolated point of V5** (rung 3, also [1], is implied by this). [CLAIM, two primes each;
   S2C adds the genericity of the slice values (heuristic: an integer chosen at random misses a finite exceptional
   set). Costs: rung 3 (S2R3) 1 h 35 - 1 h 54, 148-164 GB; the seven slices of S2C 34 s - 56 min, 4.3-108 GB each,
   2 h 36 per prime (`rounds/R15/cluster_out/M136_S2R3/`, `M136_S2C/`)]
5. **Stratum 1 on rungs 1 and 2.** Stratum 1 (KC1 != 0, i.e. Da != 0 at the symmetry point; P* lives here) is [1]
   on a line and on M132's 2-plane of constants (S1R2: 224-556 s, 20-23 GB), at both primes (CLAIM). **The top of
   stratum 1 is out of reach for plain F4:** ST1 (8 unknowns, 65537) was killed at 380 GB after 4 h 53, in F4 degree
   22 with a 818,190 x 2,842,498 matrix (degree 21 had run through matrices of 1.6 M columns); ST1 at 65521 was then
   cancelled (`rounds/R15/cluster_out/M136_ST1/`). Still running at the lane's end: S1R3 (rung 3), ST2 (top of S2).
6. **Positive control:** at P*'s constants (rung 0, 65537) stratum 1 with the level-4 equations only (N_2..N_12) is
   NOT unit (exact, 5 leading monomials): the stratum-1 pipeline sees P*; with the level-5 E, D: [1]. Stratum 2 at
   level 4 is [1] there (P* has KC1 != 0). [`lane/pstar_control.txt`]
7. **Cost.** Level 5 makes the ladder much cheaper than level 4 (rung 2: 20-23 GB against M132's 268-290 GB), and
   the strata cut the top into pieces of 8, 7, 6, 5 unknowns. Stratum 1 at the top (8 unknowns) is the remaining
   obstacle: on the workstation its 5-unknown slices already exceed 2.6 GB, and rung 1 -> 2 grew memory about 30-fold.

So (R5_sigma) at all constants (k gam bet != 0 at the symmetry point) now stands as follows (CLAIM throughout):
it holds on strata 3 and 4 (D a = D^2 a = 0 at the symmetry point) at every constant; on stratum 2 only isolated
points of V5 can be non-Killing; on stratum 1 (the generic case D a != 0) no non-Killing component has a constant
image of codimension <= 2. What remains open: isolated points in S1 or S2 at special constants (as P* was at level 4),
and components of S1 with constant image of codimension >= 3. The census corollary (seven primes, the brief) is the
evidence against isolated points. The top of S1 is beyond plain F4 at 380 GB (ST1 died in degree 22); ST2 (running)
would settle stratum 2's isolated points.

## Results, evidence levels, files (all in `swarm/M136/lane/` unless noted)

1. **Structure of the top-rung system** (`structure.py`, `charts.py`, `subst_test.py`, `subst_test2.py`): unknowns
   gam, bet, rho, hF, hFF, omF, lFF, lGG (k = 1). N_2, N_4, N_6: degree 12, 16, 20; W_2..W_7: degree 17..27. The only
   common sign symmetry is (gam, bet) -> -(gam, bet). Dilation weights (from the field equations): k 1, gam 2, bet 1,
   rho 2, hF 2, hFF 2, omF 0, lFF 0, lGG -2; the charts bet = 1 and gam = 1 have higher degrees than k = 1. lFF, lGG
   enter J' only as (l(A,B) + omF^2): at Fix lFF + omF^2 + gam^2 lGG; in that chart N_2, N_4, W_2, W_3 are affine in
   lGG (non-unit coefficients) and KC4 = c gam bet^2 Lam + (no l). [exact mod p, internally checked]
2. **Non-reduced Killing locus** (`kc_jac.py`): at random Killing points the Jacobian of N_2..N_12, W_2..W_9 has rank
   3, all from N_2, N_4, N_6; every W_n has zero differential there. [exact mod p, three points]
3. **Pivot degeneracy and the chain of strata** (`degenerate.py`, `chain.py`): main findings 1, 2.
4. **Generator** `stratum.py PICKLE J OUT` (input: `build_l5.py --top --nmax 9 --Kxi 8 --dump`; the lane copy of the
   brief writer's generator with `--top`, `--dump`, `--tgt KC1`). Options: `--plane d` (rung: free constants on a
   random integer d-plane, seed 7; for j = 1 byte-identical to `build_l5.py --d d --tgt KC1`, checked at d = 1),
   `--fix`, `--drop` (slices and controls), `--echart`, `--lam`, `--kcchart`, `--hyper`, `--minors`, `--hrows`,
   `--dumpeqs`. Cluster driver `swarm/M136/cluster/strat.sh` (modes S<j> top, S<j>p<d> rung d, S<j>c coordinate
   slices), input hashes `cluster/SHA256SUMS_strat.txt`.
5. **Decisions** (rab = Rabinowitsch with target KC_j, guard gam bet, weights 4; -l 44, unit answers at p > 2^15
   sound; controls kill = ctl exact):

   | stratum | unknowns | rung | 65537 | 65521 | cost | file |
   |---|---|---|---|---|---|---|
   | S4 | 5 | top | [1] | [1] | 0.1 s, 0.3 GB | `s4_top.txt` |
   | S3 | 6 | top | [1] | [1] | 358-494 s, 23-24 GB (32 thr) | ST3 logs |
   | S2 | 4+1 | line | [1] | [1] | 9 s, 0.5 GB (4 thr) | `s2_rung1_p*.txt` |
   | S2 | 4+2 | 2-plane | [1] | [1] | 78-101 s, 9 GB | S2R2 logs |
   | S2 | 3+3 | 3-plane | [1] | [1] | 1 h 35 - 1 h 54, 148-164 GB | S2R3 logs |
   | S2 | 6 each | 7 coordinate slices | [1] x 7 | [1] x 7 | 2 h 36 per prime, peak 102-108 GB (lFF slice) | S2C logs |
   | S1 | 3+1 | line | [1] | [1] | 7-8 s, 0.7 GB (4 thr) | `s1_rung1_p*.txt` |
   | S1 | 3+2 | 2-plane | [1] | [1] | 224-556 s, 20-23 GB | S1R2 logs |
   | S1 | 3+3 | 3-plane | running | running | | S1R3 |
   | S2 | 7 | top | running | running | | ST2 |
   | S1 | 8 | top | out of memory | cancelled | killed at 380 GB after 4 h 53, F4 degree 22 | ST1 log |

   All CLAIM (two primes each).
   Exact (-l 2) at both primes: the L2 read-out (main finding 1; `l2_readout.txt`).
6. **Positive control at P*** (`pstar_control.sh`, `.txt`): main finding 5.
7. **Line check** (`qslib.calibrate` on the S1 input): guard weight 4 uses 4.1x less CPU than 1.
8. **Slope** (`slope_strata.py`, `.txt`; `slope.py`, `.txt`): on S_j, D^k a = 0 (k < j) and D^j a = KC_j x unit at
   Fix, j = 1..4 (Da = KC1; D^2 a = 4 i gam KC2 on KC1 = 0; D^3 a = (4 gam / bet)(Q0 Q2 - Q1^2) on S3). [exact mod
   two primes; symbolic for j <= 3]
9. **H rows** (`hrows_test.txt`, `xcheck_h.txt`): see "What failed". [numeric mod 1000037 and exact mod 65537,
   internally checked]

## What this says about the structure (graded)

- (exact) The m-system's coefficient matrix along the orbit drops rank exactly where the Bishop slope is stationary,
  and the Killing conditions KC1..KC4 are the successive pivot minors. Any formulation with fixed pivot rows has
  spurious components on the degeneracy locus; the cure is to stratify by the pivot minors (or to use all minors).
- (heuristic) S3 and S4 are tiny (the stationarity conditions E_r are strong); S1 is the generic stratum and carries
  the whole difficulty, as at level 4 (P* lies in S1, with Re a solving a Riccati equation x' = KC1 - x^2).
- (heuristic) A counterexample to (R5_sigma) with gam bet k != 0 at a symmetry point would have to be an isolated
  point of V5 in S1 or S2, or a component of V5 in S1 whose constant image has codimension >= 3 (>= 4 if S1R3 gives
  [1]); on a closed stellarator-symmetric axis the generic symmetry point is in S1 (Da != 0 there).

## What failed, with scope

- The brief's W_n at rungs >= 2 and at the top (L2, LT, LTQ, L3): cannot give [1] (finding 1). LT, LTQ, L3 were
  cancelled; L2's non-unit is read out and explained (finding 1), it is not a result about V5.
- The sign-group chart (v = gam/bet, B = bet^2): degrees up by one; not run beyond generation (LTQ cancelled).
- The cubic m kept as unknowns (`mform.py`, the rows themselves instead of determinants): rung 1 killed at 2.6 GB
  against 4.5 s for the determinant form (the Killing component gains a dimension).
- Strata 1 and 2 at the top on the workstation: slices with 5 unknowns already exceed 2.6 GB. None of these changed
  the growth (all on slices, 65537, 4 threads): the target-variable chart (`--echart`, <= 1.5x), the Lam chart, the
  full KC chart (`--kcchart`, e_i = KC_i: halves the terms; on identical slices it saves memory, 1.3-1.5x where both
  charts finish, and it finishes 5-unknown slices of S1 and S2 at 2.0-2.3 GB where the plain chart exceeds 2.6 GB,
  NOTES 24; useful, not decisive), monomial changes (<= 2
  degrees), extra 3x3 minors (`--minors`), variable orders, longer equation lists (rung 1 and cluster EQX: ST3 and
  S1R2 with X8_R9 used the same memory), a random hyperplane (`--hyper`). Every equation is irreducible.
- **The H rows** (`hrows_test.py`, `xcheck_h.py`, `build_l5.py --hrows`, `stratum.py --hrows`): X73's L5_H22,
  L5_H13, L5_H31 are linear in (mFFF, mFGG, hFFF, hFFFF), hFFF and hFFFF being new profile constants. They add
  conditions (at random Fix points the augmented rank is reached at truncation n = 1 instead of 2) and Killing
  points stay consistent (control). With m eliminated by the pivot rows, the new equations are 3x3 minors in
  (hFFF, hFFFF, 1) of degree 19-24 (the lowest, G(H22_0, H13_0, H13_1), degree 19 against D_2's 17); they agree with
  the numeric 5x5 determinants up to units (`xcheck_h.txt`). No speed-up: S1 rung 1 7.4 s with and without, the
  5-unknown slices of S1 and S2 still exceed 2.6 GB. (At Fix H22_1 = 0 and H31_k = +-H13_k.)

## Scope

The statement needs, at the symmetry point used: k != 0 (the chart k = 1 by the dilation), gam != 0 (W = 4 k gam !=
0) and bet != 0 (Q != 0). It leaves out the germs for which every symmetry point has K = 0, W = 0 or Q = 0 there.
It is about V5 (the level-4 Xi conditions and the level-5 W-equation); the H-equation is not used in the decisions
(V5 contains the true level-5 set, so [1] statements hold for it a fortiori). Rows up to order 7 and N_2..N_6 only:
necessary conditions, so a [1] is decisive; a non-unit answer would need more rows. Unit answers are with
probabilistic linear algebra (-l 44) at p > 2^15, which is sound for [1]; non-unit read-outs (L2, P* control) with
-l 2.

## Unfinished runs and pending requests

Still running at the lane's end (14:59, 3 Dec): ST2 (S2 top) and S1R3 at both primes (65537 restarted after a
preemption); answers go to `INBOX.md`. ST1 ran out of memory (380 GB, degree 22) and its second prime was cancelled. What each would change is in `NOTES.md`,
RESUME HERE. Measured growth per unknown: S3 1.1 GB at 5 unknowns -> 24 GB at 6; S2 0.5 GB at 4 -> 9 GB at 5 ->
148-164 GB at 6 (rung 3; coordinate slices 4-108 GB); S1 0.7 GB at 4 -> 23 GB at 5. Extrapolated (not measured):
S1R3 ~ 300-500 GB (at the 380 GB limit), ST2 ~ 2-4 TB, ST1 ~ 50-100 TB (confirmed in kind: ST1 died at 380 GB in
degree 22). So ST2 is not expected to finish within 380 GB; ST2 in the KC chart (Ideas 0) would be the next attempt for stratum 2's isolated points. M132's C53t and C61t (twisted census reruns) were still running
at the lane's end: their survivors, if any, go through `brief/l5w.py` (the W filter) as the brief asked; by the
census corollary none is expected. For twisted-chart survivors the Fix state and constants are those of
`swarm/M132/lane/census_slice.py` (the `--twist` branch, around line 430), to be passed to `l5w.run_point`; then
`l5w.consistency(rs, p, N, ms=('mFFF', 'mFGG'), rows=('L5_W12',))` must show augmented rank > rank for a non-Killing
point to fail level 5 (as for P*'s reductions in `brief/test1_controls.txt`).

## Ideas not pursued, and what I would try next

0. **Use the KC chart for every further S1/S2 run** (`stratum.py --kcchart`; `cluster/strat.sh` would need a switch
   passing it and new input hashes). On identical slices it saves memory (NOTES 24); the top is chart-independent,
   so ST1/ST2 in this chart answer the same question more cheaply; a rung in this chart is a plane in (e1, e3, omF,
   lFF, e4) instead of the constants, an equally valid but different family of slices.
1. **Coordinate slices of stratum 1** (as S2C for stratum 2, mode `S1c` of `cluster/strat.sh` exists and its input
   hashes are in `SHA256SUMS_strat.txt`): 8 slices of 7 unknowns; [1] on all excludes every positive-dimensional
   non-Killing component of S1, leaving isolated points only (for which the census corollary is the evidence).
   Worth requesting only if S1R3 (6 unknowns) finishes well under 380 GB.
2. **A structural proof for S3 and S4**, which are tiny (S4: 5 unknowns, 0.1 s, and [1] already with N + E, N + D or
   E + D): on S_j the slope a is stationary to order j - 1 and E_1..E_(j-1) are the m-free parts. A hand proof that
   two orders of stationarity force Killing would turn the CLAIM into a theorem, and might extend to S2 (one order)
   along the lines of the Riccati argument used for P* (M132, REVIEW verdict 2b).
3. **Other splittings of S1.** S1 is the generic stratum. Its cost is that of a system of 9 equations of degree 12-27
   in 8 unknowns with a non-reduced Killing component removed by saturation. A splitting by a second invariant of
   the slope (for instance the sign or vanishing of D^2 a at the symmetry point within S1) does not lower the
   dimension of the open part; a reduction by a hidden symmetry was looked for (four candidate vector fields,
   `scratch/symtest.py`) and not found.
4. A slope-jet chart (a, Da, D^2 a, ... at the symmetry point as coordinates in place of hF, rho, hFF, lGG) is what
   the KC chart approximates; it did not change the growth on slices.
