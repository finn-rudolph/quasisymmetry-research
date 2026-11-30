Last updated 2026-11-30 by the referee of M122 (Claude Opus 5.5)

# M122 review: M120's mod-p probe made resumable; the LU file of the certificate step

M122 is a tooling lane: it states no mathematical result. The question put to this review (orchestrator): can the
resumable probe or the LU file **silently** give a wrong probe result (rank, pivot columns, K_D) or a restart that does
not continue the same computation? CERT21D (job 31040320, M122's code, after LUPROBE21B) depends on the LU file.

**Answer.** I found no way to a silently wrong rank, pivot set or K_D from the resumable probe, and no way for the
LU file to change a lifting digit silently. This rests on reading every changed line (`swarm/M122/lane/dixon_abcd.c`
`probe_chunked`, `reduce_by_E`, `lu_load`/`lu_save`; the diffs of `luprobe.py`, `lucert_auto.py`, `maccert.py` against
M120's) and on independent tests against a second engine (python-flint's `nmod_mat.rref` of the whole matrix, without
the triangular split): 315 random matrices, 190 SIGKILLs at random moments, 60 synthetic liftings with damaged LU
files; and a rerun of the lane's suites T1-T11. One real trap is outside the C code: M122's `lucert_auto.py` reuses
the RESULT lines in an output directory without checking that they answer the same question (Errors, item 1). It
does not affect CERT21D, but it must be fixed before M122's scripts become the default for long probes.

## Verdicts

**R1. The resumable probe** (`lane/dixon_abcd.c` `probe_chunked`; `lane/luprobe.py`, `lane/lucert_auto.py`).
Statement: for a probe input (sparse rows, triangular pivot rows, NT target columns last) the chunked probe gives the
rank, the set of pivot columns and the span of the echelon rows on the target columns of the dense block; a run
killed at any moment and started again with the same input continues from its last commit and gives the output file
of an uninterrupted chunked run with the same chunk size, byte for byte. **ACCEPTED.**
- Correctness (read line by line). The outputs are invariants of the row space: the pivot columns of any row echelon
  form are the column rank profile; the echelon rows with pivot in the (last) target columns span
  rowspace ∩ span(targets); with the triangular rows (Schur rows vanish on the triangular pivot columns) the union is
  again an echelon form of the whole matrix, so the same holds for A, not only for S. `luprobe.py` keeps only the sorted
  pivot columns and the reduced echelon form of [triangular target rows; K rows] (inserted in increasing pivot column,
  so its row order is invariant too). The chunk step: Schur rows as in M120 (identical loop); `reduce_by_E` (E's rows
  sorted by pivot, B at a time: forward substitution for the multipliers, then the tile update; every column >= the
  block's first pivot is updated, columns before it are not touched by rows of that block); M120's `eliminate32` with
  column skipping on the reduced chunk (its pivot rows are exact from their pivot column on and truly zero before it).
  Lazy reduction bounds: buf < M < 2^63, products < p^2 < 2^62, so no overflow; all arithmetic is exact mod p, so the
  result does not depend on threads or ABCD_BLOCK. A useful extra fact: whatever multipliers `reduce_by_E` used, the
  reduced chunk is chunk - (combination of E), so E plus its new pivot rows still spans the rows taken so far; the
  check after every chunk that all pivot columns are distinct (`two echelon rows with one pivot column`, exit 2) then
  makes E an echelon basis. So a wrong reduction is either harmless or stops the run; it cannot change the answer
  silently. Three mutants with a broken `reduce_by_E` (wrong multipliers, a skipped update) or a missing resume sort
  were each stopped by this check on the first random case (`review/mut/m1.c`-`m3.c`).
- Resume (read). The commit record is written after fflush + fsync of E.bin, by tmp + fsync + rename; on resume:
  magic, the input's fingerprint (a 64-bit hash of every int64 of the input), N, r, r1, p, NT, nrest must match;
  h is taken from the record (ABCD_CHUNK of the restart is ignored, as it must be); every record of E.bin up to the
  committed count is re-read with its hash, bytes, residues < p, non-zero pivot, distinct pivots; a partial append is
  cut off; E's order is rebuilt by pivot column, which is exactly the order of the uninterrupted run. The loop then
  starts at chunk `done`. Two mutants that skip a chunk on resume or damage the K rows are caught by the tests below
  (`review/mut/m4.c`, `m5.c`), so the tests can see such errors.
- Independent tests (`review/fuzz_probe.py`, logs `review/fuzz_small.log`, `review/fuzz_big.log`): 300 random
  matrices (r <= 260, up to 3r rows, primes 3, 5, 7, 65521, 1000003, 2^31-1; rows zero mod p, multiples of p before a
  triangular pivot, entries up to 2^70, target columns that are triangular pivots) and 15 with r2 > 2048 (several
  column tiles), chunk sizes 1 to nrest+5, ABCD_BLOCK 2 to 128, 1-4 threads. In every case M120's probe (64-bit
  blocked, plain loop, 32-bit), M122's chunked probe, and M122's probe stopped 1-3 times (ABCD_STOP_AFTER) and resumed
  with another ABCD_CHUNK, ABCD_BLOCK and thread count, with random junk appended to E.bin, all agree with flint
  (rank, pivot columns, K_D as an rref), and the resumed output file is byte-identical to the uninterrupted chunked
  run. 0 failures; about 8 min on cores 8-11. `review/kill_test.py` (log `review/kill_test.log`): 20 matrices with
  r2 > 2048 and 18-126 chunks, SIGKILL after random delays (also inside the append and the commit), 4-19 kills each,
  190 in all: every final output byte-identical to the uninterrupted run and equal to flint's answer.
- The lane's suite rerun on a copy: T1-T6 PASS (end of this section).

**R2. Identical outputs on the real systems** (T1-T6: cols and forms files equal to M120's 64-bit and 32-bit probes;
kills; T4/T5 certificates equal to M120's uninterrupted run). **ACCEPTED** (rerun, below), with the scope: the cols
and forms files and the RESULT lines are identical; the C program's raw output (the unreduced K rows) is not, and
need not be. "The probe input is byte-identical across Python hash seeds": reproduced on one case (line 0:1,
degree 15, t2 = t3 = 0, parity 1: sha256 e0475015.. with PYTHONHASHSEED 1 and 777); were it false somewhere, the
fingerprint check would refuse the checkpoint (a failed job, not a wrong result).

**R3. Cost** (1.09-1.15 times M120's 32-bit probe on a quiet workstation, 1.13-1.35 under load; staircase 27-38 %
of the block; degree 21 about 3.5-5.5 h per parity, 380 GB). **CLAIM** for the cluster figures; the workstation ratio
is reproduced (my rerun of T2: 100 and 96 s against 91 and 85 s, ratio 1.10-1.13; the lane's own timings are in
NOTES.md only). I checked the size estimate from LUCERT20B's pivot trajectory
(`rounds/R13/cluster_out/M120_LUCERT20B/`): the staircase sum is about 1.69e10 entries = 67 GB in 32 bits, 28 % of
the block, as stated. E's final size is itself an invariant (one row of r2 - c entries per dense pivot column c), so
any finished probe of the same degree gives it (approximately from its `PROBE pivot` lines every 10000 pivots). Not
measured at cluster size; the lane says so.

**R4. The LU file of the certificate step** (`lu_save`, `lu_load`; `lane/maccert.py`). Statement: a restart of the
certificate step on the same input reads the packed LU and the permutation instead of computing them and gives the
same certificate. **ACCEPTED.**
- Read: the file is written to OUT.lu.tmp, fflush + fsync, renamed; header with magic, fingerprint, N, r, r1, r2,
  nrest, p; read back only on a full match and full length, diagonal non-zero and < p. The loaded path uses exactly
  what the computed path leaves (packed rows 0..r2-1, P, invd from the diagonal). The digits of a lifting step are
  determined by R and d alone (A[R, :] is regular mod p), and the C program checks every step (`FAIL the solve mod p is
  wrong`); R comes from the saved P, and `maccert.py` refuses a checkpoint whose R differs. So a restart continues the
  same computation, or stops loudly.
- Independent tests (`review/lu_test.py`, log `review/lu_test.log`; 60 random full-rank matrices, primes 101 to
  2^31-1): M120's program, M122's with ABCD_NO_LUFILE=1, M122's fresh (writes the file), M122's again (reads it), and
  M122's `resume` from M120's residual after one batch with the LU file: all outputs byte-identical to M120's. Damaged
  files: header, short file, the LU file of another input of the same sizes (other right-hand side): ignored, LU
  recomputed, identical output (60/60 each). One entry of L or U changed: `FAIL the solve mod p is wrong` (49) or
  identical digits (11, the entry was not used in the few steps run). Permutation damaged (120 runs): FAIL (95),
  identical output (4), one crash after READY (out-of-range index), and 20 runs with no error and identical digits
  but another R in the header (the changed positions had digit 0 in the steps run); such a run is a correct lifting
  for its own R, would stop at the first non-zero digit there, and is refused by maccert's R check on a resume. No
  damage changed a digit silently.
- The lane's T7-T11 rerun on a copy: all PASS (end of R5).

**R5. Cluster commands** (`cluster/README.md`). CERT21D is CERT21B's command (same arguments, directory, resources,
dependency) with M122's script; I checked the arguments against `swarm/M120/cluster/README.md` CERT21B. LUPROBE21B
ran M120's code at 4b27873; between that commit and 812916f (CERT21D's worktree) `luprobe.py` changed only its
progress lines, `maccert.py` only `solve_abcd` and options (the generators, monomials and rows are unchanged), so
CERT21D reads LUPROBE21B's cols file and RESULT lines exactly as CERT21B would have. The lane code is identical at
a85d135, 812916f and HEAD. LUPROBE21C is LUPROBE21B without ABCD_S32 (ignored by the chunked probe), 380 GB: about
E (<= 240 GB) + one chunk (17 GB) + the sparse input and Python; plausible. **ACCEPTED** as commands.

