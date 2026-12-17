# X274 · Mixed-profile determinant replay for 25

**PAUSED at ORCH's request.** ORCH submitted [shared](cluster/README.md#shared)
at `afd6075` as `33358497`, using the cache from `33342434`. The two
full kernel reductions are pending. No new or inherited admission in
the checked symbolic proof. No mathematical GAP or frozen change.
All checks here are internal.

## What changed

The two direct attempts ran out of memory in ClockSylvesterTests.
Both ran the same six checks per profile. Each of the three
`minorTest` reductions started from the packed order-six recurrence
via `s.row`. Lean creates a separate kernel lemma for each
`decide +kernel` call, so the recurrence is not shared across them.
X273's recurrence and degree checks alone exhausted 256 GiB as well.
The killed jobs give no indication which exact row or operation was active.

I isolated the downstream work using [the fast grid probe](probe.py)
and the same coefficients. Subtracting the input-only peak gives
0.71 GiB for 26 minor evaluations and 0.67 GiB for 26 resultant
evaluations. This points to input reconstruction as a major cost.
The estimates do not rule out nonlinear growth elsewhere.

The replacement reads **one common list of seven polynomials** per
profile for both lanes. The [shared inputs](../../lean-pressure/QS/Lib/ClockProfileShared.lean)
and generator match X273 `884026f` byte for byte. The only parameter
added to the minor checker is the row function. The original matrix,
integer scaling, exceptional column factors and all grids are unchanged.
[Sound](../../lean-pressure/QS/Lib/ClockSylvesterSound.lean)
rewrites the row argument by exact equality before applying the
original projection proof. It cannot consume a free replacement row.

I retained just two generated inputs for this step. X273's common
polynomials allow the two lanes to reuse the expensive equality.
The five modular polynomials per profile in [Tests](../../lean-pressure/QS/Data/ClockSylvesterTests.lean)
are the candidates needed to prove the interpolation identities and
coprimality. Their coefficients are unchanged. No modular matrix
table, additional pivots, subgrids or new intermediate certificates
were retained. See [the earlier report](result_1.md) for the degree,
scaling and lift argument. In particular there is no division by a
specialized scalar and 1184 remains only a residue-field observation.

## Measurements and replay estimate

[Measurements](probe.txt) include wall and CPU time and maximum
process RSS. Local elapsed times include queueing.

| Check | Wall s | User + system s | RSS KiB | Outcome |
|---|---:|---:|---:|---|
| Direct 33334038 | 2641.94 | 2460.58 | 268316132 | Memory limit |
| Direct 33342434 | 7038.63 | 6840.63 | 804138408 | Memory limit |
| Fast input baseline | 30.62 | 18.28 | 1814148 | Passed |
| Fast minor, 26 points on residue inputs | 20.36 | 21.61 | 2556240 | Passed |
| Fast resultant, 26 points | 16.81 | 20.03 | 2520612 | Passed |
| Shared seven-row pilot, both profiles | 134.65 | 138.39 | 4298724 | Passed |
| Joint application with hypotheses | 15.62 | 12.59 | 1564100 | Passed |

Per profile there are 988, 1014 and 925 minor evaluations, then 1251
and 1189 resultant evaluations and a final nonzero resultant. Linear
extrapolation of incremental RSS from the fast probes suggests roughly
28 GiB and 33 GiB respectively for one complete grid of each type
before the extra shared-row setup. Treat these as scheduling estimates
only. The shared-row pilot checks one entire row and five other minor
points, plus two resultant values. Its time includes reconstructing
the cells separately for each proof. The two-profile replay must also
include X273's common equality and bounds, the final coprimality tests
and independent kernel replays. Use the actual full timings from the
shared jobs when available. Neither the common equality nor the total
peak can be inferred from this pilot.

## Targets and remaining work

* `Kind.tests.projection` and every supporting symbolic lemma are
  **proved**. The cached build of `QS.Lib.ClockProfileShared` and
  `QS.Lib.ClockSylvesterSound` passed (7561 jobs at `afd6075`).
  All [15 queries](core.in) after the change at `4e63e9d` matched
  [core.txt](core.txt) with just the three standard axioms.
* The [kernel pilot](sample.sh) passed using the actual common rows,
  including all three minors on each profile at (1,1).
  [Joint](joint.sh) checks both exclusions with X273's
  `Agrees.apply_both` at `47f5d04` and the X274 test predicate as
  hypotheses. Both give only `propext`, `Classical.choice`, `Quot.sound`.
* `Kind.fast_projection` and `Kind.linear_projection` are written in
  [Application](../../lean-pressure/QS/Lib/ClockSylvesterApplication.lean).
  Each takes `s.row = s.cachedRow` and returns the original `s.Projection`.
  These builds and [their axiom queries](application.in) await the full
  proofs `Witness.fastTests` and `Witness.linearTests` in job 33358497.
  Neither closed computation is claimed proved yet.
* X273 owns `Agrees`, `Cached` and application at `exclude_fast` and
  `exclude_linear`. Their two inherited admissions remain outside this
  lane. Use `a.apply_both b Kind.fast_projection` or the linear version
  with the corresponding proofs a and b. ORCH owns the combined audit
  and should arrange fresh review of the arithmetic and common equality.

Reproduce the local checks from the repository root.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X274 lake build QS.Lib.ClockProfileShared QS.Lib.ClockSylvesterSound
SW_MEM_GB=5 swarm/sw lean-pressure X274 lake env lean --stdin < swarm/X274/core.in
bash swarm/X274/sample.sh
bash swarm/X274/joint.sh
```
