STATUS 06:47 | now: C32/Q3 at table degree 3 (kernel OOM at 4 GB; splitting with checked literal tables) | since last: Q2 PROVED (PressureInputQ2.q2_input, kernel 5 s); tables normalized per key + guard reduction k·ki=nu·ni=1 | next: Python mirror -> literal X2/BF3 tables, eqv check, row-3 checks

## Plan (for a fresh agent)
- Target: `QS.PressureRowModel.InputIdentification` (lean-pressure/QS/Lib/PressureRowModelRows.lean).
- Route: `RepTo n N f T`: for i+j ≤ n and l ∈ J, N * coeff f i j l = eval (x · l) (lookup T (i,j)).
  One soundness lemma per frozen operation (add, mul, du, dv, R, degreePart, through, D, integralV, scalars);
  kernel computes the tables (CPoly from QS.Lib.Cert*). D via checkDeriv + rates (M201 rates_lift pattern).
- Sizes (cartesian raw(4), plateau): X[2] ~90 terms, X[3] ~2.5k, X[4] ~43k, V[4] ~110k. So Q2 cheap,
  C32/Q3 moderate, C43 heavy for the kernel.

## Log 06:47
- Rep made irreducible (elaborator whnf evaluated concrete tables); Shape/Sources unseal locally.
- Unification `radialO ?P =?= (pilotIns n).radial` evaluated tables: `dsimp only [pilotIns]` first.
- Tables: entries never merged => exponential growth (density 26 s). Added `normT` (merge per key) in addO/mulO.
- Without guard reduction the m=3 polynomials are 20-40x larger (cartesian no-red: h 69k vs 1.7k terms).
  Added `redO` (k ki -> 1, nu ni -> 1, codes 0,1 / 2,3) after products and D in the shape (`mulR`, `DR`).
- Q2: builds in 5 s. Row 3 monolithic: OOM (exit 137) at ~60 s; BF3 alone 68 s.
