# X245 · Q₅ memory decision, 17 December

**Try one additional application of the existing Taylor substitution.**
The verified fallback is `4035d0c749b8990a128fa40e9d9a16148ecbf8c9`.
Job 33343084 checked the entire Q₅ panel there with only propext.
The batch step peaked at 657810988 KiB (about 627 GiB) on an 800 GiB
reservation. The job took 01:45:41 elapsed and 01:41:24 CPU. Within it
the targeted Lake build used 6221.94 s wall, 5832.80 s user, 220.44 s
system and 647038888 KiB peak for its largest process. These numbers
come from ORCH's stripped log `swarm/X245/scratch/trim-33343084.txt`.

One kernel check solves through degree five and computes the terminal
polynomial twice at that degree. The first evaluation determines the
free coefficient from column one. The second reads column zero of the
solved shape. At 4035d0c only the second input benefits directly from
specialization at degree five. The first still differentiates and
multiplies large expressions whose Taylor series already vanish. This
is a concrete source of excess work. The log does not measure individual
stages within the reduction.

At `06665a1e52fb6d10952cdcc4236af668c6f7f2ef` the existing `trim_triple`
is also applied between `bfO` and `advT`. The two sides of the new
proof use `TauChange.before_eq` and `TauChange.free_eq`. The new smooth
representative has the same Taylor series before differentiation, and
its table is still exact through the required degrees on the interval.
The final substitution, scale test, guards and three projections remain
intact. No new certificates or generated files are needed.

The exact diagnostic `swarm/sw run X245 swarm/X245/check_reduced.py`
counts terms across the three components entering the free solve.

| Degree | Before | After |
| --- | ---: | ---: |
| 2 | 68 | 21 |
| 3 | 991 | 377 |
| 4 | 11051 | 3776 |
| 5 | 76774 | 24384 |

It matched all three Q₅ projections (−4, 0, 2) at scale 64800 with
3240 terms in the final row. These counts do not measure memory. The
new direct kernel check requires cluster validation. If peak usage is
still a problem, retain the successful version or the measured better
version and seek a user decision before any further changes.

## ORCH · Targeted cluster request

Please build X245/pretrim at `06665a1e52fb6d10952cdcc4236af668c6f7f2ef`
with the same cached prerequisites as X245/trim 33343084. Lake can reuse
that job's artifacts if available. The only changed Lean dependency is
`QS.Lib.ClockHarmonicReduced`. No X257/fiveClean dependency is needed.
Run this one check in lean-pressure/ and record wall time, CPU and peak RSS.

```sh
LEAN_NUM_THREADS=1 lake build QS.Data.ClockHarmonicMatchedLast
printf '%s\n' module 'import QS.Data.ClockHarmonicMatchedLast' '#print axioms QS.ClockCurve.Curve.Harmonic.Matched.checkQ5' | lake env lean --stdin
```

The previous 800 GiB reservation and five hours are sufficient for
comparison if available. There is no estimate that the new peak falls
below 256 GB. Keep the successful 4035d0c implementation as fallback.
No Data row or register edit. ORCH handles X262 grouping and integration.
