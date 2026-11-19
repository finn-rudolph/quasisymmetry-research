Last updated 2026-11-19 08:14 by M47 (Claude Opus 5.5)

# M47 notes: (AX_p) with symbolic parameters ((ii-b) and chart B of (ii-a) at stage 10)

## Status

Started 02:50. T1 (job 29621565, ORCH, (ii-b) native nr3 on M35's (p0, l0) plane): no outcome posted yet.
G4 REGISTERED 04:18 (four-parameter export by interpolation, both primes; then derive.sh + msolve): waiting.
ORCH submitted G4 04:20: point arrays 29626527 (65521), 29626529 (32009), solve 29626528 (afterok, reads
cluster/derive.sh when it starts: the chart-B formulation there can still be improved, file names fixed); I11 too
(I11s 29626532, I11c 29626533, AXPi6 29626534).
Local: (hh, g0)-plane at stage 10 generated (2027 s, 1.5 GB; cache work/L10_p65521_hhS_g0S_c01o6_p01o2_znr2.npz).
Chart B on it NOT decided locally (all SIGSEGV near the 3 GB cap after 7-9 min): ratio+prefer (8 polys, deg 45,
5 non-structural t-guards); units hh,g0 + default (13 polys / 13 unknowns, deg 28); b-variables (X37's b_j = s_j +
(j+1)/2 ni_(j+1)), chart b1, units, prefer (8 polys / 7 vars, deg 26). Non-structural pivots come ONLY from the
symmetric unknowns a3..a6, p2: factors hh - t g0 with t = 5/4, -1/4, 1/3 and two more (p2).
Also kept a_n (b-vars, units, default, one inverse): 13 polys / 13 unknowns, deg 27: SIGSEGV 2.6 GB (341 s).
hh-LINE (g0 = 6, c0 = 1/6, p0 = 1/2; from the plane export by --subs g0=6), b-vars, chart b1, any pivots, one
inverse: 8 polys / 6 unknowns, deg 26, guards hh and t = 5/4, 1/3, -1/4 + two (p2): SIGSEGV 2.65 GB (667 s).
VACUUM-LIMIT hh-line (c0 = p0 = 0, all tails p_n = l_n = 0, g0 = 6; generator 663 s): same formulation: 10 polys /
4 unknowns, deg 24, `[1]` in 4.2 s (agrees with X37's vacuum chart B). So the pressure tails (p1, l1, p2, l2) +
hh-dependent pivots make the pressure line hard; the (c0, p0)-plane (tails present, hh fixed) is easy.

## Plan (from MISSION.md, re-scoped by PRIOR_ART.md)

1. T1 -> planes feasible or not for (ii-b).
2. Chart B of (ii-a) (nr2 = 0 => ni2 = 0): own driver on the pressure engine (`qslib.engines.pcross`), deviations
   scaled by ni2; slices -> lines -> planes locally; four parameters on the cluster (generator is the wall).
3. (i), chart A of (ii-a): only lines/slices, after AX11R.
4. Second engine: Singular from own text; cart8.py for the conditions.

## Tools (this lane)

- `pgen.py`: generator (qslib.engines.pcross, s0 = 0, engine zeros `--zero nr2`), cache `work/<key>.npz` (raw
  conditions, reusable), post-generation zeros/substitutions (`--zero2`, `--subs`), chart (`--chart c`: deviations
  scaled by c, c-powers divided out, c inverted), linear elimination with pivots const x c-monomial x parameter
  polynomial (guards, `--pelim 1`), msolve inputs via qslib, `--run <timeout>`.
  One export with nr2 = 0 serves BOTH chart B (chart ni2) and (ii-b) (zero2 ni2; s1 target; chart nr3 with s1 = 0;
  chart ni3 with s1 = nr3 = 0).
- `interp.py`: the raw export with symbolic parameters by EVALUATION + INTERPOLATION mod p (numeric engine at the
  nodes of a lower set |alpha| <= D of a tensor grid; Vandermonde solve; writes a pgen cache with the same key);
  `check` compares with fresh direct runs off the grid. Test: stage-8 (p0, l0) plane, D = 7: identical to the direct
  symbolic generation (D = 6 fails the check: true degree 7). Point cost = one numeric generation.
- `wcheck.py`: term weights / parameter degrees of the raw conditions in a cache.
- `sing.py`: second solver leg (K40): own Singular text from the cache, NO elimination, same zeros/chart; std = 1?

## Done

- Slice (1, 6, 1/2, -1/3), stage 10, 65521 (generator 227 s, nr2 = 0): chart B 28 raw -> 8 polys in 5 unknowns, `[1]`
  0.1 s (= PRIOR_ART); (ii-b) native s1, nr3, ni3 `[1]` (15 polys in 12 unknowns); (ii-b) charts: nr3 != 0 (s1 = 0):
  6 polys in nr3 ALONE, `[1]`; ni3 != 0 (s1 = nr3 = 0): 7 polys in ni3 alone, `[1]`. Singular (raw, no elimination)
  agrees on all five (0.2-1.4 s).

- Generator costs (local, loaded machine): stage 8, nr2 = 0: numeric 5 s, (p0, l0) plane 54 s, all four symbols
  141 s (max parameter degree 7 = E6[X^1]); stage 10, nr2 = 0: numeric 227 s; p0-line > 12 min (running).
  Weights: E4[X^r] <= r + 4, E6[X^r] <= r + 8 (stage 8, all four symbolic); parameter degree <= weight - 2.

- p0-line through (1, 6, 1/2, -1/3), stage 10, 65521 (generator nr2 = 0: 840 s, 0.7 GB; `runs_p0line.txt` lost,
  log in work/p0line_iib.txt): (ii-b): s1 `[1]` 0.1 s; native nr3 `[1]` 42.5 s / 0.26 GB; CHART nr3 (s1 = 0) `[1]` 0.1 s
  (10 polys / 7 unknowns); CHART ni3 (s1 = nr3 = 0) `[1]` 0.0 s. Guards = structural (16hh+g0, hh, 32hh+g0) with the
  whitelist (`--allow default`). Chart B on the p0-line: NOT decided locally: whitelisted pivots -> 16 polys of degree
  27, msolve > 300 s / 2 GB; no parameter pivots (28 polys, degree 12) -> SIGSEGV at 2.2 GB; any pivot -> 22
  non-structural guards (factors c0 - k h0 etc.).
- Structure (p0-line, chart B): each row E_n[X^r] is linear in its top deviations with parameter-only coefficients =
  the indicial table: E4 -> s (16hh+g0), E6_re32 -> s (32hh+g0) / ni (16hh+g0), E6_re41 -> s, ni (hh), E6_im41 -> nr
  (hh), E8_re52/re61 -> s, ni (hh), E8_im52/im61 -> nr (hh); nr in E4 / E6_re32 / E6_re41 and all of E8_re43 have
  non-structural (quadratic) coefficients; symmetric unknowns a_n, p_n, l_n have non-structural pivots.
- Coordinates (hh, g0, c0 = p0 + l0, p0) (`pcross2.py`, pgen `--coords hc`): stage-8 four-symbol export has half the
  terms; p0-degree <= 3; structural guards involve only (hh, g0). Self-test `selftest_hc.py`: identical to pcross.

- KEY: in coordinates (hh, g0, c0, p0) chart B on the c0-line and on the p0-line through (13/12, 6, 1/6, 1/2)
  (stage 10, 65521) eliminates with the SAME 20 NUMERIC pivots as the slice: 8 polys in 5 unknowns + the parameter,
  degree 7 / 9, `[1]` in 0.2 s / 2.3 s, no guard (generators 493 s / 639 s). So (c0, p0) never enter a pivot.
- Stage-8 four-symbol export (hc), chart B, any pivot (`--allow any --showpiv 1`): all pivots are products of linear
  forms in (hh, g0) ONLY: deviations: hh, g0, 16hh+g0 (structural); a2, a3, s2: also 12hh - g0, 4hh - 5g0 (?), and a
  quadratic (two more lines through the origin). Pivots homogeneous in (hh, g0).
- hc lines (c0-line, p0-line through (13/12, 6, 1/6, 1/2)), stage 10, 65521, (ii-b): s1 `[1]`, chart nr3 `[1]`,
  chart ni3 `[1]`, each <= 0.1 s, numeric pivots only, no guard. Singular (raw scaled chart-B system, no elimination,
  `sing.py`) on the p0-line: UNIT in 130 s (second solver, whole line, no guard).
- pcross2 / pgen accept s0 (`--s0 sym|number`, hc only) for part (i); stage 8 equal to qslib pcross mode i.
- `ratio` option (pgen `--ratio 1`): hh -> t*g0 with g0 a unit; stage-8 chart-B pivots become (poly in t) x g0^k;
  non-structural t-values: 1/12, 5/4 and a quadratic pair.
- PLANE (c0, p0) at (hh, g0) = (13/12, 6), stage 10, 65521 (generator 1533 s, 1.1 GB, nr2 = 0): chart B: 20 numeric
  pivots, 8 polys / 7 variables (incl. c0, p0), degree 9, `[1]` in 27.4 s / 0.2 GB, NO guard; (ii-b): s1 `[1]` 0.0 s,
  chart nr3 `[1]` 0.1 s, chart ni3 `[1]` 0.0 s, no guard (log work/plane_c0p0.txt). => stop rule satisfied.
- `--allow prefer` (structural pivots first, non-structural only as last resort, recorded as guards).
- Cluster request drafted: `cluster/README.md` G4 (four-parameter export by interpolation, D = 11, 1365 nodes; then
  `cluster/derive.sh` inputs). Not yet registered (stop rule: a plane must be `[1]` first).
- hp p0-line chart B with parameters last in msolve's order: still > 4.5 min / 2.1 GB (stopped). DEAD formulation.

- CLUSTER AXPi6 (job 29626534): (i) stage 11 at (hh, g0, c0, p0) = (13/12, 6, 1/6, 1/2), s0 = -35/12 (on
  16 hh + g0 + 8 s0 = 0): `[1]` at 65521 (generator 21 min; 20 polys / 9 unknowns, numeric pivots; msolve 62 s,
  2.2 GB). 32009 to request.
- hh-line chart B with hh a unit: same reduced system (sha equal), killed at 2.6 GB. Census driver `census.py`
  (line census over F_q from a symbolic export mod q); exports of the hh-line mod 101 at stages 10 and 9 (control)
  being generated.

- Census STAGE 9, chart B (chart ni2), hh-line (g0, c0, p0) = (6, 1/6, 1/2) mod 101 (`census.py`, 52 s): non-unit
  at 100 of 101 values of hh (only hh = 88 unit). With pressure, chart B at stage 9 is generically NOT empty (the
  tails add unknowns), unlike vacuum (M40: finitely many points per line).
- Census STAGE 10, same line mod 101 (generator 794 s): chart B `[1]` at ALL 101 values of hh (0 hits, 154 s),
  including hh = 0 and the t-guard values. So the hh-line has no F_101-rational exceptional point at stage 10.
  Same census mod 103: `[1]` at all 103 values (243 s).
- G4 step 1 at 65521 complete 05:56 (1365 nodes); 32009 one task rerun (29631976). G4G submitted (29631977,
  afterany on step 2).
- (c0, p0)-plane at 32009 (generator 1868 s): chart B `[1]` 34.9 s; (ii-b) s1, chart nr3, chart ni3 `[1]` <= 0.1 s;
  20/14/17/19 numeric pivots, no guard (work/plane_c0p0_32009.txt). => R1, R2 at TWO primes.
- Singular on the RAW (c0, p0)-plane chart-B system (28 polys / 30 vars): no answer in 30 min. Singular on the
  REDUCED system (sing.py --elim 1: pgen.Elim, own Singular writer): UNIT in 405 s (8 polys / 8 vars).
- hh = 0 (c0, p0)-plane (g0 = 6) at stage 10: generating, then all four pieces (work/plane_hh0.txt).
- Engine legs (K38/K40): stage-10 hc p0-line at p0 = 1/2 == hp slice (1, 6, 1/2, -1/3) exactly; referee's
  `swarm/M35/review_checks/cart8.py 1 9` (Cartesian residuals of the one-system vs the engine's conditions through
  E8[X^0], random rational data): ALL OK (rerun 06:4x).
- hh = 0 (c0, p0)-plane at g0 = 6, stage 10, 65521: chart B `[1]` 0.9 s; (ii-b) s1 `[1]` 0.1 s, chart nr3 `[1]`,
  chart ni3 `[1]`; numeric pivots, no guard (work/plane_hh0.txt). (M35's native (ii-a) slice on hh = 0 timed out at
  stage 11, but for the FIRST target nr2.)
- g0-line census mod 101 (hh, c0, p0) = (13/12, 1/6, 1/2), stage 10: chart B `[1]` at all g0 != 0; the one hit is
  g0 = 0 (excluded by W != 0; positive control).
- Ratio lines hh = t g0 inside the (hh, g0)-plane export (g0 a unit; all pivots monomials): t = 5/4: chart B `[1]`
  3.1 s (6 polys / 4 unknowns); t = 1/3: `[1]` 409 s / 1.7 GB; t = -1/4: `[1]` 71 s; t = 1: `[1]` 71 s (degree 16).
  So the non-structural ratios 5/4, 1/3, -1/4 are NOT exceptional on this (c0, p0); the t-direction is the hard one.
- (ii-b) on the (hh, g0)-PLANE (c0, p0) = (1/6, 1/2), stage 10, 65521, units hh, g0: s1 `[1]` 0.1 s (guard
  16hh+g0); chart nr3 with structural pivots only: killed at 365 s / 1.7 GB (8 unknowns, deg 25); with --allow
  prefer --onez 1: `[1]` in 1.2 s (5 unknowns, deg 22; guards 16hh+g0, a quadratic and a quartic curve in (hh, g0),
  NOT homogeneous: those pivots (nr4, p2 in this order) carry c0, p0 constants, so Observation P is about the
  elimination path, not every possible pivot); chart ni3 `[1]` 0.0 s. => (ii-b) on this plane off
  hh g0 (16hh+g0) Q2 Q4 = 0. G4's derive.sh uses structural-only pivots for (ii-b) (cleaner guards, heavier).
- Chart B on the (hh, g0)-plane, 6th formulation (units hh, g0, prefer, one inverse, chart ni2): 8 polys / 7
  vars, deg 29, guards = six lines hh = t g0: SIGSEGV 2.66 GB (798 s). Chart B in the hh-direction stays with PB/G4.
- (c0, p0)-plane at (hh, g0) = (2, 6) (ratio t = 1/3, a pivot-guard ratio), stage 10, 65521 (generator 438 s): chart B
  `[1]` 39.7 s (19 numeric pivots, 9 polys / 8 vars), (ii-b) s1, chart nr3, chart ni3 `[1]`; no guard.
- (c0, p0)-planes on the other guard loci at g0 = 6 (work/planes_guards.txt; generators ~400 s): hh = 15/2 (t = 5/4)
  and hh = -3/2 (t = -1/4): chart B and all (ii-b) pieces `[1]` (<= 0.6 s); hh = -3/8 (16hh + g0 = 0): chart B `[1]`
  0.0 s; (ii-b): native s1 target killed (2.6 GB / 600 s) but CHART s1 != 0 (deviations scaled by s1) `[1]` 14.4 s,
  then charts nr3, ni3 `[1]`; hh = -3/16 (32hh + g0 = 0): running.
- PB registered (cluster msolve on the hh-line and (hh, g0)-plane chart-B inputs, `cluster/inputs/`); G4G (guard
  loci after G4) written in cluster/README.md, not registered.

## Dead ends

(none yet)

## Next steps (for a fresh agent)

1. Read the cluster outcomes (`swarm/sw jobs M47`): G4 step 2 at 65521 (29626528; outputs out/M47/G4_65521 on the
   cluster: answers for G4_65521_b_s1, _br_chart, _bi_chart, _B_chart and the generator log with the guards), then
   step 2 at 32009 (to be submitted by ORCH for the targets that were [1]); G4G (29631977, guard loci); PB
   (29630885); I11s (29626532), I11c (29626533). Record them in result.md Sec. 4 and theorem.md Sec. 4.
2. If (ii-b) is [1] at both primes: (ii-b) holds at stage 10 for all (h0, g0, p0, l0) off the printed guards (mod p);
   with G4G the loci hh = 0, 16hh + g0 = 0, 32hh + g0 = 0.
3. Chart B for all four parameters: if G4's B_chart gives no answer, the next formulations are (a) block elimination of
   the top deviations with the 3x3 structural determinants of M35's table (avoid pivots of a3..a6, p2), (b) the K7
   route on hh-lines (stage-9 eliminant appended at stage 10; but stage 9 is non-unit on whole lines with pressure,
   see the census), (c) a census over (hh, g0) in F_q^2 with (c0, p0) symbolic from G4's export (each plane ~30 s).
4. Part (i), chart A: second prime 32009 for AXPi6 and for I11 if [1]; chart A only after X37's AX11R.
