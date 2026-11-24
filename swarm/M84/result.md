Last updated 2026-11-23 20:42 by M84 (Claude Opus 5.5)

# M84 result: solver infrastructure and a msolve fork (engineering lane)

Report for the orchestrator and the user: `rounds/R10/algorithms/INFRA.md` (per task: result, evidence words,
commands, proposals in Sec. 6). Jobs: `swarm/M84/cluster/JOBS.md`. Run logs: `swarm/M84/runs/`. Measurements are
numerical facts about single runs on shared nodes; `[1]` answers are CLAIM about their inputs; nothing is refereed.

## Results

1. **msolve master** (0ae16f24, 23 Nov) built for znver4, spr and v3 in `~/opt/msolve-master-<cpu>`
   (`cluster/build_master.sh`). On the two known-`[1]` lines (893d02e9, da614562), 14 runs on two node types: same
   answers and F4 statistics as 0.11.0, 4.2-6.1x faster; symbolic preprocessing 20-25x faster; memory +30-38 %
   (`runs/cmp_seg0.txt`, `runs/cmp_spr.txt`). `make check` 97/97 for all three builds (`runs/makecheck_login.txt`,
   `runs/cmp_spr.txt`). Pitfall table (`pitfalls_master.py`, `runs/pitfalls_master.txt`): 20 of 30 silent
   misreadings now refused; 10 still silent (like terms, zero coefficient not first, coefficients >= 2^31 / 2^63);
   one new (`0*x` not first in characteristic 0). `-V` prints 0.11.0; `--elim-drl` defaults to on for `-e` runs.
2. **DMTCP** v4.2.0 in `~/opt/dmtcp-v4.2.0`; driver `cluster/msolve_ckpt.sbatch`. Checkpoint every 300 s,
   `scontrol requeue`, restore on another node of the same CPU model: same answer and F4 statistics as the reference
   (`runs/ckpt_test_slurm.txt`; jobs 30256263, 30255679). Continuation past a time limit: job A killed at its
   7 min limit, job B (the same command, afternotok) restored A's image and ended with the same answer and
   statistics (`runs/ckcont_test_slurm.txt`; jobs 30260678, 30260679).
3. **Pair cap at plane size: a trend, no result yet.** The checkpointed `-m 0` plane run (0.11.0, 30259526) started
   19:49 after 1.5 h in the queue; after 50 min it had processed 2.25x the pairs of the `-m 300` reference at the same
   time (52577 against 23335 selected), 4.6 against 1.7 cores busy, 12.1 GB (`f4trend.py`; INFRA.md Sec. 3). On
   lines, `-m 0` gained 1.27x (h0 = 1) and 1.06x (l1, `runs/msolve_l1_pcap_bench.txt`).
4. **Groebner.jl** 0.10.11 (default Julia env): plain F4 72 s / 2.0-2.2 GB on the h0 = 1 line (msolve 0.11.0:
   170-175 s / 0.94 GB on the same cores); learn 472-482 s; apply at the learned prime 123-127 s; a trace learned at
   65521 or 65519 fails at once at every other prime (8 of 8 pairs); learned at 2^31 - 1 it replays at 2147483629
   (181-187 s, against 109 s for a plain run there). Trace drops the 79 % of S-pair rows that reduced to zero,
   rebuilds all 785k reducer rows. On the l1 line, Groebner.jl plain took 231 s / 4.35 GB against msolve 0.11.0's
   416-440 s / 2.0 GB. (`gb_trace.jl`, `runs/gb_*.txt`, `runs/msolve_h1_bench.txt`)
5. **Fork scoping:** (b) is in master already; (a) about 2 person-days minimal (in-process learn/apply on msolve's
   tracer, which is off for F_p input by construction, `f4.c` 375-387), 2-3 weeks with a trace dump; recommendation:
   no fork now (INFRA.md Sec. 5).

## What failed and why

- First DMTCP job (30255680): images went to the job's working directory (the cluster checkout); `dmtcp_launch`
  needs `--ckptdir` itself. Cancelled after 5 min, the 1.2 GB image deleted from the checkout, driver fixed.
