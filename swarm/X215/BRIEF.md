# Lean proof lane X215 · Assembly of level six rigidity and circularity

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X215`. Keep the vacuum project intact.

## Assignment

Prove [30](../../lean-pressure/statements/DefiniteCircle.md)
in `QS/Proofs/DefiniteCircle.lean`. Also prove its
input [29](../../lean-pressure/statements/PressureP6Rigidity.md)
in `QS/Proofs/PressureP6Rigidity.lean`. Read X181/result and
review, X162 and X164 as cited. See the proof of the conditional
in `QS/Tests/PressureP6Interfaces.lean` and the checked interfaces
in `QS/Tests/DefiniteCircleInterfaces.lean`. Reuse their arguments
without importing tests. Use the frozen statements through their
proofs. Supply the arclength rescaling and report the remaining
dependencies separately for 29 and 30.

Use new modules starting with `QS/Proofs/DefiniteCircle` or
`QS/Lib/DefiniteCircle`. Keep other companion proofs, existing
generators and witnesses unchanged. Where several lanes are needed,
derive the target from precise smaller lemmas and prove as many as
possible. Identify the sources and dependencies of each open step.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X215 check.sh`, commit named
files and use `swarm/sw sync X215` for the lane files.
