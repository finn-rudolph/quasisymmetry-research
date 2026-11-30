Last updated 2026-11-30 by M122

# M122 cluster requests: M120's probes, resumable

All commands run from the root of a checkout that contains `swarm/M122/lane/` at the commit of the request (or
later), in the conda env `qs` (python-flint; `cc` with OpenMP). No Singular, no msolve. Submit from a PINNED worktree
(`git worktree add --detach ../mhd_<name> <commit>`): a preempted job restarts with whatever the checkout holds, and
it must find the same code to continue its checkpoint. Use `tee -a` (as below), never `tee`: a restart appends.

What changed against M120's jobs (`swarm/M122/NOTES.md`, "Design"; the code: `swarm/M122/lane/dixon_abcd.c`,
comment above `probe_chunked`): the probe no longer holds the dense block. It takes the rows of the block in chunks
of 8192, reduces each chunk by the echelon rows found so far, eliminates it, and APPENDS its new echelon rows to a
file; after every chunk a commit record is written. A killed job, started again with the same command, reads the
echelon rows back and continues with the next chunk. A preemption costs the chunk in progress (degree 21: 39 chunks
per parity, about 6 min each on average, the last ones about 12 min) plus the restart (input generation, compilation,
and reading E back with its checks: about 5-10 min at degree 21). Finished parities are never probed again. The chunk
size is ABCD_CHUNK in the environment (8192 by default; smaller chunks lose less per preemption, at a few seconds
of overhead per chunk); a restart keeps the chunk size of its checkpoint.
The outputs (rank, dim I_D, K_D, the monomials, `cols_D<D>_p<parity>.txt`, `forms_D<D>_p<parity>.txt`) are the
same as those of M120's probe (they are invariants of the row space; tested bit for bit against M120's 64-bit and
32-bit probes, with kills: `swarm/M122/tests/results.txt`), so the certificates are the same.

Sizes (32-bit dense block of M120's logs; echelon rows = "E", measured 27-38 % of the block on the workstation and
about 28-32 % on the pivot trajectories of LUCERT18, LUCERT19, LUCERT20B; I size with 40 %):

| degree | dense block (rows x columns) | M120's probe memory | E on disk and in memory (expected / at most) | chunk | memory to request |
| --- | --- | --- | --- | --- | --- |
| 20 | 179239 x 332767 | 444 GB (64-bit; peak 298 GB) | 68 GB (from LUCERT20B's pivots) / 90 GB | 11 GB | 160 GB |
| 21 | 314921 x 510127 | 599 GB (32-bit) | 150-190 GB / 240 GB | 17 GB | 380 GB |

Time: the chunked probe took 1.09-1.15 times M120's 32-bit probe on the quiet workstation (model D17, 2 to 15
chunks), 1.13-1.34 under load; I expect a similar ratio on the cluster (the same number of operations and about the
same memory traffic; not measured at this size). M120's blocked probe took 42 min per parity at degree 20 (LUCERT20B, 64-bit, 32 cores); the work
grows about 4.7 times to degree 21, so about 3-4 h per parity for LUPROBE21B and about 3.5-5.5 h for LUPROBE21C.

Disk: `<OUT>/work_probe_D<D>/ck_p<parity>/E.bin` grows to the size of E (column above) and is deleted when the
parity's RESULT lines are written. Only one parity's checkpoint exists at a time. Nothing else is large.

Progress lines in the log: `CHUNK j of n: .. rows, .. new pivots, .. echelon rows (X GB); schur .., reduce ..,
eliminate ..; committed; time T` after every chunk; `RESUME checkpoint ..: chunk j done ..` after a restart.
The final size of E is fixed by the pivot columns (one row of length r2 - c per pivot column c), and the first
chunks find the widest rows: X * n / j after chunk j was an upper bound in the tests (0.28 GB after 1 of 2 chunks,
final 0.39 GB). The time per chunk grows with E (the last chunks take about twice the average).

## LUCERT20C, CERT20C: WITHDRAWN (30 Nov, 00:40), never registered

