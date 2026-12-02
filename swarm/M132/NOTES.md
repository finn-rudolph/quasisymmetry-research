STATUS 14:30 | PAUSED for cluster (C29t, C37, C37t, C41, C41t, C53, C53t, C61, C61t, R2) | URGENT (exact, unrefereed): (R4)/(R4_sigma) 'all Killing' FALSE over R: the p=13 candidate is an exact REAL elliptic (h_F=-0.2805) non-Killing symmetric solution over Q(sqrt D), all orders proved (result.md Thm A); axis a HELIX (tau=(51/14)gam), tan pole at s~2.97, loop identity violated: cannot close. Helical solutions of general (R4) at ALL constants = its 2 conjugate orbits (exact). Census p=13,17 (both charts), 29: nothing else; rung 1 [1]. PITFALL: k=1 census chart misses twisted orbits | lane time used 1h53m of 4h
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
8. Exact: rho = q1(0) and j(0) = 0 at the candidate, both conjugates (`helical_check_candidate.py`). With item 6 this
   completes the all-orders proof: the Fix point is the ansatz state at x = 0; the ansatz curve is invariant; Xi_4 is
   constant on it.
9. `lane/census_slice.py` (sliced brief/census.py; int16 storage; `--twist`), `cluster/census.sh`,
   `lane/census_merge.py`. Smoke test p = 13 in 4 slices = the brief's full census exactly.
   **Pitfall found:** the k = 1 chart sees only the F_p-orbits with an F_p-point at k = 1; orbits with gam^2 a
   non-square (times the dilation) are missed (about half). `lane/twist_test.py`: the sigma- conjugate at p = 13 is
   such a point; it is F_13-rational after the complexified rotation 1/sqrt(nu) and dilation sqrt(nu):
   state (1, nu, nu i g, -nu^2 i g, i b, -nu^2 i b, rho, nu^2 rho, 0), constants (nu hF, nu hFF, omF, lFF, lGG/nu).
   Twisted census p = 13 (`scratch/c13t`, 4 slices): 24,336 Killing points all survive; 128 non-Killing after N_12;
   2 survive to order 30, both helical = the sigma- conjugate (g, b, rho) = (1, 1, 5), c = (8, 0, 10, 4, 10).
   So at p = 13 the non-Killing F_13-rational orbits of V (both charts) are exactly the two helical ones.
10. Cluster: C29, C41 (2 jobs), C37 submitted 13:18 (k = 1 chart); C29t, C41t, C37t requested 13:20 (twisted).
11. Helical classification made EXACT and extended to the general (R4) (13:25):
    - In the symmetric system every x-coefficient is purely real or purely imaginary (0 mixed), so the re/im split is
      valid over C. `--complex` form (re + ii im, ii^2 + 1 = 0) gives vdim 8 = 4 x 2 (ii = +-i), the same 4 points.
    - `lane/helical_flint_general.py` -> `helical_system_general.json`: omG, lFG kept (general (R4), non-symmetric
      states). Mixed coefficients occur, so only the complex form is valid. Result (p = 65521, 1073741789, char 0):
      vdim 8, omG = lFG = 0: the same 4 points. So every helical-axis non-Killing solution of the GENERAL (R4)
      (W, Q != 0) is the stellarator-symmetric candidate (2 conjugate orbits).
    - C = 0 with x non-constant (general, complex form): unit ideal, char 0.
    - `lane/certify_helical.py`: Singular (qslib.singular.check_basis, both inclusions) certifies the char-0 msolve
      bases of runs/helical_0_sym.ms, helical_cx_0_sym.ms, helical_gen_cx_0.ms, helical_gen_cx_0_ngC_extra.ms:
      holds True for all four. Evidence: EXACT (one engine for the basis check; the derivation of the system is
      mine, internally checked by the orbit relations and the exact candidate checks).
    - Helical axis with x constant: x^2 = C, u constant -> Killing. Helical with y = w: Q = 0 at x = 0 (excluded
      stratum). So: helical axis (W, Q != 0) <=> Killing or one of the 4 points.
