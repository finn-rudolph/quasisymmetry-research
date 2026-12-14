# Lean proof lane M231 · The transverse kernel

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M231`. Keep the vacuum project intact.

## Assignment

Prove [13](../../lean-pressure/statements/TransverseKernelRigidity.md),
`QS.TransverseKernelRigidity.proof` in `QS/Proofs/TransverseKernelRigidity.lean`.
Use [the source audit](../X177/result.md#13--transverse-equations),
[X177's review](../X177/REVIEW.md) and the sources at the top of 13.
See M226 and the tests in `QS/Tests/RankOneInterfaces.lean` for the use of 13.

Work at the level of periodic scalar data. Keep all six input rows,
the constant and moving cases and the zero norm arcs. Check the
corrections to the reduced rows before any pole tests. No spatial
closure or globally nonzero chart pivot is available. Read the
transverse proof and the exact comparison in X157.

Use new helper modules prefixed `RankTransverse`. Prove as much
of the argument as possible. If larger steps remain, give their exact
hypotheses and references for a follow-up. Identify any exact computation
needed and how the inputs are obtained. Save the witness for its own lane.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M231 check.sh`, commit named
files and use `swarm/sw sync M231` for the lane files.

For the full check use LEAN_NUM_THREADS=1 if memory is tight. Build a
quartic module on its own first if it hits exit 137. See M223 and M226.

## Setup

Opus xhigh, 0-1, 4 GB, worktree `~/Code/mhd_wt/M231`. Time limit
5 hours from 2026-12-14 13:57 EST.
