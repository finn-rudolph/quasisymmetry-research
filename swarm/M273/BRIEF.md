# M273: a cost map of the formal pressure proof

**Rules:** `rules/LANE.md` (in the repository; write only in `swarm/M273/`). This lane edits no Lean source.

## The problem

The formal proof of the pressure theorem in `lean-pressure/` is verified and merged: the joint audit
33707756 of `621db2e` proved all 44 frozen statements and 44 witnesses with the standard axioms only, and
`lean-pressure/` on `swarm` is that tree unchanged. Round 25 wants a conceptually simpler proof and a faster,
lighter build ([aim](../../rounds/R25/aim.md)). Its next lanes are fresh proofs of the costliest branches
(one lane per branch) and one build-speed lane. They need a map of where the cost is.

For each companion statement ([diagram](../../lean-pressure/DEPENDENCIES.md),
[register of the 44](../../rounds/R24/formalization/companions.md)) and each calculation family
([index](../../lean-pressure/CALCULATIONS.md)):
- what it proves and where it is used (its consumers);
- its build time (elapsed and CPU) and peak memory, per module where it matters, with provenance;
- the simplification attempts so far, and where and why they stalled;
- the most promising cuts: conceptual (a shorter argument, a different route, a weaker statement that still serves
  every consumer) or for build time and memory (structure, slow checks, critical path).

The number of lines does not matter. Build time, peak memory and conceptual weight do. Spend depth in proportion
to cost: most companions are cheap and need a line or two.

## What is known

