# Lean proof lane X272 · The normalized section through F for 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X272`.

## Assignment

For [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
prove `Path.fast_center` in
[TransverseInvPath](../../lean-pressure/QS/Proofs/TransverseInvPath.lean).
Read [X226’s route](../X226/ROUTE.md), [the review, item 5](../X226/REVIEW.md),
[X153’s boundary](../X153/boundary.md), [X158](../X158/algebraicity.md),
[X223](../X223/result.md) and [X224](../X224/result.md). Identify which
parts of the signed argument for 20 can be used for the corrected rows in
13. Check the normalization of the coefficient map at both rates and
the real algebra structure. Avoid divisions by parameters that may vanish.
Use the shorter argument if it gives the precise stated conclusion.

Edit only the assigned proof and imports in the shared file.
New helpers should start with `QS.Lib.TransverseCenter` or
`QS.Proofs.TransverseCenter`. Other agents own the preceding direction tests
and grading. If a common lemma would help those agents, tell ORCH early.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
