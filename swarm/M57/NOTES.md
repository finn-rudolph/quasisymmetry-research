Last updated 2026-11-19 15:29 by M57 (Claude Opus 5.5)

# M57 NOTES: (AX)(ii-a) second target (chart B) exact over Q for all (h0, g0), g0 != 0, stage 10

**Status (15:29): LANE DONE.** Theorem 2 (second target of (ii-a), stage 10, all (h0, g0) with g0 != 0) exact over Q,
unrefereed: `theorem.md`, `result.md`. Three certificates verified by flint and Singular (faults caught), stable recon,
deterministic engine; Lemma C: exact local bounds (two checkers: exact_geom/origin_exact and lemma_c_check2) attained
by the modular resultants at three primes (closure_check), Singular resultant spot check AGREE; K57 AGREE (2 points);
K64 passed. No cluster request. Certificates (37-162 MB) and per-prime files stay in work/ (git-ignored, 1.1 GB on
/home); `rerun.sh` regenerates everything (content hashes: runs/manifest.json).

## Layout
- `prior/`: the prior-art checker's scripts (copied from its scratchpad, unchanged; biv.py, bivN.py, crt.py, res2.py,
  inf.py, local.py, ana.py, vmod.py, ...).
- `runs/`: the line system gen.json ((3,-7) + t(2,5)), its support (one Singular lift mod 2147483629, 295 unknowns)
  and the pivot structures gen.<order>.struct.json (copied from the prior-art scratchpad).
- `control/`: K64 (stage-9 plane `planeB9_Q.json` from X37's generator via `build_plane.py 9`; line systems gen9.json,
  gen9_g6.json; support 716 unknowns; struct degasc square 492) and K57 (`k57_point.py`, outputs `k57_point_*.txt`).
- `work/` (git-ignored): per-prime files bp_<order>/, certificates cert_<order>.json, mod-p D's of the prior-art check.
- Scripts: `biv_cert.py` (engine), `recon_biv.py` (CRT), `verify_flint.py`, `verify_sing.py` (two checkers),
  `exact_geom.py`, `origin_exact.py` (exact local bounds), `res_modp.py`, `closure_check.py` (modular part),
  `factor_modp.py`, `closure_modp.py` / `local_modp.py` (mod-p exploration), `rerun.sh`.

## System
M53 `runs/planeB_Q.json` (sha256 9630d264...): 21 integer rows in (h0, g0, a6v, s1v, s2v, s5v, nr3) (X37 chart B of
(ii-a), stage 10) + guard G = h0 g0 (16 h0 + g0) s1v, row G tt - 1. `control/build_plane.py 10` rebuilds it from X37's
generator: rows and guard identical.

## Log
- 14:17 setup: dirs, copies, NOTES.
- 14:20 `biv_cert.py` (engine) reproduces the prior-art D_degasc mod 2147483587 (equal up to scalar); 17 s/prime alone,
  32 s/prime with 4 workers. degasc: 64 primes (0-63), all with the same shapes/support, spare h-lines zero.
- 14:29 `recon_biv.py` degasc: 63 primes (1953 bits) + check prime: all 279,086 coefficients reconstructed (max
  bits num+den 840; integral primitive form: max 538 bits). `work/cert_degasc.json` (36.8 MB, not in git), content
  sha256 743b39f2c1629d6931a8f0db20fea4cf58ef18427c81b7ffda36e9b354b35f6f (file sha256 9d65af2a...). 40 primes: same.
- 14:30 `verify_flint.py` degasc: IDENTITY VERIFIED (58 x-monomials, 1165 products, 2.7 s); faults N:12345, N:273000,
  D:100, DROP:5000 all FAILED (as they must). No certificate uses the guard row (all N_(22, m) = 0).
- Closure, mod p (`closure_modp.py`, `local_modp.py`, `res_modp.py`): the three D' (D stripped of h^4 g^9 / h^4 g^10 /
  h^4 g^8) have deg_h = total degree (161, 223, 217) with constant h-leading coefficient. Common zeros on g0 = 0: the
  origin and the 4 roots of q4 = 32 h^4 - 16 h^2 - 3 (h^2 = (2 +- sqrt 10)/8, irreducible over Q); at infinity only
  [0:1:0] (Newton polygons single edges of weight (2,1) in u = h/g, w = 1/g: weighted orders 78, 112, 108; deficits
  of the resultants 4368, 4212, 6048 = products / 2: non-degenerate). i = 4 at each q4 point for every pair (Singular
  ds at the F_p points, order 4 of Res_g at all four). ord_g S12 / S13 / S23 = 2425 / 2389 / 3733 at 2147483587 and
  2147483647 (also S12 at 2147483477); gcd of any two = power of g.
  Origin: Newton polygons degasc (0,37)(27,10)(31,8)(52,1)(57,0); nat (0,57)(39,18)(47,14)(80,3)(90,1)(97,0);
  degasc_rev (0,57)(40,17)(52,11)(82,1)(87,0); MV 2407 / 2369 / 3715 vs i_O 2409 / 2373 / 3717 (degenerate: common
  face root g/h^3 = 64/3 for all pairs; g/h = -4 for degasc/degasc_rev). DEAD END noted: an early inference "the
  F_p^2 pair of q4 has i = 154" was wrong (closure_modp.py compared only dehomogenised tangent cones; both contain g).
