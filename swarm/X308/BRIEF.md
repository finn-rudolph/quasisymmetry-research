# Lean proof lane X308 · Memory review for 21 and 23

Read `rules/lean/PROOF_LANE.md`, `lean/README.md`, `lean-pressure/README.md`,
and the user's current cluster memory instruction in `swarm/ORCH/WORKING_MEM.md`.

## Assignment

Quickly assess whether an easy mathematical simplification or split
would reduce peak memory in the following calculations. Aim for an
initial answer in five to ten minutes. Do not start a substantial
redesign. If there is no simple fix, report what you considered and
what decision you would recommend to the user. Distinguish the peak
of a parallel build from an individual identity. See the [single
process measurements](timings.txt) and the [job register](../../rounds/R24/JOBS.md).

1. For X229/det 33342476 (325 GB), read [X229](../X229/result.md),
   [PlaceMixtureJCheck](../../lean-pressure/QS/Proofs/PlaceMixtureJCheck.lean)
   and the entries for 21 in the [index](../../lean-pressure/CALCULATIONS.md).
   Implement an easy fix if available, preserving the proven targets,
   direct applications and registration. Request the exact check on
   the cluster with a pin. No heavy runs locally.
2. Assess X254/prod 33337154 (340 GB for the parallel build).
   Use `git show 97d5d8b:swarm/X254/result.md` and the Lean files and
   cluster.sh at that revision. See X240 for the original trials.
   The current main checkout has the older partitioned version. Leave
   23 untouched and send ORCH the exact scheduling or source change if
   one is useful. Ignore retired tests. No changes to the vacuum project.

Report your first assessment to ORCH in NOTES.md. If an implementation
needs a cluster run, stop at PAUSED with your short handoff.

## Setup

Carry AGENTS.md forward in handoffs. ORCH resumes from
swarm/ORCH/WORKING_MEM.md, the repository rules and both full Lean guides.

Astra xhigh, 8-9, 5 GB, worktree `~/Code/mhd_wt/X308`. Time limit
5 hours from 2026-12-17 09:28 EST.

On the user's new instruction, if a calculation uses or seems likely to need more than roughly 256 GB of cluster memory, quickly assess whether a simple mathematical split or simplification would lower peak usage. Make easy fixes without waiting, keep the same exact theorem and use the cluster for large checks. If there is no easy fix, stop that line and give ORCH the measured peak, driver of memory and the simplest choices for the user. No extended engineering without the user's decision. This threshold concerns cluster calculations, not workstation fitting. A larger allocation alone is not a measured peak.
The local hold is lifted. Share one slot for small incremental local Lean
checks. Use LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock
before each targeted swarm/sw lean-pressure command. The cluster remains
available for larger checks. Keep total local memory within the shared 10 GB cap.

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
limit is enforced in one shared systemd slice. No workstation memory tuning. Use the current pressure guide on swarm. Alert ORCH before costly memory work.
Choose the simplest version that passes. Test a large direct identity
on the cluster before splitting a calculation. Optimize only when a
real obstacle to verification appears.
