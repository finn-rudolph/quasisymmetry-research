# M273 · Cost map of the pressure proof

**Status.** This map is measured where the uniform measurement completed and recorded elsewhere.
- **Measurement:** M273/main, job 33713390, one `lean` process per module from the verified cache
  run-33707756-0. 4,289 of 4,296 modules completed. The 15 giants were not in it, and 7 modules timed out or were
  killed for memory.
- **Records:** for those 22 modules the figures come from committed Lake logs and register rows; each names its
  source.
- **Units:** *own* means elapsed minus the process's import of its dependencies. *GB* is a measured process peak,
  *GiB* a recorded one.
- The tree has gained only M274's `QS.Rigidity` files since the measured commit 5a74eef. Companion 45 below.

Files beside this map:
- [modules.tsv](modules.tsv): one row per module. Location, home companion, family, source size, recorded times
  with their file, measured elapsed, CPU, own, peak, anonymous peak, import, kernel and typeclass time, node and
  CPU type.
- [companions.tsv](companions.tsv): one row per companion. Closure, home cost (elapsed, own, kernel, typeclass),
  peak, the longest chain into its proof, direct companion imports and consumers, witness cost.
- [main_analysis.txt](main_analysis.txt): the output of `analyze_main.py`. Calibration, faithfulness, nodes,
  profile classes, slowest modules, timeouts and OOM kills.
- Scripts: `build_table.py`, `companions.py`, `whatif.py`, `analyze_main.py`, `paths.py`, `register_times.py`,
  `make_tasks.py`, and `cluster/` (`measure.py`, `measure_job.sh`, `summarize.py`, `pick_calib.py`, task lists,
  README).

## 1. Summary

1. **Four companions carry 96 % of the work.**
   - The closure of `QS.PressureRigidity` has 280,102 s (77.8 h) of own module time.
   - By home:

     | Home | Own s | Share |
     |---|---:|---:|
     | 13 TransverseKernelRigidity, with what it shares with 20 | 153,082 | 54.7 % |
     | 25 ClockCurveExclusion | 87,890 | 31.4 % |
     | 21 ParticularPlaces | 18,096 | 6.5 % |
     | 23 QuarticRigidity | 10,084 | 3.6 % |

   - 14, 27 and 28 have 1,000–1,700 s each. Every other companion has under 700 s of own time.
   - Witnesses add 33,173 s, almost all of it `CubicExampleRows` (the witness of 20 and 26).