- 14:44 nat: 80 primes (0-79); recon (79 + check, 2449 bits): all 657,678 coefficients, max bits num+den 1178,
  integral max 745 bits; `work/cert_nat.json` (117 MB), content sha256
  b8ce0ccb2ecfc27b7c88054790a9416edd112e507d4daae94bafc5435d2c8f44; flint VERIFIED (72 x-monomials, 14 s); 55 primes:
  same hash.
- 14:46 EXACT local bounds for (A, B) = (degasc, nat) over C (`exact_geom.py`, `origin_exact.py`): lc_h constants;
  origin: MV 2407 + excess at the common face root tau = 64/3 (exact) in the chart g = h^3 s, strict transforms both
  with local polygon (0,1)-(2,0), local MV 2 -> i_O >= 2409; q4 points: q4^2 | D'(h,0), q4 | [g^1]D' for both ->
  16; [0:1:0]: 78 x 112 / 2 = 4368. LB_0 = 2425 = ord_g S12 mod p, LB_inf = 4368 = deficit mod p: the bounds CLOSE.
  gcd_Q(A'(h,0), B'(h,0)) = h^57 q4^2. D'_degasc irreducible over Q (mod 3 primes, degree kept; `factor_modp.py`).
- 14:52 preview of the modular part at 2147483647 (per-prime D's): S12 deg 31535, ord 2425; gcd(S12, S13) = g^2389.
- 14:58 K57 (`control/k57_point.py`, M50's e50 vs M31's qexp at a point, nr2 = 0): AGREE at (5, -23) mod 2147483629
  and (-7, 11) mod 2147483587: ideals equal at stage <= 9 and <= 10, e50 alone gives ni2 = 0 at the point, fault caught
  (0.8 s each). The first attempt without nr2 = 0 ran > 8 min in Singular (killed).
- 15:01 degasc_rev batch running; K64 D9 running.
- 15:11 K64: D9 (stage-9 chart-B plane, order degasc, square 492, `--Donly`) mod 2147483587: h-deg 466, g-deg 349,
  41,598 terms, spare lines zero (675 s). Eliminant E on g0 = 6 (`control/elim_line.py`, Singular) running; then
  `control/k64_check.py work/bp9/bp_2147483587.npz work/elim9_g6.npz work/bp_degasc/bp_2147483587.npz ...`.
  verify_sing.py degasc running (script 39.7 MB).
- 15:22 degasc_rev: 90 primes; recon (89 + check): 925,955 coefficients, max bits num+den 1160, integral max 732 bits;
  `work/cert_degasc_rev.json` (162 MB) content sha256 faf8d6c69d24aeb29ab55c079b763c4479eb71c87476829513dd6a5d19df8c0b;
  60 primes: same hash; flint VERIFIED (115 x-monomials); Singular VERIFIED (14 s, 0.7 GB); faults caught. Uses the
  guard row (degasc and nat do not).
- 15:12-15:24 Singular checks degasc (10 s), nat (18 s): VERIFIED; faults FAILED. Outputs runs/verify_*.txt.
- 15:24 K64: stage-9 eliminant on g0 = 6 mod 2147483587: degree 336, squarefree (Singular 1116 s); it divides
  D9(h0, 6); gcd with each stage-10 D(h0, 6) is 1 (`control/k64_check.txt`). PASSED.
- 15:25 exact_geom (all three), origin_exact (all three pairs: 2409, 2373, 3717 = mod-p values ord_g - 16),
  closure_check from the exact certs at 2147483647, 2147483587, 536870909: deg S12 31535, ord_g 2425, gcd(S12, S13)
  = g^2389 at all three: ALL CONDITIONS HOLD. res_xcheck (Singular resultant at 3 random c mod 536870909): AGREE.
  factor_modp: degasc irreducible (161); nat (215, 8); degasc_rev (214, 1, 1, 1) mod 2 primes. manifest written.
- 15:28 lemma_c_check2.py (independent code) confirms all exact data of Lemma C (runs/lemma_c_check2.txt).
  Engine determinism: rerun of degasc prime 5 gives identical D and N arrays. rerun.sh completed (all steps listed).
