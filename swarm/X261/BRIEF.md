# Lean proof lane X261 · Generated calculations for the transverse kernel

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in your own
worktree through `swarm/sw lean-pressure X261`.

## Assignment

Move the bulky generated tables, expansions and checks of
[statement 13](../../lean-pressure/statements/TransverseKernelRigidity.md)
out of `lean-pressure/QS/Proofs/` into `lean-pressure/QS/Data/`. This is
the second step of the publication cleanup agreed with the user. Work
in your own worktree. X254 owns 23. Leave 14 and all other statements
alone. Do not edit frozen files or historical reports. No changes to
the mathematics or to the list of unfinished lemmas.

Start with [the X227 handoff](../X227/result.md#pointers-for-a-later-data-move).
At `ce3ad34`, the 142 outputs of `swarm/X227/rows.py` account for 69,399
lines. See [the publication review](../X252/result.md) for all three
interdependent families, including X204 and X226. Inspect their generator
inputs before moving anything. First try to dispense with intermediates
by computing the identities directly. Explicitly remove the former file
size guard in the replacement for X227’s rows.py. Group by mathematical
identity, combining arbitrary numbered divisions into natural modules.
Check the entire family, including X204 and X226. Explain any remaining
large tables or splits. Keep the work of X256 in view. Test a
representative mixed file first. Leave short named applications to
mathematical objects and hypotheses in Proofs. Extract the bulky
calculations. Keep the mathematical claims and guards fixed. Shorter proofs are
welcome. Do not split checks to fit the workstation. If the cleanest
solution preserves a small generated helper with its application,
identify it in your report.

Give the package reproducible generator entry points under `gen/`.
Put production code there and reuse the mathematics of the existing
generators. Keep each natural input together regardless of size. Check regeneration
in scratch against the source expressions, including derivative orders,
guards and factors. Avoid dependencies on deleted paths, private files or
worktree caches. Supply draft Data rows with commands and hashes in
`swarm/X261/REGISTER.md` for ORCH. Update the imports and only section 13
of [the calculation index](../../lean-pressure/CALCULATIONS.md). Keep
the mathematical uses traceable.

Use the targeted pressure checks. Verify the affected modules and tests,
the five local end lemmas and `Path.polar_rows`, and compare the axiom
dependencies of `TransverseKernelRigidity.proof` with the original five
open steps. Request a cached cluster build with the exact revision and
targets for large runs. Preserve the verified source until the replacements
pass. Avoid a full audit or comparator. All small proofs required for the
move are allowed. Commit named files and sync the lane.
