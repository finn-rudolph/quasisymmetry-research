Last updated 2026-11-19 08:20 by M47 (Claude Opus 5.5)

# M47 result: (AX_p) with symbolic parameters ((ii-b) and chart B of (ii-a) at stage 10; (i) on lines)

**Status (lane stopped 2026-11-19 08:2x, context budget).** Decided locally (mod p): both statements on whole
(c0, p0)-planes at seven (hh, g0) points covering every guard locus at g0 = 6 (two primes at the generic point), on
lines, and (ii-b) on the (hh, g0)-plane off two pivot curves. NOT decided: the four-parameter statements (cluster G4
pending) and chart B in the hh-direction (cluster PB pending). Statements concern the conditions of M35's
engine at an axis-type point with pressure (M35 `theorem.md` Sec. 5), s0 = 0 for parts (ii). "[1]" = unit ideal mod
the stated prime (msolve unless said otherwise): CLAIM level (rules/COMMON.md). Coordinates hh = h0 + (p0 + l0)/2,
c0 = p0 + l0 (`theorem.md` Sec. 1); base point (hh, g0, c0, p0) = (13/12, 6, 1/6, 1/2) = M35's slice
(h0, g0, p0, l0) = (1, 6, 1/2, -1/3).

## 1. Results with evidence levels

