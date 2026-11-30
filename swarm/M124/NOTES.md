STATUS 02:31 | now: chunked-LU SIGKILL test (tests/luck_kill.txt, running) | since last: T1-T6 rerun all PASS on final lane code; LU timing model D17 (14883 x 11568): chunked 1.07-1.17 x M120's LU (tests/time_lu.txt); luck_test seed 4 60/60; result.md answers 'is CERT21E safe to switch to' | next: finish kill test, final result.md, sync

# M124 notes

Brief: `BRIEF.md`. Started 30 Nov 01:39 (brief: 01:45), ends 04:45. Lane code copied from `swarm/M122/lane/`
(a85d135 = HEAD) to `swarm/M124/lane/`; all changes are marked "M124" in the files.

## Changes (lane/)

- Item 1 (`lucert_auto.py`): each run of a parity writes `=== start .. question <key> (<arguments in clear>)` into
  its probe log; key = sha256 of (which, D, sha256 of the --raw file's content, mult, zero, extra, newvars, prime,
  parity). RESULT lines are reused only from runs with the same key. Before anything runs, every parity's log is
  checked: a run with another key -> exit 3 "holds a run of another question .. use a fresh OUT_DIR", nothing
  written. Runs without key (M120's or M122's logs): their luprobe header line must name this question (which,
  zero, extra, system file NAME, degree, multiplier, prime), and RESULT lines without key are reused only with
  --reuse-probe (as M120). So CERT21D's directory (M120's LUPROBE21B logs) is read with --reuse-probe as before.
- Item 2 (`dixon_abcd.c`, `luprobe.py`): every refusal of the probe checkpoint (another input, inconsistent commit,
  bad/short record, entry >= p, zero pivot, hash/bytes mismatch, duplicate pivot) exits with status 4 (was 2);
  luprobe says for 4 "cannot be used .. the same command fails again: remove CKDIR", for a signal or ABCD_STOP_AFTER
  "the same command continues", for anything else "failed (status ..) .. once the cause is removed ..".
- Item 3 (`lucert_auto.py`): when a finished parity is reused, a leftover WORK/ck_p<parity>/ is removed (with a
  line). Test hook `LUPROBE_KILL_AFTER_RESULT=1` in luprobe.py (SIGKILL itself between the RESULT lines and rmtree).
- Item 4 (`dixon_abcd.c` lu_load/lu_save): format "M124LU01": header has a hash of P and every packed row
  (per-row hashes in parallel, combined); on reading: P a permutation of 0..nrest-1, every entry < p, diagonal
  non-zero, hash equal; otherwise the file is removed and the LU computed. A FAIL "solve mod p is wrong" with an LU
  read from the file removes the file. M122-format files are ignored (recomputed).
- Item 5 (`dixon_abcd.c` lu_chunked, `eliminate32(.., orig)`, `reduce_by_E(.., Lm)`; `maccert.py --lu-chunk`;
  `lucert_auto.py --lu-chunk`): resumable row-incremental LU of the certificate's dense block, NOT the default.
  E rows (pc, U from pc on) + L rows (multipliers on earlier E rows) + q (source row): S[q_e] = E_e + sum_{e'<e}
  L_e[e'] E_e'. Chunk of h rows: reduce_by_E keeps its multipliers (Lm, by creation index), eliminate32 in LU mode
  keeps its multipliers in place at the pivot columns (as `eliminate` with probe=0) and permutes orig[] with the
  rows. Append-only LU.bin + LU.commit (probe's scheme), resume checks (fingerprint, hash, ranges, distinct pivots
  and rows), exit 4 on a bad checkpoint. Stops when nE = r2 (FAIL rank if all rows used). Lifting: w E = b forward
  in pivot-column order, then y2 L = w backward. Another R than M120's right-looking LU (another certificate,
  exact-checked); deterministic given h (reduced rows unique; pivot choice deterministic; threads/ABCD_BLOCK
  irrelevant), so a resume gives the uninterrupted certificate. Memory r2^2 x 4 + 2 chunks, not nrest x r2 x 8.

## Tests (all internally checked; files in tests/)

- `tests/lu_test.py 60 7` (adapted from M122's referee test) -> `tests/lu_test_s7.txt`: 60/60; every damage
  (entry in range, entry >= p, P swap, P duplicate, P out of range, header, short, other input, M122 format)
  refused, LU recomputed, output identical to M120, good file rewritten; forged hash-consistent wrong entry:
  FAIL + file removed 46, unused entry (identical) 14; rerun after FAIL identical.
- `tests/luck_test.py 40 2` -> `tests/luck_test_s2.txt`: 40/40 (516 chunks, 45 resumes); independent check in
  Python of each solution (A[R,:] regular by flint, y A[R,:] = e_t mod p^S); stops/junk/resume with other block,
  threads, chunk env identical; damaged byte -> 4; other input -> 4. 12/40 small cases chose M120's R.

- `tests/results_fix.txt` (run_tests_fix.sh): Q1-Q4 (items 1-3) and T12-T16 (item 5 on the real D15 line system,
  chunks of 150): all PASS. T16 first version (one chunk: h=8192 > nrest=2399) gave M120's certificate 5eadf387 --
  with one chunk the chunked LU IS M120's elimination; now T16 uses h=150 and is refused loudly.
- `tests/results_lu.txt` (T7-T11 on M124 code): all PASS, every certificate 5eadf387.
- `tests/fuzz_small.txt`, `fuzz_big.txt`, `kill_test.txt` (referee's probe tests on M124's binary): 0 fails.
- `tests/luck_test_s3.txt`: 60/60 incl. check h (one chunk: byte-identical to M120's program).
- `tests/cert21_route.txt`: LUPROBE21B's own luprobe lines (from its job output) as a log in an empty directory:
  M124 lucert_auto refuses them without --reuse-probe, reuses them with it: target k^2*g^17*r2, parity 1.

## Cluster

- CERT21E registered 02:08 (REQ commit 7406e12, lane code = fff1806), conditional (cluster/README.md). The
  orchestrator (02:1x): CERT21D runs since about 02:10, so CERT21E is not submitted; switch only if CERT21D is
  preempted before abcd.out.lu exists.

## Dead ends / notes

- The Bash tool moves waits over ~2 min to the background; poll instead.

- `tests/time_lu.txt` (time_lu.py): model D17 parity 1 certificate system, dense 14883 x 11568: M120 LU 70/60 s
  (1.41 GB), chunked h=8192 82/67 s (1.15 GB), h=2048 76/69 s (0.76 GB); all rows needed (rank reached in the last
  chunk). Each run did one lifting step, checked by the program (status 0).
- `tests/luck_test_s4.txt`: 60/60. `tests/luck_kill.txt`: 10 rounds (first attempt interrupted by me to keep the
  timing clean: scratch/luck_kill_s2_interrupted.txt, rounds 0-2 PASS).
