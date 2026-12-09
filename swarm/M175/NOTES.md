STATUS 17:48 | MEMORY: `lean/check.sh` step 3 (the full `lake build` of every file under QS/, other lanes' proof files included) is killed at 2 GB, with one Lean thread; steps 1 and 2 pass, every file of M175 builds under 2 GB (peak 1.4 GB); finding which module is over 2 GB (expected `QS/Proofs/CertA1.lean`, 4.0 GB by `swarm/M169/result.md`) | now: convention check by computation (the 13 rows and the multipole relations on exact Killing fields), then the witness proofs | since last: generator `lean/gen/jet_rows.py`, 7 data files (15357 terms), `QS/Tests/JetRows.lean`, `QS/Defs/Tube.lean`, `QS/Defs/Levels.lean`, 13 statement files with `sorry` stubs, 22 register rows; all built; committed 3755612 | next: result.md

# M175 notes (track H statements)

Worktree `~/Code/mhd_wt/M175`, cores 12-15 (`SW_CORES=12-15`: the worktree has no `swarm/.state/M175.cores`), `SW_MEM_GB=2`.
Time limit 21:20.

- Building several targets at once with 4 cores is killed at 2 GB (each Lean process maps about 1.3 GB of imports);
  `LEAN_NUM_THREADS=1` makes lake build one module at a time: every file of this lane builds (peak 1.37 GB).
- `#guard` on data in a `module` file needs `meta import` of the data file next to `import` (the generator writes both).
- 17:45 `lean/check.sh` under 2 GB, one thread: steps 1 (register, 92 rows) and 2 (forbidden constructs, 0 hits)
  pass; step 3 (full build) killed for memory. The worktree had no build of `QS/Proofs/`; the modules are being built
  one at a time to find the one over 2 GB.
