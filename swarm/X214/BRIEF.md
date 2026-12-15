# Lean proof lane X214 · Four rows with an independent clock

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X214`. Keep the vacuum project intact.

## Assignment

Prove [28](../../lean-pressure/statements/IndependentClockExclusion.md)
in `QS/Proofs/IndependentClockExclusion.lean`. Read X180/result
and review, X161 and the X165 extension cited in the companion.
Use 27's frozen interface as appropriate. Preserve the exact Taylor
hypotheses, both dimensions and both pairs. Separate the mathematical
reductions from any finite calculations. If further certificates are
needed, specify the mathematical identities before the computation.

Use new modules starting with `QS/Proofs/IndependentClockExclusion` or
`QS/Lib/IndependentClockExclusion`. Keep other companion proofs, existing
generators and witnesses unchanged. Where several lanes are needed,
derive the target from precise smaller lemmas and prove as many as
possible. Identify the sources and dependencies of each open step.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X214 check.sh`, commit named
files and use `swarm/sw sync X214` for the lane files.
