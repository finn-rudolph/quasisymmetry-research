# X5 notes

STATUS: active; exact Hessian validated at b1, finer check running before valley continuation.

Scope: class-(b) QS-MHS in M2's s-gauge chart, stage 10 imposed and stage-11 residual minimised; e_s(0)=1,
C0 and |u0| free unless stated. Only this directory is writable; Python runs via `swarm/sw run X5`.

Read protocol, SEARCH_INSTRUCTIONS, MISSION, M15/M9/M2 results, M15 notes and relevant round-3 referee entries.
Accepted starting point: stage 11 remains OPEN; 19 conditions on a locally eight-dimensional free base.
M15 nt_b1 endpoint is the first start (stage 11 layout, rho=.3, free=True); no zero/minimum established.

Plan / current round:
1. Derive reduced constrained Lagrangian Hessian using exact AD Hessian-vector products and the affine high fiber.
2. Validate gradient and Hessian against corrected finite differences, then follow b1 and other endpoints.
3. Track residual, constraint gaps, physical first derivatives/strain, scale invariants and finite-jet coefficient
   growth (a finite-degree proxy, NOT an actual certified radius of convergence).
4. If a zero appears, refine at 40+ digits and try stage 12. Otherwise report numerical limits honestly.

Implementation observation to audit: M15 correct_fresh corrects stage-10 constraints but does not explicitly
reoptimise the high fiber afterwards. Its projected gradient is an envelope derivative only at fiber-optimal
representatives. X5 will enforce this and compare before drawing conclusions.

R1 (19:24): exact reduced Lagrangian Hessian derived (`reduced_hessian.md`, complete calculus proof)
and implemented (`exact_hessian.py`). At M15 nt_b1: warm AD Hessian 0.18s, vs M15 ~4min
finite differences; eigenvalues min -1.278e-9, max 4.957e-7. Corrected projected FD at h=.002
agrees in Frobenius norm to 4.43e-5 relative; gradient agrees to 8.23e-4. Finer h=.0005 pending.
Numerical, not interval-certified; all expected rank truncations retained.

R2: M15's saved nt_b1 representative needs a high-fiber move of norm .01146 to be optimal.
The objective is unchanged (3.92861598e-5), but the projected gradient changes by 81.4%.
This confirms the implementation observation above: feasible points must be fiber-optimised
before using the envelope derivative. Negative curvature persists after correction.

Files: `validate.py`, `runs/validate.txt`, `runs/validation_*.npz`; `continue.py` is the new
trust-region driver (not yet run). `diagnostics.md` defines scale-invariant quantities and
finite-degree growth proxies; no finite jet is called a certified convergence radius.
Running: `SW_TIMEOUT=1800 swarm/sw run X5 swarm/X5/validate.py > swarm/X5/runs/validate.txt 2>&1`.
Next: finish h=.0005 check, start b1 continuation, inspect invariant drift and new minima.
