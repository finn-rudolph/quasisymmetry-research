STATUS 00:15 | now: performance and storage estimates; two-parity kill test | since last: chunked resumable probe written (swarm/M122/lane/dixon_abcd.c probe_chunked, luprobe.py, lucert_auto.py); outputs identical to M120's probe on 3 cases incl. K_D = 121; kill/resume tests identical, certificate sha256 identical | next: cluster requests LUCERT20C, LUPROBE21C

# M122 notes

## Design (00:20)
- Probe outputs (rank, pivot columns = column rank profile, RREF of rowspace ∩ target span) are UNIQUE: any
  elimination order gives them; so the resume algorithm need not replay the right-looking elimination.
- Right-looking state at time t = remaining block R(t): ~100 % of the block early (degree 19 trajectory: 67 % at 5 %
  of the time, 30 % at 38 %). Not storable early (598 GB at degree 21).
- Row-incremental ("chunked") elimination: rows of the dense block in chunks of h; state = echelon rows E found so far
  (each stored from its pivot column on: staircase); a chunk is recomputed from the sparse input (SCHUR, seconds),
  reduced by E (blocks of 64 E rows, sorted by pivot column), eliminated with column skipping (eliminate32); its new
  pivot rows are APPENDED to E (file E.bin) and a commit record written (E.commit, tmp + rename after fsync).
  Storage = memory of E = sum (r2 - pc) x 4 bytes, estimated ~30 % of the 64-bit... (to measure).
  Measured: E = 38 % (D14 univ raw29) and 27 % (model all t = 0, D17) of the 32-bit block.

## Results so far (internally checked, workstation, 4 threads)
- D14 univ raw29.json, both parities, chunk 700 (6 chunks): cols, forms identical to M120's luprobe (64-bit).
- Model all t_{k,1} = 0, D17 univ, both parities (K_D = 57 + 64 = 121 forms, the target-row path): cols and forms
  identical to M120's luprobe with ABCD_S32=1; 40 s vs 36 s per parity (chunk 8192: 2 chunks).
- Kill tests on that case, parity 1, chunk 2048 (8 chunks): stop after chunk 3 (ABCD_STOP_AFTER), resume, SIGKILL
  during chunk 6, 1.2 MB of junk appended to E.bin (a partial append), resume to the end: cols and forms identical
  to the uninterrupted reference; the checkpoint directory is removed after the RESULT lines.
- End to end (M122 lucert_auto.py, line 0:1, raw29, t2 = t3 = 0, D15): run stopped after chunk 4 of 8, rerun of the
  same command: same cols, forms, and the certificate is bit-identical to M120's uninterrupted lucert_auto.py
  (sha256 5eadf387..61287b75, CERTIFICATE OK from certcheck.py).
