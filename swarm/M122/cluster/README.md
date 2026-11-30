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
echelon rows back and continues with the next chunk (a preemption costs at most one chunk, about 10-30 min, plus the
restart: input generation and reading the file back, a few minutes). Finished parities are never probed again.
The outputs (rank, dim I_D, K_D, the monomials, `cols_D<D>_p<parity>.txt`, `forms_D<D>_p<parity>.txt`) are the
same as those of M120's probe (they are invariants of the row space; tested bit for bit against M120's 64-bit and
32-bit probes, with kills: `swarm/M122/tests/results.txt`), so the certificates are the same.

Sizes (32-bit dense block of M120's logs; echelon rows = "E", measured 27-38 % of the block on the workstation and
about 30 % on LUCERT18/19's pivot trajectories; I size with 40 %):

| degree | dense block (rows x columns) | M120's probe memory | E on disk and in memory (expected / at most) | chunk | memory to request |
| --- | --- | --- | --- | --- | --- |
| 20 | 179239 x 332767 | 444 GB (64-bit) | 60-70 GB / 90 GB | 11 GB | 160 GB |
| 21 | 314921 x 510127 | 599 GB (32-bit) | 150-190 GB / 240 GB | 17 GB | 380 GB |

Time: the chunked probe took 1.09-1.15 times M120's 32-bit probe on the workstation (model D17, 2 to 15 chunks);
I expect the same ratio on the cluster (the same number of operations and about the same memory traffic; not measured
at this size). Per parity: degree 20 about 3-6 h, degree 21 about 10-20 h on 32 cores (LUCERT19 took 44 min per
parity at degree 19 with 64-bit storage; the work grows about 5 times to degree 20 and 24 times to degree 21).

Disk: `<OUT>/work_probe_D<D>/ck_p<parity>/E.bin` grows to the size of E (column above) and is deleted when the
parity's RESULT lines are written. Only one parity's checkpoint exists at a time. Nothing else is large.

Progress lines in the log: `CHUNK j of n: .. rows, .. new pivots, .. echelon rows (X GB); schur .., reduce ..,
eliminate ..; committed; time T` after every chunk; `RESUME checkpoint ..: chunk j done ..` after a restart.

## LUCERT20C (requested 30 Nov): REPLACES LUCERT20B (31010842, pending; nothing is lost)

Priority: HIGH (with LUPROBE21C the open question of part (b): is there a universal form at degree 20?).

```bash
# LUCERT20C: mit_preemptable, 32 cores, 160 GB, 48 h; pinned worktree at the commit of this request
mkdir -p ../out/M122/LUCERT20C && python3 swarm/M122/lane/lucert_auto.py univ 20 ../out/M122/LUCERT20C --raw swarm/M120/lane/raw_m7.json --threads 32 --probe-only 2>&1 | tee -a ../out/M122/LUCERT20C/lucert.log
```

The same question as LUCERT20B, but probe only (LUCERT20B also built the certificate, which needs about 300 GB and
is needed only if the probe finds a target; that is CERT20C below). Cancel LUCERT20B when this one is submitted.
If preempted: Slurm requeues it and the same command continues. If killed by the time limit (48 h; not expected):
submit the same command again from the same worktree.

Endings (as M120's LUCERT20B, `swarm/M120/cluster/README.md`):
- `RESULT: K_D = 0 at degree 20 (mod 2147483647; parities probed: 2 of 2) ..`, exit 3: no universal form at degree
  20 (mod p, CLAIM); the universal degree is 21 or more (expected by M120's models). CERT20C then never runs (its
  dependency fails): cancel it.
- `K_D: dimension N ..; .. target chosen: k^A*b^I*g^C*r2 (degree 20, parity P)`, exit 0: a target; CERT20C starts.
- `RESULT: K_D has dimension N at degree 20 but no monomial ..`, exit 3: forms in `forms_D20_p*.txt`; next steps as
  in `swarm/M120/result.md`, Section 6 ("If a probe ends with .. but no monomial").
- `the checkpoint in .. belongs to another input`, `FAIL`, `bad pivot`, `no memory ..`, a kill for memory: not a
  result. For memory: rerun with more memory (the same command continues from the checkpoint).

## CERT20C (requested 30 Nov): the certificate at degree 20, only if LUCERT20C finds a target

```bash
# CERT20C: mit_preemptable, 32 cores, 400 GB, 48 h; --dependency=afterok:<LUCERT20C>; a checkout at b52a9c7 or later
# (M120's code; the pinned worktree of CERT21B, ../mhd_m120_cert21b at d21cfd0, will do)
python3 swarm/M120/lane/lucert_auto.py univ 20 ../out/M122/LUCERT20C --raw swarm/M120/lane/raw_m7.json --threads 32 --reuse-probe 2>&1 | tee -a ../out/M122/LUCERT20C/cert20.log
```

M120's certificate step, unchanged (as CERT21B): it reuses the probe logs `luprobe_D20_p<parity>.log` and
`cols_D20_p<parity>.txt` of LUCERT20C (tested on the workstation: M120's `lucert_auto.py --reuse-probe` on a
directory written by M122's `--probe-only`, after a kill and a resume, gives the bit-identical certificate; test T5).
Memory: M120's LU block 179239 x (about 142000) x 8 bytes = about 205 GB, plus the exact check. Endings and the
restart rule as CERT21B: `CERTIFICATE OK: .. degree [20]` = part (b) proved (exact, `swarm/M120/PROOF_B.md`); killed
by the time limit: submit the same command again from the same worktree (its lifting checkpoints).

## LUPROBE21C (ready; to replace LUPROBE21B, 31014721) and CERT21C (replaces CERT21B, 31015961)

LUPROBE21B has no protection: a preemption restarts it from scratch, and it needs 10-20 h per parity. Today three
preemptions hit LUCERT19 and LUCERT20B (32 cores, 380-760 GB) within about 2.5 h. My recommendation: replace it NOW,
not only after a preemption (its log shows no progress lines, so its progress cannot be read; a replacement loses at
most the hours since its last start, a preemption later loses everything up to then). The orchestrator decides.

```bash
# LUPROBE21C: mit_preemptable, 32 cores, 380 GB, 48 h; pinned worktree at the commit of this request
mkdir -p ../out/M122/LUPROBE21C && python3 swarm/M122/lane/lucert_auto.py univ 21 ../out/M122/LUPROBE21C --raw swarm/M120/lane/raw_m7.json --threads 32 --probe-only 2>&1 | tee -a ../out/M122/LUPROBE21C/lucert.log
# CERT21C: = CERT21B with LUPROBE21C's directory; mit_preemptable, 32 cores, 1000 GB, 48 h;
# --dependency=afterok:<LUPROBE21C>; the same pinned worktree as CERT21B (../mhd_m120_cert21b at d21cfd0)
python3 swarm/M120/lane/lucert_auto.py univ 21 ../out/M122/LUPROBE21C --raw swarm/M120/lane/raw_m7.json --threads 32 --reuse-probe 2>&1 | tee -a ../out/M122/LUPROBE21C/cert21.log
```

Order: cancel LUPROBE21B (31014721); CERT21B (31015961) then can never start (afterok on a cancelled job): cancel it
too; submit LUPROBE21C, then CERT21C with `--dependency=afterok:<LUPROBE21C>`. CERT21B has not started, so it has no
checkpoint to lose. (Alternative that keeps CERT21B's job: run LUPROBE21C with `../out/M120/LUPROBE21B` as its
directory, and `scontrol update JobId=31015961 Dependency=afterok:<LUPROBE21C>`; the old partial
`luprobe_D21_p1.log` there has no RESULT lines and is appended to. I prefer the new directory.)

How CERT21C reads the new outputs: M120's `lucert_auto.py --reuse-probe` looks in OUT_DIR for
`luprobe_D21_p<parity>.log` with the line `RESULT parity <parity>: monomials ..`, skips the probe of that parity,
takes the target from those lines (smallest power of b, then of kappa) and runs M120's `maccert.py .. --cols
OUT_DIR/cols_D21_p<parity>.txt`. M122's `lucert_auto.py` writes exactly these files and lines (a killed run of a
parity leaves no RESULT line; the finished run writes them once, after the cols and forms files).

Endings of LUPROBE21C: as LUPROBE21B (`swarm/M120/cluster/README.md`, LUPROBE21B; `swarm/M120/result.md`,
Section 6): `.. target chosen: k^A*b^I*g^C*r2 (degree 21 ..)`, exit 0: mod p, the first target holds on the whole
plane as one identity of degree 21; CERT21C starts. `RESULT: K_D = 0 at degree 21 ..`, exit 3: the universal degree
is 22 or more; cancel CERT21C. Anything else: not a result (for memory: rerun with more; it continues).

Warning on CERT21B/CERT21C (not changed by this lane): M120's certificate step recomputes its LU (3-7 h at degree 21,
M120's estimate) at every start, also after a preemption during the 8-29 h of lifting; only the lifting has a
checkpoint. Under today's preemption rate the job may restart many times. `swarm/M122/result.md` says what would
fix it.
