# Lean proof lane X275 · Mixed products on the signed sections of 13 and 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X275`.

## Assignment

Prove the two mixed implications in the common input to
[StarTests](../../lean-pressure/QS/Proofs/AlgFastBranchStarTests.lean)
for [20](../../lean-pressure/statements/ParticularAlgebraicity.md) and
[13](../../lean-pressure/statements/TransverseKernelRigidity.md).
Start from request 1 in `git show 6b0e55f:swarm/X271/NOTES.md`.
See [X158’s proof](../X158/algebraicity.md#3-the-last-surface),
[the recurrence](../X158/boundary.py), [the mixed calculations](../X158/check_mixed.py),
[the matrix routine](../X153/P_matrix.py), [X223’s review](../X223/REVIEW.md)
and the common input in `git show acd6a7a:swarm/X272/NOTES.md`.

X271 owns the shared F and W0 inputs and the passage from the actual
series to their equations. You own the algebraic deduction of Products
including the finite checks. Make the field assumptions, denominators,
coefficient order, resonance, guards and exact quotient explicit.
Try the first case at degree 15 early. Seek a common argument or direct
verification before generating any lists of multipliers. If the short
matrix certificate is needed, verify it in Lean from the same inputs.
Coordinate your exact statement with X271 through ORCH.
Use `git show e89498e:swarm/X271/INTERFACE.md` for the precise signature.
ORCH supplies AlgStarSection and its inputs at `fda8a08` in your
worktree. Check your first test and shared definition together.

Use new modules beginning with `QS.Lib.AlgStarMixed` or
`QS.Proofs.AlgStarMixed`. Avoid edits to other lanes’ files.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
