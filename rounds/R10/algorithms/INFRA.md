Last updated 2026-11-23 20:42 by M84 (Claude Opus 5.5)

# Solver infrastructure (lane M84): msolve master, DMTCP checkpoints, pair cap, trace learn/apply, a msolve fork

The user's decisions of 11-23 on this directory's assessment (`README.md`). Evidence words as in `rules/COMMON.md`:
measurements are numerical facts about single runs (shared nodes: repeated timings on one node varied by up to 25 %);
an answer `[1]` is a CLAIM about its input; nothing here is refereed. Lane files: `swarm/M84/` (scripts, `runs/`,
`cluster/JOBS.md` with every job). Cluster paths below are relative to `~/orcd/scratch/orch/`.

## 0. In brief

1. **msolve master is the bigger lever than anything the assessment ranked.** On our two known-`[1]` lines it gave
   the same answers with the same F4 statistics and ran 4.2-6.1x faster than 0.11.0 on two node types (14 runs);
   its symbolic preprocessing, the serial 51-73 % of our runs, is 20-25x faster (upstream rewrote it 3-9 Nov);
   memory +30-38 %. msolve's own test suite passes for all three builds. Parser: 20 of the 30 silent misreadings of
   0.11.0 are now refused, 10 stay silent and one is new, so the lint stays. Master's `-V` still says 0.11.0, and
   `--elim-drl` changes `-e` runs by default. Master at plane size runs since 19:43-19:46 (65521 against the 23 h
   reference, and the open 65519). Sec. 1, 3.
2. **DMTCP checkpointing works on Engaging.** Built in `~/opt` (no module exists); driver
   `swarm/M84/cluster/msolve_ckpt.sbatch`. A 4-thread msolve run was checkpointed every 5 min, requeued with
   `scontrol requeue`, restored 16 min later on another node of the same CPU model, and finished with the
   reference's answer and identical F4 statistics; a second run killed at its time limit was continued by a new
   job on the same checkpoint directory, again with identical results. Restores need the same CPU type (the driver
   enforces it). Plane-size images (100-160 GB) are untested: the checkpointed `-m 0` plane run writes its first
   one at 2 h. Sec. 2.
3. **Pair cap at plane size: a trend, no result yet.** The `-m 0` plane run (0.11.0, checkpointed) started at 19:49;
   after 50 min it had processed 2.25x the pairs the `-m 300` reference had at the same time, with 4.6 against 1.7
   cores busy and 12 GB of memory. Time and peak memory come when it ends (it runs on). On two lines the gain of
   `-m 0` was 1.27x and 1.06x. Sec. 3.
4. **Groebner.jl's trace gives nothing on our line**: learning costs 6.6 plain runs, applying at the learned prime is
   slower than a plain run, and a trace learned at a 16-bit prime (65521, 65519) fails at once at every other
   prime; learned at 2^31 - 1 it replays at another 31-bit prime, still slower than a plain run. Its plain F4 is
   1.8-2.6x faster than msolve 0.11.0 on two lines, with about twice the memory: a useful independent engine.
   Sec. 4.
5. **Fork: no.** (b) parallel symbolic preprocessing is already in master. (a) a prime-field trace is about 2
   person-days for a minimal in-process driver on msolve's existing tracer (off for F_p input by construction), 2-3
   weeks for a serialisable one; not worth it now (Sec. 4, 5). Sec. 5.
6. What to change: Sec. 6.

## 1. msolve master as a second build

