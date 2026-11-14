# M13: the QA / QH floor against the radius (continues M5)

Follows M5 (`swarm/M5/NOTES.md`: SUMMARY, Interpretation, Next steps with commands) and its referee note
(`swarm/ORCH/referee_round3.md`, section M5). Aim: decide whether the floor of the Boozer breaking of exact vacuum
fields near precise QA (and QH) is a near-axis (Garren-Boozer) obstruction, which predicts a floor scaling like
rho_max^k, or a feature of the basin / representation. Protocol: `swarm/README.md` (sections "Round 2", "Round 3",
"Round 3, continued").

## What is known (numerical, CLAIM)
- Representation: exact vacuum fields from point sources outside the boundary (L1's `vac.py`); objective = Boozer
  breaking on lines traced at fixed distances from the actual magnetic axis (M5's `boz3.py`; L1's fixed-start lines
  were wrong by the axis shift).
- QA, rho <= .3, K = 200 (and 400): breaking stalls at total 2.4-2.5e-7 (max mode <= 7e-8 on 6 independent surfaces),
  field 1.05% from precise QA (`swarm/M5/B2_end.npz`, `bz3_precise_QA_K400_K4.npz`). A local minimum in the 10
  residual-carrying directions; the profile in rho is flat.
- QH: M5's run H1 (6 axis-relative lines, rho <= .5) was still running when M5 ended (output
  `swarm/M5/bz3_QH_H1.txt`, process `boz3.py precise_QH ... _H1`, up to 3 h from 13:00 on 14 Nov, on cores 0-3).
  Read its result when it ends; do not kill it.

## Plan
1. QA floor against rho_max: rho_max = .15, .3, .5 (and .6 if surfaces survive), axis-relative lines, clean starts
   from the Neumann field, same K; record the floor and its rho profile. Fit F(rho_max).
2. An objective weighted by rho^-k (k = 3, 4): does the optimum still level off, and where?
3. QH: validate H1 on independent axis-relative surfaces when it ends; quadsub at its stall; then the same radius
   test.
4. Interpret against the near-axis results (M3, M10: o_3, o_4 bounds; M5: |o_3| < 1.4e-3, |o_4| < 0.026).
Output: `swarm/M13/NOTES.md` (summary at the top), result tables, scripts. Copy M5's code into `swarm/M13/`
(`swarm/M5/` is read-only). Your cores are 0-3, shared with M5's QH job until it ends: run one job at a time.
