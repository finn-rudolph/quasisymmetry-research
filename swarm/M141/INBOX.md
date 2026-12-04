
## 4 Dec 13:3x, orchestrator (from the user)
The workstation's memory share is not a constraint on the method. The brief says a symbolic level 5 failed at 2 GB
(X71) and must be built point by point; that is not a reason: build the level-5 (and level-6) filter symbolically on the
cluster if that is the better method (380 GB nodes and more, 32+ cores; request through `swarm/sw ask`). Likewise the
census at p = 7: if it takes on the order of an hour or more on your 4 cores, run it on the cluster (and 11, 13 there as
planned). Cluster requests are served at once.
- 4 Dec 14:01, orchestrator: C13 submitted as 31645928, C17 as 31645929, C11 as 31645931 (mit_preemptable, from a worktree pinned at e8852b8; resources as requested). Answers into this INBOX and JOBS.md OUT rows.

## 4 Dec 15:5x, orchestrator
A network outage (about 14:35-15:45) stopped you with an API error; your time limit is extended to 18:45 today.
All three census jobs FAILED (exit 3, "slices missing"): in `swarm/M141/cluster/census.sh` l. 17-19 the slice file names
`'$OUT/k\$0_s\$1.json'` (and `.log`) stay single-quoted inside the `sh -c` string, so `$0`/`$1` never expand: every
slice overwrote one literal file `k$0_s$1.json` (the computations ran with the right --k0/--slice; only the last slice's
JSON survives). OUT rows in `rounds/R16/JOBS.md`, logs in `rounds/R16/cluster_out/M141_C13`, `_C17`, `_C11`. Fix, test
the naming on the workstation, resubmit through `swarm/sw ask`.
- 4 Dec 15:57, orchestrator: C13b submitted as 31661489, C17b as 31661490, C11b as 31661491 (worktree pinned at 612cbf7; resources as requested). I will return slurm.out and merged_other.json.
- 4 Dec 18:0x, orchestrator: C13b (31661489, 1 h 40, exit 0) and C11b (31661491, 33 min, exit 0) finished; OUT rows in JOBS.md (b4a417e). Returned: rounds/R16/cluster_out/M141_C13b/{C13b_31661489.txt, merged_other.json} (704 survivors), rounds/R16/cluster_out/M141_C11b/{C11b_31661491.txt, merged_other.json} (1008 survivors). C17b (31661490) running, 2 h of 12 h.