They were to replace LUCERT20B, which instead finished on its third start (00:34: K_20 = 0 in both parities, 42 min
per parity; `rounds/R13/JOBS.md`). The orchestrator asked to drop them. For a future degree-20 run the commands
would be those of LUPROBE21C and CERT21C below with 20 in place of 21 (160 GB for the probe, 400 GB for the
certificate).

## LUPROBE21C, CERT21C: ready, not registered (replace LUPROBE21B and CERT21B only if LUPROBE21B is preempted)

LUPROBE21B has no protection: a preemption restarts it from scratch. At 00:40 it had run about 3 h without one and,
at LUCERT20B's rate (42 min per parity at degree 20, about 3-4 h per parity at 21), may finish its first parity
soon; the orchestrator keeps it. If it is preempted (sacct: Restarts >= 1, or pending again), replace it by
LUPROBE21C, which loses at most one chunk at every later preemption:

```bash
# LUPROBE21C: mit_preemptable, 32 cores, 380 GB, 48 h; pinned worktree at a85d135 or later (M122's lane code)
mkdir -p ../out/M122/LUPROBE21C && python3 swarm/M122/lane/lucert_auto.py univ 21 ../out/M122/LUPROBE21C --raw swarm/M120/lane/raw_m7.json --threads 32 --probe-only 2>&1 | tee -a ../out/M122/LUPROBE21C/lucert.log
# CERT21C: CERT21B's certificate step with the LU file, on LUPROBE21C's directory; mit_preemptable, 32 cores,
# 1000 GB, 48 h; --dependency=afterok:<LUPROBE21C>; the same pinned worktree as LUPROBE21C
python3 swarm/M122/lane/lucert_auto.py univ 21 ../out/M122/LUPROBE21C --raw swarm/M120/lane/raw_m7.json --threads 32 --reuse-probe 2>&1 | tee -a ../out/M122/LUPROBE21C/cert21.log
```

Order: cancel LUPROBE21B (31014721); CERT21B (31015961) then can never start (afterok on a cancelled job): cancel it
too; submit LUPROBE21C, then CERT21C with `--dependency=afterok:<LUPROBE21C>`. CERT21B has not started, so it has no
checkpoint to lose. (Alternative that keeps CERT21B's job, without the LU file: run LUPROBE21C with
`../out/M120/LUPROBE21B` as its directory, and `scontrol update JobId=31015961 Dependency=afterok:<LUPROBE21C>`; the
old partial `luprobe_D21_p1.log` there has no RESULT lines and is appended to. I prefer the new directory and
CERT21C.)

How CERT21C reads the new outputs (M122's and M120's `lucert_auto.py` read them in the same way; tests T5, T10):
`lucert_auto.py --reuse-probe` looks in OUT_DIR for `luprobe_D21_p<parity>.log` with the line
`RESULT parity <parity>: monomials ..`, skips the probe of that parity, takes the target from those lines (smallest
power of b, then of kappa) and runs `maccert.py .. --cols OUT_DIR/cols_D21_p<parity>.txt` (M122's copy: M120's plus
the LU file). M122's `lucert_auto.py` writes exactly these files and lines (a killed run of a parity leaves no
RESULT line; the finished run writes them once, after the cols and forms files).

Endings of LUPROBE21C: as LUPROBE21B (`swarm/M120/cluster/README.md`, LUPROBE21B; `swarm/M120/result.md`,
Section 6): `.. target chosen: k^A*b^I*g^C*r2 (degree 21 ..)`, exit 0: mod p, the first target holds on the whole
plane as one identity of degree 21; CERT21C starts. `RESULT: K_D = 0 at degree 21 ..`, exit 3: the universal degree
is 22 or more; cancel CERT21C. Anything else: not a result (for memory: rerun with more; it continues).

