STATUS 16:12 | now: PAUSED for ORCH X266/jets 33313899 | since last: verified conditional proofs, inherited dependency and clean diff | next: check unconditional roots with matching Check cache

## RESUME HERE

Read INBOX.md and the report for the Lean sources at 7bf1c5c (result.md or result_1.md after resuming). The check was submitted at d306801. Its inputs are unchanged through 7bf1c5c. ORCH manages the run and returns the logs and matching artifacts. Shared X257 inputs from f5d2d3a and e8579f3 are in c7ff9ab and d306801. Merge those dependencies only once. The shared integer jet API for both spin charts was relayed at 3d433a6.

On success after ORCH installs the cached Check artifacts, run the commands below from the worktree root. Allow Lake to check freshness. Avoid running the large direct reduction locally. Check for propext only on Divergent.tests and only the three standard axioms on the three assigned statements. The last two targets inherit Rates.third_projection_raw in this checkout. See the report for the conditional checks.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X266 lake build QS.Lib.ClockEndBalanceDivergent
cat > lean-pressure/scratch/X266Final.lean <<'LEAN'
module
import QS.Lib.ClockEndBalanceDivergent
import QS.Lib.ClockDivergentCheck
import QS.Lib.ClockDivergentApply
open QS.ClockCurve.Curve
#print axioms Divergent.tests
#print axioms Rates.Fast.third_raw
#print axioms Rates.Fast.second_integer
#print axioms Rates.Fast.seven_raw
#print axioms Rates.Fast.classify
#print axioms EndPlace.divergent_table
LEAN
SW_MEM_GB=5 swarm/sw lean-pressure X266 lake lean scratch/X266Final.lean
```

On preemption keep the sources unchanged for retry. On a resource failure check the recorded wall, CPU and peak RSS with ORCH before changing the direct calculation. On a failed equality check the five row normalizations, term guards, pass counts, and new rule pivots in ClockDivergentCode. The code checks the full reduction at once with no generated intermediate tables. The pole of z fixes the clock convention. All three applications assume s = 1 explicitly.

For git, precommit each named file via the approved git prefix. In this sandbox the sync wrapper's redundant git add gets a read-only index.lock error. Run swarm/sw sync X266 after the explicit commits and verify clean git status.
