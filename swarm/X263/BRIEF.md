# Lean proof lane X263 · Mixed calculations in statement 14

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` for conventions and
`lean-pressure/README.md`. Only the pressure project is in scope. Work in a
private worktree. The user wants files organized by mathematical content.

## Assignment

Check the large calculations for [14](../../lean-pressure/statements/BinormalMixedRigidity.md)
and their uses in 15. Follow the [calculation index](../../lean-pressure/CALCULATIONS.md),
[X252](../X252/result.md), [M245](../M245/result.md),
[X190](../X190/result.md) and [X201](../X201/result.md).
Inspect the 55 mixed or generated Proofs files as well as M245’s nine
RankRows helpers in Lib. Check the actual generators and imports. The
file count is an inventory, never a target.

Prefer a common proof, or evaluation from the original expressions, to
intermediate tables. Consolidate any divisions made solely for size.
Keep independent mathematical identities distinct if that makes them
easier to use. Move remaining bulky generated inputs and closed checks
into `lean-pressure/QS/Data/`. Leave short uses and applications with
the proofs. Preserve every frozen file, guard and mathematical target.
Small proofs for the change are allowed. Keep generator entry points in
`lean-pressure/gen/`, test regeneration, and send replacement register
rows, hashes and removed paths to ORCH in `swarm/X263/REGISTER.md`.
Edit only section 14 in the index. Leave historical reports intact.

Check the replacement against the original inputs, including derivative
orders, normalizations and exceptions. Verify the affected modules and
tests and the dependencies of 14 and 15 with the targeted workflow.
Report any remaining large family and why it is needed.
