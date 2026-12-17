STATUS 22:16 | now: PAUSED for X282/corrected 33357121 | since last: exact replay passed both charts and two pilot tests | next: cached applications and axiom checks

## Correction

The original b5cfcce comparison failed on 33350317. Replaying all
7811 terms and both jet families with the original Lean multipliers,
slots and rules gives all guards true. In bounded spin the profile
produces terms up to s⁷a. Five sa reductions leave factors of (1+s)a
after s²=1. In fast spin rewriting only the left leaves 414720n³a
from the target. In d894257, first reduce s² in bounded spin and
apply the chart rules to both sides. Both replay residuals vanish.
The source identity, guards, inputs and theorem statements are intact.
The cached ClockLeadingMatchApply build passed at d894257. Both
applications with the joint result supplied as a hypothesis passed
again in scratch/conditional.lean with the three standard axioms only.
See replay.txt for exact residuals, guards, pilot values and commands.
ORCH should keep the main JOBS register at integration.

## RESUME HERE

Read INBOX.md, BRIEF.md and the lane rules. On restart or compaction
follow AGENTS.md as appropriate to the role, including the Lean and
pressure guides and current decisions in swarm/ORCH/WORKING_MEM.md.
All local runs completed. ORCH submitted d894257 as job 33357121
using cache 33350317 and will send results and matching caches.
The actual roots still require LeadingMatch.verified.

On success and return of the matching check artifacts, run in order

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X282 lake build QS.Lib.ClockEndBalanceStationaryEnd >lean-pressure/scratch/end.log 2>&1
SW_MEM_GB=5 swarm/sw lean-pressure X282 lake lean scratch/axioms.lean >lean-pressure/scratch/axioms.log 2>&1
```

Inspect both logs and report results, including the actual root axioms,
in result.md. On false, isolate the failed guard or identity. Scratch
explore.py, lift.py, ver.py and verify.py were exact exploratory checks.
On resource stop contact ORCH before splitting or optimizing. Do not
rebuild ClockLeadingMatchCheck locally.

## Comparison

Base f0828ee. See BRIEF.md and cluster/README.md. Exact exploratory computation gave
120 C42adj − is N − n(9−4r²+8rs) M = 24 n³ ((1−3s)l+9(s−1)m−15a)
at the leading weight. M and N in this line include the jet table factors
12 and 360. Use reverse_eq at negative half to restore the individual
C42 coefficient. At signed −3/4 retain both first inputs through
subtraction. Fast spin uses 2t² = 4−9rs from Balance.fast_unmatched.
Writing A = 120 C42adj, the positive quarter test at a=m=0 gives
(4A + 5nM)/n³ = 96l−108, hence (8l−9)/40 for C42adj/n³ after M=0.
At negative half with l=m=0 the same check gives
(A + 8nM)/n³ = 84a−432. The guarded joint argument avoids dividing by
a spin pivot. No new tables. Git's shared worktree index is read-only in the shell
sandbox. Use the approved direct git commands for named commits and
invoke swarm/sw sync X282 after them.
