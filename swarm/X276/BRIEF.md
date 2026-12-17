# Lean proof lane X276 · The signed N row in the angular chart of 20

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X276`.

## Assignment

For [20](../../lean-pressure/statements/ParticularAlgebraicity.md)
identify the actual `p.nSeries` on the signed section with the explicit
pressure polynomial used by the shared product tests. Read request 2
in `git show 6b0e55f:swarm/X271/NOTES.md`. Coordinate the common
interface with X271 via ORCH. Check
[the series formula](../../lean-pressure/QS/Proofs/AlgSignedLiftSection.lean),
[X265’s handoff](../X265/result.md#input-for-the-star-and-secondary-recurrences),
[X153’s end calculation](../X153/n_end.py),
[X158’s proof](../X158/algebraicity.md#3-the-last-surface)
and `git show acd6a7a:swarm/X272/NOTES.md` for the related argument in 13.

Use `git show e89498e:swarm/X271/INTERFACE.md` for the precise signature.
ORCH supplies AlgStarSection and its inputs at `fda8a08` in your
worktree. For 13 see request 2 at the end of
`git show 36e3fe6:swarm/X272/NOTES.md` and `Signed.residual_identity`
in `git show 36e3fe6:lean-pressure/QS/Proofs/TransverseCenterResidual.lean`.
X280 handles the preceding weight-seven comparison. Factor out the specialization
X272 needs before requiring a particular germ in the application to 20.
Relay the common signature through ORCH.

Prove the exact nonzero normalization including the factor 360.
Start with the weight-seven restriction of `NRow.formula`.
Use the six differential equations on the section and preserve the
resonance at index ten. X271 supplies d and h, the M reduction, the
common polynomial input and the final differentiated identity.
State the reusable algebraic portion separately if it will also serve
the corrected rows in 13 or the secondary points. Share the signatures
with ORCH early. Provide the Lean verification of the finite identity
as part of this assignment.

Use new modules beginning with `QS.Lib.AlgStarN` or
`QS.Proofs.AlgStarN`. Avoid edits to other lanes’ files.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 2-3, 5 GB, worktree `~/Code/mhd_wt/X276`. Time limit
5 hours from 2026-12-16 19:33 EST.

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
