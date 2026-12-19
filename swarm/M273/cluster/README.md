# M273 cluster requests: a uniform per-module measurement of the pressure tree

Both requests re-elaborate modules of `lean-pressure` **one process per module** from the verified complete build
`run-33707756-0` (`../out/ORCH/checkX261/run-33707756-0/project/lean-pressure`, the build WORKING_MEM keeps for
M273). The cache is only read: its oleans are imported and each module's own outputs go to a private work
directory (`../out/M273/<request>/work`, emptied after every module). Nothing in `run-33707756-0` is written.
The job script checks the audit's pass lines first, as `pressure_merged.sh` does.

Per module, [measure.py](measure.py) runs exactly Lake's build step (`lean <src> -o -i -c` with the lakefile's
`autoImplicit=false relaxedAutoImplicit=false`, `LEAN_PATH` of the cache and its packages), pinned to its own
CPUs, with `LEAN_NUM_THREADS` = those CPUs, plus `--profile -Dprofiler.threshold=2000` (the flags Mathlib's own
build benchmark adds, `scripts/bench/build/fake-root/bin/lean` of the pinned Mathlib). It records:
- elapsed (monotonic clock), user and system CPU and peak RSS from `wait4` (the data GNU time prints), and the
  peak anonymous RSS sampled from `/proc` (the private memory elaboration allocates; RSS also counts mapped oleans);
- Lean's cumulative profile: import, elaboration, type checking (kernel), compilation, tactic execution, ...;
  and every declaration over 2 s;
- the same for an **import-only** process (the module's header alone): the cost of loading imports, which the
  main process's figures include;
- whether the olean it writes is byte-identical to the cache's (evidence that the invocation is Lake's);
- the sha256 of the source, which must equal the task list's (the tree on `swarm` at this checkout).

Workers are pinned to **distinct physical cores** (one hyperthread per core; the other thread stays idle), since
allocations here can contain both threads of a core (the `PIN WARNING` in 33707756). Please submit with
`--hint=nomultithread` (whole cores); the core counts below are physical cores.

Each module's result is one JSON file written atomically, so a preempted or timed-out job is simply rerun with the
same command and skips finished modules. The script ends with `summarize.py` (totals, slowest, largest peaks) and
one tarball. Workstation test: the whole job script ran on a simulated layout with a stand-in `lean` (no Lean
here: the brief forbids builds on the workstation and the sandbox has no toolchain); the smoke step below is the
first test with Lean, and it stops the job (exit 3) with the error if the invocation fails.

## main

From the repository root (checkout containing `swarm/M273/cluster`), conda env `qs`:

```bash
bash swarm/M273/cluster/measure_job.sh main
```

1. Smoke test: three small modules ([tasks_smoke.txt](tasks_smoke.txt)), one at a time. All must end `ok` with a
   profile, else exit 3 with their output.
2. The 4,296 modules of [tasks_main.txt](tasks_main.txt) (all but the 15 giants), 8 workers x 4 threads on 32
   CPUs, longest recorded first; 2 h limit per process (a module stopped there is recorded as a lower bound,
   status `timeout`). New modules wait while the running ones hold more than 60 % of the job memory.
3. Calibration: 16 modules of 10 to 400 s again, two at a time on the otherwise idle node, with and without
   `--profile`: the slowdown from 8 concurrent workers and the profiler's own overhead.

**Resources:** 32 cores, 384 GB, 12:00:00, preemptible is fine (resumable). **Expected:** 4 to 6 h elapsed
(about 190 core-hours reserved; the non-giant part of the tree built in about 2 h 42 min on 16 cores in
33577967 attempt 2, plus one import load per process); job peak below 150 GB (the 16-core builds of the whole
tree peaked at 67 to 72 GB; eight modules run at once here).

**Answers.**
- Smoke passes, oleans identical: the figures are Lake's own build step, uniform across the tree.
- Smoke passes, oleans differ: the elaboration is measured, but Lake passes something more (its `--setup` file);
  the lane says so and the numbers stand with that caveat.
- Smoke fails: return its output; the lane fixes the invocation.
- Main: the module table (elapsed, CPU, peak, import share, kernel share) for 4,296 modules, including the
  untimed data of 23, `AlgStarMixed` and the pressure-quartic data. Any `timeout` row is a module over 2 h that
  the records missed: the lane adds it to `giants`.

**Return:** `../out/M273/main/M273_main.tgz` (per-module JSON, `modules/summary.tsv`, smoke, calibration, run
and memory logs) and the Slurm log.

## giants

```bash
bash swarm/M273/cluster/measure_job.sh giants
```

The 15 modules of [tasks_giants.txt](tasks_giants.txt) whose recorded time is at least 2,000 s (13's transverse
rows and pole data, `PlaceMixtureJCheck`, `ClockOrdinaryPoleDivergentCheck`, `ClockZeroPlaceSlowChecks`; records
152,383 s in all), 4 workers x 8 threads, longest first, 20 h limit per process.

**Resources:** 32 cores, 512 GB, 24:00:00. A **non-preemptible** partition if its queue allows: the first module
(`TransverseInvRawNormal`, 45,354 s recorded at 8 cores) must run 12.6 h without interruption. On a preemptible
partition it resumes but restarts the module in flight. **Expected:** 13 to 16 h elapsed, about 500 core-hours
reserved; peak below 300 GB (four at once; the 8-core build of the raw-row chain peaked at 92 GB in 33398643).

**Why, given the records:** the records hold these modules' elapsed times from targeted builds (they stand in the
map), but not their CPU, their own peak memory, or where the time goes (tactic or kernel; which declarations).
That split decides what a build-speed lane can do with them, and kernel time is paid again in any replay.
Lower priority than `main`; the map does not wait for it.

**Answers.** Per module: elapsed at 8 threads against the record (same order expected), CPU / elapsed (how much
more cores help), peak RSS, the profile split and the slowest declarations.

**Return:** `../out/M273/giants/M273_giants.tgz` and the Slurm log.
