# Round 17: cluster requests and jobs

Append only. Rows: `| time | request | event | job IDs | details |`; events REQ (a lane, via `swarm/sw ask`), SUB, OUT,
NOTE (orchestrator); times from `date '+%m-%d %H:%M'` or `swarm/ORCH/cluster_out.py`, which also copies the stripped
logs cited as evidence into `rounds/R<n>/cluster_out/<lane>_<request>/`. Request names are `<lane>/<request>`, the
request itself is the section `<request>` of `swarm/<lane>/cluster/README.md`. Rules: `rules/CLUSTER.md`. Jobs
submitted in earlier rounds: `rounds/R1-R7/JOBS.md`, `rounds/R<k>/JOBS.md` (their outcomes are logged here when they
report).

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 12-05 22:03 | - | NOTE | - | Round 17 log opened. Jobs of earlier rounds still running: none (squeue at 12-05 22:03) |
| 12-06 21:05 | M141 | NOTE | - | Worktree ../mhd_m141b (612cbf7; C13b, C17b, C19) removed with cluster_rm.sh --worktree (2.1 GB); its only untracked file, swarm/M141/lane/scratch/jets_M4.pkl (84 MB, sha256 d0c04261449df0a4c83a78953329a88d8e4dfa9e5abf9a1e0b1bc43732d4428b), copied first to ../out/M141/C17b/worktree_scratch/ |
