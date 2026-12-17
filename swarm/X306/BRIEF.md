# Lean proof lane X306 · large tilt at the second equilibrium in 13 and 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X306`.

## Assignment

Prove `QS.LargeTilt.edgeClassification : QS.LargeTilt.EdgeClassification`
for the second equilibrium, the common input to the large tilt exclusions in
[13](../../lean-pressure/statements/TransverseKernelRigidity.md)
and [20](../../lean-pressure/statements/ParticularAlgebraicity.md).

Read the endpoint section of `git show e4e1ba6:swarm/X293/interfaces.md`
and X293’s brief. Read the experiments in the same revision of X293's
edge.py, edge_tail.py and edge_guards.py. Use the final guard
reductions in the interface as leads. The precise target is in
`QS.Proofs.AlgLargeTiltInputs`. Keep your proof in a separate module. See also [X153 L](../X153/lifts.md) and
[the original equations](../X153/horizon.md).
Check the two exceptional profiles and the regular recurrence, including
the constant solution. Preserve all coefficient field and sign choices.
If a hypothesis needs to change, report the issue and the reason promptly.
Look for a simpler mathematical argument before developing a certificate.

ORCH supplies AlgLargeTiltFrame and AlgLargeTiltEdge at launch.
Coordinate any required changes through ORCH.
Use new modules beginning `QS.Lib.LargeTiltEndpoint` or
`QS.Proofs.LargeTiltEndpoint`. X305 handles the separate expansion
at the origin. X293 handles applications. Preserve the frozen files.
Verify the targets and axiom dependencies. Commit named files and sync.
