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
| 12-20 03:27 | M273/main | OUT | 33713390 | OUT_OF_MEMORY (exit 0:125) on mit_preemptable, node2433, 32 cores, 384G; last start 12-19 13:31, end 12-20 00:18, elapsed 10 h 47 (limit 12:00:00); Restarts=2 (preempted or requeued; each restart from scratch); batch step peak 403 GB. No gen_solve output in the log; it ends: `[2026-12-20T00:18:29.933] error: Detected 3 oom_kill events in StepId=33713390.batch. Some of the step tasks have been OOM Killed.`; shell_job rc=1. Logs `rounds/R25/cluster_out/M273_main/main_33713390.txt`. MEANING: the map is in. 4,289 of 4,296 modules ok. 4 hit the 2 h cap: ClockHarmonicMatchedLast (276 GB), CubicExampleRows, ClockDiskInputFiveShape and ClockProfileSteps. 3 errored in the OOM kills: ClockDiskInputFiveCompare, AlgStarDirect and ClockProfileIdentity; these register giants were expected. Calibration ran. The restarts resumed rather than starting over: finished modules were kept, so module times come from three nodes. The closing tar failed ('file changed as we read it'), so ORCH streamed a fresh tar read-only to the workstation, stripped it and extracted it into scratch/M273/main/ (untracked). |
| 12-20 03:45 | ORCH/checkX261 | NOTE | 33701935 | Removed the project of the failed audit run-33701935-0 in pool with cluster_rm.sh (8.7 GB): superseded by run-33707756-0, which is kept and does not link to it. Its logs stay, and the repository copy is in rounds/pressure-verification/cluster_out/ORCH_checkX261/. |
| 12-20 03:45 | X261/stage2 | NOTE | 33677465 | Removed the project of stage-2 run-33677465-0 with cluster_rm.sh (9.8 GB): run-33707756-0 is an independent full build. The logs stay. |
| 12-20 03:50 | M273/giants | NOTE | - | Dropped by the user (20 Dec), on M273's recommendation (cost_map §9): the measured run already shows the mechanism of every heavy family; the open question (where 13's typeclass time sits) needs a Lean experiment, not this measurement. Never submitted. |
| 12-20 04:35 | X315/bench | REQ | - | 16 physical cores 80G 3h; matched RawTangent whole vs defs and typed syntax, second row Mid. Read-only 33707756, 4x4 cores. (swarm/X315/cluster/README.md) |
| 12-20 04:47 | X315/build | REQ | - | 12 cores 192G 8h. Private cached Lake on 2df7ddd (stage ORCH tar), all affected roots, axiom checks and X235 traversal of 20. Can run beside bench. (swarm/X315/cluster/README.md) |
| 12-20 04:48 | X315/families | REQ | - | Same tar as build. 16 physical cores, 96G, 3h. Matched per-family measurements for 6 selected modules, 4x4 cores, no M273 giants. (swarm/X315/cluster/README.md) |
| 12-20 09:59 | X315/weights | REQ | - | 16 physical cores 96G 4h. EndForceN alone still 1715 s. Type wC in six modules, paired profiles and cached Lake plus axioms on 8ba1846 from X315/build 33815017. Stage archive as for build. (swarm/X315/cluster/README.md) |
