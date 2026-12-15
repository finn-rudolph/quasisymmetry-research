# Lean proof lane X216 · Critical orbit estimates at a zero Hessian core

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X216`. Keep the vacuum project intact.

## Assignment

Prove `QS.CoreZero.Background.critical_gain` in
`QS/Proofs/CoreZeroOpen.lean` for
[39](../../lean-pressure/statements/ZeroHessianRotation.md).
Use X196/result, its review and the X168 orbit argument and reviews.
Check the change of fit carefully. X196/continuation describes a
possible simplification with weaker intermediate estimates. Treat
that suggestion as unverified. The high mode conclusion must have
the original strength and quantifiers.

Use new modules with prefix `QS/Proofs/CoreZeroGain`. Preserve all
proved reductions and the pressure calculation reserved for X217.
If more lanes are needed, derive the target from precise smaller
lemmas and prove as many as possible. Do not use the final rotation
statement in its own proof.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X216 check.sh`, commit named
files and use `swarm/sw sync X216` for the lane files.

## Setup

Astra xhigh, 6-7, 4 GB, worktree `~/Code/mhd_wt/X216`. Time limit
5 hours from 2026-12-15 02:59 EST.
