# M9: class (b) in the chart

Follows M2 (`swarm/M2/result.md`, `NOTES.md`) and its referee note (`swarm/ORCH/referee_round3.md`, section M2).
Aim: decide whether non-symmetric QS equilibrium jets with C != 0 whose 8-jets lie in Z (class (b)) exist formally
beyond the order where generic jets die, or show they do not. Protocol: `swarm/README.md` (sections "Round 2",
"Round 3", "Round 3, continued").

## What is known
- M2: in the chart (p, b, e) and the s-gauge (p, b, s), non-symmetric, non-isodynamic jets with C != 0 exist at
  X-degree 8, 9 (e-chart) and 8, 9, 10 (s-gauge), verified by mpmath Newton (strong numerical evidence); at X-degree
  11 counts and a local LM floor (1.2e-2) suggest the generic family dies. Exact elimination: stage N is affine in the
  coefficients of level > N/2, so extension is linear algebra (`m2lib.py`).
- Referee: membership in Z was not tested. Generic (R) non-symmetric jets are expected to die at about the 10-jet of
  B (P1), i.e. X-degree 11; so M2's end at 11 is what Theorem A predicts for R-jets and says nothing about class (b).
- Z = {rank M_6 <= 162} for P1's operator on the adapted 8-jet in coordinates (psi, s, t), u = d_s, B = d_t, data
  (E, F, b, w, C, p') (`swarm/P1/theoremA.md`, `rigid_rank.py`). M8 works on the explicit form det O_2 = 0.

## Plan
1. Convert M2's jets (s-gauge files `fh_fs10_N10.npy`, `pol_s9_N9.npy`; e-chart `pol_e9_N9.npy`) to P1's adapted
   coordinates (normalised label psi, t from the flow of B) and evaluate rank M_6 (float with a clear gap, then
   exact on a rational approximation if useful). Check the conversion on a symmetric jet first.
2. If they are in R (expected): add the condition "8-jet in Z" (a minor, a smallest singular value, or det O_2 from
   M8 when available) to the chart system, and search for jets that satisfy it at X-degree 8-12 with M2's exact
   elimination and homotopy. The question is whether the Z-constrained family survives past X-degree 11.
3. Either outcome is informative: survival to well beyond 11 = formal evidence for class (b) jets; an exact or
   well-resolved obstruction = evidence that class (b) is formally empty in the chart.
Output: `swarm/M9/NOTES.md` (summary at the top), `result.md`, scripts. Import M2's and P1's code by path.
