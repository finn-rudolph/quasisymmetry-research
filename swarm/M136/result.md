Last updated 2026-12-03 09:55 by M136 (Claude Opus 5.5) -- DRAFT, pending cluster answers ST1, ST2, S1R3, S2R3

# M136 result: the stellarator-symmetric (R5) at all constants, by exact stratified elimination

## The main findings (put first)

1. **The brief's W_n are degenerate on KC1 = 0; L2's non-unit was an artefact.** The 2x2 coefficient minor of the
   pivot rows 0, 1 of the m-system is `2048 * KC1 * gam^3 * bet^16`, and on KC1 = 0 the coefficient parts of rows 0
   and 1 are proportional, so every W_n = det(rows 0, 1, n) equals `E1 * mu_n` there. Hence
   {KC1 = 0, E1 = 0} (codimension 2) lies in V(W_2, ..., W_n) for every n: with N_2, N_4, N_6 a 0-dimensional
   spurious set at rung 2 (L2: non-unit, 1,692 elements at both primes) and a 3-dimensional one at the top. The W_n
   stay necessary conditions (a [1] with them is still decisive), but they can never give [1] at the top.
   [exact polynomial identities mod 65537, `lane/degenerate.py`; slice check with exact linear algebra: {E1, N_2,
   N_4, N_6} not unit, the exact stratum system [1]]
2. **The exact formulation: four strata peeled off by the Killing conditions.** Put S_j = {KC1 = ... = KC_(j-1) = 0}
   (KC_i imposed by substituting hF, rho, hFF, lGG in turn; each KC_i is affine in its variable with a unit
   coefficient there). On S_j the rows 1..j-1 of the m-system have coefficient parts proportional to row 0 (pure
   conditions E_1..E_(j-1)), and the minor of rows 0, j is KC_j times a unit. On S5 = Killing all rows are
   proportional and every E vanishes. So V5 minus Killing is the union of S_j minus {KC_j = 0}, j = 1..4, and on each
   the consistency of rows 0..7 is *equivalent* to E_1..E_(j-1) = 0 and det(rows 0, j, n) = 0, n > j. Structurally:
   on S_j the slope a = g/K of the Bishop frame is stationary at the symmetry point to order j - 1; Killing =
   stationary to all orders. [exact mod p, `lane/chain.py`, `lane/stratum.py` (asserts every proportionality and
   pivot factorisation symbolically); cross-checked against the numeric Hurwitz rows, `lane/xcheck_strata.txt`]
3. **Strata 3 and 4 are decided at ALL symmetric constants:** every point of V5 with gam bet != 0 and
   KC1 = KC2 = 0 is Killing. [CLAIM: [1] at 65537 and 65521 each; S4 on the workstation (0.1 s), S3 on the cluster
   (ST3: 358-494 s, 23-24 GB); controls kill = ctl at both primes]
4. **Strata 1 and 2 on ladder rungs:** stratum 1 (KC1 != 0, i.e. Da != 0 at the symmetry point) is [1] on M132's
   line and 2-plane of constants (S1R2: 224-556 s, 20-23 GB, both primes); stratum 2 is [1] on a line (65537) and a
   2-plane (S2R2: 78-101 s, 9 GB, both primes). PENDING: ST1, ST2 (top), S1R3, S2R3.
5. **Positive control:** at P*'s constants (rung 0, 65537), stratum 1 with the level-4 equations only (N_2..N_12)
   is NOT unit (exact): P* lies in S1 and the pipeline sees it; with the level-5 E, D: [1].
   [`lane/pstar_control.txt`]

## Results, evidence levels, files (`swarm/M136/lane/` unless noted)

(to be completed at the end)
