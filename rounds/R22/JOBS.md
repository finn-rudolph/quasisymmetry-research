# Round 22: cluster requests and jobs

Append only. Rows: `| time | request | event | job IDs | details |`; events REQ (a lane, via `swarm/sw ask`), SUB, OUT,
NOTE (orchestrator); times from `date '+%m-%d %H:%M'` or `swarm/ORCH/cluster_out.py`, which also copies the stripped
logs cited as evidence into `rounds/R<n>/cluster_out/<lane>_<request>/`. Request names are `<lane>/<request>`, the
request itself is the section `<request>` of `swarm/<lane>/cluster/README.md`. Rules: `rules/CLUSTER.md`. Jobs
submitted in earlier rounds: `rounds/R1-R7/JOBS.md`, `rounds/R<k>/JOBS.md` (their outcomes are logged here when they
report).

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 12-12 20:42 | - | NOTE | - | Round 22 log opened. Jobs of earlier rounds still running: one NOTE row each below (squeue at 12-12 20:42; add what an answer means and what follows where a row lacks it) |
| 12-12 20:42 | ORCH/comparator | NOTE | 32790516 | RUNNING at the opening (job ORCH-comparator). From R21's NOTE row 12-12 20:25: RUNNING at the close after one preemption. The restarted run of `lake comparator --paranoid` on QS.N began at 12:35. The first kernel was still running at 20:25. Carry to the next round. Exit 0 requires all six kernels to accept the frozen statement and axiom check. |
| 12-13 09:10 | ORCH/comparator | NOTE | 32790516 | RUNNING at R22 close after one preemption. The latest log shows lean4lean. Carry this separate check of QS.N to the next round. Exit 0 requires all six kernels and the axiom check. |
