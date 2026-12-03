# M135 cluster jobs

Direct ssh access granted by the user (orchestrator, 2 Dec 20:15). Every job M135 submits is listed here; the
orchestrator adds the JOBS.md rows. A job that continues CERT21D's lifting in its directory goes through
`swarm/sw ask` (section CERT21F below, when ready).

## LIFTTIME (job 31409367, submitted 2 Dec 20:29): timing of the lifting on CERT21D's real LU

(First submitted 20:26 as 31409081, cancelled at 20:29 to add the variants D and the bandwidth probe; it had just
started, 19 s, nothing written in M120's directory. While 31409367 was pending, its copy of dixon_abcd.c was replaced
at 20:40 by the version with the parallel reduction (tests S1-S6 pass) and the variant E added.)

- What: `swarm/M135/cluster/lifttime.sbatch` with M135's `swarm/M135/lane/dixon_abcd.c`, copied to
  `~/orcd/scratch/orch/out/M135/lifttime/`. Three processes, each reads CERT21D's LU file (read-only, through
  ABCD_LUFILE: M135's program never writes a file so named and stops if it does not fit) and resumes from
  `abcd.ckpt.dres` (the residual at step 500):
  - A: OMP_WAIT_POLICY=ACTIVE: 10 steps with the blocked sweeps, 2 with M122's sweeps, 20 blocked;
  - B: OMP_WAIT_POLICY=PASSIVE (as CERT21D ran): 5 blocked, 1 M122;
  - C: ACTIVE with threads bound to cores: 10 blocked;
  - E: ACTIVE with M122's sequential reduction by the pivot rows (ABCD_PREDUCE=0): 5 blocked;
  - D: ACTIVE, memory interleaved over the NUMA nodes (numactl --interleave=all): 10 blocked;
  - first `bw.c`: the node's read bandwidth with 32 threads (32 GB array).
  Each compares its digits bit for bit with CERT21D's own digits of steps 501.. (`abcd.out` in the work directory).
- Command (from `~/orcd/scratch/orch`):
  `sbatch -p mit_preemptable -c 32 --mem=400G -t 03:00:00 -J M135-lifttime -o out/M135/lifttime/slurm-%j.out out/M135/lifttime/lifttime.sbatch out/M135/lifttime out/M120/LUPROBE21B/work_cert_D21_k_2_g_17_r2`
- Resources: 32 cores, 400 GB, 3 h, mit_preemptable. Writes under 100 MB, only in out/M135/lifttime/.
- Reads in out/M120/LUPROBE21B/work_cert_D21_k_2_g_17_r2/: abcd.out.lu, abcd.in, abcd.ckpt.dres, abcd.out. Writes
  nothing there.
- Expected: `DIGITS IDENTICAL` three times; `TIMES per step` lines: blocked sweeps about 1-3 s per step (209 GB of LU
  read per step), M122's sweeps 26-255 s under PASSIVE and much less under ACTIVE.

## LIFTTIME5003 (job 31410055, submitted 2 Dec 20:38): the same on node5003, where CERT21D's last start ran

- What: LIFTTIME's runs A (ACTIVE: 10 blocked, 1 M122, 10 blocked... as in the script) and B (PASSIVE) only
  (`RUNS="A B"`), pinned to node5003 (`-w node5003`), to see the blocked sweeps on the node type that gave 255 s per
  step, and M122's sweeps there under ACTIVE and PASSIVE.
- Command (from `~/orcd/scratch/orch`; the script and source copied to out/M135/lifttime2/):
  `RUNS="A B" sbatch --export=ALL,RUNS="A B" -p mit_preemptable -w node5003 -c 32 --mem=400G -t 01:00:00 -J M135-lifttime5003 -o out/M135/lifttime2/slurm-%j.out out/M135/lifttime2/lifttime.sbatch out/M135/lifttime2 out/M120/LUPROBE21B/work_cert_D21_k_2_g_17_r2`
- Resources: 32 cores, 400 GB, 1 h. Reads as LIFTTIME; writes only in out/M135/lifttime2/.

### LIFTTIME result (job 31409367, node3609, AMD EPYC 9474F, 2 x 48 cores; the job's 32 cores all on socket 0; 20:31-20:39)

Log: `lifttime_31409367.log.txt` (stripped). Per lifting step on CERT21D's LU (r2 = 228714, 195 GB, read 209 GB per step):

| run | sweeps | OpenMP | s per step (forward + backward + rest) | digits vs CERT21D's own (steps 501..) |
| --- | --- | --- | --- | --- |
| A | M135 blocked | ACTIVE | 0.71 + 0.73 + 0.03 = 1.47 (first 10), 0.86 + 0.84 + 0.03 = 1.72 (next 20) | identical (501-532) |
| A | M122 | ACTIVE | 2.51 + 2.41 + 0.03 = 4.95 | identical |
| B | M135 blocked | PASSIVE | 0.79 + 0.92 + 0.03 = 1.74 | identical (501-506) |
| B | M122 | PASSIVE | 8.97 + 8.50 + 0.03 = 17.5 | identical |
| C | M135 blocked | ACTIVE, bound (close, cores) | 0.55 + 0.70 + 0.02 = 1.27 | identical (501-510) |
| D | M135 blocked | ACTIVE, numactl --interleave=all | 0.87 + 0.93 + 0.03 = 1.83 | identical (501-510) |

- Node read bandwidth (bw.c, 32 threads): 226 GB/s. The blocked sweeps reach 145-165 GB/s (bound), so they are
  near the memory bound; M122's sweeps under PASSIVE reach 12 GB/s here (CERT21D: 8 GB/s on node4900, 0.8 GB/s on
  node5003).
- The parallel reduction by the 210252 triangular pivot rows (47 levels) takes 6-8 ms per step, the sparse products
  16-19 ms; reading the LU file in parallel 54-71 s (M122's single fread: 334-399 s).
- (The variant E, M122's sequential reduction, was added to the script after the submission and did not run.)
