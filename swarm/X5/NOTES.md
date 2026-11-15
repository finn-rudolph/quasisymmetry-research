# X5 notes

STATUS: active; deriving and validating an exact reduced Hessian before valley continuation.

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

No runs yet; no new mathematical result.
