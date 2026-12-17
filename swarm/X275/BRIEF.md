# Lean proof lane X275 · Mixed products on the signed sections of 13 and 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X275`.

## Assignment

Prove the two mixed implications in the common input to
[StarTests](../../lean-pressure/QS/Proofs/AlgFastBranchStarTests.lean)
for [20](../../lean-pressure/statements/ParticularAlgebraicity.md) and
[13](../../lean-pressure/statements/TransverseKernelRigidity.md).
Start from request 1 in `git show 6b0e55f:swarm/X271/NOTES.md`.
See [X158’s proof](../X158/algebraicity.md#3-the-last-surface),
[the recurrence](../X158/boundary.py), [the mixed calculations](../X158/check_mixed.py),
[the matrix routine](../X153/P_matrix.py), [X223’s review](../X223/REVIEW.md)
and the common input in `git show acd6a7a:swarm/X272/NOTES.md`.

X271 owns the shared F and W0 inputs and the passage from the actual
series to their equations. You own the algebraic deduction of Products
including the finite checks. Make the field assumptions, denominators,
coefficient order, resonance, guards and exact quotient explicit.
Try the first case at degree 15 early. Seek a common argument or direct
verification before generating any lists of multipliers. If the short
matrix certificate is needed, verify it in Lean from the same inputs.
Coordinate your exact statement with X271 through ORCH.
Use `git show e89498e:swarm/X271/INTERFACE.md` for the precise signature.
ORCH supplies AlgStarSection and its inputs at `fda8a08` in your
worktree. Check your first test and shared definition together.

Use new modules beginning with `QS.Lib.AlgStarMixed` or
`QS.Proofs.AlgStarMixed`. Avoid edits to other lanes’ files.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 4-5, 5 GB, worktree `~/Code/mhd_wt/X275`. Time limit
5 hours from 2026-12-16 19:36 EST.

For a short paper and website, keep the argument easy for a fresh agent
to trace through named lemmas. Before expanding a family of cases, look
for a mathematical shortcut. For a large new certificate family outside
your assignment, derive your result from the precise named obligation
and hand off its inputs, guards, source, consumer and first test to ORCH.
Apply this to inherited algebra too. First decide whether any large
generated files are actually needed. Prefer direct checks from the inputs.
Remove intermediates and splits kept only for old workstation memory
limits. Explain why any large family still needs to be generated.
There is no file size limit. Do not split files for size.
Keep small checks with their argument. Any module prefix
restriction above applies to Proofs and Lib. Use lean-pressure/QS/Data/
for all bulky generated tables and checks, with generators in gen/
and register rows coordinated with ORCH. Point from the mathematical
lemma to the checked identity and generator. Preserve verified inputs until the replacement passes.
Place a reason immediately before each set_option maxHeartbeats.
Use the pressure guide's targeted end checks. No lane-wide audit or
comparator. Use cached dependencies. Work on the conceptual
proof and certificates that naturally fit. Do no memory engineering for
local limits. For larger builds preserve sources and exact commands,
commit your work, request a cluster run and return PAUSED if blocked.
The local cap is for scheduling only. A few hundred GB per job on an
academic cluster is acceptable. Alert ORCH before costly memory work.
Choose the simplest version that passes. Test a large direct identity
on the cluster before splitting a calculation. Optimize only when a
real obstacle to verification appears.
