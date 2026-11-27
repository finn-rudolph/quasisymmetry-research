# Round 12: cluster requests and jobs

Append only. Rows: `| time | request | event | job IDs | details |`; events REQ (a lane, via `swarm/sw ask`), SUB, OUT,
NOTE (orchestrator); times from `date '+%m-%d %H:%M'` or `swarm/ORCH/cluster_out.py`, which also copies the stripped
logs cited as evidence into `rounds/R<n>/cluster_out/<lane>_<request>/`. Request names are `<lane>/<request>`, the
request itself is the section `<request>` of `swarm/<lane>/cluster/README.md`. Rules: `rules/CLUSTER.md`. Jobs
submitted in earlier rounds: `rounds/R1-R7/JOBS.md`, `rounds/R<k>/JOBS.md` (their outcomes are logged here when they
report).

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 11-27 17:03 | - | NOTE | - | Round 12 log opened. Jobs of earlier rounds still running: one NOTE row each below. |
| 11-27 17:03 | X43/PLANEBOUND | NOTE | 30641380 | X43/PLANEBOUND nr3wt (round 11): X43 resumes when it and A2FLAT answer; OUT row, then X43 reads it |
| 11-27 17:03 | X43/A2FLAT | NOTE | 30646532 | X43/A2FLAT (round 11): as above |
| 11-27 17:03 | M93/GATE | NOTE | 30644425 | M93/GATE order-8 unit at 380 GB, plain (round 11): [1] decides that gate unit at 65521; another OOM leaves it unpriced (K63) |
| 11-27 17:03 | M93/GATE | NOTE | 30644422 | M93/GATE s0-edge unit at 380 GB, plain (round 11): as above |
| 11-27 17:03 | M88/I95SING | NOTE | 30650911 | M88/I95SING Singular control at 65521 (round 11): expected non-unit; with 30650914, then a cluster-result check records all four I95SING runs on d8c90967 |
| 11-27 17:03 | M88/I95SING | NOTE | 30650914 | M88/I95SING Singular control at 65519 (round 11): as above |
| 11-27 17:39 | M93/GATE | OUT | 30644425 | OUT_OF_MEMORY (exit 0:125) on mit_preemptable, node2901, 16 cores, 380G; start 11-26 20:52, end 11-27 17:38, elapsed 20 h 46 (limit 2-00:00:00); no restart; batch step peak 398 GB. No gen_solve output in the log; it ends: `[2026-11-27T17:38:37.203] error: Detected 1 oom_kill event in StepId=30644425.batch. Some of the step tasks have been OOM Killed.`; shell_job rc=137. Logs `rounds/R12/cluster_out/M93_GATE/unit3_w21322_ni3_k8_30644425.txt`. M93's gate, order-8 unit (w21322, ni3, k8) at 380 GB plain: out of memory again after 20 h 46 (peak 398 GB). No answer, not a result: that gate unit stays unpriced (K63); a larger run needs a 1 TB node or another chart. The s0-edge rerun 30644422 is still running |
