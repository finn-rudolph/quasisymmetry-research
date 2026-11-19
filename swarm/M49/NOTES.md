Last updated 2026-11-19 04:51 by M49 (Claude Fable 5.2)

# M49 notes (memory; a fresh agent continues from MISSION.md + this file)

Status (04:51, FINAL): all three steps done. D = 16 (3-variable lex basis; 29/22 for Ds), identical on two lines; 5-variable basis degree <= 29, exact on the line p0 + t(2,3,5) (gives L(O*(p0)) = 17 over Q); cluster request OCERT posted; (c): agreement on two lines (second run of the same code). result.md written.
(scratchpad copy `.../scratchpad/ref_M42/indep/core_line.py`, output `ref_M42/coreline_L10.json`, line p0 + t (2,3,5)).

## Plan
1. `m49lib.py`: fast modular engine (numpy + flint, P = 2^31 - 1): specialise the 19 chart polynomials at O*(p), shift,
   reduce to the 3 free variables (sig, y2, y4) by the pivot rows 0, 2 / pivot variables y1, y3 (as M46 `reduce3.py`),
   Macaulay matrix M_7 (120 columns), RREF. Column order matters for the degree of the kernel basis: primary order =
   local degree order Ds (ascending degree: free columns = 38 standard monomials, basis adapted to D_0 < D_1 < ... < D_7);
   also descending degree and M46's lex order.
   Cross-checks: M46 `reduce3.py` (copied) at a few points; Hilbert function 1,3,5,7,7,6,6,3.
2. `sample.py`: ~100+ points t on two lines p0 + t v; `recon.py`: rational reconstruction in t of every entry (Cauchy
   interpolation by EEA mod P, held-out points as check), degrees of numerators / denominators, pivot pattern.
3. Decision (cluster request if D <= ~30, else CLAIM), then the (c) check: G_sym restricted to the referee line against
   the referee's core_line output.

## Log
- 04:19 `m49lib.py` (numpy + flint engine, 0.07 s per point + 0.07 s per RREF) checked against M46's code at p0
  (`test_engine.py`): the 19 shifted chart polynomials (degree <= 7) and the 17 reduced rows psi agree exactly mod
  2^31-1; Hilbert function 1,3,5,7,7,6,6,3 (rank 82, 38 free columns).
- 04:26 STEP 1 DONE (`sample.py`, `recon.py`; runs/recon_L{1,2}_{Ds,lex}.json). Lines p0 + t (2,3,5) and
  p0 + t (-6,2,9) (second direction from random.seed(49)), t = 1..400, P = 2^31-1; reconstruction on 380 points, 20
  held out, no failure. The pivot pattern is constant on both lines (799 points; the only bad point is t = 1 on line
  2, where g0 = 0 and O* leaves the chart). The degree depends strongly on the column order of the RREF:
    order 'lex' (M46 dualmult.monos order = negative lex, sig > y2 > y4): 130 non-zero entries of 82 x 38;
        max deg num 16, max deg den 10; common denominator g0^10 (16h0+g0)^2; cleared vectors: degree <= 16. D = 16.
    order 'Ds' (ascending degree; basis adapted to D_0 < .. < D_7): 154 non-zero entries; max num 29, max den 22;
        common denominator g0^6 s0^5 (16h0+g0)^9 (48s0-g0-16h0)^5 * (degree-7 factor); cleared vectors <= 38.
    order 'dp' (descending degree): 327 entries, num 23, den 34, common denominator degree 36.
  Identical numbers on both lines. Linear factors identified from their roots on both lines.
- 04:31 Twelve lex-type column orders on line 1 (150 points; runs/L1_perm_orders.txt): best 'lex' = nl012 (num 16, den 10),
  pl201 / pl210 (128 entries, num 16, den 10, common denominator degree 10), nl102 (num 17, den 6). D = 16-17 at best.
- 04:33 The 5-variable form of the basis, needed for an exact check without the reduced series: Lam_s = lam_s o rho
  (rho = substitution of the pivot series), K5 = 792 x 38 (`m49lib.k5_at`, `k5test.py`). At p0 and (3,5,7), mod P:
  Lam_s(Phi_j) = 0 for the 19 chart polynomials, closedness under the five variables, normalisation: 0 violations
  (`m49lib.check_k5`). Line 1, 320 points (runs/recon_L1_K5lex.json): 2429 non-zero entries, num deg <= 29, den deg
  <= 11, common denominator g0^10 (16h0+g0)^10: NO factor of the pivot minor (h0, s0, 96h0-11g0 cancel).
  Axis-parallel lines through (3,5,7) (runs/recon_ax_*): partial degrees of the numerators <= 14 (h0), 27 (g0),
  11 (s0); no s0 in any denominator. `meta.py` -> runs/k5lex_meta.json (per entry: n, a, b, dh, dg, ds).
  Support for dense interpolation: {i<=14, j<=27, k<=11, i+j+k<=29}: 3146 monomials (1529 even, 1617 odd).
