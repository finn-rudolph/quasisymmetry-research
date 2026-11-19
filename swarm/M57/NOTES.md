Last updated 2026-11-19 14:17 by M57 (Claude Opus 5.5)

# M57 NOTES: (AX)(ii-a) second target (chart B) exact over Q for all (h0, g0), g0 != 0, stage 10

**Status (14:17):** started. Read rules, MISSION, PRIOR_ART, M53 (cert_line, verify2_sing, result, REVIEW, theorem),
X37 (result, REVIEW, second_chart_proof), STATUS row (AX)(ii-a), K23 K40 K56 K57 K64 K65, bulletin tail.

## Layout
- `prior/`: the prior-art checker's scripts (copied from its scratchpad, unchanged; biv.py, bivN.py, crt.py, res2.py,
  inf.py, local.py, ana.py, vmod.py, ...).
- `runs/`: the line system gen.json ((3,-7) + t(2,5)), its support (one Singular lift mod 2147483629, 295 unknowns)
  and the pivot structures gen.<order>.struct.json (copied from the prior-art scratchpad).
- `work/` (git-ignored): per-prime files, large certificates, mod-p D's of the prior-art check.

## System
M53 `runs/planeB_Q.json` (sha256 9630d264...): 21 integer rows in (h0, g0, a6v, s1v, s2v, s5v, nr3) (X37 chart B of
(ii-a), stage 10) + guard G = h0 g0 (16 h0 + g0) s1v, row G tt - 1.

## Plan
1. Engine (per prime): series on vertical lines, Pade, one horizontal line for the scale, interpolation in h0; spare
   lines; canonical normalisation (D's coefficient at a fixed monomial = 1); store nonzero coefficients only.
2. CRT + rational reconstruction (common denominator), check prime.
3. Exact checks: flint (row by row in Q[h0, g0]) and an independent Singular checker; faults.
4. Orders degasc, nat, degasc_rev. Factor D_degasc.
5. Closure: no common zero of the three D' with g0 != 0 over Q-bar (local intersection numbers at the shared points
   mod p vs exact lower bounds over Q; or exact resultants on the cluster).
6. Controls: K64 (stage-9 chart-B plane: D divisible by the stage-9 eliminant), K57 (second engine on one slice).

## Log
- 14:17 setup: dirs, copies, NOTES.
- 14:20 `biv_cert.py` (engine) reproduces the prior-art D_degasc mod 2147483587 (equal up to scalar); 17 s/prime alone,
  32 s/prime with 4 workers. degasc: 64 primes (0-63), all with the same shapes/support, spare h-lines zero.
- 14:31 `recon_biv.py` degasc: 63 primes (1953 bits) + check prime: all 279,086 coefficients reconstructed (max
  bits num+den 840; integral primitive form: max 538 bits). `work/cert_degasc.json` (36.8 MB, not in git), content
  sha256 743b39f2c1629d6931a8f0db20fea4cf58ef18427c81b7ffda36e9b354b35f6f.
- 14:32 `verify_flint.py` degasc: IDENTITY VERIFIED (58 x-monomials, 1165 products, 2.7 s); faults N:12345, N:273000,
  D:100, DROP:5000 all FAILED (as they must).
