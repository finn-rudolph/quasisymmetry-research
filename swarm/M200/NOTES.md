STATUS 04:41 | now: new layout builds (e26d302), controls pass; next measurement + export comparison | since last: generator refactor (rowlift_cert.py + rowlift_laurent.py), Mult/Lau split, M193 per-row files removed | next: exports, six checkers, timings vs ac420cd copy
# M200 notes

Brief: swarm/M200/BRIEF.md. Baseline revision: ac420cd (M193 merged; lean-pressure identical to HEAD at start).

- Baseline copy: `lean-pressure/scratch/M200_base/` = `git archive ac420cd lean-pressure`, its `.lake/build` a reflink copy
  of the worktree's build (up to date, `lake -d scratch/M200_base build --no-build` OK), packages/toolchain symlinked.
  Build/measure there with `swarm/sw lean-pressure M200 lake -d scratch/M200_base ...`.
- Env-var prefixes on commands (`LEAN_NUM_THREADS=1 swarm/sw ...`, `/usr/bin/time swarm/sw ...`) are refused by the
  permission mode; build module by module instead (one Lean process at a time; the session's cgroup is 4 GiB).
- New layout: `QS/Data/RowLiftMult{C,M,N}` (multipliers only), `RowLiftLau{C,M,N}` (shifts, spec), `QS/Lib/RowLiftRow{C,M,N}`
  (sumL_R, row_R, row_R_model). Route per row in `gen/rowlift_cert.py` ROUTE; `--route=C:guarded` emits M190's form.
