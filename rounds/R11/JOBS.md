# Round 11: cluster requests and jobs

Append only. Rows: `| time | request | event | job IDs | details |`; events REQ (a lane, via `swarm/sw ask`), SUB, OUT,
NOTE (orchestrator); times from `date '+%m-%d %H:%M'` or `swarm/ORCH/cluster_out.py`, which also copies the stripped
logs cited as evidence into `rounds/R11/cluster_out/<lane>_<request>/`. Request names are `<lane>/<request>`, the
request itself is the section `<request>` of `swarm/<lane>/cluster/README.md`. Rules: `rules/CLUSTER.md`. Jobs
submitted in earlier rounds: `rounds/R1-R7/JOBS.md`, `rounds/R<k>/JOBS.md` (their outcomes are logged here when they
report).

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 11-24 17:24 | - | NOTE | - | Round 11 log opened. Jobs of round 10 still running, one NOTE row per request below; their SUB rows and earlier OUT rows are in rounds/R10/JOBS.md. |
| 11-24 17:24 | M61/IIA10W | NOTE | 30237132 (65519, 0.11.0) | the (ii-a) chart AN plane at 65519 with msolve 0.11.0: `[1]` cross-checks M84/MPLANE's master answer; then ONE cluster-result check for M61/IIA10W (65521), M84/MPLANE, M84/PCAPCK and this run, which may change b9112a7a and f55883cb; then M61's end and referee |
| 11-24 17:24 | M77/Q2PLANE | NOTE | 30273740 (65521, checkpointed), 30253035 (65519) | feeds fact bb4140b9 after a cluster-result check; delete the checkpoint images after |
| 11-24 17:24 | M85/CERTP, RADP, FRECON, FRECON2, FRECON3; M83/RECON72 | NOTE | 30365374, 30365375, 30365378, 30365379 (CERTP); 30376050, 30376053, 30376056, 30376059, 30376063 (RADP); 30367048 (FRECON nr2wt); 30370912, 30370917, 30372107 (FRECON2); 30380457 (FRECON3); 30350455 (RECON72 utT) | the nine answers at 65521 that decide the class t = 3 on g0 = 6 (rounds/R11/LANES.md, M86) and their 65519 twins; read as swarm/M85/result.md Sec. 6 and swarm/M85/REVIEW.md Open ends 1-2 say; for M86 |
| 11-24 17:24 | X41 (several) | NOTE | 30118761, 30237133 (s11plane), 30118763, 30124347, 30124348 (aff10), 30118768 (ratio conditional), 30118772, 30118774, 30262799, 30266837 (guard lines), 30192149 (Qc-RS64) | X41's stage-11 requests (swarm/X41/cluster/README.md); OUT rows as they end, cluster-result checks before any graph change; nothing in round 11's plan waits on them |
| 11-24 17:41 | M61/IIA10W, M84/MPLANE, M84/PCAPCK | NOTE | 29972585, 30256470, 30256472, 30259526 | cluster-result check done (swarm/M84/REVIEW.md, addendum 24 Nov; commit 461c64b): all sound; b9112a7a CLAIM at 65521 (checked), master-only at 65519. 30237132 (0.11.0, 65519) still running: its own addendum when it ends (needs COMPLETED, answer UNIT, input hash 276258d6, a 219-byte answer at 65519) |
