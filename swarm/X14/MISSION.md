# X14: closed field lines (W), the S5 decision near Taylor degree 30 (continues X1)

Codex lane. Protocol: `swarm/README.md`, all sections, with your ID X14. Your cores are 8-11 (`swarm/sw run X14 ...`).
Memory up to `SW_MEM_GB=6` per job (`MALLOC_ARENA_MAX=2` helps). Tools: python-flint (incl. Arb), mpmath, sympy,
Singular, msolve, Julia + HomotopyContinuation.jl.

## Where X1 left it (read `swarm/X1/result.md`, `NOTES.md`, `REPRODUCE.md`, and `swarm/ORCH/referee_round3.md` sections
## M7, X1; L2's `swarm/L2/closed_line_near_axis.md`)

The branch: weak QS (W), all toroidal field lines closed around a regular axis with B0 varying along it. Local Taylor
towers in the axis coordinate: S4 has validated real zeros at degree K = 75 (generic point and simple curvature zero,
on a reflection-planar stratum where the Jacobian rank drops), refuting M7's extrapolated inconsistency near degree
63. S5 (orders <= 5 plus Phi6) has a validated planar zero at K = 15 and a certified local exclusion near the S4 data at
K = 14; the decision near K ~ 30 (where the planar S5 count turns negative) is open. X1's continuation, homotopy and
trust-region attempts at K16 stalled (raw residuals ~1e6), with all physical guards inactive.

## Task

1. Decide planar S5 near K ~ 30: either a validated zero at K >= 30 (Arb contraction certificate, independent general
   check, as X1 did), or an exact / certified obstruction (e.g. an exact elimination of the order-4/5 freedom as in X1's
   `all_order4_exclusion.md`, extended from a box to the whole relevant lower-data region, or a structural identity),
   or a precise statement of what stops it. X1's ideas for next steps: a higher-precision reduced quotient, an exact
   compatibility obstruction; the new algebra tools may make the order-4 elimination global.
2. Non-planar strata of S4/S5, if planar S5 is decided.
3. Write `swarm/X14/result.md` with each claim's evidence level; finite jets are not fields (say so).

Reuse X1's code by path (do not edit `swarm/X1/`; write copies or wrappers in `swarm/X14/`; note that some X1 scripts
write into `swarm/X1/runs/`, so copy them and change their output paths first).
