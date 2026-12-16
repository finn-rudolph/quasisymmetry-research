# X238 · Direct H1 calculation for 27

## jets

Use branch X238 Lean commit `2fb66ca`, with the pinned pressure cache.
Request 2 cores, one Lean thread, 256 GiB and 2 hours preemptible.
From the repository root with this lane's axiom probe available, run

```sh
cd lean-pressure
export LEAN_NUM_THREADS=1
lake build QS.Lib.HorizonSectionCheck &&
lake lean ../swarm/X238/Axioms.lean
```

If the cache takes only lean-pressure or the exact commit, copy the probe
from this request commit to scratch/X238.lean or use the following names
with the targeted driver.

* QS.IndependentClock.Horizon.Fiber.Test.verified
* QS.IndependentClock.Horizon.Fiber.residual_zero
* QS.IndependentClock.Horizon.Fiber.system

Please preserve the cache for the subsequent link to 27 and return
the stripped log, exit status, CPU and wall time, and peak RSS under
the usual cluster output path. Exit 0 with no sorryAx on these names
verifies the direct computation. A false Boolean requires inspecting
the polynomial comparison. A timeout or memory limit leaves the test
unverified. No generator, external data or vacuum dependency.
The calculation evaluates the first eight jets using the full packed
rows and eliminates the first five columns. On the workstation
`lake build QS.Lib.HorizonSectionProjection` passed. A kernel pilot
on order zero passed in 30.98 s and 3890832 KiB RSS. All eight rows
passed the same projection in a scratch integer calculation.
