STATUS 00:52 | now: terminal projection lemma for the actual forms (Euler homogeneity), then result.md | since last: DiskTerminal (general m, table m=2..5, Riccati (3)), reduced-row M second-pair increment = X152 REVIEW formula, checker port; all build, check.sh PASS | next: result.md. BLOCKED: no project Python (.venv missing in sandbox, swarm/sw run fails); a Lean-side generator was denied by the permission mode, so no certificate data for the kernel replay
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
Blocked: certificate data (raw rows Q2..C43, reduced C/M/N) needs a generator. swarm/M190/draft_DiskRecurrence.lean.txt
is an unbuilt draft port of cartesian.py (not compiled; string API fixes pending).
