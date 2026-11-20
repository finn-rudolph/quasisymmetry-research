Last updated 2026-11-19 19:42 by M59 (Claude Opus 5.5)

# M59 NOTES: (AX0_2)(i) at stage 10 exact over Q for all (h, s) with h s != 0

**Status (19:42): LANE DONE.** (AX0_2)(i) at stage 10 exact over Q for all complex (h, s) with h s != 0: three bivariate certificates (flint + Singular), C7 closed (six line certificates), Lemma C closed (exact bounds 1755 / 12018 from two checkers = modular data at three primes). theorem.md, result.md, rerun.sh written.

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
- 17:00 Lemma C exploration mod 2^31-1 (`geom59.py --modp`, `localmult_modp.py`, `work/expl_pts.py`), pair
  A = D''(degasc_rev) (h^8 s^4 C7, total 233 = deg_h), B = D''(degasc_r1) (h^8 s^5 C7^... (2,2,1), total 225 = deg_h):
  - origin: Newton MV 1713; common faces (1,1), (1,5), (3,1) no common root; (1,3): one rational root, strict transforms
    smooth there, branch order 6 -> i_O = 1719 (generic projection: ord 1719 exactly);
  - s = 0, h != 0: gcd(A(h,0),B(h,0)) = h^47 * (degree 26): 22 transversal points (i = 1) and one quadratic pair
    (multiplicity 2 in the gcd) where A has multiplicity 3, B multiplicity 2 and the tangent cones share a line:
    i = 7 each (generic projection) = 3*2 + 1 -> 36 on s = 0 off O; total 1755 = ord_s Res_h(A,B) mod p.
  - [0:1:0]: MV 12010 + face (1,1) gcd degree 6 + face (2,1) (h ~ w^2 branches; swapped chart) rational root with
    local MV 2 -> 12018 = Bezout 52425 - deg 40407.  So M57's Lemma C closes with exact bounds: origin 1719,
    s = 0 points 36 (simple points + m_A m_B + 1 at the pair), infinity 12018.
- 17:00 C7 lines: degasc_rev certificates on (4t,3t) and (3t,-4t) exact (flint + Singular); rev needs N = 900 (deg 389,
  numerators 396): rerunning.
- 17:20 `lemmac59.py` (exact local bounds of Lemma C from certificate text files) reproduces M57's refereed numbers from
  M57's committed D's (origin 2409 = 2407 + 2, q4 points 16, [0:1:0] 4368): tool validated.
- 17:30 `closure59.py` (modular half; C may have a non-constant h-leading coefficient: formal degrees kept, points with
  lc_C(c) = 0 skipped) on the mod-p D's at 2^31-1: deg S12 = 40407, ord_s 1755, S13 degree 44954 / ord 1986,
  gcd(S12, S13) = s^1755: ALL CONDITIONS HOLD (preview; exact version from the certificates).
- 17:28 C7 rev certificates on the lines need more than 120 primes; queue `work/c7_more.sh` (200 primes, then gcds,
  then the quintic: degasc_rev N 2100, degdesc N 3300, 200 primes).
- 17:40 `lemmac59_check2.py` (independent: own hulls, MV by branch sums both ways, Singular for stripping, gcd,
  factorisation, local vdim (ds) at rational toric points, Fulton multiplicities + tangent-cone gcd over Q(a) at the
  special s = 0 points). Note: Singular's ds std over Q(a) with big coefficients hung (> 2 min): replaced by Fulton's
  bound (m_A m_B, +1 with a common tangent). Pitfall: `pkill -f <pattern>` kills the calling shell when the pattern is
  in its own command line (twice); use explicit PIDs.
- 17:42 `recon59.py`: common multiplier by LLL on D (k = 16 coefficients), enlarged by LLL on any failing D or
  numerator values (extra denominators), all values checked at the last prime. Batches r1 (0:60) and r3 (0:60) queued
  after degasc_rev (`work/batches.sh`).
