# Lean proof lane M237 · Rigidity of the full angular filling

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M237`. Keep the vacuum project intact.

## Assignment

Prove [41](../../lean-pressure/statements/AngularRigidity.md),
`QS.AngularRigidity.proof` in `QS/Proofs/AngularRigidity.lean`.
Read the [conceptual dependencies](../../lean-pressure/DEPENDENCIES.md),
the [X171 review](../X171/REVIEW.md), the statement and source audits
for 05–06, 11, 16, 30, 35, 40, and [X185's application to 41](../X185/result.md).
Read [M235](../M235/result.md) on the tube lemma in PropagateCore.
Check the use of the branch conclusions and the quantifiers carefully.
Include the symmetry of the axis and the union with the regular band.

Build the implication with antecedents explicit, then apply it
to the proof terms. Record exactly which open statements remain.
Keep all frozen statements and their scopes intact. In particular,
the smooth extension in X186 is outside this Lean assignment.
Use new helper modules prefixed `AngularAssembly`. Leave proofs of
the individual branches and 42–44 to their own lanes.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M237 check.sh`, commit named
files and use `swarm/sw sync M237` for the lane files.

## Setup

Opus xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/M237`. Time limit
5 hours from 2026-12-14 15:28 EST.
