# M16: vacuum class (b)

Vacuum (grad p = 0, B = grad chi, chi harmonic) is the class Theorem A leaves open beyond L4's results. Aim: decide
whether weakly quasisymmetric vacuum fields away from symmetry exist formally (as jets to all orders at a point) and,
second, whether the near-axis expansion about a genuinely 3D closed axis can be continued. Protocol:
`swarm/README.md` (sections "Round 2", "Round 3", "Round 3, continued").

## What is known (refereed: `swarm/ORCH/referee_round2.md` section L4, `referee_round3.md` sections M1, M2, M8-M11)
- L4 (`swarm/L4/vacuum_theorem.md`, `lemma1_test_structure.md`): local weak QS of a vacuum field is the single
  scalar equation T(F, G, H) = 0 (F = B^2, G = B.grad F, H = B.grad G) on {dF ^ dG != 0, G != 0}; Theorem A transfers
  to vacuum (V2); C == 0 is impossible near a regular closed axis; no symmetric vacuum field has nested tori around a
  closed axis (Lemma 3). So a vacuum example lies in class (b). L4's nonlinear jet search (harmonic N-jets, LM) was
  solver-limited and inconclusive (`jetsearch2.py`, calibration failed even next to exact solutions).
- M8: P1's rigidity test depends only on the direction field n; P fails exactly when the 7-jet of n lies in Z_2
  (codim 9); every non-symmetric solution is its own witness, so class (b) is the whole non-symmetric problem.
- M2, M9 (MHS, chart): exact elimination (stage N affine in coefficients of level > N/2) plus homotopy with an
  exact-Jacobian corrector reached non-symmetric jets where LM stalled; generic R-jets end at X-degree 9, class (b)
  jets continue two more stages and are overdetermined at 11 (local, two branches). M15 is testing that globally.
- M1, M10: near a regular closed axis, vacuum class (b) is the near-axis weak-QS vacuum expansion about the axis;
  axisymmetric vacuum bases have iota0 = 0, so a nearly circular vacuum axis sits in the singular corner of M3/M10's
  obstruction; what is left is the tower about a genuinely 3D axis (set up in `swarm/M10/result.md` Sec. 5, not run).

## Plan
1. Vacuum jets with the MHS lanes' tools: unknowns = harmonic jets of chi (or P1's vacuum normal form: p' = 0,
   C' = 0, V2), equations T = 0 (or the normal-form flatness system). Adapt M2's exact elimination (check whether the
   stage-N system is affine in the high levels) and homotopy; calibrate on exact symmetric (axisymmetric, helical)
   vacuum jets first. Push non-symmetric jets as deep as possible; locate the stage where they end and test it as M9
   did (R or Z, forcing, cokernel of the next stage).
2. Near-axis about a 3D closed axis (M10 Sec. 5; P2's / M3's code with p' = 0): the order-3 and order-4 floors with
   a non-planar axis.
3. Write what is shown in `swarm/M16/result.md` with exact hypotheses.
Output: `swarm/M16/NOTES.md` (summary at the top), scripts. Your cores are 16-19 (the orchestrator occasionally uses
16-17). Import other lanes' code by path.
