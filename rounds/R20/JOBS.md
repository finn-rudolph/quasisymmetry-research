# Round 20: cluster requests and jobs

Append only. Rows: `| time | request | event | job IDs | details |`; events REQ (a lane, via `swarm/sw ask`), SUB, OUT,
NOTE (orchestrator); times from `date '+%m-%d %H:%M'` or `swarm/ORCH/cluster_out.py`, which also copies the stripped
logs cited as evidence into `rounds/R<n>/cluster_out/<lane>_<request>/`. Request names are `<lane>/<request>`, the
request itself is the section `<request>` of `swarm/<lane>/cluster/README.md`. Rules: `rules/CLUSTER.md`. Jobs
submitted in earlier rounds: `rounds/R1-R7/JOBS.md`, `rounds/R<k>/JOBS.md` (their outcomes are logged here when they
report).

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 12-09 21:17 | - | NOTE | - | Round 20 log opened. Jobs of earlier rounds still running: one NOTE row each below (squeue at 12-09 21:17; add what an answer means and what follows where a row lacks it) |
| 12-09 21:17 | M173/p2_big | NOTE | 32445039 | RUNNING at the opening (job M173-p2-P2_minor560_135_kernelPk_c). Submitted in R19, SUB row 12-09 17:54: 4 jobs on mit_preemptable, 2 cores each, one per file as requested: P2_minor560_135/123_kernelPk_c 32 GB 2 h, P2_minor161/203_135_kernel_c 64 GB 1 h; command: `lake env lean` under /usr/bin/time -v in the cluster base project ~/lean/mathlib_base, inputs ../in/M173/p2_big/ (sha256 checked on both sid... |
| 12-10 13:55 | M173/p2_big | OUT | 32445039 | TIMEOUT (exit 0:0) on mit_preemptable, node1405, 2 cores, 32G; last start 12-09 20:03, end 12-09 22:03, elapsed 2 h 00 (limit 02:00:00); Restarts=1 (preempted or requeued; each restart from scratch); batch step peak 7.7 GB. No gen_solve output in the log; it ends: `[2026-12-09T22:03:40.045] error: *** JOB 32445039 ON node1405 CANCELLED AT 2026-12-09T22:03:40 DUE TO TIME LIMIT ***`. Logs `rounds/R20/cluster_out/M173_p2_big/p2_big_32445039.txt`. The one-theorem order-560 run with packed rows, variant 135 (kernelPk), comparison only: not finished within its 2 h limit after one preemption restart (peak 7.7 GB), like variant 123 (32445040). Nothing depends on it (M173 result.md §5, Pending); the accepted form stays the salted 5-segment run (23 s, M173 REVIEW verdict 4). No referee needed: no result to use. M173/p2_big has no job left. |
| 12-10 15:06 | X103/whole_checks | NOTE | - | X103's MEMORY lines (14:56, 15:00): the whole checks `QS.Proofs.ChartRowH04Division` and `QS.Proofs.ChartJetStepR6` killed at 4 GB on the workstation; asks 8-12 GB. The user (10 Dec): run them on the cluster. X103's commit 13c212934150114d6e3b265e0fcf07f7e5d2291f pushed to origin as branch X103; cluster worktree `~/orcd/scratch/orch/lean_X103` (detached at that commit), `lean/.lake/packages` linked to the base project's (Mathlib up to date there, checked with `lake build --no-build`) |
| 12-10 15:06 | X103/whole_checks | SUB | 32549242 | mit_preemptable, 8 cores, 32 GB, 2 h: `lake build` of each of the two modules (with their project imports) under /usr/bin/time -v, after a guard that Mathlib counts as built; logs `../out/X103/whole_checks/` |
