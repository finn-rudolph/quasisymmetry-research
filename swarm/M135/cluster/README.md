# M135 cluster jobs

Direct ssh access granted by the user (orchestrator, 2 Dec 20:15). Every job M135 submits is listed here; the
orchestrator adds the JOBS.md rows. A job that continues CERT21D's lifting in its directory goes through
`swarm/sw ask` (section CERT21F below, when ready).

## LIFTTIME (submitted 2 Dec 20:26, job 31409081): timing of the lifting on CERT21D's real LU

- What: `swarm/M135/cluster/lifttime.sbatch` with M135's `swarm/M135/lane/dixon_abcd.c`, copied to
  `~/orcd/scratch/orch/out/M135/lifttime/`. Three processes, each reads CERT21D's LU file (read-only, through
  ABCD_LUFILE: M135's program never writes a file so named and stops if it does not fit) and resumes from
  `abcd.ckpt.dres` (the residual at step 500):
  - A: OMP_WAIT_POLICY=ACTIVE: 10 steps with the blocked sweeps, 2 with M122's sweeps, 20 blocked;
  - B: OMP_WAIT_POLICY=PASSIVE (as CERT21D ran): 5 blocked, 1 M122;
  - C: ACTIVE with threads bound to cores: 10 blocked.
  Each compares its digits bit for bit with CERT21D's own digits of steps 501.. (`abcd.out` in the work directory).
- Command (from `~/orcd/scratch/orch`):
  `sbatch -p mit_preemptable -c 32 --mem=400G -t 02:30:00 -J M135-lifttime -o out/M135/lifttime/slurm-%j.out out/M135/lifttime/lifttime.sbatch out/M135/lifttime out/M120/LUPROBE21B/work_cert_D21_k_2_g_17_r2`
- Resources: 32 cores, 400 GB, 2.5 h, mit_preemptable. Writes under 100 MB, only in out/M135/lifttime/.
- Reads in out/M120/LUPROBE21B/work_cert_D21_k_2_g_17_r2/: abcd.out.lu, abcd.in, abcd.ckpt.dres, abcd.out. Writes
  nothing there.
- Expected: `DIGITS IDENTICAL` three times; `TIMES per step` lines: blocked sweeps about 1-3 s per step (209 GB of LU
  read per step), M122's sweeps 26-255 s under PASSIVE and much less under ACTIVE.
