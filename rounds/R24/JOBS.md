# Round 24: cluster requests and jobs

Append only. Rows: `| time | request | event | job IDs | details |`; events REQ (a lane, via `swarm/sw ask`), SUB, OUT,
NOTE (orchestrator); times from `date '+%m-%d %H:%M'` or `swarm/ORCH/cluster_out.py`, which also copies the stripped
logs cited as evidence into `rounds/R<n>/cluster_out/<lane>_<request>/`. Request names are `<lane>/<request>`, the
request itself is the section `<request>` of `swarm/<lane>/cluster/README.md`. Rules: `rules/CLUSTER.md`. Jobs
submitted in earlier rounds: `rounds/R1-R7/JOBS.md`, `rounds/R<k>/JOBS.md` (their outcomes are logged here when they
report).

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 12-13 20:30 | - | NOTE | - | Round 24 log opened. Jobs of earlier rounds still running: one NOTE row each below (squeue at 12-13 20:30; add what an answer means and what follows where a row lacks it) |
| 12-13 20:30 | ORCH/comparator | NOTE | 32790516 | RUNNING at opening. Independent check of QS.N. Exit 0 requires all six kernels and the axiom check. On timeout split the kernels as in ORCH working memory. |
| 12-13 23:21 | ORCH/comparator | NOTE | 32790516 | Still running. The first five replay kernels have reported rejection. Con-leche and con-ron exhausted their computation budgets at QS.TStar.FixedCurvature.mixed_raw_mem. Default Lean replay pending. Slurm batch MaxRSS 314572072 KiB. The previous build and axiom audit passed separately. |
| 12-14 00:30 | ORCH/comparator | OUT | 32790516 | OUT_OF_MEMORY after 35 h 50 min 19 s on 8 cores, MaxRSS 314573388 KiB. Three memory kills. Comparator exit 1. Statement match and axiom whitelist passed. None of six kernels completed a successful replay. [Slurm summary](cluster_out/ORCH_comparator/final_32790516.txt) and [diagnosis](N_comparator.md). |
| 12-14 00:30 | ORCH/comparator | NOTE | 32790516 | Retained the identical first-run exports by hard link with SHA256SUMS at `out/ORCH/final/export-32790516/` on scratch. |
| 12-14 08:18 | M209/memspeed | REQ | - | Row-3 input check: M205 split vs coarse (3 checks) vs unsplit (1 check) at caps 4-64 GB, 2 cores each; does more memory buy speed (cap vs decomposition) (swarm/M209/cluster/README.md) |
| 12-14 08:58 | M209/fastcmp | REQ | - | Row-3 input check: M209 fast route (2 keyed kernel checks) vs M205 split, coarse and unsplit on ONE node at 32 GB (2 rounds), plus fast/split at 4 and 5 GB on that node (swarm/M209/cluster/README.md) (swarm/M209/cluster/README.md) |
| 12-14 09:01 | M209/fastone | REQ | - | Row-3 input check: M209 fast route in ONE kernel check without literals (FastOne.lean) at 16/32 GB, same node as fastcmp job 1 if possible (swarm/M209/cluster/README.md) (swarm/M209/cluster/README.md) |
