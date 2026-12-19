# M273 · Cost map of the pressure proof

**Status.** This map is built from committed records: Lake timings in cluster logs and register prose with job
numbers. The uniform measurement of all 4,311 modules is still pending: job **33713390**, one `lean` process per
module, from the verified cache run-33707756-0. When it returns, `build_table.py`, `companions.py` and
`whatif.py --measured` will add CPU, peak and profile for every module. Each figure below names its source. In this
file *s* means elapsed seconds unless marked CPU. *GiB* is a process peak, *batch* a job peak.

Files beside this map:
- [modules.tsv](modules.tsv): one row per module. Columns: location, home companion, family, source size, recorded
  times with their file, CPU, peak, and the measured columns (empty until 33713390 returns).
- [companions.tsv](companions.tsv): one row per companion. Closure, home cost, peak, the longest chain into its proof,
  direct companion imports and consumers, witness cost.
- Scripts in this directory: `build_table.py`, `companions.py`, `whatif.py`, `paths.py`, `register_times.py`,
  `make_tasks.py`, and `cluster/` (`measure.py`, `measure_job.sh`, `summarize.py`, `pick_calib.py`, task lists,
  README).

## 1. Summary

1. **Four companions carry 98 % of the recorded cost.**
   - The closure of `QS.PressureRigidity` has 229,737 s (63.8 h) of recorded module time; 504 of 4,311 modules have
     a record.
   - By home: 13 TransverseKernelRigidity, including what it shares with 20, has 134,572 s (58.6 %); 25
     ClockCurveExclusion 69,835 s (30.4 %); 21 ParticularPlaces 13,588 s (5.9 %); 23 QuarticRigidity 7,941 s
     (3.5 %).
   - Witnesses add 29,166 s, almost all of it `CubicExampleRows` (29,085 s, the witness of 20 and 26).
   - Ten modules hold 158,610 s, 69 % of the closure (§3).
2. **The cold build is serial in 13's corrected-row chain.**
   - The critical path is 82,195 s (22.8 h), from records: `RawNormal` 45,354 s → `RawArea` 9,012 → `RawR43` 11,310
     → `TransverseInvN` 2,549 → `SignedForms` 13,963 → 13's proof → 16 → 41 → 44, whose own modules have no
     record.
   - The whole recorded closure on 32 cores would take 2.0 h if perfectly parallel. The critical path, not the core
     count, sets the time.
3. **20 waits for 13's chain proofs that it does not use**, as far as the text shows.
   - 20 ParticularAlgebraicity imports the raw-row chain: 68,283 s into its proof.
   - Outside the chain, no module of 20's closure names any of the 14 chain theorems. None calls `Flow.correct`.
     20 uses only the definitions (`Jet.N`, `Q`, `C`, `M`) and `structure Correct` as a hypothesis type.
   - A definition/proof split of the chain would cut 20's chain to 3,800 s and remove the chain proofs from 22, 23,
     26, 29 and 30. The critical path would fall to 68,232 s (19.0 h), then 13's own chain.
   - This gain is an upper bound: X261 found that the definitions `Jet.vN31`, `coN31`, `coN22` themselves needed a
     350-million-heartbeat budget, and their share of `RawNormal`'s 45,354 s is unmeasured (§8).
4. **Memory peaks are in 25.**
   - 25: `FiveCompare` 673 GiB, `MatchedLast` 540, `ProfileIdentity` 380, `FiveShape` 364.
   - Elsewhere: `AlgStarDirect` 338 (13 + 20), `FullFifth` 239 (23), `JCheck` 153 (21), `DivergentCheck` 130 (25),
     `HorizonSectionCheck` 111 (27).
   - 13's chain build had a batch peak of 87.7 GiB.
   - The four in 25 and `AlgStarDirect` each fill most of a 380 GB node, and two of them exceed it. Together these
     nine set the memory of any full build.
5. **25 has three heavy chains, each over 2.5 h.**
   - `FiveShape` → `FiveCompare` is serial: 29,399 s (8.2 h).
   - `MatchedLast` is 12,373 s, of which 7,407 s is system time: page traffic, not reasoning.
   - `ProfileIdentity` is 10,621 s.
6. **The geometric and rotation companions have no slow record.**
   - Companions 1–12, 14–19 and 31–43 have 1,319 home modules that touch none of 13, 20, 21, 23, 25, 27. Together
     they have 17 s recorded.
   - 22, 24, 26 and 28 have under 510 s each.
   - 33713390 will measure them; they are not where the cost sits.
7. **X186's route to `QS.Rigidity` needs every costly branch.** It applies the angular theorem (9bf982ee, companion
   41's internal statement) to the inner solid, so it needs all three circle proofs, including 13 and 20–30. It then
   continues the rotation through the regular collar with df0ad718 and cb833b77, beyond 33–35. A cheaper replacement
   of 13, 20–23 or 25 pays off twice.
