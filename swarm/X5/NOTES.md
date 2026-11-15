# X5 notes

STATUS: active; raw-objective b1 continuation in progress; scale-normalised objective audit queued.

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
agrees in Frobenius norm to 4.43e-5 relative; gradient agrees to 8.23e-4. At h=.0005:
Hessian 6.22e-5 relative (constraint correction/round-off floor), gradient 5.60e-5 relative.
The leading negative eigenvalue agrees to 3e-4 relative; the tiny second negative eigenvalue
is below the reliable FD resolution. Validation completed in 489s, exit 0.
Numerical, not interval-certified; all expected rank truncations retained.

R2: M15's saved nt_b1 representative needs a high-fiber move of norm .01146 to be optimal.
The objective is unchanged (3.92861598e-5), but the projected gradient changes by 81.4%.
This confirms the implementation observation above: feasible points must be fiber-optimised
before using the envelope derivative. Negative curvature persists after correction.

Files: `validate.py`, `runs/validate.txt`, `runs/validation_*.npz`; `continue.py` is the new
trust-region driver (not yet run). `diagnostics.md` defines scale-invariant quantities and
finite-degree growth proxies; no finite jet is called a certified convergence radius.
Running: `SW_TIMEOUT=3600 swarm/sw run X5 swarm/X5/continue.py swarm/M15/runs/nt_b1.npy b1 --its 80 --tr .06`
with stdout/stderr in `runs/b1.txt`. Checkpoints every 10 steps, JSONL metrics, endpoint `runs/b1.npy`.
Next: inspect invariant drift and curvature; continue, pivot branches, or investigate degeneration as indicated.

R3 preliminary (19:32, b1 through 5 Newton steps): raw objective 3.929e-5 -> 2.655e-5,
successful model ratios .94-1.04; ~25s per uncomplicated step, ~60s with a rejected candidate.
But |u0| decreases (.992 -> .926), e_s/u0^4 increases (1.033 -> 1.361), C0/u0 decreases
(.657 -> .578), and the physically normalised objective has begun rising, not falling.
Similarity-invariant coefficient growth rises. This motivates a change of objective, not a claim
of degeneration to zero. Stop the raw segment around step 10; run `check_scaling.py` to verify
row scaling against explicit field/coordinate rescaling, then use `continue.py --normalize`.
The state-dependent residual weights are differentiated by AD (not frozen). Formula remains
valid because the weights depend only on the low variables.
