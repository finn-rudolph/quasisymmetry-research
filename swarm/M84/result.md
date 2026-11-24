Last updated 2026-11-23 19:08 by M84 (Claude Opus 5.5)

# M84 result: solver infrastructure and a msolve fork (engineering lane)

Report for the orchestrator and the user: `rounds/R10/algorithms/INFRA.md` (per task: result, evidence words,
commands, proposals). Jobs: `swarm/M84/cluster/JOBS.md`. Run logs: `swarm/M84/runs/`. Measurements are numerical
facts about single runs on shared nodes; `[1]` answers are CLAIM about their inputs; nothing is refereed.

## Results

1. **msolve master** (0ae16f24, 23 Nov) built for znver4, spr and v3 in `~/opt/msolve-master-<cpu>`
   (`cluster/build_master.sh`). On the two known-`[1]` lines (893d02e9, da614562), 14 runs on two node types: same
   answers and F4 statistics as 0.11.0, 4.2-6.1x faster, symbolic preprocessing 20-25x faster, memory +30-38 %
   (`runs/cmp_seg0.txt`, `runs/cmp_spr.txt`). `make check` 97/97 for all three builds (`runs/makecheck_login.txt`,
   `runs/cmp_spr.txt`). Pitfall table (`pitfalls_master.py`, `runs/pitfalls_master.txt`): 20 of 30 silent
   misreadings now refused; 10 still silent (like terms, zero coefficient not first, coefficients >= 2^31 / 2^63);
   one new (`0*x` not first in characteristic 0). `-V` prints 0.11.0; `--elim-drl` defaults to on for `-e` runs.
2. **DMTCP** v4.2.0 in `~/opt/dmtcp-v4.2.0`; driver `cluster/msolve_ckpt.sbatch`. Checkpoint every 300 s,
   `scontrol requeue`, restore on another node of the same CPU model: same answer and F4 statistics as the reference
   (`runs/ckpt_test_slurm.txt`; jobs 30256263, 30255679).
3. **Pair cap at plane size:** not measured; the plane jobs did not start before 21:00 (priority).
4. **Groebner.jl** 0.10.11 (default Julia env): plain F4 72 s / 2.0-2.2 GB on the h0 = 1 line (msolve 0.11.0
   146-185 s); learn 472-482 s; apply at the learned prime 123-127 s; apply at any other prime fails at once
   (learned at 65521 or at 65519; applied at 65519, 65497, 65479, 65521, 2^31 - 1). Trace drops the 79 % of S-pair
   rows that reduced to zero, rebuilds all 785k reducer rows. (`gb_trace.jl`, `runs/gb_*.txt`)
5. **Fork scoping:** (b) is in master already; (a) about 2 person-days minimal (in-process learn/apply on msolve's
   existing tracer, which is off for F_p input by construction, `f4.c` 375-387), 2-3 weeks with a trace dump;
   recommendation: no fork now (INFRA.md Sec. 5).

## What failed and why

- First DMTCP job (30255680): images went to the job's working directory (the cluster checkout); `dmtcp_launch`
  needs `--ckptdir` itself. Cancelled, image deleted, driver fixed.
- The cmp job was preempted once (restarted from scratch; the first segment's output was saved).
- Groebner.jl traces do not transfer between our primes (above).

## Cluster jobs still running or queued at the end

(see the last section; updated at hand-back)

## Next steps

- When 30256470 (master, plane, 65521) ends: compare time and memory with the 23 h / 111 GB reference
  (`swarm/M84/f4trend.py` on the logs); 6-8 h expected (heuristic), 250G.
- When 30256472 (master, plane, 65519) ends: its answer is a CLAIM from an unreleased engine; cross-check with
  0.11.0 (M61-IIA10W-65519d) before it changes a fact.
- When 30259526 (0.11.0, plane, `-m 0`, checkpointed) runs: image write time at 100+ GB, `sstat` MaxRSS trend; the
  pair-cap answer (time and peak against `-m 300`).
- Master on znver4/spr nodes for the linear-algebra-bound E_T line runs (AVX-512 kernels): one 16-core job per run,
  hours.
- Before using master in `qslib`'s tests: key the 0.11.0 pin on the binary, not on `-V` (INFRA.md Sec. 6).

## What this says about the structure (heuristic)

- The assessment's "implementation-bound" diagnosis of the (ii-a) plane runs is confirmed and resolved upstream: the
  serial cost was the reducer search (a linear scan over all lead-monomial masks), which our systems, with 1e5 basis
  elements, hit hard; master indexes it. What remains is linear algebra on matrices with many zero reductions (59 %
  of msolve's pairs, 79 % of Groebner.jl's S-pair rows on the same line): the redundancy of the overdetermined
  stages (T-D syzygy) seen by a second engine.
- Traces learned at a 16-bit prime do not replay elsewhere on our line, (31-bit test: INFRA.md Sec. 4).

## New ideas, unexplained observations

- Checkpointed runs can continue past the 48 h limit (resubmit on the same checkpoint directory): longer caps for
  the runs that died at 84000-168000 s.
- Unexplained: Groebner.jl's learn at 65519 recorded 785375 reducer rows, at 65521 785376: the F4 path differs by
  one reducer between the two primes.
