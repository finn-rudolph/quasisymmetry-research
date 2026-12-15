# Lean proof lane X209 · Quartic transport and rigidity at P6

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X209`. Keep the vacuum project intact.

## Assignment

Prove [23](../../lean-pressure/statements/QuarticRigidity.md)
in `QS/Proofs/QuarticRigidity.lean`. Read X178/result and review,
the X85 and X151 sources and reviews in the companion. Include
both phases of both fourth degree modes and both conic geometries.
Use the frozen 22 through its proof. Check exactly which pressure
equations depend on the transported pairs. Separate the general
argument from coefficient calculations and use any applicable
verified identities in this package.

Use new modules prefixed `QS/Proofs/QuarticRigidity` or
`QS/Lib/QuarticRigidity`. Preserve existing generators, witnesses
and all other statements and proofs. If several lanes are needed,
derive the whole statement from precise smaller lemmas and close
as many as possible. List any missing identities with their sources.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X209 check.sh`, commit named
files and use `swarm/sw sync X209` for the lane files.

## Setup

Astra xhigh, 4-5, 4 GB, worktree `~/Code/mhd_wt/X209`. Time limit
5 hours from 2026-12-14 22:19 EST.
