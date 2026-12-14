STATUS 05:52 | now: design done, starting Lean tables framework (PressureInput*) | since last: read brief, M201/M190/X175/M200, sized cartesian (X[4] ~43k terms) | next: Q2 via kernel-checked coefficient tables

## Plan (for a fresh agent)
- Target: `QS.PressureRowModel.InputIdentification` (lean-pressure/QS/Lib/PressureRowModelRows.lean).
- Route: `RepTo n N f T`: for i+j ≤ n and l ∈ J, N * coeff f i j l = eval (x · l) (lookup T (i,j)).
  One soundness lemma per frozen operation (add, mul, du, dv, R, degreePart, through, D, integralV, scalars);
  kernel computes the tables (CPoly from QS.Lib.Cert*). D via checkDeriv + rates (M201 rates_lift pattern).
- Sizes (cartesian raw(4), plateau): X[2] ~90 terms, X[3] ~2.5k, X[4] ~43k, V[4] ~110k. So Q2 cheap,
  C32/Q3 moderate, C43 heavy for the kernel.