**The user's decisions for R25** ([aim](../../rounds/R25/aim.md)): only `QS.PressureRigidity` and its witness stay
frozen; the 43 other companion statements may be replaced, merged or dropped; restructuring and discarding code are
allowed; calculations stay in `QS/Data/`, applications in `QS/Proofs/`. The extension of X186 (fact `fc0f10e6`)
becomes a new theorem `QS.Rigidity` beside it (being stated by M274); its proof need not go through
`QS.PressureRigidity`. X186's route applies the pressure theorem ([9bf982ee]) to an inner solid and continues the
rotation across tori of constant strength. Only the standard axioms are allowed: no `native_decide` or other
trust in compiled code (`lean/check.py`, forbidden constructs). Standing guidance on large calculations, memory
(about 256 GB triggers a quick assessment, not a limit) and how to compare timings:
[pressure guide](../../lean-pressure/README.md#large-calculations).

**The tree.** 4,310 modules: `Proofs` 2,097, `Lib` 1,827, `Data` 211 (225 of the 245 MB of source), `Defs` 48,
`Statements` 88, `Tests` 39. 3,991 lie in the import closure of `QS.Proofs.PressureRigidity`; witnesses add 241;
39 non-test modules are used by no proof or witness. `QS.X.proof` lives in `QS/Proofs/X.lean`.

**What the records hold** (first test, [scripts and output](brief/first_test.txt)):
- Every check so far ran a plain `lake build` (`lean/check.py`) or a per-target `lake build` under
  `/usr/bin/time` (`swarm/ORCH/cluster/pressure_merged.sh`). Such a build lists a module with its time only when
  the module prints messages (the cold build 33058341 lists 17 of about 7,000 jobs). The stripped logs in
  `rounds/R24/cluster_out/` and `rounds/pressure-verification/cluster_out/` time 483 of the 4,310 current modules;
  the job registers (`rounds/R24/JOBS.md`, `rounds/pressure-verification/JOBS.md`, 290 `OUT` rows) name about a
  dozen more in free text.
- These times come from many jobs, revisions, nodes and core counts. Inside parallel builds they are inflated: the
  same module `ActiveClockFieldInfinity` is logged at 6.3, 7.0, 16 and 104 s.
- Recorded total about 167,000 s (46 h); the 20 slowest modules make 94 % of it. The transverse raw rows and
  pole data of 13 dominate: `TransverseInvRawNormal` 45,354 s, `SignedForms` 13,963 s, `Pole` 13,182 s,
  `RawR43` 11,310 s, `ScaledRows` 10,058 s, `RawArea` 9,012 s, `Isotropic` 8,497 s. Next: `PlaceMixtureJCheck`
  (21) 11,146 s, `ClockOrdinaryPoleDivergentCheck` (25) 8,155–8,417 s, `ClockZeroPlaceSlowChecks` (25) 2,920 s.
- The chain `RawNormal → RawArea → RawR43 → N → SignedForms` is 82,000 s (23 h) of recorded time in sequence: a
  lower bound for a cold build however many cores it has. `RawArea` uses `RawNormal`'s `val_N` lemmas, so the chain
  is at least partly genuine.
- By imports, 20 (`ParticularAlgebraicity`) pulls in the same raw rows of 13
  (`AlgSecondarySection → TransverseCenter… → TransverseInvCorrect → TransverseInvN`). Whether its proof uses them
  is open: import closure overstates use. The [dependency audit](../../lean-pressure/DEPENDENCIES.md) says to follow
  constants in proof terms (`lean/check.py` uses `getUsedConstantsAsSet`).
- Untimed: most of 23's data (`QuarticRigidityHalfSplit{OUTU,OUTV,Wind,Binormal}`, `HalfY5`, about 95 MB),
  `AlgStarMixed` (24 MB, 13 and 20), the `PressureQuartic*` data. Source size is no proxy: `ClockDiskInputShape`
  (49 MB) took 339 s, `TransverseInvRawNormal` (0.66 MB) 12.6 h.
- Memory is recorded per job (Slurm batch peak, or the largest process of one `lake build`), never per module of the
  merged tree. R24 attempts reached 1.3 TB (out of memory) on routes later replaced. The final audit peaked at
  196 GB on 8 cores in its failed first run and at 51.9 GB on 16 cores in the incremental rerun.
- No cold build of the merged tree exists: the audit was incremental on a cache stitched from ten donor builds
  (`swarm/ORCH/cluster/pressure_join.py`). The verified complete build is `run-33707756-0` on the cluster's pool
  (`swarm/ORCH/WORKING_MEM.md`: the build to keep). Its compiled modules match this tree, so each module can be
  re-elaborated on its own from it.

**Simplification attempts so far.** The R24 [timing review](../../rounds/R24/formalization/check_times.md) (31
authors, checks over 15 min; X310's trials: one deletion kept, no elapsed gain). The
[benchmarks](../../rounds/R24/formalization/benchmarks.md) (M193, M200, M209, M213, M220: clearing denominators,
selected coefficients, splits against memory). [X250](../X250/REVIEW.md): five mathematical shortcuts ACCEPTED with
scopes (13/20/27, 20, 42, 28, 23), with what each still needs to reach its caller. X261 grouped 13's calculations and
retired 290 modules ([result](../X261/result.md)). The other integrated lanes are listed in the
[pressure verification log](../../rounds/pressure-verification/LANES.md); their `result.md` and `REVIEW.md` hold the
rest.

## What is wanted

`swarm/M273/cost_map.md`, with a module-level table beside it (`.json` or `.txt`: module, home companion and family,
elapsed, CPU, peak RSS, provenance) and the scripts that produce it. Then a short ranked list:
- branches that merit a fresh-proof lane, each with the interface a replacement must deliver to its consumers, where
  the cost sits, and what earlier attempts showed;
- targets for the build-speed lane: the slowest checks, the critical path, the memory peaks, and imports that
  serialize the build or pull heavy modules into branches that do not use them.

Note for each costly branch whether X186's route to `QS.Rigidity` needs it too.

The records alone cannot rank the untimed modules, so the map probably needs one uniform measurement of the merged
tree on the cluster. It must separate the check from import loading and queue time, elapsed from CPU (Lean
elaborates in parallel within a module), and one module's peak from overlapping processes. Records of the slowest
modules from dedicated runs may stand where re-measuring costs more than it tells; say which.

**If it works:** R25 aims its few fresh-proof lanes where the build time, memory and conceptual weight actually sit;
the first test suggests one branch (13's transverse rows) carries most of the time. Cost can still hide in what a
build does not measure: the generators in `gen/`, an independent kernel replay (kernel time is paid again there),
and the new parts `QS.Rigidity` adds.

**If it fails** (no uniform measurement in time, or no clear concentration): a map from the records with every gap
named, and the measurement that would close it.

## Setup

Opus xhigh, cores 0-3, 2 GB, in the repository, 4 h. The lane has the cluster (`rules/LANE.md`, Cluster; a pause for
the cluster does not count toward the 4 h). No Lean builds on the workstation: 2 GB does not hold them, and the local
`lean-pressure/.lake` is a stale partial build. State the expected core-hours, elapsed time and peak memory in each cluster request;
the build `run-33707756-0` is the cache to measure from.

## Reading

- [R25 aim](../../rounds/R25/aim.md); [pressure guide](../../lean-pressure/README.md);
  [DEPENDENCIES](../../lean-pressure/DEPENDENCIES.md); [CALCULATIONS](../../lean-pressure/CALCULATIONS.md);
  [companions](../../rounds/R24/formalization/companions.md); `lean-pressure/statements/X.md` for a statement.
- [Timing review](../../rounds/R24/formalization/check_times.md), [benchmarks](../../rounds/R24/formalization/benchmarks.md),
  [X250 review](../X250/REVIEW.md) (verdict table).
- The job registers and logs named above: search them, do not read them through.
- [First test](brief/first_test.txt) and its scripts in `brief/`.
