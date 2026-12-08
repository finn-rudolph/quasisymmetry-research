# Round 19: cluster requests and jobs

Append only. Rows: `| time | request | event | job IDs | details |`; events REQ (a lane, via `swarm/sw ask`), SUB, OUT,
NOTE (orchestrator); times from `date '+%m-%d %H:%M'` or `swarm/ORCH/cluster_out.py`, which also copies the stripped
logs cited as evidence into `rounds/R<n>/cluster_out/<lane>_<request>/`. Request names are `<lane>/<request>`, the
request itself is the section `<request>` of `swarm/<lane>/cluster/README.md`. Rules: `rules/CLUSTER.md`. Jobs
submitted in earlier rounds: `rounds/R1-R7/JOBS.md`, `rounds/R<k>/JOBS.md` (their outcomes are logged here when they
report).

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 12-08 10:26 | - | NOTE | - | Round 19 log opened. Jobs of earlier rounds still running: none (the cluster needed a Duo session at 10:25). |
| 12-08 11:43 | M166/w1 | REQ | - | 15 pair cuts at 28 kappa from the special strata (polar, theta-fixed rank 4 and q==0, Killing rank 4, free fall, g=k=0), second prime; 1 node 28 CPUs 100 GB 3 h (swarm/M166/cluster/README.md) |
| 12-08 11:46 | M166/w1 | SUB | 32245969 | 28 tasks (15 pair cuts each) under run_slices.sh, mit_preemptable, 1 node, 28 CPUs, 100 GB, 3 h, exclude list; checkout 5807cde; out ../out/M166/w1 |
| 12-08 12:01 | M166/w2 | REQ | - | off-theta q==0 stratum: plant points (20-unknown msolve solve), LS test, 15 pair cuts; 2 runs x 16 CPUs 64 GB 12 h (swarm/M166/cluster/README.md) |
| 12-08 12:06 | M166/w2 | SUB | 32248674 32248675 | genq0.py seed 1 at p = 65521 and 65519, mit_preemptable, 16 CPUs, 64 GB, 12 h each, exclude list; checkout 5da2e45; out ../out/M166/w2 |
| 12-08 12:18 | M166/w3 | REQ | - | off-theta rank<=4 stratum: plant points (14-unknown msolve solve), rank-4 local test, 15 pair cuts; 2 runs x 16 CPUs 64 GB 12 h (swarm/M166/cluster/README.md) |
| 12-08 12:21 | M166/w3 | SUB | 32250328 32250332 | genrank4.py seed 1 at p = 65521 and 65519, mit_preemptable, 16 CPUs, 64 GB, 12 h each, exclude list; checkout 55ef2e3; out ../out/M166/w3 |
