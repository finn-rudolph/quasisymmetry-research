# Lean redundancy census of `lean-pressure` (R25, 21 Dec 2026)

The census covers the Lean tree on `swarm`. It is identical to the tree of the integrated check 33884030 at `7f753b7`
(sha256 of the 4,771 sources `9c3641c671a7398f…`, the same here and in the reference build). It was read from that
build's compiled modules by job 33917256. The census agent wrote it; it has not been refereed.

## Verdict

**A cleanup would not make an outsider's check measurably faster or lighter.** It would make the proof easier to read
and maintain, and that is reason enough to do it.

- **What the outsider builds.** The six top targets are `QS.PressureRigidity`, `QS.Rigidity`, their three witnesses
  of 41 and 43, and `Rigidity_witness`. Their import closure has 4,385 modules and 1.70 M lines: 1.19 M generated
  or `QS/Data/`, 0.51 M hand-written.
  - It costs about 146,000 s of CPU (41 h).
  - Its critical path is 29,800 s (8.3 h): `ClockDiskInputShape` → `FiveShape` (21,591 s) → `FiveCompare` (7,808 s)
    → … → 44.
  - Its peak is the 673 GiB recorded for 25's `FiveCompare`.
- **Unused or duplicated material is cheap.**
  - 10 dead modules cost 24 s.
  - 867 unreached declarations in used modules: about 260 s weighted by their share of term size. Even if all 374
    modules holding them disappeared, the saving could not exceed 3,622 s (2.5 %).
  - Duplicate statements and tables lie in modules of seconds.
  - None of it touches the critical path or the peak:
    - Every module above 20 GB has all its declarations reached; 42 of the 44 modules above 200 s do too, and the
      other two have 1 and 4 unreached two-line lemmas.
    - The largest peak among the modules with unreached material is 12.3 GB.
    - Rewiring the imports to follow actual use leaves the critical path at 29,800 s (§3).
- **Where the time and memory are.** The 25 costliest modules are certificate checks of 25, 21, 23, 27 and 13/20
  (`AlgStarDirect`). They hold 111,000 s (76 %) and all 15 peaks above 100 GB. All of them are used. Only re-encoding those checks would lower the time or the
  peak, as X315 did for 13: `RawNormal` went from 45,354 to 553 s. That is optimization, not cleanup.

**Cleanups worth doing**, ordered by how much clearer they make the proof:

| # | Cleanup | Readability and maintenance | Build time | Peak memory |
|---|---|---|---|---|
| 1 | **One join library.** This round rebuilt 34's zero-pairing join machinery (`ZeroJoin*`, 15 Dec) for the general setting: M316 `JoinInputs*`, M317 `IsodynamicJoinMean`/`Glue`, M318 `IsodynamicZeroJoin*`, M326 `IsoTest*` (a generated port of `ZeroJoinHigh*`), X323 `IsoFixed*` (from `ZeroJoinFixed*`), M307/M310 `FlatFrontierMean`/`Interpolate`. State 34's lemmas once over `JoinSetting`; M318 has re-based `Meridian.High.Join` already. Then derive the zero-pairing case. | Removes the second copy: about 16 files and about 2,500 copied lines. M326's port alone is about 1,470 lines. Copies with renamed identifiers escape the line count. | under 720 s of Lake time (all 32 modules of the new side), mostly per-module import | none |
| 2 | **One home for the geometric helpers.** 324 statements are proved in 2–5 modules each. 120 of them are vector, rotation, smoothness or Taylor identities (`inner_cross_add_inner_cross`, `norm_rotateVector`, `isOpen_solidCover`, `contDiff_rotationField`, `taylor_*` …). Move each to `QS/Lib/` once. | One fact, one home: 2,300 lines of re-proofs (k0, k1) | negligible (seconds) | none |
| 3 | **Delete the dead text.** Remove the 10 dead modules (1,203 lines) and the 409 unreached declarations that no live code names (3,767 lines). | About 5,000 lines less to read | about 170 s (dead modules 24 s, the rest by term share) | none |
| 4 | **Merge the older parallel families** by a common lemma: `MomentField*`/`SliceDrift*` (X205), `PlaceMixture*`/`PlaceSpinLift*`/`PlaceTiltLift*` (21), `IndependentClockDimension*`/`AlgFastConic*` (X259), `ClockMixedPole*`/`ClockOrdinaryPole*` (X291), `PrimitiveRankProjection`/`SingularDefectProjection`, `FillingExample*`/`ForceFreeExample*`. Outside the top closure, `CircularVacuum*`/`CircularVacuumOne*` (M313, M325) are parallel too. | 66 file pairs, about 3,400 shared lines | negligible | none |
| 5 | **Generate each table once.** `PressureInputRow3Data`/`Row3DataX` hold the same 3,705 lines twice. There are internal repeats in `QuarticRigidityHalfY5` (1,042 lines) and `ClockRationalProjectionReal` (736 lines), and `bq4_0` = `brest_0`. | Clearer data files; generator change only | ≈ 0: these modules' cost is their checks | none |