12. `lane/solution_data.py` -> `solution_data.txt`: sigma+ data: gam = 0.0087071, bet = -37 gam/28 = -0.0115058,
    rho = -0.139305, hF = -0.280547, hFF = -0.808435, omF = 3.961015, lFF = -2.878916, lGG = 6.325810; W = 4 gam =
    0.0348285; tau = 51 gam/14 = 0.0317188; C = KC1 = -0.280070; KC2 = KC1/2 on the helical family; first pole of
    g/K at s = 2.96815; J = -x (0.0202129 x^2 + 0.0056610) (real odd cubic in x = Re(g/K)).
13. `lane/m126_check.py`: the candidate against M126's residuals BEFORE the reduction (level4.compute: C3, w11, e12,
    e03; not the X64 export): along the orbit (mod P = 10^15 + 37, jets from hz.py) C3, w11, e12 and e03 (with the
    constant hFFF solved from e03(0) = 0) vanish with their s-derivatives 0..5; control (rho + 1): e03'' != 0.
    So the export and the reduction are consistent at this point (exact mod one large prime; still M126's derivation).
14. Ladder rung 1 (`lane/gen_rung.py`; k = 1 chart, constants on a random integer line, N_2..N_12, guard gam*bet,
    target sum c_i KC_i, weight 4): controls kill = ctl (vdim 56 weighted) at 65537; decisive rab killed at the
    2.6 GB cap after 284 s on 4 threads. Cluster request R1 (inputs committed in cluster/in/). Rung 2 inputs (K = 14,
    N_14: 43,673 terms, degree 36) generated in scratch/rung.
15. Twisted census p = 17 (nu = 3, 8 slices, `census_out/census_p17_twisted.txt`): 73,984 Killing points all survive;
    256 non-Killing after N_12; all fail by order 16. None. So p = 17: no non-Killing orbit in either chart.
16. Cluster requests: R1 (rung 1, inputs in cluster/in/), R2 (rung 2, generated on the node; secondary).
17. **R1 done (cluster, 13:38):** rung 1 rab = [1] (UNIT, -g 1 -l 44) at 65537 (84 s, 3.7 GB) and 65521 (120 s);
    controls kill and ctl the same 15-element basis (exact -l 2). CLAIM: no non-Killing component of V over a
    constant set of codimension <= 1 (k = 1 chart). Logs rounds/R14/cluster_out/M132_R1/. Requested R2 now, R3, R4
    after (cluster/rung.sh D P OUT; generic).
18. `census_slice.py --fast` (FAST=1 in census.sh): solves N_2 for l_GG (degree <= 2), evaluates N_4, N_6 and KC at the
    roots. p = 13 k = 1 (2 slices): identical to the full census; p = 13 twisted: identical (the sigma- pair);
    p = 29 slice 1/1000: phase 1 3.6 s vs 22 s brute, control 0 s vs 15 s. Requested C53, C53t, C61, C61t.
19. `real_orbit.py 2.5` (`real_orbit_2.5.txt`): float64 DOP853 integration (independent of the Hurwitz code; sympy
    lambdify of the export): Xi_4 constant to 6e-11 on [0, 2.5]; |K| = 1; Re(g/K) = -sqrt(-C) tan(sqrt(-C) s) to 8e-15;
    K = e^{i tau s} to 3e-14. Control rho + 0.001: Xi_4 varies by 2.9.
20. R2 submitted 13:45 (31363490, 31363497). `gen_rung.py --helguard` and `rung.sh` (D >= 5 adds it): the top rung
    R5 described in cluster/README.md (conditional on R2-R4).
21. result.md has the written proof (Theorem A + Lemma), `u1_weights.py` checks the U(1) weights of the export.
22. `helical_layers.py`: L3b alone -> 2 equations (omF, hFF fixed): 5-dim family; + L4 -> 2-dim (hFF, lFF free);
    + XI -> the 4 points (mod 65521).
23. `helical_family_test.py` (`helical_family_test.txt`), p = 101: the derivation of L3b, L4, XI tested against the
    full field (hz.py knows nothing of the ansatz): 8 random points of the {L3b, L4} family (random y, l_FF; search
    over (w, h_F, l_GG)) all give orbits that are helical to order 20 (K^(n) = (i w)^n, |K|^2 constant), and Xi_4,
    X Xi_4, X^2 Xi_4 from hz agree with the XI rational function at all 8. X^2 Xi_4 != 0 at 7 of 8 (not in V).
24. Positive control of the Rabinowitsch read-out at the helical constants (`gen_rung.py --d 0 --consts`, p = 65537,
    the conjugate with gam^2 a square; k = 1 chart, unknowns gam, bet, rho; N_2..N_12; guard weight 1):
    kill = [1] (no Killing point at these constants in the k = 1 chart, as expected: Killing constants have
    codimension 1 there); main: vdim 2, basis rho = 18167, gam = -21256 bet, bet^2 = -45901 (the helical pair, reduced;
    `fixed_helical_p65537_main.txt`); rab (target sum c_i KC_i): NOT unit, vdim 2. So the pipeline sees the helical
    points when they are on the plane, and V at these constants is exactly the helical pair (mod 65537).
25. **C29 done (cluster, 26 min, 75 GB):** p = 29, k = 1 chart, 64 slices: 659,344 Killing points (= 28^2 29^2) all
    survive N_2..N_12; non-Killing after N_12: 850 (model 784); Hurwitz: 816 fail at 14, 30 at 16, 4 at 18;
    NO non-Killing survivor to order 30 (expected: D is a non-residue mod 29). `rounds/R14/cluster_out/M132_C29/`.

## Next steps (for a successor; 14:10)
- Fold in the cluster results as they come (`swarm/sw jobs M132`; logs in rounds/R14/cluster_out/M132_*):
  C29t, C37, C37t, C41, C41t (brute force, k = 1 / twisted), C53, C53t, C61, C61t (fast), R2 (rung 2), then decide
  R3/R4 (cluster/README.md "R2, R3, R4"; R5 the top, conditional). Expected answers are in the README.
- Any non-Killing survivor of all orders: `NEWTON_P=<p> [NEWTON_TWIST=1] lane/newton.py E J g b rho c1..c5` (any p = 1 mod 4,
  twisted chart too; tested: the sigma- point lifts in the twisted chart at p = 13), `lane/algdep.py`, `lane/orbit_ideal.py`.
- Referee: re-derive the level-<=4 equations independently of M126/X64 and re-check Theorem A (result.md).
- Open: (R4_sigma^hel) at all constants; the Q = 0 stratum at both symmetry points.

## RESUME HERE (paused 14:30; lane time used: 1 h 53 min of 4 h)
Waiting for: C29t, C37, C37t, C41 (2 jobs), C41t (2 jobs) [brute census], C53, C53t, C61 (2), C61t (2) [fast census],
R2 (rung 2, both primes). Logs will be in rounds/R14/cluster_out/M132_<REQ>/ (merge lines at the end of slurm.out).
What each answer changes:
- Census: expected 0 non-Killing survivors to order 30 everywhere except C41 (exactly 4, helical), C53 (2, helical),
  C53t (2, helical). Killing control must be True. If so: add the primes to result.md items 9 and "The critic's test"
  (census then covers p = 13, 17, 29, 37, 41, 53, 61 in both charts). If any non-helical survivor appears: it is a
  candidate against (R4_sigma^hel) -- lift it (`NEWTON_P=p [NEWTON_TWIST=1] newton.py 256 40 g b rho c1..c5`),
  recognise (`algdep.py` on the lift json), structure (`orbit_ideal.py`, adapt pick_prime/point to the new point),
  and put it in the status line at once. If C41 shows fewer than 4: check the reduction table (NOTES item 9).
- R2: [1] at both primes -> rung 2 excludes non-Killing components of constant-codimension <= 2; record time and
  memory; if R2 took < 6 h, ask for R3 (README "R2, R3, R4"); else record the cost and stop the ladder there.
  Non-unit at both primes -> a non-Killing family over a codimension-2 constant set: run `main` exactly (g2) and read.
Then: finish result.md (update items 9, 10, critic's test, unfinished runs), sync, hand back.
