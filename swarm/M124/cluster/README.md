Last updated 2026-11-30 by M124

# M124 cluster requests

All commands run from the root of a PINNED worktree (`git worktree add --detach ../mhd_<name> <commit>`) at the commit
named in the request or later, in the conda env `qs` (python-flint; `cc` with OpenMP). `tee -a`, never `tee`.

## CERT21E: CERT21D with the resumable LU (`--lu-chunk`); conditional, see "When"

CERT21D (31040320, M122's code at 812916f) computes the LU of the certificate step (M120's right-looking
elimination, 3-7 h at degree 21, about 314921 x r2 x 8 bytes) in one piece: a preemption during it loses all of
it. Once the LU is done, M122's LU file protects the lifting. CERT21E is the same job (same directory, same probe,
same target, same resources) with M124's code and `--lu-chunk`: the LU is row-incremental with an append-only
checkpoint (`work_cert_D21_k_2_g_17_r2/luck/LU.bin`), so a preemption during the LU costs the chunk in progress
(8192 rows; about 5-15 min late in the LU) plus the restart (input generation, compilation, reading the checkpoint
back with its checks: about 5-15 min). The complete checkpoint is also the LU file of the lifting (a restart during
the lifting reads it and continues from the lifting checkpoint, as CERT21D).

```bash
# CERT21E: mit_preemptable, 32 cores, 1000 GB (as CERT21D; 600 GB should do, below), 48 h, no dependency
# (LUPROBE21B has ended); pinned worktree at 7406e12 (the REQ commit; lane code of fff1806) or later
python3 swarm/M124/lane/lucert_auto.py univ 21 ../out/M120/LUPROBE21B --raw swarm/M120/lane/raw_m7.json --threads 32 --reuse-probe --lu-chunk 2>&1 | tee -a ../out/M120/LUPROBE21B/cert21.log
```

**When** (look at `../out/M120/LUPROBE21B/work_cert_D21_k_2_g_17_r2/` first):
- CERT21D has not started, or it was preempted/requeued and that directory has NO `abcd.out.lu` (M122's LU file)
  and NO `abcd.ckpt` (its lifting checkpoint): its LU was not finished, a switch loses nothing. Cancel CERT21D
  (`swarm/ORCH/cancel.sh`), submit CERT21E. The files CERT21D left there (`abcd.in`, `dixon_abcd`) are rewritten;
  a partial `abcd.out.lu.tmp` (a kill while M122's code wrote its LU file) is never read: delete it (up to 210 GB).
- CERT21D is running its LU now: let it run. Switch only if it is preempted before `abcd.out.lu` exists (above).
- `abcd.out.lu` or `abcd.ckpt` exists: keep CERT21D. Its LU is done and its restarts read it; CERT21E would compute
  another LU (another choice of rows), and after a lifting checkpoint of CERT21D it stops with
  `the checkpoint belongs to another row selection` (test T16), never silently.

**What it reads.** `lucert_auto.py --reuse-probe` finds LUPROBE21B's log `luprobe_D21_p1.log` (M120's code, no
question key): it reuses its RESULT lines only because `--reuse-probe` is given and its header line
`univ, zero (), extra (), system raw_m7.json: .. degree 21, multiplier r2, prime 2147483647` names this question
(checked; `rounds/R13/cluster_out/M120_LUPROBE21B/` has that line). Target `k^2*g^17*r2` (degree 21, parity 1), the
pivot columns `cols_D21_p1.txt`. Then `maccert.py .. --solver abcd --lu-chunk` and M120's `certcheck.py`.

**Endings** (as CERT21D, `swarm/M120/cluster/README.md` CERT21/CERT21B): `CERTIFICATE OK: .. DEN * (k^2*g^17*r2) =
.. degree [21]` = part (b) proved (exact). A preempted or timed-out run continues with the same command from the
same worktree. Progress lines: `LUCHUNK j of n: .. rows, .. new pivots, E of r2 rows of the LU (X GB); ..`, after a
restart `RESUME LU checkpoint ..: chunk j done ..`; then `LU rank=r2 (chunked, resumable)`, `READY`, the lifting as
before. Not a result: `FAIL ..`; `the LU checkpoint .. belongs to another input or is damaged (status 4)` (remove
`work_cert_D21_k_2_g_17_r2/luck/`; the same command computes the LU again); a kill for memory (rerun with more).

**The certificate differs from CERT21D's.** The row-incremental LU chooses other rows R (the greedy choice by
chunks) than the right-looking LU, so DEN and the numerators differ; the certificate is checked exactly twice
(maccert's check on all columns, then `certcheck.py`), as every certificate, so the LU code is not in the trust base.
The choice is the same at every run with the same chunk size (the checkpoint keeps it), so a resumed run gives the
certificate of an uninterrupted one (tests T13, T14, `tests/luck_test*.txt`, `tests/luck_kill.txt`). With one chunk
(h >= rows) it IS M120's LU: same R, same digits as M120 (test h in `tests/luck_test_s3.txt`, and T16's first run).

**Sizes.** The dense part r2 of the certificate's matrix is printed early (`abcd: .. dense part N`); M120's estimate
150000-220000 (the probe's dense rank is 228714). Memory of the C program: U and L, 4 r2^2 bytes (90-210 GB), plus
two chunks of 8192 x r2 x 4 bytes (5-15 GB) and the sparse input (124.7 M non-zeros, about 3 GB), instead of
314921 x r2 x 8 bytes (380-560 GB) for M120's LU. Python as in CERT21D (digits, reconstruction, exact check: up to
about 100 GB, partly while the C program still holds its LU). So 600 GB is enough by this count; 1000 GB keeps
CERT21D's margin. Disk: `luck/LU.bin` = 4 r2^2 bytes (90-210 GB), the size of M122's LU file, removed at the end
with the other work files; the lifting files as CERT21D. Time: not measured at this size (workstation, a 14883 x
11568 block: 1.07-1.17 times M120's LU, `swarm/M124/tests/time_lu.txt`). The work is that of the
right-looking LU (each row is reduced by the echelon rows before it; M122 measured the same scheme at 1.1-1.35 times
the right-looking probe on the workstation), and it stops as soon as r2 pivots are found. Expect M120's 3-7 h,
perhaps up to 1.35 times that, plus the checkpoint writes (4 r2^2 bytes in all) and at most a few minutes per chunk
late in the LU.

**Worth it?** The LU is the one phase of the degree-21 chain that a preemption still sets back to zero: 3-7 h, on
`mit_preemptable`, where LUCERT20B needed three starts and LUCERT19 two (LUPROBE21B ran 4 h 19 without one). If
CERT21D has not started or loses its LU, switching costs nothing and caps each later preemption at about 15-30 min.
Internally checked only (no referee yet): `swarm/M124/result.md`.

## Default for future long probes and certificates (replaces M122's section of the same name)

`swarm/M124/lane/lucert_auto.py`, `luprobe.py`, `maccert.py` take M122's (= M120's) arguments and write the same
files, lines and (without `--lu-chunk`) the same certificates; they enforce one question per OUT_DIR (a log of
another question stops the script before anything runs). Use them with M122's rules (pinned worktree, `tee -a`, one
job per directory), and add `--lu-chunk` to a certificate step whose LU takes more than about an hour (its LU is
then resumable; memory 4 r2^2 bytes plus two chunks instead of 8 x rows x r2). Logs written by M120's or M122's
code are reused only with `--reuse-probe`.
