Last updated 2026-11-30 by M122 (Claude Opus 5.5)

# M122 result: M120's mod-p probe survives preemption

**In one paragraph.** The probe can be made resumable within the storage limit, by changing the order of the
elimination rather than by dumping it. The probe's outputs (rank, pivot columns, K_D, the forms) are invariants of
the row space, so any echelon form gives them bit for bit. M122's probe takes the rows of the dense block in chunks
of 8192, reduces each chunk by the echelon rows found so far and eliminates it; its new echelon rows are APPENDED to
a file and a commit record is written after every chunk. A preempted job, requeued with the same command, reads the
rows back and continues with the next chunk: it loses at most one chunk (about 6-12 min at degree 21) plus 5-10
minutes of restart. The file is the staircase of the echelon form, about 30 % of the 32-bit block (68 GB at degree
20 from LUCERT20B's pivots, 150-240 GB at degree 21), and the probe's memory drops by the same factor (it never
holds the block): degree 21 fits in 380 GB instead of 700 GB. On the workstation the chunked probe takes 1.1-1.35
times M120's 32-bit probe (1.09-1.15 when the machine was quiet), gives cols and forms files identical to M120's 64-bit and 32-bit probes, and after kills
(stops, SIGKILL, a damaged partial append) the same files and the same certificate (sha256 identical to M120's
uninterrupted run). Cluster: LUCERT20B finished by itself (K_20 = 0), so its replacement was withdrawn at the
orchestrator's request; LUPROBE21C and CERT21C are ready (not registered) in case LUPROBE21B is preempted.
Downstream, M120's certificate step recomputes a 3-7 h LU at every restart of its lifting; M122's copy keeps the LU
in a file and reads it back (same certificate); CERT21D, ready, is CERT21B with that copy, and I recommend it in
place of CERT21B in any case. The LU phase itself is still not resumable. M122's `lucert_auto.py` and `luprobe.py`
take M120's arguments and write M120's files: they can be the default for long probes (`cluster/README.md`, last
section).

## 1. Results

Evidence: internally checked (my own tests on the workstation, 4 threads, under 3 GB; no referee). Nothing here is a
mathematical result; the probes stay CLAIM-level (mod p), the certificates exact as before.

**R1. A resumable probe** (`lane/dixon_abcd.c`, function `probe_chunked` and the comment above it; `lane/luprobe.py`,
`lane/lucert_auto.py`). Design and correctness argument: `NOTES.md`, "Design". The checkpoint (`E.bin`, `E.commit`
in `<OUT>/work_probe_D<D>/ck_p<parity>/`) is checked on resume: the input's fingerprint, the bytes and a hash of
`E.bin`, every residue below p, non-zero and distinct pivots; a partial append after the last commit is cut off; a
checkpoint of another input is refused (exit 2, "not a result"). Finished parities are never recomputed (their RESULT
lines in `luprobe_D<D>_p<parity>.log`), logs are appended to, and the cols and forms files are written before the
RESULT lines, so a RESULT line in a log means that its files exist.

**R2. Identical outputs** (`tests/run_tests.sh` -> `tests/results.txt`, T1-T6; the final runs of both suites, at
01:00 on commit 3b73e2a with the lane code of a85d135, pass all 11 tests and assert that every kill happened):
- T1: universal raw29.json, degree 14, both parities, 6 chunks: cols and forms identical to M120's 64-bit probe.
- T2: model t_{2..6,1} = 0, degree 17, both parities, K_D = 57 + 64 = 121 forms (so the rows on the target columns
  are used): identical to M120's 32-bit probe (ABCD_S32=1).
- T3: the same, parity 1, 8 chunks, stopped after chunk 3, SIGKILL during chunk 6, 1.2 MB of junk appended to the
  file, resumed twice: identical files; the checkpoint is removed at the end.
- T4: end to end, line b = 0 with t2 = t3 = 0, degree 15, stopped after chunk 4 of 8 and run again: the certificate
  is bit-identical to M120's uninterrupted `lucert_auto.py` (sha256 5eadf387..61287b75, `CERTIFICATE OK`).
- T5: M120's `lucert_auto.py --reuse-probe` (the route of CERT21B) on a directory written by M122's `--probe-only`
  after a stop and a resume: it reuses the logs and gives the same certificate.
- T6: model degree 16 (K_D = 0), SIGKILL during parity 0 after parity 1 finished: parity 1 reused, parity 0
  resumed; cols and RESULT lines identical to M120's.
- The probe input is byte-identical across Python hash seeds (needed for the fingerprint check).

**R3. Cost** (`tests/time_probe.py`; model degree 17, parity 0, block 15049 x 23979, 4 threads, sequential runs;
in the test suites on the loaded workstation the ratio was 1.13 and 1.34, T2):
M120's 32-bit probe 36.4 s; chunked 39.5-41.8 s for chunks of 1024-8192 rows (2-15 chunks), the same rank and pivot
columns in every run. Argument for large sizes: the same multiply-adds as the right-looking elimination (each
pair (row, earlier pivot row) costs the width of the pivot row in both) and about the same memory traffic; not
measured at cluster size. Storage: the staircase was 38 % (degree 14) and 27 % (model, degree 17) of the 32-bit
block, and 28-32 % from the pivot trajectories of LUCERT18, LUCERT19 and LUCERT20B; I size with 40 %. With
LUCERT20B's rate (42 min per parity at degree 20 on 32 cores, blocked 64-bit) the degree-21 probe should take about
3-4 h per parity with M120's code and 3.5-5.5 h with M122's (39 chunks of about 6-8 min).

**R4. The LU file of the certificate step** (beyond the brief; `lane/maccert.py` = M120's with M122's C program;
`lu_load`/`lu_save` in `lane/dixon_abcd.c`). After the LU the program writes the packed LU (r2 x r2 x 4 bytes, the
permutation, the input's fingerprint) to `abcd.out.lu`; a later start on the same input reads it. Tests
(`tests/run_tests_lu.sh` -> `tests/results_lu.txt`, T7-T11): a kill after a lifting checkpoint, a kill after the LU
file and before any checkpoint, a truncated LU file (ignored, LU recomputed), the chain M122 `--probe-only` -> M122
certificate step, and M120 `--probe-only` -> M122 certificate step (CERT21D's route): every certificate
bit-identical to M120's uninterrupted run. At degree 21 the file is
90-190 GB (r2 = 150000-220000) and saves 3-7 h at every restart during the 8-29 h of lifting.

**R5. Cluster commands** (`cluster/README.md`; none registered): LUCERT20C and CERT20C withdrawn (LUCERT20B
finished, K_20 = 0). Ready: LUPROBE21C (replaces LUPROBE21B if it is preempted: 32 cores, 380 GB instead of 700 GB)
with CERT21C (afterok LUPROBE21C, 1000 GB), and CERT21D (CERT21B with the LU file, on LUPROBE21B's directory, the same
dependency; recommended now). Each section says how to read the endings and how the certificate step reads the
probe's files. Last section: how to use M122's scripts as the default for long probes.

## 2. What this says about the problem (heuristic)

- The universal probes of part (b) are limited by preemption more than by memory or time: LUCERT20B (42 min per
  parity) needed three starts, and a multi-hour elimination on `mit_preemptable` needs a state that can be saved;
  the right-looking elimination's state is the whole block for most of its run. The row-incremental order has a
  state that starts at zero and grows to about 30 %: this is what makes a checkpoint fit, and it also cuts the
  memory by a factor of about 3.
- That the outputs are row-space invariants is what frees the elimination order. A certificate (a choice of rows)
  is not an invariant, so the same trick for the certificate's LU changes the certificate (still valid, still
  reproducible); that is why R4 only keeps the finished LU.

## 3. What failed or was not done, with scope

- Checkpointing M120's right-looking elimination: not done, by design. Its remaining block is 45-100 % of the block
  during the first 16 % of the time (LUCERT19's trajectory), 400-600 GB at degree 21; only the late part of a run
  could be protected. Recomputing it from the pivot rows costs about the elapsed time.
- Not measured: the chunked probe at cluster size (the 1.1 ratio is from blocks of 15000 x 24000 on 4 threads).
  If it is slower on 32 cores (memory traffic), the chunk size and ABCD_BLOCK (rows of E per pass, 64) are the knobs;
  B = 128 gave the same time on the workstation.
- The LU of the certificate step (3-7 h at degree 21) is still not resumable; a preemption during it restarts it.

## 4. Pending cluster requests (`cluster/README.md`)

None registered; no job of this lane has run. Ready: LUPROBE21C + CERT21C (if LUPROBE21B is preempted) and CERT21D
(recommended in place of the pending CERT21B, which recomputes its LU at every restart).

## 5. Ideas not pursued, next steps

1. A resumable LU for the certificate (row-incremental as the probe, keeping for each new echelon row its
   multipliers on the earlier rows; E plus a triangular T, r2^2 entries in all, as the packed LU now). Its rows R
   differ from M120's right-looking choice, so its certificates differ from M120's (each valid and reproducible).
   1-2 days with tests; needed only if CERT21 cannot get through its LU between preemptions.
2. A 32-core timing of the chunked probe at degree 20 (42 min per parity with M120's blocked code; 32 cores,
   160 GB, 1.5-2 h for both parities; K_20 = 0 is known, so it doubles as a second run of LUCERT20B's ranks) to check
   the 1.1 ratio at size before it is used for a decisive job.
3. The same chunked elimination would serve any other large Macaulay probe of the swarm (e.g. M120's part (i)
   universal problem, 86-267 GB dense blocks at stage 15): it needs about a third of the memory and survives
   preemption.
