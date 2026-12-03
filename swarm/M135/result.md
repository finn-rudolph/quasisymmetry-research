# M135 result: CERT21D's lifting diagnosed and fixed; a finishing job (CERT21F) requested

**Main result.** CERT21D's lifting was slow because of how its triangular sweeps used OpenMP, not because of the
mathematics or the hardware. With M135's sweeps, one step takes **1.27-1.74 s** on CERT21D's real LU (195 GB) on a
cluster node. CERT21D's last start took **255 s**. The new digits are **bit-identical to CERT21D's own digits**
(steps 501-532, three separate processes). The remaining 30000-50000 steps take 11-25 h. With the final exact check
and certcheck the whole run is 16-32 h: **one 48 h job**. That job is requested as CERT21F
(`cluster/README.md`, registered with `swarm/sw ask`). The beta = 1 route is not needed and would not be cheaper
overall (Section 4).

## 1. Diagnosis (exact measurements on the cluster; files below)

**Why 10-100x slower than estimated, and why one core.**
- The C program's two triangular sweeps per step (`swarm/M122/lane/dixon_abcd.c`, lifting) open an OpenMP parallel
  region per row: `#pragma omp parallel for simd ... if (r2 - i > 16384)`. At r2 = 228714 that is about 424000
  parallel regions per step.
- Each region does about 5 us of work: one row, at most 0.9 MB.
- The cluster wrapper `swarm/ORCH/cluster/shell_job.sbatch` exports `OMP_WAIT_POLICY=PASSIVE` (since 25 Nov, M91, for
  msolve). Under PASSIVE, libgomp's spin count is 0: at every region the 31 worker threads go to sleep on a futex and
  have to be woken again. The step time is therefore the futex wake-up latency times 424000, and the cores sleep.
  That gives CERT21D's 53 h of CPU in 48 h.
- The cost per wake-up depends on the node: about 61 us on node4900 (26 s per step, first job) and about 600 us on
  node5003 (255 s per step, last start). On node3609 (AMD EPYC 9474F) M135 measured M122's own sweeps at 17.5 s per
  step under PASSIVE and 4.95 s under ACTIVE.
- The plan's 1.5-3 s per step assumed the step is limited by memory bandwidth (209 GB of LU read per step). That is
  what the blocked sweeps now reach.
- A second, smaller factor: M122 reads the LU file with a single `fread`, so all its pages sit on one NUMA node, and
  that read takes 334-399 s. M135's parallel `pread` takes 54-71 s.

**Measured** (LIFTTIME, job 31409367, node3609; log `cluster/lifttime_31409367.log.txt`; table in
`cluster/README.md`), seconds per step:

| sweeps | PASSIVE | ACTIVE | ACTIVE, threads bound | memory interleaved |
| --- | --- | --- | --- | --- |
| M122 (a region per row) | 17.5 | 4.95 | | |
| M135 (blocked) | 1.74 | 1.47-1.72 | **1.27** | 1.83 |

- The node's read bandwidth with 32 threads (`cluster/bw.c`) is 226 GB/s. The bound blocked sweeps reach about
  165 GB/s.
- The sparse parts of a step take about 25 ms: the reduction by the 210252 triangular pivot rows (47 levels, in
  parallel) and the column products.
