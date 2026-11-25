Last updated 2026-11-25 13:52 by the referee of M91 (Claude Opus 5.5)

# Review of M91: the msolve master suite, and master as the fail-closed default

Read: `MISSION.md` (items 1-8), `result.md`, `NOTES.md`, `runs/`, `cluster/`; the whole uncommitted diff (`git diff`
and the untracked `qslib/msolve_suite.py`, `qslib/data/msolve_suite/`, `qslib/msolve_passes.jsonl`,
`qslib/tests/test_msolve_suite.py`); `rounds/R11/JOBS.md` (M91/SUITE, M88/W11H3L, W11H3T and the running jobs),
`rounds/R11/cluster_out/M91_SUITE/`, `M88_W11H3T/`, `M88_W11H3L/`; K39, K44, K81, K82, K87; fact cf2727dc. On the
cluster (read-only): `squeue`, the checkpoint directory of M77/Q2PLANE 65521, the RPATH of the eight builds, the
login environment. Every computation ran through `swarm/sw run M91` on cores 12-15.

## What I reran (scripts and logs in `review/`)

| What | Command | Time | Result |
|---|---|---|---|
| the suite, ws build | `SW_MEM_GB=2 swarm/sw run M91 -m qslib.msolve suite --log ...` | 72 s | PASS, 779 checks, fingerprint a67c0a6b = registry (`review/suite_rerun.txt`) |
| fault injection, the whole suite | `... suite --test swarm/M91/review/fault_msolve.py` | 75 s | FAIL, 25 failures, all in the nine injected cases, each named (`review/suite_fault.txt`) |
| the drivers, as on the cluster | `swarm/sw run M91 swarm/M91/review/drivers_test.py` | 15 s | 11 scenarios pass (`review/drivers_test.txt`) |
| K44 on master | `swarm/sw run M91 swarm/M91/review/k44_master.py` | 2 s | as M91 says, both builds (`review/k44_master.txt`) |
| `0.11.0` with a swapped libneogb | `LD_LIBRARY_PATH=~/opt/msolve-master-ws/lib python -m qslib.msolve which --msolve /usr/bin/msolve` | 1 s | admitted (Errors 2) |
| qslib tests | `MALLOC_ARENA_MAX=2 swarm/sw run M91 -m pytest -q qslib/tests` | 323-324 s | 337 passed, with the driver fixes and again after all fixes (`review/pytest_full.txt`) |
| registry | fingerprints recomputed from each line's sha256 and libraries; cluster records against the logs' PASS-RECORD lines | - | all four recompute; the three cluster lines equal their logs and `passes_cluster.jsonl` |

The fault injection (`review/fault_msolve.py`, a wrapper that runs the ws build and then rewrites chosen answers
silently, with well-formed output and the header's length fixed): F1 the near-unit ptk1 (one zero left) answered `[1]`
under `-l 44`; F2 one coefficient of the vdim-338 pipeline basis (m61_an9_35) off by one; F3 the second of the two
`-t 4` runs of bez_2223 off by one (nondeterminism); F4 `-e 3` with master's default `--elim-drl` (not with `0`) with
one basis element dropped; F5 a monomial dropped from a positive-dimensional leading ideal (pcross L9 base); F6 `-g 1`
at 2147483629 answered `[1]`; F7 a parser pin changed (like-terms refused); F8 `-P 1` with guards answered "no
solution"; F9 over Q one coefficient off. Each was caught by the checks meant for it (basis = known, test =
reference, vdim, known zeros, elimination ideal, the solve-mode summary, the pin), and only these cases failed.

## Verdicts