- Closure analysis mod p (`closure_modp.py`, `local_modp.py`, prior-art D's at 2147483587): the three D' (D stripped of
  h^4 g^9 / h^4 g^10 / h^4 g^8) have deg_h = total degree (161, 223, 217; h-leading coefficient constant, so [1:0:0] is
  on none). Common zeros on g0 = 0: the origin and the 4 roots of q4 = 32 h^4 - 16 h^2 - 3 (h^2 = (2 +- sqrt 10)/8;
  q4 is irreducible over Q; identified mod 37 primes: q4 = h^4 - h^2/2 - 3/32 mod p); D'(h, 0) = h^57 q4^2 r96 mod p.
  At infinity only [0:1:0]; there the Newton polygons are single edges of weight (2, 1) (u = h/g, w = 1/g): weighted
  orders 78 (degasc), 112 (nat), 108 (degasc_rev); 78*112/2 = 4368 = the Bezout deficit of S12 mod p.
  At (+-alpha, 0) (the F_p-rational pair of q4 at 2147483587) every pair has local intersection 4 (Singular ds).
  ord_g S12 = 2425 at 2147483587 = 2109 (origin) + 2*4 + 2*154: the F_p^2 pair carries 154 each mod p, but over Q-bar
  the four q4 points are Galois conjugate with i <= 4 (conservation at the F_p pair), so ~300 intersections with
  g0 != 0 reduce onto g0 = 0 at this prime: this prime is BAD for the closure; test other primes (res_modp.py).
  **CORRECTION (15:05):** wrong inference. closure_modp.py's "tangent cones coprime" compared the dehomogenised cones
  only; both cones contain the line g = 0 (A: g^10 * deg-27 form, B: g^18 * deg-39 form). Res_g (R12) has order 4 at
  all four q4 points, so i = 4 at each q4 point mod p, and i_O(A,B) = 2425 - 16 = 2409 mod p. ord_g S12 = 2425 also
  at the fully split prime 2147483477. Pairs at 2147483587: ord_g S13 = 2389, S23 = 3733; gcd of any two S = g^k.
  Newton polygons at O (h-exp, g-exp): degasc (0,37)(27,10)(31,8)(52,1)(57,0); nat (0,57)(39,18)(47,14)(80,3)(90,1)
  (97,0); degasc_rev (0,57)(40,17)(52,11)(82,1)(87,0). Mixed covolumes 2407 / 2369 / 3715 vs i_O 2409 / 2373 / 3717:
  every pair is degenerate at O. Common face roots (mod p, rational reconstruction): tau = g/h^3 = 64/3 on the (1,3)
  edges for all three pairs; tau = g/h = -4 on the slope-1 edges of degasc and degasc_rev.
  Plan for the closure (Lemma C): S12 = Res_h(A', B') (A = degasc, B = nat), exact lower bounds over Q-bar:
  O: MV + excess at (0, 64/3) in the chart g = h^3 s (strict transforms tangent or singular there) >= 2407 + 2;
  q4 points: multiplicity 2 x 2 each (16); [0:1:0]: weighted orders 78 x 112 / 2 = 4368. Mod p at one prime:
  deg S12 = 31535, ord_g S12 = 2425, gcd(S12, S13) = g^c. Then no common zero with g0 != 0 (argument in theorem.md).
- 15:12 nat: 80 primes (0-79), all same shape; recon (79 + check, 2449 bits): all 657,678 coefficients, max bits
  num+den 1178, integral max 745 bits; `work/cert_nat.json` (117 MB), content sha256
  b8ce0ccb2ecfc27b7c88054790a9416edd112e507d4daae94bafc5435d2c8f44; flint VERIFIED (72 x-monomials, 14 s); recon with
  55 primes gives the same hash (degasc: 40 primes same hash as 64).
- 15:14 EXACT local bounds for (A, B) = (degasc, nat) over C (`exact_geom.py`, `origin_exact.py`, from the exact D's):
  lc_h constants (h^161, h^223); origin: MV 2407 + excess at the common face root tau = g/h^3 = 64/3 (exact over Q)
  in the chart g = h^3 s: strict transforms both with local polygon (0,1)-(2,0), local MV 2 -> i_O >= 2409; q4
  points: q4^2 | D'(h,0) and q4 | [g^1]D' for both -> 4 x 4 = 16; [0:1:0]: weighted orders 78 and 112 -> 4368.
  So LB_0 = 2425 = ord_g S12 mod p, LB_inf = 4368 = deficit mod p: the bounds CLOSE. gcd_Q(A'(h,0), B'(h,0)) =
  h^57 q4^2.
- 15:13 degasc_rev batch launched (90 primes, 3 workers, ~55-70 s/prime); K57 point check (e50 vs qexp at (5,-23)
  mod 2147483629) running (Singular std at stage 10).
