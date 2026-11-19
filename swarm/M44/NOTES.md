Last updated 2026-11-19 00:05 by M44 (Claude Fable 5.2)

# M44 notes: an exact (W)-only equilibrium with nested tori, or a precise obstruction

Definition used everywhere here: weak quasisymmetry (W) (triple-product / symmetry-field form; with all lines closed:
every line of a surface carries the same |B| profile up to a shift). NOT the Boozer form.

## STATUS (read first)

- 00:05 started. Read rules, brief, PRIOR_ART, L2 `closed_line_near_axis.md`, M7 `NOTES.md`/`result.md`, X1/X14
  `result.md`. Only live branch: L2's (regular axis, B0 varying, lines close after one toroidal turn).
- Step 1 (gate): periodic uneliminated solver of M7 (copied here: `per_tower.py`, `unel.py`, `unel_solve.py`,
  `tpsa_tower.py`; checkpoints in `runs/u_c_*.npz`) on the planar stratum, S4 against the S3 control.

## Observation before running (by reading M7; to be tested)

M7's planar S4 runs at M = 8, 12 (`swarm/M7/drive3.sh`) kept `j1 = 1` and `s1 = 0.3` FIXED (default `M7_FIX=j1,s1`), and
the parametrisation `sig' = s1 sin(th) exp(h)` puts the two extrema of B0 exactly half a period apart. M7's own Galerkin
bookkeeping (M7 NOTES R4) says: planar S4 with (j1, s1) fixed has 2 more equations than unknowns; freeing them makes
it square. A count-0 system has finitely many constants, so fixing two of them at arbitrary values generically leaves
NO solution: the "floor" 1.9e-6 with non-decaying tails would then be a finite-codimension defect (a weak singularity
at the curvature zeros, algebraic decay in M), not an obstruction of the branch. Test: free the constants (but keep
s1 away from 0: s1 -> 0 is the straight, constant-B0 limit where symmetric solutions exist; K25).

## Plan

1. `gn.py`: own Gauss-Newton / LM on M7's residual with dense Jacobian + SVD (MINPACK crawled: 1200 fev in 25 min).
   Singular spectrum at M7's checkpoints; which constants are free.
2. Planar S4 at M = 8, 12, 16 with (j1 free, s1 fixed), (both free), and with the position of the second extremum
   free; planar S3 control; planted control (S4 without Phi_5).
3. If S4 converges: planar S5 (count -2) and general S4 (count -1), same protocol.
4. Independent check of any converged solution (Cartesian map, equations (a)-(e) by a second code).

## Done

(nothing yet)

## Dead ends

(none yet)