1. **The suite catches a wrong master build of the kinds that matter here** (brief items 1-5). ACCEPTED (as a tool;
   evidence: numerical facts about runs). 46 inputs pinned by sha256, 36 not the unit ideal (single planted points in
   overdetermined systems, near-units with one zero left, guards, fat points, Bezout systems, positive-dimensional
   ideals, M61's controls with vdim 338 / 5408 / 6760 / 1352 / 8992, pcross at a point); known answers from Singular,
   the construction or the lanes' counts, never from 0.11.0 (the 8992 control: vdim only). Whole reduced bases are
   compared exactly after making each element monic and sorting (`canonical_basis`; a reduced basis is unique, so this
   is the right normalisation), plus leading ideals, vdim, known zeros, the elimination ideal for `-e`, and for solve
   mode dimension, degree, distinct solutions, orbit degrees and rational points (the parametrisation itself is not
   canonical and is not compared). 15 profiles: `-g 2`, `-g 1`, `-l 44`, `-m 300`, `-m 3`, `-t 4` twice, `-e k` with
   both `--elim-drl 0` and master's default, solve, `-P 1`; primes 65521, 65519, 32003, 251, 2147483629 and Q. 41
   parser pins on both builds. My rerun and the nine faults above. Limits (also `result.md` Sec. 6): small inputs only
   (largest run 15 s, 183 MB), at most 4 threads (production runs use 16-32, and master's parallel symbolic
   preprocessing is its newest code: I77), the pipeline cases at 65521 only, `-P 1` not at the 31-bit prime (U33). The
   lane's own fault test (`test_the_suite_fails_on_a_wrong_build`) injects one fault on one case; it is a regression
   test, not the power check, which is this review's.
2. **Pass table: the ws, v3, spr and znver4 builds pass** (brief items 6-7). ACCEPTED. ws reproduced (72 s). Cluster:
   the logs are in git; the suite code that ran (branch m91-suite, d6a08dc) equals the working tree's
   (`msolve_suite.py`, `msolve_cases.py`, the manifest 36d8fe8b identical; `msolve.py` differs only by the
   OMP_WAIT_POLICY lines, which do not touch answers); the records recompute and equal the registry. The v3 pass is
   from an EPYC 7543; the same binary runs on EPYC 7352 / 7513 and Xeon Gold 6230 nodes (gmp's or flint's run-time
   dispatch can differ there; `result.md` Sec. 6 says so).
3. **Fail-closed default** (brief item 8). ACCEPTED after one fix (Errors 1), with one documented gap (Errors 2).
   `run_msolve(executable=None)`, `run` / `version` / `which` and `gen_solve.sh` resolve `~/opt/msolve-master-<cpu>`
   (cluster) or `~/opt/msolve-master-ws` and ignore PATH; a binary runs only if its fingerprint (sha256 of the binary
   and of libneogb, libmsolve, flint, gmp, mpfr as ldd resolves them) has a PASS line; a FAIL line, a rebuilt binary
   or a swapped libneogb (`LD_LIBRARY_PATH`) refuses (tests). On the cluster the builds load their libraries by RPATH
   (`~/.conda/envs/qs/lib`, then the build's `lib`), which `LD_LIBRARY_PATH` cannot override; no msolve is on PATH
   outside the drivers. Every node type maps to a build with a pass (the key is the binary, not the CPU); a missing
   build or one without a pass refuses with exit 5 (drivers), exit 1 before the generator (`gen_solve.sh`), or no
   msolve on PATH (`shell_job` / `python_job`, the reason logged) (`review/drivers_test.txt` T8-T9). 0.11.0 can be
   named (`executable=`, `--msolve`, `-M`, `MSOLVE_VER=0.11.0`: T2, T6). `$QSLIB_MSOLVE_REGISTRY` and
   `require_pass=False` are explicit escape hatches (tests, the suite). Not fingerprinted: libgomp, libm, BLAS
   (flexiblas under the workstation's flint); acceptable, msolve's F4 is in libneogb.
4. **Backward compatibility on the cluster** (requeued jobs re-run `gen_solve.sh` and `with_master.sh` from the
   checkout; the sbatch scripts are stored by Slurm). ACCEPTED after one fix (Errors 3). Tested on the workstation as
   on a node (`review/drivers_test.py`, the sbatch scripts without their module / conda lines): an old command line
   `with_master.sh qslib/cluster/gen_solve.sh ...` with 0.11.0 first on PATH (the old `shell_job.sbatch`) runs the
   admitted master build and logs `with_master: msolve = ~/opt/...`, the header `msolve 0.11.0+dev ~/opt/...` and the
   per-target `msolve:` line (T5; the running M88 ET0L jobs 30476311, 30476313 are of this form); a job naming
   `msolve` through qslib with 0.11.0 on PATH still runs 0.11.0 and logs it (T6; the running M86/VERT jobs:
   `job.sh` sets `M86_MSOLVE=msolve`, `lib86.run_msolve(executable=...)`). The checkpoint driver's record
   (`<tag>.ckpt/cmd`: input sha256, `msolve $VER`, options) keeps its format; only the default of `$VER` changed, so
   a command submitted with `MSOLVE_VER=master` (all M88 and M77 master jobs) records the same line, and a
   resubmission of a 0.11.0 run without `MSOLVE_VER` is refused with exit 4 (T4c). Directories without a cmd file
   are the exception (Errors 3). Pinned worktrees (M85's) are not touched by a pull. git replaces files, so a running
   bash keeps reading the old `gen_solve.sh`.
5. **OMP_WAIT_POLICY=PASSIVE** (brief item, M88/W11H3T). ACCEPTED. Set in `run_msolve`, `gen_solve.sh`,
   `shell_job`, `python_job`, `msolve_job`, `msolve_ckpt`; a caller's value is kept (tests: runner and gen_solve with
   ACTIVE); logged (`omp_wait_policy=` in the `run` block, `(OMP_WAIT_POLICY PASSIVE)` in gen_solve's header, the
   drivers' header lines; T1, T5, T7). The evidence: W11H3L's line at 65521 on an EPYC 7352 node, 16 threads: 51 s
   default against 4.3 s PASSIVE (pair update 84 %, CPU/elapsed 13.6), 92 s and 147 s in the original runs (two
   nodes, one prime each); spr unaffected. One input, one node model: K89 states that scope. `with_master.sh` does not
   set it (it runs inside `shell_job.sbatch`, which does; an old stored `shell_job` + `with_master.sh` + a direct
   msolve call gets no PASSIVE). After a DMTCP restore the logged policy is the new segment's; the process keeps
   the one it was launched with.
6. **Tests.** ACCEPTED: 337 passed in 323 s and 324 s (with my driver fixes; after all fixes), as M91 reported (324 s). The live tests now pin the default (master)
   build; the pitfall tests pin 0.11.0 named explicitly.
7. **`-S` on master (K44).** ACCEPTED, reproduced on both builds at 1073741827 and 2147483629 (refused at 65521).
   Both builds also return the saturation (y - 1, z - 2) for (xy - x, xz - 2x; x), so K44's "returns the basis of
   the first k-1 polynomials" was too strong for 0.11.0 as well: K44 rewritten.
8. **Parser rows not run by M84** (exponent >= 65536, composite characteristic, a later coefficient in
   [2^31, 2^63)). ACCEPTED: both builds as 0.11.0, pinned by the suite (`EXTRA_PITFALLS`); K39 updated (master
   misreads 13 of the forms tested).
9. **`result.md` Sec. 5** (the live diff, the out-of-memory incident). ACCEPTED as a record. M88's `NOTES.md` shows
   its local master run refused in the window (fail-closed, nothing wrong ran); M86 named 0.11.0 explicitly
   (`lib86.MSOLVE`). Lesson already in K87 (library lanes in their own worktree), which also answers M91's idea of a
   pre-commit check.

## Errors and overstatements

1. `swarm/ORCH/cluster/msolve_job.sbatch`, `swarm/M84/cluster/msolve_ckpt.sbatch`: with `MSOLVE_VER` other than
   `master` they ran `$PREFIX/msolve-$VER-<cpu>/bin/msolve` without any check, so `result.md` Sec. 3 ("Any other binary
   is refused unless it has a pass") did not hold for them. **Fixed**: an explicit `MSOLVE_VER` goes through `python
   -m qslib.msolve which --msolve <that binary>` (0.11.0 or a build with a pass; exit 5 otherwise; T2, T3).
2. `qslib/msolve.py` `admit()`: 0.11.0 is recognised by its `-V` and help text, not by a fingerprint. On the
   workstation `/usr/bin/msolve` with `LD_LIBRARY_PATH=~/opt/msolve-master-ws/lib` (master's `libneogb.so.4`, an
   untested combination) is admitted as "the 0.11.0 release". Not possible on the cluster (RPATH). Not fixed (a
   reference fingerprint would also refuse 0.11.0 after every library update, and running jobs name `msolve` on
   PATH); documented in `qslib/README.md` ("Named explicitly") and proposed as I78.
3. `msolve_ckpt.sbatch` under the new default: a directory without a cmd file (started before 11-23 21:31) is not
   checked, so a continuation without `MSOLVE_VER` would print `build master-<cpu>` and master's binary hash and then
   restore an image of 0.11.0 (wrong provenance), or start master from scratch on another CPU model. Such a directory
   exists and is running: M77/Q2PLANE 65521 (job 30273740, 0.11.0-spr, Xeon Platinum 8570), at its 48 h limit at
   22:02 today. **Fixed**: the driver refuses (exit 4) to continue a directory without a cmd file unless `MSOLVE_VER`
   is given (T4a, T4b).
4. `qslib/data/msolve_suite/manifest.json`: the `source` strings of the M61 cases are a garbled template ("= 1 x 338
   or 8 x 1124", "(=  x 338 or 8 x 1124" for the 8992 case; 8992 = 8 x 1124). Cosmetic; not fixed, since the
   manifest's sha256 is in every pass record.
5. Minor: `test_no_admitted_build_stops_before_the_generator`'s docstring says "an msolve first on PATH is not used"
   but the test puts none there (T5-T7 cover PATH); `shell_job` / `python_job` cut the refusal reason at 300
   characters (the v3 log ends "(a )"); `result.md` Sec. 3 calls node1339 "an AMD v3 node": an EPYC 7352.
6. Not an error, an efficiency fix: every default `run_msolve()` read `/proc/cpuinfo` (9 ms on the 448-thread login
   node); `cpu_type()` and `cpu_model()` are now read once per process (0.6 -> 0.15 ms per call here).

## My fixes (in the working tree, with the lane's diff)

- `swarm/ORCH/cluster/msolve_job.sbatch`, `swarm/M84/cluster/msolve_ckpt.sbatch`: an explicit `MSOLVE_VER` is checked
  (Errors 1); headers updated.
- `swarm/M84/cluster/msolve_ckpt.sbatch`: a directory without a cmd file needs `MSOLVE_VER` (Errors 3); header and
  exit-status text.
- `qslib/msolve.py`: `functools.lru_cache` on `cpu_type()` and `cpu_model()` (Errors 6).
- `qslib/README.md`: "Named explicitly" names `MSOLVE_VER`, says how 0.11.0 is recognised (Errors 2) and what
  `msolve` on PATH is in old and new jobs.

## Graph changes

- cf2727dc (msolve, tool): notes only: master is the default, run only after a fingerprint pass of the master suite;
  K89. No status or statement change. `swarm/sw facts check`: 0 errors (one earlier warning, 0e3b3ff8).

## Knowledge changes

- K81 rewritten: the suite and the fail-closed tooling (one bullet), Scope's "not measured", Evidence; index line.
- K44 rewritten (title, Lesson, Scope, Evidence; index line; pitfall bullet): `-S` is unreliable on both builds,
  sometimes unsaturated, sometimes saturated (verdict 7).
- K39: Scope and Evidence (master misreads 13 forms; pinned by the suite); index line; the pitfall bullet.
- K82: one sentence (a directory without a cmd file needs `MSOLVE_VER`); index line; the pitfall bullet.
- K89 new (methods.md, after K82): the OpenMP spin-wait of master at 16 threads on EPYC 7352 nodes and PASSIVE;
  index line; a sentence in the pitfall bullet "Cluster jobs" (it can silently cost a run its time limit).
- `knowledge/review_log.md`: section "Referee of M91". No attempts line: M91 worked on no open statement.

## Ideas and unexplained observations (added to `rounds/R11/IDEAS.md`)

- I77: the suite at 16-32 threads and on every node model of a build (Xeon Gold 6230, EPYC 7352).
- I78: admit 0.11.0 by a reference fingerprint (Errors 2).
- I79: a fingerprint registry for Singular (M91's idea).
- U33: `-P 1` at 2147483629 takes more than 1.2 GB on tiny systems on both builds.
- M91's pre-commit-check idea: covered by K87; not added.

## Open ends: what the orchestrator must do, in this order

1. Commit the M91 diff with these fixes as one commit, between submissions: the modified files, and the untracked
   `qslib/msolve_suite.py`, `qslib/data/msolve_suite/` (47 files, 0.43 MB), `qslib/msolve_passes.jsonl`,
   `qslib/tests/test_msolve_suite.py`, `swarm/M91/REVIEW.md`, `swarm/M91/review/`, and the knowledge, graph and
   IDEAS files. Not part of it: `reports/notes.md`, `swarm/M86/work/vert2.py` (other agents' files).
2. Push, then `git pull -q --ff-only` in the cluster checkout. Safe for running and queued jobs: their sbatch scripts
   are stored; old `with_master.sh ... gen_solve.sh` lines run the admitted master build (verdict 4).
3. M77/Q2PLANE 65521 (30273740, ends 22:02 today): continue it with `MSOLVE_VER=0.11.0` and the same command, on a
   Xeon Platinum 8570 node (its images restore only there). Any other continuation of a 0.11.0 checkpoint run needs
   `MSOLVE_VER=0.11.0` (exit 4 otherwise).
4. New `shell_job.sbatch` jobs put master on PATH, not 0.11.0: a script that needs 0.11.0 must name
   `~/opt/msolve-0.11.0-<cpu>/bin/msolve` (M86's `job.sh` names `msolve`). Old submissions that call msolve outside
   gen_solve get PASSIVE only if exported at submission.
5. Rules: `rules/CLUSTER.md` ("Until the drivers default to master (M91), select it with `with_master.sh` ... or
   `MSOLVE_VER=master`") can point to `python -m qslib.msolve which`; `rules/COMMON.md` "msolve 0.11 `-S` does not
   saturate" holds for master too (K44).
6. After any rebuild or library update (a Fedora flint update: the ws build links `/lib64/libflint.so.22`; a conda
   update of `qs`), rerun the suite with `--record` (workstation) or `swarm/M91/cluster/suite_job.sh` (each CPU type).
7. I77's thread-count runs are the cheapest next check of the suite's reach (minutes per node model).