2. **Two mechanisms make up the measured cost** (65,383 s of own time over 4,289 modules):
   - **Kernel checking, 62 %.** The certificate checks of 21, 23, 25 and 27 and the large tilt spend 95–100 % of
     their time in the kernel's `type checking`.
   - **Typeclass inference, 25 %.** 13's generated data modules spend 83–93 % of their time in `typeclass
     inference`. In `TransverseInvRawTangent` that is 2,480 of 2,714 s; `ring` takes 28 s and the kernel 15 s.
   - So 13's cost lies in elaborating the generated polynomial terms over a generic field, not in normalizing the
     identities.
3. **The 21 heavy modules of the closure without a complete measurement hold 77 % of its own time.** That is
   214,907 s, by records and lower bounds:
   - the 15 giants (152,383 s): 13's raw-row chain, pole and local data, and 21's `JCheck`;
   - 25's `FiveShape`, `MatchedLast`, `ProfileIdentity`, `FiveCompare`, `ProfileSteps`, and `AlgStarDirect`
     (62,524 s).

   Their elapsed records stand; their mechanism is inferred from measured siblings of the same family and
   generator. The 22nd is the witness `CubicExampleRows`.
4. **The critical path is 87,637 s (24.3 h).** Imports as they stand; measured where complete, records otherwise.
   - It runs `TransverseInvMid` 2,222 s → `RawTangent` 2,737 → `RawNormal` 45,354 → `RawArea` 9,012 → `RawR43`
     11,310 → `TransverseInvN` 2,549 → `SignedForms` 13,963 → 13 → 16 → 41 → 44.
   - With perfect parallelism, the closure's own time on 32 cores would take 2.4 h.
5. **20 still waits for 13's chain proofs, which it does not use.** Text evidence, §4.1.
   - A definition/proof split would cut 20's chain from 74,741 to 5,658 s and the critical path to 73,868 s
     (20.5 h).
   - This is an upper bound, and a weaker one now. X261 hit the heartbeat limit in pending instance problems of the
     chain's definitions. If the typeclass time of item 2 sits in the definitions, the definitions module carries
     most of the cost and 20 gains little.
6. **Memory peaks.**
   - Measured, completed modules: `FullFifth` 237 GB (23), `Q4Compare` 195 (25), `SpinLiftDropVerify` 180 (21),
     `BoundQ4` 131 (23), `PlaceZeroSignedQuarticCheck` 114 (21), `ClockBoundedCheck` 111 (25), `HorizonSectionCheck`
     110 (27).
   - Recorded only: `FiveCompare` 673 GiB, `MatchedLast` 540, `ProfileIdentity` 380, `FiveShape` 364,
     `AlgStarDirect` 338.
   - With eight modules at a time, main reached 403 GB on a 384 GiB allocation, and three modules were killed.
7. **Importing is a quarter of a cluster build and almost all waiting.**
   - Each module process spent a median 21.5 s importing its dependencies, of which about 1.4 s is CPU. Summed
     over the run: 91,942 s elapsed against 5,796 s CPU.
   - The cache is on network storage. Lake builds on the same storage pay this too. Staging `.lake` on node-local
     disk would remove most of it.
8. **X186's route to `QS.Rigidity` needs every costly branch.** Unchanged from the records-based map. It applies
   41's statement on the inner solid, then df0ad718 and cb833b77 on the collar. `QS.Rigidity` (45) now exists as a
   statement with a `sorry` proof: 10 modules, 110 s.
9. **Ranked lanes** (§6):
   1. 13's generated data: a generator change first, then a reflective fresh proof.
   2. 25's fifth-order inputs.
   3. 25's mixed poles and harmonic filters.
   4. 21's place checks.
   5. The witnesses of 20 and 26.

   **Build-speed targets** (§7):
   - the term shape of 13's generated definitions, tested on `RawTangent` (45 min, 8 GB);
   - kernel-friendly certificates for the 21, 23 and 25 checks;
   - node-local imports;
   - memory scheduling;
   - the definition/proof split, once the first test says where the typeclass time sits.

   **Giants** (§9): not needed for the map. The cheaper and more decisive test is the `RawTangent` experiment in a
   lane that may edit Lean.

## 2. Evidence and provenance

### 2.1 The measurement (M273/main, 33713390)

**Method.**
- `cluster/measure.py` at 5a74eef runs Lake's step `lean <src> -o -i -c` with the lakefile's options on the
  read-only cache.
- It uses `--profile -Dprofiler.threshold=2000`, 4 threads per module and 8 modules at a time, longest first by
  recorded time.
- Workers are pinned to distinct physical cores. Before each module an import-only process runs on the same
  header.
- Each record has wait4 rusage, sampled anonymous RSS, the cumulative profile, output sizes, the source sha256
  checked against the task list, the node and the CPU type.

**Outcome** (ORCH's INBOX and the log `rounds/R25/cluster_out/M273_main/main_33713390.txt`):
- 4,289 `ok`.
- 4 `timeout` at the 2 h cap: `ClockHarmonicMatchedLast`, `CubicExampleRows`, `ClockDiskInputFiveShape`,
  `ClockProfileSteps`.
- 3 `error`, the job's OOM kills: `ClockDiskInputFiveCompare`, `AlgStarDirect`, `ClockProfileIdentity`. The job
  peaked at 403 GB with seven other modules running.
- Their elapsed and peak at the kill are lower bounds. The tables take the larger of those and the record.

**Three nodes.** Preemption moved the job twice.

| Node | CPU | Modules | Restart |
|---|---|---:|---:|
| node2316 | AMD EPYC 7543 | 74 | 0 |
| node2303 | AMD EPYC 7763 | 630 | 1 |
| node2433 | Xeon Platinum 8580 | 3,592 | 2 |

- Longest-first order put the recorded-heavy modules on the two AMD nodes. Examples: `FullFifth`, `BoundQ4`,
  `HalfY5`, `Mid`, `SliceFour`, `ForceElimination` and `LargeTiltSeries` on node2303; `PlaceMixtureHalfCheck` and
  `HorizonSectionCheck` on node2316. `modules.tsv` gives each module's node.
- One module ran on two node types: `TransverseEndSlowCubic` took 401 s of CPU on the EPYC 7763 in main (8 at once)
  and 201 s on the Xeon in calibration (2 at once).
- So the AMD-node times may be up to twice the Xeon's. Node and load cannot be separated with one pair.

**Calibration.** 16 modules of 10–400 s ran again on the Xeon, two at a time, with and without `--profile`.
- Profiling costs a median 4 % (0.87–1.32).
- Main's elapsed was a median 2.9 times the calibration's, but its CPU was 1.04 times. The difference is waiting on
  storage during import, not contention for cores.
- For the heavy modules CPU equals elapsed (median CPU/elapsed 0.99), so their own times are CPU-bound and
  comparable.

**Two baselines for own time.**
- The tables subtract the process's own `import` profile entry: 69,448 s over the 4,289 completed modules.
- The mechanism shares in `analyze_main.py` subtract the separate import-only run: 65,383 s.
- They differ by 6 %, all of it in small modules.

**Faithfulness.**
- *Times.* 46 measured modules have a record of at least 60 s. 36 fall within 0.67 × their fastest and 1.5 × their
  slowest record. Examples: `PlaceMixtureHalfCheck` 984 s against 916; `LineCheck` 545 against 506;
  `ClockDiskInputShape` 370 against 339; `FullFifth` 2,994 against 2,602.
  - Nine are faster than any record. Their records time older versions or contended builds:
    `QuarticRigidityHalfLast` now takes 11 s against a 4,837 s record. X254's commit 96d32c2 moved its
    calculations into `Data` modules. Several `ClockUnitPlace*` take 14–47 s against 102–105 s.
  - One is slower: `ClockDiskInputCompare`, 347 against 222 s, on the EPYC 7543.
- *Bytes.* No olean is byte-identical to the cache's, including the calibration's unprofiled runs. The likely cause
  is the main module name: Lake passes it and the plain `lean` call does not, and it enters private and auxiliary
  names. This is not verified, since there is no Lean on the workstation. The time evidence above says the work is
  the same.

**A parser bug in `measure.py`.**
- Lean prints times of 1,000 s or more in e-notation (`type checking 2.97e+03s`). The driver's `PROF_RE` takes
  `[\d.]+`, so it drops every such category from `profile`.
- The values survive in each record's output tail (600 characters of an ok run). `build_table.py` and
  `analyze_main.py` recover them (`full_profile`, `prof`). The categories near the end of the alphabetical list
  (`type checking`, `typeclass inference`) are always recovered.
- The fix for a future run is one character class: `[\d.e+-]+`.
- `blocked (unaccounted)` is waiting time that overlaps the other categories. It is excluded from every share.

### 2.2 Records

- `build_table.py` reads Lake's `Built … (Ns)` lines from committed logs and the JOBS registers, keeping the largest
  and smallest value per module and the file of the largest.
- `REGP` holds 14 register rows with CPU and process peaks.
- They stand for the 15 giants (13's raw rows, pole and local data; `JCheck`; `DivergentCheck`;
  `ZeroPlaceSlowChecks`) and for the 7 failed modules.
- These are elapsed times of the timed version, under that job's load. The 13 chain's peak is the chain build's
  batch peak, 87.7 GiB.

### 2.3 Attribution

- *Home*: the lowest companions whose proof imports the module.
- *Family*: ordered regexes on module names, matched to [CALCULATIONS.md](../../lean-pressure/CALCULATIONS.md).
  `TransverseInvMid` and `Degree*` now count with 13's corrected rows, which they feed.
- *Use*: import closure. Constant-level use would need a Lean checker, which this lane may not write. Text
  evidence covers the one case that decides a cut (§4.1).

## 3. Where the time and memory sit

**By home** (own time; 44's closure, 280,102 s):

| Home | Own s | Share | Modules |
|---|---:|---:|---:|
| 25 | 87,890 | 31.4 % | 657 |
| 13 and 20 shared | 81,623 | 29.1 % | 428 |
| 13 alone | 71,459 | 25.5 % | 308 |
| 21 | 18,096 | 6.5 % | 292 |
| 23 | 10,084 | 3.6 % | 92 |
| 14 | 1,660 | 0.6 % | 79 |
| 27 | 1,130 | 0.4 % | 69 |
| 28 | 1,095 | 0.4 % | 281 |
| 20 alone | 838 | 0.3 % | 180 |
| all other home sets | about 6,200 | 2.2 % | about 1,600 |
| witnesses (outside 44's closure) | 33,173 | — | 244 |

Elapsed including import is 358,895 s for the closure.

**The heaviest modules.**
- *Mechanism* is the dominant profile category of the measured run: K kernel, T typeclass inference, I
  interpretation.
- *Node*: X is the Xeon 8580, A2 the EPYC 7763, A1 the EPYC 7543.

| Module | Home · family | Own s | CPU s | Peak | Mech. | Node · source |
|---|---|---:|---:|---:|---|---|
| `Data.TransverseInvRawNormal` | 13+20 · corrected rows | 45,354 rec | — | batch 87.7 GiB | (T, by its siblings) | X261 33398643 |
| `Proofs.CubicExampleRows` | witness of 20, 26 | 29,085 rec (timeout at 7,204) | 28,943 | 47 GB | — | X299 33436240; X |
| `Lib.ClockDiskInputFiveShape` | 25 · fifth-order | 21,591 rec (timeout at 7,204) | 21,436 | 364 GiB | (CPU/elapsed 0.68 at the timeout) | X257 33394723; X |
| `Data.TransverseInvSignedForms` | 13 · local tests | 13,963 rec | — | — | (T) | JOBS |
| `Data.TransverseInvPole` | 13 · pole tests | 13,182 rec | — | — | (T) | JOBS |
| `Data.ClockHarmonicMatchedLast` | 25 · harmonic | 12,373 rec (timeout at 7,211) | 12,179 | 540 GiB (276 GB at the timeout) | — | X245 33459018; X |
| `Data.TransverseInvRawR43` | 13+20 · corrected rows | 11,310 rec | — | (batch above) | (T) | 33398643 |
| `Proofs.PlaceMixtureJCheck` | 21 · places | 11,146 rec | 11,076 | 153 GiB | (K) | X308 33424971 |
| `Proofs.ClockProfileIdentity` | 25 · mixed poles | 10,621 rec (OOM at 1,965) | 8,821 | 380 GiB | — | X273 33440778; X |
| `Data.TransverseInvScaledRows` | 13 · pole tests | 10,058 rec | — | — | (T) | JOBS |
| `Data.TransverseInvRawArea` | 13+20 · corrected rows | 9,012 rec | — | (batch above) | (T) | 33398643 |
| `Data.TransverseInvIsotropic` | 13 · pole tests | 8,497 rec | — | — | (T) | JOBS |
| `Lib.ClockOrdinaryPoleDivergentCheck` | 25 · ordinary poles | 8,417 rec | 8,334 | 130 GiB | (K) | X310 33547453 |
| `Lib.ClockDiskInputFiveCompare` | 25 · fifth-order | 7,808 rec (OOM at 1,245) | 7,711 | 673 GiB | — | 33394723; X |
| `Proofs.ClockProfileSteps` | 25 · mixed poles | ≥ 7,181 (timeout) | ≥ 5,668 | ≥ 127 GB | — | X; **no record** |
| `Lib.ClockBoundedCheck` | 25 · fifth-order | 4,989 | 3,644 (sys 2,407) | 111 GB | K 4,990 | X; no record |
| `Data.QuarticRigidityFullFifth` | 23 | 2,986 | 2,899 | 237 GB | K 2,970 | A2 |
| `Proofs.AlgStarDirect` | 13+20 · AlgStar | 2,927 rec (OOM at 1,868) | 2,915 | 338 GiB | — | X271 33419023; X |
| `Data.TransverseInvRawTangent` | 13+20 · corrected rows | 2,714 | 2,803 | 7.7 GB | T 2,480 | X; no record |
| `Proofs.PlaceSpinLiftDropVerify` | 21 · places | 2,387 | 2,091 | 180 GB | K 2,390 | X; no record |
| `Data.TransverseInvMid` | 13+20 · corrected rows | 2,217 | 2,306 | 6.2 GB | T 2,020 | A2; no record |
| `Data.ClockSylvesterTests` | 25 · mixed poles | 2,162 | 2,153 | 38 GB | K 2,160 | X; no record |
| `Lib.ClockDiskInputQ4Compare` | 25 · fifth-order | 1,873 | 1,867 | 195 GB | K 1,870 | X; no record |
| `Data.TransverseInvCorrections` | 13+20 · corrected rows | 1,778 | 1,797 | 10 GB | T 1,620 | X; no record |
| `Data.QuarticRigidityBoundQ4` | 23 | 1,657 | 1,628 | 131 GB | K 1,650 | A2; no record |
| `Lib.ClockDivergentCheck` | 25 · other | 1,545 | 1,539 | 39 GB | K 1,540 | X; no record |
| `Proofs.QuarticExampleRows` | witness (23's examples) | 1,519 | 1,382 | 15 GB | K 1,520 | X |
| `Data.TransverseInvScaledJets` | 13 · pole tests | 1,443 | 1,453 | 7.6 GB | T 1,290 | X |
| `Data.TransverseEndSliceFour` | 13 · local tests | 1,404 | 1,745 | 12 GB | T 1,250 | A2 |
| `Data.TransverseEndForceElimination` | 13 · local tests | 1,330 | 1,994 | 5.7 GB | T 1,710 (parallel) | A2 |
| `Data.RankMixedQuartic` | 14 | 1,276 | 3,022 | 15 GB | I 2,330, T 454 (parallel) | A2 |

"(T)" and "(K)" mark a mechanism inferred from measured modules of the same family and generator, not measured.

Below 1,300 s, measured: `ClockQuadraticExampleChecks` 1,143 s (witness, K); `HalfY5` 990 s at 92 GB (23, K);
`PlaceMixtureHalfCheck` 958 s at 64 GB (21, K); `EndSlowRules` 948 s (13, T); `HorizonSectionCheck` 945 s at
110 GB (27, K); `HalfSplitWind` 934 s (23, K); `ClockLinearExampleChecks` 917 s (witness, K); `LargeTiltSeries`
916 s at 93 GB (13+20, K).

**Source size is not cost.**
- `ClockDiskInputShape` is a 49 MB source and takes 370 s. `RawTangent` is 282 kB and takes 2,714 s.
- What costs is the mechanism: instance search while elaborating generated arithmetic, or kernel reduction of a
  decision procedure over large certificates.

## 4. The 45 companions

Columns:
- *Proves*: a one-line summary from the [register](../../rounds/R24/formalization/companions.md).
- *Imports → consumers*: direct companion edges of the proof modules' imports.
- *Home own*: own time of the modules whose home includes the companion, measured where complete, else records;
  then the largest peak.
- *Chain*: the longest serial chain into its proof (elapsed, imports as they stand).
- *X186*: whether the route to `QS.Rigidity` needs it. All of 1–40 sit inside 41, which X186 applies on the inner
  solid.

| # | Companion | Proves | Imports → consumers | Home own · peak | Chain | X186 |
|---|---|---|---|---:|---:|---|
| 1 | JointBoozerAtlas | normalized periodic charts on a regular band | — → 2, 42 | 30 s | 168 s | via 41 |
| 2 | RegularAngularAction | free 2π action, generator K, A, a, Ψ | 1 → 41 | 14 s | 204 s | via 41 |
| 3 | AngularDefect | defect identities for h, mean-zero r_h | — → 6, 7, 17, 32, 34, 36 | 21 s | 176 s | via 41 |
| 4 | AxialStrength | dp = 0, F constant on the axis | — → 5 | 37 s | 160 s | via 41 |
| 5 | CoreActionExtension | action extends through the core | 4 → 41 | 56 s | 257 s | via 41 |
| 6 | PrimitiveRanks | constant Hessian rank and signature | 3 → 9, 37–39 | 55 s | 269 s | via 41 |
| 7 | SingularDefectBounds | h, r_h flat in \|dΨ\| at rank ≤ 1 | 3 → 12, 39 | 41 s | 301 s | via 41 |
| 8 | ClosedFrenetCircle | constant κ, τ closed curve is a circle | — → 11, 16, 30, 32, 36 | 11 s | 103 s | via 41 |
| 9 | ZeroHessianMoments | rank-zero periodic moment data | 6 → 11 | 99 s | 581 s | via 41 |
| 10 | PeriodicMomentRigidity | moment equations force x = y = 0 | — → 11 | 146 s | 313 s | via 41 |
| 11 | ZeroHessianCircle | rank zero: circle | 8, 9, 10 → 41 | 4 s | 595 s | via 41 |
| 12 | RankOneDisk | rank-one disk rows, V and L gauges | 7 → 16 | 178 s | 645 s | via 41 |
| **13** | **TransverseKernelRigidity** | V rows: k, τ constant | — → 16 | **155,970 s · 338 GiB** | **87,577 s** | via 41 |
| 14 | BinormalMixedRigidity | L with e ≠ 0: k, τ constant | — → 16 | 2,212 s · 15 GB | 1,804 s | via 41 |
| 15 | BinormalSliceRigidity | L with e = 0: no travelling wave | — → 16 | 623 s | 534 s | via 41 |
| 16 | RankOneCircle | rank one: circle | 8, 12–15 → 41 | 11 s | 87,600 s | via 41 |
| 17 | DefiniteBoozerDisk | Cartesian disk on the definite branch | 3 → 30 | 126 s | 485 s | via 41 |
| 18 | RadialTransport | radial force, centered β, rational w | — → 19 | 37 s | 258 s | via 41 |
| 19 | PressureRows | the ten pressure rows and Riccati | 18 → 22, 24 | 98 s | 463 s | via 41 |
| **20** | **ParticularAlgebraicity** | particular P4, C43 ⇒ algebraic state | — → 22, 26 | **86,007 s** (shared with 13) · 338 GiB | **74,741 s** (5,658 after the split) | via 41 |
| **21** | **ParticularPlaces** | poles and zeros of algebraic P5 data | — → 22 | **20,264 s · 180 GB** | 16,742 s | via 41 |
| 22 | ParticularConics | moving P5 arcs are the two conics | 19, 20, 21 → 23 | 30 s | 74,766 s (16,767) | via 41 |
| **23** | **QuarticRigidity** | P6: constant k, τ, σ | 22 → 29 | **10,085 s · 237 GB** | 74,782 s (16,783) | via 41 |
| 24 | ActiveClockField | clock algebraic over k's field | 19 → 25 | 560 s | 1,112 s | via 41 |
| **25** | **ClockCurveExclusion** | active pair with k algebraic over u impossible | 24 → 26 | **89,965 s · 673 GiB** | 30,456 s | via 41 |
| 26 | CubicFirstExclusion | P6 without degrees 1–2 excludes a cubic | 20, 25 → 29 | 7 s | 74,765 s (30,480) | via 41 |
| 27 | IndependentClockDimension | transcendence degree ≤ 3 | — → 28 | 2,571 s · 110 GB | 3,415 s | via 41 |
| 28 | IndependentClockExclusion | four rows exclude both early pairs | 27 → 29 | 1,750 s · 20 GB | 3,865 s | via 41 |
| 29 | PressureP6Rigidity | P6 rigidity by first degree | 23, 26, 28 → 30 | 3 s | 74,807 s (30,505) | via 41 |
| 30 | DefiniteCircle | definite branch: circle | 8, 17, 29 → 41 | 2 s | 74,831 s (30,529) | via 41 |
| 31 | MagneticTimeAnalytic | trajectories analytic in time | — → 33, 34 | 47 s | 117 s | via 41 |
| 32 | ResonantAzimuthal | zero phase-speed band is azimuthal | 3, 8 → 33 | 49 s | 347 s | via 41 |
| 33 | NonzeroPairingJoin | K = R through a collar, A ≠ 0 | 31, 32 → 35, 39 | 45 s | 356 s | via 41 |
| 34 | ZeroPairingJoin | K = R through a collar, A = 0 | 3, 31 → 35 | 242 s | 1,270 s | via 41 |
| 35 | PropagateRotation | K = R on a whole regular interval | 33, 34 → 41 | 2 s | 1,294 s | via 41; X186's collar step goes further |
| 36 | FormalRotation | K − R flat along a circular core | 3, 8 → 40 | 44 s | 421 s | via 41 |
| 37 | BinormalTraceRotation | rotation on a tube, Hess(L, L) ≠ 0 | 6 → 40 | 85 s | 613 s | via 41 |
| 38 | BinormalKernelRotation | rotation for rank one with kernel L | 6 → 40 | 126 s | 1,037 s | via 41 |
| 39 | ZeroHessianRotation | rotation at zero Hessian | 6, 7, 33 → 40 | 661 s | 2,949 s | via 41 |
| 40 | CircleRotation | rotation on a saturated tube | 36–39 → 41 | 4 s | 2,960 s | via 41 |
| 41 | AngularRigidity | circle and one rotation (public) | 2, 5, 11, 16, 30, 35, 40 → 43 | 2 s | 87,611 s | yes: X186 applies it on the inner solid |
| 42 | PreferredHelicity | helicity in the preferred marking | 1 → 44 | 8 s | 199 s | not on X186's route |
| 43 | ForceFreeProfile | λ is a profile under J = λB | 41 → 44 | 4 s | 87,619 s | its conclusion is in QS.Rigidity |
| 44 | PressureRigidity | frozen conjunction | 42, 43 → — | 1 s | 87,637 s | no; stays frozen with its witness |
| 45 | Rigidity (M274) | QS.Rigidity, statement and `sorry` proof | — | 3 s | 68 s | the target |

Notes:
- Home own counts a shared module for each of its homes, so 13 and 20 overlap by 81,623 s.
- Chains in parentheses are after the definition/proof split of §7.

**Beyond 41, X186's route adds two accepted facts.**
- df0ad718: no shrinking isodynamic sequence at the axis.
- cb833b77: the rotation continues across accumulating isodynamic tori on a regular collar.

Both are new collar arguments with no algebraic tables. The collar companions 31–35 cost under 250 s each, so the
cost of a proof of `QS.Rigidity` is that of 41 plus a cheap collar argument.

**Imports versus the register's Uses lists.**
- 20 has "Uses —" and imports no other companion proof. Yet 1,044 of its 1,224 closure modules have a shared home,
  mostly with 13, including the whole raw-row chain (§4.1).
- 22 and 24 import 19's proof, and so 18's.
- 37–39 import 6 but not 36's proof, although the register lists 36 under their Uses. 39 imports 33.
- 42 does not import 41's proof.
- Only 20's deviation is costly.

**Witnesses** (`companions.tsv`):
- The witnesses of 20 and 26 each add 30,900–32,500 s beyond their companion's closure, almost all of it
  `CubicExampleRows`.
- The others add 30–3,500 s of elapsed, mostly import.
- Only the witness of 44 is frozen.

### 4.1 Text evidence that 20 needs only the definitions of 13's chain

Commands: `paths.py`, `whatif.py`.
- **Chain.** `TransverseInvRaw{Tangent,Normal,Area,R43}` and `TransverseInvN` define `Jet.v*`, `Jet.co*`,
  `Jet.N`, and prove the 14 theorems `Flow.val_W40 … val_R43` and `identity_N`. `TransverseInvCorrect` defines
  `structure Correct` and proves `Flow.correct`.
- **No module outside the chain names a chain theorem.**
- **Callers of `.correct`:** `TransverseAlgComponents`, `TransverseAlgEmbedding`, `TransverseInvConstant`,
  `TransverseInvPath`. All are 13-only.
- **20 reaches the chain** through `AlgSecondarySection` → … → `TransverseCenterMap` → `TransverseInvPathBase` →
  `TransverseInvCorrect` → `TransverseInvN`.
- **20's use:** `Correct` as a hypothesis type and `Jet.N`, `Q`, `C`, `M`.
- **Def-only consumers:** `SignedForms`, `Weights`, `ForceN`, `SlowQuartic` and `ScaledRows` name no chain theorem
  either.
- **Blind spots:** implicit use through `simp` sets or instances. The constant-level check in §8 settles it.

## 5. Calculation families

*Own* is measured plus records. *Mechanism* gives the shares in the family's measured modules (own ≥ 60 s): K
kernel, T typeclass, I interpretation, O other profiled categories.

| Family | Companions | Modules | Own s | Measured part · mechanism | Largest peak | Heaviest module |
|---|---|---:|---:|---|---|---|
| 13 corrected rows (incl. `Mid`, `Degree*`) | 13, 20 | 12 | 75,554 | 7,244 s · T 0.92 | batch 87.7 GiB (rec) | RawNormal 45,354 (rec) |
| 25 fifth-order inputs | 25 (21 shares C42) | 68 | 37,856 | 8,118 s · K 0.96 | 673 GiB (rec); 195 GB measured | FiveShape ≥ 21,591 (rec) |
| 13 pole tests at constant K | 13 | 8 | 36,722 | 2,221 s · T 0.93 | — | Pole 13,182 (rec) |
| 13 local tests and ends | 13 | 134 | 33,132 | 5,081 s · T 0.90 | 12 GB | SignedForms 13,963 (rec) |
| examples for witnesses | witnesses | 19 | 29,159 | — | 47 GB | CubicExampleRows ≥ 29,085 (rec) |
| 25 mixed poles | 25 | 70 | 20,331 | 2,277 s · K 1.00 | 380 GiB (rec); 127 GB measured | ProfileIdentity 10,621 (rec); ProfileSteps ≥ 7,181 |
| 21 places (Bézout mixtures) | 21 | 452 | 19,229 | 5,079 s · K 1.00 | 180 GB | JCheck 11,146 (rec); SpinLiftDropVerify 2,387 |
| 25 harmonic filters | 25 | 24 | 13,984 | 1,501 s · K 0.95 | 540 GiB (rec); 276 GB at the timeout | MatchedLast 12,373 (rec) |
| 23 quartic transport | 23 (and its examples) | 104 | 11,623 | 11,173 s · K 0.99 | 237 GB | FullFifth 2,986 |
| 25 ordinary curvature poles | 25 | 80 | 8,898 | 224 s · K 0.97 | 130 GiB (rec) | DivergentCheck 8,417 (rec) |
| 25 other clock arguments | 25 | 911 | 6,879 | 4,025 s · K 1.00 | 39 GB | ClockDivergentCheck 1,545 |
| 25 zero and unit places | 25 | 91 | 4,470 | 1,200 s · K 1.00 | 50 GB | ZeroPlaceSlowChecks 2,920 (rec) |
| 13+20 signed pressure equation | 13, 20 | 139 | 3,900 | 345 s · K 0.87 | 338 GiB (rec) | AlgStarDirect 2,927 (rec) |
| 14 binormal mixed cubic | 14 | 140 | 2,052 | 1,470 s · I 0.50, T 0.44 | 15 GB | RankMixedQuartic 1,276 |
| 13+20 large tilt at the origin | 13, 20 | 80 | 1,251 | 1,036 s · K 1.00 | 93 GB | LargeTiltSeries 916 |
| 13 polar, center and projective rows | 13 | 168 | 1,168 | 395 s · mixed | 6 GB | TransverseCenterRightDirect 98 |
| 27 independent clock dimension | 27 | 24 | 1,031 | 942 s · K 1.00 | 110 GB | HorizonSectionCheck 945 |
| 13 moving K | 13 | 122 | 992 | 490 s · O 0.75 | — | — |
| 20 particular algebraicity | 20 | 266 | 916 | 71 s · K | — | — |
| quartic input shared by the pole tests (C43) | shared | 64 | 706 | — | — | — |

**Generators** in `gen/` are untimed. 13's generator (`gen/transverse.py`) decides the term shape that costs 92 %
of its family's time.

## 6. Costly branches and the fresh-proof lanes they merit

These are ranked by the time and memory a replacement would remove, weighted by how clear the interface is. Every
branch below is needed by X186's route.

### 6.1 Rank 1 · 13's generated data: corrected rows, pole tests, local tests

**Interface.**
- `Flow.correct`: R20, R32, R30, R43 become `Q, C, M, N` for `K = k²`, `Kr = 1`, `G ≠ 0`.
- `AtPole.equations` and `Correct.constant`.
- The definitions `Jet.N`, `Q`, `C`, `M` and `structure Correct` read by 20 and the local tests.
- 13's statement is unchanged.

**Cost.**
- Own time: rows 75,554 s, pole tests 36,722 s, local tests 33,132 s. Together 145,408 s, 52 % of 44's closure.
- The rows alone hold 84 % of the critical path (73,184 of 87,637 s).
- Measured mechanism: typeclass inference.

  | Module | Typeclass s | Own s |
  |---|---:|---:|
  | `RawTangent` | 2,480 | 2,714 |
  | `Mid` | 2,020 | 2,217 |
  | `Corrections` | 1,620 | 1,778 |
  | `ScaledJets` | 1,290 | 1,443 |
  | `SliceFour` | 1,250 | 1,404 |
  | `ForceElimination` | 1,710 (CPU 1,994 over 1,330 s elapsed) | 1,330 |

- `ring` and the kernel together take 2–5 %.
- **The generated definitions** are polynomials of thousands of monomials over a generic `[Field F] [CharZero F]
  [Algebra ℝ F]`: rational literals, `^ n`, and `algebraMap ℝ F (z.c.P)` casts. Example: `Jet.vW40` in
  `RawTangent`.
- X261 found that `Jet.vN31`, `coN31` and `coN22` exhausted 30M heartbeats during pending instance problems in
  their own elaboration.

**Attempts.**
- X261 pinned 350M heartbeat budgets and kept the grouping.
- X250 §1 accepted the ten-jet weighted section for the moving-K family, not for the rows.
- No attempt has changed the term shape.

**Cuts.**
- **Build, first.** Change what `gen/transverse.py` emits, so that elaborating a definition needs no instance
  search per node. Options, cheapest first:
  - type ascriptions on every literal and power;
  - local abbreviations for the casts `algebraMap ℝ F (z.c.·)` and for the powers of `z.X`;
  - explicit instance arguments;
  - polynomials as data (coefficient and exponent lists) with one evaluation function.

  `RawTangent` (45 min, 8 GB) is the test: elaborate `Jet.vW40` both ways. The same change applies to every family
  of 13 (T 0.83–0.93) and probably to the four unmeasured chain modules.
- **Fresh proof, second.** Polynomials as data also make the identities checkable by a verified normal form in one
  `decide +kernel`, as X309 did for `AlgIsotropicCheck` (7,976 s → 38 s).

### 6.2 Rank 2 · 25's fifth-order inputs and bounded comparisons

**Interface.** C52 and C54 of the unrestricted disk row (`FiveShape`, `FiveCompare`), and `five_identity` with the
bounded tests (`ClockBounded*`).

**Cost.**
- Own 37,856 s.
- `FiveShape` takes at least 21,591 s by record. It timed out at 7,204 s on the Xeon with CPU 4,921, so 32 % of its
  elapsed was not CPU: memory traffic.
- `FiveCompare` 7,808 s by record at 673 GiB. Killed in main at 147 GB.
- Unrecorded: `ClockBoundedCheck` 4,989 s at 111 GB, kernel, with 2,407 s of system time. `Q4Compare` 1,873 s at
  195 GB, kernel.

**Attempts.**
- X257/fiveClean timed out at 5 h near 800 GiB; fiveSteps passed.
- X270 and X273 proved downstream users.
- X310 found no elapsed gain.

**Cuts.**
- *Conceptual.* Which users need the full C52 and C54? This is the X250 §5 question asked of 25.
- *Build.* Kernel-friendly encodings, after X309. The high system time of `ClockBoundedCheck` and `MatchedLast`
  points to allocation and paging, not search.

### 6.3 Rank 3 · 25's mixed poles and harmonic filters

**Interface.** `ClockProfileIdentity`, `ClockProfileSteps` and the Sylvester tests for both mixed exclusions;
`ClockCurveExclusionFilters` for the two filters.

**Cost.**
- Mixed poles, own 20,331 s:
  - `ProfileIdentity` 10,621 s by record at 380 GiB; killed in main at 169 GB.
  - `ProfileSteps` at least 7,181 s at 127 GB, timed out, never recorded.
  - `SylvesterTests` 2,162 s, kernel.
- Harmonic filters, own 13,984 s: `MatchedLast` 12,373 s at 540 GiB; 276 GB at the timeout.

**Attempts.** X273 and X245 proved them as they stand. No attempt to shrink either is recorded.

**Cut.** The same certificate work as 6.2.

### 6.4 Rank 4 · 21's place checks

**Interface.** The spin, half-speed and linear-partner comparisons (`PlaceMixtureJEnd`, `PEnd`, `KEnd`) and the
spin lift.

**Cost.**
- Own 19,229 s, 100 % kernel where measured.
- `JCheck` 11,146 s at 153 GiB by record. `SpinLiftDropVerify` 2,387 s at 180 GB, unrecorded.
  `PlaceZeroSignedQuarticCheck` peaks at 114 GB.
- After the split this chain leads into 22 and 23: 16,742 s.

**Attempts.** X229 (OOM, heartbeats); X308 regrouped the substitution.

**Cut.** Modular or evaluation checks of the Bézout determinants, sound for the nonvanishing needed.

### 6.5 Rank 5 · The witnesses of 20 and 26

`CubicExampleRows` takes at least 29,085 s by record and timed out at 7,204 s. It goes with 20 or 26 if they are
replaced. If kept, rank 1's data-plus-evaluation form applies. Only 44's witness is frozen.

### 6.6 Smaller costly branches, no lane needed now

- **23, own 10,085 s, peak 237 GB.**
  - `FullFifth` 2,986 s (kernel), `BoundQ4` 1,657 s at 131 GB, `HalfY5` 990 s at 92 GB, and four `HalfSplit*`
    modules at 400–930 s each, all kernel.
  - The 4,837 s record of `HalfLast` is history: the module now takes 11 s, after X254 moved its calculations into
    `Data` (96d32c2).
  - X250 §5's projection could remove `FullFifth`'s 1.7 MB data file.
- **AlgStarDirect: 2,927 s at 338 GiB by record**, killed in main. X309's technique fits directly.
- **27: `HorizonSectionCheck` 945 s at 110 GB**, kernel. X310 found no gain. Leave it.
- **14: `RankMixedQuartic` 1,276 s**, half interpretation and half typeclass. CPU 3,022 s over 1,276 s elapsed: it
  is already parallel.

## 7. Targets for the build-speed lane

1. **Term shape of 13's generated definitions** (typeclass inference, 92 % of the measured rows).
   - Elaborate `RawTangent`'s `Jet.vW40` as generated and with ascriptions, abbreviations or explicit instances.
   - Also time `RawTangent` with its theorems removed (definitions only) against the whole module. That answers
     items 1 and 2 at once, for 45 minutes and 8 GB on any node.
   - If definitions carry the cost, the generator change is where the time goes. 13's families hold 145,408 s.
2. **Definition/proof split of 13's chain.**
   - What-if, definitions taken as free: critical path 87,637 → 73,868 s; 20's chain 74,741 → 5,658 s. The chain
     proofs leave 20, 22, 23, 26, 29 and 30.
   - Do it after item 1 shows where the typeclass time sits.
3. **One theorem per module inside the chain.** The four N solves of `RawNormal` are independent, and L13 and L04
   can run beside N31 → L22.
4. **Kernel certificates** (62 % of measured own time).
   - The 21, 23 and 25 checks run one `decide`-style reduction each: `ClockBoundedCheck` 4,990 s, `FullFifth`
     2,970, `SpinLiftDropVerify` 2,390, `SylvesterTests` 2,160, `Q4Compare` 1,870, `BoundQ4` 1,650,
     `ClockDivergentCheck` 1,540, `HorizonSectionCheck` 944.
   - X309's shared reads cut one such check 200-fold. `native_decide` is excluded.
5. **Imports.**
   - 91,942 s of summed elapsed went to imports that used 5,796 s of CPU, from network storage.
   - Stage `.lake` on node-local disk before a cluster build. That saves about 20 s per module process. Import is
     60 % of the summed elapsed of the 4,289 measured modules and about a quarter of a full build's, giants
     included. On the critical path it is about 10 minutes (34 modules).
6. **Memory scheduling.**
   - Modules over 100 GB:
     - measured: 237, 195, 180, 131, 114, 111 and 110 GB;
     - recorded: 673, 540, 380, 364, 338, 239, 153 and 130 GiB.
   - Main hit 403 GB with eight at once and lost three modules.
   - A build must run the recorded giants alone, on a node of at least 700 GB, or serialize them. Lake schedules by
     imports, not memory.
7. **Serial chains.** `TransverseInvMid` → `RawTangent` → `RawNormal` → `RawArea` → `RawR43` → `N` (73,184 s).
   `FiveShape` → `FiveCompare` (at least 29,399 s). `PlaceZeroSignedQuarticCheck` → `SpinLiftDropVerify` → `JCheck`
   (16,742 s).
8. **Imports that pull heavy modules into branches that do not use them.** 20 → 13's chain proofs (item 2),
   inherited by 26, 29 and 30. No other large case.

## 8. Gaps and the measurement that closes each

| Gap | Effect on the map | Closes it |
|---|---|---|
| 22 heavy modules lack a complete measurement (the 15 giants; 4 timeouts; 3 OOM kills) | 77 % of the closure's own time rests on records of older versions and loads; mechanism inferred | giants, or a dedicated large-memory run of the 7 failed modules one at a time (they need 130–700 GB each) |
| Where 13's typeclass time sits (definitions or proofs) | the split's gain (item 7.2) is an upper bound | `RawTangent` definitions-only versus whole (§7.1), in a lane that may edit Lean |
| Node factor | AMD-node times (704 modules) may be up to 2× the Xeon's | rerun the 30 heaviest measured modules on one node type, one at a time |
| Olean bytes differ from the cache's | faithfulness rests on times, not bytes | rerun 3 modules with Lake's `--setup` file, or with the module name passed |
| Profile values ≥ 1,000 s dropped by `measure.py` | recovered from output tails; categories early in the alphabet may be lost when large | fix `PROF_RE` to `[\d.e+-]+` before any further run |
| Constant-level use | 20's use of the chain rests on text | a `getUsedConstantsAsSet` traversal from `QS.ParticularAlgebraicity.proof`, in a lane that may write Lean |
| Kernel replay of the merged tree | kernel time is known only per measured module | comparator replay |
| Generator times | regeneration cost unknown | time `gen/` commands when next regenerated |

## 9. The giants decision

The user holds `giants` until this map is in.

| Choice | Resources | What it adds | What it decides |
|---|---|---|---|
| **None** (recommended) | 0 | Nothing. Records stand for the 15 giants. | — |
| Narrowed: 13's chain | 16 cores, 256 GB, 20 h; about 210 core-hours | For `RawNormal`, `RawR43`, `RawArea`, `TransverseInvN`: CPU, own peak, the category split | Confirms what `RawTangent` already shows (typeclass about 92 %). It cannot separate definitions from proofs: the profile is cumulative. |
| Full giants | 32 cores, 512 GB, 24 h; about 500 core-hours | The above, plus 13's pole and local data and `JCheck`, `DivergentCheck`, `ZeroPlaceSlowChecks` | The same, for families whose mechanism the measured siblings already show |

**Recommendation: no giants.**
- The measured run shows the mechanism of every heavy family (§5). The giants would add their own CPU and peaks,
  but not decide any cut.
- The decisive measurement is now the `RawTangent` experiment of §7.1. It needs a lane that may edit Lean, 45
  minutes and 8 GB, not 200–500 core-hours.
- If the user wants complete measured numbers anyway:
  - fix `PROF_RE` first;
  - run the narrowed version, after trimming `cluster/tasks_giants.txt` to the four chain lines;
  - add the 7 failed modules one at a time on a large-memory node.
