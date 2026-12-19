# Pressure verification time

On 18 December the authors of 31 pressure lanes reviewed their slow
cluster checks. We screened completed jobs over 15 minutes, including
some builds with several short targets. We excluded benchmark-only jobs
and calculations already replaced by faster checks. See the [job register](../JOBS.md)
for elapsed times, resources and attempts. The [pressure guide](../../../lean-pressure/README.md#large-calculations)
applies this review to future checks.

## Small changes to test

The times below come from individual Lake build lines on the cluster.
They exclude the queue and work on separate imported modules.
They are elapsed times, subject to machine load. Compare the same checks
and their consuming proofs before adopting an edit.

| Author | Module | Earlier time | Decision |
|---|---|---:|---|
| X238 | HorizonSectionCheck | 1,114 s in [33299413](../cluster_out/X238_joint/timings_33299413.txt) | Test whether the two quadratics used in 27 suffice without taking a seventh derivative. |
| X291 | ClockOrdinaryPoleDivergentCheck | 8,155 s in [33458989](../cluster_out/X291_ordinary/timings_33458989.txt) | Return the series itself at exponent one. |
| X290 | ClockUnitPlaceChecks | 96 s in [33458989](../cluster_out/X291_ordinary/timings_33458989.txt) | Remove the unused midQ identity if midC alone gives the contradiction. Include this with the preceding test of 25. |

[X310](../../../swarm/X310/BRIEF.md) verified 27 through order six.
[All six checks passed](../cluster_out/X310_section/section_33547450.txt).
The module took [1,266 s](../cluster_out/X310_section/timings_33547450.txt).
Total build user CPU time fell from 2,154 to 1,818 s and peak process
RSS from 155,314,588 to 116,027,844 KiB. System CPU time rose from
112 to 593 s. The shorter argument removes the third quadratic.
No elapsed speedup was observed.

[All 24 checks for 25 passed](../cluster_out/X310_clock/clock_33547453.txt).
The two trial modules took [8,417 and 206 s](../cluster_out/X310_clock/timings_33547453.txt)
respectively. The original pole series recursion is simpler. User CPU
time for the build including dependencies was 8,096 s originally
and 8,184 s in the trial. The unit calculation now proves the
contradiction with one identity. Keep both proof deletions and drop the exponent-one special
case. The selected combination still needs the joint audit.

## Other findings

- X261 verified that the fourth-order normal solves are independent.
  The module took 45,354 s. Separate modules might shorten elapsed time
  on a parallel build. They would still require the same calculations.
  Keep the grouped proof while the remaining checks run.
- X245 and X257 found no further simple saving on the expensive fifth-order
  comparisons. Keep the early specialization and direct comparison.
  X257 also suggested extracting only the required coefficients in Q₄
  if that calculation ever needs rebuilding.
- The most plausible untested arithmetic changes are skipping valid zero
  products before normalization in X299, avoiding addition of empty lists
  in X271 and merging polynomial terms once in X219 and X220. Preserve
  every failure and denominator guard. Reconsider only if timing a real
  bottleneck warrants another attempt.
- X228, X243, X254 and X308 suggested grouping related Boolean checks.
  Any speedup depends on sharing during reduction. X214, X224, X246,
  X251, X264, X266, X270, X273 and X274 proposed local changes to
  substitution, elimination or multiplication. None has a measured gain
  on the current targets. Leave them alone for this pass.
- X221, X229, X241, X256, X262, X263, X275 and X296 saw no clear
  worthwhile change. Several recorded times included many dependencies.
  For example X229's line check took 506 s in the joint run, compared
  with 4,015 s for an earlier build including its dependencies.
