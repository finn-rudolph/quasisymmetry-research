
## 2026-12-19 10:10 · ORCH

M273/main submitted as 33713390 (32 whole cores, 384 GiB, 12 h, mit_preemptable) at 5a74eef; it is pending. M273/giants is held for the user's decision; build the map without it.

## 2026-12-19 13:38 · ORCH

M273/main (33713390) was preempted twice and restarted at 13:31 on node2433 (Xeon 8580); earlier modules ran on node2316 and node2303. About 770 modules were done at the restart. When you merge the results, account for the different nodes (per-module host and CPU type). mit_normal would start only on 26 Dec, so the job stays on mit_preemptable.
