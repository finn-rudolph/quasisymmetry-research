# Round 23: cluster requests and jobs

Append only. Rows: `| time | request | event | job IDs | details |`; events REQ (a lane, via `swarm/sw ask`), SUB, OUT,
NOTE (orchestrator); times from `date '+%m-%d %H:%M'` or `swarm/ORCH/cluster_out.py`, which also copies the stripped
logs cited as evidence into `rounds/R<n>/cluster_out/<lane>_<request>/`. Request names are `<lane>/<request>`, the
request itself is the section `<request>` of `swarm/<lane>/cluster/README.md`. Rules: `rules/CLUSTER.md`. Jobs
submitted in earlier rounds: `rounds/R1-R7/JOBS.md`, `rounds/R<k>/JOBS.md` (their outcomes are logged here when they
report).

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 12-13 10:07 | - | NOTE | - | Round 23 log opened. Jobs of earlier rounds still running: one NOTE row each below (squeue at 12-13 10:07; add what an answer means and what follows where a row lacks it) |
| 12-13 10:07 | ORCH/comparator | NOTE | 32790516 | RUNNING at the opening (job ORCH-comparator). From R22's NOTE row 12-13 09:10: RUNNING at R22 close after one preemption. The latest log shows lean4lean. Carry this separate check of QS.N to the next round. Exit 0 requires all six kernels and the axiom check. |
| 12-13 18:19 | ORCH/comparator | NOTE | 32790516 | Last confirmed RUNNING at 13:34. Cluster login unavailable after workstation sleep. Completion and kernel verdicts unverified at close. Carry forward independently of R23. |