- Evidence level: exact (timings; digits compared byte for byte with CERT21D's file `abcd.out`, steps 501-532).

**How many steps are needed** (heuristic). Dixon needs about 2 x bits(DEN) / 31 steps.
- Bits of DEN per unknown in the earlier certificates:
  - universal models: 0.86 at degree 17, 0.78 at degree 18;
  - (ii-a) stage-17 lines at degree 18: 1.19 and 1.25;
  - part (i) lines: 0.83-0.88 at degree 18, 1.04 at 19, 1.23 at 20.
- At r = 438966 unknowns and 1.1-1.8 bits per unknown, DEN has about 480k-790k bits. That means 31000-51000 steps;
  1000 are done.
- The plan's 20000-35000 is at the low end of this range.

**Not reproduced.** The 255 s per step on node5003 is explained above, not measured. LIFTTIME5003 (31410055, pinned
to node5003) was still pending at the end of the lane; node5003 was almost fully allocated. Its log, if it runs:
`~/orcd/scratch/orch/out/M135/lifttime2/`.

## 2. The fix (`lane/`; tests `tests/results.txt`, all PASS)

- `lane/dixon_abcd.c` (M135's copy of M122's program). The LU and the digits are unchanged; it changes:
  - the sweeps: blocks of 512 rows, one parallel region per sweep, two barriers per block. One thread solves the
    block's small triangle, then every thread updates its share of the remaining columns.
  - pass B and the exact residual update: in parallel by columns of A[R, :].
  - the reduction by the triangular pivot rows: in parallel by levels (`preduce`).
  - the LU file: read in parallel. `ABCD_LUFILE` may name it; a file so named is only read, never written or
    recomputed.
  - the digit file: holds one batch (it would otherwise grow to 70-90 GB).
  - a `TIMES per step` line before each `BATCH` line.
  - `ABCD_OLDSWEEP=1` gives M122's sweeps and `ABCD_PREDUCE=0` M122's reduction, for comparison.
- `lane/maccert.py` (M135's copy of M122's). It changes:
  - the C child runs with OMP_WAIT_POLICY=ACTIVE, GOMP_SPINCOUNT=10^7, threads bound to cores, and one thread less
    than `--threads` (that core is left to Python);
  - the next batch starts before Python processes the digits of the last one;
  - the checkpoint is incremental: each batch's digits go into their own file, written once, plus a small main
    pickle. M122's format is read and continued. Same checkpoint key.
  - the LU file is never deleted.
- `lane/lucert_auto.py`, `lane/luprobe.py`: copies; they call the copies in `lane/`.
- Tests: `bash swarm/M135/tests/run_tests.sh` (2 min, on the reference system of M122's tests: line b = 0, t2 = t3 =
  0, degree 15). All of them give the reference certificate bit for bit:
  - S1: block sizes 1, 7, 64 and 512;
  - S2: the digits and residuals, compared with M122's program (60 steps, then 30 more from a saved residual), for
    the old sweeps, blocks 7 and 512, and the sequential reduction;
  - S3: M122 killed after its checkpoint and continued by M135 (CERT21D's case);
  - S4 and S5: M135 killed after its own checkpoints (also M122 -> M135 -> kill -> M135);
  - S6: `ABCD_LUFILE`.
  - On the cluster, the real LU: digits bit-identical to CERT21D's (LIFTTIME, all four runs).

## 3. What a finishing run costs: CERT21F (`cluster/README.md`)

- Same command as CERT21D with `swarm/M135/lane/`, from a pinned worktree at 1817fbb or later.
- Resources: 32 cores, 1000 GB (peak about 600 GB), 48 h.
- It reads CERT21D's LU and its 1000-step checkpoint and continues the lifting.
- Time: lifting 11-25 h, then reconstruction, exact check and writing 3-5 h, then certcheck about 2 h.
- Disk: up to +180 GB at the end (checkpoint batch files up to 90 GB, certificate 50-90 GB). The scratch quota now
  has about 301 GB of 1 TB in use.
- After CERT21F has written a checkpoint, only M135's code may continue it. M122's code cannot read the new format and
  would start again from step 0.

## 4. The beta = 1 route (M127's referee, Next steps 2): assessed, not pursued

The referee's sizes for beta = 1 (`swarm/M127/review/logs/pprobe_beta1_univ_sizes.txt`) predict a universal
certificate at P_1-degree 33 or 34. This prediction is a heuristic: the gap of 3-4 seen in the models.
- At 33 the dense block is 220406 x 275238 (226 GB), with 146632 triangular pivots.
- If the dense rank is 60-75 % of the dense rows, as at D = 21 (72.6 %), then:
  - the LU is 68-109 GB, against 195 GB, so a step costs 0.35-0.55x;
  - there are about 280k-310k unknowns, against 439k, so about 0.65-0.7x the steps.
- So the lifting would take 0.25-0.4x of the D = 21 lifting, about 4-8 h.

It would also need:
- (a) a weight search;
- (b) mod-p line probes;
- (c) `maccert.py`/`lucert_auto.py` generalised to arbitrary weights, with tests;
- (d) a universal probe on the cluster (a 226 GB block, several hours);
- then a new LU (1-2 h);
- and a proof set up in the beta = 1 transport.

If the degree is 34 (about 410 GB), its cost is like D = 21's. With M135's fix, D = 21 finishes in one job of 16-32 h,
from an LU that already exists and with no new code beyond what is tested. **So the beta = 1 route is not cheaper
overall, and it carries the risk that the degree prediction is wrong.** It is worth doing only if CERT21F fails for a
reason M135 did not foresee. Evidence level: heuristic.

## 5. Structure (graded)

- (Exact, for this code) The cost of the Dixon lifting is now what it has to be: one read of the LU per step,
  memory-bound, plus about 2 % for the sparse parts.
- (Heuristic) The step count is set by DEN's size. It grows with the degree and with the number of unknowns
  (0.8-1.25 bits per unknown measured up to degree 20).
- (Heuristic) A universal certificate at D = 21 is a 1-2 day computation on one node, not weeks.

## 6. Pitfall for other lanes and the orchestrator (not URGENT: it costs time, it does not falsify results)

`OMP_WAIT_POLICY=PASSIVE` in the cluster wrappers (`shell_job.sbatch`, `python_job.sbatch`, `msolve_job.sbatch`)
makes any OpenMP code with many short parallel regions 5-50x slower, with idle cores. The lifting in
`dixon_abcd.c` is such a code, in every copy that has the per-row regions: `swarm/M120/lane`, `swarm/M122/lane`,
`swarm/M124/lane`, and M123's `lane/affcert.py`, which compiles M120's. Every certificate job that used it was slowed
in the same way (e.g. ILINE6: 2 s per step at r2 = 48180, where the LU holds only 9 GB). New lifting jobs should use
`swarm/M135/lane/dixon_abcd.c`. It has the same input format, the same commands and the same output, except that the
digit file holds one batch; with ABCD_DIGITS_KEEP=1 it grows as in M120's program, so callers that read it by
absolute position (M120's, M122's and M123's) keep working. The
probe and LU phases have about 3 regions per pivot column and are affected far less.

Fix: in such codes, either a parallel region per block instead of per row (as M135 did), or `OMP_WAIT_POLICY=ACTIVE`
for that process only. The wrapper keeps a value the caller has already set.

## 7. Unfinished and pending

- CERT21F: requested (`swarm/sw ask`), not yet submitted. It is the certificate job.
- LIFTTIME5003 (31410055): pending at the end of the lane (node5003 nearly full). It only confirms the node5003
  explanation; nothing depends on it. Cancel it if it has not started by the time CERT21F runs.
  `~/orcd/scratch/orch/out/M135/` holds only small files (lifttime/, lifttime2/). The orchestrator may remove them
  after this lane.

## 8. Ideas not pursued

- NUMA-aware column ownership in the sweeps (each thread owns fixed column chunks, first-touched by itself). This
  might take a step from 1.27 s to about 1.0 s, against the 226 GB/s bound. On 64 cores over both sockets it might
  reach about 0.6 s. Worth it only if CERT21F is preempted repeatedly. About 1 h of work plus one timing job.
- The step count could come down only with a smaller DEN: another target from K_21 (63 monomials), or another row
  selection. There is no way to know the DEN before lifting; not worth it.
