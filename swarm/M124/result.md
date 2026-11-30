Last updated 2026-11-30 by M124 (Claude Opus 5.5)

# M124 result: M122's defects fixed; the certificate's LU made resumable

**First.** The LU of the certificate step can now survive preemption (item 5), as an opt-in mode (`--lu-chunk`) so
that the default certificates stay M122's byte for byte. For the degree-21 chain I registered **CERT21E**
(conditional; `cluster/README.md`): CERT21D's job with `--lu-chunk`, to be submitted only if CERT21D has not started
or is preempted before its LU file (`work_cert_D21_k_2_g_17_r2/abcd.out.lu`) exists; otherwise CERT21D should run as
it is. A switch after CERT21D's lifting has written a checkpoint is refused loudly (another choice of rows; test
T16), never silent. Its certificate differs from CERT21D's (other rows R) and is checked exactly as every
certificate, so the new LU code is not in the trust base of the proof.

**Is CERT21E safe to switch to at a preemption of CERT21D before `abcd.out.lu` exists?** Yes, in these senses
(internally checked; no referee yet):
1. It cannot give a wrong result. The LU only chooses the rows R and solves mod p; every lifting step is checked by
   the C program on the sparse rows (`FAIL the solve mod p is wrong` otherwise), and the certificate is checked
   exactly on all columns by maccert.py and again by M120's certcheck.py, as for CERT21D.