The certificate step at degree 21 (M120's estimates): LU 3-7 h, lifting 8-29 h with a checkpoint every hour,
Python 3-5 h. M120's code (CERT21B) recomputes the LU at every start, so every preemption during the lifting costs
3-7 h more; CERT21C reads the LU file instead (90-190 GB on disk in `work_cert_*/`, deleted at the end with the
other work files; the lifting's own files, the digits and the checkpoint, add tens of GB, as in CERT21B). A
preemption DURING the LU still restarts the LU: that phase is not resumable (`swarm/M122/result.md`, Section 5).
If CERT21B is kept instead of CERT21C (option above), it works as before, without the LU file.

Disk at the worst moment of the degree-21 chain: E.bin (up to 240 GB) is deleted before CERT21C starts; CERT21C then
holds the LU file and the lifting files (about 150-300 GB). Please check the quota (`rules/CLUSTER.md`: 1 TB on scratch, shared by all jobs) before submitting LUPROBE21C.

## CERT21D: ready, not registered (recommended in place of CERT21B even if LUPROBE21B is NOT preempted)

CERT21B (pending, afterok LUPROBE21B) runs M120's certificate step, which recomputes the LU (3-7 h at degree 21) at
every start, so each preemption during its 8-29 h of lifting costs 3-7 h more. CERT21D is the same job on the same
directory with M122's code, which keeps the LU in a file (90-190 GB) and reads it back at a restart; same LU, same
digits, same certificate (tests T7-T10, and T11: M122's `lucert_auto.py --reuse-probe` on a directory written by
M120's `lucert_auto.py --probe-only` gives M120's certificate bit for bit).

```bash
# CERT21D: mit_preemptable, 32 cores, 1000 GB, 48 h; --dependency=afterok:31014721 (LUPROBE21B); pinned worktree at
# a85d135 or later; cancel CERT21B (31015961, pending: nothing is lost)
python3 swarm/M122/lane/lucert_auto.py univ 21 ../out/M120/LUPROBE21B --raw swarm/M120/lane/raw_m7.json --threads 32 --reuse-probe 2>&1 | tee -a ../out/M120/LUPROBE21B/cert21.log
```

Endings as CERT21B (`swarm/M120/cluster/README.md`, CERT21 and CERT21B); a preempted or timed-out run continues
with the same command from the same worktree. Do not mix: a directory whose certificate step was started by M120's
code keeps M120's lifting checkpoint format, which M122's copy also reads (it is M120's maccert.py), but only
M122's code writes the LU file.

## Default for future long probes (the orchestrator's request of 30 Nov, 00:40)

`swarm/M122/lane/lucert_auto.py` and `swarm/M122/lane/luprobe.py` take M120's arguments unchanged (plus
`--no-ckpt`, `--keep-input` for tests) and write M120's files and lines; use them instead of M120's for any probe or
probe-and-certificate job that may run longer than about an hour:

```bash
# probe only (exit 0 iff a monomial target is found), then the certificate in a second job (afterok), as above:
mkdir -p ../out/<lane>/<REQ> && python3 swarm/M122/lane/lucert_auto.py <univ|B1:B0|A:B1:B0> <D> ../out/<lane>/<REQ> --raw <system.json> [--mult 1] [--zero ..] --threads 32 --probe-only 2>&1 | tee -a ../out/<lane>/<REQ>/lucert.log
python3 swarm/M122/lane/lucert_auto.py <same arguments> --reuse-probe 2>&1 | tee -a ../out/<lane>/<REQ>/cert.log
```

Rules: a pinned worktree; `tee -a`; one job per output directory at a time (two jobs appending to one checkpoint
would be refused or detected by the hash, but would waste both); memory = E + 4 x 8192 x (dense columns) bytes +
a few GB, where E is about 30 % of 4 x (dense rows) x (dense columns) bytes (`luprobe.py --sizes` prints the
block); disk = E. For part (i) systems without the variable r2 add `--zero r2` (M121's note: `line_generators`
always adds r2). The probe's checkpoint directory is removed after each parity's RESULT lines; a certificate job's
LU file and lifting files are removed when it ends with `CERTIFICATE OK`; after a cancel, remove `work_probe_D*/ck_p*`
and `work_cert_*` by hand (`swarm/ORCH/cluster_rm.sh`).
