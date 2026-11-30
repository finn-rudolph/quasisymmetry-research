Last updated 2026-11-30 by the referee of M124 (Claude Opus 5.5)

# M124 review: M122's defects fixed; the opt-in resumable LU of the certificate step

M124 is a tooling lane: no mathematical result. The two questions put to this review (orchestrator):
**(Q1) is the switch CERT21D -> CERT21E safe** (CERT21D, job 31040320, M122's code, running the degree-21
certificate of part (b); CERT21E, M124's code with `--lu-chunk`, replaces it only if CERT21D is preempted before
its LU file `work_cert_D21_k_2_g_17_r2/abcd.out.lu` exists), and **(Q2) can the fixed reuse logic still silently
give one question's answer to another?**

**Answer to Q1: yes, the switch is safe**, in every order of events I could construct, including the races around
the cancel. A `CERTIFICATE OK` from CERT21E can only come from a certificate that passed maccert's exact check on all
columns and then M120's independent `certcheck.py` (`lane/lucert_auto.py` exits with certcheck's status), so the new
LU code is not in the trust base; every lifting step is also checked mod p by the C program on the sparse rows. I
read every changed line of `lane/dixon_abcd.c` (`lu_chunked`, the LU mode of `eliminate32`, `reduce_by_E`'s
multipliers, the two lifting sweeps, `lu_load`/`lu_save`) and the Python diffs, and tested with my own generator and
my own reference of the row choice (Verdicts R6, R8). What a switch costs if done at the wrong moment is time, never
correctness: CERT21D's lifting checkpoint present -> CERT21E refuses, but only after computing its whole LU (hours at
degree 21; Errors 3).

**Answer to Q2: not for logs written by M124's code; yes, in narrow cases, for logs written by M120's or M122's
code and only with `--reuse-probe`.** M124's own logs carry a key over every argument that defines the question
(which, D, the content of `--raw`, mult, zero, extra, newvars, prime, parity), every parity log is checked before
anything runs, and only the matching run's RESULT lines are read: I found no way around it. For a log without key,
the check compares only the header line's which/zero/extra/system NAME/degree/multiplier/prime, and I demonstrated two
holes beyond the system-name one the lane states: `--newvars` is not compared (another question's answer printed with
status 0), and a key-less run without a header line is not checked at all (Errors 1, 2). Neither touches CERT21E:
LUPROBE21B's log has the header, names no newvars, and `raw_m7.json` is unchanged since LUPROBE21B's commit 4b27873.

## Verdicts

