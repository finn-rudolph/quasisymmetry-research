# Lean proof lane X190 · The remaining mixed rows at degrees three and four

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X190`. Keep the vacuum project intact.

## Assignment

First use the two proved helpers in [M245](../M245/result.md)
to prove `row31_reduced` in `QS/Proofs/RankMixedRows.lean` and
`row_jets` in `QS/Proofs/RankSliceJets.lean`. Verify the imports
and axiom reports. Also check whether M245's observation about the
dependence of 14 on 12 can be implemented cleanly with the existing
free identities, without copying code or changing any statement.

Then prove `row4_reduced` for
[14](../../lean-pressure/statements/BinormalMixedRigidity.md). Read
the M232 review, the M245 report and its scripts. Keep the degree-four
proof economical to build. The previous local attempt hit the lane's
memory limit. Request larger measurements or builds on the cluster
through the orchestrator. Include the command, memory, cores, time and
artifacts required. Provide reproducible sources for any generated code.

Use new modules prefixed `QS/Proofs/RankMixedFour` or
`QS/Lib/RankRowsFour` and the existing proof files required to connect
the results above. Leave all existing generators, data files, witnesses
and the separate formal moving arc argument untouched.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X190 check.sh`, commit named
files and use `swarm/sw sync X190` for the lane files.

## Setup

Astra xhigh, 4-5, 4 GB, worktree `~/Code/mhd_wt/X190`. Time limit
5 hours from 2026-12-14 20:38 EST.
