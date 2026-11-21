Last updated 2026-11-20 20:50 by M52's finishing agent (Claude Opus 5.5)

# M52 result: (AX)(ii-a) first target for all (h0, g0), split symbolic core

Question (brief): the first target of (AX)(ii-a) (s0 = 0: no stage-10 jet with nr2 != 0) for all (h0, g0) with
g0 != 0, mod two primes, by the prior art's split core; or the exceptional set.

Status: ENDED. The lane stopped on 19 Nov 15:44; its one cluster request, IIA10, has answered (last event 20 Nov
20:32); no M52 job remains. The first target is NOT decided on the plane. Decided mod 65521 and 65519: chart B
(L' = 0) on the whole plane, and the first target on the line h0 = 1. Not decided: chart AN (L' != 0) on the plane
(no answer at 65521 in 23 h 20; the 65519 run was cancelled after 12 h). Everything is CLAIM mod p and unrefereed.

## Final state of the first target, piece by piece

This lane's region is h0 g0 (8h0 + g0) != 0 (jets with nr2 != 0), covered by chart B (L' = 0) and chart AN (L' != 0),
Sec. 1. Its guard loci are other lanes' pieces: h0 = 0 (M41 CEN3, `[1]` at 65521 and 32003) and 8h0 + g0 = 0 (M27
AXP2b, `[1]` at 65521 and 32009), both unrefereed; g0 = 0 is outside (AX). Engine of every piece below unless stated:
M31's exporter qexp (s0 = 0) -> `core.py` (top-down elimination over Q) -> `chart.py` (mod p) -> msolve 0.11 F4
(`-g 2 -l 44`; a `[1]` is sound at p > 2^15). Dropping the a6v row c17 keeps every `[1]` sound (Sec. 1).

1. Plane, chart B: `[1]` mod 65521 (5 h 24, 84 GB) and mod 65519 (8 h 04, 84 GB) on the cluster (Sec. 6). CLAIM mod
   p, two primes, one engine and one solver on the plane; unrefereed. Supporting checks: its restrictions to the lines
   h0 = 1 and g0 = 6 had been decided locally (item 3); the exporter agrees with an independent one at sample points
   (Sec. 5); the pipeline sees a planted finite set exactly (Sec. 4). Logs:
   `rounds/R8/cluster_out/M52_IIA10/IIA10_65521_B.txt`, `rounds/R8/cluster_out/M52_IIA10/IIA10_65519_B.txt`.
2. Line h0 = 1 (g0 (g0 + 8) != 0): the first target holds mod 65521 and 65519. Chart AN: `[1]` at 65521 (629 s,
   8.6 GB) and at 65519 (796 s, 8.6 GB) on the cluster, same logs; the input (sha256 4bf14a95...) is byte-identical to
   the one that ended at the 3 GB cap locally (`runs/lANr_h1_all_t1.txt`). Chart B: `[1]` locally at both primes
   (17 s), Singular std unit at 65521 (input written outside qslib), and a restriction of item 1. CLAIM mod p,
   unrefereed (chart AN one solver, chart B two). The point (1, -8) belongs to the line 8h0 + g0 = 0.
3. Local lines and points. Chart B on g0 = 6: `[1]` at 65521 and 65519 (35 s, 0.6 GB, `runs/lBr_g6_all_p*.txt`); on
   h0 = 1: item 2. Both are now restrictions of item 1 (their inputs were written separately by `chart.py --spec`, so
   this is a consistency check, not independent evidence). Chart AN on g0 = 6 is NOT decided (local runs ended at the
   3 GB cap; it never went to the cluster), so on g0 = 6 the first target is decided in chart B only. Points: charts B
   and AN `[1]` at (h0, g0) = (3, 5), (1234, 40000), (-7, 3) mod 65521, where M35's pcross (an independent exporter) is
   `[1]` too (`runs/engine_pts.txt`); chart AN (all rows, and a 6-row subset) `[1]` at (3, 6), (12345, 6), (777, 6).
   CLAIM at points, one prime.