**R1. Item 1: RESULT lines reused only for the same question** (`lane/lucert_auto.py`, `question`, `runs_of`,
`finished_run`, lines 87-149). **ACCEPTED for logs written by M124's code; accepted with two corrections for logs
of M120's or M122's code** (Errors 1, 2).
- Read: the key is sha256 over (which, D, sha256 of the `--raw` file's bytes, mult, zero, extra, newvars, prime,
  parity) (line 90-92); every run appends `=== start .. question <key> (..)` before the probe starts (172-173); the
  pre-check loop (153-154) reads every parity log of `--parity-order` before anything runs; a keyed run of another
  key exits 3 (133-136); only the segment of the matching run is parsed (`text = reuse`, 183), not the whole log
  (M122 parsed the whole log). Logs are per (D, parity), so a question that probes a parity another question did not
  probe writes only its own files, and the other question is refused on its next run. A collision of the 96-bit key
  prefix is not a practical concern. What the key does not cover: the code (the generators in
  `swarm/M120/lane/maccert.py` at the worktree's commit), which matters only across code changes of the generator; jobs
  run from pinned worktrees.
- The lane's tests Q1-Q2 (`tests/results_fix.txt`) rerun on a copy: all PASS (below).
- Legacy logs (no key): Errors 1 and 2. With `--reuse-probe` the check is what result.md says except that newvars
  and the variable/generator counts are not compared, and a segment without a header line passes unchecked.
- CERT21E's route reproduced (`review/route_test.sh` -> `review/route_test.txt`): LUPROBE21B's luprobe output from
  `rounds/R13/cluster_out/M120_LUPROBE21B/LUPROBE21B_31014721.txt` (from the first `cc1` line through the
  `K_D: total dimension 82` line) as `luprobe_D21_p1.log` in an empty directory; M124's `lucert_auto.py univ 21 ..
  --raw swarm/M120/lane/raw_m7.json --probe-only`: status 3 (key-less RESULT lines) without `--reuse-probe`; with it
  status 0, `target chosen: k^2*g^17*r2 (degree 21, parity 1)`, dimension 82, 63 monomials, CERT21D's target. The work
  directory name follows: `work_cert_D21_k_2_g_17_r2`. `git diff 4b27873 HEAD -- swarm/M120/lane/raw_m7.json` is
  empty (sha256 0242d497..), and M124's maccert generators (`line_generators`, `monomials`, `rows_of`) are
  identical to M120's at 4b27873 (only `solve_abcd` and the default RAW differ), so CERT21E builds the system that
  LUPROBE21B probed.

**R2. Item 2: the probe's messages** (`lane/luprobe.py` lines 172-183; status 4 in `probe_chunked`). **ACCEPTED.**
Every refusal of a probe checkpoint returns 4 (10 sites in `probe_chunked`, read; 12 more in `lu_chunked`); a
computation or I/O failure (`two echelon rows with one pivot column`, no memory, a failed write or fsync) stays 2;
the messages follow the status. Lane test Q3 rerun: PASS.

**R3. Item 3: a finished parity's checkpoint left behind is removed on reuse** (`lucert_auto.py` 166-168).
**ACCEPTED.** It removes only `work_probe_D<D>/ck_p<parity>` of a parity whose matching run has RESULT lines. Lane
test Q4 (SIGKILL hook between the RESULT lines and the removal) rerun: PASS. It acts only when M124's
`lucert_auto.py` runs again in that directory (a job that is not restarted keeps the leftover).

**R4. Item 4: the LU file is checked** (`dixon_abcd.c` `lu_hash`, `lu_load`, `lu_save`, and the FAIL path of the
lifting). **ACCEPTED.** Read: header with a 64-bit hash of P and of every packed row; on reading, P a permutation of
0..nrest-1 (the out-of-range read of M122 is gone), the diagonal non-zero and every entry < p, the hash equal;
otherwise the file is removed and the LU computed; `invd` is computed only after all checks. A `FAIL the solve mod p
is wrong` with a loaded LU removes the file. M122-format files have another magic and are ignored. The lane's
`tests/lu_test_s7.txt` and its T7-T11 (rerun below) cover it. This path is not CERT21E's (with `--lu-chunk` no LU
file is read or written: `use_lufile` is false and `lu_load` is skipped, line 985-986).

**R5. Without `--lu-chunk` the outputs and certificates are M122's** (T1-T11). **ACCEPTED.** By construction: the
probe and the right-looking LU call the changed functions with `orig = NULL`, `Lm = NULL` (the new branches are
skipped; `cb[nb] = k` is a write to a new array), `probe_chunked` changed only exit statuses and the commit file's
name argument; `lu_save` adds a header word. My rerun of the lane's T7-T11 (`review/rerun_results_lu.txt`) and of
Q1-Q4, T12-T16 (`review/rerun_results_fix.txt`) on copies writing to `scratch/review_*`: all PASS, every
default-mode certificate sha256 5eadf387.. (M120's); and of T1-T6 (`review/rerun_results.txt`: cols and forms
identical to M120's 64-bit and 32-bit probes, kills and resumes, certificates 5eadf387..): all PASS. My T2 timing on
a shared workstation: M120's 32-bit probe 88 and 82 s, the chunked probe 101 and 107 s (1.15-1.30).

**R6. Item 5: the resumable row-incremental LU** (`lu_chunked`, `eliminate32(.., orig)`, `reduce_by_E(.., Lm)`,
the lifting branch at line 1165; `maccert.py --lu-chunk`, `lucert_auto.py --lu-chunk`). Statement: for a
certificate input whose dense block has full column rank r2 mod p, the program finds r2 rows R2 = (q_e) and
U (= E), L with S[R2] = L E, L unit lower triangular, E with distinct pivot columns; the lifting solves y A[R, :] = d
mod p at each step; the choice of rows depends only on the chunk size h (not on threads, ABCD_BLOCK, or kills and
restarts: the checkpoint fixes h from its first committed chunk on); with one chunk it is M120's right-looking choice.
**ACCEPTED.**
- Read line by line. `reduce_by_E` with `Lm`: the multipliers it already computes are stored under E's creation index
  (`Eord[b0 + t_]`), and C_before = C_after + sum_e Lm[e] E_e holds exactly (every E row is visited once, columns
  before a block's first pivot are untouched and E rows vanish there). `eliminate32` in LU mode: the pivot choice is
  the first row in the current (swapped) order with a non-zero entry at column k, computed from exact values, so it
  does not depend on B; `orig[]` is swapped with the row pointers and with the block multipliers; a pivot row's
  multipliers on the earlier pivots of its block are written into its own (dead) pivot columns after its update
  (which only touches columns >= k), and the multipliers of the rows below are written into the block's pivot columns
  after the block's tile update (which only touches columns >= the block's end): no later step reads or writes those
  positions, and skipped (non-pivot) columns are never read as L. Hence S_chunk[orig[a]] = U_a + sum_{b<a} L[a][b]
  U_b + sum_{e<ne0} Lm[orig[a]][e] E_e, which is what lines 775-776 store. The forward sweep w E = b in increasing
  pivot column and the backward sweep y2 L = w (1165-1193) solve y2 S[R2] = b. `R[r1 + k] = rest[Rq[k]]` (1131).
  The checkpoint: per row (pc, q, U from pc, L), appended, fflush + fsync, then `LU.commit` by tmp + fsync + rename;
  on resume, magic, the input fingerprint (every int64 read, the right-hand side included) and all sizes must match,
  every record is re-read with ranges (pc < r2, q < nrest, q not used twice, entries < p, pivot non-zero), the byte
  count and the hash; a partial append is cut off by `ftruncate`; E's pivot order is rebuilt; h comes from the
  record. Memory: `Edat` r2(r2+1)/2 and `Ldat` r2(r2-1)/2 uint32, allocated once (no realloc: `need` never exceeds the
  capacity), plus two chunk buffers h x r2 x 4 bytes.
- Independent test (`review/lu_indep.py`, my generator, not the lane's): planned rank structure (integer combinations
  of other rows including triangular pivot rows, rows zero mod p but not over Z, single-entry rows, multiples of p
  before a triangular pivot; the independent rows first, last or shuffled, so that the LU often ends before the last
  chunk), primes 3, 5, 101, 65521, 1000003, 2^31-1, h from 1 to nrest + 5, random ABCD_BLOCK and threads; edge cases
  r2 = 0, r2 = 1, r1 = 0, nrest = 0. Each case: the program's R must equal **exactly** the R of my own numpy
  reference of the greedy chunked choice (Schur rows by increasing row index; per chunk, reduction by the echelon rows
  so far, then elimination with column skipping, pivot = first non-zero in the swapped order); y A[R, :] = e_t mod
  p^S in Python integers and A[R, :] regular mod p (flint); a stop after a random chunk, junk appended, resume with
  other ABCD_BLOCK/threads/ABCD_CHUNK: byte-identical; the lifting resumed from a residual (`resume DFILE`, maccert's
  checkpoint path) with the complete LU checkpoint: continuation digits identical; a flipped bit or a cut inside
  the committed part of LU.bin, or another input's checkpoint: status 4; h >= nrest: byte-identical to M120's
  program. Seeds 4, 5 (300 cases; `review/lu_indep_s4.log`, `_s5.log`) and, after bounding the generator's
  entries below 2^74 (the first generator could chain combinations past the program's 2^78 input contract; its exact
  checks passed anyway), seeds 6, 7 (300 cases; `_s6.log`, `_s7.log`): **0 failures**. In these 600 cases the LU
  ended before the last chunk in 184 cases, r2 = 0 in 132, h >= nrest (compared with M120's program,
  identical) in 268; 15193 chunks in all.
- Kill test (`review/lu_kill.py`, my generator, r2 = 2268-3015, so several 2048-column tiles; 7-47 chunks run;
  SIGKILL after a random delay, also inside appends, commits and the lifting; restarts with other ABCD_BLOCK and
  thread counts, and in half of the systems another ABCD_CHUNK): seed 12, 10 systems, 70 SIGKILLs
  (`review/lu_kill_s12.log`), and seed 11, 8 systems, 18 SIGKILLs (`review/lu_kill_s11_first.log`): every final
  output byte-identical to the uninterrupted run with the checkpoint's chunk size, every solution checked in Python
  integers. **0 failures.** One case first read as a failure (seed 11, system 5): the first start was killed before
  its first commit, so the next start's random ABCD_CHUNK (435 instead of 495) fixed the chunk size; its output is
  byte-identical to an uninterrupted run with h = 435 (checked by hand). Scope of "a resumed run gives the
  uninterrupted run's certificate", then: with the chunk size of the first start that commits a chunk. A job sets no
  ABCD_CHUNK (h = 8192 at every start), so this does not arise there; it would only give another, exact-checked
  certificate.
- The lane's own tests (`tests/luck_test_s2-s4.txt`, `luck_kill.txt` 56 kills, `mutants.txt`) and T12-T16 (rerun:
  PASS) agree.

**R7. Cost on the workstation** (`tests/time_lu.txt`: the chunked LU 1.07-1.17 times M120's LU on a 14883 x 11568
block). **CLAIM** (not rerun by me; consistent with M122's 1.1-1.35 for the same scheme in the probe, which M122's
referee reproduced). At degree 21 the time is not known; the memory count (4 r2^2 bytes plus two chunks, 90-210 GB +
15 GB, instead of 8 x 314921 x r2 bytes) is right by the allocation (R6).

**R8. CERT21E: the switch and its When-rule** (`cluster/README.md`, CERT21E). **ACCEPTED** as a command and a
rule, with the corrections of Errors 3, 4. Checked: the command is CERT21D's (same directory, `--reuse-probe`,
`--raw swarm/M120/lane/raw_m7.json`, `--threads 32`, `tee -a` to the same log) plus `--lu-chunk`; no ABCD_* setting,
so h = 8192 at every start; the lane code is identical at fff1806, 7406e12 and HEAD (`git diff --stat`), so any of
them is CERT21E's code, but all restarts must use one worktree (h and the input fingerprint must not change). My
switch tests (`review/switch_test.sh` -> `review/switch_test.txt`, line 0:1, degree 15, chunks of 150; 0 FAIL):
- U: uninterrupted `--lu-chunk` run: `CERTIFICATE OK`, sha256 f372949c.. (the lane's T12).
- S1: M122's certificate step killed after writing `abcd.in`, before its LU file, plus a planted 3 MB
  `abcd.out.lu.tmp` (a kill inside M122's `lu_save`): M124 `--reuse-probe --lu-chunk` gives U's certificate; the
  `.tmp` is never read and is left in place (delete it by hand: up to 210 GB at degree 21).
- S2 (the race the When-rule guards against): M122's LU file complete, no lifting checkpoint: M124 does not read
  it (no `LU read from` line), gives U's certificate, and removes `abcd.out.lu` at the end.
- S3 (the reverse mistake): CERT21E's lifting checkpoint, then CERT21D's command (M122's code) in that directory:
  status 1, `the checkpoint belongs to another row selection`, no certificate; CERT21E's checkpoint and chunked LU
  are kept. S4: CERT21E's command again (another ABCD_CHUNK in the environment): the complete LU is read, no chunk
  recomputed, the lifting checkpoint read, certcheck OK.
- The lane's T15 (M122 killed during its certificate step, then M124) and T16 (M122's lifting checkpoint, then
  M124: refused) rerun: PASS.
Not checkable here: the chunked LU's time at degree 21 (R7), hence the cost of one preemption (Errors 4).

## Errors and overstatements

1. **Key-less logs: `--newvars` is not compared** (`lane/lucert_auto.py` lines 98-105; result.md lines 45-47 "only
   if their luprobe header line names the question"). The header line luprobe prints has no newvars, and
   `legacy_header_ok` skips its "N variables, G generators" part. Demonstrated (`review/reuse_holes.sh` ->
   `review/reuse_holes.txt`, E1): M120's `lucert_auto.py 0:1 16 .. --zero t2j1,t3j1 --newvars z --probe-only`
   (dimension 9, target `k^3*s^10*z^1*r2`), then M124's `lucert_auto.py 0:1 16 .. --zero t2j1,t3j1 --probe-only
   --reuse-probe` in that directory: status 0, `K_D: dimension 9 .. target chosen: k^3*s^10*z^1*r2`; the true answer
   (M124, own directory) is dimension 5, `k^3*s^11*r2`. A certificate step would fail loudly here (z is not a
   variable of the question), but a `--probe-only` result is wrong. Fix: compare the whole header line, computing the
   variable and generator counts with `maccert.line_generators` (cheap), or refuse key-less logs when `--newvars` is
   given.
2. **Key-less logs: a run without a header line is not checked** (`lucert_auto.py` line 138: the header test runs
   only `if ", zero (" in seg`). Demonstrated (`review/reuse_holes.txt`, E2) with a hand-cut log (the header and
   `=== start` lines removed from line 0:1's degree-16 log): M124 `lucert_auto.py 1:1 16 .. --probe-only
   --reuse-probe` prints line 0:1's answer (dimension 5, `k^3*s^11*r2`), status 0; line 1:1's own answer is
   dimension 6, `k^1*s^13*r2`. Real logs of M120's and M122's code always print the header before their RESULT
   lines, so this needs a damaged or edited log; fail-closed is one line: require `legacy_header_ok(seg)` whenever a
   key-less segment has RESULT lines.
3. **"refused loudly (T16)" understates the cost** (result.md lines 9-10; cluster/README.md line 31-33). CERT21E
   started after CERT21D's lifting checkpoint refuses only at its first lifting batch, i.e. after computing its whole
   chunked LU (T16's log: 16 LUCHUNK lines, READY, then the RuntimeError): 3-7 h or more at degree 21, then a stop.
   Correct but costly; the When-rule must be followed. Cheap hardening: write the LU mode (and h) into maccert's
   lifting checkpoint and refuse a mismatch before starting the C program.
4. **The cost of a preemption during CERT21E's LU is optimistic** (cluster/README.md line 15: "about 5-15 min late in
   the LU"). The work of a chunk grows with the staircase of E (each of its rows is reduced by all of E); with 39
   chunks of 8192 rows at degree 21 the last chunks cost about twice the average chunk, so with M120's 3-7 h LU
   (times up to 1.35) a late chunk is about 10-30 min (heuristic; R7's two-chunk run is not informative). Still far
   below the 3-7 h a preemption costs CERT21D. CLAIM either way.
5. **A damaged commit record is not always refused** (result.md line 28 "a damaged checkpoint .. stops with status
   4, never used"). `LU.commit`'s own fields (chunks done, chunk size h) are not covered by a hash; changed by hand,
   the resume skips or repeats rows and gives another row selection: status 0 with another (correct, exact-checked)
   certificate, or `FAIL rank`. Seen in `review/lu_indep_s4-s7.log` (`done_damage_differs` 69 and
   `h_damage_differs` 48 of 600 cases; every such output was checked correct). For the LU this is harmless (the
   certificate is checked); the same record scheme in M122's probe (`E.commit`, unchanged by M124) would silently
   skip rows and change a probe answer. Only storage corruption of a 112-byte file written by rename can do this;
   hardening: a hash of rec[0..12] in the unused rec[13], checked on resume (probe and LU).

## Relation to the graph

No mathematical fact is new, changed or contradicted. M120's part-(b) probe results and M122's tool are not yet in
the graph (M120 and M122 REVIEWs propose them). If the merge records M122's tool entry (M122 REVIEW, "Relation to
the graph"), this is the proposed replacement:

> **M122's resumable probe and M124's fixes and resumable LU** (`swarm/M124/lane/dixon_abcd.c`: `probe_chunked`,
> `lu_chunked`, `lu_save`/`lu_load`; `swarm/M124/lane/luprobe.py`, `lucert_auto.py`, `maccert.py`). The chunked
> probe gives the same rank, pivot columns and K_D as M120's probe across kills and restarts; without `--lu-chunk`
> the certificates are M120's; with `--lu-chunk` the certificate step's LU is resumable (another choice of rows, the
> same at every restart). [exact | ACCEPTED as a tool] (M122 REVIEW R1, R2, R4; M124 REVIEW R1-R6, R8). Evidence:
> reading; `swarm/M122/review/` and `swarm/M124/review/` tests against python-flint [e6534b44] and an independent
> reference of the row choice; the lanes' suites rerun. Notes: probe outputs are mod p (CLAIM per result, one
> prime); every certificate is checked exactly (maccert, then M120's `certcheck.py`), so neither the LU file nor the
> chunked LU is in the trust base. `lucert_auto.py` keeps one question per output directory for its own logs; logs
> of M120's or M122's code are reused only with `--reuse-probe` and checked by their header line only (system file
> by name; `--newvars` not compared: M124 REVIEW, Errors 1, 2).

## Open questions

- The chunked LU's time at cluster size (degree 21: 314921 x about 228714, 39 chunks of 8192 rows), and its per-chunk
  profile; the first CERT21E-type run answers both (`LUCHUNK` lines).
- Does sparsity help the chunked LU as much as the right-looking one? Both skip rows whose block multipliers are all
  zero; the chunked LU reduces each row by all of E at once, so fill-in may differ. Same question for M122's probe at
  size (M122 REVIEW, Open questions).

## What it answers

The brief asked for items 1-4 fixed with tests that would have caught them, byte-identical outputs, and item 5 if it
fitted, with a safe switch rule for CERT21D. All are delivered; item 1's fix is complete for M124's own logs and
needs Errors 1-2 for key-less ones; item 5 is sound and well tested, opt-in, and outside the trust base. The premise
was right: the LU is the one phase of the degree-21 chain that a preemption still sets back to zero (3-7 h on
`mit_preemptable`, where LUCERT20B needed three starts). The square-system variant (M122 REVIEW, Tools) was not done
and is not needed for CERT21E.

## Tools and techniques

- **Row-incremental LU with an append-only checkpoint**: M122's chunked echelon elimination keeping its multipliers
  (L by creation order, U from the pivot on, the source row of each pivot) gives a resumable LU of a tall matrix with
  memory r2^2 x 4 bytes plus two chunks instead of the whole block, and stops as soon as r2 pivots are found. The
  choice of rows is a deterministic function of the chunk size, which the checkpoint pins. Usable for any long Dixon
  lifting of the swarm (M120's part (i) certificates, a degree-22 chain). The memory gain may matter more than the
  resumability: at degree 21 (if r2 is near the probe's dense rank 228714) about 225 GB instead of about 576 GB for
  M120's LU; at degree 22 it may decide whether a certificate fits on one node at all (heuristic).
- **One question per output directory, enforced by a key in the log** over the content of the inputs: a pattern every
  resumable script of the swarm should follow (keyed by input content, checked before anything runs, only the
  matching run's lines parsed).
- **Testing a deterministic choice against an independent reference** (`review/lu_indep.py`): the exact rows R, not
  only "R regular", which catches bookkeeping errors that still give a valid solve.

## Important

- **CERT21E is safe to switch to** at a preemption of CERT21D before `abcd.out.lu` exists (Q1). Steps: cancel CERT21D
  and wait until `sacct` shows it ended (two jobs in one directory overwrite each other's `abcd.in`/`abcd.out`);
  then check `work_cert_D21_k_2_g_17_r2/` for `abcd.out.lu` and `abcd.ckpt` (if either exists, keep CERT21D:
  resubmit it); delete `abcd.out.lu.tmp` if present; submit CERT21E from one pinned worktree (7406e12 or HEAD: the lane
  code is the same) and keep that worktree for all restarts. Never run CERT21D's command again in that directory once
  CERT21E has started (S3: refused after recomputing an LU). Even if the order goes wrong, no wrong certificate can
  result (only lost hours).
- A CERT21D that has already restarted by itself after a preemption and is redoing its LU (no `abcd.out.lu`) can also
  be switched: the README's "running its LU now: let it run" was written for the first run; switching then loses at
  most the restarted LU's progress and protects the rest. The orchestrator's call.
- No accepted fact is affected.
- For M124's scripts as the default for long probes: fix Errors 1-2 first, or never use `--reuse-probe` on a
  directory written by M120's or M122's code except for a question whose header line includes everything (as
  LUPROBE21B's does for CERT21E).

## Next steps

1. Errors 1-3 (half an hour, in a small lane or the next one that uses the scripts): full header-line comparison for
   key-less logs, the header required for their RESULT lines, the LU mode in maccert's lifting checkpoint. Errors 5
   (a hash of the commit record) for probe and LU together.
2. If CERT21E runs: record its `LUCHUNK` times (the open question above). Whichever of CERT21D/CERT21E delivers the
   certificate, a second-checker run as REFCHK2 did for ILINE6's.
3. The square-system variant (M122 REVIEW, Tools; M124 result Next steps 3) only if a degree-22 chain is needed.
4. No cluster request of this lane is pending other than the conditional CERT21E.

Reruns on cores 8-11 (30 Nov 02:53-03:32; code identical to fff1806), each from the repository root:
`bash swarm/M124/review/rerun_tests.sh` (T1-T6, PASS, about 12 min), `bash swarm/M124/review/rerun_tests_lu.sh`
(T7-T11, PASS), `bash swarm/M124/review/rerun_tests_fix.sh` (Q1-Q4, T12-T16, PASS), `bash
swarm/M124/review/switch_test.sh` (U, S1-S4, PASS), `bash swarm/M124/review/route_test.sh`, `bash
swarm/M124/review/reuse_holes.sh` (under a minute each), `swarm/sw run M124 swarm/M124/review/lu_indep.py 150 <seed>
300` (5-10 min per seed), `swarm/sw run M124 swarm/M124/review/lu_kill.py <n> <seed> [frac maxkills]` (about a
minute per system); the binaries `review/bin/new` and `review/bin/ref` are built with `cc -O3 -march=native -fopenmp`
from `swarm/M124/lane/dixon_abcd.c` and `swarm/M120/lane/dixon_abcd.c`.
