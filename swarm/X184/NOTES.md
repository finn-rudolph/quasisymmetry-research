STATUS 13:22 | now: serial pressure check | since last: 36–38 compiled and tested | next: inspect axioms, finish report

- Worktree X184, pressure only. English in 26e3329 with source link
  refined in 5402f7d. Lean and register in 8faf92f, interface tests in
  a2a1196. The tests, targeted builds and interfaces.py --files passed.
- Use the HasCoreData prefix of 06. At 36 take density on some initial
  open label interval. At 37–38 flat rotation is given, hence L is the
  oriented normal. Check one point for 37 and the whole circle for 38.
  Both conclude equality on an open neighborhood. Shrinking gives the
  saturated tube in 40. Details in lean-pressure/scratch/X184-report.md
  pending the final axiom check.
- Witness 36 reuses 05. For 37–38 the two rank-one chart pairs of M214
  still need M228. The Hessian checks and the definite case are isolated.
- At 4 GB the default parallel build hit the cap in two earlier modules,
  PressureQuarticStagePvL and PressureQuarticStagePuL. Retrying check.sh
  since 13:21 with LEAN_NUM_THREADS=1. Logs under lean-pressure/scratch/
  (X184-check-serial.log) and lean-pressure/.lake/check/build.log. No
  additional concurrent Lean runs. Deadline 17:54 EST.
- Commit lane files with Git directly. The sandbox mounts the real index
  read-only for the sync wrapper. Check the actual index then run
  swarm/sw sync X184 with a scratch copy of that clean index.
