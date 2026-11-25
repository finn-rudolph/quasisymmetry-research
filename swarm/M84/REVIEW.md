Last updated 2026-11-25 07:33 by the cluster-result checker (Claude Opus 5.5), addendum 2026-11-25

# Review of M84: solver infrastructure (msolve master, DMTCP checkpoints, pair cap, Groebner.jl traces, a fork)

Referee: Claude Opus 5.5, fresh context, 21:15-21:30. Read: `MISSION.md`, `result.md`, `NOTES.md`,
`cluster/JOBS.md`, every file of `runs/`, the drivers and scripts in `cluster/`, `pitfalls_master.py`, `gb_trace.jl`,
`rounds/R10/algorithms/INFRA.md` and the assessment's ranking (`README.md` Sec. 3.1, 5, 6). On the cluster (read-only
ssh): the msolve logs, answers and checkpoint directories of the DMTCP tests and their reference
(`out/M84/{ckref,ckpt2,ckcont}`), master's help text against 0.11.0's, master's source (`f4.c` 372-390, `symbol.c`,
the output headers in `iofiles.c`), DMTCP's source (image write and rename, the heap note), the state of the three
plane jobs. Reruns: the `-q 1` toy on the workstation's 0.11.0; a fresh-trace Groebner.jl learn/apply (verdict 3).
Evidence files of this review: `swarm/M84/review/` (`f4_compare.txt`, `ckpt_f4_check.txt`, `q1_toy.txt`,
`gb_fresh_trace.txt`).

The lane is an engineering lane: its results are numerical facts about single runs (shared nodes) and the `[1]`
answers it uses are known CLAIMs about their inputs. No fact of the graph changes.

## Verdicts

1. **msolve master 0ae16f24 against 0.11.0 on two known-`[1]` lines** (h0 = 1 chart AN line 893d02e9, IIA10W line l1
   da614562, 65521, `-g 2 -l 44 -m 300 -t 16`; 7 pairs of runs on an EPYC 7513 with the v3 builds and a Xeon Platinum
   8580 with the spr builds). **ACCEPTED (numerical), with corrections.** Recomputed from `runs/cmp_seg0.txt` and
   `runs/cmp_spr.txt` (`review/f4_compare.txt`): same answer `[1]` in all 14 runs; pairs reduced equal in every pair
   (27690, 37219); wall time 4.24-6.12x shorter; symbolic preprocessing **18.8-24.6x** (not 20-25x) shorter; linear
   algebra 0.93-1.21x; peak RSS +30-38 %. **The F4 statistics are not identical**: zero reductions are equal on the
   h0 = 1 line (16236) but 18914 (0.11.0) against 18913 (master) on l1 in all three pairs; the largest matrix is
   40594 x 44007 at 7.156 % against 40740 x 44153 at 6.164 % (h0 = 1) and 67572 x 71566 at 5.649 % against
   65857 x 69851 at 4.651 % (l1). Master builds other reducer rows (its new reducer search), so it runs the same pair
   structure, not the same matrices. That is no correctness problem (the answer is a unit ideal either way) but it is
   another computation, which matters for the next item. `make check` 97/97 for the spr build (job log) and the znver4
   and v3 builds (login node) confirmed in the logs. Master's `-V` prints 0.11.0 and its help lists `--elim-drl`
   (default 2: on with at least as many equations as variables and more than one eliminated variable): confirmed on
   the cluster. Not run here or by the lane: plane size (running), `-e`, solve mode, `-q`, znver4 compute nodes.
   The output path: master prints the Groebner-basis header with the same strings as 0.11.0 (`iofiles.c` 377-417,
   "eliminating first ..." included), and qslib's parser read all of master's `-g 2` answers (cmp and pitfall runs);
   master's solve-mode and `-e` outputs were not read through qslib by anyone.
   What is missing for more: the plane runs' times (30256470, 30256472).

