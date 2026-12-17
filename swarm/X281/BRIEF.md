# Lean proof lane X281 · The common H1 projection for 13 and 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X281`.

## Assignment

For [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
prove `Signed.projection` in `TransverseCenterProjection.lean`
at `9242679`. For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
prove `Signed.TiltCurve.quadratic` in
[the star tests](../../lean-pressure/QS/Proofs/AlgFastBranchStarTests.lean).
Use the H1 handoff in `git show 9242679:swarm/X272/NOTES.md` at 19:27,
[X153’s lifts](../X153/lifts.md), [its check](../X153/verify_lifts.py),
[X157’s transfer](../X157/algebraic.md), [X223’s review](../X223/REVIEW.md)
and [X224’s remaining tests](../X224/result.md#what-remains-on-20).
ORCH supplies X272’s interface.

Seek a common calculation with both specializations. Check which
terms of the actual pressure equations each ideal comparison requires.
In particular, verify the linear projection at all values of the
parameter where needed. Retain the guards used in both applications.
Use new modules beginning `QS.Proofs.AngularHOne` or
`QS.Lib.AngularHOne`. Limit edits in shared files to these two
proofs and imports. Coordinate any additional inputs via ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
