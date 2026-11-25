Last updated 2026-11-25 08:49 by M91 (Claude Opus 5.5)

# M91 notes: the msolve master suite

Status (08:49): master built locally; qslib.msolve resolution + registry written; suite module, data generator,
tests, README, driver edits written; full data generation running (`scratch/make_suite.log`), then first suite run. Started 08:15; reading done (LANE, COMMON, MISSION, K39/K40/K81/K85, qslib README msolve sections,
M84 result/REVIEW/pitfalls_master.py, M90 REVIEW, test_msolve_live.py, M61 result/NOTES, R11 IDEAS, bulletin).

## Facts gathered

- Workstation: msolve 0.11.0 at /usr/bin/msolve (sha256 d46d1e03...); CPU 13th Gen Intel Core i9-13900H; no gmp /
  mpfr / flint headers, no autoconf/automake/libtool (08:21): the local master build waits for the user's install.
- Master commit: 0ae16f24d3c6ef2457448e39f2de33a5ac1d6b72 (v0.11.0-206-g0ae16f2), `swarm/M84/runs/build_master.txt`.
- Cluster builds: ~/opt/msolve-master-{v3,spr,znver4}; driver picks by CPU (`swarm/M84/cluster/with_master.sh`).
  Node types seen: v3 = node1922 (EPYC 7513), node1375-1398 (Xeon Gold 6230); spr = node5001 (Platinum 8580),
  node4504, node3600 (8562Y+), node5203 (Xeon 6767P); znver4 = login node (EPYC 9734), no compute node yet.
- Known non-unit controls (M61 `runs/log_ctrl*`): chart AN stage-9 rows at (3,5) vdim 338 (and 5408, 6760, 1352 with
  Kummer weights), 0.2-1 s; chart B stage-9 on g0 = 6 vdim 1124 (33 s, 4 thr) / 8992 with (a2v,a3v,nr3)=2 (7 s).
  pcross stage 9 at points vdim 338, stage 10 unit (`runs/pts61_65521.txt`); generators `swarm/M61/chart61.py`,
  `pts61.py`, `qslib.engines.axis`.
- Process slip: one read-only `git ls-remote` on the msolve GitHub URL (08:21) to test the network; from now on the
  source comes as the commit tarball (no git commands, LANE.md item 1).

## Plan

1. `qslib/msolve_suite.py` (+ `suite` subcommand of `python -m qslib.msolve`, pytest wrapper skipped without a
   master binary), data in `qslib/data/msolve_suite/` (inputs + expected answers, pinned by sha256).
2. Cases: pipeline inputs (M61 controls, pcross at points, chart units at points, Kummer, zt), generated (planted
   points incl. single-point overdetermined systems, multiplicities, shape-position point sets, positive-dimensional,
   random dense Bezout, random overdetermined units), expected answers by Singular (independent engine) + structure.
3. Options: -g 2/-g 1, -m 300 and a tiny cap, -l 2/44, -t 1/4 and repeat, -e with --elim-drl 0 and default, -P 1,
   primes 65521 65519 32003 + small + large.
4. Parser pins: the PITFALLS table with the master column of `swarm/M84/runs/pitfalls_master.txt`.
5. Local master build (when headers exist), cluster request for the three builds, pass table, result.md.

## Brief updates from the orchestrator (08:3x, recorded verbatim in substance)

1. The user installed gmp-devel, mpfr-devel, flint-devel, autoconf, automake, libtool: build master 0ae16f24
   locally into ~/opt/msolve-master-ws as the brief says.
