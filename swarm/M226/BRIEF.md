# Lean proof lane M226 · Circularity at rank one

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M226`. Keep the vacuum project intact.

## Assignment

Prove [16](../../lean-pressure/statements/RankOneCircle.md) in
`QS/Proofs/RankOneCircle.lean`. See [59416ee3](../../knowledge/graph/59416ee3.md),
X157/result §§1–4, X164/audit and the [output audit](../X177/result.md#16--output-and-downstream-use)
and review of X177. Use 08 and the frozen results 12–15 exactly as
stated. Track the use of each open antecedent separately.

Check the conversion to physical units and both orientations.
Include a test applying the proof to the witness assumptions.
Use new helper modules prefixed `OneCircle`. Leave construction
of the rank one examples and the witness proof to a separate lane.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M226 check.sh`, commit named
files and use `swarm/sw sync M226` for the lane files.

## Setup

Opus xhigh, 4-7, 4 GB, worktree `~/Code/mhd_wt/M226`. Time limit
5 hours from 2026-12-14 12:54 EST.