2. **DMTCP checkpointing works through `cluster/msolve_ckpt.sbatch`.** **ACCEPTED (numerical) for its scope: msolve
   0.11.0, 4 threads, one input, images of 1.2-4.1 GB, Xeon Gold 6230 nodes.** Read on the cluster
   (`review/ckpt_f4_check.txt`): the reference 30255679 and both restored runs (requeue and restore, 30256263;
   time-limit kill and continuation by a new job, 30260678/30260679) end with `[1]`, 52635 pairs, 32940 zero
   reductions, largest matrix 176107 x 180101 at 2.577 %; the restores happened (DMTCP's heap note at 18:51:11 and
   19:34:14, the restore lines of `runs/ckpt_test_slurm.txt`, `runs/ckcont_test_slurm.txt`) on nodes other than the
   writing ones, with equal CPU signatures. DMTCP writes an image to a temporary file and renames it
   (`dmtcpworker.cpp` 496-500, checked), so a kill during a write keeps the previous image. Read line by line, the
   driver has two gaps that can make a checkpointed run wrong or mislabelled, and two minor ones (Errors 2-5).
   On the three points the orchestrator asked about:
   - CPU signature (line 51): model name plus an md5 of the first CPU's flag line. Equal signatures imply the same
     build type, so a restore cannot meet a missing instruction; nodes of one model with different kernels may show
     different flags, which only causes a fresh start (safe, costly). But the check compares with `cpu.sig` of the
     latest fresh start, not with the image's own CPU (Error 2).
   - Answer reading: the driver writes `done` when msolve's exit status is 0 and the answer file is non-empty, and
     prints its raw text; it neither lints the input nor parses the answer. `rules/CLUSTER.md` says to lint first;
     neither it nor the driver says how to read the answer (Error 5). A done marker short-cuts any later submission
     on the same tag (Error 3).
   - A restore that fails half-way: `dmtcp_restart`'s non-zero status (or the restored msolve's crash) ends the job
     with that status and no done marker; Slurm does not requeue a failed job; a resubmission tries the same image
     again; nothing is read as an answer. Visible, not silent; the way out is deleting `<tag>.ckpt/` by hand. Not
     tested.
   Also observed: after a restore the msolve log holds a cut line (`... 18792== segment 1: restore ...`) and repeats
   the rounds between the image and the kill, so log readers such as `f4trend.py` double-count there; msolve's TIMINGS
   span the downtime (the lane says so).
   What is missing: a plane-size image (30259526's first, due about 21:49), master under DMTCP, 16 threads.

3. **Groebner.jl traces give no gain and do not transfer between our 16-bit primes; plain Groebner.jl 1.8-2.6x faster
   than msolve 0.11.0.** **ACCEPTED (numerical) for the h0 = 1 line, with one qualification.** All numbers match
   `runs/gb_*.txt` and `runs/msolve_h1_bench.txt` (plain 71.9/72.1 s against 169.6/174.8 s: 2.4x; l1 231 s against
   416-440 s: 1.8-1.9x; 2.6x only against the assessment's 185 s). The "8 of 8 learn/apply pairs fail": only two of
   the eight failures (65521 -> 65519, 65519 -> 65497) came from a fresh trace; the other six followed a failed apply,
   after which Groebner.jl "recovers" the trace (`learn_apply.jl` 256-270: it clears a column cache and rebuilds the
   coefficient buffer). The referee's rerun learned at 65521 and applied first at 65497, then at 2^31 - 1
   (`review/gb_fresh_trace.txt`, 9 min): learn 449 s, 209 iterations, the same row counts as the lane's (57515 lower
   rows, 11856 kept, 785376 upper); the apply at 65497 on the fresh trace failed (flag false, 0.7 s), as did the
   later one at 2^31 - 1. So three failures on fresh traces (65521 -> 65519, 65521 -> 65497, 65519 -> 65497) and none
   of the opposite kind: the statement stands for this line. The reading "accidental zeros at p near 2^16" is
   heuristic and unchecked (IDEAS U30).

4. **No fork needed.** **Accepted in outline** (a recommendation). Checked: (b) parallel symbolic preprocessing is in
   master (`symbol.c` has 2 OpenMP pragmas in master, 0 in 0.11.0; the measured 19-25x with CPU time falling from 765
   to 178 s on the first line); msolve's tracer is off for prime-field input by construction (`f4.c` 375-387: it
   learns only when the computation's field differs from the input's and with `-l` < 40). The person-day estimates
   (1.5-2.5 minimal, 13-17 full) are the lane's judgement, unchecked. The argument against (a) leans on verdict 3,
   which is one line in one engine.

5. **Pair cap at plane size: a trend only** (the `-m 0` run had processed 2.25x the `-m 300` reference's pairs at
   50 min, 12.1 GB). **CLAIM (trend)**, not rechecked; the lane itself calls it a trend. At 21:24 the job was at
   1 h 36 min with MaxRSS 28.3 GB. The result comes when 30259526 ends.

