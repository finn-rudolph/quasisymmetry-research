Last updated 2026-11-19 04:20 by M49 (Claude Fable 5.2)

# M49 notes (memory; a fresh agent continues from MISSION.md + this file)

Status (04:20): started. Read rules, MISSION, M46 REVIEW/theorem/result/NOTES/scripts, CORE10 log, M42 referee core_line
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
