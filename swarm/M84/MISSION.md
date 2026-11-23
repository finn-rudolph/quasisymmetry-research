Last updated 2026-11-23 18:20 by the orchestrator (Claude Opus 5.5)

# M84: solver infrastructure (the algorithms assessment's steps) and scoping a msolve fork

You are lane M84 (Claude Opus, maximum effort). Rules: `rules/COMMON.md` (Setup, last item: wait in the foreground,
never end your turn while runs are going), `rules/LANE.md`, with the special rules below.

Cores 16-19 (`swarm/.state/M84.cores`), 3 GB per process locally. Kind: **engineering lane** (libraries, measurements).
**Time budget: 180 minutes, until 21:20.** No prior-art check: the algorithms assessment is the prior art
(`rounds/R10/algorithms/README.md`; read it first, all of it).

## Special rules (the user, 11-23)

- **Cluster:** you may use MIT Engaging yourself (read `rules/CLUSTER.md`: Access, Partitions, Submitting). ssh only as
  `timeout 60 ssh -o BatchMode=yes engaging '...'` (`timeout 200` for slow commands); if ssh says "Permission denied",
  do not retry: SendMessage one line to `main` and go on locally. Builds go into `~/opt/` on the cluster (next to the
  msolve 0.11 builds; never overwrite or modify them: running jobs use them). Jobs: names `M84-<tag>`, outputs under
  `~/orcd/scratch/orch/out/M84/`, at most 10 of your jobs at once, touch only `M84-*` jobs. For scripts the jobs run:
  `swarm/sw commit M84 "..."`, then `git push -q origin swarm` (the only git command you may run), then on the
  cluster `cd ~/orcd/scratch/orch/mhd && git pull -q --ff-only origin swarm`. Never edit files in that checkout by
  hand, and never edit an existing driver in `swarm/ORCH/cluster/` or `qslib/cluster/` (running jobs read them): new
  drivers go into `swarm/M84/cluster/`. Log every job in `swarm/M84/cluster/JOBS.md` (time from `date`, IDs, command,
  resources, outcome). Strip user names and home paths from anything that enters the repository (`rules/CLUSTER.md`,
  Access); never commit a cluster user name, home path or e-mail.
- **Julia:** you may install Groebner.jl (`Pkg.add("Groebner")`) into the default Julia environment on the
  workstation (the user's yes, 11-23); record its version. Install nothing else.
- **Write** only inside `swarm/M84/` and `rounds/R10/algorithms/` (your report `INFRA.md` there). No bulletin posts
  needed; `swarm/sw commit M84` is enough.

## Tasks (the user chose all four, 11-23), then the scoping

1. **msolve master as a second build.** Build msolve's current development version on the cluster in
   `~/opt/msolve-master-<arch>` for the CPU types the drivers pick (`swarm/ORCH/cluster/shell_job.sbatch`: znver4,
   spr, v3). Rerun two known `[1]` inputs with both builds (lint first, `python -m qslib.msolve lint`), same options;
   compare answers, time, memory. Note the master's new options (`--elim-drl`, primes to 2^52) and parser changes
   against the pitfall table in `qslib/README.md`.
2. **Checkpointing.** Is DMTCP (or another checkpointer, e.g. CRIU) available on Engaging (modules)? If not, can it
   be built in `~/opt`? Test checkpoint and restart of a 30-min msolve run, including a restart on another node after
   `scontrol requeue` of your own job. If it works, write a driver `swarm/M84/cluster/msolve_ckpt.sbatch` (periodic
   checkpoints, resume on requeue) with usage at the top.
3. **Pair cap.** The assessment measured `-m 0` 1.27x faster than `-m 300` locally (h0 = 1 line). Do the plane-size
   memory check on the cluster: M61's chart AN plane at 65521 (known `[1]` in 23 h at `-m 300`; command in
   `swarm/M61/cluster/README.md`, JOBS rows of M61/IIA10W), with `-m 0`, 16 cores, 380G, 48 h, mit_preemptable (with
   checkpointing if task 2 works by then). Report time and peak memory when it ends, or the trend at your budget.
4. **Trace learn/apply (Groebner.jl).** Learn at 65521, apply at 65519 on the h0 = 1 line (the input whose hash matches
   M61's; `rounds/R10/algorithms/` has the assessment's scripts); compare against msolve on the same input (answer,
   time, memory). Does apply skip the zero reductions that dominate our runs?
5. **Scoping a msolve fork (the user's question: "maybe just fork msolve and write it ourselves?").** From msolve's
   source (master), scope two patches: (a) a prime-field trace (learn once, apply at further primes and further
   parameter points of one support), (b) parallel symbolic preprocessing. For each: where in the code, what exists
   (msolve's tracer for computations over Q), the work in person-days for an agent lane, the risks, a test plan. Do
   not implement yet.

## Deliverable

`rounds/R10/algorithms/INFRA.md`: per task the result with evidence words (measurements are numerical facts about
runs; answers `[1]` are CLAIM about the input), commands, and what the orchestrator should change (defaults in
`qslib/README.md` / `rules/CLUSTER.md`, new drivers); the fork scoping with a recommendation. `NOTES.md` as you go;
`result.md` at the end with Next steps and the cluster jobs still running.
