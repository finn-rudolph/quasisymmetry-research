STATUS 01:01 | now: done | since last: final suites T1-T11 all PASS with asserted kills (tests/results.txt, results_lu.txt; suite commit 3b73e2a, lane code a85d135); LUCERT20C/CERT20C withdrawn; LUPROBE21C, CERT21C, CERT21D ready, not registered | next: none (lane ended)

# M122 notes

Brief: `BRIEF.md` (make M120's probe survive preemption). Started 29 Nov 23:56, ends 30 Nov 02:56.

## Design (and why)

- The probe's outputs are invariants of the row space of the dense block S (after the triangular block is taken
  out): its rank; its column rank profile (= the pivot columns of ANY row echelon form); the space rowspace(S) ∩
  span(target columns) (= the span of the echelon rows whose pivot is a target column). `luprobe.py` keeps only the
  sorted pivot columns and the REDUCED echelon form of the target rows, in the order of their pivot columns. So any
  echelon form gives bit-identical cols and forms files, and the same certificates downstream.
- Right-looking elimination (M120): its state at time t is the remaining block R(t). From LUCERT19's trajectory:
  67 % of the block at 5 % of the time, 45 % at 16 %, 30 % at 38 %, 19 % at 56 %, 10 % at 77 %. At degree 21
  (599 GB, 32-bit) a checkpoint is 400 GB for most of the first hours. Storing L and U instead is larger. Recomputing
  R(t) from the pivot rows costs about the elapsed time. So the right-looking state cannot be checkpointed within
  1 TB early on (rejected; see "Dead ends").
- Row-incremental ("chunked") elimination (M122): take the rows of S in chunks of h (8192), in M120's row order.
  State = E, the echelon rows found so far, each from its pivot column on (a staircase; the pivot columns distinct).
  A chunk: its rows of S are recomputed from the sparse input (the SCHUR step: seconds), reduced by E (E's rows in
  increasing pivot column, 64 at a time: multipliers first, then the update tile by tile, as M120's `eliminate32`),
  then eliminated with column skipping by M120's `eliminate32`; its pivot rows are new rows of E. The state E only
  GROWS: the checkpoint is an append-only file plus a commit record. No image, no second copy.
  Storage = memory = 4 bytes per staircase entry, measured 27-38 % of the 32-bit block (small cases) and about 30 %
  on LUCERT18/19's pivot trajectories (sum of (r2 - pc)); plus one chunk (h x r2 x 4 bytes).
- Cost: the same multiply-adds as the right-looking elimination (each pair (row, pivot row before it) costs the width
  of the pivot row from its pivot column on, in both), and about the same memory traffic. Measured 1.09-1.15 times
  M120's 32-bit probe (model D17, 15049 x 23979, 4 threads, 2 to 15 chunks). Not measured at cluster size.
- Bonus: a probe now needs E + one chunk, not the block: degree 21 about 170-260 GB instead of 600-700 GB.
- Certificate step (beyond the brief, downstream): M120's `maccert.py` recomputes its LU (3-7 h at degree 21) at
  every start, also when its lifting resumes from its hourly checkpoint. M122's `dixon_abcd.c` writes the packed LU
  (r2 x r2 x 4 bytes; the permutation P; header with the input's fingerprint) to `OUT.lu` after the LU, and reads it
  at a later start of the same input instead of computing it. Same LU, same rows R, same digits: same certificate.
  The LU phase itself is still not resumable (its state is the full block; a row-incremental LU is possible but
  changes the row choice: "Next").

## Files (all in swarm/M122/)

- `lane/dixon_abcd.c`: M120's program plus `probe_chunked` (probe mode with a 7th argument, the checkpoint
  directory; ABCD_CHUNK = h, ABCD_BLOCK = rows of E per pass; ABCD_STOP_AFTER = n stops after chunk n, for tests)
  and `lu_load`/`lu_save` (ABCD_NO_LUFILE=1 disables). Input fingerprint: a 64-bit FNV-type hash of every int64
  read. Checkpoint: CKDIR/E.bin (records: int64 pivot column, then r2 - pc uint32 residues), CKDIR/E.commit
  (magic, fingerprint, N, r, r1, p, NT, nrest, h, chunks done, rows of E, bytes, hash of E.bin): written after
  fflush + fsync of E.bin, by tmp + fsync + rename. On resume: refuses another input; reads E.bin up to the
  committed bytes, checks the hash, every residue < p and every pivot non-zero and the pivot columns distinct,
  truncates a partial append.
- `lane/luprobe.py`: M120's with the chunked probe (WORK/ck_p<parity>/), cols and forms files written BEFORE the
  RESULT lines, the checkpoint removed after them; `--no-ckpt` = M120's probe; `--keep-input` for tests; maccert
  imported from swarm/M120/lane.
- `lane/lucert_auto.py`: M120's; finished parities always reused, logs appended (`=== start ..` line per run),
  probe = M122's luprobe.py, certificate step = M122's maccert.py, check = M120's certcheck.py.
- `lane/maccert.py`: M120's with the LU file (compiles M122's dixon_abcd.c; deletes OUT.lu at the end).
- `tests/run_tests.sh` (T1-T6) -> `tests/results.txt`; `tests/run_tests_lu.sh` (T7-T10) -> `tests/results_lu.txt`;
  `tests/time_probe.py` (timings).
