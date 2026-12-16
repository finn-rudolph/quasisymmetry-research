# Lean proof lane X264 · The helical and moving quartic witnesses

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X264`.

## Assignment

Prove `QS.QuarticRigidity_witness` in the matching proof file for
[23](../../lean-pressure/statements/QuarticRigidity.md).
Use [X178’s review and controls](../X178/REVIEW.md#witnesses), the
frozen pressure rows, X87 and the sources of the English statement.
This is witness work only. X254 is reorganizing the proof of 23.

The helix occurs in [26](../../lean-pressure/statements/CubicFirstExclusion.md)
and [29](../../lean-pressure/statements/PressureP6Rigidity.md) as well.
Export a single reusable version that satisfies all three sets of requirements,
including compatibility, if possible. Check its projections to the two
other first clauses. For the moving example look for reusable conic data
for [22](../../lean-pressure/statements/ParticularConics.md). Tell ORCH
which lemmas other writers should use. Leave the other witness proof files
to their writers. Use helper modules beginning `QS.Proofs.QuarticExample`
or `QS.Lib.QuarticExample`. Avoid any dependence on the large certificates
for the obstruction.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.
