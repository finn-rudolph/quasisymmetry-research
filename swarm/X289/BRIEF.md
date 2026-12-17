# Lean proof lane X289 · ordinary zeros of curvature in 25

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X289`.

## Assignment

For [25](../../lean-pressure/statements/ClockCurveExclusion.md)
prove `finite_zero` and `first_zero` in
[the local comparisons](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean).
Read [X211’s handoff](../X211/result.md), [its review, items 4 and 6](../X211/REVIEW.md),
[X151 D](../X151/zero_places.md), [X152 J §1](../X152/global.md)
and [X152 M part 1](../X152/firstplaces.md).
Read [X283’s handoff](../X283/result.md#reuse-for-x289) for the signed identities and the derivative issue at ramified zeros.
Use X290’s checked ordinary order rule and scaled jets at `81bd74a`.
See its NOTES.md. ORCH supplies both modules and build artifacts.
Retain the disjunction of strong and weak bounds in the first
case and the bound on Kp and profile restrictions in the second.
Check both actual systems, keeping the first oscillator as a
parameter where possible.

Use new modules beginning `QS.Lib.ClockZeroPlace` or
`QS.Proofs.ClockZeroPlace`. Limit edits in the local comparisons to
the assigned lemmas and imports. Coordinate any common input for
ordinary units and poles with ORCH.

Use the frozen dependencies as stated. Keep all frozen files unchanged.
Small proofs in scope are welcome. The written proof is a guide. Use a
shorter mathematical argument if available and explain the change. Verify
the affected targets and their axiom dependencies. Flag problems promptly,
commit named files and sync the lane.

## Setup

Astra xhigh, 0-1, 5 GB, worktree `~/Code/mhd_wt/X289`. Time limit
5 hours from 2026-12-17 04:14 EST.

An ORCH audit is causing heavy disk contention at launch. Start with the
mathematical proof and source work. Until ORCH updates you, please request
Lean checks on the cluster with specific pins and commands. Do not start
local Lean builds while the disk is overloaded. Check your INBOX for updates.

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
Local agents and ORCH builds together have a 10 GB ceiling. This scheduling
limit is enforced in one shared systemd slice. No workstation memory tuning. A few hundred GB per job on an
academic cluster is acceptable. Alert ORCH before costly memory work.
Choose the simplest version that passes. Test a large direct identity
on the cluster before splitting a calculation. Optimize only when a
real obstacle to verification appears.
