# Lean proof lane X304 · the two large tilt charts in 13 and 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X304`.

## Assignment

Prove both `largeTiltReady` theorems from §X304 of X293's interface
including the final 05:45 correction to `AlgLargeTiltZero`. Keep the
vanishing factors explicit. Supply `Prepared` in both conclusions. This
includes the additional `ZeroLaws` for the vanishing profile. Verify the
normalizations for [13](../../lean-pressure/statements/TransverseKernelRigidity.md)
and [20](../../lean-pressure/statements/ParticularAlgebraicity.md).
See [X153 H](../X153/horizon.md), [its calculation](../X153/horizon.py),
[X157](../X157/algebraic.md), [X158](../X158/algebraicity.md) and
[X226’s review](../X226/REVIEW.md). Check the substitutions in the actual
charts and all required nonvanishing assumptions. Share the argument
between the two settings where possible.

Use new modules beginning `QS.Lib.LargeTiltRows`,
`QS.Proofs.AlgLargeTiltRows` or `QS.Proofs.TransverseLargeTiltRows`.
X293 supplies the rest of the reduction and both applications. X305 handles
the power series classification.

Read the shared interface with
`git show 9c7b21c:swarm/X293/interfaces.md` and X293’s brief.
ORCH supplies the shared AlgLargeTiltFrame and AlgLargeTiltChart
modules and AlgLargeTiltZero at launch. Check INBOX for updates to those files.
Coordinate any required changes through ORCH.
Preserve all frozen statements and definitions. The written proof
guides the choice of argument. Prefer a shorter mathematical route
if one is available. Verify the affected targets and axiom dependencies.
Report any missing hypothesis promptly. Commit named files and sync.
