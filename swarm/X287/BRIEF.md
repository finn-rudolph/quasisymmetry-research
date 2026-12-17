# Lean proof lane X287 · the positive grading and projection in 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X287`.

## Assignment

For [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
prove `Path.fast_grading` in
[TransverseInvPath](../../lean-pressure/QS/Proofs/TransverseInvPath.lean).
Read [X226’s review §6](../X226/REVIEW.md#6-pathfast_grading),
[X153’s grading](../X153/fast.md#grading-at-the-fast-point)
and [X223](../X223/result.md). Look for direct reuse of the
completed local ring, grading and injection in 20. Check the
embedding on the whole orbit field, the finite support condition
on the functional and the surviving angular coordinate.
Take `Center` as supplied. X272 owns its construction.

Use new modules beginning `QS.Lib.TransverseGrading` or
`QS.Proofs.TransverseGrading`. Limit edits in TransverseInvPath to
this proof and its imports. Keep the existing applications intact.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
