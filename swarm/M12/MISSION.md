# M12: class (c), all field lines closed with C or D varying ("Theorem C")

Report Section "What a counterexample must look like", third class; P1 NOTES R24 and "Next steps" item 1
(`swarm/P1/NOTES.md`). Aim: prove the structural rank bound that P1 reduced class (c) to, giving nonlinear
rigidity near seeds for this class. Protocol: `swarm/README.md` (sections "Round 2", "Round 3", "Round 3, continued").

## What is known
- Rigid at the linear level; nonlinearly reduced to one rank bound (R24 (ii)) for the top three degree blocks of
  the extended operator (weighted principal symbol with the extra unknown Lambda(psi, s)); then the orbit-dimension
  argument gives E_s = 0, Lambda_ss = 0 near the seeds and Theorem A finishes. P1 notes that ext_lin must be rebuilt
  without bgrel.
- Related: C3's closed-line work (`swarm/C3/`), L2's closed-line reformulation (`swarm/L2/closed_line_near_axis.md`),
  M7 (running: closed lines around a regular axis, order by order).
## Plan
Rebuild the extended operator, prove the rank bound (symbolically or by an exact argument valid for all jets), and
write Theorem C with its hypotheses in `swarm/M12/theorem.md`. Output: `NOTES.md` (summary at the top), scripts.

Cores 8-11. M7's job `drive3.sh` (closed-line periodic solves, log `swarm/M7/runs/drive3.txt`) may still be running
there when you start: do not kill it; run one job of your own at a time next to it.