4. Open: plane, chart AN. NO ANSWER at 65521 (killed at the msolve cap of 84000 s = 23 h 20, 74.9 GB, F4 at degree 17
   with 63 k pairs in the list; `rounds/R9/cluster_out/M52_IIA10/IIA10_65521_AN_29648037.txt`); at 65519 cancelled
   after 12 h 00 on the user's go (no log in git; `rounds/R9/JOBS.md`). In chart AN the first target is decided only on
   h0 = 1 and at sample points, so exceptional parameters whose jets lie in chart AN (isolated points, or curves that
   avoid h0 = 1 off the guards) are not excluded (K7, K20). Other lanes' evidence on the whole plane, both charts:
   M41's census finds no exceptional F_p-point at 25 primes; M31's 79 rational slices hold (CLAIM).

Overall (fact f55883cb): the first target is decided mod p on h0 = 0, 8h0 + g0 = 0 and h0 = 1 (each at two primes, not
the same two) and in chart B on the whole plane; it is open on the plane in chart AN. The second target of (ii-a) is
proved over Q (fact dc3f3ff7), so (AX)(ii-a) at stage 10 mod p now waits on this chart alone. Over Q nothing here is
exact beyond the constructions (Sec. 1). Secs. 1-5 record the local work (Sec. 3's reading (c) corrected by the
cluster's answer), Sec. 6 the cluster runs, Secs. 7-9 the conclusions.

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
- The charts have 23 rows (27 minus c2, c12, c17 would be 24): c7 does not occur. chart.py removes rows that become
  zero or coincide with another row up to a constant (`subst`, `dedupe`), and c7 was one of them; which case was not
  recorded. The ideal is the same either way.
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
F4 end-game (78 pairs left, all recent pairs reducing to zero). That end-game was read here (heuristically) as a basis
completing without 1, i.e. stage-10 jets on h0 = 1 at finitely many g0; the cluster answered `[1]` for the identical
input at both primes (Sec. 6), so the reading was wrong, as M48 had found for such trace shapes. (d) The a6v row c17
that the charts drop has a non-unit a6v-coefficient (factor N17, see section 2): a `[1]` stays sound, a non-unit could
be spurious on N17 = 0; on h0 = 1 the sub-chart N17 = 0 is `[1]` with and without c17's a6v-free part, so there a
non-unit of chart AN would have been genuine jets. A run with more memory might have finished the line; a request for
SW_MEM_GB=5 was refused by the permission system (rule: 3 GB per run), so the line and the plane went to the cluster,
where the line needed 8.6 GB.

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

## 6. Cluster request IIA10: what the runs measured

Request: `cluster/README.md`, generator `cluster/gen.sh` (ratio form, all 23 rows). Inputs as the generator logged
them on the cluster (core over Q rebuilt there, sha256 f45b0a4a..., byte-identical to the local one; lint clean):
line h0 = 1 chart AN (7 variables, row degrees 9-18, 0.70 MB); plane chart B (7 variables h0, g0, a2v, a3v, nr2, nr3,
zt; row degrees 12-28, not "up to 26" as the request said; 0.63 MB); plane chart AN (8 variables, s1v added; row
degrees 12-25, up to 9374 terms per row; 2.15 MB). msolve 0.11 `-t 32 -g 2 -m 300 -l 44`; 32 cores, 380 GB, 24 h,
partition mit_preemptable. Job rows: `rounds/R8/JOBS.md`, `rounds/R9/JOBS.md`.

| Target | Prime, job | Elapsed | CPU | Peak RSS | Answer |
|---|---|---|---|---|---|
| line h0 = 1, chart AN | 65521, 29648036 | 629 s | 3,625 s | 8.6 GB | `[1]` |
| line h0 = 1, chart AN | 65519, 29682733 | 796 s | 4,948 s | 8.6 GB | `[1]` |
| plane, chart B | 65521, 29648036 | 5 h 24 (19,448 s) | 49,405 s | 84.3 GB | `[1]` |
| plane, chart B | 65519, 29682733 | 8 h 04 (29,060 s) | 67,421 s | 84.2 GB | `[1]`; 265,208 pairs reduced, 65 % to zero; largest matrix 1.67 M x 1.68 M (0.3 % dense); symbolic preprocessing 76 % of the CPU time, linear algebra 16 % |
| plane, chart AN | 65521, 29648037 | 23 h 20 (msolve cap 84,000 s; after one preemption, restarted from scratch) | 1.33 x elapsed in the last 3.3 h | 74.9 GB | NO ANSWER: F4 at degree 17, 63 k pairs pending |
| plane, chart AN | 65519, 29771257 | cancelled after 12 h 00 | - | - | none (no log in git) |

F4 state of the plane chart AN at 65521 (the 59 complete rounds in the log tail, the last 3.3 h): degrees 15-17
(one round at 17, eleven back at 15-16 after new low-degree elements, then the last 47 at 17, about 235 s each); 16,176
pairs selected, 92 % reduced to zero, 1,247 new elements (0-125 per round of 300; 20 rounds with none); pair list
71.1 k -> 63.1 k (net about -2,450 per hour; -1,480 per hour over the last 12 rounds); matrices up to 170 k x 589 k at
10 % density. Memory: 55 GB at 12 h 43 and 58 GB at about 13 h (orchestrator's notes in the JOBS rows), 74.9 GB at the
end: about 2 GB per hour.

What this says about further runs of this formulation:
- Memory is not the limit (75 of 380 GB; at 2 GB per hour it would last another week). Time is, and msolve 0.11 kept
  only about 1.3 of 32 cores busy at the end (symbolic preprocessing is serial: 76 % of the CPU time of chart B's
  plane run). More cores do not help.
- The remaining cost is unknown; two extrapolations bracket it loosely (heuristic). (a) Pair list: at the final net
  rates the 63 k pending pairs need another 26-43 h, i.e. about 50-65 h from scratch, if no higher degree opens and the
  1 does not appear earlier. (b) Line-to-plane scaling: chart B's CPU time grew 2,900-3,900-fold from the line h0 = 1
  (17 s on one core) to the plane; the same factor on chart AN's line (3,600-4,900 CPU-s) gives 1-2 x 10^7 CPU-s,
  i.e. 1.5-5.5 months at 1.3-2.5 busy cores. (a) reads an F4 trace, which misled before (Sec. 7, item 5); (b) assumes
  the two charts scale alike.
- Either way the answer is out of reach of 24 h preemptable jobs (a preemption restarts from scratch; this job was
  preempted once). The plane chart AN of this formulation is not worth resubmitting as is (the brief also says not
  to); only a non-preemptable slot of several days would test (a), as a gamble. A reformulation is needed (R9
  `LANES.md` A1: "kind of B1"); candidates in Sec. 8.
- Noise: the same targets took 1.27x (line) and 1.49x (plane B) longer at 65519 than at 65521, on other nodes, with
  the same memory. Time estimates carry at least that much uncertainty.
- AN/B cost ratio of this split core (K63 uses such a ratio to decide on split-core jobs for (AX)(i)): on the line
  h0 = 1, 37x in elapsed time (629 s on 32 cores against 17 s on one) and 200-300x in CPU time (different machines);
  on the plane at 65521, more than 4.3x in elapsed time (AN did not finish).

## 7. What this says about the structure (graded)

1. The first target very probably holds on the whole plane [heuristic]. Every piece of it decided anywhere holds:
   chart B on the plane, chart AN on h0 = 1 and at every point tested, the lines h0 = 0 and 8h0 + g0 = 0, M41's census
   of all F_p-points at 25 primes, M31's 79 rational slices. Chart AN's NO ANSWER is a failure of cost, not a sign of
   solutions. Its last 3.3 h (92 % zero reductions) do not look like a growing solution set, but trace readings have
   misled before (item 5).
2. Cost follows the dimension of what stage 10 must remove [premises CLAIM at points; the explanation heuristic]. V9
   (the stage-9 rows in chart AN) is finite of degree 338 over every point tested: a surface over the plane. The
   hypersurface L' = 0 cuts it down to a curve over a curve C_B of the plane: chart B of the stage-9 rows is `[1]` at
   generic points and finite on g0 = 6 with 1123-1124 points, distinct in h0 (the planted set of Sec. 4), so C_B has
   degree at least about 1123. The stage-10 rows therefore have to remove a finite set in chart B on a line (17 s); a
   curve in chart AN on a line (10-13 min, 8.6 GB) and in chart B on the plane (5-8 h, 84 GB, over the high-degree
   C_B); and a whole surface in chart AN on the plane (more than 23 h). The split on L moved the special locus L' = 0
   down one dimension and left the generic fibre, all 338 points of it, in chart AN.
3. The second parameter is the wall, and splitting does not move it [measured; heuristic generalisation]. From the
   line h0 = 1 to the plane, chart B's CPU time grew 2,900-3,900-fold. The same wall stands in (AX)(i), where lines
   close in seconds and no plane has closed (K63, K70). M48's C10SYM is the second split core with the same outcome:
   special chart `[1]` (chart Q = 0, 46 min, 15 GB), generic chart no answer (23 h 20, 46 GB, F4 degree 21). Against
   the unsplit (ii-a) core (M27 AXP2: OOM at 96 GB, then no answer in 24 h with 380 GB) this split core lowered the
   memory (75 GB) but did not bring the generic chart under 24 h. In both split cores the split bought unit pivots,
   explicit guards and a cheap special chart, but did not make the generic chart tractable.
4. Little room to split further; the room is on the stage-10 side [CLAIM at points; heuristic reading]. V9 is likely
   irreducible over F_p(h0, g0) (Sec. 2), no row of chart A is linear in an unknown, the core has no weighted
   homogeneity, and no rescaling or sign quotient lowered degrees. But 6 of the 13 stage-10 rows of the chart vanish
   on V9, and the 2-robust subset {c1, c3, c4, c5, c6, c15, c18, c25} (four stage-9 rows, c25 which vanishes on V9,
   and three informative rows c6, c15, c18) is `[1]` at points: on V9 stage 10 amounts to a few functions, as in
   (AX)(i) (U1: 7 of 14 stage-10 polynomials in I_9, the rest of rank 5 modulo I_9). With item 2 this points to
   working over the function field F_p(h0, g0), where chart AN is 0-dimensional (338 points), and to treating the
   special curves one parameter at a time (Sec. 8, N1).
5. F4 traces do not predict answers [measured; second instance after M48]. The local end-game of chart AN on h0 = 1
   (all pairs reducing to zero, 3605 -> 78 pairs) was read as a basis completing without 1; the identical input is
   `[1]` at both primes. The trace did predict that the run was near its end (629 s at 8.6 GB on the cluster).
6. Stage 9 fails on a curve, stage 10 repairs it [CLAIM; another instance of U2]: chart B of the stage-9 rows is
   non-empty over C_B (F_p-points on g0 = 6 at 103, 109, 113, 127, 131, none at 101, 107), while chart B at stage 10
   is empty on the whole plane at two primes.

## 8. New ideas and unexplained observations (for `rounds/R9/IDEAS.md`)

Ideas:
- N1. Chart AN over the function field, mod p (I2 and I4 applied to (ii-a)). Idea: over F_p(h0, g0) chart AN is
  0-dimensional: V9 has 338 points, and the stage-10 rows must have no common zero among them. Reconstruct V9's
  rational univariate representation (separating form w = 3a2 + 5a3 + 7nr2 + 11nr3, as `engine.py` computes it at
  points) from point evaluations, reduce the informative stage-10 rows to polynomials in w, and show their gcd with
  the minimal polynomial of w is 1; the exceptional set then lies on explicit curves (denominators, discriminant, a
  resultant), each a one-parameter problem (chart AN on a line: 10-13 min on the cluster). First test (local,
  minutes): on one random line (h0, g0) = (a + bt, c + dt) mod 65521, the number of evaluations until rational
  reconstruction in t of the minimal polynomial of w stabilises, i.e. its degree in t. Hundreds: worth a lane; tens of
  thousands: dead. This is K67's "measure D first" in a mod-p form. State: open.
- N2. Weighted F4 (K70) on chart AN. Idea: the Kummer-substituted weighted order decided (AX)(i) lines in seconds where
  DRL died; it was never tried on (ii-a). First test: chart AN on h0 = 1 locally in 3 GB (DRL needed 8.6 GB and 629 s
  on 32 cores). If it fits, one plane job in that order as a measurement (K63's rule). State: open.
- Set aside: resubmitting the plane chart AN as is (Sec. 6).

Observations this lane could not explain:
- O1 (to U1). Stage 10 on the stage-9 variety is a few functions in (ii-a) too: 6 of the 13 stage-10 rows of the chart
  (c19, c20, c21, c22, c25, c26) vanish on V9 (radical membership at two points; c22 also at every F_101-point of
  g0 = 6 by M41's census code), and three informative rows suffice for a 2-robust `[1]` at points
  (`runs/robust_planeAN_k2.txt`). Why the same shape as in (i)?
- O2 (to U3). Every non-unit coefficient factor met in the (ii-a) core is affine in s1v: L in E0's a3v-coefficient
  (s1v-coefficient -h0 g0), the non-unit factors of the other a3v-coefficients (c0 and c10 share one), and N17 in the
  a6v-coefficient of c17 (s1v-coefficient -(4h0 + g0)); the pivots are constants times powers of h0, g0, 8h0 + g0. If
  the reason were known, the split charts could be predicted from the jet structure.
- O3 (to U2). Chart B at stage 9 is non-empty over a curve C_B of degree at least about 1123 (1123-1124 points on
  g0 = 6); chart B at stage 10 is empty on the whole plane at two primes.

## 9. What failed and why; open ends

Failed:
- The plane chart AN on the cluster (Sec. 6): no answer in 23 h 20 on 32 cores at 75 GB, F4 at degree 17 with 63 k
  pairs pending. Scope: this formulation (23 rows, ratio form, DRL, msolve 0.11, 24 h preemptable jobs); not a sign of
  solutions.
- Locally (3 GB): every chart AN line and the chart B plane (Sec. 3); the cluster needed 8.6 GB and 84 GB for them.
- The brief's control as literally stated (stage-9 core plus one stage-10 row in chart B): with a row that vanishes on
  V9 it is the stage-9 plant itself, with an informative row it plants nothing on a line. The stage-9 rows in chart B
  were used instead (Sec. 4).
- Not available: "split chart A again on its smallest row" (no row of chart A is linear in any unknown).

Open ends:
1. The plane chart AN mod p, the one missing piece of the first target mod p: needs a reformulation (Sec. 8, N1, N2),
   not a resubmission.
2. Referee of what is decided (items 1-3 of the final state), with M41 CEN3 (h0 = 0) and M27 AXP2b (8h0 + g0 = 0) for
   the joint referee of R9 `LANES.md` A1. Notes for the referee: the 65521 log of job B has no F4 statistics (the 65519
   log has them); c7's removal from the charts is not recorded in detail (Sec. 1); the plane chart B and the line runs
   share one pipeline (a second engine only at points, Sec. 5).
3. Optional and cheap: chart AN on g0 = 6 at 65521 and 65519 on the cluster (by analogy with h0 = 1 about 10-15 min
   and 9 GB each; `chart.py --spec g0=6 --chart AN --ratio 1` after the core build of `cluster/gen.sh`); it would
   decide the first target on g0 = 6 mod two primes.
4. Over Q: nothing beyond the constructions. K67 could start on chart B of the plane (measure D first); the plane as a
   whole waits for chart AN.
5. For the orchestrator's records: fact 80ed3538 stays open (chart AN: no answer at 65521, 23 h 20, 75 GB, F4 degree
   17; cancelled at 65519 after 12 h); the M52 entry of `knowledge/attempts.md` still says "plane chart AN pending";
   K63's "Reopen if" (the AN/B ratio of a split core, Sec. 6).
6. No cluster request is pending.

## 10. Files (all in `swarm/M52/` unless stated)

- Pipeline: `core.py` (core over Q), `core_check.py` (reduction validity), `chart.py` (charts, subsets, ratio, N17
  options, Singular writer), `cluster/gen.sh` + `cluster/README.md` (IIA10).
- Subset and structure tools: `ptest.py`, `subset.py`, `robust.py`, `radtest.py`; `work/` scratch scripts (`wh.py`,
  `resc.py`, `uchart*.py`, `fac9.py`, `a3coef.py`, `rref.py`; not in git).
- Control and engines: `control.py` (census exports), `elim_sing.py` (Singular eliminant), `sing_run.py`, `engine.py`
  (two-engine fibre comparison), `engine_line.py`, `engine_ctrl.py`.
- Logs: `runs/*.txt` (every local run quoted above); `prior/` (the prior-art probe scripts and logs); `NOTES.md`
  (record).
- Cluster logs (in git): `rounds/R8/cluster_out/M52_IIA10/IIA10_65521_B.txt` (job 29648036: line h0 = 1 chart AN and
  plane chart B at 65521), `rounds/R8/cluster_out/M52_IIA10/IIA10_65519_B.txt` (job 29682733: the same at 65519, with
  chart B's F4 statistics), `rounds/R9/cluster_out/M52_IIA10/IIA10_65521_AN_29648037.txt` (plane chart AN at 65521:
  sacct, gen_solve log, last 60 lines of the msolve log). The 65519 chart AN job (29771257) left no log in git.