- `cluster/README.md`: LUCERT20C, CERT20C (withdrawn); LUPROBE21C, CERT21C, CERT21D (ready, not registered);
  the default use of M122's scripts for long probes.

## Results (internally checked, workstation, 4 threads)

- D14 universal raw29.json, both parities, chunk 700 (6 chunks): cols, forms identical to M120's luprobe (64-bit).
- Model all t_{k,1} = 0, D17 universal, both parities (K_D = 57 + 64 = 121 forms, so the target-row path is used):
  identical to M120's luprobe with ABCD_S32=1; 40 s vs 36 s per parity.
- Timings on that case (`tests/time_probe.py`, parity 0): M120 32-bit 36.4 s; chunked h = 8192/64: 41.8 s,
  2048/64: 40.4 s, 2048/128: 40.9 s, 1024/64: 39.5 s; all with the same rank and pivot columns.
- Kill tests (parity 1, chunk 2048, 8 chunks): stop after chunk 3, resume, SIGKILL during chunk 6, 1.2 MB of junk
  appended to E.bin, resume: identical cols and forms; checkpoint removed at the end.
- End to end, line 0:1, raw29, t2 = t3 = 0, D15: M122 lucert_auto stopped after chunk 4 of 8 and rerun: certificate
  bit-identical to M120's uninterrupted lucert_auto (sha256 5eadf387..61287b75, CERTIFICATE OK).
- M120's lucert_auto --reuse-probe (CERT21B's route) on a directory of M122's --probe-only after a kill: reuses the
  log, same target, bit-identical certificate.
- Model D16 (K_D = 0), SIGKILL during parity 0 after parity 1 finished: parity 1 reused, parity 0 resumed; cols and
  RESULT lines identical to M120's lucert_auto.
- Input determinism: the probe input is byte-identical across PYTHONHASHSEED 1 and 777 (sha256 ad51f342..).
- LU file: maccert killed after its lifting checkpoint of 16 steps; restart: "checkpoint found" + "LU read";
  certificate sha256 5eadf387.. (identical); all work files incl. OUT.lu removed.

## Dead ends

- Checkpointing M120's right-looking state: R(t) is 45-100 % of the block in the first 16 % of the time (LUCERT19);
  400-600 GB at degree 21. Two images for a safe replace double it. Recomputing R(t) from the pivot rows costs about
  the elapsed time (the scans of skipped columns are cheap; the updates are the work). Only the late part of the
  run could be protected. Rejected in favour of the chunked elimination, whose state grows from 0 to ~30 %.

## Next (not done)

- A resumable LU for the certificate step (row-incremental like the probe, storing the multipliers of each new
  echelon row: E plus a triangular T, r2^2 entries in all, as the packed LU). Its row choice differs from M120's
  right-looking LU, so its certificates would differ from M120's (both valid; each run reproducible). 1-2 days.
- A timing of the chunked probe at cluster size (e.g. degree 20 as a 32-core job: 42 min per parity with M120's
  blocked code, LUCERT20B; K_20 = 0 known).
## Inbox (00:3x)
- Orchestrator, from M121's brief writer: M120's `maccert.line_generators` always adds the variable r2; for systems
  without r2 (part (i) line systems, non-M112 systems) `--zero r2` avoids inflated matrices. M122's scripts pass
  `--zero` through unchanged (luprobe, maccert), so this holds for them too. The (b) jobs here (raw_m7.json) need r2.

## Orchestrator's message (00:40)
- LUCERT20B finished on its third start (K_20 = 0, 42 min per parity): LUCERT20C dropped (never registered).
  LUPROBE21B has run 3 h unpreempted: keep a ready replacement (LUPROBE21C, CERT21C, not registered). Make the code
  the default for future long probes: `cluster/README.md`, last section (I cannot edit shared code or M120).
- Added CERT21D (CERT21B's job with the LU file on LUPROBE21B's directory; T11 tests that route).
- From LUCERT20B's log: staircase 28 % at degree 20 (68 GB in 32 bits); degree 21 estimate 3-4 h per parity.

## Test-suite note (00:50)
- The first two runs of `tests/run_tests.sh` (00:23, 00:36) did NOT kill run 2 of T3: the kill loop waited for a line
  in a file written through `grep` without --line-buffered, so the line came only at the end; run 3 then started
  fresh. Those T3 PASS lines tested identity only. Fixed (line-buffered; the suites now assert each kill). The manual
  kill tests of 00:10-00:12 (in `Results` above) did kill (PIDs printed, RESUME at chunk 3 and chunk 5).
- On the loaded workstation (load 5) the suite's T2 gave chunked/M120 32-bit = 114/85 and 89/79 s; the sequential
  timing runs (00:15, `tests/time_probe.py`) 1.09-1.15. So 1.1-1.35 on this machine depending on load.
