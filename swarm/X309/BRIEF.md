# Lean proof lane X309 · Smaller isotropic check for 13 and 20

Read the rules in rules/lean/PROOF_LANE.md and both complete Lean guides.
Apply the current user decisions in swarm/ORCH/WORKING_MEM.md.

## Assignment

Implement the easy change X271 identified for the X292 check.
See `git show 0f9955c:swarm/X271/memory.md` and the implementation
at `git show 121be98:lean-pressure/QS/Proofs/AlgStarDirect.lean`.
The original successful check used roughly 727 GB in job 33402889.
The repeated check with regrouped inputs in 33419056 has already
crossed the user's threshold. It runs separately as a fallback.

Use the supplied `0607579` inputs. Scope is QS.Proofs.AlgIsotropicCheck
and your lane folder. Preserve the theorem, hypotheses, applications
and all frozen files. Do not import the large X271 proof. If needed
coordinate a common small helper with ORCH. Check a small example and
the logical steps locally under the shared lock. Send ORCH a targeted
cluster request in NOTES.md with the exact source pin and axiom check.
Pause after the request. No prolonged optimization. If no easy fix
works, explain the alternatives for the user and pause. Give the
initial decision within a few minutes. Follow the pressure guide
for final checks after the full calculation.

## Setup

Carry AGENTS.md forward in handoffs. ORCH resumes from
swarm/ORCH/WORKING_MEM.md, the repository rules and both full Lean guides.

Astra xhigh, 6-7, 5 GB, worktree `~/Code/mhd_wt/X309`. Time limit
5 hours from 2026-12-17 09:31 EST.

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
