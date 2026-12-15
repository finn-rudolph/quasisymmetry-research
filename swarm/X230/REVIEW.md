# X230 proof referee report

**ACCEPTED for the pressure benchmark and the equivalence of the direct-dependency cache.** The plain candidate and stock checker produced identical bytes. The two observed audit reductions were 55.6% and 18.5%. I recommend a pressure-only rollout with the existing checks preserved. The measurements do not establish a memory saving.

**Separate finding for the orchestrator.** The pinned Lean axiom summaries can omit dependencies on a cycle. I reproduced this for three allowed axioms on a pressure declaration and for `sorryAx` on a planted constructor. Both versions inherit the behavior. On this snapshot I found no missing `sorryAx` flag among the declarations covered by the exported graph. The review supports an optimization, with a separate follow-up needed before relying on these summaries as a complete transitive audit.

## Ordinary check

I ran `SW_MEM_GB=5 SW_TIMEOUT=5400 swarm/sw lean-pressure X230 check.sh` on cores 2–3. [Exit 0, PASS](review/check.txt), no comparator. The 5 GiB sandbox scope applied. The wrapper waits for the slot and whole-project lock outside the stock timeout. The [1,632.31 s command](review/check.time.txt) includes that wait, source checks, build, audit and status processing.

* 174 register rows, all 136 frozen hashes matched, 2,216 project files, zero forbidden hits. Cached build succeeded (11,842 jobs) with 58 reported declarations using `sorry`.
* 67,574 axiom rows passed the original policy of `propext`, `Quot.sound`, `Classical.choice` and, in Proofs and Lib only, `sorryAx`. There are 127 rows with `sorryAx`. The full status table appears below. **`QS.PressureRigidity.proof` remains open on 14 named dependencies.**
* The diff from `0d63a510c1d79b0acb688ed9abc3f73016a9a672` is confined to X230. The pressure tree is still `09f1ff64717008befae93f132440e7fad03a683c`. No assigned or newly proved theorem, new project `sorry`, mathematical GAP or proposed frozen change. There is no new lemma to assess for strength or usability. The PASS is for a development snapshot of compiled declarations. It does not certify the final theorem by independent replay.

Lean: X230 pressure audit benchmark, commit 3f4510494df040f497ebea09265f0c65fca688aa, check passed

## Why the direct cache preserves the result

