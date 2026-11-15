# X11 notes

Status: active, initial audit and guarded normalized Newton implementation (2026-11-14).

Read in order README, SEARCH_INSTRUCTIONS, MISSION; read the named referee sections
and X5 result/reduced Hessian, X7 audit, X10 result. No AGENTS.md was found in the
repository or ancestor chain. All outputs remain in X11; Python uses sw run X11.

## Scope and decisions
- Work on free stage-11 s-gauge chart (b0=|B0|^2=1, e_s0=1), stage-10 feasibility.
  Eight low base directions, affine high fiber optimized after each retraction.
- Reuse X5 exact AD Hessian and physically normalized objective (|u0|=1), with
  physical Cartesian Killing diagnostics from X7. Imports are read-only.
- F=b and G=beta in this chart (not |B|); rank-two diagnostic is
  E=|grad b cross grad beta|/|u0|^3. Track |beta0|/|u0| as well as angle-based
  rank diagnostics. b0=1 fixes the magnetic field scale.
- Fixed positive numerical guards are a search restriction, not a consequence
  of X10's open-dense theorem. Reaching a guard only proves a finite guarded
  trajectory ended; it cannot prove all descending trajectories degenerate.
- No new existence/no-go claim. Existing X4/X5 exact zeros are outside rank two.

## Next round
1. Audit M15/X5 endpoints with normalized value, constraint conditioning, growth,
   rank-two and physical Killing diagnostics; choose representative starts.
2. Guarded trust-region Newton retaining negative curvature, with reproducible
   checkpoints and JSONL; try tangent-displaced new starts varying C/u and es/u4.
3. Validate derivatives and repeat interesting endpoints under rescaling/rho.
4. Record evidence honestly and write result.md only after runs have ended.