8. **The one large cut on record changed the method.**
   - X309 cut `AlgIsotropicCheck` from 7,976 s and 693 GiB to 38 s. It used one `decide +kernel` over a recurrence
     that shares coefficient reads.
   - Regrouping alone has no elapsed gain on record. X310 measured none on 27 and 25. X261 kept 13's grouping and
     changed only heartbeat budgets.
   - In 23, splits decided whether a route passed at all. X225's split route passed at a 21.7 GB peak. X240's stack
     (395 GB) and X254's half route (OOM at 320 GB) did not. The current `FullFifth` still peaks at 239 GiB.
9. **The ranked lanes are in §6; the build-speed targets are in §7.**
   - Fresh proofs, ranked: (1) 13's corrected rows and pole tests at constant K; (2) 25's fifth-order inputs; (3) 25's
     harmonic filter and mixed pole profile; (4) 21's J mixture; (5) the witnesses of 20 and 26.
   - Build lane: the definition/proof split of 13's chain; X309-style kernel checks for the rows; per-theorem files
     inside the chain; node-sized scheduling of the nine memory peaks.

## 2. Evidence and provenance

**Recorded times.**
- `build_table.py` reads Lake's `Built … (Ns)` / `✔ [i/n] Built … (Ns)` lines from committed logs under
  `rounds/*/cluster_out/` and the JOBS registers. It keeps the largest value per module (`rec_max_s`), the smallest
  (`rec_min_s`) and the file of the largest.
- These are elapsed times under the load of each job: 2–32 parallel workers, various nodes, the file version of that
  day.
- A peak (and for most of them CPU) exists only for the 14 modules whose register prose states it (`REGP` in
  `build_table.py`; `register_times.py` lists the rows). Three of those 14 rows are job-level: the 13 chain row
  carries the chain build's batch peak (91,986,872 KiB), and `DivergentCheck` and `HorizonSectionCheck` carry the
  CPU of the whole targeted build.
- An unrecorded module counts 0 s. Logs report targeted builds or modules over a threshold, so a missing record
  means "never reported slow", not "free".

**Uniform measurement, pending.** Design: `cluster/README.md` and `NOTES.md`.
- Job 33713390 runs `cluster/measure.py` at 5a74eef on 32 whole cores with 4 threads per module.
- For each module it runs Lake's step `lean <src> -o -i -c` on the read-only verified cache with
  `--profile -Dprofiler.threshold=2000`. It records:
  - wait4 rusage (elapsed, user, sys, maxrss) and sampled anonymous RSS;
  - the time of an import-only process on the same header, so elapsed minus import time is the module's own work;
  - cumulative profile categories, including kernel type checking, and declarations over 2 s;
  - an olean byte-identical to the cache's (faithfulness) and the source sha256 against the task list (provenance).
- Then 16 modules run twice, with and without profiling, two at a time, to calibrate profile overhead and contention.
- The task timeout is 7,200 s.
  - The 15 modules recorded at 2,000 s or more in the Lake logs are not in main. They form the giants request (512
    GB, 24 h), held for the user; §8 gives a narrower version.
  - Ten modules known as heavy only from register prose are in main with low priors. Those beyond 2 h or the job's
    384 GiB (`FiveShape`, `FiveCompare`, `MatchedLast`, `ProfileIdentity`, `CubicExampleRows`, probably
    `AlgStarDirect`) will give `timeout` or `error` rows, and their register records stand.

**Attribution.**
- *Home companion*: the lowest companions whose proof imports the module, so that no other user's proof lies below
  it in the companion import order. A module shared by 13 and 20 has home `13+20`; `companions.tsv` counts it for
  each.
- *Family*: ordered regexes on module names (`FAM` in `build_table.py`), matched to the sections of
  [CALCULATIONS.md](../../lean-pressure/CALCULATIONS.md). Four families come from the tree, not from that file: 25
  zero and unit places, 25 other clock arguments, 27, and 13's moving K.
