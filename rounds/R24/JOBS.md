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
| 12-14 07:48 | ORCH/cold | REQ | - | Measure the current pressure project with no local build cache at 3a42ddd. Use pinned Mathlib and include M205. No comparator. |
| 12-14 07:48 | ORCH/cold | SUB | 33058341 | Pressure project at 3a42ddd with cached dependencies. mit_preemptable, 4 cores, 48 GiB, 2 h. |
| 12-14 08:18 | M209/memspeed | REQ | - | Row-3 input check: M205 split vs coarse (3 checks) vs unsplit (1 check) at caps 4-64 GB, 2 cores each; does more memory buy speed (cap vs decomposition) (swarm/M209/cluster/README.md) |
| 12-14 08:19 | ORCH/cold | OUT | 33058341 | COMPLETED (exit 0:0) on mit_preemptable, node2007, 4 cores, 48G; start 12-14 07:51, end 12-14 08:18, elapsed 27 min (limit 02:00:00); no restart; batch step peak 8.2 GB. No gen_solve output in the log; it ends: `Project-cold check complete. Unfinished proofs are listed above.`; shell_job rc=0. Logs `rounds/R24/cluster_out/ORCH_cold/cold_33058341.txt`. Pressure project at 3a42ddd checked in 1587 s, 5232 declarations. The proof status table still includes named placeholders. |
| 12-14 08:19 | M209/memspeed | SUB | 33059457,33059458,33059459,33059460,33059461,33059462,33059463,33059464,33059465,33059466,33059467,33059468,33059469,33059470,33059471,33059472,33059473,33059474,33059475 | eabd0e7, identical Lean tree to 3a42ddd. Reuse 33058341 imports. 19 jobs on mit_preemptable, 2 cores, 1 h each. Split 4/5/6/8/12/16/32/64 GiB, coarse 4/8/16/32/64, mono 8/16/32/64. Repeat split 16 and mono 32. Per-node file lock. |
