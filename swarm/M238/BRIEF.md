# Lean proof lane M238 · The preferred marking and helicity

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M238`. Keep the vacuum project intact.

## Assignment

Prove [42](../../lean-pressure/statements/PreferredHelicity.md),
`QS.PreferredHelicity.proof` in `QS/Proofs/PreferredHelicity.lean`.
Read the sources and contract linked in 42, X171/REVIEW, X174/REVIEW
on marking and winding, and the existing 01–05 proofs. Use the precise
circle and symmetry data of the statement. Check the winding signs in
arbitrary charts, existence of the positive meridian and zero-linking
marking and uniqueness up to the allowed sign.

Keep all previously formalized inputs and consumers unchanged.
Use helpers prefixed `Preferred`. Keep this argument independent of
the proof of 41 wherever its conclusion is already an input. Preserve
the nonconstant strength hypothesis of the frozen theorem.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M238 check.sh`, commit named
files and use `swarm/sw sync M238` for the lane files.

## Setup

Opus xhigh, 2-3, 4 GB, worktree `~/Code/mhd_wt/M238`. Time limit
5 hours from 2026-12-14 15:06 EST.