- 04:38 STEP 3 DONE (`core_line.py` = copy of the M42 referee script, `ccheck.py`; runs/ccheck_*.txt): G_sym (CORE10
  file read directly) restricted to p0 + t (2,3,5) and to p0 + t (-6,2,9) equals the line elimination identically in
  t: same 18 eliminated variables, order, stages; 18/18 pivots equal up to rational constants; 5/5 stage-9 and 19/19
  stage-10 polynomials proportional with ratios +-2^k (2827 coefficient polynomials in t, 29927 rational
  coefficients per line). Limit: core_line shares the exporter (M31 qexp) and the elimination code with CORE10; it is
  a second run (other machine, one parameter), not an independently written engine.
- 04:36 A launch of three detached point-generation jobs (K5 at 1700 random points for three primes, the dense
  3-variate interpolation) was DENIED by the permission system. Not retried (rules/LANE.md): the dense interpolation
  goes to the cluster as the brief says; local runs only test the scripts at small scale (line mode).
- 04:41 Generator pipeline for the certificate, tested in LINE MODE (complete, exact): `gen_points.py P seed 44 name
  nproc --line 2,3,5` for the 12 largest primes below 2^31 (seeds 11, 21-25, 31-36; 6-12 s each), then
  `interp_crt.py lpts_<P>,... cert_line_2_3_5.json` (31 unknowns per entry, 13 check points; 22028 coefficients;
  5 primes were not enough (3822 failures), 11 + 1 check are: max 235 bits), then
  `verify_exact.py cert_line_2_3_5.json --control`: (n) 0, (b) 0 of 722, (a) 0 of 6307 violations in 3 s; control
  detected; at p0 the certificate has 1,4,9,16,23,29,35,38 independent functionals of order <= e (exact ranks).
  => exact on the line; L(O*(p0)) = 17 over Q with M46's mod-p upper bounds and Macaulay (result.md row 7).
- 04:44 `parity.py`: N(-p) = (-1)^deg N(p) for all 2429 entries at 3 random points (M41's sign symmetry).
- 04:46 Test of the 3-PARAMETER path (small): `gen_points.py P seed 100 mini_<P> 3` for the 8 largest primes (seeds
  51-58, 13 s each), `interp_crt.py mini_... cert_mini8.json --nmax 8` (92 + 69 unknowns, 19575 coefficients,
  <= 164 bits, 7 + 1 primes), `verify_exact.py cert_mini8.json`: 11 complete functionals pass over Q(h0,g0,s0).
- 04:48 STEP 2 DONE: cluster request OCERT written (`cluster/README.md`, driver `cluster/ocert.py`, tested with 12
  points) and registered with `swarm/sw ask`.
- 04:50 K5 on line 2 (84 points): per-entry degrees identical to line 1 (0 of 2429 differ); same for lex and Ds.
- 04:51 result.md written. FINAL.

## Dead ends / not done
- Full 3-parameter certificate locally: launch denied by the permission system (04:36), not retried; it is OCERT.
- An independently written engine for (c): not done (the brief asked for the comparison with core_line).

## Files
- Engine and measurement: m49lib.py, test_engine.py, sample.py, recon.py, meta.py, parity.py, k5test.py.
- Generator of OCERT: gen_points.py, interp_crt.py, verify_exact.py, cluster/ocert.py, cluster/README.md.
- (c): core_line.py (M42 referee's script, paths adapted), ccheck.py.
- Copies of M46 code: m46lib.py, locmult.py, dualmult.py, reduce3.py, singrun.py.
- runs/: recon_*.json (degree tables per entry), k5lex_meta.json, cert_line_2_3_5.json, cert_mini8.json,
  verify_*.txt, ccheck_*.txt, core_line_*.txt, L1_perm_*.txt; *.out files (samples, point files, core cache,
  core_line outputs) are not in git and are regenerated by the commands above (minutes).

## Next steps (for a successor; the lane has ended)
- Read the outcome of OCERT (`swarm/sw jobs M49`); if verified, (O) is exact, pending a referee.
