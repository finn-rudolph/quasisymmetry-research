# Lean proof lane M207 · Taylor series of smooth data in the pressure proof

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M207`. Keep the vacuum project intact.

## Assignment

Build the first part of the [field library](../../rounds/R24/formalization/implementation.md#field-library)
in `lean-pressure/QS/Lib/`. This is a proof subtask for [10](../../lean-pressure/statements/PeriodicMomentRigidity.md)
and the particular and clock branches of [19](../../lean-pressure/statements/PressureRows.md).
The applications are [68049543](../../knowledge/graph/68049543.md), X156/rigidity
§§2–4 and its REVIEW, [2831fc81](../../knowledge/graph/2831fc81.md), X162/fields §1,
X152/algebraic and its REVIEW. Use M204's open lemmas to choose an actual test.

Prove the real-to-complex Taylor series construction and its operations in
the plan, including the ordinary formal derivative. Test the library by
transferring equations of the mixed arc of 10 at a real center with the
required nonvanishing or nonconstancy facts. Identify exactly what is still
required to pass from local identities to a real arc. Keep the reusable proofs
independent of the moment system. Use `TaylorField*` for new module names.
Do not edit M204's files or the statement definitions under development.
If porting code follow [the audit](../../rounds/R24/formalization/implementation.md#selective-port-from-n)
and record it before the port. Prefer a tested self-contained part of
the library if later applications would need a new substantial theory.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M207 check.sh`, commit named
files and use `swarm/sw sync M207` for the lane files.

## Setup

Opus xhigh, 4-7, 4 GB, worktree `~/Code/mhd_wt/M207`. Time limit
5 hours from 2026-12-14 06:23 EST.
