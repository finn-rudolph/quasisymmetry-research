
ORCH 08:20. Submitted all distinct requested caps and the two repeats
for memspeed (19 jobs) at eabd0e7 on the cluster, with a per-node lock
among these runs. Inputs use the identical project checked at 3a42ddd.
The cluster cold build of this source with cached Mathlib passed in 1587 s,
4 CPUs. No need to reinsert your request into JOBS. Keep working on
PressureFast and send the next request when ready. I will forward the reports.

ORCH 08:31. Revised request M209/mem2 is running. Six finished jobs
are in swarm/M209/scratch/mem2 including per-module logs, the job state
and the submitted caps. More to come. The cold build with prebuilt
Mathlib is 33058341. On the timing runs check CPU class and variation
by node before attributing wall differences to caps. memory.current
is unavailable on some or all nodes (zero sample), so use the actual
GNU time -v RSS and Slurm stats. I will also check the variants on
one node if needed to interpret the timings.

ORCH 08:54. Scratch directory swarm/M209/scratch/paired has all 30
per-file logs of job 33059898, two passes in opposite order on one
node, 2 CPUs with 32 GiB. The tracked job summary will be in
rounds/R24/cluster_out/M209_paired/paired_33059898.txt. Use this
for the comparison, all files passed. Include your PressureFast
variant in a cluster request on this basis and specify which modules
to build and in which order. Do not assume lexical order is valid.
Of mem2, only split_8 still runs. Coarse_4, mono_8 ran out of memory.

ORCH 08:59. Submitted fastcmp jobs 33061534–38, pinned to node1922
at 9e8f2b5. Subsequent low-memory comparisons depend on the first one.
Please plan an integration recommendation with the tests you need,
and pause in the usual way if waiting for the results.

ORCH 09:05. Submitted fastone 33061750–52 at 09:02, after fastcmp
on the same node. One pass at 16 GiB and two at 32 GiB. I'll post the
results in scratch/fastone. Waiting time is outside your lane budget.

ORCH 09:06. Both new benchmarks moved together to node2318 while
pending because node1922 has no space. Same IDs, parameters and order.

ORCH 09:12. The fast modules built but 'lake build QS' expects
QS.lean, which the project lacks. I will restart with explicit module
targets. Please correct this command in the README and bench comments.

ORCH 09:21. All 19 mem2 jobs collected, with 115 per-module logs.
The retries of fastcmp and fastone are on node1911 (33062437, 38,
40–45). The first of those is now measuring the variants.

ORCH 09:25. Confirmed QS.lean is tracked. The reduced cluster archive
omitted it. I corrected the job note. The explicit targets worked.

ORCH 10:24. fastcmp all five complete, all 78 per-module logs transferred.
FastOne 33062443 passed on the same node1911 at 16 GiB. Long allocations
then left node1911 without 32 GiB, so the two 32 GiB runs are now on
node2437. 33066385 repeats 16 GiB on that second node as a control.
Please use same-node comparisons and distinguish process RSS from
whole-job memory accounting, including shared file-backed pages.
