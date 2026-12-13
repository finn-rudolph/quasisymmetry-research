# Round 21: cluster requests and jobs

Append only. Rows: `| time | request | event | job IDs | details |`; events REQ (a lane, via `swarm/sw ask`), SUB, OUT,
NOTE (orchestrator); times from `date '+%m-%d %H:%M'` or `swarm/ORCH/cluster_out.py`, which also copies the stripped
logs cited as evidence into `rounds/R<n>/cluster_out/<lane>_<request>/`. Request names are `<lane>/<request>`, the
request itself is the section `<request>` of `swarm/<lane>/cluster/README.md`. Rules: `rules/CLUSTER.md`. Jobs
submitted in earlier rounds: `rounds/R1-R7/JOBS.md`, `rounds/R<k>/JOBS.md` (their outcomes are logged here when they
report).

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 12-12 11:44 | - | NOTE | - | Round 21 log opened. Jobs of earlier rounds still running: one NOTE row each below (squeue at 12-12 11:44; add what an answer means and what follows where a row lacks it) |
| 12-12 11:44 | ORCH/comparator | NOTE | 32790516 | RUNNING at the opening (job ORCH-comparator, submitted 12-12 10:58 after R20's close, so in no JOBS.md): `lake comparator --paranoid` on QS.N (`swarm/ORCH/final/run.sh`, tree `swarm/ORCH/final_tree.sh` at dc8f180 + the challenge of 783c368), 48 h, 300G, fast nodes; exit 0 = all six kernels accept QS.N.proof against the frozen statement with only the three standard axioms; out `out/ORCH/final/slurm-32790516-paranoid.out` |
| 12-12 20:25 | ORCH/comparator | NOTE | 32790516 | RUNNING at the close after one preemption. The restarted run of `lake comparator --paranoid` on QS.N began at 12:35. The first kernel was still running at 20:25. Carry to the next round. Exit 0 requires all six kernels to accept the frozen statement and axiom check. |
