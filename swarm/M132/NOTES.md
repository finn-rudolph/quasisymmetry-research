STATUS 13:15 | URGENT (exact + CLAIM, unrefereed): (R4_sigma) 'all Killing' is FALSE over R at special constants: the p=13 candidate is an exact REAL elliptic (h_F=-0.2805) non-Killing symmetric level-4 point of V in Q(sqrt D) (all orders: exact helical-ansatz identities). Its axis is a HELIX (kappa=1, tau=(51/14)gam~0.032) and g/K has a pole at s~2.97, so it cannot close. Helical-ansatz system at ALL constants: exactly these 4 points (2 conjugate orbits; msolve char 0 + 2 primes) | now: cluster census p=29,41 request; result.md | next: restate (R4) with 'helical axis'
# M132 notes

Work in `swarm/M132/lane/`. Brief writer's scripts in `brief/` (read-only for me, reused by import).

## Results so far (13:00; earlier status lines had wrong clock times 13:40/14:15, real 13:00/13:10)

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
6. `lane/helical_flint.py` -> `helical_system.json`: the helical-axis ansatz with all constants symbolic (K = e^{iws},
   g = K(x+iy), Q = K^2 (u - iw)/2, Q1 = K^2 q1(x), J = j(x) from level 3; x' = C - x^2, C = hF - y^2 + 2wy = KC1).
   Identities in x: L3b (4 coefficient equations), L4 (8), XI (11). `lane/helical_check_candidate.py`: the candidate
   satisfies all 23 EXACTLY over Q(sqrt D, i, gam), both conjugates. With the derivation (level-2 equations hold
   identically, level 3 defines j, L3b/L4 make the curve invariant, XI makes Xi_4 constant) this proves X^j Xi_4 = 0
   for ALL j at the candidate (exact; derivation internally checked against the orbit relations of item 5).
   Still to check exactly: rho = q1(0) and j(0) = 0 at the candidate (numerically true; j(0) is in the msolve system).
7. `lane/helical_solve.py` (msolve, runs/): the helical system, guards C (non-Killing), y = gam, y - w = 2 bet, at ALL
   constants: vdim 4 at p = 65521, 1073741789 and in char 0 (g2 basis `runs/helical_0_sym.ms.out`), with or without
   j(0) = 0. Basis: 14 w = 51 y (so bet = -37 gam/28), hF, hFF, omF, lFF linear in lGG,
   296551187647568 lGG^2 - 5637080828074962 lGG + 23792348353223299 = 0, 20595391 y^2 + 68600 lGG - 435512 = 0.
   These are exactly the candidate (sigma+-) and its sign images. C = 0 with x non-constant: unit ideal (2 primes).
   So: helical-axis non-Killing solutions (W, Q != 0) at all constants = the candidate's 2 Galois-conjugate orbits
   (CLAIM: char-0 msolve is evidence, not a certificate).
