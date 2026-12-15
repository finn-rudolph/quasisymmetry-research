# Cost of the pressure certificate audit

**Cache the direct dependencies of each visited project declaration for the duration of one audit.** In the X230 worktree the ordinary post-build audit took 1,069 s. The instrumented prototype wrote **byte-identical output in 474 s**. The time difference is 56% in this pair on a shared workstation. The strongest evidence comes from replaying individual proof walks inside one imported Lean environment and counting exactly which walks overlap.

The [ordinary check](evidence/baseline.txt) passed. The [prototype change](evidence/cache.diff.txt) is only in this lane. Neither Lean project, the shared checker, its settings nor any proof changed. There is no mathematical GAP, assigned theorem, new open lemma or proposed statement change in X230. All measurements are internal. This is an audit of compiled declarations, separate from an independent kernel replay.

## What matched

At `0d63a510c1d79b0acb688ed9abc3f73016a9a672` the pressure tree is `09f1ff64717008befae93f132440e7fad03a683c`. The same tree was used throughout. Both runs used the same build, Lean 4.36.0, all 2,177 audit modules in the checker's order, and the same visibility of private declarations. Each run called Lean's `collectAxioms` on **all 67,574 entries** of those modules' `constNames` arrays. Keep the entries even when names repeat. There are 67,178 distinct printed names and 239 occur in more than one module.

[Comparison and all raw dependency lists](evidence/verify.txt) cover 6,435,962 bytes, including every module, declaration, ordered axiom list and proof row. The SHA-256 for both files is `44952de24b636cd82b50385451d9d6881a5ae3b15fbed16a88c3e8b65a37b66a`. The checker's sorted, normalized status text matched too. Of 88 proof rows, 48 are proved, including 25 with “witness” in the name. The 40 open rows contain 147 links to 58 distinct raw names. Each open row has `sorryAx` in its axiom list. The ordinary pass permits those dependencies in Proofs and Lib during development.

## Why the change works

The [checker](../../lean/check.py) does two different jobs. Pinned Lean's `Lean/Util/CollectAxioms.lean` already looks up precomputed axiom arrays for exported declarations and has a per-call cache on fallback. Leave that API, the per-declaration loop and the allowlist alone. The additional `qsCheckSorries` walk starts again at every name ending in `.proof` to identify the exact project declarations that directly use `sorryAx`. It traverses types and values via `ConstantInfo.getUsedConstantsAsSet` in `Lean/Util/FoldConsts.lean`.

In the [prototype](generate.py), the only shared state in the walk is a Lean `NameMap NameSet` local to that one environment. At insertion the key is the actual Lean name and the value is exactly the original function's direct set. The environment is fixed, so every hit substitutes the identical set. Each root still has its own seen set, module filter, search stack, direct `sorryAx` test and output order. Cycles are handled exactly as before. No transitive answer is cached while incomplete. No cache survives a new import, build or process.

The exported graph separately reproduced every ordered list by a Python traversal. Summing distinct visited project declarations over the roots gives **243,157** term inspections in the ordinary algorithm, versus **53,710** in their union, a 77.9% reduction. There are still 12,004,650 outgoing references processed counting repeated visits and nonproject endpoints. Costs for term inspection now scale with the union of reached terms. Costs for walking edges and maintaining the per-root seen sets still grow with the individual closures. Term sizes vary widely.

## Where the time goes

[Phase, module and root measurements](evidence/report.txt) use wall seconds, CPU seconds and Linux process `read_bytes` in MiB. The first interval starts at the Lean process start. It includes loading Lean, importing the project and elaborating the probe up to the first marker. The other-loop row includes all axiom calls, formatting, loop overhead and instrumentation outside the measured walks.

| Instrumented run to output | Wall s | CPU s | Read MiB | Major faults |
|---|---:|---:|---:|---:|
| Startup and imports | 274.04 | 126.87 | 28,937 | 209,368 |
| Open dependency walks | 191.31 | 179.76 | 3,661 | 12,099 |
| Other loop work | 7.85 | 5.93 | 537 | 2,461 |
| Write complete output | 0.09 | 0.09 | 0 | 0 |
| Lean to output | 473.29 | 312.65 | 33,135 | 223,928 |

Only **4.71 s** were timed inside the 67,574 calls of `liftCoreM (collectAxioms n)`, including 3.39 s for names printed with `_private.`. The instrumentation includes timing overhead. The first large walk, `QS.AngularRigidity.proof`, took 152.54 s, 145.37 CPU s and 2,405 MiB of reads. It visited 34,645 project declarations, 33,628 new in this order.

* Every one of the **22,741** reached names in modules whose basename starts with `TransverseInv` (X204) occurs in five closures. The roots are AngularRigidity, ForceFreeProfile, PressureRigidity, RankOneCircle and TransverseKernelRigidity. The final theorem adds just three new names when reached in this order. Its current 14 unfinished dependencies are listed in [verify.txt](evidence/verify.txt).
* Each of the **7,068** reached names in `QuarticRigidity*` (X209) occurs once, 7,065 under the theorem and three under its witness. Caching across roots saves no inspections of this family on this snapshot. The final theorem still reaches a placeholder for [DefiniteCircle](../../lean-pressure/QS/Proofs/DefiniteCircle.lean) and its actual proof closure contains no such quartic module. A later proof can change the overlap.
* For scale, these two families occupy respectively 3,003,896,488 and 1,878,519,312 bytes of `.olean.private` files. The transverse and quartic theorem walks both emit about 608,000 direct references. Their original walk times below differ by a factor of about 15. Module count, file bytes or number of outgoing names alone are poor time predictors.

