# Lean proof lane X305 · the large tilt series classification in 13 and 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X305`.

## Assignment

Prove `QS.LargeTilt.classification : QS.LargeTilt.Classification`
as in §X305 of X293's interface. It is the common formal series step for
[13](../../lean-pressure/statements/TransverseKernelRigidity.md) and
[20](../../lean-pressure/statements/ParticularAlgebraicity.md).
See [X153 H](../X153/horizon.md), [the source computation](../X153/horizon.py),
[its verification](../X153/verify_horizon.py) and [the lifts](../X153/lifts.md).
Check all branches including the constant solution over the stated
coefficient field. Look for an argument that avoids unnecessary expansions.

Use new modules beginning `QS.Lib.LargeTiltSeries` or
`QS.Proofs.LargeTiltSeries`. X293 supplies the arc and the applications.
X304 derives the actual chart equations. Check that the formal argument
uses only the supplied premises and does not assume a dimension bound.

Read the shared interface with
`git show 40ec621:swarm/X293/interfaces.md` and X293’s brief.
ORCH supplies the shared AlgLargeTiltFrame and AlgLargeTiltChart
modules at launch. Check INBOX for updates to those files.
Coordinate any required changes through ORCH.
Preserve all frozen statements and definitions. The written proof
guides the choice of argument. Prefer a shorter mathematical route
if one is available. Verify the affected targets and axiom dependencies.
Report any missing hypothesis promptly. Commit named files and sync.
