STATUS 21:12 | now: PAUSED for X282/direct 33350317 | since last: all applications checked conditional on the joint test | next: cached StationaryEnd build and axiom checks

## RESUME HERE

Read INBOX.md, BRIEF.md and the lane rules. On restart or compaction
follow AGENTS.md as appropriate to the role, including the Lean and
pressure guides and current decisions in swarm/ORCH/WORKING_MEM.md.
ORCH owns the cluster run and will send results and matching caches.
All local runs completed. Joint test at b5cfcce, applications at 6f4c1e6.
The targeted build of QS.Lib.ClockLeadingMatchApply passed. A scratch
copy of both applications with the joint test as an explicit hypothesis
also passed, with only the three standard axioms (scratch/conditional.lean).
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
The positive quarter test gave M/n² = 12C−11/4 and the adjusted C42
coefficient divided by n³ was −3C/2+l/5+19/160, hence (8l−9)/40
after M=0 with m=0. The guarded joint argument avoids dividing by
a spin pivot. No new tables. Git's shared worktree index is read-only in the shell
sandbox. Use the approved direct git commands for named commits and
invoke swarm/sw sync X282 after them.
