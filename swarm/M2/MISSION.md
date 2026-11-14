# M2: the chart (p, B^2, |grad p|^2) at X-degree 8 and 9

Open item 4 of `reports/quasisymmetry.tex`, Section "What is open after round 2"; continues L5
(`swarm/L5/NOTES.md`, SUMMARY items 1-7, `chart_system.md`). Aim: decide whether non-symmetric quasisymmetric
equilibrium jets with C != 0 exist at X-degree 8 and 9 in the chart, i.e. whether the open class (b) is formally
empty, and identify the third-order hidden condition. Protocol: `swarm/README.md` (sections "Round 2", "Round 3").

## What is known
- Chart system derived and checked (L5; referee: derivation not redone by the orchestrator; the Raychaudhuri
  consequence tr((grad B)^2) = Laplace(p + B^2/2) holds for every equilibrium). R2 (e = |grad p|^2) is an algebraic
  gauge for the third coordinate.
- Float64: first-order non-symmetric chart jets with C = 0.7 exist at N = 5 (5 seeds), 6 (2), 7 (1). N = 8 not
  reached: plain LM and a Newton homotopy stall at 7e-4 .. 9e-4 (e-chart) and 1.8e-3 (s-gauge with e_s(0) = 1);
  in the s-gauge with e_s(0) = 0 the asymmetry is squeezed into the top degrees at N = 8 (truncation artefact).
  CLAIM level: few branches, one per gauge, unreliable solver.
- P1 NOTES R25: the hidden condition of class (b) has the form O_2(J)(E_s, F_s) = 0 with O_2 a 2 x 2 matrix of the
  8-jet; a non-symmetric solution needs det O_2 = 0 everywhere. O_2 was never extracted.

## Plan
1. Make the extension step exact: at a degree-N solution (refined to 30+ digits with mpmath Newton, or rational
   reconstruction), the step N -> N+1 is a linear problem for the new top coefficients with a correction of the
   lower ones; compute its cokernel exactly (mod p or over Q) and evaluate the compatibility conditions on the
   jet. An obstruction is then a certified non-zero number, not an LM stall.
2. Many seeds: build N = 7 solutions from many starts (vary C0, |X_e(0)|, the low-order data) with the robust
   s-gauge chains of L5 (SUMMARY item 7), and try the exact step to N = 8 and 9 on each. Distinguish a genuine
   obstruction (compatibility conditions not met for any choice of the free lower-order data) from a missed
   branch: the free data at each stage form a variety; sample it, do not test one point.
3. Identify the third-order hidden condition symbolically (L5 SUMMARY item 3) and, if possible, link the
   obstruction to det O_2 (P1 R25).
4. Write what is proved in `swarm/M2/result.md` with exact hypotheses (C != 0, dp, db, de independent, regularity).

## Output
`swarm/M2/NOTES.md` (summary at the top), `result.md`, scripts. Import L5's code by path or copy it; do not edit
`swarm/L5/`. The zero-parallel-current branch (C = D = 0) is not pursued.
