STATUS 02:58 | now: PAUSED for X310/section 5b52491 and X310/clock 20d4375 | since last: three independent edits committed | next: ORCH run the two pinned checks with X270/clock attempt 2

**RESUME HERE** · Read INBOX through 02:54. [Both requests](cluster/README.md)
are for ORCH. Use the private cache from 33517375 attempt 2. Keep the main
JOBS register with ORCH. No local job is running. [Provisional report](result.md).
No GAP identified.

* **X310/section** at `5b52491ad69c1e6d41f1ff24d560f663c055c4d4`
  repeats X238/joint's four targets and six roots exactly. If tracing
  failures, the internal steps under `QS.IndependentClock.Horizon.Fiber`
  are `residual_zero`, `Test.sweep_zero`, `Test.first_zero`, `Test.quad_zero`
  and `Orders.second`. The two retained projections use derivatives 0–6.
* **X310/clock** at `20d437549e99d8e48903b6e8ff9fa8c3d939e69a`
  includes `b979284` for midQ and `20d4375` for Seq.pow. It repeats
  the two X291/balanced roots, X290 Face and Lift checks and all 14
  X270/clock roots. Six additional roots under `QS.ClockCurve.Curve`
  are `UnitPlace.Sample.mid_false`, `OrdinaryPole.Series.Probe.Has.pow`
  and both `fast_verified` and `linear_verified` in each of
  `OrdinaryPole.Series.Indicial` and `OrdinaryPole.Series.Integral`.
  These checks already feed the ordinary partner proof.

On resumption compare individual Lake module times from ORCH with the
[INBOX](INBOX.md) baselines. HorizonSectionCheck took 1114 s in 33299413.
In 33458989 ClockUnitPlaceChecks took 96 s and
ClockOrdinaryPoleDivergentCheck took 8155 s. Keep the three changes
separable. If a check fails or the change is unhelpful, report the
affected commit and retain the prior verified proof. No further tuning.
Record the actual axiom lists and timings in the final report.

### Prior cached builds, including dependencies

| Run and build | Wall s | User s | System s | Largest process KiB |
|---|---:|---:|---:|---:|
| [33299413 joint](../../rounds/R24/cluster_out/X238_joint/joint_33299413.txt) | 2657.57 | 2154.25 | 111.78 | 155314588 |
| [33370356 faces](../../rounds/R24/cluster_out/X290_faces/faces_33370356.txt) | 1213.27 | 374.88 | 85.87 | 8224628 |
| [33392957 lift](../../rounds/R24/cluster_out/X290_cleared/cleared_33392957.txt) | 127.36 | 76.36 | 4.72 | 9398136 |
| [33423701 balanced](../../rounds/R24/cluster_out/X291_balanced/balanced_33423701.txt) | 9120.16 | 8889.31 | 85.34 | 163299540 |
| [33458989 unit group](../../rounds/R24/cluster_out/X291_ordinary/ordinary_33458989.txt) | 961.80 | 448.75 | 56.36 | 9397392 |
| 33458989 divergent | 8383.78 | 8095.68 | 123.55 | 163320076 |
| [33517375 local applications](../../rounds/R24/cluster_out/X270_clock/clock_33517375.txt) | 2618.67 | 4613.21 | 143.41 | 190948740 |
| 33517375 filters | 721.94 | 891.88 | 65.55 | 27109716 |
| 33517375 final four targets | 1566.35 | 1636.10 | 52.71 | 22732212 |

For ORCH at restart or compaction, follow [AGENTS.md](../../AGENTS.md)
and [working memory](../ORCH/WORKING_MEM.md), including the repository
rules, full [Lean guide](../../lean/README.md) on memory and generated
data, full [pressure guide](../../lean-pressure/README.md) and current
user decisions. Keep the shared local cap of 10 GB. The cluster's
roughly 256 GB threshold calls for a quick review only.
