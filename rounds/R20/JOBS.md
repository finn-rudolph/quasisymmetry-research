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