**Build.** Commit 0ae16f24 (v0.11.0-206-g0ae16f2, 23 Nov 2026), in `~/opt/msolve-master-{znver4,spr,v3}`, source
`~/opt/msolve-master-src`, build trees `~/opt/build-master-<cpu>`; the 0.11.0 trees are untouched. Script
`swarm/M84/cluster/build_master.sh` (login node, the conda env qs's compiler, gmp, mpfr and flint, `-g -O2
-march=<cpu>` and the same configure cache overrides as the 0.11.0 builds); 93-113 s per build; AVX-512 flags on for
znver4 and spr, off for v3 (`swarm/M84/runs/build_master.txt`). **Master's `msolve -V` still prints 0.11.0**: record
the binary path, never the version string (`swarm/M84/cluster/with_master.sh` prints it in each job).

**Same answers, 4-6x faster on the two known-`[1]` lines** (job 30255678, node1922, AMD EPYC 7513, v3 build,
`-g 2 -l 44 -m 300 -t 16`; `swarm/M84/runs/cmp_seg0.txt`; the job was preempted after six of its eight runs):

| Input (sha256) | Build | Wall | Peak RSS | Symbolic preprocessing | Linear algebra | Pairs reduced (zero) | Answer |
|---|---|---|---|---|---|---|---|
| (ii-a) AN line h0 = 1, Kummer (2,4,1,1,2), 65521 (893d02e9) | 0.11.0 | 119 s; 94 s | 0.90 GB | 60.6 s (51 %) | 14.7 s | 27690 (16236) | `[1]` |
| same | master | 19.6 s; 16.1 s | 1.24 GB | 2.7 s (14 %) | 12.8 s | 27690 (16236) | `[1]`, same digest |
| IIA10W generic line l1, Kummer (4,8,2,2,4), 65521 (da614562) | 0.11.0 | 287 s | 1.88 GB | 169.9 s (59 %) | 42.8 s | 37219 (18913) | `[1]` |
| same | master | 67.9 s | 2.47 GB | 9.0 s (13 %) | 42.8 s | 37219 (18913) | `[1]`, same digest |

- Repeated on a second node type after a preemption (same job, node5001, Xeon Platinum 8580, spr builds, two rounds;
  `swarm/M84/runs/cmp_spr.txt`): line h0 = 1 61.6 / 61.7 s (0.11.0) against 11.7 / 11.7 s (master), 5.3x; l1
  175.4 / 179.0 s against 33.5 / 39.2 s, 4.6-5.2x; symbolic preprocessing 32.9 -> 1.5 s and 100.5 -> 4.1 s (22-25x),
  linear algebra 10.7 -> 8.8 s and 28.6 -> 26.0 s (1.1-1.2x: master's AVX-512 kernels gain little here); peak RSS
  0.90 -> 1.22 GB and 1.89 -> 2.46 GB. All eight runs `[1]`.
- **`make check` (msolve's own suite) passes 97 of 97 tests for all three master builds**: spr on node5001, znver4 and
  v3 on the login node (an EPYC 9734; `swarm/M84/runs/makecheck_login.txt`).
- The F4 run is the same (same pairs, same zero reductions, matrices within 0.4 %); master's gain is the symbolic
  preprocessing, about 20x (CPU time of the whole run: 765 s -> 178 s on the first line, so it is less work, not
  only more threads). Upstream: reducer search through an index of the lead monomials (commit 01d36a4, "11 billion
  mask checks of which only 6 million pass") and parallel hash-table insertions and column sort (8ef3315), 3-9 Nov;
  `symbol.c` has 2 OpenMP pragmas in master, 0 in 0.11.0 (checked in the source).
- Memory +31-38 %.
- On these v3 nodes the linear algebra did not change; master's AVX-512 kernels can only show on znver4/spr nodes.
- Consequence for the assessment (Sec. 2 there): the "serial symbolic preprocessing" wall (72.6 % of the 23 h plane)
  is gone in master. If the plane behaves like the lines, the 23 h plane would take about 6-8 h (heuristic: the
  other phases unchanged). Plane runs with master: Sec. 3.

**Parser: the pitfall table on master** (`swarm/M84/pitfalls_master.py`, every case of
`qslib/tests/msolve_cases.py` PITFALLS run with both builds, znver4 builds on the login node;
`swarm/M84/runs/pitfalls_master.txt`):
- now refused with exit status 1 (no longer silent): coefficient not first, fractions in characteristic p, undeclared
  variables, `**`, parentheses, a variable twice in a term, juxtaposition, decimals, `1e3`, `+-` and `--`, `2*-x`, a
  blank or comment line, `x/2` in characteristic 0; 20 of the 30 silent rows; also a leading `+` (0.11.0:
  segmentation fault);
- **still silent on master** (exit 0, plausible wrong answer): like terms (`x+x-2`, `2*x+3*x`, `x-1+1+y`, also in
  characteristic 0), a zero coefficient not written first (`y-1+0*x`), coefficients >= 2^31 (first-written ones are
  truncated) and >= 2^63; 10 rows (open upstream pull requests #386 "Reject more malformed inputs in the term
  parser" and #406 "Reject coefficients out of range in the term parser", GitHub API, 23 Nov);
- **new on master:** `y-1+0*x` in characteristic 0 is now silently misread (0.11.0 span and flooded stderr): 11
  silent rows in all;
- unchanged: an empty list or the polynomial `0` give exit status 0 and no output;
- a characteristic above 2^31 is accepted with `-g` (2^31 + 11: the right basis); master computes with 64-bit
  coefficients there.
So `qslib`'s linter stays mandatory (K39) for both builds; the pitfall table in `qslib/README.md` needs a master
column if master is adopted.

**Options new in master** (`msolve -h` of the build, diffed against 0.11.0):
- `--elim-drl 0|1|2`: with `-e`, a DRL basis first, then the elimination order through a tracer. **Default 2 = on
  whenever there are at least as many equations as variables and more than one eliminated variable**, so a master
  `-e` run is not the same computation as a 0.11.0 one; `--elim-drl 0` reproduces 0.11.0.
- characteristics >= 2^31 (to 2^52) for `-g` only; GF(16), GF(256) and the Boolean ring for `-g`;
- `-i` (the first generators are already a DRL basis; with `-n` or `-C` only), `--random-seed`, p-adic lifting
  controls (`--lifting-param`, `--hensel-*`), `--dense-route`;
- `-S` still restricted to 32-bit primes; `-q` unchanged in the help (not tested here).

**Not yet run:** master at plane size (Sec. 3); master on a znver4 compute node (AVX-512 linear algebra on AMD).

## 2. Checkpointing msolve with DMTCP

**Availability.** Engaging has no DMTCP module (`module spider dmtcp`: nothing). `/usr/sbin/criu` 3.18 exists on the
login node, but `criu check` refuses to run without CAP_SYS_ADMIN or CAP_CHECKPOINT_RESTORE, which the binary does
not carry (`getcap`: none). DMTCP v4.2.0 (26 Jun 2026) builds in `~/opt/dmtcp-v4.2.0` in 35 s with the
login node's g++ 12.2 (`swarm/M84/cluster/build_dmtcp.sh`, `swarm/M84/runs/build_dmtcp.txt`).

**Driver** `swarm/M84/cluster/msolve_ckpt.sbatch` (usage at its top): one DMTCP coordinator per job segment on a
random port, msolve launched under `dmtcp_launch --no-gzip --ckptdir <out>/<tag>.ckpt`, a checkpoint every
`<interval>` seconds; when it starts and finds an image in that directory (after a requeue, or when the same command
is submitted again) it restores the newest one with `dmtcp_restart` if the node's CPU signature (model name and flag
set) equals the first start's, otherwise it starts from scratch.
`#SBATCH --requeue --open-mode=append`; the msolve log is appended across segments; a done marker stops a finished run
from rerunning. DMTCP writes each image to a temporary file and renames it (source: `ckptserializer.cpp`), so a kill
during a write leaves the previous image intact.

**Test** (jobs 30255680 (cancelled, see below), 30256263; reference 30255679): msolve 0.11.0, the IIA10W generic line
in the Kummer order (2,4,1,1,2) at 65521 (`l1_k24112_p65521.ms`, sha256 2f975d23), `-g 2 -l 2 -m 300 -t 4`.
- Reference without DMTCP (node1292, EPYC 7352): `[1]` in 1634 s, 4.2 GB.
- Under DMTCP on node1395 (Xeon Gold 6230): checkpoints at 5 and 10 min, images of 1.21 GB and 1.91 GB, each written
  in 2-5 s while the 4 OpenMP threads ran. The first attempt (30255680, on an EPYC 7352 like the reference) kept pace
  with the reference: 273 against 257 lines of F4 log after 5 min.
- `scontrol requeue` at 18:35:27, after the second image; then the job was confined to the other nodes of the same
  layout (node1375-1398 without node1395). It waited 16 min in the queue, started on node1375 (Xeon Gold 6230, same
  CPU signature), restored the 18:35:04 image and **finished in 7 min 26 s with `[1]`, 52635 pairs reduced and 32940
  zero reductions, identical to the reference run** (job log `swarm/M84/runs/ckpt_test_slurm.txt`). The restored run
  kept checkpointing (one more image, 2.1 GB). So checkpoint, requeue and restore on another node work for an
  OpenMP msolve run (numerical fact about this run).
- **Continuation past a time limit** (jobs 30260678, 30260679, same input and options, an image every 120 s): job A
  was killed at its 7 min limit (TIMEOUT); job B, the same command submitted with `--dependency=afternotok:A` and
  confined to the same node type, started 8 min later on node1388, restored A's last image (19:25:25, 1.2 GB) and
  finished in 15 min 34 s with `[1]` and again 52635 / 32940 pairs, identical to the reference
  (`swarm/M84/runs/ckcont_test_slurm.txt`). So a run can be carried past the 48 h limit by resubmitting the same
  command on the same checkpoint directory.
- msolve's own timing lines span the downtime after a restore (overall(elapsed) 2015.7 s for 17.9 min of computing;
  the CPU time is wrong): read times from `<tag>.time.<n>` and Slurm, not from msolve's TIMINGS block.
