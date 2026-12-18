# X310 · Two proof simplifications for 27 and 25

Keep `5b52491` and `b979284`. The restoration commit `c2d4b30` returns
only [ClockOrdinaryPoleProbe](../../lean-pressure/QS/Lib/ClockOrdinaryPoleProbe.lean)
to its original recurrence. The `lean-pressure` Git tree at both `c2d4b30`
and `b979284` is `0e6ead05a1ca7aed213183dabedfc95714d0fc5b`.
`git diff --exit-code b979284 c2d4b30 -- lean-pressure lean` passed.

**The selected combination awaits ORCH's combined audit.** Both targeted
jobs passed at the distinct revisions below. Neither job ran on the
restored combination. No new or inherited named obligations appeared
in the checked roots. No mathematical GAP or frozen change proposed.
The public theorem, hypotheses, witnesses, data and register are unchanged.

## 27 · Proved at 5b52491

[Job 33547450](../../rounds/R24/cluster_out/X310_section/section_33547450.txt)
passed all six queries through `QS.IndependentClockDimension.proof`.
`Fiber.Test.verified` used only `propext` and `Quot.sound`. The other
five roots also used `Classical.choice`.

The [projection](../../lean-pressure/QS/Lib/HorizonSectionProjection.lean)
uses rows 0 through 4 as pivots. Rows 5 and 6 give P and Q, so
[Jet.jets_val](../../lean-pressure/QS/Lib/HorizonSectionIterate.lean)
at order six covers every retained row. The original seed, moving fields,
auxiliary rows and four linear comparisons remain. The
[soundness proof](../../lean-pressure/QS/Lib/HorizonSectionSound.lean)
returns exactly the pair [Orders.second](../../lean-pressure/QS/Lib/HorizonSectionOrders.lean)
uses. This removes the third quadratic and seventh derivative from X238's
argument while preserving both ideal memberships.

## 25 · Proved at 20d4375

[Job 33547453](../../rounds/R24/cluster_out/X310_clock/clock_33547453.txt)
passed all 24 queries, including `QS.ClockCurveExclusion.proof` and
`QS.ClockCurveExclusion_witness.proof`. Each reported exactly
`propext`, `Classical.choice` and `Quot.sound`.

The retained change from `b979284` removes the unused midQ identity.
In [mid_false](../../lean-pressure/QS/Lib/ClockUnitPlaceSlow.lean),
C alone gives $24j(m-n)(m+n+1)(m+n+2)=0$. The same assumptions give
$j^2=-1$, $m>0$ and $-1<n<m$, making every factor nonzero.
Fourteen face checks remain, including both Q and C at the boundary.
The tested pin also had the exponent-one special case for `Seq.pow`.
It did not save time, so `c2d4b30` restores the simpler original proof.

## Measurements

The [section](../../rounds/R24/cluster_out/X310_section/timings_33547450.txt)
and [clock](../../rounds/R24/cluster_out/X310_clock/timings_33547453.txt)
Lake module times exclude the other work in their build commands.
The [baselines](NOTES.md) come from X238/joint 33299413 and
X291/ordinary 33458989. No elapsed speedup was observed. The two
deletions shorten the proofs. I see no further simple time saving.

| Module | Earlier s | X310 s |
|---|---:|---:|
| HorizonSectionCheck | 1114 | 1266 |
| ClockUnitPlaceChecks | 96 | 206 |
| ClockUnitPlaceLiftChecks | — | 169 |
| ClockOrdinaryPoleDivergentCheck | 8155 | 8417 |

The following cached Lake commands include dependencies. RSS is the
largest process for each command. Both X310 jobs used cache 33517375,
reserved 2 cores and 256 GiB each and overlapped on separate nodes.
Slurm batch peaks were 131059776 KiB for section and 137449024 KiB
for clock. Neither batch peak is a per-module measurement.

| Build | Wall s | User s | System s | Largest process KiB |
|---|---:|---:|---:|---:|
| [33299413 section group](../../rounds/R24/cluster_out/X238_joint/joint_33299413.txt) | 2657.57 | 2154.25 | 111.78 | 155314588 |
| 33547450 section group | 3046.97 | 1817.80 | 593.49 | 116027844 |
| 33547453 unit faces | 323.66 | 88.52 | 6.28 | 8214940 |
| 33547453 unit lift | 552.97 | 87.17 | 6.19 | 9392924 |
| [33458989 divergent](../../rounds/R24/cluster_out/X291_ordinary/ordinary_33458989.txt) | 8383.78 | 8095.68 | 123.55 | 163320076 |
| 33547453 divergent | 9659.73 | 8183.81 | 150.56 | 136121216 |

The [target lists](cluster/README.md) identify all roots. Logs are on
`swarm` at `a46ae1b`. Both delivered logs match those records byte for
byte. Preserve the main JOBS register. No further Lean runs were made.

For ORCH on restart or compaction, follow [AGENTS.md](../../AGENTS.md)
and [working memory](../ORCH/WORKING_MEM.md), rereading the rules,
both full Lean guides including memory and generated data, and current
pressure decisions.