| # | Statement | Domain | Level | Where |
|---|---|---|---|---|
| R1 | (ii-b) at stage 10 (s1; then charts nr3, ni3) | the whole (c0, p0)-plane at (hh, g0) = (13/12, 6): no exceptional (c0, p0) | CLAIM, 65521 and 32009 | theorem.md Sec. 4, NOTES |
| R1' | (ii-b) at stage 10 | M35's p0-line (h0, g0, l0) = (1, 6, -1/3) off 16hh+g0, hh, 32hh+g0; c0- and p0-lines through the base point (no guard) | CLAIM, 65521 | NOTES |
| R2 | chart B of (ii-a) at stage 10: nr2 = 0 => ni2 = 0 | the whole (c0, p0)-plane at (13/12, 6), no guard | CLAIM, 65521 and 32009; Singular (raw system, own writer) agrees on the base slice and on the whole p0-line; Singular on the reduced plane system (own writer): unit (405 s) | theorem.md Sec. 4 |
| R3 | chart B at stage 10 | hh-line (g0, c0, p0) = (6, 1/6, 1/2): every point of F_101 and of F_103 (census); stage 9 fails at 100 of 101 | CLAIM mod 101, 103; F_q-points only | NOTES |
| R4 | (i) at stage 11 | slice s0 = -35/12 at the base point (on 16 hh + g0 + 8 s0 = 0; M35's AXPi6) | CLAIM, 65521 (cluster 29626534) | NOTES |
| R5 | (ii-b) and chart B at stage 10 | the whole (c0, p0)-plane at g0 = 6 for hh = 0, -3/8, -3/16 (hh = 0, 16hh+g0 = 0, 32hh+g0 = 0) and hh = 2, 15/2, -3/2 (pivot-guard ratios hh/g0 = 1/3, 5/4, -1/4); on 16hh+g0 = 0 s1 via the chart s1 != 0 | CLAIM, 65521 | NOTES |
| R6 | chart B at stage 10 | lines hh = t g0 (all g0 != 0) at (c0, p0) = (1/6, 1/2), t = 5/4, 1/3, -1/4 (pivot-guard ratios), 1 | CLAIM, 65521 | NOTES |
| R7 | (ii-b) at stage 10 | the (hh, g0)-plane at (c0, p0) = (1/6, 1/2) off hh g0 (16hh+g0) Q2 Q4 (two pivot curves) | CLAIM, 65521 | NOTES |
| R8 | chart B at stage 10 | g0-line (hh, c0, p0) = (13/12, 1/6, 1/2): every g0 != 0 in F_101 (census; g0 = 0 is the one hit, outside (AX_p)) | CLAIM mod 101, F_101-points | NOTES |
| V | vacuum control: chart B at stage 10, c0 = p0 = 0, all tails 0 | hh-line at g0 = 6 off hh = 0, hh/g0 in {5/4, 1/3, -1/4} | CLAIM, 65521 (agrees with X37) | NOTES |
| P | Observation P: the pivots of the chart eliminations depend on (hh, g0) only (homogeneous; products of hh - t g0) | stage 8 all four symbolic; stage 10 lines and planes | exact mod p (computation), not proved | theorem.md Sec. 3 |
| E | engine legs (K38, K40) | pcross2 = pcross (stage 8: slice, all four symbolic, mode (i); stage 10: hc p0-line at p0 = 1/2 = hp slice); referee's cart8.py (Cartesian residuals of the one-system) level 9 ALL OK | exact at sample points | NOTES |

## 2. Methods

`theorem.md` Sec. 1-3: coordinates; Lemma C (charts: scale the deviations by the non-zero chart variable, divide out
its powers, invert it); Lemma E (linear elimination with unit pivots); Observation P. Lemma C turns (ii-b) into three
cheap pieces (s1 target; chart nr3 with s1 = 0; chart ni3 with s1 = nr3 = 0): on lines 0.1 s against 42-120 s for
the native target nr3. Tools: `pgen.py` (generation, cache, charts, elimination, msolve inputs), `pcross2.py` (the
engine in the new coordinates; `selftest_hc.py`: equal to qslib's pcross at stage 8, slice and all four symbolic,
and in mode (i)), `interp.py` (symbolic export by evaluation + interpolation mod p; validated on stage-8 planes in
both coordinate systems; `check` against fresh direct runs), `sing.py` (Singular leg, own text writer, optional
elimination), `census.py`, `wcheck.py`; cluster scripts in `cluster/` (G4, G4G, I11, PB).

## 3. Failures and their scope

- Chart B in the original coordinates on M35's p0-line: degree 27 after parameter pivots, msolve > 300 s / 2 GB;
  any-pivot elimination gives 22 non-structural guards. Cause: hh and c0 move with p0. Same line in the new
  coordinates: 0.2 s, no guard.
- Chart B on the (hh, g0)-plane and on the hh-line (pressure): not decided below 3 GB in five formulations (ratio
  t = hh/g0; units hh, g0; X37's b-variables with chart b1; kept a_n; one combined inverse): reduced systems of degree
  24-45 crash at 2.5-2.65 GB after 6-11 min. The vacuum limit of the same line takes 4 s: the pressure tails p1, l1
  and the hh-dependent pivots of a3..a6, p2 (non-structural factors hh - t g0, t = 5/4, 1/3, -1/4, two more) are the
  cost. Sent to the cluster (PB).
- Stage 9 does not decide chart B with pressure (non-unit at 100 of 101 points of an hh-line mod 101).
- Singular on the raw (c0, p0)-plane chart-B system (28 polynomials, 30 variables): no answer in 30 min.

## 4. Cluster outcomes and pending requests

- AXPi6 (29626534): R4.
- G4 (arrays 29626527 / 29626529, solve 29626528 at 65521): four-parameter export by interpolation (65521 nodes
  complete 05:56); outcome: PENDING at the time of writing.
- G4 at 32009: points 29626529 (+ rerun 29631976 of task 7); step 2 to be submitted by ORCH for the targets that are
  [1] at 65521 (cluster/README.md G4).
- G4G (29631977): guard loci hh = 0, 16hh + g0 = 0, 32hh + g0 = 0 after G4 step 2: PENDING. `cluster/guards.sh` was
  changed at 08:2x: the s1 piece is the chart s1 != 0 (same file name G3_*_b_s1.ms; on 16hh + g0 = 0 the native
  target is too heavy, see R5); the orchestrator should pull before the job starts.
- I11 (29626532 I11s: (i) on the s0-line in chart form; 29626533 I11c: (i) on the c0-line at s0 = 3/2): PENDING.
- PB (29630885): chart B on the hh-line and the (hh, g0)-plane with 128 GB: PENDING.

## 5. Open ends

- If G4's (ii-b) files are [1] at both primes: (ii-b) at stage 10 for all four parameters off g0, hh, 16hh + g0,
  32hh + g0 (mod p), plus G4G for the three loci. Chart B for all four parameters: the hard direction is hh (or
  t = hh/g0); the (c0, p0)-directions are free (Observation P). Next formulations: block elimination of the top
  deviations with the structural 3x3 determinants of M35's table (avoids the a_n pivots), or the K7 route on hh-lines
  (stage-9 eliminant appended at stage 10, as M41's CEN3 did in vacuum).
- (i) and chart A of (ii-a) beyond R4: I11 outcomes; chart A after AX11R.
