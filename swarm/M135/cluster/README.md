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

## CERT21F (requested 2 Dec 20:47): CERT21D's lifting continued with M135's code, to the certificate

Priority: high (the exact certificate of (ii-a)(b); `swarm/M120/PROOF_B.md`). It continues CERT21D in its own
directory: it reads CERT21D's LU file and its checkpoint (1000 steps, M122's format) and writes there.

```bash
# CERT21F: mit_preemptable, 32 cores, 1000 GB, 48 h; pinned worktree at 1817fbb or later (it must contain
# swarm/M135/lane/), e.g. git worktree add --detach ../mhd_m135_cert21f <commit>; run from that worktree
python3 swarm/M135/lane/lucert_auto.py univ 21 ../out/M120/LUPROBE21B --raw swarm/M120/lane/raw_m7.json --threads 32 --reuse-probe 2>&1 | tee -a ../out/M120/LUPROBE21B/cert21.log
```

- The same command as CERT21D with `swarm/M135/lane/` in place of `swarm/M122/lane/`. It reuses the probe logs,
  rebuilds the input (as every CERT21D start did), compiles `swarm/M135/lane/dixon_abcd.c` to
  `work_cert_D21_k_2_g_17_r2/dixon_abcd_m135`, reads `abcd.out.lu` (fingerprint checked; in parallel, about 1 min)
  and `abcd.ckpt` (M122's format, 1000 steps), and continues the lifting from step 1000. The C program runs with
  OMP_WAIT_POLICY=ACTIVE, GOMP_SPINCOUNT=10^7 and threads bound to cores (set by maccert.py for its child; the
  wrapper's PASSIVE stays for everything else) and 31 threads (one core for Python).
- Why it can finish: LIFTTIME (above): 1.27-1.74 s per step on node3609 with the digits bit-identical to CERT21D's
  own (steps 501-532), against 255 s per step in CERT21D's last start. Tests S1-S6 (`swarm/M135/tests/results.txt`):
  bit-identical certificates and digits against M122/M120 on a small system, including M122 killed after its
  checkpoint and continued by M135 (CERT21D's case), and kills of M135 after its own checkpoints.
- Steps needed (heuristic): DEN of about 480k-790k bits, so about 31000-51000 steps (30000-50000 more). Basis: bits
  of DEN per unknown in the earlier certificates: universal models 0.86 (degree 17) and 0.78 (18); lines of the
  (ii-a) stage-17 system at degree 18: 1.19 and 1.25 (E2, E3); part (i) lines 0.83-0.88 (18), 1.04 (19), 1.23 (20);
  at r = 438966 unknowns and 1.1-1.8 bits per unknown; Dixon needs about 2 x bits / 31 steps. At 1.3-1.75 s per
  step: 11-25 h. Then Python: full reconstruction, the exact check on all 720379 columns, writing the certificate
  (50-90 GB): about 3-5 h; then M120's certcheck.py: about 2 h and 100 GB. Expected total 16-32 h: one 48 h job
  unless preempted.
- Memory: the C program 210 GB (the LU) for the whole run; Python up to about 90 GB of partial solution, and in the
  final phase the assembled solution (up to 90 GB), the numerators (45 GB), the check's column sums (70 GB) and the
  matrix: about 600 GB at the peak, so 1000 GB as CERT21D.
- Disk, in `../out/M120/LUPROBE21B/work_cert_D21_k_2_g_17_r2/` (now 211 GB): checkpoint batch files written once
  each, 0.9 GB per 500 steps (up to about 90 GB at 51000 steps; M122's single growing pickle is replaced after the
  first hour by a small main pickle); the digit file holds one batch (0.9 GB; M122's grew to 1.2 GB per 680 steps);
  the certificate (50-90 GB) in `../out/M120/LUPROBE21B/`. So up to +180 GB at the end, about 390 GB in that
  directory. Scratch use now about 301 GB of 1 TB.
- Preempted or timed out: submit the same command again from the same worktree; it continues from the last hourly
  checkpoint (M135's format). Do NOT go back to M122's code once CERT21F has written a checkpoint: M122's maccert.py
  cannot read M135's format, would ignore it and start the lifting from step 0.
- At the end: the work files are removed, EXCEPT the LU file `abcd.out.lu` (195 GB), which M135's code never deletes:
  remove it with `swarm/ORCH/cluster_rm.sh` once the certificate is checked.
- Endings (as CERT21B/CERT21D):
  - `CERTIFICATE OK: <bits>-bit DEN * (k^2*g^17*r2) = sum of .. terms ..; line univ .. degree [21]` and certcheck's
    exit 0: (ii-a)(b) PROVED, exact, pending the referee's check of the file (`swarm/M120/review/refcheck.py`, about
    3x the file in memory);
  - `FAIL the solve mod p is wrong ..` or `FAIL inexact division ..`: a bug (never seen in the tests); nothing is
    lost (the checkpoint is intact); tell M135 / the orchestrator;
  - `abcd: N lifting steps, reconstruction not yet` after every batch of 500 steps; `TIMES per step` lines give the
    speed; at 51000 steps without reconstruction the DEN is larger than estimated: the job just continues.