- 17:46 K57 with M34's ORIGINAL ax0_par.py run verbatim (`control/run_m34_original.py`: cwd = work/m34run, a tree of
  symlinks to swarm/* and to M34's files with an empty swarm/M34/runs, so the original's relative output path lands in
  M59's scratch): output at 65521 byte-identical to the copy's; export check ALL EQUAL. (X13/model.py needs swarm/X12
  on the relative path: all lane dirs are linked.)  ax0_adapted.py --sguard 1 fails at numeric s0 ('s0' not in list):
  run the second engine at points without --sguard (s0 != 0 is a number there).
- Hardware note: cores 8-11 are 2 physical P-cores with hyperthreading; 3 workers + 2 side jobs slow the batch to
  about 0.6 primes/min (1.2 when alone).
- 17:55 C7 LINES CLOSED (exact): on h = 4t, s = 3t: degasc_rev (deg D 214 = t^12 * 2 * 4 * 196) and rev (deg 389, 200
  primes) certificates, flint + Singular (M53 verify2) VERIFIED, gcd over Q = t^11; on h = 3t, s = -4t: deg 188 / 384,
  VERIFIED, gcd = t^12 (`work/c7_l*_gcd.log`). Quintic next (degasc_rev N 2100, degdesc N 3300, 200 primes).
- 17:55 K57 with the ORIGINAL ax0_par.py at 32003 too: byte-identical to the copy, ALL EQUAL
  (`runs/export_check_original.txt`).
- 17:52 recon from 47 primes (1426-bit modulus): D complete (LLL multiplier 439 bits + one enlargement of 12 bits), but
  1.06e6 of 1.56e6 numerator coefficients too large: numerators need more than 1362 bits. Waiting for 60 primes.
- 18:05 degasc_rev: 60 primes done (1829-bit modulus).  Diagnosis: the normalised coefficients are SMALL rationals
  (ratrec on samples: numerators 215-420 bits, denominators 237-600 bits) but numerator denominators do not divide
  D's common denominator (450 bits): the LLL multiplier from D alone accepts only 30 %.  recon59 rewritten: every
  coefficient as a reduced fraction, cheap acceptance with the running lcm lambda, else per-coefficient ratrec (M57's
  fallback) and lambda = lcm(lambda, den); one global rescale at the end.  r1 batch (0:60) running.
- K57 second engine (M35's adapted variables via M34's ORIGINAL ax0_adapted.py, verbatim; Singular std on its text):
  (h, s) = (3, 2) mod 65521: UNIT IDEAL (0.3 s).
- 18:07 CERTIFICATE degasc_rev EXACT: recon (60 primes; 179 ratrec fallbacks, common denominator 862 bits; integral
  primitive form, max coefficient 1013 bits): `work/cert_degasc_rev.txt` (380 MB), content sha256
  79385bdc94f0b3432cb2ea08838d7ba2aef41aec7a30c3dbcb52a5905d9ffea9; D 10,733 terms, numerators 1,561,254 terms in 157
  unknowns.  verify59_flint: IDENTITY VERIFIED (254 x-monomials, 5595 products, 100 s); verify59_sing: IDENTITY
  VERIFIED (Singular 143 s, 0.31 GB, script 393 MB).  Exact: D = c h^8 s^4 (3h-4s)(4h+3s)(quintic) * A, c of 413 bits,
  A of total degree 233 = deg_h (constant h-leading coefficient): C7 divides exactly.  Faults running.
- 18:10 r1 batch to stop at 48 primes, r3 then on 52 primes (`work/batches2.sh`): rev needed far fewer than 60.
- 18:30 K64 CORRECTION to PRIOR_ART: msolve elimination (control/elim9_msolve.py, mod 2147483587) of the stage-9 line
  system on (3,-7)+t(2,5) and on (-11,5)+t(3,-2), and of the stage-10 one on the first line: the elimination ideal is
  (t - t0) with t0 the point s = 0 (positive-dimensional fibre: the symmetric jets).  So stage 9 has NO solution with
  g_M s != 0 on these lines: there is no stage-9 exceptional curve, and the degree-199 factor (86 + 73 + 40) shared by
  the stage-9 D's of degasc_rev and rev on the line (prior art's "stage-9 exceptional curve") is an order artefact,
  like C7 at stage 10.  The Singular eliminant (elim_line.py) timed out at 3600 s (contention); not needed.
  K57 2nd engine: (3,2) and (-5,7) UNIT; negative control (3,0): NOT unit (dim 5) (`runs/k57_slices.txt`).
- 18:19 faults on cert_degasc_rev: flint N:100000, D:5000, DROP:777777, EXP:1234567, ROW:42 all FAILED (as they must);
  Singular fault 1000000 running.  Quintic: degasc_rev certificate (200 primes, N 2100; 58 MB) flint + Singular
  VERIFIED; degdesc (N 3300, 200 primes) series running.
- 18:18 K64 search: dropping ANY single one of the 45 stage-10 equations still leaves solutions only at s = 0 on the
  line (msolve, `control/drop_probe.txt`): the system is very redundant; no stage-(L-1) or stage-L-minus-one
  exceptional curve exists for a positive control.  The genuine solution set is s = 0 (symmetric jets, (ii)); every
  D_k is divisible by s (exact for degasc_rev: s^4).
- 18:47 LEMMA C EXACT DATA (exact D_rev from the verified certificate; D_r1 from a 30-prime D-only preview, to be
  replaced by the verified certificate's D): lemmac59.py and the independent lemmac59_check2.py (Singular) agree:
  origin: MV 1713 (branch sums both ways) + 6 at the (1,3)-face root tau = 64/15 (branch order 6; Singular local vdim
  of the strict transforms 6) = 1719; s = 0, h != 0: gcd(A(h,0),B(h,0)) = h^47 * q2 * q6 * q14 * (h^2+1)^2 over Q:
  1 at the 2 + 6 + 14 simple points, 7 at h = +-i (m_A = 3, m_B = 2, common tangent) -> 36; LB_0 = 1755.
  [0:1:0]: MV 12010 + 6 (irreducible sextic common factor of the (1,1) faces) + 2 (face (2,1), root tau = 320/113,
  exchanged chart h = s^2 (sigma + 113/320), branch order 2 / vdim 2) = 12018.  Both EQUAL the modular values.
  Bug found and fixed on the way: for an exchanged chart the branch constant is 1/tau (both scripts); the M57
  regression test still gives 2425 / 4368.
- 18:45 POINT CERTIFICATE over Q(i) at the non-real quintic points (h, s) = (i/2, -i/3) (and by conjugation
  (-i/2, i/3)): `pointcert59.py`: Singular (minpoly I^2+1) std = 1, lift 1 = sum c_j F_j (14 non-zero cofactors);
  independent flint check over Q[I, x] mod I^2 + 1: IDENTITY VERIFIED; fault (+1/7 in a cofactor) FAILED; control at
  (i/2, 0) (s = 0): not the unit ideal (lift refused).  `runs/pointcert_q5_i.txt`.
  Quintic orders: only rev (1378) and degdesc (1574) have a rest prime to degasc_rev's; the degasc family shares
  factors with degasc_rev (22-240).  degdesc avoids 4t^2+1 (then no point certificate is needed); with rev the point
  certificate covers 4t^2 + 1 = 0.
- 18:36 `recon_line59.py`: memory-lean replacement of cert_line's recon (cert_line's would need about 4 GB for the
  quintic degdesc certificate: 561k values x 200 primes as Python ints); same per-prime step, same JSON and content
  hash: on c7_l3m4.degasc_rev it reproduces cert_line's certificate byte-for-byte in size and hash (d185d137...).
  The quintic chain now runs as `work/q5_finish.sh` (series degdesc to 200 primes, lean recon, extend to 280 / 360
  primes if needed, flint verify, M53 verify2, gcd with degasc_rev).
- 18:58 recon pitfalls found and fixed: (1) recomputing y for the rest of a chunk after every lambda update is slow;
  y is now computed per value; (2) an unvalidated rational reconstruction of a value whose true num/den exceed the
  modulus returns a SPURIOUS fraction with |num|, den ~ sqrt(M); multiplying lambda by its denominator poisoned lambda
  (4.3e6 bits!).  Now every ratrec needs 64 bits of slack (bits(num) + bits(den) <= bits(M) - 64) and must agree with
  the check prime before lambda is enlarged (recon59.py and recon_line59.py).
- 18:58 r1 at 47 primes: D complete, common denominator 798 bits, but 17,723 of 1,569,349 numerator coefficients need
  a larger modulus: r1 primes 47:64 queued after r3 (`work/batches3.sh`).  r3: 14/52 primes.
- 19:00 C7 FULLY CLOSED (exact): quintic second certificate, order degdesc (deg D 1574, 200 primes, lean recon:
  110 ratrec, 0 failures; 210 MB), content sha256 041f5b9a087bc5fa7979cb5edc8b69e33f85e112684b2e7e16c75a7317eb043a:
  flint VERIFIED (control detected), Singular (M53 verify2) VERIFIED; gcd over Q with the degasc_rev quintic
  certificate = t^18 (t^2+1)^3 (16t^2+1)^11: guards only (t = 0: h = 0; t^2 = -1: s = 0; 16t^2 + 1: no affine point).
  degdesc avoids 4t^2 + 1, so the Q(i) point certificate is a redundant second argument there.  `runs/c7_gcd.txt`.
- 19:08 A = D''(degasc_rev) over Z (flint, 86 s): content (413 bits) * A_223 * (556h^4 - 19521h^3 s - 12516h^2 s^2
  - 7320h^2 - 4050hs + 1080s^2) * (14h^3 + 135h^2 s + 84hs^2 + 48h + 36s) * (1049h^3 + 3108h^2 s + 1290h + 360s);
  the same pattern (223, 4, 3, 3) mod 2147483647, 2147483629, 1000003.
- 19:15 LLL for the extra numerator denominator works when fed enough values: on r1 (47 primes, 1426-bit modulus),
  LLL on 30 values not accepted with D's common denominator (456 bits) finds a 367-bit factor accepting 284 of 286
  sampled failures (12 values: 131 bits, 182/286).  Not used (more primes are queued); a note for KNOWLEDGE.
- 19:20 recon59 LLL post-pass (6 rounds: 31, 13, 13, 8, 9, 7 bits): degasc_r1 reconstructed from 47 primes (1426-bit
  modulus): `work/cert_degasc_r1.txt` (378 MB), content sha256 74640accfcad32d3b998a71d84d49688b2f7a4003d59637f4a0962aa505376b3;
  D 10,272 terms, 1,569,349 numerator terms in 165 unknowns; common denominator 873 bits; all values checked at the
  47th prime.  Extra-prime queues for r1/r3 cancelled; exact checks of r1 running.
- 19:25 CERTIFICATE degasc_r1 EXACT: flint VERIFIED (265 x-monomials, 5888 products, 57 s), Singular VERIFIED (143 s,
  0.31 GB). The certified D_r1 equals the D-only preview up to a scalar; Lemma C exact data rerun from the two verified
  certificates: lemmac59.py and lemmac59_check2.py both LB_0 = 1755, LB_inf = 12018 = modular values
  (`runs/lemmac59.txt`, `runs/lemmac59_check2.txt`).  r1 faults queued; r3 batch at about 36/52.
- 19:35 degasc_r3 certificate reconstructed from 52 primes (LLL post-pass, 6 rounds; common denominator 915 bits):
  `work/cert_degasc_r3.txt` (540 MB), content sha256 98f9ee9ea96d2b58561f6a7134d9c7101faaf50b79c1142927619ad0314d4ff9;
  D 12,684 terms, 2,128,056 numerator terms in 179 unknowns.  Exact checks running.
- 19:38 MODULAR CLOSURE from the three exact certificates (`closure59.py`, `runs/closure59.txt`) at 2147483647,
  2147483587, 536870909: deg S12 = 40407 = 52425 - 12018, ord_s S12 = 1755, deg S13 = 44954 (ord 1986),
  gcd(S12, S13) = s^1755: ALL CONDITIONS HOLD at all three.  Singular spot check (own stripping by exact division
  over Q, own resultant) at 3 random c mod 536870909: AGREE (`runs/res_xcheck59.txt`).
- 19:30 CERTIFICATE degasc_r3 EXACT: flint VERIFIED (287 x-monomials, 6599 products, 46 s), Singular VERIFIED (114 s,
  0.42 GB).  D_r3 = c (417 bits) h^10 s^4 (3h-4s)^3 (4h+3s)^2 (quintic) C, C of total degree 252, deg_h 250, h-leading
  coefficient of s-degree 2.  Manifest + D blocks committed (`runs/manifest.json`, `runs/D_*.txt.xz`).  r1 faults: 5
  flint + 1 Singular all FAILED (as required); r3 faults running.
- 19:40 r3 faults: 5 flint + 1 Singular all FAILED (as required).  Logs collected: `runs/verify_flint.txt` (3 VERIFIED,
  15 faults FAILED), `runs/verify_sing.txt` (3 VERIFIED, 3 faults FAILED), `runs/k64_msolve.txt`.  Per-prime files
  deleted; the certificates stay in work/ (1.7 GB, git-ignored) for the referee.  result.md, theorem.md final.