2. It reads CERT21D's directory as CERT21D does. LUPROBE21B's own luprobe lines (from its job output), put as a log
   into an empty directory, are refused without `--reuse-probe` and accepted with it, giving the target
   `k^2*g^17*r2`, parity 1 (`tests/cert21_route.txt`). The switch itself is test T15 on the line 0:1, degree 15:
   M120's `--probe-only`, M122's certificate step killed before its LU file, then M124's `lucert_auto.py
   --reuse-probe --lu-chunk` in that directory: `CERTIFICATE OK`, the same certificate as an uninterrupted
   `--lu-chunk` run.
3. A preemption of CERT21E during its LU costs at most one chunk plus the restart, and the resumed run gives the
   uninterrupted run's LU and certificate byte for byte: SIGKILL tests on synthetic systems (`tests/luck_kill.txt`:
   10 systems, 56 kills at random moments, also during appends and commits, 0 failures) and on the real D15 system (T13: killed after chunk 3,
   resumed); stops, damaged and foreign checkpoints (`tests/luck_test_s2.txt`, `_s3.txt`: 100 systems; a damaged
   checkpoint or one of another input stops with status 4, never used; `_s4.txt`: 60 more). A restart during the lifting reads the
   complete LU and the lifting checkpoint (T14).
4. It does not mix with CERT21D's state. CERT21E never reads M122's LU file and writes none; after a lifting
   checkpoint of CERT21D it stops loudly (`the checkpoint belongs to another row selection`, T16). Hence the
   When-rule: switch only while `abcd.out.lu` and `abcd.ckpt` are absent (a partial `abcd.out.lu.tmp` may be
   deleted).
Not known: its speed at degree 21 (workstation: 1.07-1.17 times M120's LU, R7). A defect that shows only at size
would be a loud stop (status not 0, "not a result"): a loss of time, not of correctness.

## 1. Results (all internally checked on the workstation, 2-4 threads, under 3 GB; no referee)

Code: `lane/` (copies of M122's four files; every change marked "M124"). Tests: `tests/`.

**R1. Item 1 fixed: RESULT lines are reused only for the same question** (`lane/lucert_auto.py`). Each run writes
`=== start .. question <key> (<arguments>)` into the parity's probe log; the key is a sha256 of WHICH, D, the
sha256 of the `--raw` file's CONTENT, `--mult`, `--zero`, `--extra`, `--newvars`, `--prime` and the parity. Before
anything runs, every parity's log is read: a run with another key stops the script (exit 3, "use a fresh OUT_DIR
for each question"; nothing written). Logs without key (M120's or M122's code) are reused only with `--reuse-probe`
(as M120 did) and only if their luprobe header line names the question (which, zero, extra, the system's file
NAME, degree, multiplier, prime). Tests (`tests/results_fix.txt`): Q1, the referee's demo (line 0:1, then 1:1 into
the same OUT_DIR): refused, all files unchanged; another `--zero` order: refused; line 1:1 in its own directory
gives M120's answer (dimension 7, `k^1*s^12*r2`, parity 0); line 0:1 again: reused. Q2, M120's logs: refused
without `--reuse-probe`, reused with it, refused for another line or another `--zero`. CERT21D's directory
(LUPROBE21B, M120's code) has the header line that this check needs (`rounds/R13/cluster_out/M120_LUPROBE21B/`).

**R2. Item 2 fixed: the probe's messages** (`lane/dixon_abcd.c`, `lane/luprobe.py`). Every refusal of the probe
checkpoint (another input, an inconsistent commit record, a bad or short record, an entry >= p, a zero pivot, a
hash or length mismatch, two rows with one pivot column) now exits with status 4 (was 2, shared with other
failures); luprobe.py says "cannot be used .. the same command fails again: remove CKDIR" for 4, "the same command
continues" only for a signal or a test stop, and "failed (status ..)" otherwise. Test Q3: stop, another input,
a damaged E.bin, then the good checkpoint again (resumed; cols identical to M120's).

**R3. Item 3 fixed: no E.bin left behind** (`lane/lucert_auto.py`). When a finished parity is reused, its leftover
`work_probe_D<D>/ck_p<parity>/` is removed (with a line). Test Q4: luprobe killed (SIGKILL, hook
`LUPROBE_KILL_AFTER_RESULT=1`) between its RESULT lines and the removal; the rerun reuses the parity and removes
the checkpoint.

**R4. Item 4 fixed: the LU file is checked** (`lane/dixon_abcd.c`, `lu_hash`, `lu_load`, `lu_save`). Format
"M124LU01": the header holds a hash of P and of every packed row (per-row hashes in parallel, then combined). On
reading: P a permutation of 0..nrest-1, every entry < p, every diagonal entry non-zero, the hash equal; a file that
fails is removed and the LU computed (and saved again). A `FAIL the solve mod p is wrong` with an LU read from the
file removes the file, so the next start computes the LU. M122-format files are ignored (recomputed). Test
`tests/lu_test.py 60 7` (the referee's test, adapted) -> `tests/lu_test_s7.txt`: 60/60 cases; each of nine damages
(an entry in range, an entry >= p, P swapped, P duplicated, P out of range, the header, a short file, another
input's file, M122's format) refused, LU recomputed, output byte-identical to M120's, good file rewritten; a forged
file with a wrong entry and a recomputed hash: `FAIL` + file removed (46) or identical output (14, entry unused),
and the rerun identical to M120's.

**R5. Outputs and certificates unchanged** (M122's suites on M124's code): `tests/results.txt` (T1-T6: cols and
forms identical to M120's 64-bit and 32-bit probes, kills, certificate sha256 5eadf387.. = M120's) and
`tests/results_lu.txt` (T7-T11: every certificate 5eadf387..; T11 is CERT21D's route, M120 `--probe-only` then
M124 `--reuse-probe`): all PASS. The referee's probe fuzz and kill tests on M124's binary
(`tests/fuzz_probe.py`, `kill_test.py`): `tests/fuzz_small.txt` (100 cases), `fuzz_big.txt` (6, r2 > 2048),
`kill_test.txt` (8 rounds with SIGKILLs): 0 failures.

**R6. Item 5: a resumable LU for the certificate step** (`lane/dixon_abcd.c`: `lu_chunked` and the comment above
it; `eliminate32(.., orig)`, `reduce_by_E(.., Lm)`; `lane/maccert.py --lu-chunk`, `lane/lucert_auto.py
--lu-chunk`). The probe's chunked elimination applied to the certificate's dense block S, keeping the multipliers:
rows of E in the order found, each with its pivot column, its entries from there on (U), the row q of S it comes
from, and its multipliers on the earlier rows of E (L), so that S[q_e] = E_e + sum_{e'<e} L_e[e'] E_e'. Per chunk:
reduce by E keeping the multipliers, eliminate with column skipping keeping the multipliers in place at the pivot
columns (as M120's `eliminate` does in LU mode) and the rows' origins; append the new rows to `LU.bin`, commit. It
stops when r2 rows are found (then R2 = (q_e) is a regular square system). The lifting solves w E = b (pivot
columns ascending) and y2 L = w (backward). Storage and memory 4 r2^2 bytes (U and L) plus two chunks, instead of
nrest x r2 x 8 bytes. Deterministic given the chunk size (the reduced rows are unique, the pivot choice is first
non-zero; threads and ABCD_BLOCK do not matter), and the checkpoint keeps the chunk size, so a resumed run gives
the certificate of an uninterrupted one. With one chunk it is M120's elimination (same R, same digits).
Tests:
- `tests/luck_test.py` (seeds 2, 3, 4: 160 random full-rank systems, `tests/luck_test_s2.txt`, `_s3.txt`, `_s4.txt`):
  every lifting step checked by the program on the sparse rows; independently in Python, A[R,:] regular mod p
  (flint) and y A[R,:] = e_t mod p^S on every column; stops, junk appended, resumes with other block sizes, threads
  and chunk settings: byte-identical; a flipped byte or another input's checkpoint: status 4; one chunk:
  byte-identical to M120's program (120/120, seeds 3 and 4). 0 failures.
- `tests/luck_kill.py 10 2` -> `tests/luck_kill.txt`: 10 systems with r2 = 2126-3240 (several column tiles), 9-39
  chunks, 56 SIGKILLs at random moments (also inside appends and commits), restarts with other ABCD_BLOCK, thread
  counts and ABCD_CHUNK settings: every final output byte-identical to the uninterrupted run, every reference
  solution checked in Python. 0 failures.
- The tests see errors of the bookkeeping (`tests/mutants.txt`): three mutants (an E multiplier stored under the
  pivot-order index; the last in-chunk multiplier dropped; the source rows not permuted with the rows) fail 2, 7
  and 8 of 8 cases of `luck_test.py`.
- On the real system (`tests/results_fix.txt`, line 0:1, degree 15, chunks of 150 rows, 16 chunks): T12 the
  certificate passes `certcheck.py` (sha256 f372949c.., another than M120's 5eadf387..); T13 SIGKILL after chunk 3
  of the LU, resumed with another ABCD_CHUNK in the environment (ignored): identical certificate; T14 SIGKILL after a
  lifting checkpoint: the complete LU is read (no chunk recomputed), the lifting checkpoint too: identical; T15
  CERT21D's switch: M120 `--probe-only`, M122's certificate step killed before its LU file, then M124
  `lucert_auto.py --reuse-probe --lu-chunk` in that directory: `CERTIFICATE OK`, identical to T12; T16 M122's
  lifting checkpoint, then M124 `--lu-chunk`: refused (`another row selection`), no certificate.

**R7. Cost of the resumable LU on the workstation** (`tests/time_lu.py` -> `tests/time_lu.txt`; the model
t_{2..6,1} = 0, degree 17, parity 1, target k^2*g^13*r2: dense block 14883 x 11568, rank 11568; 4 threads,
sequential runs, two rounds). M120's right-looking LU 70 s and 60 s (1.41 GB); chunked h = 8192 (2 chunks) 82 s
and 67 s (1.15 GB); h = 2048 (8 chunks) 76 s and 69 s (0.76 GB): 1.07-1.17 times M120's LU. Here the rank was
reached only in the last chunk (all rows were used); each run did one lifting step, checked by the program on the
sparse rows (status 0). At degree 21 the memory of the C program becomes
4 r2^2 bytes plus two chunks instead of 8 x 314921 x r2 bytes; the time at that size is not measured (CLAIM: the
same ratio, as for M122's chunked probe).

## 2. What this says about the problem (heuristic)

- Tooling only; no mathematical fact changes. The certificate is a choice of rows, not a row-space invariant, so a
  resumable LU must fix its own choice: the greedy choice by chunks is reproducible from its checkpoint and
  coincides with M120's choice when one chunk holds all rows.
- The one-question-per-directory rule is now enforced by the scripts rather than by convention; with it, M122's
  scripts can be the default for long probes as M122 proposed.

## 3. What failed, or was not done, with scope

- Not measured at cluster size: the time of the chunked LU at degree 21 (workstation: 1.07-1.17 times M120's LU on
  a 14883 x 11568 block, R7; M122's chunked probe 1.1-1.35 times M120's probe).
- The referee's variant (the chunked probe records the rows that give its pivots; the certificate step then works on
  a square system with no row search) was not done: it needs a probe run with M124's code, and LUPROBE21B (M120's
  code) recorded no rows.
- Item-1 check of old logs is by the system file's NAME only (M120's header line has no hash); with the key, M124's
  own logs are checked by content.

## 4. Pending cluster requests

CERT21E (registered 02:08, REQ commit 7406e12, conditional; `cluster/README.md`): submit only if CERT21D has not
started, or is preempted before `abcd.out.lu` exists; then cancel CERT21D. Otherwise keep CERT21D as it is. The
orchestrator's decision (02:1x): CERT21D runs since about 02:10, so CERT21E stays unsubmitted unless CERT21D is
preempted before `abcd.out.lu` exists. No job of this lane has run; no unfinished runs on the workstation.

## 5. Next steps

1. A referee for R1-R6 (the LU-mode bookkeeping in `eliminate32` and `lu_chunked`, the lifting sweeps).
2. If CERT21E runs: its `LUCHUNK` lines give the chunked LU's time at size; compare with CERT21D-type LU times.
3. The referee's square-system variant for future probes with M124's code (record the pivot rows' origins in
   `probe_chunked`: the `orig` array of `eliminate32` is already there; `luprobe.py` writes them as
   `rows_D<D>_p<parity>.txt`; `maccert.py --rows` keeps only those rows, which are a regular square system on the
   pivot columns because they are a basis of the row space and the pivot columns are its column rank profile). It
   saves the rows of the certificate's block that turn out dependent (3315 of 14883 on the D17 model, R7) and
   shrinks a degree-22 certificate's input; about 2 h with tests. Only worth it if a degree-22 chain is needed.
4. Not done on purpose: a damaged LU checkpoint (status 4) is not removed automatically; one of another input can
   only come from a changed code or input, and 90-210 GB of work should not be deleted without a look.
