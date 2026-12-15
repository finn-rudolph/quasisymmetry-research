# Lean proof lane X217 · Eliminating pressure near a zero Hessian core

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X217`. Keep the vacuum project intact.

## Assignment

Prove `QS.CoreZero.Background.pressure_elimination` in
`QS/Proofs/CoreZeroOpen.lean` for
[39](../../lean-pressure/statements/ZeroHessianRotation.md).
Read X196/result and its review, X168’s orbit argument and reviews,
and the corresponding M247 material. Check the dual calculation
suggested in X196/continuation independently. Account for the moving
plane, the actual coefficients and the differentiated error estimates.
Make no division by a possibly vanishing factor.

Use new modules with prefix `QS/Proofs/CoreZeroElim`. Preserve all
proved reductions and the work on critical_gain. If more lanes are
needed, derive the target from precise smaller lemmas and prove as
many as possible. Report the dependencies of 39 after your work.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X217 check.sh`, commit named
files and use `swarm/sw sync X217` for the lane files.
