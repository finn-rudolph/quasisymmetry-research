Last updated 2026-11-19 08:56 by M51 (Claude Opus 5.5)

# M51 notes: (AX)(i) at stage 10 for all (h0, g0, s0) mod p, from the symbolic core CORE10

STATUS: STOPPED 08:56 (failed gate, brief). result.md written. No cluster request. Decided: the line (1, -2, s0)
mod 65521 + 65519, CORE10 and M50 core (CLAIM). Open: planes, the full space, h0 = 0 (3 GB walls).

## Plan
1. Structure of CORE10 (near-duplicate polynomials, parameter degrees, cheap subsets).
2. Lines in each parameter direction (cost probe), then the plane gate: unsplit core and chart B on one plane.
3. Controls (stage-9 core + 1-2 stage-10 polys; planted point; h0 = 0 stage-9 curve).
4. h0 = 0: own 2-parameter core (M41 census.py --sub h0=0 route).
5. Cluster request (one) for the full symbolic core.

## Log
- 07:40 start. Prior-art scripts copied: `prior_gen.py` (= checker's gen.py).
- 07:45 tools: `ms51.py` (CORE10 via m46lib, mod p, charts core/B/AN/Bsub/s9, line/plane substitution, msolve via
  qslib), `h0core.py` (h0 = 0 sub-core from i3_L10.json via M41 census.load_export + lin_elim), `pcore.py` (partial
  cores from the raw export by lin_elim with --keepvars). Results: `runs/results.jsonl`.
- Structure (`runs/struct1.txt`, `struct2.txt`): s2v occurs linearly in polys 0,2,3,7,8,13,14 with coefficient
  32 h0 g0 s0 x (59/15/159/235/216/59/(2h0-g0)*15 terms); 2 and 14 share Q; 0 and 13 share theirs. Exact near-relations
  (diff of lc-scaled pairs): 18 vs 4 differ by 3301 terms (= poly 3, prior art), 12 vs 5 by 6698 (= size of poly 1).
  Sign-symmetry charts (divide by h0, g0 or s0; u = square) RAISE total degrees (e.g. 27 -> 32-38): not used.
- Lines, chart B, mod 65521, -l 44, no -m (4 threads): s-line (1,-2,t) UNIT 4.5 s; h-line (t,-7,2) UNIT 7.4 s (F4 deg
  16); g-line (3,t,2) UNIT 3.1 s; s-line (3,-7,t) UNIT 4.5 s; random line (3+5t,-7+2t,2+11t) UNIT 139.5 s / 1.5 GB (deg
  21; the prior art's 206 s was with -m 300). Coordinate lines are cheap, generic lines are not (total parameter
  degree enters).
- Plane h0 = 3, chart B, no -m: SIGSEGV at 2.26 GB RSS (3 GB address space) after 194 s, F4 degree 14, matrix
  108550 x 175113. NO ANSWER.
- lin_elim (M41's pre-elimination mod p, 10 s) on the raw export gives a DIFFERENT core: s2v eliminated (pivot
  256 h0 s0), ni3 kept: 24 polys in s1v, nr2, nr3, ni2, ni3, degrees 12-28, 232k terms; guards s0, h0, g0 only.
- (times above before 07:58 were mislabelled in an earlier draft; real clock: start 07:41, now 08:01.)
- lin_elim core, random line, chart B: UNIT 200 s / 1.5 GB, F4 deg 21 (no better than CORE10's 140 s).
- RANK of stage-10 polys modulo I_9 (Singular std/reduce/coeffs over kbase at random points mod 65521, `rank10.py`):
  all 14 together rank 5 (as M50). Singly: polys 7, 10, 11, 13, 14, 16, 18 are 0 mod I_9 (generically IN the stage-9
  ideal); 5, 6, 8, 9, 12, 15, 17 rank 1 each; {5,6,8,9,12,15} rank 4; poly 17 (40435 terms, deg 27) carries the 5th
  direction. Rank-5 subset: {5, 6, 8, 9, 17}. Candidate smaller systems: stage-9 core + {5,6,8,9,17}.
- Random line chart B with the rank-4 subset {0-4,5,6,8,9}: UNIT 229 s / 1.5 GB, same top matrix 394596x396332 at
  degree 21 as the full core: subsets do not lower the F4 degree (but the subset is [1] there).
- lin_elim partial core keeping nr7, a7v, s6v: degrees up to 30, an extra guard h0 + 57331 g0 + s0; random line chart
  B UNIT 297 s / 1.9 GB (worse). Partial elimination: DEAD (no gain on the random line).
- h-line (t,-7,2) UNSPLIT core, no -m: SIGSEGV at 2.25 GB after 276 s, F4 degree 16 (chart B: 7 s).
- h0 = 0 core (`h0core.py --write 1`): 40 polys in 12 unknowns (s1v,s2v,nr2..nr6,ni2..ni6) + (g0, s0), degrees 6-20,
  61k terms, guards s0, g0 only (2 s to build). Run pending (one heavy run at a time).
- ms51.py now also: `--src m50` (M50's independent core, guard x (8h0 - g0); chart B = M50 core + Q), `--singular 1`
  (Singular std from flint text, not qslib), `--plant N` (planted random point: positive control).
- Plane h0 = 3, chart B, -m 300: SIGSEGV at 2.26 GB RSS after 507 s, F4 degree 14 (matrix 93227 x 155239). Same wall
  as without -m. GATE (chart B on a plane in 3 GB): FAILED.
- h0 = 0, stage 10, 65521 (`h0core.py`, M31 export, 41 eqs, 15 variables): SIGSEGV at 2.26 GB after 160 s, F4 degree
  12 (matrix 99127 x 267341). Sign charts (divide by g0 or s0, u = square) raise degrees there too (20 -> 23-26).
- h0 = 0 linear structure (`h0lin.py`): nr3..nr6, ni4..ni6 occur linearly with coefficients (nr2 + c) g0^a s0^b,
  c in {1/24, 1/32, 1/28, 1/36, 3/104} (rational reconstruction mod 65521). Chart nr2-as-parameter (`h0nr2.py`):
  25 polys in s1v, ni2, ni3 + (nr2, g0, s0) but degrees up to 47, 488k terms (14 MB), plus a non-linear guard
  g0^2 s0 + 2 g0 s0^2 - 2 g0 nr2 + 96 s0 nr2 + 4 s0: the usual substitution blow-up. Not pursued.
- h0 = 0 with -m 300: SIGSEGV at 2.23 GB after 717 s, F4 degree 12 (matrix 44604 x 137498). DEAD in 3 GB.
- (clock note: entries 08:01-08:39 above were stamped ahead of `date` by ~5 min.)
- 08:44-08:55 queue1 (`runs/queue1.txt`): random line Bsub UNIT 205 s / 2.2 GB, F4 deg 23 (worse than B). Unsplit
  core on (1,-2,t), -m 300: UNIT 102 s (65521), 92 s (65519), 674 MB, deg 14; M50 core same line UNIT 92 s (top
  matrix 45405x49979 vs 45407x49979). Singular std chart B (1,-2,t): UNIT 41 s. Planted point chart B (1,-2,t), exact
  LA: NON-UNIT vdim 1. Chart B (3,t,2), (t,-7,2): UNIT at both primes, both cores (4-27 s).
- Exact identities (flint over Z): core[14] = (2h0 - g0) core[2]; core[0] - core[13] = 4 m L core[2].
- Next steps for a successor (not this lane): structural route (K18); see result.md Sec. 5.