I compared the [template change](evidence/cache.diff.txt), [generator](generate.py), the actual generated scripts and [pressure checker](../../lean-pressure/check.py#L330) with the pinned Lean 4.36.0 sources. Reconstructing the diff gives the same changes. The evidence copy strips one space on a blank context line.

Fix the imported environment `E`. Every cache entry `n ↦ D` satisfies `E.find? n = some ci` and `D = ci.getUsedConstantsAsSet`. The empty cache satisfies this invariant. The sole insertion computes exactly that pair after the stock module check. Missing entries in the environment are skipped as before. A hit therefore substitutes the same direct set. Lean's `NameMap` and `NameSet` use `Name.quickCmp`, with a structural tie break. The key includes private prefixes and numeric components. No printed or normalized name is used.

For each new root the stack, visited set and output start afresh. At each pop the two runs mark and filter the same name, test the same direct `sorryAx` flag, and push the same `used.toList` in the same order. Induction gives the same ordered arrays, even for diamonds, self-loops and mutually reachable declarations. The per-root visited set bounds expansion. Caching a partially explored transitive answer could lose a dependency on the far side of a cycle. This change stores only complete one-step sets. Discard the cache when the audit of `E` ends.

Lean's `Util/FoldConsts.lean` includes types, available values (including opaque ones) and special dependencies for inductives, constructors and recursors. The distinct `collectAxioms` loop is intact for **every** module entry. In `Util/CollectAxioms.lean` it consults the exported axiom extension and can fall back to the checked environment with per-call state. The new map neither replaces nor populates that extension.

## Byte comparison and coverage

Before replacing any stock output I verified all 15 [hashes](evidence/sha256.txt) and used `cmp` on the retained stock and instrumented outputs. The fresh check also matched. [Independent parsing](review/audit.py) reproduced the [counts and hashes](review/audit.txt), checked the allowlist per module, matched the committed raw name lists and reconstructed the normalized status block. The fresh checker log from its project heading onward matches the lane's. The common output has **6,435,962 bytes**, SHA-256 `44952de24b636cd82b50385451d9d6881a5ae3b15fbed16a88c3e8b65a37b66a`. This comparison retains row order, multiplicity, empty lists and list order.

* **Imports.** I enumerated the files independently and matched the ordered imports and loop literals in all three scripts. All 2,177 module markers are present in the profile. `QS` is empty, 2,176 modules emit rows, and there is no `NOMOD`. The 39 test modules build outside this enumeration. No challenge is configured. The loop uses `moduleData.constNames`, excluding separate IR-only `extraConstNames`. It does not enumerate the whole Lean or Mathlib environment. Axiom dependencies can pass through external imports. The named walk follows only names whose **owner module** has prefix `QS` and whose declaration is found.
* **Visibility and duplicates.** The audit has no `module` header. Lean's `Elab/Import.lean` loads at private level here. Changing this, the import set or its order can change what is found. There are 67,178 distinct printed names, 239 repeated across modules. Each occurrence still gets an AX row. Lean resolves by name in the combined environment, so duplicate rows do not inspect separate bodies independently. Of 8,906 rows printed with `_private.`, 5,045 names occur in the graph. The private `exists_stationary_arc` in RankSliceForcing reaches `QS.RankSlice.drift_arc_S_const`. No private name is itself a direct open dependency here.
* **Reachability.** I replayed all 88 ordered lists and separately propagated the 58 direct flags backwards. The resulting 126 affected nodes agree with the `sorryAx` rows on the entire 53,710-node export. The remaining affected AX name, `QS.RankMixed.no_moving_arc`, is outside these walks. Among retained edges I found 474 self-edges and 423 nontrivial strongly connected components, including the ten-node `QS.ParticularAlg.Built` component. None reaches `sorryAx`. The export records 379,257 edges between cached names and totals for all direct references. It cannot independently establish the missing endpoints, body extraction or completeness of Lean's imported axiom arrays. Equality with stock establishes preservation of its behavior.

## A limit of the stock audit, reproduced

I compared every retained edge with the AX sets. Exactly one edge has a dependency reporting axioms absent at its parent. The [structure](../../lean-pressure/QS/Lib/ParticularAlgDisk.lean#L16) `QS.ParticularAlg.Disk.Ring` reports none. Its only constructor `Ring.mk` reports all three allowed axioms. Lean's collector follows inductives to their constructors and constructor types back to the inductive.

My [separate diagnostic](review/RingProbe.lean) walks the checked environment with the dependency cases in Lean's collector, a fresh visited set for each root and **no imported summaries**. This avoids relying on the private internal collector entry point. It traverses types and bodies across module boundaries. [Both Ring roots](review/cycle-test.txt) visited 12,160 names each and reached all three allowed axioms. This difference does not change the pressure allowlist verdict.

I also compiled a [tiny isolated fixture](review/probe.py) under the review directory. The [transcript](review/fixture.txt) shortens temporary paths and marks empty fields. For each of two explicit import orders, the stock and candidate bytes matched. Three roots found the same private unfinished theorem in a QS-owned module, including two through the inductive cycle. A closed control stayed clear. Two limitations matter.

1. `Fixture.Loop.bare` has an empty ordinary AX list. Its type reaches `Loop`, whose other constructor's type refers to a theorem using the private placeholder. The fresh traversal reached `sorryAx` from all three cycle members. The ordinary AX lists for `Loop` and `Loop.tagged` include it. This is consistent with Lean 4.36.0's `Util/CollectAxioms.lean` (lines 49–74 and 128–144). A recursive visit can see an empty in-progress sentinel, and the exporter shares completed entries across names without iterating the component to a fixed point. The direct-set cache does not share partial transitive results.
2. A deliberately external module supplied a theorem **named** `QS.outside` with a planted `sorry`. Its project caller `QS.D.proof` had `sorryAx` in AX but an empty PROOF list. Stock would display “proved” from that empty list. This tests the generated audit alone, outside the pressure source import policy. No such mismatch occurred on the 88 real roots.

These probes inspect dependency metadata and bodies, without kernel replay. I did not rewalk every imported body in the pressure environment. The graph only covers the union of the proof walks, and the report of no missing open flags is relative to that graph. The tree, toolchain, generated inputs and outputs match. The lane did not retain a hash manifest of all compiled imports, so their historical byte identity cannot be verified separately.

## Time and memory

**The cache reduces repeated CPU work. The size of the wall-time benefit varies, and a memory saving remains unproven.** I recomputed the [timings and counters](review/measurements.txt) from the [original timestamps](review/original-times.txt), retained process markers, samples and time files. I recorded the [fresh stock boundaries](review/stock-times.txt) and ran the [plain candidate](review/candidate.txt) once with only its output path redirected to a temporary file under the review directory. The full stock, instrumented and plain streams matched byte for byte.

| Pair | Stock audit to output | Cached audit to output | Observed reduction | Stock / cached command max RSS, KiB |
|---|---:|---:|---:|---:|
| X230, with instrumentation on candidate | 1,068.95 s | 474.45 s | 55.6% | 3,570,472 / 3,440,356 |
| Referee, plain candidate | 705.81 s | 575.45 s | 18.5% | 4,671,544 / 4,238,048 |

The intervals exclude the ordinary build and long queue. Stock runs from the generated script's mtime through output mtime, including `lake env`. X230 timed launch through output (negligible wait, 473.29 s from Lean start). Its 733.05 s command includes diagnostics afterwards. In my second run the candidate interval begins just before spawning Lean inside `lake env` after locking. The [1,278.95 s wrapper](review/candidate.time.txt) includes the slot, environment and lock. Lean itself finished in 575.96 s with 354.68 CPU s. These slightly different boundaries and the stock launcher's lost scope trace limit precision. Original stock GNU time, successful log, file boundaries and raw bytes survived. There is no original stock-only CPU breakdown.

* **Reuse.** I count 243,157 successful term inspections across root walks versus 53,710 in their union, saving 189,447 calls. This leaves 12,004,650 direct references processed with repeats. Every one of 22,741 reached TransverseInv names occurs under the same five roots. All 7,068 QuarticRigidity names occur once. The closing theorem adds three names in this order. Overlap and term sizes will change as proofs replace placeholders.
* **Attribution.** The profile spends 274.04 s before the first marker, 191.31 s between walk markers and only 4.706 s inside the timed axiom calls (3.389 s for private-prefixed names). Setup includes imports and script elaboration. The four original versus fully cached replays used 225.09 versus 10.43 CPU s and 3,455 versus 1,370 MiB of process read accounting. Each pair compared Lean arrays. Hits always ran second after the full walk. They do not measure cache construction or the likely saving at every root.
* **Variation.** I sampled the whole review scope about once per second, with gaps up to 3.41 s. Nearest samples give about 601 versus 360 CPU s, **10.0 versus 25.0 million file page refaults** and 65.5 versus 133.0 s of I/O pressure (`some`) in the two windows. The control ran first both times. Shared workload, page reuse, eviction and readahead vary. A lock serializes full audits but leaves other resource contention. Read counters cannot identify files or turn into seconds saved. The raw timings support the direction on this workload, with no controlled cold-cache or randomized replicates.
* **Memory.** GNU time gives the largest process high-water mark over each command. It does not sum processes or isolate the cache. The instrumented Lean reached 3,440,356 KiB before the first loop marker. Its largest sampled RSS was 3,430,396 KiB, including 3,257,716 KiB file-backed. The profile's 549,632 KiB sampled peak anonymous RSS and 4.97 GiB peak sampled cgroup usage measure different things. Both fresh runs sampled near the 5 GiB cap, with scope anonymous maxima of 691 and 717 MiB respectively. The scope includes the observer and other lane processes. Retaining all direct sets can cost additional heap as the project grows. Keep the cap and monitor anonymous memory and refaults.

## Safe pressure-only adoption

1. Keep the vacuum project and shared checker untouched. The pressure `check.py`, `check.sh` and `check_tests` are symlinks. In a future change, replace **only the pressure-side Python symlink** with a pressure-owned regular file based on the pinned checker, using a new file and rename so the write cannot follow the link. The existing launcher invokes `./check.py` in the package directory. Track the upstream digest and review drift. The only intended behavioral change is direct-set reuse in the generated walk.
2. Retain the pressure slot and lock, package isolation, build, frozen hashes, source and axiom policy, non-module visibility, exact enumeration, root-local traversal, status formatting, error exits and comparator path. Test the integrated pressure entry point on the planted cases, the fixture and a same-build full byte comparison. Treat missing modules, truncated output and disagreement between a proof's `sorryAx` flag and its named list as failures. Preserve both raw lists and all repeated AX entries. Never persist this cache between environments.
3. Track the cycle issue separately. For completion, verify relevant transitive closures independently of the exported arrays, e.g. by a fresh checked-body traversal or propagation over strongly connected components. Retain the final frozen-target comparison. For further performance estimates alternate run order on the same build and measure import time, walk CPU, resident and anonymous memory, and page refaults separately.

No implementation changes were made. These are recommendations for a subsequent pressure-only change.

## Rechecking the evidence

Run these commands from this checkout root with the retained X230 scratch inputs and ordinary check output. The stock script hash includes the absolute output path. A different worktree requires regenerating the scripts and validating the new paths. The full candidate command takes the shared lock and is only needed to repeat the extra audit. The timing analysis reads the saved [stock](review/stock-scope.txt) and [candidate](review/candidate-scope.txt) samples from [sample.py](review/sample.py).

```sh
sha256sum -c swarm/X230/evidence/sha256.txt
cmp lean-pressure/.lake/check/axioms.out lean-pressure/scratch/X230/profile.out
swarm/sw run X230 swarm/X230/review/audit.py
swarm/sw run X230 swarm/X230/review/measurements.py
SW_MEM_GB=5 SW_TIMEOUT=900 swarm/sw lean-pressure X230 lake env python3 ../swarm/X230/review/probe.py fixture
SW_MEM_GB=5 SW_TIMEOUT=900 swarm/sw lean-pressure X230 lake env lean ../swarm/X230/review/RingProbe.lean
SW_MEM_GB=5 SW_TIMEOUT=5400 swarm/sw lean-pressure X230 lake env flock --exclusive ../swarm/.state/pressure-check.lock python3 ../swarm/X230/review/probe.py full
```

## Statement status

All 88 rows are frozen. Of 44 main rows, 23 are proved. Of 44 witness rows, 25 are proved. The 40 open rows have 147 links to 58 distinct raw names. The [check log](review/check.txt) gives the full display and [verify.txt](evidence/verify.txt) the ordered raw names.

For row X, the columns describe `QS.X.proof` and `QS.X_witness.proof`. Explicit witness suffixes replace `_witness`. A dash means no such row. **own** means the sole open dependency is that exact proof name. Other cells list the open dependencies with leading `QS.` omitted. Each prefix below stands for all its listed suffixes.

| Prefix | Open suffixes |
|---|---|
| `QS.CoreZero.Background.` | `critical_gain`, `pressure_elimination` |
| `QS.RankTransverse.V.Path.` | `bounded_decay`, `fast_test`, `lift_test`, `linear_test`, `norm_algebraic`, `tilt_algebraic`, `zero_bounds` |
| `QS.RankSlice.` | `drift_arc_S_const`, `slice_vanishes` |
| `QS.ParticularAlg.` | `fast_branch`, `fast_early`, `fast_pair`, `signed_limits` |
| `QS.PressurePlace.Orbit.` | `double_test`, `fast_coeff`, `finite_mixture`, `half_residual`, `linear_coeff`, `linear_test`, `n_projection`, `spin_fine`, `spin_lift`, `spin_test`, `tilt_both`, `zero_one_sided`, `zero_slow` |
| `QS.Quartic.Ellipse.Half.` | `pu23_check`, `pv32_check`, `transferRemainder` |

| X | Main | Witness |
|---|---|---|
| ActiveClockField | proved | own |
| AngularDefect | proved | proved |
| AngularRigidity | `CoreZero.Background`, `DefiniteCircle.proof`, `RankMixed.formal_moving_arc`, `RankSlice`, `RankTransverse.V.Path`, `zeroJoin_high_modes` | `_witness_resonant` proved, `_witness_varying` proved |
| AxialStrength | proved | proved |
| BinormalKernelRotation | proved | proved |
| BinormalMixedRigidity | `RankMixed.formal_moving_arc` | own |
| BinormalSliceRigidity | `RankSlice` | own |
| BinormalTraceRotation | proved | proved |
| CircleRotation | `CoreZero.Background` | proved |
| ClockCurveExclusion | own | own |
| ClosedFrenetCircle | proved | proved |
| CoreActionExtension | proved | proved |
| CubicFirstExclusion | own | own |
| DefiniteBoozerDisk | proved | own |
| DefiniteCircle | own | own |
| ForceFreeProfile | `CoreZero.Background`, `DefiniteCircle.proof`, `RankMixed.formal_moving_arc`, `RankSlice`, `RankTransverse.V.Path`, `zeroJoin_high_modes` | proved |
| FormalRotation | proved | proved |
| IndependentClockDimension | own | own |
| IndependentClockExclusion | own | own |
| JointBoozerAtlas | proved | proved |
| MagneticTimeAnalytic | proved | proved |
| NonzeroPairingJoin | proved | proved |
| ParticularAlgebraicity | `ParticularAlg` | own |
| ParticularConics | `ParticularAlg`, `PressurePlace.Orbit` | own |
| ParticularPlaces | `PressurePlace.Orbit` | own |
| PeriodicMomentRigidity | proved | proved |
| PreferredHelicity | proved | — |
| PressureP6Rigidity | own | own |
| PressureRigidity | `CoreZero.Background`, `DefiniteCircle.proof`, `RankMixed.formal_moving_arc`, `RankSlice`, `RankTransverse.V.Path`, `zeroJoin_high_modes` | — |
| PressureRows | proved | own |
| PrimitiveRanks | proved | proved |
| PropagateRotation | `zeroJoin_high_modes` | proved |
| QuarticRigidity | `ParticularAlg`, `PressurePlace.Orbit`, `Quartic.Ellipse.Half` | own |
| RadialTransport | proved | own |
| RankOneCircle | `RankMixed.formal_moving_arc`, `RankSlice`, `RankTransverse.V.Path` | own |
| RankOneDisk | proved | own |
| RegularAngularAction | proved | proved |
| ResonantAzimuthal | proved | proved |
| SingularDefectBounds | proved | proved |
| TransverseKernelRigidity | `RankTransverse.V.Path` | own |
| ZeroHessianCircle | proved | proved |
| ZeroHessianMoments | proved | proved |
| ZeroHessianRotation | `CoreZero.Background` | proved, `_witness_quartic` proved |
| ZeroPairingJoin | `zeroJoin_high_modes` | proved |