- Use means import closure. Constant-level use (`getUsedConstantsAsSet`, as in `check.py`) would need a Lean
  checker, which this lane may not write: two attempts were denied. Where use decides a cut (20 and 13's chain), the
  text evidence is in §4.1.

## 3. Where the time and memory sit

| Home | Recorded s | Share of 44's closure | Modules |
|---|---:|---:|---:|
| 13 and 20 shared | 71,839 | 31.3 % | 428 |
| 25 | 69,835 | 30.4 % | 657 |
| 13 alone | 62,733 | 27.3 % | 308 |
| 21 | 13,588 | 5.9 % | 292 |
| 23 | 7,941 | 3.5 % | 92 |
| 27 | 1,266 | 0.6 % | 69 |
| other home sets containing one of 13, 20, 21, 23, 25, 27 (20 alone, and 13, 20, 21, 24, 25, 27, 28 in various sets) | 2,519 | 1.1 % | 826 |
| home sets containing none of them (1–12, 14–19, 22, 24, 26, 28–43 alone or together) | 17 | 0.0 % | 1,319 |
| witnesses (outside 44's closure) | 29,166 | — | 241 |

The 14 modules with the longest recorded times, and `AlgStarDirect` for its peak:

| Module | Companion · family | Elapsed s | CPU s | Peak | Source |
|---|---|---:|---:|---:|---|
| `Data.TransverseInvRawNormal` | 13+20 · corrected rows | 45,354 | — | batch 87.7 GiB | X261/normal 33398643, 8 cores |
| `Proofs.CubicExampleRows` | witness of 20, 26 | 29,085 | 28,943 | 47 GiB | X299 33436240 |
| `Lib.ClockDiskInputFiveShape` | 25 · fifth-order inputs | 21,591 | 21,436 | 364 GiB | X257/fiveSteps 33394723 |
| `Data.TransverseInvSignedForms` | 13 · local tests and ends | 13,963 | — | — | JOBS register |
| `Data.TransverseInvPole` | 13 · pole tests at constant K | 13,182 | — | — | JOBS register |
| `Data.ClockHarmonicMatchedLast` | 25 · harmonic filters | 12,373 | 12,179 (7,407 sys) | 540 GiB | X245 33459018 |
| `Data.TransverseInvRawR43` | 13+20 · corrected rows | 11,310 | — | (batch above) | 33398643 |
| `Proofs.PlaceMixtureJCheck` | 21 · Bézout mixtures | 11,146 | 11,076 | 153 GiB | X308 33424971 |
| `Proofs.ClockProfileIdentity` | 25 · mixed poles | 10,621 | 8,821 | 380 GiB | X273 33440778 |
| `Data.TransverseInvScaledRows` | 13 · pole tests at constant K | 10,058 | — | — | JOBS register |
| `Data.TransverseInvRawArea` | 13+20 · corrected rows | 9,012 | — | (batch above) | 33398643 |
| `Data.TransverseInvIsotropic` | 13 · pole tests at constant K | 8,497 | — | — | JOBS register |
| `Lib.ClockOrdinaryPoleDivergentCheck` | 25 · ordinary poles | 8,417 | 8,334 | 130 GiB | X310 33547453 |
| `Lib.ClockDiskInputFiveCompare` | 25 · fifth-order inputs | 7,808 | 7,711 | 673 GiB | 33394723; 7,302 s in X270 33458156 |
| `Proofs.AlgStarDirect` | 13+20 · signed pressure equation | 2,927 | 2,915 | 338 GiB | X271 33419023 |

Also recorded:
- 13: `Weights` 5,068 s; `EndForceN` 4,778; `EndSlowQuartic` 3,420; `Origin` 2,709; `TransverseInvN` 2,549;
  `PoleLimits` 855.
- 23: `HalfLast` 4,837 s at 92 GiB; `FullFifth` 2,602 s at 239 GiB.
- 25: `ZeroPlaceSlowChecks` 2,920 s; `ZeroPlaceSmallChecks` 795 s.
- 27: `HorizonSectionCheck` 1,266 s at 111 GiB.
- 21: `HalfCheck` 916 s; `LineCheck` 506 s.

**Source size is not cost.**
- `Data.ClockDiskInputShape` is a 49 MB source and 23's `FullFifth` 1.7 MB. Both are below 2,700 s.
- `RawNormal` is 663 kB and takes 45,354 s.
- Cost follows the proof method: `simp only` plus `linear_combination … ring1` over large expressions. Kernel checks
  over shared tables are cheap; X309 shows the difference.

## 4. The 44 companions

Columns:
- *Proves*: a one-line summary from the [register](../../rounds/R24/formalization/companions.md).
- *Imports, consumers*: the direct companion edges of the proof modules' imports (transitive reduction; the full sets
  are in `companions.tsv`).
- *Home*: recorded seconds and largest peak of the modules whose home includes the companion. "—" means no record.
- *Chain*: the longest recorded serial chain into its proof, as the imports stand.
- *X186*: whether the route to `QS.Rigidity` needs it.

All of 1–40 sit inside 41, which X186 applies on the inner solid, so all are needed. The column says *via 41* unless
something else applies.

| # | Companion | Proves | Imports → consumers | Home | Chain | X186 |
|---|---|---|---|---:|---:|---|
| 1 | JointBoozerAtlas | normalized periodic charts on a regular band | — → 2, 42 | — | — | via 41 |
| 2 | RegularAngularAction | free 2π action, generator K, A, a, Ψ | 1 → 41 | — | — | via 41 |
| 3 | AngularDefect | defect identities for h, mean-zero r_h | — → 6, 7, 17, 32, 34, 36 | — | — | via 41 |
| 4 | AxialStrength | dp = 0, F constant on the axis | — → 5 | — | — | via 41 |
| 5 | CoreActionExtension | action extends through the core | 4 → 41 | — | — | via 41 |
| 6 | PrimitiveRanks | constant Hessian rank and signature | 3 → 9, 37–39 | — | — | via 41 |
| 7 | SingularDefectBounds | h, r_h flat in \|dΨ\| at rank ≤ 1 | 3 → 12, 39 | — | — | via 41 |
| 8 | ClosedFrenetCircle | constant κ, τ closed curve is a circle | — → 11, 16, 30, 32, 36 | — | — | via 41 |
| 9 | ZeroHessianMoments | rank-zero periodic moment data | 6 → 11 | — | — | via 41 |
| 10 | PeriodicMomentRigidity | moment equations force x = y = 0 | — → 11 | — | — | via 41 |
| 11 | ZeroHessianCircle | rank zero: circle | 8, 9, 10 → 41 | — | — | via 41 |
| 12 | RankOneDisk | rank-one disk rows, V and L gauges | 7 → 16 | — | — | via 41 |
| **13** | **TransverseKernelRigidity** | V rows: k, τ constant | — → 16 | **136,217 s, 338 GiB** | **82,188 s** | via 41 |
| 14 | BinormalMixedRigidity | L with e ≠ 0: k, τ constant | — → 16 | — | — | via 41 |
| 15 | BinormalSliceRigidity | L with e = 0: no travelling wave | — → 16 | — | — | via 41 |
| 16 | RankOneCircle | rank one: circle | 8, 12–15 → 41 | 7 s | 82,195 s | via 41 |
| 17 | DefiniteBoozerDisk | Cartesian disk on the definite branch | 3 → 30 | — | — | via 41 |
| 18 | RadialTransport | radial force, centered β, rational w | — → 19 | — | — | via 41 |
| 19 | PressureRows | the ten pressure rows and Riccati | 18 → 22, 24 | — | — | via 41 |
| **20** | **ParticularAlgebraicity** | particular P4, C43 ⇒ algebraic state | — → 22, 26 | **73,773 s** shared with 13, 338 GiB | **68,283 s** (3,800 after split) | via 41 |
| **21** | **ParticularPlaces** | poles and zeros of algebraic P5 data | — → 22 | **15,464 s, 153 GiB** | 12,251 s | via 41 |
| 22 | ParticularConics | moving P5 arcs are the two conics | 19, 20, 21 → 23 | 40 s | 68,283 s (12,251 after split) | via 41 |
| **23** | **QuarticRigidity** | P6: constant k, τ, σ | 22 → 29 | **7,964 s, 239 GiB** | 68,283 s (12,251) | via 41 |
| 24 | ActiveClockField | clock algebraic over k's field | 19 → 25 | 507 s | 411 s | via 41 |
| **25** | **ClockCurveExclusion** | active pair with k algebraic over u impossible | 24 → 26 | **71,261 s, 673 GiB** | 29,746 s | via 41 |
| 26 | CubicFirstExclusion | P6 without degrees 1–2 excludes a cubic | 20, 25 → 29 | 23 s | 68,283 s (29,746) | via 41 |
| 27 | IndependentClockDimension | transcendence degree ≤ 3 | — → 28 | 2,080 s, 111 GiB | 1,639 s | via 41 |
| 28 | IndependentClockExclusion | four rows exclude both early pairs | 27 → 29 | 58 s | 1,639 s | via 41 |
| 29 | PressureP6Rigidity | P6 rigidity by first degree | 23, 26, 28 → 30 | — | 68,283 s (29,746) | via 41 |
| 30 | DefiniteCircle | definite branch: circle | 8, 17, 29 → 41 | — | 68,283 s (29,746) | via 41 |
| 31 | MagneticTimeAnalytic | trajectories analytic in time | — → 33, 34 | — | — | via 41 |
| 32 | ResonantAzimuthal | zero phase-speed band is azimuthal | 3, 8 → 33 | — | — | via 41 |
| 33 | NonzeroPairingJoin | K = R through a collar, A ≠ 0 | 31, 32 → 35, 39 | — | — | via 41 |
| 34 | ZeroPairingJoin | K = R through a collar, A = 0 | 3, 31 → 35 | — | — | via 41 |
| 35 | PropagateRotation | K = R on a whole regular interval | 33, 34 → 41 | — | — | via 41; X186's collar step goes further (below) |
| 36 | FormalRotation | K − R flat along a circular core | 3, 8 → 40 | — | — | via 41 |
| 37 | BinormalTraceRotation | rotation on a tube, Hess(L, L) ≠ 0 | 6 → 40 | — | — | via 41 |
| 38 | BinormalKernelRotation | rotation for rank one with kernel L | 6 → 40 | — | — | via 41 |
| 39 | ZeroHessianRotation | rotation at zero Hessian | 6, 7, 33 → 40 | — | — | via 41 |
| 40 | CircleRotation | rotation on a saturated tube | 36–39 → 41 | — | — | via 41 |
| 41 | AngularRigidity | circle and one rotation (public) | 2, 5, 11, 16, 30, 35, 40 → 43 | — | 82,195 s | yes: X186 applies it on the inner solid |
| 42 | PreferredHelicity | helicity in the preferred marking | 1 → 44 | 10 s | 10 s | not on X186's route; M274 flags how QS.Rigidity's helicity differs |
| 43 | ForceFreeProfile | λ is a profile under J = λB | 41 → 44 | — | 82,195 s | its conclusion is in QS.Rigidity |
| 44 | PressureRigidity | frozen conjunction | 42, 43 → — | — | 82,195 s | no; stays frozen with its witness |

**Beyond 41, X186's route adds two accepted facts.**
- df0ad718: no shrinking isodynamic sequence at the axis.
- cb833b77: the rotation continues across accumulating isodynamic tori on a regular collar.

Both are new proofs on regular collars with no algebraic tables. Whether they reuse 31–35 is for M274 and the proof
lane after it. Neither touches the costly branches. The cost of `QS.Rigidity` is therefore the cost of 41 plus a
collar argument of the 31–35 kind, which has no slow record.

**Imports versus the register's Uses lists.**
- 20 has "Uses —" and imports no other companion proof. Yet 1,044 of its 1,224 closure modules have a shared home,
  most of them with 13. They include the whole raw-row chain (§4.1).
- 22 and 24 import 19's proof, and so 18's, for the row system.
- 37–39 import 6 but not 36's proof, although the register lists 36 under their Uses. 39 imports 33.
- 42 does not import 41's proof.
- None of these deviations is costly except 20's.

**Witnesses** (`witness_*` in `companions.tsv`):
- The witnesses of 20 and 26 each add 29,472–29,499 s beyond their companion's closure, all `CubicExampleRows`.
- The others add under 500 s.
- Only the witness of 44 is frozen. A replaced or dropped 20 or 26 drops 8.1 h of witness work.

### 4.1 Text evidence that 20 needs only the definitions of 13's chain

Commands: `paths.py`, `whatif.py`; detail in `NOTES.md`.
- **Chain.** `TransverseInvRaw{Tangent,Normal,Area,R43}` and `TransverseInvN` define `Jet.v*`, `Jet.co*`, `Jet.N`,
  and prove the 14 theorems `Flow.val_W40 … val_R43` and `identity_N`. `TransverseInvCorrect` defines
  `structure Correct` and proves `Flow.correct`.
- **No module outside the chain names a chain theorem.**
- **Callers of `.correct`:** `TransverseAlgComponents`, `TransverseAlgEmbedding`, `TransverseInvConstant`,
  `TransverseInvPath`. All are 13-only; none is in 20's closure.
- **20 reaches the chain** through `AlgSecondarySection` → `TransverseCenter…` → `TransverseCenterMap` →
  `TransverseInvPathBase` → `TransverseInvCorrect` → `TransverseInvN`.
- **20's use:** `Correct` as a hypothesis type (`TransverseCenterMap.Map.along`, `Map.center`,
  `TransverseAlgForced`) and `Jet.N`, `Q`, `C`, `M`.
