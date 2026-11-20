# Round 9: cluster requests and jobs

Append only. Rows: `| time | request | event | job IDs | details |`; events REQ (a lane, via `swarm/sw ask`), SUB, OUT,
NOTE (orchestrator). Request names are `<lane>/<request>`, the request itself is the section `<request>` of
`swarm/<lane>/cluster/README.md`. Rules: `rules/CLUSTER.md`. Jobs submitted in rounds 1-7: `rounds/R1-R7/JOBS.md`;
round 8: `rounds/R8/JOBS.md` (their outcomes are logged here when they report).

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 11-20 09:20 | - | NOTE | - | Round 9 log opened. Three jobs of round 8 still running (rows below; their SUB rows are in `rounds/R8/JOBS.md`) |
| 11-20 09:20 | M52/IIA10 | NOTE | 29648037 | round 8, plane chart AN at 65521 ((ii-a) first target, stage 10, all (h0, g0) with h0 g0 (8h0 + g0) != 0): running since 19 Nov 19:41 (restart after a preemption), 58 GB at 13 h; msolve cap 84000 s (about 19:00 on 20 Nov); out/M52/IIA10_65521_AN. Chart B is `[1]` on the plane at 65521 and 65519 |
| 11-20 09:20 | M52/IIA10 | NOTE | 29771257 | round 8, plane chart AN at 65519, submitted 20 Nov 08:30 in parallel with 65521 (the user's go): running since 08:31; msolve cap 84000 s; out/M52/IIA10_65519_AN. Both AN `[1]` = the first target mod p on the plane (CLAIM); then M52 is finished and refereed (`rounds/R9/LANES.md`, item A1) |
| 11-20 09:20 | M48/C10SYM | NOTE | 29629338 | round 8, chart AN at 65521 ((AX0)(i), stage 10, all (h, s, g_1)): running since 19 Nov 14:09 (second restart after preemptions), 38 GB at 18 h; msolve cap 84000 s (about 13:30 on 20 Nov); out/M48/C10_65521_AN. If `[1]`: chart AN at 65519 (`gen10.sh 65519`), addendum to `swarm/M48/REVIEW.md` |
