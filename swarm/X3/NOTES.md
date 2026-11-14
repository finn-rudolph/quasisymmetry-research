# X3 NOTES

Status: active, round 1. Read protocol, search brief, mission, M16 result/notes/core and referee M16 section. No new mathematical claim yet.

## Scope and decisions
- Vacuum witness system: Lap chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1; local jets, C != 0 normalized to 1.
- M16's stage-10 count is not a proof. The symmetric locus and degenerate strata must be kept separate in any computation.
- Only write X3; import M16 read-only; Python via swarm/sw run X3. No network/packages.
- Initial route: reduce the high levels using their exact affine dependence, calibrate the reduced residual/Jacobian at stage 9, then search at stage 10 with explicit separation from symmetry and G0=0 / dF wedge dG=0. Investigate algebraic normal forms in parallel with reading, without launching other agents.
- Preserve all output and state in runs/. Final high-precision verification required for any promising candidate; float residual alone is a CLAIM.

## Next
Read remaining solver/reduction helpers, inspect saved jets, construct a gauge-controlled affine reduction. Check applicable analytic reductions for a usable invariant obstruction.