- **Def-only consumers:** `SignedForms`, `Weights`, `ForceN`, `SlowQuartic` and `ScaledRows` name no chain theorem
  either. Their 37,287 s of 13's work also waits for the chain proofs today.
- **Blind spot:** dot notation (`h.val_N31`) without the namespace. The regex matches the bare name, so such uses
  would be caught. Implicit use through `simp` sets or instances would not. The constant-level check in §8 settles
  it.

## 5. Calculation families

Families follow [CALCULATIONS.md](../../lean-pressure/CALCULATIONS.md) plus four from the tree. *Rec.* is the number
of modules with a record.

| Family | Companions | Modules (rec.) | Recorded s | Largest peak | Heaviest module | What it checks |
|---|---|---:|---:|---:|---|---|
| 13 corrected rows | 13, 20 | 8 (4) | 68,225 | batch 87.7 GiB | RawNormal 45,354 | gauge-V raw rows R20…R43 → Q, C, M, N; four triangular solves and one comparison `val_R43` |
| 13 pole tests at constant K | 13 | 8 (5) | 35,301 | — | Pole 13,182 | scaled jets, five substitution identities, origin and isotropic points |
| 25 fifth-order inputs | 25 (21 shares C42) | 68 (38) | 31,081 | 673 GiB | FiveShape 21,591 | four changes to the common shape, then two curl coefficients against C52, C54 |
| examples for witnesses | witnesses | 19 (5) | 29,126 | 47 GiB | CubicExampleRows 29,085 | direct substitution of the half-speed conic in P5 |
| 13 local tests and ends | 13 | 134 (4) | 27,229 | — | SignedForms 13,963 | signed cancellations, weights, the five end tests |
| 21 places | 21 | 452 (138) | 14,668 | 153 GiB | JCheck 11,146 | eight Bézout identities; determinant checks of the spin test |
| 25 harmonic filters | 25 | 24 (8) | 12,504 | 540 GiB | MatchedLast 12,373 | half and matched filters; solved fifth row |
| 25 mixed poles | 25 | 70 (1) | 10,621 | 380 GiB | ProfileIdentity 10,621 | pivots and seven projected polynomials, Sylvester tests |
| 25 ordinary curvature poles | 25 | 80 (6) | 8,484 | 130 GiB | DivergentCheck 8,417 | divergent and probe recurrences |
| 23 quartic transport | 23 | 104 (36) | 7,976 | 239 GiB | HalfLast 4,837 | constant and moving curvature, half-speed coefficients |
| 25 zero and unit places | 25 | 91 (49) | 5,300 | — | ZeroPlaceSlowChecks 2,920 | (tree) zero and unit places |
| 13+20 signed pressure equation | 13, 20 | 139 (28) | 3,292 | 338 GiB | AlgStarDirect 2,927 | six series through degree 22, pole condition, mixed products |
| 25 other clock arguments | 25 | 911 (135) | 2,864 | — | — | (tree) the remaining clock argument |
| 27 independent clock dimension | 27 | 24 (1) | 1,266 | 111 GiB | HorizonSectionCheck 1,266 | horizon section and its soundness |
| quartic input shared by the pole tests | shared by 13, 20, 21, 24, 25, 27, 28 | 64 (17) | 302 | — | — | `72([uv³]Pv − 4[v⁴]Pu) = 360 C43` |
| 13 polar, center and projective rows | 13 | 172 (4) | 264 | 6 GiB | TransverseCenterRightDirect 198 | polar equations, projective directions |
| 13 moving K | 13 | 122 (1) | 203 | — | TaylorRows 203 | signed heads, fast point |
| 13+20 large tilt at the origin | 13, 20 | 80 (7) | 70 | — | — | nine identities through index 22 |
| 20 particular algebraicity | 20 | 266 (7) | 55 | — | — | frame, fast point, residues |
| 14 binormal mixed cubic | 14 | 140 (0) | — | — | — | disk to rows, moving arcs, high projection |

