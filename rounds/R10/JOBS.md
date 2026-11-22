# Round 10: cluster requests and jobs

Append only. Rows: `| time | request | event | job IDs | details |`; events REQ (a lane, via `swarm/sw ask`), SUB, OUT,
NOTE (orchestrator). Request names are `<lane>/<request>`, the request itself is the section `<request>` of
`swarm/<lane>/cluster/README.md`. Rules: `rules/CLUSTER.md`. Jobs submitted in rounds 1-7: `rounds/R1-R7/JOBS.md`;
rounds 8, 9: `rounds/R8/JOBS.md`, `rounds/R9/JOBS.md` (their outcomes are logged here when they report).

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 11-22 09:26 | - | NOTE | - | Round 10 log opened. Two jobs of round 9 still running (rows below; their SUB rows are in `rounds/R9/JOBS.md`) |
| 11-22 09:49 | M61/IIA10W | NOTE | 29972585 | round 9, (ii-a) first target, chart AN weighted (4,8,2,2,4) on the whole (h0, g0)-plane at 65521: running since its restart at 14:40 on 21 Nov (preempted once), 18 h 30 at 09:11 on 22 Nov; msolve cap 84000 s, slurm limit 25 h (latest about 14:00 EST today); out/M61/IIA10W_P. Generic-line calibration l1 UNIT at both primes (`rounds/R9/JOBS.md`, 11-21 14:55). Stripped logs go to `rounds/R10/cluster_out/M61_IIA10W/` |
| 11-22 09:49 | M61/IIA10W | NOTE | 29972586 | round 9, the same plane at 65519: restarted from scratch about 23:50 on 21 Nov after a preemption, 7 h 40 at 09:11; latest about 23:30 EST today. Both `[1]` = chart AN, and so the first target of (ii-a), mod p on the plane (CLAIM, M61's stop criterion (a)); then M61 resumes and is refereed (`rounds/R10/LANES.md` A1) |
| 11-22 10:12 | M61/IIA10W | NOTE | 29972586 | correction to the row of 09:47: sacct gives the current start of the 65519 run as 01:31 on 22 Nov (a second preemption after the restart of about 23:50, or that time was wrong); 8 h 41 at 10:11; msolve cap 84000 s, so the latest answer is about 01:00 EST on 23 Nov (slurm limit 25 h: 02:31). 29972585 (65521): 19 h 31 at 10:11, start 14:40 on 21 Nov, latest about 14:00 EST today |
