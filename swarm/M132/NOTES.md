STATUS 13:40 | URGENT (CLAIM, unrefereed): the p=13 candidate is EXACT: a point of Q(sqrt D), D=71*593*1015356247, with X^j Xi_4=0 exactly for j=1..30 (both conjugates); REAL in one embedding with h_F=-0.2805<0; but its AXIS IS A HELIX (|K|=1, K'=i*omega*K, omega=gam-2bet~0.032) and Re(g/K) solves x'=KC1-x^2 with KC1<0 (pole at s~2.97): not Killing, yet excluded from closed axes like Killing ones | now: helical-ansatz identities (all-order proof), solve the ansatz at all constants | next: census, restated (R4) with 'helical axis'
# M132 notes

Work in `swarm/M132/lane/`. Brief writer's scripts in `brief/` (read-only for me, reused by import).

## Results so far (13:40)

1. `lane/hz.py`: online Hurwitz evaluator (O(N^2) per node; any modulus, any start state). Agrees with brief/hurwitz.py
   at 20 random F_13 points to order 14.
2. `lane/newton.py`: quadratic 13-adic Newton on N_2..N_16 (rank 8 mod 13). Lift to 13^4096: X^j Xi_4 = 0 mod 13^4096
   for all j = 1..40 (j > 16 not used by the lift). `lift_p13_64.json`, `lift_p13_512.json`.
3. `lane/algdep.py`, `lane/exact_point.py` -> `exact_point.json`: every coordinate (k = 1 chart; gam^2, bet^2, gam*bet,
   rho, hF, hFF, omF, lFF, lGG) is a quadratic irrational in Q(sqrt D), D = 42749544067441 = 71*593*1015356247 (LLL at
   13^512, all with the same D). gam itself lies in Q(sqrt D)(sqrt(gam^2)).
   Embedding sigma+: gam^2 = 7.58e-5 > 0, bet^2 = 1.32e-4 > 0, gam*bet = -1.00e-4: REAL point; rho = -0.1393,
   hF = -0.2805 (< 0: elliptic), hFF = -0.808, omF = 3.961, lFF = -2.879, lGG = 6.326. sigma-: gam^2 < 0, not real.
   hF < 0 in both embeddings. 17 is inert in Q(sqrt D) (consistent with no point at p = 17).
4. `lane/exact_check.py` (`exact_check_N30.txt`): EXACT over Q(sqrt D, i, gam) (fmpq_poly arithmetic, no prime):
   X^j Xi_4 = 0 for j = 1..30 in both conjugates; Xi_4 itself nonzero.
5. `lane/orbit_ideal.py` (mod p = 1000000000000037, orbit to order 80): 15 independent polynomials of degree <= 2
   vanish on the orbit; K*Kb and K*gb - Kb*g are constant. Read-out: K*Kb = 1 and Q = K(g - i omega K)/2, i.e.
   K' = i omega K: the axis is a HELIX (constant curvature 1, constant torsion omega = gam - 2 bet ~ 0.0317 in sigma+).
   With u = g/K = x + i y: y = gam constant and x' = C - x^2, C = hF + gam^2 - 4 bet gam = KC1 (Killing <=> C = 0,
   u const). sigma+: C = -0.28 < 0, x = -sqrt(|C|) tan(sqrt(|C|) s): pole at s ~ 2.97.