**Generators** in `gen/` are untimed. They run only to regenerate data, and the register gives their commands and
hashes. A fresh proof that replaces a table also replaces its generator.

## 6. Costly branches and the fresh-proof lanes they merit

These are ranked by the time and memory a replacement would remove from a cold build, weighted by how clear the
interface is. Each entry gives the interface, where the cost sits, the earlier attempts and the X186 note.

### 6.1 Rank 1 · 13's corrected rows and pole tests at constant K

**Interface.** A replacement must deliver:
- `Flow.correct`: for `K = k²`, `Kr = 1`, `G = p² + T² ≠ 0`, the raw rows R20, R32, R30, R43 become `Q, C, M, N`
  (`TransverseInvCorrect`);
- `AtPole.equations` and `Correct.constant`: exclusion of a pole of T at constant K, at the origin and the isotropic
  points (`TransverseInvConstant`);
- the definitions `Jet.N`, `Q`, `C`, `M` and `structure Correct` that 20 and the local tests read.

The statement of 13 is unchanged, so its users (16 → 41) are unaffected.

**Cost.**
- Rows: 68,225 s, 83 % of today's critical path (the rest is `SignedForms`, which reads their definitions).
- Pole tests: 35,301 s.
- Local tests that read the rows' definitions: 27,229 s.
- Together 130,755 s, 57 % of 44's closure.
- Proof shape: `simp only [defs, val_*, derivation rules]` then
  `linear_combination (norm := (simp only [Jet.coX]; ring1)) z.coX * h.unit` over value definitions of 45k–125k
  characters (`vN31` 125k, `vL22` 108k, `vR43` 102k).