- Lesson (cost one cancelled job): the coordinator's `--ckptdir` only places the restart script; without
  `--ckptdir` at `dmtcp_launch` the images go to the job's working directory, i.e. the git checkout. Fixed in the
  driver.

**Restrictions.**
- Same CPU type for a restore (a design choice, not tested across types): the image holds code compiled for the
  node (`-march` builds) and the library routines glibc selected at start (AVX-512 variants where the CPU has
  them), which can fault on another CPU. The driver refuses a restore on a different CPU signature and starts from
  scratch instead. To keep restarts on one type, submit with `--exclude` of the other types (as done for the test)
  or accept the fallback.
- Images are as large as msolve's memory (1.2-4.1 GB in the tests): about 110-160 GB for the (ii-a) plane; at the
  0.5 GB/s seen here, 4-6 min per image (heuristic), so an interval of 2-4 h costs 2-5 % (heuristic). Scratch has
  231 TB free and no small quota.
- Preemption gives no grace time for a final image: what is lost is the time since the last periodic image.

## 3. The pair cap at plane size, and master at plane size

Plane jobs (all on `mit_preemptable`; every one waited on priority, our jobs at about 31k against 370k-416k ahead):
- 30259526 M84-pcapck-65521: msolve 0.11.0, M61's IIA10W plane at 65521 (sha256 8b94098f, M61's input) with no pair
  cap (`-m 0`), under the DMTCP driver (an image every 2 h), 16 cores, 380G, 48 h. Reference: `-m 300`, `[1]` in
  22 h 59, 111 GB (`rounds/R10/cluster_out/M61_IIA10W/`). It replaced 30255295 (the same run without checkpoints
  and with an RSS sampler, `swarm/M84/cluster/pcap_job.sh`), cancelled while still pending once task 2 worked. Peak
  memory while it runs: `sstat -j 30259526.batch -o MaxRSS`.