### Targeted repeat walks

After the output was written the same process ran the original function and then the cached function for each selected root. Both had to return the same Lean array as during the audit. Values are measured function wall times, with CPU and reads from surrounding markers. These are additional diagnostics. No root replaced any axiom call.

| Root under QS, ending in .proof | Visited | Original s | Cached s | CPU s, original / cached | Read MiB, original / cached |
|---|---:|---:|---:|---:|---:|
| DefiniteCircle | 69 | 0.031 | 0.006 | 0.02 / 0.01 | 2 / 0 |
| PressureRigidity | 34,794 | 127.15 | 8.66 | 122.59 / 5.87 | 1,947 / 785 |
| QuarticRigidity | 15,089 | 6.71 | 1.23 | 5.92 / 1.19 | 252 / 5 |
| TransverseKernelRigidity | 23,228 | 98.83 | 4.90 | 96.56 / 3.36 | 1,254 / 580 |

**Repeated reads matter.** Even after a complete traversal, the four original walks caused another 3,455 MiB of reads. Reusing dependencies still incurred 1,370 MiB. But those original walks took 225 CPU s in 233 wall s. Repeated CPU work is substantial even in an already imported environment. The cached repeats are deliberately hits, always second. Page cache warmth, eviction and traversal order affect these figures. They are not savings to multiply by every proof in the project.

## Memory and limits of the comparison

* The highest Lean RSS in the prototype was **3,440,356 KiB** (3.28 GiB), already reached before the first loop marker. In the highest sampled RSS of 3,430,396 KiB, **3,257,716 KiB was file-backed** and 172,680 KiB anonymous. The largest sampled anonymous RSS through output was 549,632 KiB. The virtual size at the first marker was 20.22 GiB. The 5 GiB limit was on the lane cgroup, including file cache. Its sampled usage reached 4.97 GiB. The ordinary check's per-process high water was 3,570,472 KiB (3.41 GiB). This pair gives no reliable evidence of a peak memory saving or the cache's marginal heap size.
* Startup accounted for 87% of Lean's read bytes through output. During setup the lane cgroup recorded about 16 million file page refaults and 85 s of I/O pressure (`some`), then about 3 million and 8 s through output. These counters include the lane and observer. They indicate eviction and reuse. They do not attribute individual disk transfers to particular files. Linux read accounting can include readahead. The pressure counters can overlap CPU work.
* One workstation, cores 2–3, two Lean threads under the wrapper default, concurrent other lanes and the shared audit lock. Imports were prebuilt. Nothing flushed the OS cache. The ordinary check ran first. A three-module instrumentation pilot preceded the profile. The profile's 474.45 s is from launcher to output, including about 1.16 s before Lean and negligible lock wait. The whole command took 733.05 s including repeat trials and graph export. No separate uninstrumented cache run, cold-cache repeat, cluster job or comparator was used.
* The ordinary launch took 2,258.29 s. Fresh directory and file timestamps give approximately 1,033.18 s waiting and starting, 139.03 s preparing and checking sources, 11.17 s checking Mathlib, 5.24 s for the cached project build and preparation of the audit, **1,068.95 s from generated script to output**, then 0.73 s to exit. GNU time reports 861.89 user and 177.43 system seconds across that command. No exact stock-only CPU phase split is claimed.
* I changed the measurement launcher while it was live after a sampler parse error. Its shell failed after the ordinary command ended and truncated the fallback CSV. The untouched wrapper and checker exited 0 with PASS. The GNU time record, file boundaries, raw output and check log survived. I used only these for the baseline. The repaired observer recorded the entire prototype, with at most 0.223 s between samples through output. The self-recorded process markers and the observer have separate clocks aligned via Linux boot time. A second complete baseline would occupy the shared lock for another long run.

## Reproduction

Use a fresh X230 pressure worktree with the project tree above, the assigned 5 GiB sandbox and the matching prebuilt imports and project cache. The phase report uses birth times of fresh files in `.lake/check` and `scratch/X230`. From the checkout root, run each command to completion before the next.

```sh
set -e
bash swarm/X230/measure.sh stock
swarm/sw run X230 swarm/X230/baseline.py
swarm/sw run X230 swarm/X230/generate.py pilot
bash swarm/X230/measure.sh pilot
swarm/sw run X230 swarm/X230/generate.py profile
bash swarm/X230/measure.sh profile
cmp lean-pressure/.lake/check/axioms.out lean-pressure/scratch/X230/profile.out
swarm/sw run X230 swarm/X230/verify.py profile
swarm/sw run X230 swarm/X230/report.py
swarm/sw run X230 swarm/X230/generate.py cache
```

[measure.sh](measure.sh) times `SW_MEM_GB=5 SW_TIMEOUT=1800 swarm/sw lean-pressure X230 check.sh` for stock. The profile runs via `swarm/sw lean-pressure X230 lake env flock` with the same whole-project lock acquired after the slot, then Lean on the generated script. Its 3,600 s timeout includes that lock wait. The scripts inherit the checker's ordinary non-module import context to see private declarations. The last command generates just the proposed candidate and template diff in scratch. Its code was exercised with added timing and exports in the profile. [Raw run hashes](evidence/sha256.txt) identify the scratch files on this checkout. Timestamps, generated absolute paths and measurements are machine specific.

I recommend reviewing the direct-set cache for the shared checker, retaining all axiom and status tests in both projects. A future matched run with more file cache could price the remaining startup cost. Neither a change to proof certificates nor a higher memory limit was tested here.