- The chain's theorem DAG is shallow: W40/W31/W22 → N31 → L22 → R43; N22 → L13; N13 → L04; R43 uses N04, N13. The
  four N solves are independent.

**Attempts.**
- X261 found the elaboration limits: 30M heartbeats exhausted in pending metavariable synthesis of `Jet.vN31`,
  `coN31`, `coN22`. It pinned 350M budgets and kept the grouping: "no further split on present evidence".
- ORCH (X261 INBOX) asked whether the checks above 15 minutes, including `Origin` (2,425 s in that run) and the `RawNormal`
  successors, can avoid redundant work. No edits followed.
- X250 §1 accepted a different route for 13's `Fast.Projective.curves`: the ten-jet weighted section, with a modular
  rank check. That touches the moving-K family, not the corrected rows.

**Promising cuts.**
- **Conceptual.** The corrected rows are polynomial identities in the jets. Prove them by a verified normal-form
  check, as X309 did for `AlgIsotropicCheck` (7,976 s → 38 s): compute both sides as sparse polynomials over ℤ in a
  `decide +kernel` evaluator with shared reads, and prove the evaluator sound once.
  - The same evaluator would serve the pole tests (`ScaledRows`, `Pole`, `Isotropic`, `Origin`) and the signed and
    weighted forms.
  - A fresh-proof lane could alternatively ask whether Q, C, M, N can be derived from the gauge-V recurrence without
    fourth-order raw rows. The differential subtraction uses Q through its third derivative.
- **Build.** See §7: the definition/proof split, then one theorem per file inside the chain.

**X186.** Needed (rank-one circle, 16).

### 6.2 Rank 2 · 25's fifth-order inputs and bounded comparisons

**Interface.** `FiveCompare` and `FiveShape` (`QS.Lib.ClockDiskInput*`):
- the two curl coefficients C52 and C54 of the unrestricted disk row at fifth order, as used by `ClockBounded*`;
- `five_identity` in `ClockDiskInputFive`, via `u.base_five`.

**Cost.**
- `FiveShape` 21,591 s (CPU 21,436), 364 GiB; `FiveCompare` 7,808 s, 673 GiB. They run in series: 29,399 s, the
  second-longest chain in 44's closure.
- The family has 68 modules with 31,081 s recorded. `ClockDiskInputShape` alone is a 49 MB source.

**Attempts.**
- X257/fiveClean (33314448) timed out at its 5 h limit with a 797 GB batch peak of 800 GiB. X257/fiveSteps
  (33394723), with the shape changes as sequential steps, passed at the times above.
- X270 (bounded integer comparisons) and X273 (mixed profiles) proved downstream users without touching the inputs.
- X310 restored `ClockOrdinaryPoleProbe` to its original recurrence: no elapsed gain.