Suite reruns (copies of the lane's scripts writing to `review/`; 30 Nov 01:25-01:37, cores 8-11, code identical to
a85d135): `bash swarm/M122/review/rerun_tests.sh` -> `review/rerun_results.txt`: T1-T6 all PASS, every kill
asserted (about 11 min); `bash swarm/M122/review/rerun_tests_lu.sh` -> `review/rerun_results_lu.txt`: T7-T11 all PASS
(47 s), every certificate sha256 5eadf387.., M120's uninterrupted one.

To rerun my tests: build `review/bin/ref` and `review/bin/new` with `cc -O3 -march=native -fopenmp` from
`swarm/M120/lane/dixon_abcd.c` and `swarm/M122/lane/dixon_abcd.c`, then `swarm/sw run M122
swarm/M122/review/fuzz_probe.py 100 101` (seeds 101-103; `.. 12 31 big`), `.. kill_test.py 16 22`,
`.. lu_test.py 60 7`, and `bash swarm/M122/review/reuse_demo.sh`.

## Errors and overstatements

1. **RESULT lines are reused for another question** (`lane/lucert_auto.py` lines 69-70). M122 made the reuse of a
   finished parity automatic (M120 did it only with `--reuse-probe`), but the log name `luprobe_D<D>_p<parity>.log`
   does not encode WHICH, `--raw`, `--zero`, `--mult`, `--extra` or `--prime`, and the log records none of them. A
   second probe of another question in the same OUT_DIR silently reports the first one's answer. Demonstrated
   (`review/reuse_demo.sh`, log `review/reuse_demo.log`): line 0:1 at degree 15, then line 1:1 into the same
   directory: M122 prints line 0:1's `K_D: dimension 5 .. target k^2*s^11*r2 (parity 1)`; the true answer for 1:1
   (M120, own directory) is `K_D: dimension 7 .. target k*s^12*r2 (parity 0)`. For a positive answer the certificate
   step would then fail its exact check; for `K_D = 0` the wrong CLAIM would stand. The checkpoint itself is safe (its
   fingerprint is checked). Not relevant to CERT21D (LUPROBE21B's directory holds one probe; CERT21B had the same
   reuse rule with its flag). Fix before M122's scripts become the default (cluster/README.md, last section): write
   the probe's arguments (or the sha256 of the probe input) into the log at each start and reuse RESULT lines only
   under a matching header; until then, one OUT_DIR per question, never reused.