**Harmless.** Leave these alone:
- 38 alias restatements (93 lines);
- the structure projections and constructors no proof uses (308);
- the 367 unreached declarations named on a `simp`/`dsimp`/`unfold` line (1,626 lines). They may be elaboration-only
  uses invisible in proof terms; delete them only with a build.
- 13's old derivation chain, which X315 kept in 13's closure, is **not** redundant. All 9 modules are fully used: 13
  derives its corrected equations from the raw rows there. Since X315 they cost 1,415 s, not the 75,000 s of M273's
  map.
- The Cauchy–Kovalevskaya library and the circular-vacuum collars (M312–M315, M324, M325, M327) lie **outside** the top
  closure. They serve only the witnesses of B4.4's statements, and an outsider skips them.

**Build target.** A plain `lake build` builds the default target `QS`, that is all 4,771 modules. It includes 387
modules outside the top closure: 35,900 s of CPU, 29,085 s of it in `CubicExampleRows`.
- Naming the six top modules, or adding a top-only target, saves 10 h of CPU (20 %).
- It changes neither the wall time (`CubicExampleRows`' chain is 29,114 s < 29,804 s) nor the peak (47 GB).
- This is a one-line instruction for outsiders, not a proof cleanup.

## Findings with their costs

Costs per module are in [module_costs.txt](module_costs.txt). Sources, latest first:
- X315's Lake times for 13's regenerated modules;
- the Lake times of 33884030 for the 494 modules it rebuilt. These include about 20–30 s of import on network
  storage, so they are upper bounds.
- M273's own times at 5a74eef. For the 9 modules M273 could not finish, their records stand: 85,006 s, partly lower
  bounds.

### 1. Unused declarations

Use means: reached from the six top roots through the constants of proof terms and statement types
(`getUsedConstantsAsSet`, as in `DEPENDENCIES.md`).

| | modules | user declarations | lines | cost |
|---|---:|---:|---:|---:|
| top closure | 4,385 | 69,136 in used modules | 1,701,152 | 146,137 s |
| dead modules (no constant reached) | 10 | all | 1,203 | 24 s |
| unreached declarations in used modules | 374 hold them | 867 (+308 projections and constructors) | 5,423 | ≈ 261 s by term share, ≤ 3,622 s in all |

- **Dead modules.** One of them was added this round (X321's):
  - X199's `ParticularAlg{Resonance, Scaled, Rational, Fast, Tangent, Descent}` (six modules, 14 Dec);
  - X321's `FlatFrontierRowResidual` (20 Dec);
  - X255's `IndependentClockExpansionOrder`;
  - M233's `RankSliceReference`;
  - X227's `TransverseEndFastLead`.

  Each is still imported by a used module. Details are in [summary.txt](summary.txt).
- **Unreached declarations**, by how they are named in live code ([unused_decls.txt](unused_decls.txt), column
  `mentioned`):
  - `no`: 409 declarations, 3,767 lines. No live code names them: dead text.
  - `tactic`: 367 declarations, 1,626 lines. They are named on a `simp`/`dsimp`/`unfold` line, so they are possibly
    used by elaboration only.
  - `yes`: 159 declarations, 849 lines. They are named elsewhere, mostly through generic names such as `zero` that
    mean something else.

  25 of them are reached from intermediate witnesses or `QS/Tests/`.
- **Where the unreached declarations are.** The largest families:
  - ParticularAlg (813 lines), FlatFrontier (762; this round), TransverseEnd (513), IndependentClock (421),
    CoreZero (264), RankSlice, ZeroJoin, TaylorField;
  - this round's ports carry a few: `IsoTestPoint`/`IsoTestView` 35 declarations, `IsoFixedLimits` 3.
- **Lines and objects.** The largest single item is `FlatRows.Rows.constraint`: 92 lines, 0.2 M term objects, in a
  41 s module.

### 2. Duplicates

Statement keys, computed in Lean on the compiled terms ([duplicates.txt](duplicates.txt),
[dup_classes.txt](dup_classes.txt)):
- **k0**: equal type (alpha-equivalence; binder names and implicitness ignored).
- **k1**: equal after unfolding the project's small non-recursive definitions, 6 levels deep.
- **k2**: the same multiset of binder types and conclusion, every bound variable merged into one placeholder. This
  covers argument order but also merges distinct variables, so k2 groups are candidates only. `rank1_X`/`rank1_Y`
  are such false pairs.

Groups with two or more members in the top closure:

| level | class | groups | lines beyond one per group |
|---|---|---:|---:|
| k0 | alias (one module, a renamed restatement) | 38 | 93 |
| k0 | re-proof | 282 | 1,951 |
| k1 | re-proof | 45 | 343 |
| k2 | candidate | 174 | 894 |
| definitions with equal type and value | | 230 | 6,416 (generated tables) |

- **Re-proofs.** 324 re-proved statements span 2–5 modules: 266 span two, 46 three, 8 four, 4 five. The largest
  re-proof has 37,000 term objects (`norm_rotateVector` in `ZeroJoinTorus` and `PreferredHelicity`). Every module
  involved builds in seconds.
- **Data.** Few duplicates touch a module over 200 s: 1- and 2-line constants (`LargeTiltSeries`' `vert8` and
  `oddB9`, `ClockDiskInputShape`'s `pivot4_N`, `AlgStarDirect`'s `pick`) and the 181-line table `bq4_0` = `brest_0`.
  The cost of `QuarticRigidityBoundQ4` (1,656 s) is `bq4_check`, not its table.
- **Copied files**, by identical normalized lines ([text_overlap.txt](text_overlap.txt), and
  [copy_families.txt](copy_families.txt) with the lane that added each file): there are 136 pairs.
  - This round's hand-written copies: 40 pairs, 2,468 shared lines, all in the top closure. Most are cleanup 1. Five
    more pairs (603 lines) are the witness-only `CircularVacuum*`/`CircularVacuumOne*`.
  - Earlier hand-written copies: 66 pairs, 3,425 lines. These are cleanup 4.
  - Pairs of generated data share 11,003 lines, mostly coincident coefficient lines between symmetric tables
    (`HalfPU23`/`HalfPV32`, `BoundQ4`/`BoundSum`). That is not copied work.

### 3. Cost: time, memory, critical path

- **Heavy modules.** The 64 modules over 100 s hold 121,339 s, 83 % of the closure. Only three of them have
  unreached declarations: `QuarticRigidityHalfSplitWind` (1 of 523), `HalfSplitOUTU` (4 of 390) and
  `TransverseEndSliceFour` (28 of 341). In each, the unreached share of term objects is ≤ 0.3 %. The 36 modules over
  20 GB have none.
- **Critical path** ([summary.txt](summary.txt)). By imports it is 29,804 s. Charging the dead modules nothing gives
  the same. Ordering modules by the use graph gives the same too: B waits for A only if a reached constant of B uses
  one of A. So no restructuring of imports shortens an outsider's wall time.
  - The path is one chain of 25's fifth-order disk input: `ClockDiskInputShape` 359 s → `ClockDiskInputFiveShape`
    21,591 s (364 GiB) → `ClockDiskInputFiveCompare` 7,808 s (673 GiB). Then come 14 modules of seconds up to 44.
- **Peaks.** `FiveCompare` 673 GiB, `ClockHarmonicMatchedLast` 540, `ClockProfileIdentity` 380, `FiveShape` 364,
  `AlgStarDirect` 338 and `QuarticRigidityFullFifth` 237. All are fully used.
- **For an outsider who builds the six top modules:**
  - about 41 h of CPU in all, of which 24 h are in 9 records;
  - at least 8.3 h of wall time, given enough cores;
  - a peak set by one module, `FiveCompare`, at 673 GiB as recorded. The largest peak M273 measured to completion is
    `QuarticRigidityFullFifth`'s 237 GB.
  - Mathlib's cache comes on top. On network storage, so does about 21 s of import per module (M273 §7).

  These figures rest on records for the giants and are not a fresh measurement.

### 4. This round's candidates

| Candidate | Census |
|---|---|
| M326's jet domain at nonzero pairing (`IsoTest*`, 9 files, 3,315 lines) | used, apart from 35 unreached declarations of the generated port. It is a copy of `ZeroJoinHigh*` for another structure: cleanup 1. Lake 12–22 s per file. |
| X323's 13 `IsoFixed*` beside M318's files | used, 3 unreached. Five files are 54–96 % copies of 34's `ZeroJoinFixed*`, not of M318's: cleanup 1. |
| X315's old derivation chain in 13 | fully used and needed; 1,415 s since X315 |
| Cauchy–Kovalevskaya library and witness collars (M312–M315, M324, M325, M327) | outside the top closure (B4.4 witnesses only); `CircularVacuum*` and `CircularVacuumOne*` are 34–82 % parallel (cleanup 4) |

## Evidence

**The census** ([census_body.lean](census_body.lean), [make_census.py](make_census.py), [run_census.sh](run_census.sh)):
- One Lean process imports every module of the verified build of 33884030. It reads them through `LEAN_PATH`; nothing
  there is written or built.
- For every project constant it writes:
  - the module;
  - kind and flags: instance, projection, simp, rfl, meta;
  - the declaration range;
  - reachability from four root sets: the top roots, all 68 statement proofs, all 68 witness proofs, and
    `QS/Tests/`;
  - the keys k0, k1 and k2;
  - a definition hash;
  - the number of allocated term objects.
- It also writes the direct imports and the module-level use edges among reached constants.
- It ran as job 33917256: mit_normal, 4 cores, 13 min, 15.2 GB. The stripped log is
  [cluster_out/main3_33917256.txt](cluster_out/main3_33917256.txt).
- It found 145,201 constants, of which the top roots reach 107,793.
- The raw output is regenerable and stays on the cluster, `out/ORCH/census/main3/census/`, not in git:

  | file | sha256 |
  |---|---|
  | consts.tsv | `0cc2f46e1e5883a05068f6b9d9a5bc7fabb0e9694f7cba49d9c909f1d122fbb6` |
  | sizes.tsv | `626f110d21edce7dc22639e270ed840388bca81d202edc79075d0cc9359ddc9a` |
  | imports.tsv | `c7c50ff5dcd7776d4f9c00635b77edbbb5c314ab1b2063504a63b9f57ea085eb` |
  | use_edges.tsv | `2e5de73d5762c265006232df993d9eea70fd4aa3dd0a5a6b5a524d7f5bb7db44` |

**The workstation part.** Run `bash rounds/R25/lean_redundancy_census/run_local.sh <dir with the four files>`. It
runs, in order:
- [costs.py](costs.py) → [module_costs.txt](module_costs.txt). Its inputs are M273, X315 and
  [ref_build_times.txt](ref_build_times.txt), the `Built` lines of 33884030's build log.
- [text_overlap.py](text_overlap.py) → [text_overlap.txt](text_overlap.txt).
- [analyze_census.py](analyze_census.py) → [modules.txt](modules.txt), [unused_decls.txt](unused_decls.txt),
  [duplicates.txt](duplicates.txt) and [summary.txt](summary.txt).
- [mentions.py](mentions.py), which adds the `mentioned` column.
- [dup_report.py](dup_report.py) → [dup_classes.txt](dup_classes.txt) and [copy_families.txt](copy_families.txt).

The tables are tab-separated text.

**Limits.**
- **Proof-term use misses some uses.** It cannot see what only elaboration needs:
  - rfl lemmas that `simp` or `dsimp` applies;
  - definitions named in `unfold`;
  - notation and tactics.

  The `mentioned` column separates those candidates (`tactic`). Deleting any declaration still needs the usual cached
  check.
- **Repeated auxiliary constants.** Lean stores some auxiliary constants, mostly `eq_1` lemmas (633 names), in every
  module that needs them. They do not make a module count as used. The census charged them to one module, so 455
  impossible use edges were dropped (`summary.txt`).
- **Costs are a mix.** M273's figures predate this round, records stand in for the giants, and Lake times of a
  16-job build include imports. No module was rebuilt or remeasured here. The verdict does not depend on these
  figures: the heavy modules contain nothing to remove.
- **Copies are a lower bound.** The text overlap counts identical lines only, so ports with renamed identifiers are
  under-counted.
