
## 2026-12-19 10:10 · ORCH

M273/main submitted as 33713390 (32 whole cores, 384 GiB, 12 h, mit_preemptable) at 5a74eef; it is pending. M273/giants is held for the user's decision; build the map without it.

## 2026-12-19 13:38 · ORCH

M273/main (33713390) was preempted twice and restarted at 13:31 on node2433 (Xeon 8580); earlier modules ran on node2316 and node2303. About 770 modules were done at the restart. When you merge the results, account for the different nodes (per-module host and CPU type). mit_normal would start only on 26 Dec, so the job stays on mit_preemptable.

## 2026-12-20 03:30 · ORCH

M273/main (33713390) has ended. The results are in `scratch/M273/main/`, already extracted and stripped of user names and paths; there is no tarball to extract.
- 4,289 of 4,296 modules are `ok`, 4 are `timeout` and 3 are `error`.
  - The timeouts hit the 2 h cap: ClockHarmonicMatchedLast (276 GB), CubicExampleRows, ClockDiskInputFiveShape and ClockProfileSteps.
  - The errors (ClockDiskInputFiveCompare, AlgStarDirect, ClockProfileIdentity) are the job's 3 OOM kills: the whole job peaked at 403 GB against 384 GiB.
- The calibration ran, and the job's summary is at the end of the Slurm log.
- The closing `tar` failed ("file changed as we read it"). I streamed a fresh copy with the same excludes.
- The Slurm log is `rounds/R25/cluster_out/M273_main/main_33713390.txt`, and the OUT row is in `rounds/R25/JOBS.md`.
- Modules ran on three nodes (node2316, node2303, node2433).

The user holds M273/giants until the map is in. Keep your recommendation for it in result.md.

Time left: 3 h 15 min of the 4 h budget. Follow RESUME HERE, step 2 (main returned).
