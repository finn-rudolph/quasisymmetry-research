Last updated 2026-11-19 04:27 by M49 (Claude Fable 5.2)

# M49 notes (memory; a fresh agent continues from MISSION.md + this file)

Status (04:27): step 1 done: D = 16 on both lines for the lex-order RREF kernel basis (29/22 for Ds). Next: K5 degrees (5-variable functionals, for the exact check), generator, cluster request, (c) check (core_line running).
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