2. `luprobe.py` line 165 prints "not a result (the same command continues from the checkpoint)" also when the C
   program refuses a checkpoint of another input (exit 2): there the same command fails again, and the checkpoint
   must be removed by hand. Fail-closed; only the message is wrong.
3. A job killed between the RESULT lines and `shutil.rmtree(ckdir)` (`luprobe.py` lines 201-205) leaves E.bin (up to
   240 GB at degree 21) on scratch for good: the parity is never probed again, so nothing removes it. The README's
   clean-up note covers cancels only. After LUPROBE21C (if run), check `work_probe_D21/ck_p*`.
4. `lu_load` checks no hash and does not range-check P (an index out of range is read out of bounds); `maccert.py`
   removes OUT.lu only after success. A damaged LU file (only possible through storage damage: it is written by
   rename) therefore makes every restart stop with `FAIL the solve mod p is wrong` until it is deleted by hand. Loud,
   not wrong. Cheap fix: a hash in the header, a range check of P, delete OUT.lu on a FAIL.
5. R3's numbers have no log in git (NOTES.md only); minor.

## Relation to the graph

No mathematical fact is new, changed or contradicted. M120's probe results (K_19 = K_20 = 0 mod p, the universal
degree of part (b) at least 21; not yet merged) came from M120's code, not from M122's. M122's code is a tool; if the
merge records M120's probe under "Tools and engines" (M120 REVIEW, Tools), this is the proposed entry beside it:

> **M122's resumable probe and LU file** (`swarm/M122/lane/dixon_abcd.c`: `probe_chunked`, `lu_save`/`lu_load`;
> `swarm/M122/lane/luprobe.py`, `lucert_auto.py`, `maccert.py`). The chunked probe gives the same rank, pivot columns
> and K_D as M120's probe (`swarm/M120/lane/luprobe.py`), also across kills and restarts; the LU file leaves the
> certificate step's digits and certificates unchanged. [exact | ACCEPTED as a tool] (M122 REVIEW, R1, R2, R4).
> Evidence: reading; `swarm/M122/review/fuzz_probe.py`, `kill_test.py`, `lu_test.py` against python-flint
> [e6534b44]; the lane's suites `swarm/M122/tests/` rerun. Notes: the probe's outputs are mod p (CLAIM per result,
> one prime); a certificate made with the LU file is checked exactly as before, so the LU file is not in the trust
> base of any proof. `lucert_auto.py` reuses RESULT lines across questions in one output directory (REVIEW, Errors 1).

Later probe results from M122's code (LUPROBE21C, degree 22) stand on the same footing as M120's (CLAIM, one prime).

## Open questions

- Is the chunked probe within the lane's 1.1-1.35 factor at cluster size (32 cores, blocks of 300000 x 500000)? Its
  per-chunk scan of all r2 columns and its reduction by E have the same total work as the right-looking elimination;
  the memory traffic is the unknown.
- Can CERT21D get through its 3-7 h LU between preemptions? The LU phase is the one step of the degree-21 chain
  that is still not resumable (lane, Section 3).

## What it answers

The brief asked for checkpoint and resume of the probe within 1 TB; M122 gives it with a sound design (state that
grows from 0 to the staircase, about 30 % of the block, append-only) and, as a bonus, about a third of the memory, so
degree-21 probes fit in 380 GB. The premise was right: on `mit_preemptable` the long jobs of part (b) were losing their
starts (LUCERT20B three starts, LUCERT19 two). The most useful product today is R4: CERT21D's lifting (8-29 h) no
longer pays 3-7 h of LU at each restart. What remains unprotected is the LU itself.

## Tools and techniques

- **Row-incremental elimination with an append-only echelon checkpoint**: for any probe whose outputs are row-space
  invariants (rank, column rank profile, intersection with a coordinate subspace). Resumable at chunk granularity,
  bit-reproducible, a third of the memory. It applies to every large Macaulay probe of the swarm (M120's part (i)
  universal problem, 86-267 GB blocks; a second-prime run of LUCERT20B's K_20 = 0).
- **The distinct-pivot check as a safety net**: correctness of the echelon basis needs only that each stored row is
  a genuine row-space element exact from its pivot on and that the pivots are distinct; the reduction can be
  optimized freely without endangering the answer.
- My own suggestion for the certificate's LU (extends the lane's next step 1): record in the chunked probe the
  original index of the row that produced each pivot (a list of `rank` integers; `eliminate32` swaps row pointers,
  so an index array must be swapped with them). These rows span the same space as E, so on the certificate's columns
  they are a regular square system R2 with no search. The certificate step can then do a row-by-row (up-looking) LU
  of A[R2, C] only: append-only (one L row and one U row per step, r2^2 x 4 bytes in all, the size of today's LU
  file), resumable like the probe, and with r2 x r2 x 4 instead of nrest x r2 x 8 bytes of memory (at r2 = 220000,
  nrest = 315000: about 190 GB instead of about 550 GB). The certificate differs from M120's (another R) and is
  checked exactly as before. The triangular rows of the certificate's matrix are chosen on the columns C, not on all
  columns, so the mapping needs care; worth it only if CERT21D cannot finish its LU between preemptions.

## Important

- No accepted fact is affected. CERT21D may run as submitted: the LU file cannot change its certificate silently,
  and the certificate is checked exactly twice anyway.
- Before M122's `lucert_auto.py` becomes the default for long probes: fix the reuse of RESULT lines (Errors, 1), or
  keep one fresh OUT_DIR per question.

## Next steps

1. Fix Errors 1-4 (an hour; a small lane or the next lane that uses the scripts), with a test that reuses an OUT_DIR
   for another line.
2. When LUPROBE21B ends: its `PROBE pivot` lines give the size of E at degree 21 (`sum (r2 - c)` over the dense
   pivot columns, 4 bytes each); size a degree-22 chunked probe's disk and memory by extrapolating from 19, 20, 21
   rather than from the 40 % rule.
3. If CERT21D is preempted during its LU more than once: the resumable LU above (or the lane's next step 1).
4. A 32-core timing of the chunked probe at degree 20 (lane's next step 2) before a decisive job relies on it; it
   doubles as a second run of K_20 = 0, best at a second prime, which also lifts that CLAIM from one prime to two.
5. No cluster request of this lane is pending (LUPROBE21C, CERT21C ready, not registered; CERT21D running or waiting).
