Last updated 2026-11-19 15:44 by M52 (Claude Opus 5.5)

# M52 result: (AX)(ii-a) first target for all (h0, g0), split symbolic core

Question (brief): the first target of (AX)(ii-a) (s0 = 0: no stage-10 jet with nr2 != 0) for all (h0, g0) with
g0 != 0, mod two primes, by the prior art's split core; or the exceptional set.

Status: NOT decided. The plane (both charts) and the chart-AN line h0 = 1 are on the cluster (request IIA10, jobs
29648036 and 29648037, 65521; not answered when this lane stopped). Locally (3 GB) chart AN does not finish on any line.

Results and evidence:
- Chart B (L' = 0) of the first target, stage 10, on the lines h0 = 1 and g0 = 6: `[1]` mod 65521 and 65519; Singular
  agrees on h0 = 1 (CLAIM, two primes, two solvers on one line; section 3).
- The constructions (core over Q, charts, rescaling) are exact; their reduction mod every prime used is valid (exact,
  section 1).
- Control (brief step 3) PASSED: a planted finite set on g0 = 6 is seen identically by this lane's symbolic line
  pipeline (eliminant roots mod 109 and 113), by M41's census and by M35's pcross (section 4) (CLAIM, mod p).
- Second engine (brief step 4): identical stage-9 fibres (degree 338, minimal polynomials of linear forms) from qexp
  and pcross at three points; pcross `[1]` at stage 10 there (CLAIM, points). A line through pcross does not fit locally.
- Structure (CLAIM at sample points): the stage-9 variety is irreducible of degree 338 over the plane; 8 of the 15
  stage-10 rows carry information on it; the dropped a6v row has a non-unit coefficient (N17), harmless on h0 = 1.

## 1. Formulation (constructions mod p; scripts in this directory)

- `core.py` (the prior-art probe, unchanged algorithm): M31's exporter with s0 = 0, top-down linear elimination over
  Q, pivots const x h0^a g0^b (8h0 + g0)^c (non-monomial pivot factors restricted to 8h0 + g0), so the guards are
  exactly g0, h0, 8h0 + g0. Result: 27 rows c0..c26 in a2v..a6v, s1v, nr2, nr3 (rows c0..c11 = the stage-9 core);
  45 s, 0.49 GB; JSON byte-identical to the prior art's (sha256 f45b0a4a...).
- `chart.py`, mod p: drop c17 (the only row with a6v, linear: a necessary subsystem); eliminate a4v, a5v through c2,
  c12 (pivots const x nr2^k x guard monomials: units on nr2 != 0); optional ratio rescaling s1v -> nr2 s1v,
  nr3 -> nr2 nr3 (`--ratio 1`, invertible on nr2 != 0; lowers degrees by about 2); split on L, the non-unit factor of
  the a3v-coefficient of c4 = E0:
  d(c4)/d(a3v) = -192 g0 h0 (8h0 + g0)^2 L,
  L = 64h0^3 nr2 - 36h0^2 g0 nr2 - 3h0 g0^2 nr2 - h0 g0 s1v - 96h0 nr2^2 - 8g0 nr2^2 - 4h0 nr2
  (exact over Q, `control.py`); after the rescaling L = nr2 L' with L' linear in s1v, coefficient -h0 g0.
  Chart B: L' = 0 (s1v eliminated); chart AN: L' inverted, nothing substituted; chart A: a3v substituted.
  One joint inverse zt nr2 h0 g0 (8h0 + g0) [L'] - 1. Options for row subsets (`--keep_labels`; a subset is sound for
  a `[1]`), point specialisation (`--at`), elimination order (`--zfirst`, `--order`).
- Validity of the reduction mod p (exact, `core_check.py`): the core is built over Q and reduced mod p; this is a
  consequence of the raw conditions mod p on the chart because none of the 488 integer contents divided out during
  the elimination and none of the 15 pivot constants is divisible by any prime used here (65521, 65519, 101, 103,
  107, 109, 113, 127, 131). chart.py's own eliminations run mod p with unit pivots.

## 2. Structure found (mod 65521 unless stated; CLAIM-level facts at sample points unless stated)

- No weighted homogeneity in the core (exponent-difference rank 9 of 10 variables): no scaling reduces the plane to a
  line (`work/wh.py`, exact). Every chart row is even or odd under the K55 sign symmetry.
- The stage-9 variety V9 (chart AN, ratio; rows c0, c1, c3, c4, c5, c8, c9, c10, c11, inverse nr2 h0 g0 (8h0+g0) L')
  has fibre degree 338 and is irreducible over F_p(h0, g0) (likely): the eliminant of zt factors as [1, 6, 18, 86,
  227] at (3, 5) and [10, 32, 296] at (1234, 40000), with no common refinement.
- Rows c19, c20, c21, c22, c25, c26 vanish on V9 (radical membership at two points; for c22 also by M41's census code
  at all points of g0 = 6 mod 101: vdim stays 338). The informative stage-10 rows are c6 (through c12, the a5v pivot),
  c13, c14, c15, c16, c18, c23, c24; only c15 is free of a5v.
- The a6v row c17: d(c17)/d(a6v) = -94371840 g0^4 (8h0+g0)^5 h0^7 N17 with N17 = 96h0^2 nr2 + 2h0 g0 nr2 - 4h0 s1v
  - g0 s1v - 16nr2^2 - ... (not a unit; on h0 = 1 with ratio N17 = (g0 + 4) s1v - 2g0 + 16nr2 - 94). Dropping c17 is
  therefore a necessary subsystem, not an equivalence. The pivots of a4v (c2) and a5v (c12) are units:
  6144 nr2 g0^2 h0^3 (8h0+g0)^3 and -491520 nr2 g0^3 (8h0+g0)^4 h0^5.
- Every row linear in a3v has a3v-coefficient h0 g0 (8h0+g0)^2 x a factor linear in s1v (c0 and c10 share one): there
  is no global a3v pivot; chart A is exactly the system of a3v-resultants with E0. Chart A (ratio) has no row linear in
  any unknown (a2v >= 2, s1v >= 4, nr3 >= 2), so the prior art's "split chart A again" is not available here.
- No degree gain from rescaling jets by powers of h0 or g0, nor from the quotient chart of the sign symmetry
  (g0 = c h0, u = h0^2: chart B unchanged, AN worse), nor from keeping a5v (informative rows keep degree 23-25).
- Subset lesson: a row subset that is minimal-`[1]` at points is, by dimension count, generically a non-empty finite
  set on a line and a curve on the plane. Use k-robust subsets (still `[1]` at points after removing any k rows;
  k = 1 for a line, 2 for the plane; `robust.py`). For chart B the point test is blind (chart B of V9 alone is
  already `[1]` at points: V9 meets L' = 0 over a curve of the plane only), so chart B needs >= 2 informative rows on
  the plane by construction. 2-robust AN subset on the plane: c1, c3, c4, c5, c6, c15, c18, c25 (degrees <= 23).

## 3. Local runs (3 GB, cores 12-15): lines and plane

All mod 65521, msolve 0.11 `-g 2 -l 44` (a `[1]` is sound at p > 2^15; a non-unit is not), via `swarm/sw run`
(address space capped at 3 GB; msolve's threads add 0.4-0.8 GB of address space over RSS). Logs in `runs/`.

| Chart, domain, rows | Settings | Outcome |
|---|---|---|
| AN, g0 = 6, 6 rows (point-minimal) | -t 4 -m 300 | SIGSEGV at 430 s, RSS 2.3 GB, F4 degree 17, 814 pairs left |
| AN, h0 = 1, 6 rows (point-minimal) | -t 4 -m 300 | SIGSEGV at 905 s, RSS 2.4 GB, F4 degree 15 |
| AN ratio, h0 = 1, all 23 rows | -t 2 -m 100 | stopped at 8.5 min: degree 11, 12000 pairs, 2-9 new per round |
| AN ratio, h0 = 1, 8 rows (plane 2-robust) | -t 3 -m 300 | stopped at 699 s: degree 11, 36000 pairs, all new, 1.7 GB |
| AN ratio, h0 = 1, all 23 rows | -t 4 -m 300 | SIGSEGV at 747 s at the cap (RSS 2.5 GB): F4 degree 14 with 476 pairs left after ~14500 drained (mostly zero reductions): close to the end |
| AN ratio, h0 = 1, all 23 rows | -t 4 -m 150 | stopped at 12.6 min: degree 12, 5441 pairs (2.2x slower than -m 300) |
| AN ratio, h0 = 1, all 23 rows | -t 1 -m 300 | SIGSEGV at 1546 s, RSS 2.92 GB: past degree 14, a growth phase at degree 11 (all pairs new), then ALL pairs at degrees 9-14 reduce to zero for ~15 rounds, 3605 -> 78 pairs, crash in the last degree-14 round |
| AN ratio, h0 = 1, all 23 rows | -t 1 -m 100 | at 33 min in the same growth phase with RSS 2.52 GB: the basis, not the matrices, fills the memory |
| AN ratio, h0 = 1, + N17 = 0 (with or without c17's a6v-free part) | -t 4 -m 300 | `[1]` in 14 s each |
| B ratio, plane, 10 rows (V9 rows + c6, c15, c18) | -t 4 -m 300 | SIGSEGV at 1313 s, RSS 2.45 GB, F4 degree 16, 13200 pairs, mostly zero reductions |
| B ratio, h0 = 1, all 23 rows | -t 1 | `[1]` at 65521 (16.8 s) and 65519 (17.4 s); Singular std (input written outside qslib) unit in 140 s |
| B ratio, g0 = 6, all 23 rows | -t 4 -m 300 | `[1]` at 65521 and 65519 (35 s each, 0.6 GB) |
| B ratio, g0 = 6, stage-9 rows only | -t 4 -m 300 | non-unit (737 elements) in 60 s: the planted set of section 4 |

Reading: (a) row subsets chosen at points are a trap on lines (dimension count, section 2); (b) the full chart is
highly redundant (most F4 pairs reduce to zero) but its basis stays small, while lean subsets make the basis explode;
(c) every chart AN line and the chart B plane end at the 3 GB address-space cap, the full chart AN on h0 = 1 in the
F4 end-game (78 pairs left, all recent pairs reducing to zero). Heuristic reading of that end-game: a basis completing
without 1, i.e. possibly stage-10 jets on h0 = 1 at finitely many g0 (points are `[1]`); M48 found such trace shapes
unreliable, so this is no evidence either way; the cluster's line target decides it. (d) The a6v row c17 that the
charts drop has a non-unit a6v-coefficient (factor N17, see section 2): a `[1]` stays sound, a non-unit could be
spurious on N17 = 0; on h0 = 1 the sub-chart N17 = 0 is `[1]` with and without c17's a6v-free part, so there a non-unit
of chart AN would be genuine jets. A run with more memory might have finished the line; a request for SW_MEM_GB=5 was refused by the
permission system (rule: 3 GB per run), so the line and the plane went to the cluster.

## 4. Control (brief step 3): PASSED

Planted set: chart B restricted to the stage-9 rows on the decided line g0 = 6 (V9 meets L' = 0 at finitely many
points over the line; the stage-10 rows remove them: the full chart B is `[1]` on g0 = 6 at two primes, section 3).
- Pipeline (chart.py, msolve -l 2; then Singular std + fglm, `elim_sing.py`): p = 101: vdim 1124, eliminant in h0 of
  degree 1124 (h0 separates), factor degrees 2, 6, 13, 15, 23, 49, 53, 92, 112, 129, 165, 465: no root in F_101.
  p = 113: vdim 1123, eliminant of degree 1123 with exactly the linear factors h0 = 32, 43, 52, 92.
  p = 109: vdim 1124, eliminant of degree 1124 with exactly the linear factors h0 = 20, 35.
- Census (M41's census.py: its own numeric elimination and per-point msolve, on an export of the same core rows plus
  L over Q, `control.py`): no hit at the 99 valid points of F_101 (h0 = 75 is the guard 8h0 + 6 = 0); hits
  h0 = 20, 35 at p = 109 and h0 = 32, 43, 52, 92 at p = 113; further hits at 103, 127, 131
  (`runs/ctrl9_census_p*.txt`).
- Independent exporter (M35's pcross via qslib.engines.axis, `engine_ctrl.py`, `runs/engine_ctrl_p113.txt`): its
  stage-9 conditions plus L (translated to its coordinates), nr2 g0 (8h0 + g0) inverted, pointwise at p = 113 on
  g0 = 6: non-unit (one jet, vdim 1) at exactly h0 = 32, 43, 52, 92; unit at h0 = 1, 2, 3, 10, 50, 77, 100.
- The symbolic line pipeline sees exactly the planted F_p-points that the independent pointwise pipeline sees.
  (The brief's literal control, stage-9 core plus one stage-10 row in chart B: with c22, which vanishes on V9, it is
  the same planted set (census at p = 101: no hit either); an informative stage-10 row would generically remove the
  planted points of a line, so the stage-9 rows alone are the right plant.)

## 5. Second engine (brief step 4)

At (h0, g0) = (3, 5), (1234, 40000), (-7, 3) mod 65521 (`engine.py`, `runs/engine_pts.txt`):
- stage 9: the minimal polynomial of w = 3a2 + 5a3 + 7nr2 + 11nr3 on the stage-9 variety (nr2 h0 g0 (8h0+g0)
  inverted), from this lane's core (qexp + core.py) and from M35's pcross (qslib.engines.axis: its own exporter and
  linear elimination; it keeps a4, a5, ni2 and eliminates s1): degree 338 in both and identical (msolve RUR with w as
  the separating form). This is an ideal-level agreement of the two exporters at stage 9 in the common coordinates.
- stage 10: pcross's nr2 target is `[1]`; this lane's charts B and AN are `[1]` at the same points.
- s1 too: with w = 3a2 + 5a3 + 7nr2 + 11nr3 + 13 s1 (pcross eliminates s1 = num/pivot) the minimal polynomials are
  again identical at (3, 5), so the coordinate s1 of the two engines agrees, and L can be written in pcross's
  coordinates (`engine.py --s1coef 13`).
- The planted set through pcross (section 4): the same four F_113-points as this lane's pipeline and M41's census.
- A whole line through pcross was tried: chart B on h0 = 1 from pcross's own stage-10 system (`engine_line.py`;
  28 raw conditions -> 13 + the translated L, 9 unknowns g0, a2..a6, nr2, nr3, ni2, degree <= 22; built in 155 s):
  NO ANSWER, SIGSEGV at 144 s, 2.26 GB. Without the nr2-chart reductions the independent system is too large
  locally; this lane's chart B on h0 = 1 is `[1]` in 17 s at two primes and by Singular (section 3).

## 6. Cluster request IIA10 (`cluster/README.md`, generator `cluster/gen.sh`)

- Targets (stage 10, ratio, all rows): plane chart B (23 rows, 7 variables, degree <= 26, 0.6 MB), plane chart AN
  (23 rows, 8 variables, degree <= 25, 2.2 MB), and the calibration line h0 = 1 of chart AN (degree <= 18, 0.7 MB).
  The generator rebuilds the core over Q (sha256 f45b0a4a..., 30-45 s) and writes the three inputs; tested locally at
  65521 and 65519 (lint clean; the rebuilt core is byte-identical).
- Requested: job B (line, then plane B; 40000 s per target) first; job A (plane AN, 84000 s) after the line is `[1]`,
  as the prior art's gate requires; 32 cores, 380 GB, 24 h each; 65521, then 65519 for the `[1]` targets.
- Submitted 10:20 by the orchestrator: job B 29648036; job AN 29648037 with afterok on job B (it runs only if every
  target of job B has an answer); out/M52/IIA10_65521_{B,AN}. No outcome row when this lane stopped.
- Meaning: B and AN `[1]` at both primes = the first target of (ii-a) at stage 10 mod 65521 and 65519 for all
  (h0, g0) with h0 g0 (8h0 + g0) != 0; with h0 = 0 (M41 CEN3), 8h0 + g0 = 0 (M27 AXP2b) and X37's second target:
  (AX)(ii-a) at stage 10 mod two primes for all (h0, g0 != 0) (CLAIM).

## 7. What failed and why; open ends

- Failed: deciding chart AN on any line, and chart B on the plane, within 3 GB (table in section 3). Not a sign of
  divergence: the full chart AN on h0 = 1 had 476 pairs left (4 threads) and 78 pairs left (1 thread) when the address
  space ran out.
- Failed: the brief's control as literally stated (stage-9 core plus one stage-10 row in chart B): with a row that
  vanishes on V9 it is the stage-9 plant itself, with an informative row it plants nothing on a line. The stage-9 rows
  in chart B were used instead (section 4).
- Not available: "split chart A again on its smallest row" (no row of chart A is linear in any unknown).
- Open: the plane (cluster IIA10, jobs 29648036 and 29648037 at 65521; 65519 afterwards for `[1]` targets). Lines can
  never replace it: lines in two directions can exclude 1-dimensional components of the exceptional set
  (probabilistically), never isolated points (K7); a finite exceptional set forming one Galois orbit of n points has
  an F_p-point only at a density >= 1/n of primes, so M41's 25-prime census excludes small or generic orbits only.
- Open: exactness over Q (nothing here is exact beyond the constructions); the guard loci are decided elsewhere
  (h0 = 0: M41 CEN3; 8h0 + g0 = 0: M27 AXP2b).

## 8. Files (all in `swarm/M52/`)

- Pipeline: `core.py` (core over Q), `core_check.py` (reduction validity), `chart.py` (charts, subsets, ratio, N17
  options, Singular writer), `cluster/gen.sh` + `cluster/README.md` (IIA10).
- Subset and structure tools: `ptest.py`, `subset.py`, `robust.py`, `radtest.py`; `work/` scratch scripts (`wh.py`,
  `resc.py`, `uchart*.py`, `fac9.py`, `a3coef.py`, `rref.py`; not in git).
- Control and engines: `control.py` (census exports), `elim_sing.py` (Singular eliminant), `sing_run.py`, `engine.py`
  (two-engine fibre comparison), `engine_line.py`, `engine_ctrl.py`.
- Logs: `runs/*.txt` (every run quoted above); `prior/` (the prior-art probe scripts and logs); `NOTES.md` (record).