6. **Parser status of master: 20 of the 30 silent rows refused, 10 still silent, 1 new.** **ACCEPTED (one run, two node
   types).** Counted in `runs/pitfalls_master.txt` and the identical table in `runs/cmp_spr.txt`. Also: a
   characteristic above 2^31 (2^31 + 11) gives the right basis on master (checked by hand: `y + 2147483657`,
   `x + 2147483658`). Exponent >= 65536, a composite characteristic and the positional 2^31-2^63 rule were not run on
   master. Now the column "master" of the table in `qslib/README.md` (below).

7. **The qslib pin** (INFRA.md Sec. 6 item 2: with master on PATH the pinned pitfall tests would run against it).
   **Confirmed and fixed** (Knowledge changes, qslib).

## Errors and overstatements

1. "Same answers and identical F4 statistics" (`result.md` Results 1; `INFRA.md` Sec. 0 item 1 and Sec. 1 "The F4 run is
   the same (same pairs, same zero reductions, matrices within 0.4 %)"; repeated in `rules/CLUSTER.md` 65-66 "same
   answers and F4 statistics"). Correct: same answers and pairs reduced; zero reductions differ by one on l1; the
   largest matrix differs by +0.4 % (h0 = 1) and -2.5 % (l1) per dimension, at 14-18 % lower density. The INFRA.md
   Sec. 1 table gives 0.11.0's l1 zero reductions as 18913; the log says 18914. "Symbolic preprocessing 20-25x":
   18.8-24.6x. "Linear algebra 1.1-1.2x" on spr: 0.93-1.21x. The orchestrator may want "same answers and pair counts"
   in `rules/CLUSTER.md`.
2. **Driver: a stale image of another CPU type can be restored** (`cluster/msolve_ckpt.sbatch` 62, 65, 72-73). `IMG`
   is the newest `ckpt_*.dmtcp` whatever process wrote it, and `cpu.sig` is overwritten at every fresh start, while
   the old images stay. Sequence: segment 0 on type A writes images; segment 1 lands on type B, starts afresh and
   writes `cpu.sig` = B; it is preempted before its first image (likely with a 2-4 h interval on mit_preemptable);
   segment 2 on type B sees `cpu.sig` = B and restores A's image. Expected outcome: an illegal-instruction crash (job
   FAILED) when B lacks an instruction A's code uses, else a correct continuation; a silent wrong answer is not
   expected (x86 instructions fault rather than change meaning, and every node type has at least x86-64-v3).
   INFRA.md Sec. 2 "the driver enforces it" is therefore too strong. Fix (for the orchestrator; the driver is in use,
   so as a new file or after the running jobs): at a fresh start move old images aside (`mkdir -p "$CK/old.$N" && mv
   "$CK"/ckpt_*.dmtcp "$CK/old.$N/"`), or restore only an image newer than `cpu.sig` (`[ "$IMG" -nt "$CK/cpu.sig" ]`).
