# Lean proof lane X310 — remove unused work in statements 25 and 27

Use `rules/lean/PROOF_LANE.md`, the full Lean guides and the user's
pressure decisions in working memory. Work only in your own X310
directory and in the relevant small `lean-pressure/QS/Lib/` files. Start
from the private combination of X245stage2 at `964f873` and current
administration. No changes to the register, data, definitions, statements,
witnesses or interfaces of a frozen theorem. No new proof obligations.

## Scope

The user wants **simple** reductions to cluster verification time. The
existing checks passed. Preserve those commits, with each change in a
separate new commit so we can take or leave it. Limit this to three
author suggestions. Stop at the first sign of significant new proof work
for any suggestion and report it. Aim for 15 minutes of active work, at
most 30 minutes on the edits together. No search for other optimizations.

1. For 27 see [X238](../X238/result.md) and its HorizonSection files.
   Check its observation that `Orders.second` discards the third quadratic.
   If sound, remove the unused seventh derivative from this computation
   and simplify the projection, bounds, soundness and application together.
   Preserve the actual differentiation inputs needed by the two retained
   rows. Ensure the private intermediate statements still suffice for all
   consumers. Keep the public theorem and its hypotheses unchanged.
2. For 25 see [X290](../X290/result.md). Remove the unused midQ calculation
   only if midC alone proves mid_false with exactly the same hypotheses.
3. For 25 see [X291](../X291/result.md). For Seq.pow in ClockOrdinaryPoleProbe,
   skip multiplying by one at exponent one. Compare Pair.powP. Keep all
   checks, inputs, guards and mathematical conclusions intact.

Only small incremental Lake checks if readily cached. No rebuilding large
dependencies here. ORCH handles all cluster actions. For 27 please give a
revision and request X310/section with the same targets and roots as
X238/joint. For 25 give a different revision and request X310/clock
on the same tests as X291/balanced, the X290 checks and the X270/clock
applications. We will use the X270/clock cache. Ensure the two requests have
distinct pins. In NOTES name any additional roots to inspect and any
prior timings available. If both changes for 25 are skipped, omit that
request. Do not spend time waiting for the cluster. Return PAUSED once
the requests and your provisional report are ready. ORCH will compare the
results and ask you to finalize. No other experiments.

## Setup

ORCH resumes from
swarm/ORCH/WORKING_MEM.md, the repository rules and both full Lean guides.

Astra xhigh, 0-3, 4 GB, worktree `~/Code/mhd_wt/X310`. Time limit
1 hour from 2026-12-18 02:51 EST.

The user's 17 Dec clarification: roughly 256 GB on the cluster triggers a quick assessment only. It is not a limit or a reason to delay a proof. The user accepts X271 at 364 GB and X257 at 673 GiB if its simple alternative is unhelpful. Take simple fixes, especially when they save time. Prefer the simplest verified proof. No extra machinery just to get below a number. For substantially larger peaks report the measurement and choices to ORCH if no easy fix, and ask before any extensive optimization. When a cluster check takes more than 15 minutes, report any simple time saving or say if you see none. Separate dependency builds from the calculation. Avoid elaborate work. Distinguish reservations from actual peak and separate concurrent processes. Keep the shared local 10 GB cap.
The local hold is lifted. Share one slot for small incremental local Lean
checks. Use LEAN_NUM_THREADS=1 SW_MEM_GB=4 flock -x swarm/.state/pressure-slot-audit.lock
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
