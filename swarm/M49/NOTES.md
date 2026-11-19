Last updated 2026-11-19 04:38 by M49 (Claude Fable 5.2)

# M49 notes (memory; a fresh agent continues from MISSION.md + this file)

Status (04:38): steps 1 and 3 done (D = 16 for the 3-variable lex basis; 5-variable basis K5: degree <= 29, denominator g0^10 (16h0+g0)^10; (c) check: agreement on two lines). Now: generator scripts (gen_points.py, interp_crt.py, verify_exact.py), line-mode test, cluster request, result.md.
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
