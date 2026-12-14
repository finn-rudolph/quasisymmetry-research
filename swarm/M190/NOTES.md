STATUS 02:20 | now: done; result.md written | since last: doubling replay probe (con-ron killed at 4 GB), ring baseline on cert C (not finished in 900 s vs 0.55 s certificate), DiskTerminal simp cleanup (b4f4006); final check.sh PASS (711 decls) | next: none (lane complete). No GAP. Open formal gap: raw rows are generated data, not derived in Lean (cross-checked exactly against X152 transfer.py). lean4lean blocked (olean header mismatch)
# M190 notes (pilot G, companion 19)

Done (lean-pressure, committed):
- QS/Lib/DiskTerminal.lean: DiskRing (D, dx, dy derivations, x, y); euler_projection; riccati_curl; riccati_forced
  (disk.md (3)); variation_curl (general m = j+2: free coefficient and R h); solve_increment (ΔQ_m formula);
  increments_two..five (table of disk.md §3, all phases, cleared of m+1).
- QS/Lib/DiskReducedIncrement.lean: reducedM_second_pair: δQ3 + MC0 δC32 + MC1 D δC32 from the curl equals
  X152 REVIEW's δM (X151 row_lifts multipliers MC0, MC1).
- QS/Lib/Cert{Poly,Check,Sum,Unit,Deriv}.lean: port of lean/ checker (provenance in docstrings).
Measurements (standalone `lake env /usr/bin/time lean <file>`, warm Mathlib, 4 GB cap):
- DiskTerminal 4.1-6.3 s elapsed, user 9.0-9.4 s, peak 1.25 GB; import alone 0.9 s.
- scratch/M190_base (import + #print axioms) 1.14-1.27 s, 1.12 GB; reuse m=5 expansion 2.0 s; direct 3.1 s.
- wrong table entry (sign of 9d in ΔQ4) fails at ring; correct copy compiles (1.3 s each).
- check.sh 20.8 s, peak 3.27 GB.
01:00-01:28 (after ORCH 00:47: project Python present):
- gen/rowlift_cert.py -> QS/Lib/RowLift*.lean (18 files, 3.6 MB). Unreduced integer jets J(l,j), multipliers,
  guard multipliers by exact division. Lean: deriv_*/supp_* (checkDeriv, suppOk), sum_C/M/N (checkSum),
  row_C/M/N semantic (any CommRing + Derivation with the rates, constants, guards). Added
  CertDeriv.checkDeriv_sound_supp (hz only for variables occurring in P) so the chain top may move.
- standalone (measure/rowlift_natural.txt): RowN 23 s, 2.9 GB (kernel 22.1 s; bridge 0.3 s); RowM 6.5 s;
  RowC 1.8 s; CertN data 9.5 s; StepsQ2 4.1 s (deriv checks 0.09/0.24/1.05/2.26 s).
- order natural vs varied (low 64 bits 3998 vs 6964 distinct of 23513 codes): no effect (measure/rowlift_order.txt).
- replay (measure/replay.txt): nanoda 19.9 s, con-leche 40 s, con-ron 42 s (3.77 GB), leanchecker 26 s,
  paranoid 38 s on row_N; tampered sum_C export rejected by nanoda and con-leche. lean4lean: olean header mismatch.
- controls (measure/M190_rowlift_wrong.lean): bumped jet / guard coefficient -> decide false; actual compile.
02:14 INBOX (ORCH 01:59, M187 QH constants): not used by M190, no action.
02:05 doubling probe (measure/replay_double.txt): con-ron killed at 4 GB on cert_N ++ cert_N; nanoda, con-leche pass.
02:03 ring baseline on certificate C (swarm/M190/ring_probe.py): default heartbeats exceeded after 28 s; unlimited run not finished in 900 s (censored); sum_C 0.55 s.
Earlier block: certificate data (raw rows Q2..C43, reduced C/M/N) needs a generator (resolved above). swarm/M190/draft_DiskRecurrence.lean.txt
is an unbuilt draft port of cartesian.py (not compiled; string API fixes pending).