**Promising cuts.**
- **Conceptual.** CALCULATIONS.md notes that omitting the fourth modes recovers the two sine combinations for bounded spin
  (`ClockDiskInputBaseFive`). A lane should ask which of 25's users need the full C52 and C54 and which need only the
  projection: the same question X250 §5 answered for 23.
- **Build.** A kernel-evaluated recurrence for the four shape changes in place of materialized fifth-order tables,
  following X309.

**X186.** Needed (definite branch via 29).

### 6.3 Rank 3 · 25's harmonic filters and mixed-pole profile identity

**Interface.**
- `ClockCurveExclusionFilters`: the two filters exclude the conics with waves Uz and Uz².
- `ClockProfileIdentity`: both pivots and the seven projected polynomials used by both mixed applications.

**Cost.** `MatchedLast` 12,373 s at 540 GiB; `ProfileIdentity` 10,621 s at 380 GiB. They are separate chains, each
on its own node.

**Attempts.** X245 proved both filters with the final disk inputs; at matched speed the solved fifth row compares
Taylor series before and after solving the free coefficient. X273 proved the
mixed profiles and accepted them as they stand. No attempt to shrink either has been recorded.

**Cuts.**
- The same reflective evaluator.
- `MatchedLast` spent 7,407 s of its 12,373 s in system time, which points to memory traffic rather than search. An
  evaluator that never materializes the expanded series should help most there.
- Check whether "equality of Taylor series before and after solving the free coefficient" can be done at a lower
  order.

**X186.** Needed.

### 6.4 Rank 4 · 21's J mixture (spin test)

**Interface.** The last spin comparison `PlaceMixtureJEnd`, through the determinant checks of `PlaceMixtureJCheck`.

**Cost.** 11,146 s (CPU 11,076) at 153 GiB. Once 13's chain is split off, this chain sets the critical path into 22
and 23 (12,251 s); 29 and 30 then wait for 25's `FiveShape` → `FiveCompare` (29,746 s).

**Attempts.**
- X229: OOM and heartbeats, then 1,024 GiB requests.
- X308 regrouped `PlaceMixtureSubstitute`, expanding each monomial once and merging with `Cert.sumAll`, and closed
  with "no further optimization needed".

**Cuts.** The Bézout identities are certificate checks. A modular or evaluation check of the determinant, sound for
the nonvanishing needed, would replace the full expansion.

**X186.** Needed.

### 6.5 Rank 5 · Witnesses of 20 and 26 (`CubicExampleRows`)

**Interface.** None frozen. Only the witness of 44 stays.

**Cost.** 29,085 s (8.1 h) of direct substitution at 47 GiB, outside 44's closure.

**Attempts.** X299 proved both witnesses at this cost.

**Cuts.**
- If 20 or 26 is replaced or merged, its witness goes with it. A new statement's witness should be costed before it
  is written; those of 21 and 22 cost under 500 s.
- The moving example needs a nonconstant particular residual, so the half-speed conic cannot simply replace it.
- If kept, `CubicExampleRows` is direct substitution, and the evaluator of rank 1 applies.

**X186.** Not needed: witnesses are not on any proof path.

### 6.6 Smaller costly branches, no lane needed now

- **23 QuarticRigidity: 7,964 s, peak 239 GiB.**
  - X225's split route passed on 2 cores in 4 h 04 at 21.7 GB. Other routes hit 395 GB (X240's stack) and OOM at
    320 GB (X254's half route).
  - X250 §5 accepted a projected half-speed calculation; "no Lean saving has been measured".
  - Measure 33713390's rows first. 23 then becomes a candidate only if the projection removes `FullFifth`'s 1.7 MB
    data file.
- **13+20 AlgStarDirect: 2,927 s at 338 GiB.** Six series through degree 22. X309's technique fits directly, and
  X309 already reused AlgStar helpers. Its memory peak, not its time, is the reason to act.
- **27 HorizonSectionCheck: 1,266 s at 111 GiB** (148 GiB before X310). X310's projection gave no elapsed gain. Leave
  it.
- **13's local tests and ends: 27,229 s**, almost all in four modules (`SignedForms`, `Weights`, `EndForceN`,
  `EndSlowQuartic`). They fall under rank 1's evaluator. Separately they are def-only consumers of the chain (§4.1),
  and the split frees them from waiting.

## 7. Targets for the build-speed lane

The lane may edit Lean without changing proofs' meaning. The numbers are records; 33713390 will replace them.

1. **Definition/proof split of 13's chain** (the largest structural gain).
   - Move `Jet.v*`, `Jet.co*`, `Jet.N` and `structure Correct` into a definitions module. Keep the 14 theorems and
     `Flow.correct` in proof modules imported only by `TransverseInvConstant`, `TransverseInvPath`,
     `TransverseAlgComponents` and `TransverseAlgEmbedding`.
   - Effect by `whatif.py` (definitions taken as free): critical path 82,195 → 68,232 s, 20's chain 68,283 → 3,800 s,
     and the chain proofs leave the closures of 20, 22, 23, 26, 29, 30.
   - First measure what the definitions cost to elaborate (§8). If `vN31` and its peers are a large share, the split
     still frees 20 but saves less on the critical path.
