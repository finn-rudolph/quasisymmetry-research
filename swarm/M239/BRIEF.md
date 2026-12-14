# Lean proof lane M239 · Force-free multiplier and assembly of the public theorem

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M239`. Keep the vacuum project intact.

## Assignment

Prove [43](../../lean-pressure/statements/ForceFreeProfile.md)
`QS.ForceFreeProfile.proof` in `QS/Proofs/ForceFreeProfile.lean`
and the final implication [44](../../lean-pressure/statements/PressureRigidity.md)
in `QS/Proofs/PressureRigidity.lean`. See X171/REVIEW, X162/force_free,
X164/audit, the cited reviews and the exact profiles and actions of 02–03.

Keep the multiplier arbitrary subject only to its relation to the curl.
Include resonant bands and their boundaries. Keep the assertion of
smoothness on the regular interval. Give the full implication of 44
from 41–43 with antecedents explicit, then apply it to the proof terms.
Check that the same physical axis and oriented unit vector appear in
the required clauses. Document any remaining dependency of 43 on 41
or the resonance result, and guard against circular proof dependencies.
New helpers may use the prefix `ProfileForceFree`. Leave all witnesses,
the proofs of 41 and 42 and the separate X186 extension untouched.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M239 check.sh`, commit named
files and use `swarm/sw sync M239` for the lane files.

## Setup

Opus xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/M239`. Time limit
5 hours from 2026-12-14 15:52 EST.
