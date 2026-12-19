# X273 · Memory review for statement 25

**PAUSED.** ORCH owns 33403879 on the preserved abcd6dc revision.
[The new comparison](cluster/README.md#parameter-terms) is requested at
`d513403794f3783616405996199c1f7da696ef7f`. No local process remains.
No mathematical GAP found. No changes to frozen files or (N).

| Original target in `QS.ClockCurve.Curve.Mixed.Jet` | Completed inputs | Pending |
|---|---|---|
| `exclude_fast` | symbolic application, fast steps, cached bounds and conditional projection | `fast_tail` on new pin, `fast_agrees`, `fast_checked`, application and callers |
| `exclude_linear` | symbolic application, linear steps, cached bounds and conditional projection | `linear_tail` on new pin, `linear_agrees`, `linear_checked`, application and callers |

Neither final exclusion has a reported joint Lean result. The
[previous proof](result_6.md) and its [three generated inputs](REGISTER.md)
remain unchanged apart from the comparison with the mixed row.
All original hypotheses, exceptional cases and X274 inputs are preserved.

## Decision

[Memory assessment](memory.md). The single-threaded Identity build had
reached 253003324 KiB (259.1 GB) and was still rising. Steps completed
at 135703660 KiB. Checking M₆ requires the lower orders too. The new
proof cuts the original right fold before terms involving parameter
slots and checks their seven coefficients separately. The one additional
[generated file](../../lean-pressure/QS/Data/ClockProfileTail.lean)
makes that exact partial sum available to the rest of the computation
without recomputing it. Only keep it if the measured comparison
justifies the change. The new peak is unknown. Further work above
roughly 256 GB requires the user's decision.

## Targeted checks

The [generator](../../lean-pressure/gen/clock_profile_tail.py), symbolic
proof and input modules passed. The [symbolic test](TailShape.lean)
confirmed both decidability goals and [four axiom reports](tail.txt)
with only standard axioms. No local arithmetic build.

```sh
SW_MEM_GB=2 swarm/sw run X273 lean-pressure/gen/clock_profile_tail.py
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X273 lake build QS.Lib.ClockProfileTail QS.Data.ClockProfileTail
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X273 lake lean ../swarm/X273/TailShape.lean
```

All [29 joint queries](stages.in) remain unchanged. Preserve both pins
and record the two new module peaks separately, including elapsed and
CPU cost. Carry [AGENTS.md](../../AGENTS.md) into every handoff and
after compaction. ORCH must follow the full [restart guide and current
user decisions](../ORCH/WORKING_MEM.md). Read all applicable rules, the
full [Lean guide](../../lean/README.md) including memory and data, and
the full current pressure guide via `git show swarm:lean-pressure/README.md`.