2. **One theorem per module inside the chain.**
   - The theorem DAG lets the four N solves run in parallel and L13, L04 run beside N31 → L22.
   - `RawNormal` holds four independent solves: as files, they cut its 45,354 s toward the largest single solve.
   - X261 kept the grouping ("no further split on present evidence"). No split of the chain has been timed.
3. **Reflective checks** in place of `linear_combination … ring1` for the corrected rows, the pole tests and the
   signed and weighted forms, following X309. This is the largest saving if it works; rank 1 in §6 is its proof lane.
4. **Serial pairs to break or overlap.**
   - `FiveShape` → `FiveCompare` (29,399 s).
   - `RawNormal` → `RawArea` → `RawR43` → `N` (68,225 s).
   - `Pole` (13,182 s) and `ScaledRows` (10,058 s) are already independent: `Pole` imports only `TransverseInvParams`
     and Mathlib tactics.
5. **Memory scheduling.**
   - Nine modules exceed 100 GiB: 673, 540, 380, 364, 338, 239, 153, 130 and 111 GiB.
   - A full build must run each alone or with only small modules beside it. Lake schedules by imports, not memory.
   - A wrapper that serializes these nine, or a node of at least 1 TiB, is required today.
6. **Imports that pull heavy modules into branches that do not use them.**
   - 20 → 13's chain proofs (item 1) is the only large case the text shows.
   - 26, 29 and 30 inherit it through 20 and 23.
   - The witnesses of 21, 22, 25, 27 and 28 share a 309 s example chain. That is harmless.

## 8. Gaps and the measurement that closes each

| Gap | Effect on the map | Closes it |
|---|---|---|
| No uniform per-module times; 3,807 modules have no record | cheap companions are "—"; records mix loads and file versions | 33713390 (pending; merged by `build_table.py --measured`) |
| The 15 giants are outside main; register-prose giants in main will time out or hit the memory limit | these keep elapsed records only; no CPU, own peak or profile for 13's chain | giants (held, about 500 core-hours), or giants narrowed to 13's chain: `tasks_giants.txt` trimmed to `RawNormal`, `RawR43`, `RawArea`, `TransverseInvN`, run on 16 cores (the driver then takes 2 workers × 8 threads), 256 GB, 20 h; expected about 13 h, about 210 core-hours (§9) |
| Definition versus theorem cost inside 13's chain | whatif's split gain is an upper bound | cumulative profile of `RawNormal` (elaboration and typeclass time for the definitions, tactic time for the theorems), from giants, whole or narrowed |
| Constant-level use | 20 needs only definitions on text evidence | a Lean checker of `getUsedConstantsAsSet` reachability (`check.py`'s traversal) from `QS.ParticularAlgebraicity.proof` to the 14 chain theorems; a lane allowed to write Lean |
| Kernel replay of the merged tree | kernel type-checking time unknown except in profiles | comparator replay (only early small companions replayed, about 12 min each) |
| Generator times | regeneration cost unknown | time `gen/` commands when a lane next regenerates |
| Peaks are per job for most modules | memory targets rest on 14 register rows | 33713390's `maxrss` and anonymous RSS per module |

## 9. The giants decision

The user holds `giants` until this map is in. What each choice buys:

| Choice | Resources | What it adds to the map | What it decides |
|---|---|---|---|
| **None** | 0 | Nothing. Elapsed records stand for the 15 modules. | The build lane measures its own targets as it edits them. |
| **Narrowed: 13's chain** (recommended) | 16 cores, 256 GB, 20 h; about 13 h and 210 core-hours used | For `RawNormal`, `RawR43`, `RawArea` and `TransverseInvN`: CPU over elapsed at 8 threads, own peak, and the profile split between definition elaboration, tactic time and kernel checking | Whether the definition/proof split (§7.1) saves time on the critical path or only frees 20. Whether one file per theorem helps (§7.2). Whether a reflective evaluator (§6.1) would cut tactic or kernel time. |
| **Full giants** | 32 cores, 512 GB, 24 h; about 500 core-hours | The above, plus the same for 13's pole and local tests (`Pole`, `SignedForms`, `ScaledRows`, `Isotropic`, `Weights`, `EndForceN`, `EndSlowQuartic`, `Origin`) and 21's and 25's `JCheck`, `DivergentCheck`, `ZeroPlaceSlowChecks` | Also where rank 1's evaluator lane should start inside the pole tests. Registers already give CPU and peak for `JCheck` and `DivergentCheck`. |

**Recommendation: the narrowed run.** The chain is the critical path, and every cut in §7 depends on how its time
splits. The other giants have elapsed records, and a fresh-proof lane would replace them rather than tune them. To
run it, the lane trims `cluster/tasks_giants.txt` to the four chain lines and ORCH submits
`bash swarm/M273/cluster/measure_job.sh giants` on 16 cores. This uses the same driver as main, which was tested on
the workstation with a stand-in `lean`. The driver sizes its workers from the cores it is given (16 / 8 = 2). The trim
waits for the user's choice.