2. Scope added (the user's decision, `rules/CLUSTER.md` as of commit 8ecd212): master is the build for EVERY run;
   the tooling must enforce it, fail-closed on the suite:
   - the suite records a pass per binary (sha256 + build name, CPU model, commit, date) in a small registry file in
     qslib (committed with the diff);
   - `qslib.msolve` default executable resolution (run_msolve, CLI) picks the master build for this machine
     (workstation ~/opt/msolve-master-ws; cluster ~/opt/msolve-master-<cpu>, same CPU detection as the drivers) and
     refuses a master binary whose sha256 has no pass in the registry (clear error: how to run the suite). 0.11.0
     stays available explicitly (`--msolve` / `executable=`), not as default;
   - drivers that pick a build: `qslib/cluster/gen_solve.sh`, `swarm/ORCH/cluster/msolve_job.sbatch` (and other
     drivers in `swarm/ORCH/cluster/` calling msolve), `swarm/M84/cluster/msolve_ckpt.sbatch` (MSOLVE_VER default),
     `swarm/M84/cluster/with_master.sh`: edit in the working tree only (uncommitted; referee reviews, orchestrator
     commits and pulls between jobs); minimal; keep provenance lines (build + binary in every log header);
   - the cluster request runs the suite per CPU type with the new tooling; its passes go into the registry (say what
     to copy back);
   - check whether "msolve 0.11 `-S` does not saturate (K44)" holds for master: one line in result.md.
   I may write in `swarm/ORCH/cluster/`, `swarm/M84/cluster/`, `qslib/` (uncommitted). Time budget unchanged.

## Done

- 08:29 Local master build: `swarm/M91/build_master_ws.sh` -> `~/opt/msolve-master-ws` (tarball sha256 8403ca3c...,
  binary sha256 fec8226f..., -march=native = avx2, gcc 16.2.1, system flint 3.4, gmp, mpfr; 83 s). Log
  `runs/build_master_ws.txt`. Both builds link libneogb.so.4 (the F4 code): 0.11.0's /usr/bin/msolve (284 KB) loads
  /lib64/libneogb.so.4 (package msolve-libs 0.11.0), master's loads its own via RUNPATH. So the registry key is a
  FINGERPRINT of binary + libneogb/libmsolve/flint/gmp/mpfr as ldd resolves them (an LD_LIBRARY_PATH or a dnf update
  could swap the library under an unchanged binary).
- K44 on master (workstation build): identical to 0.11.0 on the K44 examples: at 65521 and 32003 `-S` refuses ("prime
  field of too low characteristic"); at 1073741827 and 2147483629 (xy; x) -> (xy) and (x^2 - x, y; x) -> (y, x^2 - x)
  (unsaturated, exit 0), while (xy - x, xz - 2x; x) -> (z - 2, y - 1) (saturated). So K44 holds for master, and -S is
  not even consistently wrong: never rely on it. Files scratch/s_*.ms (regenerable, one-liners in this note).
- Parser rows not run by M84, on master: exponent >= 65536 (read mod 65536), composite characteristic (computed),
  later coefficient in [2^31, 2^63) (read correctly): all as 0.11.0. Pinned in `qslib/tests/msolve_cases.py`
  (EXTRA_PITFALLS), with MASTER_PITFALLS = M84's master column.
- M61's control inputs regenerate hash-identically with chart61.py (338 2b2093f9, 5408 fdff3e25, 1124 bb946849,
  8992 13ab990e); pcross at (5203,17306): L9 nr2 b9a264e0 (vdim 338), L10 nr2 215c2fb8 (unit) = M61's pts61 log.
- Code (uncommitted, for the referee): `qslib/msolve.py` (BuildError, cpu_type, master_candidates, build_identity,
  suite_pass(es), default_executable, admit; run_msolve(executable=None default, require_pass); CLI which/suite;
  version/run default to the master build), `qslib/msolve_suite.py` (the suite), `qslib/tests/msolve_cases.py`
  (MASTER_PITFALLS, PINNED_ANSWERS, EXTRA_PITFALLS), `swarm/M91/make_suite.py` -> `qslib/data/msolve_suite/`.
- 08:42-08:47 Drivers edited in the working tree (uncommitted): `swarm/ORCH/cluster/{shell_job,python_job,msolve_job}.sbatch`,
  `swarm/M84/cluster/{msolve_ckpt.sbatch,with_master.sh}`, `qslib/cluster/gen_solve.sh` (-M EXE; exit 1 before the
  generator if no admitted build). All resolve the build with `python -m qslib.msolve which`. Exit 5 = no admitted
  build (msolve_job, msolve_ckpt, with_master). Cluster job script `swarm/M91/cluster/suite_job.sh <type> <outdir>`.
- Tests: `qslib/tests/test_msolve_suite.py` (new), `test_msolve_live.py` and `test_cluster_driver.py` adapted (pitfall
  tests on the explicit 0.11.0; stand-ins with require_pass=False or a temporary registry).

## Next steps

1. When the generator ends: run the suite (`swarm/sw run M91 -m qslib.msolve suite --log ...`), time it, fix, then
   `--record`; then the full qslib tests.
2. Cluster request SUITE (three node types), pause.
