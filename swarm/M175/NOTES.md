STATUS 18:07 | MEMORY: none open (`lean/check.sh` PASS at 2 GB, 18:06, with the built modules the orchestrator copied in; `QS.Proofs.CertA1` alone was killed at 2 GB here at 17:47) | now: done; final commit and sync | since last: `GenuineRows_witness_levels` proved, `GenuineRows_witness` proved from `ProfileRelation`; `swarm/M175/check/chart_check.py` passes (P' = D(P) and the four rows at random exact jets); `QS/Tests/Levels.lean`; `swarm/M175/result.md` | next: nothing

# M175 notes (track H statements)

Worktree `~/Code/mhd_wt/M175`, cores 12-15 (`SW_CORES=12-15`: the worktree has no `swarm/.state/M175.cores`), `SW_MEM_GB=2`.
Time limit 21:20.

- Building several targets at once with 4 cores is killed at 2 GB (each Lean process maps about 1.3 GB of imports);
  `LEAN_NUM_THREADS=1` makes lake build one module at a time: every file of this lane builds (peak 1.37 GB).
- `#guard` on data in a `module` file needs `meta import` of the data file next to `import` (the generator writes both).
- 17:45 `lean/check.sh` under 2 GB, one thread: steps 1 (register, 92 rows) and 2 (forbidden constructs, 0 hits)
  pass; step 3 (full build) killed for memory. The worktree had no build of `QS/Proofs/`; the modules are being built
  one at a time to find the one over 2 GB.

- 17:51 `lean/check.sh` PASS under 2 GB (`LEAN_NUM_THREADS=1 SW_CORES=12-15 SW_MEM_GB=2 swarm/sw lean M175 lean/check.sh`), with the
  built modules of the main checkout copied in by the orchestrator. Before the copy: `QS.Proofs.CertA1` alone, one
  thread, was killed for memory at 2 GB (17:47).
- 17:53 convention check: `swarm/sw run M175 swarm/M175/check/convention_check.py` (30 s), log in
  `swarm/M175/check/convention_check.log`. Found on the way: with the lower levels in force the stored rows are the
  fibre coefficients themselves (H03 = R_03, W11 = S_11, H22 = R_22, W12 = S_12, W21 = S_21 on the perturbed
  profiles; C3 = K Kbar R_11).

- 18:00 `swarm/sw run M175 swarm/M175/check/chart_check.py` (12 s) passes: at jets with C3 = W11 = 0 and (L2),
  P' = D(P) in all seven components, and R0 = 6 K^-3 H03, R1 = -i K^-1 W12, R2 = -i K W21, R3 = K^-4 H04.
- 18:06 `lean/check.sh` PASS (2442 declarations; `GenuineRows_witness_levels.proof` proved,
  `GenuineRows_witness.proof` sorry: QS.ProfileRelation).
