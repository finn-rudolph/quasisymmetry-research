Last updated 2026-11-20 20:49 by M52's finishing agent (Claude Opus 5.5)

# M52 notes: (AX)(ii-a) first target, all (h0, g0), split symbolic core

Status: ENDED 2026-11-20 20:49 (finishing agent; the lane stopped 19 Nov 15:44). IIA10 has answered, no M52 job
remains: plane chart B `[1]` and chart AN on h0 = 1 `[1]`, both at 65521 and 65519; plane chart AN NO ANSWER at 65521
(23 h 20, 75 GB, F4 degree 17), cancelled at 65519 after 12 h. The first target is not decided on the plane. Final
record: `result.md` (state piece by piece, Sec. 6 cluster runs, Secs. 7-9 structure, ideas, open ends). The sections
"For whoever reads the IIA10 answer", "Waiting" and "Next" below are historical.

## Pipeline (files)
- `core.py` (= prior-art `core_iia_allow.py`, output to `work/`): stage-10 core over Q, restricted pivot order,
  guards g0, h0, 8h0 + g0. `swarm/sw run M52 swarm/M52/core.py 10 nr2` (45 s, 0.49 GB) ->
  `work/core_iia_L10_nr2_top_allow.json` (22 MB, not in git; sha256 f45b0a4a..., identical to the prior art's).
  Log `runs/core10_build.txt`. 27 polys in a2v..a6v, s1v, nr2, nr3.
- `chart.py`: mod p, specialise (--spec), drop a6v row, eliminate a4v, a5v (unit pivots nr2^k x guard monomials),
  split on L (factor of the a3v-coefficient of the smallest row E0, linear in s1v with unit coefficient):
  chart B (L = 0, s1v eliminated), A (a3v substituted), AN (no substitution, L in the inverse), N (no split).
  Options --maxdeg, --keep, --drop (subsets: a [1] stays sound), --at (specialise the finished chart at a point).
  Writes `work/<tag>.ms` via qslib.msolve.write_input (linted).
- `ptest.py` (point tests), `subset.py` (greedy minimal [1] subset at points).
- `prior/`: the prior-art scripts and logs (copied from the checker's scratchpad).

## Facts found
- No weighted homogeneity in the core (exponent-difference rank 9 of 10 variables; the free direction is a6v):
  no scaling reduces the plane to a line. (`work/wh.py`)
- g0 = 6, chart AN at points h0 = 3, 12345, 777: the full chart (23 polys) and the subset {3,4,12,16,18,21}
  (6 polys, line degrees 12, 16, 19, 20, 13, 20; E0 = #3) are [1]. (`subset.py`)

- Plane points (h0,g0) = (3,5), (1234,40000), (777,31): chart AN minimal [1] subset {4,8,12,16,18,21} (plane degrees
  17,14,20,21,14,21; full chart max 28); chart B minimal subset {3,4,12,18,21} (plane degrees 13,19,19,16,21; full 31).
- Core JSON: polys 0-11 are the stage-9 core (12), 12-26 the stage-10 additions; 22 is a small stage-10 row (480 terms).
- Chart index -> core row (same for AN and B on the plane and on lines): 0 c0, 1 c1, 2 c3, 3 c4 (= E0), 4 c5, 5 c6,
  6 c8, 7 c9, 8 c10, 9 c11, 10 c13, 11 c14, 12 c15, 13 c16, 14 c18, 15 c19, 16 c20, 17 c21, 18 c22, 19 c23, 20 c24,
  21 c25, 22 c26 (pivots: c2 -> a4v, c12 -> a5v; c17 = the a6v row, dropped). L over Q (`control.py`):
  L = 64h0^3 nr2 - 36h0^2 g0 nr2 - 3h0 g0^2 nr2 - h0 g0 s1v - 96h0 nr2^2 - 8g0 nr2^2 - 4h0 nr2, and
  d(c4)/d(a3v) = -192 g0 h0 (8h0 + g0)^2 L.
- 08:42 chart AN line g0 = 6, subset {c4,c5,c15,c20,c22,c25} (`work/lAN_g6_s6.ms`, degrees 12-20), -l 44 -m 300 -t 4:
  NO ANSWER, SIGSEGV at 430 s, RSS 2.3 GB (address space 3.0 GB = the cap), F4 degree 17, pair list shrinking
  2590 -> 814 with 30-50 new elements per 300-pair round (`runs/lAN_g6_s6.txt`). Looked close to the end.
  A rerun with SW_MEM_GB=5 was DENIED by the tool permission system: stay at 3 GB.
- Rescaling jets by powers of h0 does not lower the subset's degrees (`work/resc.py`).
- h0 = 1, chart AN, point-minimal subset {c5,c10,c15,c19,c22,c25} (line degrees 11-17; full chart max 21).
- 08:51 chart AN line h0 = 1 with that subset (MALLOC_ARENA_MAX=2, -t 4): NO ANSWER, SIGSEGV at 905 s, RSS 2.4 GB
  (address space at the 3 GB cap), F4 degree 15, ~3000 pairs (`runs/lAN_h1_s6.txt`). MALLOC_ARENA_MAX did not help.
- `--ratio 1` (chart.py): s1v -> nr2 s1v, nr3 -> nr2 nr3 (invertible on nr2 != 0; X37's ratio). Lowers subset degrees
  by 2 (g0 = 6: 20 -> 18; h0 = 1: 17 -> 15; plane chart B subset 21 -> 20) and L = nr2 L', L' of degree 3
  (h0 = 1: degree 2). Points stay [1]. Inputs: `work/lANr_h1_s6.ms`, `work/pBr_s5.ms` (plane chart B, 5 polys, 49 KB).
- Sign-symmetry quotient chart (h0 = t g0, odd jets / g0, u = g0^2) RAISES degrees (t keeps the h0-degree): dropped.
  Every chart polynomial is even or odd (K55 confirmed on the subsets).
- Interreduction (RREF of the chart polys as vectors, high degree first, `work/rref.py`) on h0 = 1: only small gains
  (three degree-15/16 combinations of degree 14).
- Control (step 3): `control.py` writes census exports of core subsystems. Stage-9 core without c6, plus c22, plus L
  (chart B), census.py (M41) at p = 101 on (h0, 6): no hit at the 99 valid points (h0 = 75 is 8h0 + 6 = 0 mod 101,
  'empty system'). So the planted set has no F_101-point; next: the pipeline's eliminant in h0
  (`work/ctrlB_g6_p101.ms`, chart B, msolve -e 5), then a prime where it has roots.

- SUBSET LESSON (09:00): a subset that is minimal-[1] at points is, by dimension count, generically a NON-EMPTY
  finite set on a line (one more variable), a curve/points on the plane. So the minimal subsets above are the wrong
  choice for lines/plane (the g0 = 6 and h0 = 1 runs used them). Need k-robust subsets (still [1] at points after
  removing any k polys; k = 1 line, 2 plane): `robust.py`.
- Stage-9 variety V9 (chart AN, ratio, base = chart rows c0,c1,c3,c4,c5,c8,c9,c10,c11, inverse nr2 h0 g0 (8h0+g0) L'):
  vdim 338 at points. Radical membership over V9 at (3,5) and (1234,40000) (`radtest.py`): c19, c20, c21, c22, c25,
  c26 vanish on V9 (no information); c6 (a5v through c12), c13, c14, c15, c16, c18, c23, c24 do not. Only c15 is
  free of a5v; the others carry c12. Census (M41 code) of stage-9 core + c22 on (h0, 6) mod 101: vdim 338 (or 331-337:
  multiplicity) at every point, i.e. c22 in rad(I9), confirmed by an independent pipeline (`runs/ctrl9p22_census_p101.txt`).
- Control with L (chart B of the stage-9 core, (h0,6), p = 101): census unit at all 99 valid points, so L' does not
  vanish on V9 over any F_101-point of the line (over the closure); the planted set needs the pipeline's eliminant.

- 09:07 chart B with the STAGE-9 rows only (c0..c11; c6 dropped, a5v absent), ratio, line g0 = 6: NOT [1]
  (737-element basis, 60 s, 0.55 GB; -l 44, so not a sound non-unit) (`runs/lBr9_g6.txt`). So L' vanishes on V9 over
  the line: this is the planted set of the control (stage-10 rows then remove it). Eliminant in h0 at p = 101 (-l 2,
  -e 5) running; census side: no F_101-point (above), so expect no linear factor over F_101.

- V9 is irreducible over F_p(h0, g0) (likely): the degree-338 eliminant of zt at (3,5) factors as
  [1, 6, 18, 86, 227], at (1234, 40000) as [10, 32, 296]: no common refinement (`work/fac9.py`).
- No degree gain from: g0- or h0-power rescaling of jets on the plane; the quotient chart g0 = c h0, u = h0^2 (chart B
  unchanged, AN worse) (`work/resc.py`, `work/uchart2.py`).
- Chart A (substituted) with ratio on h0 = 1: degrees 10-21, no polynomial linear in an unknown (a2v >= 2, s1v >= 4,
  nr3 >= 2): the prior art's "split chart A again" is not available in this form.

- a3v-coefficients of the rows linear in a3v (c0, c1, c2, c4, c5, c10, c15, c22, c25) are all h0 g0 (8h0+g0)^2 x a
  non-unit factor linear in s1v (c0 and c10 share M0 = 16h0^3 nr2 + ...; c4 has L): no global a3v pivot; chart A is
  exactly the system of a3v-resultants with E0 (`work/a3coef.py`).
- Control, pipeline side (09:15): chart B, stage-9 rows, ratio, line g0 = 6, p = 101, exact (-l 2): 732-element
  basis, vdim 1124 (0-dimensional: a finite planted set) (`runs/ctrlBr9_g6_p101_g2.txt`). A block-order -e 5 run was
  too slow (1.5 GB at 6 min, stopped); Singular std + fglm (`elim_sing.py`) for the h0-eliminant running.

- 2-robust subset of the PLANE chart AN (ratio) at (3,5), (1234,40000) (`robust.py`, 1239 point runs, 18 min):
  chart indices 1,2,3,4,5,12,14,21 = {c1, c3, c4, c5, c6, c15, c18, c25}: V9 rows c1, c3, c4, c5 (+ c25 in rad I9)
  and exactly three informative rows c6, c15, c18 (removing 2 leaves 1, as the dimension count predicts). Plane
  degrees 18, 19, 12, 16, 23, 18, 23, 19 (full chart: 25). `runs/robust_planeAN_k2.txt`. Chart B search running.
- 09:19 gate run, FULL chart AN (23 rows), ratio, line h0 = 1, -t 2 -m 100: stopped by me at 8.5 min (0.73 GB): F4
  stuck at degree 11 with ~12000 pairs, 2-9 new elements per 100-pair round (the 23 rows are very redundant).
- 09:28 gate run: the plane's 2-robust 8-row subset on h0 = 1 (degrees 9-17), -t 3 -m 300 -l 44, 1500 s
  (`work/lANr_h1_r8.ms`).
- Chart B 2-robust search at points gave {c0,c3,c4,c5,c8,c15,c25} (`runs/robust_planeB_k2.txt`) but the point test
  is BLIND for chart B: chart B of V9 alone is already [1] at points (V9 meets L' = 0 only over a curve of the
  plane). On the plane chart B needs >= 2 informative rows (3 for robustness). Use V9 rows + c6, c15, c18:
  chart indices 0,1,2,3,4,5,6,12,14,21 = {c0,c1,c3,c4,c5,c6,c8,c15,c18,c25} (plane degrees <= 25; full 28).
- CONTROL (step 3): chart B of the stage-9 rows on g0 = 6 (the planted set: V9 meets L' = 0 at finitely many h0).
  Pipeline (chart.py, msolve -l 2) at p = 101: vdim 1124; Singular std + fglm (`elim_sing.py`): eliminant in h0 of
  degree 1124 (h0 separates), factor degrees over F_101: 2, 6, 13, 15, 23, 49, 53, 92, 112, 129, 165, 465: no root
  in F_101, matching the census (no hit at 99 points) (`runs/ctrlBr9_g6_p101_sing.txt`). Census scan (M41 code,
  export = core rows + L over Q, `control.py`): hits h0 = 38 (p 103), none (107), 20, 35 (109), 32, 43, 52, 92 (113),
  15, 44, 74, 86 (127), 20, 67 (131) (guard 8h0 + 6 = 0 excluded) (`runs/ctrl9_census_p*.txt`). Pipeline eliminant at
  p = 113 (`runs/ctrlBr9_g6_p113_sing.txt`): vdim 1123, eliminant of degree 1123 with exactly four linear factors
  h0 = 32, 43, 52, 92 (= -21) mod 113 = the census hits at p = 113. CONTROL PASSED: the symbolic line pipeline sees
  exactly the planted F_113-points that the independent pointwise census sees (and none at 101 on both sides).
  p = 109 (`runs/ctrlBr9_g6_p109_sing.txt`): vdim 1124, eliminant degree 1124 with linear factors exactly h0 = 20,
  35 = the census hits at 109. Control confirmed at two primes with roots and one without.
- `core.py`, `chart.py`: repository root now derived from the file location (cluster-portable); chart output
  unchanged (plane AN sha256 7f491b36... as before). `cluster/gen.sh` rewritten (ratio, optional subsets).
- `engine.py` (second engine at points: pcross via qslib.engines.axis; stage-9 minimal polynomial of
  w = 3a2 + 5a3 + 7nr2 + 11nr3 from both engines; stage-10 nr2 target) written, not yet run.

- ENGINE CHECK (step 4), stage 9 at (h0, g0) = (3, 5) mod 65521 (`engine.py`): the minimal polynomial of
  w = 3 a2 + 5 a3 + 7 nr2 + 11 nr3 on the stage-9 variety (nr2 h0 g0 (8h0+g0) inverted) from this lane's core
  (qexp + core.py) and from M35's pcross (qslib.engines.axis, own exporter and elimination; it keeps a4, a5, ni2 and
  eliminates s1): both of degree 338 and IDENTICAL (msolve RUR with w as the separating form in both).
- `chart.py --keep_labels` (prime-independent row choice); `cluster/gen.sh` takes label lists, tested locally with
  the project Python: B (10 rows, 202 KB, sha256 db629755...) and AN (8 rows, 596 KB, sha256 2f9cf25a...), lint clean.

- ENGINE CHECK at (3,5), (1234,40000), (-7,3) mod 65521: stage-9 minimal polynomials identical (degree 338) and the
  independent engine's stage-10 nr2 target [1] (`runs/engine_pts.txt`); this lane's charts B and AN (full, no ratio)
  are [1] at the same three points (ptest.py).
- 09:28 gate run, 8-row subset (plane-2-robust) chart AN on h0 = 1, -t 3 -m 300: stopped by me at 699 s (1.7 GB):
  F4 at degree 11 with 36000 pairs pending, every 300-pair round adding 300 new elements, dense matrices (50 %):
  the basis explodes; no sign of an end (`runs/lANr_h1_r8.txt`). With the full chart the pairs reduce to zero; with
  8 rows they do not. Conclusion: chart AN on a line is not decidable locally (3 GB, 25 min) in any form tried
  (6-row, 8-row, 23-row; with/without ratio; 2-4 threads; -m 100/300).
- 09:39 chart B on the PLANE, ratio, rows c0,c1,c3,c4,c5,c6,c8,c15,c18,c25 (`work/pBr_r10.ms`, 202 KB), -t 4 -m 300
  -l 44, 1500 s (started with & under sw run: no task notification; watch by ps).
- `--keepvars a5v` (a5v not eliminated, c12 kept): the informative rows keep the same plane degrees (23-25): no gain.

- Comparison of F4 behaviour on h0 = 1 (chart AN, ratio): full 23 rows = few new elements per round (redundancy,
  pairs reduce to zero, 0.73 GB at 8.5 min); 8 robust rows = basis explosion (300 new per round, 1.7 GB at 11.6 min).
  So the full chart may be the better cluster input. Next local test: full chart AN on h0 = 1, -t 4 -m 300, 25 min.
- Chart A (ratio) with rows c1,c3,c5,c6,c15,c18,c25: line h0 = 1 degrees 13-19 (6 variables), plane 17-26
  (`work/lAr_h1_r7.ms`, `work/pAr_r7.ms`): not run yet.

- Plane chart B, 10 rows, ratio (09:39): NO ANSWER, SIGSEGV at 1313 s, RSS 2.45 GB, F4 degree 16 (13200 pairs,
  ~30 new per 300-pair round) (`runs/pBr_r10.txt`). Chart B on the plane is not decidable locally either.
- 10:03 GATE: full chart AN (23 rows), ratio, line h0 = 1, -t 4 -m 300 -l 44, 1500 s (`runs/lANr_h1_all_t4.txt`).
- Plan for IIA10: full charts (ratio) for both B and AN on the plane (no subset risk; the 8-row subset exploded on
  the line, the full chart stayed calm); job A = plane AN (24 h), job B = line h0 = 1 AN (calibration) then plane B.

- 10:11 /tmp (tmpfs, user quota 6.2 GB) FULL: Bash output capture fails (EDQUOT); 6.0 GB are other agents' scratch
  dirs in the orchestrator session's scratchpad (posted to ORCH 10:13; not deleted). Workaround: redirect outputs to
  `work/*.txt` and read them with the Read tool.
- GATE RESULT (full chart AN, ratio, h0 = 1, -t 4 -m 300): SIGSEGV at 747 s at the 3 GB cap (RSS 2.5 GB, 'Allocating
  memory for hash-column lookup table failed'), F4 degree 14, only 476 pairs left after draining ~14500 (pairs mostly
  reduce to zero; the degree-14 matrix was 62k x 87k): close to the end, stopped by memory (`runs/lANr_h1_all_t4.txt`).
- 10:17 retry with -m 150 (smaller matrices), -t 4, 1500 s (`runs/lANr_h1_all_m150.txt`).
- Control at p = 109: linear factors h0 = 20, 35 = census hits (second prime with roots).
- Cluster request IIA10 restructured: job B (line h0 = 1 chart AN, then plane chart B; 40000 s each) first, job A
  (plane AN, 84000 s) after the line is [1] (the prior art's gate, run on the cluster). Full charts, ratio.
  Generator tested from scratch (core rebuild byte-identical) at 65521 and 65519. REGISTERED 10:18 (`swarm/sw ask`,
  commit a5a81fc); bulletin line cut at 300 chars (details in cluster/README.md).
- Chart B (ratio, full) on the line h0 = 1: [1] at 65521 (16.8 s) and 65519 (17.4 s), 1 thread (`runs/lBr_h1_all_p*.txt`);
  Singular std on the same chart, input written from the flint polynomials (chart.py --singular, not via qslib):
  unit in 140 s at 65521 (`runs/lBr_h1_singular.txt`). Chart B of h0 = 1 decided at two primes, two solvers.

- Engine check with s1 in the linear form (w = 3a2 + 5a3 + 7nr2 + 11nr3 + 13 s1; pcross: s1 = num/pivot, eliminated)
  at (3,5): identical minimal polynomials (degree 338): pcross's s1 = qexp's s1v (`engine.py --s1coef 13`).
- `engine_line.py`: chart B on a line built from pcross (its own exporter/elimination; L translated by s1 -> num/piv),
  to run after the gate retry.
- 10:17 gate retry (-m 150): stopped by me at 12.6 min (degree 12, 5441 pairs; 2.2x slower than -m 300); the cluster's
  job B runs the same line target.
- 10:30 pcross chart B on the line h0 = 1 (`engine_line.py`): its own stage-10 system (28 raw -> 13 conditions + L,
  9 unknowns g0, a2..a6, nr2, nr3, ni2, degree <= 22; built in 155 s): NO ANSWER, SIGSEGV at 144 s, 2.26 GB
  (`runs/engine_line_h1_p65521.txt`). The independent engine without the nr2-chart reductions is too large for a
  local line.
- pcross pointwise on the planted set at p = 113, g0 = 6 (`engine_ctrl.py`, `runs/engine_ctrl_p113.txt`): stage-9
  pcross system + L (translated) with nr2 g0 (8h0+g0) inverted: NON-UNIT (vdim 1, one jet) at exactly h0 = 32, 43,
  52, 92, unit at h0 = 1, 2, 3, 10, 50, 77, 100. Three routes agree on the planted set: this lane's symbolic line
  pipeline (chart.py + Singular eliminant), M41's census (same core rows, its own elimination/solver), and pcross
  (independent exporter).
- 10:43 full chart AN on h0 = 1, ONE thread, -m 300 (`runs/lANr_h1_all_t1.txt`): NO ANSWER, SIGSEGV at 1546 s,
  RSS 2.92 GB. Got past the earlier crash point: after a growth phase at degree 11 (300 new per round), ALL pairs at
  degrees 9-14 reduced to zero (0 new for ~15 rounds), pair list 3605 -> 78, crash in the degree-14 round (69 pairs,
  matrices ~70k x 72k). Heuristic reading only: this end-game looks like a basis completing WITHOUT 1 (a non-unit:
  candidate jets on h0 = 1 at finitely many g0, since points are [1]); M48 found such trace shapes unreliable.
  The cluster's job B (first target = this line) will answer.
- c17's a6v-coefficient = -94371840 g0^4 (8h0+g0)^5 h0^7 N17 with N17 = 96h0^2 nr2 + 2h0 g0 nr2 - 4h0 s1v - g0 s1v
  - 16nr2^2 - ... NOT a unit: dropping c17 gives a necessary subsystem (a [1] is sound; a non-unit may be spurious
  on N17 = 0). The a4v, a5v pivots (c2, c12) are units: const nr2 g0^a h0^b (8h0+g0)^c. README updated.
- chart.py --n17 zero|zeronob|inv. On h0 = 1 (ratio) N17 = (g0 + 4) s1v - 2g0 + 16nr2 - 94. Chart AN with N17 = 0 and
  c17's a6v-free part b17 (exact on N17 = 0): [1] in 14 s; chart AN with N17 = 0 and c17 simply dropped: [1] in 14 s
  (`runs/lANr_h1_n17z*.txt`). So on h0 = 1 the dropped-c17 chart AN has no solution on N17 = 0: it is EQUIVALENT to
  the exact system there, and a (sound, -l 2) non-unit of the line target would be genuine stage-10 jets.
- 11:13 full chart AN on h0 = 1, one thread, -m 100, 3300 s (`runs/lANr_h1_all_t1m100.txt`): at 33 min in the
  degree-11 growth phase (all pairs new, 17950 pairs) with RSS 2.52 GB: the basis fills the memory; -m does not help.
  Stopped by me at 13:24 (2571 s of run time; the machine had stalled or slept ~1 h: 2 h 11 min wall, 32 % CPU; swap
  6.9 of 8.2 GB in use): still in a growth phase at degree 9 (26000-28000 pairs, all new), RSS 2.56 GB.
  LOCAL LINE ATTEMPTS FOR CHART AN ARE EXHAUSTED; the cluster's job B line target decides.

- Chart B (ratio, full) on the line g0 = 6: [1] at 65521 and 65519 (34.7 s / 34.6 s, 0.6 GB) (`runs/lBr_g6_all_p*.txt`).
  Chart B is decided on the lines h0 = 1 and g0 = 6 at two primes.

## For whoever reads the IIA10 answer
- Line target iia_65521_AN_h1 `[1]`: with chart B (decided locally at two primes) the first target holds on h0 = 1 mod
  65521; run the same target at 65519 (gen.sh 65519, same command) to have the line at two primes.
- Line target NON-UNIT: rerun with -l 2 (sound); vdim; g0-eliminant (elim_sing.py with g0 last on the basis or the
  input); the dropped a6v row is harmless on h0 = 1 (N17 = 0 sub-chart [1]), so the points are genuine stage-10 jets
  with nr2 != 0: then test stage 11 there (brief step 5) and the independent engine there (pcross + eliminant appended).
- Plane targets: `[1]` at 65521 -> step 2 at 65519 (README); then (ii-a) first target holds mod p on h0 g0 (8h0+g0) != 0.

## Waiting (historical)
- For IIA10 rows in rounds/R8/JOBS.md (job B 29648036: line h0 = 1 AN, then plane B; job AN 29648037 afterok).
- If the line target is NON-UNIT: (1) rerun it with -l 2 (sound); (2) vdim, and the g0-eliminant via Singular fglm
  (elim_sing.py, g0 last); (3) on h0 = 1 the dropped c17 is harmless (N17 = 0 sub-chart [1]), so the points are
  genuine stage-10 jets; (4) test stage 11 there (prior/core_iia_modp.py builds the stage-11 core mod p, 245 s,
  1.9 GB); (5) the independent engine at those points via pcross + the eliminant appended (M41 axis_line_test idea).

- REDUCTION CHECK (`core_check.py`, `runs/core_check.txt`): the Q-core reduced mod p is a consequence of the raw
  conditions mod p only if no content divided out by prim() and no pivot constant is divisible by p. In all 488
  prim() calls and all 15 pivots: none divisible by 65521, 65519, 101, 103, 107, 109, 113, 127, 131 (exact).

## Next
- chart AN on g0 = 6 with the subset, -l 44 -m 300, 4 threads, 25 min; then h0 = 1; chart B subsets; plane.
