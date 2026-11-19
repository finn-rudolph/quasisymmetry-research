Last updated 2026-11-19 16:38 by M59 (Claude Opus 5.5)

# M59 NOTES: (AX0_2)(i) at stage 10 exact over Q for all (h, s) with h s != 0

**Status (16:38):** setup; exact export and M34 mod-p export running.

## Plan (brief steps)
1. Export over Q[h, s] (`ax0_q59.py` = M53's `ax0_q.py`, output path only) and K57 check against M34's `ax0_par.py`
   (`ax0_par59.py`, output path only) at 65521 and 32003, every polynomial used (45 equations, gM, guards).
2. Line system + one Singular lift (support) + structs degasc_rev, degasc_r1, degasc_r3; bivariate engine (M57's
   `biv_cert.py` adapted: `biv59.py`), 100-120 primes per order, 3 workers.
3. Recon streaming/chunked (`recon59.py`), checkers per x-monomial (flint `verify59_flint.py`, Singular
   `verify59_sing.py`), faults.
4. C7 = (3h - 4s)(4h + 3s)(32h^5 + 32h^3 + 48h^2 s + 3s): exact division of each D; closure on C7 by M53's line tool
   (two lines, the quintic; 4t^2 + 1 points by a third order or Q(i)).
5. Lemma C (pair degasc_rev, degasc_r1): exact local bounds at O, the points on s = 0 (h != 0), [0:1:0]; mod-p
   resultants; gcd with the third.
6. Controls K64, K57; theorem.md, result.md, rerun.sh.

## Layout
- `prior/`: prior-art scripts (copied unchanged from the M59 prior-art scratchpad).
- `work/` (git-ignored): exports, per-prime files, certificates.

## Log
- 16:35 setup.
- 16:37 export over Q (`ax0_q59.py --stage 10 --M 2 --h sym --s sym --elim 1 --prime 0 --tag m2iq`, 56 s): 45 equations,
  31,681 terms, guards h, s; `work/m2iq_L10.json` sha256 63f35dc7202ed0df13837d4fdf48a924d07c3d35d2a8330355c2e0b01194387d
  (coefficients with denominators 5, 7, 35; max 640 bits).
- 16:40 K57 export check (`export_check.py`): exact export mod 65521 and mod 32003 = M34's driver output (`ax0_par59.py`,
  the AX0M2i command): 45 equations (as sets up to scalars), gM (22 terms), guards h, s: ALL EQUAL at both primes
  (`runs/export_check.txt`).
- 16:42 line (3,-7)+t(2,5): `work/gen.json` (4 MB, regenerable); support (one Singular lift mod 2147483629 at
  t0 = 288545019) 620 unknowns; structs degasc_rev / degasc_r1 / degasc_r3: square 422 x 422 (`runs/`).
- 16:52 engine `biv59.py` (M57's biv_cert.py + Pade on the unknowns non-zero on the horizontal line, int64 combination):
  degasc_rev prime 0: D (248, 4), 10,733 terms; 157 unknowns, 1,561,254 numerator terms (= prior art); 73 s (prior art
  176 s). Primes 1:60 with 3 workers started.
- 16:51 batch rate: degasc_rev 13 primes in 10 min with 3 workers (about 46 s/prime effective).
- 16:45-16:52 C7 probes (`probe_line.py`, one prime): lines (4t,3t) and (3t,-4t): degasc_rev (deg D 214 / 188) and rev
  (389 / 384) have gcd t^11 / t^12 (rests coprime). Quintic (h = t): degasc_rev 984, rev 1378, degasc_r1 984, degasc 1172,
  degasc_lex 1220 all contain 4t^2+1; degdesc (1574) does NOT: guards t^50 (t^2+1)^9 (16t^2+1)^11, and its rest is
  prime to degasc_rev's and rev's. So the quintic closes with (degasc_rev, degdesc) over C.
- 16:53 C7 line (4t, 3t) degasc_rev certificate (120 primes): flint VERIFIED (+ control), Singular (M53 verify2) VERIFIED.
- 16:55 stage-9 export (K64 control) `work/m2iq9_L9.json` (24 equations, 5 unknowns, guards h, s; sha256 8a47867c...).
