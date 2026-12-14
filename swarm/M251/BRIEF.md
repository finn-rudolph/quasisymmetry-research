# Lean proof lane M251 · Finish the zero-Hessian moment equations

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M251`. Keep the vacuum project intact.

## Assignment

Complete the proofs of `first_moment` and `second_moment` in
`QS/Proofs/ZeroMomentPhysics.lean`. Verify that this completes both
[09](../../lean-pressure/statements/ZeroHessianMoments.md) and
[11](../../lean-pressure/statements/ZeroHessianCircle.md) in the same
check. Consult [M242](../M242/result.md#the-substitution-into-the-trace-identity),
[M243](../M243/result.md), M230, M216's review and the cited X156 material.

Use the exact hypotheses in the existing consumers. Look at
`first_moment_of_traceRest`, `second_moment_of_traceRest` in
`MomentForcingTrace` and `transverse_first`, `transverse_second`
in `MomentTransverseRows`. Check frame order and signs carefully.
Keep all helper modules upstream of the consumers. Change only
the two missing proofs, their documentation and imports in
`ZeroMomentPhysics` and, if needed, new `QS/Proofs/MomentAssembly`
helpers. Report the axiom lists for both final statements and any
further open dependencies. The orchestrator handles comparator runs.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M251 check.sh`, commit named
files and use `swarm/sw sync M251` for the lane files.

## Setup

Opus xhigh, 4-5, 4 GB, worktree `~/Code/mhd_wt/M251`. Time limit
5 hours from 2026-12-14 17:46 EST.