3. **Driver: the image directory is not tied to the command** (lines 54, 62-70). A submission on an existing
   `<outdir>/<tag>` with another input, prime, options or `MSOLVE_VER` restores the old run's image (or, after a
   finished run, exits 0 with "already done" and leaves the old answer in place), and its head line prints the
   current `build $VER-$B`, not the image's. This is the one silent path found: a JOBS row can name an input, prime
   or build that did not compute the answer, and a run started with master and continued by a resubmission without
   `MSOLVE_VER=master` looks like a 0.11.0 run, exactly the label the cross-check rule relies on. Fix: at a fresh
   start write `$CK/cmd` (sha256 of the input, `$VER`, the binary's path, the msolve arguments) and refuse, with a
   non-zero exit, a restore or a done shortcut whose `cmd` differs. Until then: one tag per command, and the build is
   the `cmd:` line of segment 0 (`knowledge/` K82 says so).
4. **Driver, minor: the segment counter** (line 48) counts `port.*` files, but a coordinator that exits normally
   removes its port file (both test directories hold `port.0` only, next to `coord.0.log` and `coord.1.log`). After a
   segment that ended normally without an answer (a failed restore) the next segment reuses the number and
   overwrites `<tag>.time.<n>` and `coord.<n>.log`. Logs only. Fix: count `coord.*.log`.
5. **Answer reading not stated for the driver** (`rules/CLUSTER.md` 60-63; the driver's lines 86-89): use
   `python -m qslib.msolve answer <outdir>/<tag>.answer --mode g2` (exit 3 for no answer) and the slurm `rc=` line;
   the done marker only means exit 0 and a non-empty file.
6. **Provenance lines that print `msolve -V`**: `qslib/cluster/gen_solve.sh` line 51 logs "msolve 0.11.0" under
   `with_master.sh` too; `with_master.sh` line 11 logs the commit of the source checkout, which moves if a later build
   checks out another commit. Suggest printing `command -v msolve` and a short sha256 of the binary in both (not
   changed here: `gen_solve.sh` is read by running jobs; a git replacement is safe, but it is outside this review's
   brief).
7. "8 of 8 pairs fail" (`result.md` Results 4, `INFRA.md` Sec. 4): two of them on a fresh trace (verdict 3).

## Graph changes

None (an engineering lane; no fact cites its runs). `swarm/sw facts check`: 0 errors (1 warning, pre-existing:
0e3b3ff8 assumes the refuted accd84a5).

## Knowledge changes

In `knowledge/` (index lines changed with each entry; rows in `review_log.md`, "Review of M84"):
- **K81** (new, `methods.md`): msolve master: the same F4 pair structure, 4.2-6.1x faster on two lines (preprocessing
  19-25x, memory +30-38 %); it reorders the algorithms assessment's solver options (master, ranked 4th, gave more than
  the trace, ranked 3rd, and took the cheap half of the fork, ranked 5th; formulation stays first); `-V` says 0.11.0;
  `--elim-drl` on by default for `-e`; cross-check decisive answers on 0.11.0.
- **K82** (new): DMTCP checkpoints restore msolve exactly (two tests); same CPU type only; the driver does not tie
  images to the command and can restore another type's stale image (Errors 2-3): one tag per command, the build is
  segment 0's `cmd:` line; log and timing artefacts after a restore.
- **K83** (new): Groebner.jl trace learn/apply: no gain on the h0 = 1 line, traces from 16-bit primes replay nowhere
  else (31-bit to 31-bit yes); its plain F4 as a second engine for lines.
- **K39** (rewritten scope and evidence): master's parser status (20 refused, 10 still silent, 1 new silent form).
- **K44** (rewritten: title, a bullet): msolve 0.11's `-q 1` refuses inhomogeneous input and segfaults on a
  homogeneous toy (the assessment's finding; the toy at 65521 reproduced, `review/q1_toy.txt`); master untested.
- **K31** (rewritten bullet): `ulimit -v` is not a memory limit: python-flint reserves 4-9x its resident memory and
  failed at 0.8-1.3 GB resident under 3-6 GB (M82, `swarm/M82/PRIOR_ART.md`); `swarm/sw run` caps resident memory by
  cgroup since 23 Nov; earlier "fails at N GB" under `ulimit -v` are no memory measurements.
- `knowledge/INDEX.md`, tool pitfalls: the msolve bullet (master's remaining silent forms), the cluster bullet (which
  engine computed: `-V`; checkpoint-tag reuse), the workstation bullet (`ulimit -v` against FLINT). Next free K84.
- `attempts.md`, (ii-a) first target: an M84 line (master plane runs at 65521 and 65519, the checkpointed `-m 0`
  run; running at the review).
- Not changed, for the orchestrator: `rules/LANE.md` 90 still says `swarm/sw run` sets `ulimit -v` as a hard limit;
  `rules/CLUSTER.md` 65-66 (Errors 1) and 60-63 (Errors 2, 3, 5).

**qslib** (the extra task, approved by the user 11-23):
- `qslib/msolve.py`, `msolve_version`: a binary that answers `-V` with 0.11.0 but lists `--elim-drl` in its help is
  reported as '0.11.0+dev' (master answers `-V` with 0.11.0; `--elim-drl` is in master's help, not in 0.11.0's:
  checked on the cluster's znver4 builds). `qslib/tests/test_msolve_live.py`: `only_011` keys on that, its skip
  reason names the build found, and a new test (`test_version_tells_a_development_build_from_0_11_0`, stub binaries)
  pins the rule. Checked with a stub "master" (the system msolve behind a wrapper that adds `--elim-drl` to `-h`)
  first on PATH: the 41 pinned pitfall tests are skipped ("found 0.11.0+dev"); with the real 0.11.0 they run and pass.
- `qslib/README.md`: a "master" column in the pitfall table from `runs/pitfalls_master.txt` (refused / silent / not
  run), master's behaviour in the "Not silent" paragraph, the pin's rule under Tests, and the `ulimit -v` sentence
  updated to the cgroup cap.
- `MALLOC_ARENA_MAX=2 swarm/sw run M84 -m pytest -q qslib/tests`: **240 passed in 286.6 s** (21:22-21:27, with a
  Groebner.jl run sharing cores 16-19).

## Ideas and unexplained observations

Added to `rounds/R10/IDEAS.md`:
- **I59** Rerun the long F_p runs that stopped at a cap or a time limit with master and checkpoints, and master on the
  linear-algebra-bound E_T-type runs on znver4/spr nodes (source: M84 New ideas, Next steps). State: partly tried
  (the plane jobs).
- **U30** Traces learned at 16-bit primes replay at no other prime, 31-bit to 31-bit they do; Groebner.jl's reducer
  rows 785375 at 65519 against 785376 at 65521 while msolve's pair counts agree (source: M84). State: unexplained.
- Not added (small): master's AVX-512 linear algebra gave 0.93-1.21x on two lines (inside I59's first test); with
  master the pair cap's time cost should mostly vanish (the cap then a memory knob): decided by 30259526 and the
  master plane runs.
No IDEAS entry was tried by the lane (the assessment's options are not IDEAS entries).

## Open ends

- Running at the review (21:24): 30256470 M84-mplane-65521 (master, plane, 65521; 1 h 42 min, RSS 29 GB), 30256472
  M84-mplane-65519 (master, 65519), 30259526 M84-pcapck-65521 (0.11.0, `-m 0`, checkpointed; MaxRSS 28.3 GB at
  1 h 36 min; first image about 21:49). Each needs a cluster-result check; a master `[1]` at 65519 is cross-checked
  on 0.11.0 (M61-IIA10W-65519d) before it changes a fact. Delete `out/M84/*/*.ckpt/ckpt_*.dmtcp` afterwards.
- The driver fixes of Errors 2-4 (a new driver file, or after the jobs that use it end), and the provenance lines of
  Errors 6.
- Master's solve-mode and `-e` outputs through `qslib.msolve.parse_answer` (a few toy runs on the cluster) before
  master runs such jobs; master under DMTCP (one short test like 30256263).

## Addendum 2026-11-24: cluster-result check of M61/IIA10W (65521), M84/MPLANE, M84/PCAPCK

By the cluster-result checker (Claude Opus 5.5), fresh context, 17:10-17:40. Read: the rows of the three requests
(`rounds/R9/JOBS.md` 11-21, `rounds/R10/JOBS.md` 11-22 13:49 and 11-24 06:58, `cluster/JOBS.md`), the stripped logs
`rounds/R10/cluster_out/{M61_IIA10W,M84_MPLANE,M84_PCAPCK}/`, `swarm/M61/cluster/README.md` (IIA10W) with `gen.sh`,
`chart61.py`, `cluster/pcap_job.sh`, `cluster/with_master.sh`, `qslib/README.md` (pitfalls, reading the answer), K39,
K40, K81, K82, facts b9112a7a, 80ed3538, f55883cb, 80e146af, 7ec0b7a5. On the cluster (read-only ssh): the answer
files, the msolve logs, the input hashes, the checkout's reflog, PCAPCK's checkpoint directory, both spr binaries
(`review/iia10w_cluster_reads.txt`). Lane M61 is paused and **unrefereed**: this checks the job M61/IIA10W, not the
lane's claims.

| Job | Engine | Prime | Input sha256 | Answer |
|---|---|---|---|---|
| 29972585 M61/IIA10W | 0.11.0, `-m 300` | 65521 | 8b94098f | `[1]`, 22 h 59, 111 GB; one restart |
| 30256470 M84/MPLANE | master 0ae16f24, `-m 300` | 65521 | 8b94098f | `[1]`, 7 h 22, 183 GB |
| 30256472 M84/MPLANE | master 0ae16f24, `-m 300` | 65519 | 276258d6 | `[1]`, 6 h 09, 185 GB |
| 30259526 M84/PCAPCK | 0.11.0, no pair cap, DMTCP | 65521 | 8b94098f | `[1]`, 6 h 26, 129 GB |

1. **Input identity.** Regenerated with `gen.sh` at HEAD (generator, core and chart code unchanged since the cluster
   checkouts c5bff6c9 and 42b7e335): byte-identical at both primes (core f45b0a4a; plane 8b94098f, 276258d6; line
   da614562, 66ed1eb5); the job logs print the same hashes, and so do the input files on the cluster now. PCAPCK's
   input (`out/M84/cmp/iiaW_65521_AN.ms`, written 18:43 by the cmp job's `gen.sh`) printed 8b94098f at its start. Lint:
   OK in every gen_solve log; the four regenerated inputs clean; PCAPCK's driver does not lint, its input is
   byte-identical to the linted one. msolve's own header in all four plane logs: 8 variables, 24 equations, 0 invalid,
   characteristic = the job's prime, DRL, `-l 44`, 16 threads. **Same system, prime aside:** chart61's steps redone
   over Q (fmpq, with the logged choices: c17 dropped, a4v via c2, a5v via c12, unit pivots) reduce mod 65521 and mod
   65519 to the 23 rows of the two inputs (each up to a scalar), in the same variable order h0, g0, a2v, a3v, s1v,
   nr2, nr3, zt and the same row order (c0, c1, c3, ..., c26). The one support difference (row c13: h0^7 g0^7 s1v^6
   nr2^6 absent at 65521) is the Q coefficient -101360987/182452224, and 101360987 = 65521 x 1547. Off qslib (K40): a
   parser written for this check finds the rows of the `.ms` files equal to flint's own text (`chart61.py --singular`)
   term by term. `review/iia10w_inputs_check.py`, output `review/iia10w_inputs_check.txt` (68 s).
2. **Answers, guards, prime.** Each answer file is 219 bytes: characteristic = the job's prime, the input's variable
   order, "length of basis: 1 element", body `[1]:`; msolve says "Grobner basis has a single element / No solution",
   exit 0. A reduced basis `[1]`: the unit ideal mod p. One Rabinowitsch inverse, the last polynomial zt T - 1 with
   T = c nr2^2 h0 g0 (8h0 + g0) L'(h0, g0, s1v^2, nr2^2), where
   L' = 64h0^3 - 36h0^2 g0 - 3h0 g0^2 - h0 g0 s1v - 96h0 nr2 - 8g0 nr2 - 4h0 (b9112a7a's L = nr2 L' under
   s1 = nr2 s1v), as the README says; checked against this formula at both primes. `-l 44` at a prime in
   (2^15, 2^16): a `[1]` is sound. The Kummer substitution (7ec0b7a5, ACCEPTED) and the chart (80e146af: c17
   dropped, unit pivots; sound for a `[1]`) keep a `[1]` sound. No row of the pitfall table applies (writer output,
   lint clean, no `-S`, no `-e`, characteristic p).
   **Engines.** 29972585: shell_job's 0.11.0 (gen_solve "msolve 0.11.0", 0.11.0's log footer). PCAPCK: its `cmd:`
   line names the 0.11.0 spr build; no `-m` is msolve's default 0, unlimited (`-h`; log "max pair selection ALL").
   MPLANE: `with_master.sh` printed "msolve-master-spr (commit 0ae16f2)"; gen_solve's "msolve 0.11.0" is master's `-V`
   string (K81). The jobs logged no binary hash (Errors 6). On the cluster now: `msolve-master-spr/bin/msolve` sha256
   1280345411137a9e..., written 11-23 18:08 (before the starts at 19:42 and 19:46), source 0ae16f24
   (v0.11.0-206-g0ae16f2, clean tree), its help lists `--elim-drl` (0.11.0's does not); the logs carry master's own
   footer lines ("computation time", "output time") and master's l1 statistics (75621 rows, 18913 zero reductions
   against 0.11.0's 75623 and 18914, verdict 1). Master ran; the binary's identity rests on path, date and source
   commit, not on a logged hash.
3. **Restarts and code.** 29972585 was preempted once and restarted from scratch at 11-21 14:40; shell_job.sbatch
   logged no commit then (that line exists since d03879d, 11-24). The checkout's reflog: c5bff6c9 from 11-21 13:15:46
   (before the submission at 13:16) until 11-22 13:42:34, so the first start and the restart ran c5bff6c9. That pull
   came 9 s before msolve wrote the answer (13:42:43) and changed only `swarm/M61/cluster/README.md` among the code
   the job reads, so gen_solve's final reading ran the same qslib. MPLANE and PCAPCK: no restart; started at
   42b7e335 (19:16:54 to 19:51:18); `pcap_job.sh`, `with_master.sh`, `gen.sh`, `chart61.py`, `core61.py`,
   `gen_solve.sh` unchanged from the submission checkout 9a3c8db to HEAD. PCAPCK ran sbatch's copy of 9a3c8db's
   `msolve_ckpt.sbatch` (before the fixes of Errors 2-4) in one segment from a fresh start (`coord.0.log` and
   `cpu.sig` at 19:48:54, no earlier image); images were written from 21:49, never restored; `done` at 02:15, rc 0.
   The stale-image paths of Errors 2-3 did not occur.
4. **Meaning and grade.**
   - 65521: three `[1]` on one input: 0.11.0 with `-m 300` (M61/IIA10W), 0.11.0 without a cap (PCAPCK; another F4
     run: 435549 pairs reduced against 392186), master (392186 pairs, 0.11.0's pair structure, K81). The 0.11.0
     answer stands without master's, and master agrees. Reading: no stage-10 jet with s0 = 0, nr2 != 0 and L != 0
     over any (h0, g0) with h0 g0 (8h0 + g0) != 0, over the algebraic closure of F_65521. **b9112a7a mod 65521:
     CLAIM (one prime), checked.**
   - 65519: master's `[1]` only. **CLAIM from an unreleased engine**: it changes no status until the 0.11.0 run
     agrees (M61/IIA10W 65519d, job 30237132: RUNNING since 11-23 16:45:44, no restart, input 276258d6 by its log,
     168000 s cap; answer at the latest about 15:30 EST on 11-25, Slurm limit 16:45).
   - With chart B (ae723db4, both primes) and the guard lines (dc3541db: 65521, 32003, 65519; c4655d1a: 65521,
     32009, 65519), every piece of the first target f55883cb is decided mod 65521 (CLAIM); mod 65519 every piece
     except b9112a7a, which has master's `[1]` only. Not more than CLAIM: unit ideals mod p; over Q nothing changes.
   - **For 30237132's addendum:** gen_solve's "answer: UNIT" for `iiaW_65519_AN.ms` and job state COMPLETED; the
     input hash 276258d6 printed at its start (and, after any restart, again, with the commit that
     shell_job.sbatch now logs); the answer file 219 bytes, characteristic 65519, `[1]:`; the msolve header as above.
     Then b9112a7a's 65519 entry becomes a 0.11.0 entry (CLAIM, two primes) and f55883cb's `missing` loses "mod p".

**Graph changes** (`swarm/sw facts check`: 0 errors, the one known warning on 0e3b3ff8):
- b9112a7a "(AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L != 0": two new evidence entries, CLAIM / grade
  CLAIM: (a) the plane mod 65521 (0.11.0 twice, master agreeing); (b) the plane mod 65519 by master only (unreleased
  engine, to be replaced by 0.11.0's answer). `missing` rewritten (65519 by 0.11.0; over Q). Status open.
- 80ed3538 "(AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0": `missing` rewritten. Status open.
- f55883cb "(AX)(ii-a) first target": `missing` and the coverage note rewritten. Status open.
Attempts ledger, "(AX)(ii-a) first target": the M61 and M84 lines rewritten (checked; 65519 open at 0.11.0), and
M83's pointer to the then unchecked plane input. Knowledge: no new lesson (K60, K81, K82 hold).
Not changed here, for the orchestrator: 3bf648c8 (`missing`) and M83's REVIEW Errors 3, 5 say that stratum (u) on
g0 = 6 rests on M61's unrefereed local runs of chart AN. The plane chart AN `[1]` at 65521, checked here, specialises
to g0 = 6 (a unit ideal stays the unit ideal), so at 65521, the route's prime, (u) can rest on checked cluster runs
for both charts (chart B: ae723db4). `knowledge/methods.md` K18 ("job logs, no cluster-result check yet") and K70
("job log, unrefereed") still describe the runs as unchecked.

## Addendum 2026-11-25: cluster-result check of M61/IIA10W 65519d (30237132)

By the cluster-result checker (Claude Opus 5.5), fresh context, 07:20-07:35. Read: the job's rows (`rounds/R10/JOBS.md`
11-23 15:02, `rounds/R11/JOBS.md` 11-25 07:26), `rounds/R11/cluster_out/M61_IIA10W/IIA10W_65519d_30237132.txt`,
`swarm/M61/cluster/README.md` (IIA10W), the addendum above (item 4, "For 30237132's addendum"). On the cluster
(read-only ssh): the output directory, the answer and msolve log, the input files, `sacct` (submit line), the
checkout's reflog. The checks the addendum above listed, each passed:

1. **State and input.** COMPLETED, exit 0:0, Restarts 0, one start line (11-23 16:45:48), node3900; 37 h 21, msolve
   134156 s against the 168000 s cap, rc 0, not timed out. The generator printed core f45b0a4a and plane sha256
   276258d6 (line 66ed1eb5), the hashes regenerated byte-identical above; the input file on the cluster (written
   16:46:32, unchanged since) hashes to 276258d6 now. Lint OK. Code: the checkout was 12a32a94 from 16:02:53 to
   18:06:12 (reflog), so the generator and gen_solve started on it; `gen.sh`, `chart61.py`, `core61.py` are unchanged
   from 12a32a94 to HEAD. (shell_job.sbatch logged no commit then; no restart, so none was needed.) Pulls during the
   run changed `gen_solve.sh` (97a2522) and `qslib/msolve.py` (bd4beeb); the answer was re-read at HEAD (item 3).
2. **Engine.** The submit line runs `shell_job.sbatch`, whose 12a32a94 version puts `msolve-0.11.0-<build>` on PATH; no
   `with_master.sh`. The logs have none of master's footer lines ("computation time", "output time"), and the F4
   statistics are 0.11.0's, not master's: line l1 75623 rows reduced, 18914 zero reductions, largest matrix 67572 x
   71566 (0.11.0 at 65521: the same; master at 65519: 75621, 18913, 65801 x 69795); plane 392186 pairs reduced, 804281
   rows (0.11.0 at 65521: the same; master at 65519: 391889 and 804163; master is not the same F4 run here, K81).
3. **Answer.** `iiaW_65519_AN.ms.answer`: 219 bytes, characteristic 65519, variable order h0, g0, a2v, a3v, s1v, nr2,
   nr3, zt, length 1, body `[1]:`; msolve: "Grobner basis has a single element / No solution"; header 8 variables, 24
   equations, 0 invalid, characteristic 65519, DRL, `-l 44`, max pair selection 300, 16 threads. gen_solve: UNIT;
   `python -m qslib.msolve answer --mode g2` at HEAD: UNIT, characteristic 65519. The line target: UNIT (256 s).
   Reading and soundness as in item 2 of the addendum above (`-l 44` at a prime in (2^15, 2^16), Kummer substitution,
   chart AN, one inverse; no pitfall applies).
4. **Grade.** **b9112a7a mod 65519: CLAIM, checked (msolve 0.11.0, master agreeing).** With the 65521 entry b9112a7a
   is a CLAIM at two primes, and every piece of the first target f55883cb is decided mod 65521 and mod 65519 (CLAIM;
   unit ideals mod p). Over Q nothing changes. Cost: 0.11.0 took 37 h 16 / 111 GB at 65519 against 22 h 59 / 111 GB
   at 65521 on the same pair count (other nodes); master 6 h 09 / 185 GB at 65519.

**Graph changes** (`swarm/sw facts check`: 0 errors, the one known warning on 0e3b3ff8):
- b9112a7a: the master-only 65519 entry replaced by a 0.11.0 entry (level CLAIM, grade CLAIM; master named as
  agreeing in `engines`, as in the 65521 entry); `missing`: over Q. Status open.
- 80ed3538, f55883cb: `missing` (and f55883cb's coverage note) without the mod-p item. Statuses open.
- 3bf648c8 does not quote the 65519 state; not changed. Its (u) item (M61's local chart AN runs on g0 = 6) is still
  the orchestrator's, as the addendum above says.
Attempts ledger, "(AX)(ii-a) first target": the M61 and M84 lines. `knowledge/methods.md`: K18, K70 rewritten, and
K60, K81 (their "no cluster-result check yet"; K81's "same pair counts" qualified by the 65519 plane), with index
lines and a `knowledge/review_log.md` section.
