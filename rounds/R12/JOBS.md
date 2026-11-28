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
| 11-27 18:55 | X43/A2FLAT | OUT | 30646532 | FAILED (exit 1:0) on mit_preemptable, node1630, 16 cores, 96G; start 11-26 20:36, end 11-27 18:52, elapsed 22 h 16 (limit 2-00:00:00); no restart; batch step peak 5.4 GB. No gen_solve output in the log; it ends: `== end rc=1 2026-11-27 18:52`; shell_job rc=1. Logs `rounds/R12/cluster_out/X43_A2FLAT/A2FLAT_30646532.txt`. Unfinished, not a result: the basis G was reconstructed over Q from 28 primes (18,143 terms, validated at 65521, 65519 and 1000003, no failures), then the Singular step after it timed out at 80,000 s (M85_SING_TMO). X43 reads it on resuming (with nr3wt 30641380, still running) and decides whether to rerun that step with a longer limit |
| 11-27 22:23 | M93/GATE | OUT | 30644422 | OUT_OF_MEMORY (exit 0:125) on mit_preemptable, node3507, 16 cores, 380G; last start 11-27 12:01, end 11-27 22:19, elapsed 10 h 18 (limit 2-00:00:00); Restarts=2 (preempted or requeued; each restart from scratch); batch step peak 398 GB. No gen_solve output in the log; it ends: `[2026-11-27T22:19:45.820] error: Detected 1 oom_kill event in StepId=30644422.batch. Some of the step tasks have been OOM Killed.`; shell_job rc=137. Logs `rounds/R12/cluster_out/M93_GATE/unitedge_s0_k8_30644422.txt`. M93's gate, s0-edge unit (k8) at 380 GB plain: out of memory again (peak 398 GB, after two preemptions). No answer, not a result: that gate unit stays unpriced (K63), like the order-8 unit (30644425); both M93 gate reruns have now ended without answers. A larger run needs a 1 TB node or another chart. |
| 11-27 23:12 | M112/AXREPRO | REQ | - | rerun the astra-AX rank certificates with its final code (copies swarm/M112/astra): generic.py ii-a and i, verify.py points, plus a Singular second engine; 8 cores, 32 GB, 2 h, needs FLINT headers; decides M112 REVIEW verdicts 4-7 (the new (ii-a) res (swarm/M112/cluster/README.md) |
| 11-27 23:14 | M112/AXREPRO | SUB | 30779733 | swarm/M112/cluster/axrepro.sh as requested (generic.py ii-a and i, verify.py points, Singular second engine), conda qs FLINT 3.5 headers via CPATH; checkout dc4a549; mit_preemptable, 8 cores, 32G, 6 h (2 h asked; the (i) step never finished before); out ../out/M112/AXREPRO |
