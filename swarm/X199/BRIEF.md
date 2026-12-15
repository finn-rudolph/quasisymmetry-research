# Lean proof lane X199 · Algebraicity for a finite Fourier residual

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X199`. Keep the vacuum project intact.

## Assignment

Prove [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
in `QS/Proofs/ParticularAlgebraicity.lean`. Start with X178/result and
its review, X153/theorem, X152/cubic, X158/algebraicity and their
reviews. Preserve the exact local hypotheses and allow the indicated
frequency lattice. Check the distinction between smooth and analytic
data at each step.

Use new modules prefixed `QS/Proofs/ParticularAlg` or
`QS/Lib/ParticularAlg`. Separate reusable algebraic tools and any
finite computation. Follow the pressure package provenance rule for
any port of a general lemma. Keep the argument independent of the
vacuum theorem and the other proof lanes. If several lanes are needed,
prove the implication from precise smaller lemmas and close as many as
possible. Leave all witnesses and other companion proofs untouched.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X199 check.sh`, commit named
files and use `swarm/sw sync X199` for the lane files.

## Setup

Astra xhigh, 2-3, 4 GB, worktree `~/Code/mhd_wt/X199`. Time limit
5 hours from 2026-12-14 21:14 EST.
