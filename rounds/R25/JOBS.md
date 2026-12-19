# Round 25: cluster requests and jobs

Append only. Rows: `| time | request | event | job IDs | details |`; events REQ (a lane, via `swarm/sw ask`), SUB, OUT,
NOTE (orchestrator); times from `date '+%m-%d %H:%M'` or `swarm/ORCH/cluster_out.py`, which also copies the stripped
logs cited as evidence into `rounds/R<n>/cluster_out/<lane>_<request>/`. Request names are `<lane>/<request>`, the
request itself is the section `<request>` of `swarm/<lane>/cluster/README.md`. Rules: `rules/CLUSTER.md`. Jobs
submitted in earlier rounds: `rounds/R1-R7/JOBS.md`, `rounds/R<k>/JOBS.md` (their outcomes are logged here when they
report).

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 12-19 09:46 | - | NOTE | - | Round 25 log opened. Jobs of earlier rounds still running: none (squeue at 12-19 09:46) |
| 12-19 10:08 | M273/main | REQ | - | Uniform per-module measurement of lean-pressure from run-33707756-0 (read only): smoke test, 4,296 modules one process each (elapsed, CPU, peak RSS, import share, kernel profile), calibration. 32 cores, 384 GB, 12 h, preemptible ok; expect 4-6 h. (swarm/M273/cluster/README.md) |
| 12-19 10:08 | M273/giants | REQ | - | Lower priority than main: the 15 modules recorded at >= 2,000 s (13's raw rows and pole, JCheck, DivergentCheck, SlowChecks) for CPU, own peak and tactic/kernel split. 32 cores (4x8), 512 GB, 24 h, non-preemptible preferred; expect 13-16 h. (swarm/M273/cluster/README.md) |
| 12-19 10:10 | M273/main | SUB | 33713390 | at 5a74eef: 32 cores (--hint=nomultithread), 384 GiB, 12:00:00 on mit_preemptable, resumable; reads run-33707756-0 only. A restart runs the checkout of its restart time. |
| 12-19 10:10 | M273/giants | NOTE | - | Held for the user: 512 GB and 24 h on top of main (about 500 core-hours). |
| 12-19 10:32 | M273/giants | NOTE | - | The user, 19 Dec: hold until the cost map is in; decide then. |
| 12-19 13:38 | M273/main | NOTE | 33713390 | Preempted twice; restart 2 at 13:31 on node2433 (Xeon 8580) after node2316 and node2303, so module times come from different nodes. 770 of 4,296 modules done. mit_normal would start only on 26 Dec (sbatch --test-only), so it stays on mit_preemptable. |
