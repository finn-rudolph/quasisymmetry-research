# Lean proof lane X295 · the moving conic with small p in 13

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X295`.

## Assignment

For [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
prove the angular conic exclusion for `Path.no_other` as a separate lemma.
See [the first exceptional alternative](../../lean-pressure/QS/Proofs/TransverseAlgProjective.lean),
[X226’s review §3](../X226/REVIEW.md), [X267’s handoff](../X267/result.md#for-the-other-direction-tests),
[X259](../X259/result.md), [X153 P](../X153/directions.md#angular-directions-a)
and [X157](../X157/algebraic.md#transcendental-g). Look for a common
argument with 20. Check the change of chart and the first variation
on the genuine inputs. Avoid assuming a surface bound whose proof uses
`Path.no_other` or differentiating arbitrary residues.

Use new modules beginning `QS.Lib.TransverseSmallConic` or
`QS.Proofs.TransverseSmallConic`. Check the application from the
actual `Fast.Other` hypotheses for this alternative. Coordinate the
other cases and final assembly through ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