- 30256470 / 30256472 M84-mplane-65521 / 65519: msolve master on the same plane at `-m 300` (M61's settings, via
  `pcap_job.sh` with the calibration line first), at 65521 (against the 23 h reference) and 65519 (open at 0.11.0:
  one run hit msolve's 84000 s cap, one was cancelled by another uid, one is running as M61-IIA10W-65519d); 16
  cores, lowered to 250G and 24 h while pending (expected peak about 145-155 GB, heuristic).

The reference's F4 trend for comparing a run that has not ended (`swarm/M84/f4trend.py` on the reference log):

| Wall time | Rounds | Degree | Pairs in list | New / zero so far | Largest matrix so far | CPU/real |
|---|---|---|---|---|---|---|
| 1 h | 867 | 28 | 18302 | 12983 / 17516 | 119525 x 328834 at 2.88 % | 1.75 |
| 2 h | 1058 | 29 | 77529 | 31836 / 20592 | the same | 2.17 |
| 3 h | 1122 | 28 | 135504 | 50846 / 20593 | 62381 x 211179 at 11.8 % | 2.54 |
| 6 h | 1238 | 27 | 183594 | 85653 / 20595 | 65234 x 221857 at 15.6 % | 2.93 |
| 12 h | 1768 | 24 | 110732 | 174210 / 48085 | the same | 2.73 |
| end, 22 h 59 | 2397 | 6 | 23945 | 227905 / 174235 | 543070 x 594454 at 3.93 % | 2.10 |

**Outcome by 21:00.** All three started 19:43-19:49 (after 1.5 h in the queue) and are running at hand-back.
- **`-m 0`, 0.11.0 (30259526)**, node3600 (Xeon Platinum 8562Y+, spr build; 0.11.0 ran the l1 line on this CPU
  family at the reference node's speed, 175-179 s against 168.7 s). F4 progress at equal wall time against the
  reference (`f4trend.py` on both logs; numerical facts about these two runs on two nodes):

  | Wall | Reference `-m 300`: pairs selected / new / zero | `-m 0`: pairs selected / new / zero | `-m 0` CPU/real | `-m 0` peak RSS |
  |---|---|---|---|---|
  | 15 min | 16368 / 6635 / 9785 | 22040 / 8699 / 13410 | 3.5 | 6.3 GB |
  | 30 min | 20095 / 8475 / 11673 | 36778 / 15246 / 21640 | 3.9 | 10.3 GB |
  | 50 min | 23335 / 9572 / 13828 | 52577 / 23958 / 28956 | 4.6 | 12.1 GB (at 53 min) |

  The uncapped run had processed 2.25x the pairs of the capped one after 50 min, about what the reference had
  processed after 2 h, and kept 3.5-4.6 cores busy against 1.7-1.9. Its largest matrix so far, 103669 x 281199 at
  4.8 % (1.4e9 non-zeros), is a little larger than the reference's largest of its first hour (1.1e9). This is a
  trend, not a result: the reference's pace changed later (2-6 h added pairs fast), and the memory question is open
  until the run ends. Its
  first DMTCP image (at 2 h) will also time a plane-size image.
- **Master at 65521 (30256470)**, node5203 (Xeon 6767P, spr build): calibration line l1 38.2 s and 37.5 s (`[1]`;
  0.11.0 on the reference's node: 168.7 s). Plane since 19:44:52. The log file of a running gen_solve target stays
  empty (msolve's output is buffered on its way through the runner), so its F4 progress cannot be read; the RSS
  sampler (`out/M84/mplane_65521/rss.txt`): 4 GB at 3 min, 11 GB at 12 min, 18.2 GB at 56 min.
- **Master at 65519 (30256472)**, node4504 (Xeon Platinum 8562Y+): RSS 21.0 GB at 53 min of the plane.
- When they end, compare with `python swarm/M84/f4trend.py <msolve log>` against the table above (the reference log
  is `out/M61/IIA10W_65521/iiaW_65521_AN.ms.log`).

**A second line** (workstation, cores 16-19, msolve 0.11.0, `-g 2 -l 44 -t 4`, the IIA10W calibration line
l1, sha256 da614562, 65521; `swarm/M84/runs/msolve_l1_pcap_bench.txt`), next to the assessment's h0 = 1 line:

| Line | `-m 300` | `-m 0` | Ratio | Pairs reduced `-m 300` / `-m 0` | Peak RSS |
|---|---|---|---|---|---|
| h0 = 1 (assessment) | 185 s | 146 s | 1.27x | 27690 / 34509 | 0.94 / 1.06 GB |
| l1 (this lane) | 440 s | 416 s | 1.06x | 37219 / 40063 | 1.98 / 2.04 GB |

On the larger line the uncapped run's advantage shrank to 1.06x (on a loaded machine, load average 8-9: within the
noise), while it still reduced 8 % more pairs. Reading (heuristic): the gain of `-m 0` is the preprocessing it
avoids repeating; it does not grow with size on these two lines, and at plane size its memory, the open point,
is expected to be larger (all pairs of a degree in one matrix). With master, whose preprocessing is 20-25x
cheaper, the time side of the cap mostly disappears.

## 4. Trace learn/apply with Groebner.jl

**Setup.** Groebner.jl 0.10.11 installed into the default Julia 1.12 environment (`Pkg.add` with `PRESERVE_ALL`: only
additions, no existing package changed). Script `swarm/M84/gb_trace.jl` (reads our strict `.ms` format into
Groebner.jl's low-level interface, DRL in the order of line 1; modes `plain`, `trace`, `all`; tested on a toy at two
primes: learn, apply and plain bases equal). Input: the (ii-a) chart AN line h0 = 1, Kummer (2,4,1,1,2), the
assessment's benchmark (65521: sha256 893d02e9 = M61's input; the same command at 65519, 65497, 65479, 65449 and
2^31 - 1). Workstation cores 16-19 (E-cores), 4 threads, 4 GB cgroup cap. Logs `swarm/M84/runs/gb_*.txt`.

| Run | Wall | Peak RSS | Answer |
|---|---|---|---|
| msolve 0.11.0 `-l 44 -m 300` / `-m 0` (assessment, same cores) | 185 s / 146 s | 0.94 / 1.06 GB | `[1]` |
| msolve 0.11.0 `-l 44 -m 300`, this session, 65521 / 65519 (`runs/msolve_h1_bench.txt`) | 169.7 s / 174.8 s | 0.94 GB | `[1]` / `[1]`, the same F4 statistics at both primes |
| Groebner.jl plain `groebner`, 65521 / 65519 | 71.9 s / 72.1 s | 1.98 / 2.23 GB | `[1]` / `[1]` |
| Groebner.jl `groebner_learn` at 65521 | 472-482 s (6.6x the plain run) | 2.14-2.18 GB | `[1]` |
| `groebner_apply!` at 65521 (the learned input itself) | 123-127 s | 2.18 GB | `[1]`, flag true |
| `groebner_apply!` at 65519, 65497, 65479, 2^31 - 1 (same support) | 0.2-1.3 s | | **flag false: failed** |
| `groebner_apply!` at 65449 | | | refused: a coefficient vanishes mod 65449 (support differs) |
| learn at 65519; apply at 65497, 65479, 65521, 2^31 - 1 | learn 480 s; apply 0.2-1.4 s | 2.2 GB | **all failed** |
| learn at 2^31 - 1; apply at 2147483629 (both 31-bit) | learn 696 s; **apply 181-187 s** | 2.0 GB | **`[1]`, flag true** |
| Groebner.jl plain `groebner` at 2147483629 | 109.4 s | 2.05 GB | `[1]` |
| second line, l1 (da614562), 65521: msolve 0.11.0 `-m 300` / `-m 0` (Sec. 3) | 440 s / 416 s | 1.98 / 2.04 GB | `[1]` |
| l1: Groebner.jl plain `groebner` (`runs/gb_plain_l1.txt`) | 231.1 s | 4.35 GB | `[1]` |

Trace of the learn run: 209 F4 iterations; 57515 rows of the lower (S-pair) parts, of which 11856 kept for apply
(**79.4 % reduced to zero at 65521 and are not rebuilt in apply**); 785376 rows of the upper (reducer) parts, **all
rebuilt in apply**; 58879 columns at most; trace object 0.31 GB.

Reading:
- Does apply skip the zero reductions? Yes for the S-pair rows (79 % of them), not for the reducers, which are 14x
  more rows; and the plain run's randomized linear algebra already makes zero reductions cheap. On this input apply
  (123 s) is slower than a plain run (72 s), and learning costs 6.6 plain runs (numerical facts about these runs).
- **A trace learned at a 16-bit prime replays nowhere else; one learned at a 31-bit prime replays at another 31-bit
  prime.** Learned at 65521 or 65519, it failed at once at every other prime (8 of 8 learn/apply prime pairs with
  the same support, 2^31 - 1 among the targets); learned at 2^31 - 1, it replayed at 2147483629 with `[1]`.
  Reading (heuristic): a trace fixes the supports of all intermediate polynomials; an F4 run computes on the order
  of 1e7 coefficients,
  so at p near 2^16 some hundred of them vanish by accident and the path differs from prime to prime (learning at
  65519 recorded one reducer row fewer than at 65521; msolve's counts of pairs and zero reductions are equal at the
  two primes, so the differences are in the supports, not in the pair structure), while at p near 2^31 that is
  rare. Groebner.jl reports the failure (flag false), so nothing wrong is returned; the caller reruns plainly.
- Even where it replays, the trace does not pay here: apply at 2147483629 took 181-187 s, a plain run at the same
  prime 109 s (and 72 s at 65521).
- For msolve this means: our runs use p = 65521 and 65519 (16-bit arithmetic, `-l 44` sound above 2^15); a trace
  for second primes would force 31-bit primes on both, costing their slower arithmetic.
- Groebner.jl's plain F4 was 1.8-2.6x faster than msolve 0.11.0 on these cores on both lines, with about twice the
  memory; msolve master was 4-6x faster than 0.11.0 on the same two lines (Sec. 1, on cluster nodes), so master is
  the faster engine.
- Verdict for our use: no gain from Groebner.jl's trace on this line (numerical facts about these runs); Groebner.jl
  is a useful independent engine (a second F4 implementation, K40) for lines and small planes, not a way to cheapen
  second primes.

## 5. Scoping a msolve fork

(a) **Prime-field trace.** What exists (master source; the sub-agent's reading, key claims re-checked):
- msolve has a tracer (`data.h` `trace_t`, `td_t`; learning inside `f4.c:run_f4`, rows of the useful reductions and
  the reducers they used recorded by `tools.c:construct_trace`; application builds the matrix rows directly in
  `symbol.c:generate_matrix_from_trace` and skips pair update, pair selection, reducer search, zero rows and
  rounds without new elements). It is used only for computations over Q (one prime learns, the others apply).
- **It is off for F_p input by construction:** `f4.c:375-387` learns only when the computation's field differs from
  the input's (`gmd->fc != fc`) and only with exact linear algebra (`-l < 40`); our F_p runs never trace. No option,
  no serialisation (the trace lives in memory). Upstream PR #411 (open, 23 Nov, GitHub API): "The trace is learned
  modulo a prime of 31 bits and applied modulo primes of 52 bits", for Groebner bases over Q.
- Its checks (a traced row that reduces to zero, a different number or leading term of new elements) catch a bad
  prime only where the trace looks; a pivot that appears at p2 in a row the trace dropped is not seen. So **a `[1]`
  obtained by applying a trace certifies itself** (every replayed row is a multiple of an ideal element at p2), **a
  non-`[1]` does not**.

Patch (a) in two sizes (person-days for an agent lane, estimates):
- minimal: a driver that reads the input over Q (integer coefficients), learns at p1 and applies at further primes
  inside one process, through the exported `core_gba` (no engine change): 1.5-2.5 days with tests;
- full: trace dump/load (format with a header and index remapping), parameter points of one support, parallel row
  generation in the application, learning compatible with `-l 44`: 13-17 days, plus about a day per month to follow
  upstream (`f4.c`, `symbol.c`, `hash.c`, `data.h` are the most active files: 11.8k lines changed in `neogb` in 6.5
  weeks).
- trace size at plane scale (estimate): 1-3 GB raw for 1e8 traced rows, plus the bit arrays master keeps (3-8 GB).

(b) **Parallel symbolic preprocessing: already in master** (Sec. 1: about 20x on our lines). Nothing to write; what
stays serial (pair sort, multiplier insertion while learning, row generation in trace application) is small and
belongs upstream.

Risks of any fork: silent wrong answers from row-building or index-remapping bugs; one unreleased engine producing
both primes (a common mode, K40); upstream divergence. Test plan: `make check`; equivalence with plain runs on
cyclic/katsura/eco and our lines at several primes; random `[1]` systems; brute-forced unlucky primes; 1 vs 16
threads; ThreadSanitizer; at scale one plane pair 65521 -> 65519.

**Recommendation: no fork now.**
- (b) is done upstream (master).
- (a) would serve second primes and censuses of one support. Against it, from this lane's measurements: on our line
  a trace transferred only between 31-bit primes (Sec. 4), so a msolve trace would force 31-bit primes on both runs
  (msolve's 32-bit linear algebra instead of the 16-bit one we use at 65521/65519); even where it replayed it was
  slower than a plain run; a replayed non-`[1]` is not certified; and master already made the plain second-prime
  run 4-6x cheaper.
- If second primes or censuses become the bottleneck again on master, the cheapest test is the minimal in-process
  driver (1.5-2.5 person-days) on master's tracer, learning and applying at 31-bit primes, on the h0 = 1 line first.
  Ask upstream before writing it (PR #411 builds the same machinery over Q).

## 6. What the orchestrator should change (proposals)

1. **Use msolve master for new long F_p runs, as a second engine.** It is unreleased: treat a master `[1]` like any
   CLAIM and keep 0.11.0 for the cross-check of decisive answers (a bug in one engine must not decide a statement
   alone, `rules/COMMON.md`). How, without touching running drivers: `bash swarm/M84/cluster/with_master.sh <command>`
   inside `shell_job.sbatch` (puts master first on PATH and logs which binary ran), or `MSOLVE_VER=master` with
   `msolve_ckpt.sbatch`; or a copy of `shell_job.sbatch` with a version switch. Record the binary path, never
   `msolve -V`. For `-e` runs decide on `--elim-drl` explicitly (`--elim-drl 0` = 0.11.0's computation).
2. **`qslib`:** the pitfall table in `qslib/README.md` gets a master column (`swarm/M84/runs/pitfalls_master.txt`).
   `qslib/tests/test_msolve_live.py` pins 0.11.0 through `msolve -V`, which master also answers with 0.11.0: with
   master on PATH the pinned pitfall tests would run against master and fail on the 20 rows master now refuses.
   Key the pin on the binary (e.g. a `--help` line that changed) before putting master on PATH anywhere the tests run.
3. **`rules/CLUSTER.md`:** "a preempted job ... restarts FROM SCRATCH (msolve cannot checkpoint)" is no longer true:
   for runs over about 12 h on `mit_preemptable` use `swarm/M84/cluster/msolve_ckpt.sbatch` (interval 2-4 h;
   restores only on the same CPU type, so exclude the other types if the run matters; delete `<tag>.ckpt/` after the
   run). It also continues a run past the 48 h limit (resubmit the same command). It runs msolve directly: lint the
   input first, read the answer with `python -m qslib.msolve answer`. The first plane-size use (30259526) will show
   the image time at 100+ GB.
4. **Pair cap:** keep `-m 300` as the default until the queued `-m 0` plane run ends (memory is the open point).
   With master the cap costs less time, since what it repeats each round (the symbolic preprocessing) became cheap.
5. **Groebner.jl:** installed (0.10.11, default Julia environment); use `swarm/M84/gb_trace.jl plain` as an
   independent F4 engine on lines (K40-type cross-checks), not its trace.
6. **Knowledge items (orchestrator's decision):** master's 20-25x faster symbolic preprocessing and what it does to
   the assessment's ranking; DMTCP works with the same-CPU restriction; Groebner.jl traces do not transfer between
   our primes; master's parser status (the 11 silent rows).
7. **Upstream:** the issue the assessment proposed is now smaller: the preprocessing is solved in master. What is
   left to ask: an F_p learn/apply path with a trace dump (PR #411 goes in that direction over Q); the parser fixes
   are open pull requests (#386, #406), to which the new case (`0*x` not first in characteristic 0, read silently)
   can be reported.