- The comparison job was preempted once (restarted from scratch on another node type; the first segment's output
  was saved and is used).
- Groebner.jl traces do not transfer between our 16-bit primes (above); its first long run was killed by me because
  its output was buffered (no result lost; rerun with flushing).
- Task 3 has no plane-size result within the budget: the plane jobs waited 1.5 h in the queue.

## Cluster jobs still running at the end (all mit_preemptable, outputs under `out/M84/`)

- 30256470 M84-mplane-65521: master, IIA10W plane at 65521, `-m 300`; node5203 since 19:43 (plane since 19:44:52);
  16 cores, 250G, 24 h. Running at hand-back: calibration l1 37.5-38.2 s `[1]`; RSS 18.2 GB at 56 min of the plane;
  its msolve log appears only when the target ends.
- 30256472 M84-mplane-65519: master, the same plane at 65519; node4504 since 19:46; 16 cores, 250G, 24 h. Running
  at hand-back: RSS 21.0 GB at 53 min of the plane.
- 30259526 M84-pcapck-65521: 0.11.0, the plane at 65521, `-m 0`, DMTCP image every 2 h; node3600 since 19:48:54;
  16 cores, 380G, 48 h. Running at hand-back (53 min, 12.1 GB); first DMTCP image at about 21:49.
- Delete after they end: `out/M84/*/*.ckpt/ckpt_*.dmtcp` (as large as msolve's memory).

## Next steps

- 30256470 (master, plane, 65521) when it ends: time and memory against the 23 h / 111 GB reference
  (`python swarm/M84/f4trend.py <log>` gives the trend at equal wall times); 6-8 h expected (heuristic).
- 30256472 (master, plane, 65519): its answer is a CLAIM from an unreleased engine; cross-check with 0.11.0
  (M61-IIA10W-65519d) before it changes a fact.
- 30259526 (0.11.0, plane, `-m 0`, checkpointed): the pair-cap answer (time and peak against `-m 300`) and the image
  write time at 100+ GB; `sstat -j 30259526.batch -o MaxRSS` while it runs.
- Master on znver4 nodes and on the linear-algebra-bound E_T line runs (AVX-512 kernels): one 16-core job per run,
  hours each; untested here.
- Before master enters `qslib`'s test runs: key the 0.11.0 pin on the binary, not on `-V` (INFRA.md Sec. 6).
- If second primes become the bottleneck on master: the minimal msolve F_p trace driver at 31-bit primes,
  1.5-2.5 person-days, after asking upstream.

## What this says about the structure (heuristic)

- The assessment's "implementation-bound" diagnosis of the (ii-a) plane runs is confirmed and resolved upstream: the
  serial cost was the reducer search (a linear scan over the lead-monomial masks), which our systems, with about
  1e5 basis elements, hit hard; master indexes it. What remains is linear algebra on matrices with many zero
  reductions (59 % of msolve's pairs, 79 % of Groebner.jl's S-pair rows on the same line): the redundancy of the
  overdetermined stages (T-D syzygy), now seen by a second engine.
- F4 paths on our inputs are not stable across primes near 2^16: a Groebner.jl trace learned at one such prime
  replays at no other, while traces between 31-bit primes replay. With on the order of 1e7 intermediate
  coefficients, a 16-bit prime makes accidental zeros in the supports (heuristic). Any trace-based second-prime
  scheme for us needs 31-bit primes.

## New ideas; observations not explained

- Checkpointed runs can continue past the 48 h limit by resubmitting the same command: longer caps for the runs that
  stopped at msolve's 84000-168000 s caps.
- With master, the `-m` cap's time penalty (repeated preprocessing) should mostly vanish; the cap may become a pure
  memory knob.
- Unexplained: Groebner.jl's learn at 65519 recorded 785375 reducer rows, at 65521 and 2^31 - 1 785376, while
  msolve's counts of pairs and zero reductions are identical at 65519 and 65521.
- Unexplained: master's AVX-512 kernels gave only 1.1-1.2x in linear algebra on the spr node; whether it is more on
  linear-algebra-bound runs (E_T lines) is open.
