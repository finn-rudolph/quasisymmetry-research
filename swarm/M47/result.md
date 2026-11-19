Last updated 2026-11-19 05:50 by M47 (Claude Opus 5.5)

# M47 result: (AX_p) with symbolic parameters ((ii-b) and chart B of (ii-a), stage 10; (i) on lines)

**Status (draft, in progress; final version at the end of the lane).** Statements are about the stage-10 (resp.
stage-11 for (i)) conditions of M35's engine at an axis-type point with pressure (M35 `theorem.md` Sec. 5), s0 = 0
for (ii); "[1]" = unit ideal mod the stated prime (msolve; CLAIM level, rules/COMMON.md). Coordinates
hh = h0 + (p0 + l0)/2, c0 = p0 + l0 (`theorem.md` Sec. 1); base point (hh, g0, c0, p0) = (13/12, 6, 1/6, 1/2) =
M35's slice (h0, g0, p0, l0) = (1, 6, 1/2, -1/3).

## 1. Results with evidence levels

| # | Statement | Domain | Level | Where |
|---|---|---|---|---|
| 1 | (ii-b) at stage 10 (s1, then charts nr3, ni3) | base slice; c0-line; p0-line; the whole (c0, p0)-plane at (hh, g0) = (13/12, 6) | CLAIM, 65521 (Singular agrees on the slice) | NOTES Done |
| 2 | (ii-b) at stage 10 | M35's p0-line in (h0, g0, p0, l0) off 16hh+g0, hh, 32hh+g0 (charts 0.1 s; native nr3 42 s) | CLAIM, 65521 | NOTES Done |
| 3 | chart B of (ii-a) at stage 10: nr2 = 0 => ni2 = 0 | base slice; c0-line; p0-line; the whole (c0, p0)-plane at (13/12, 6), no guard | CLAIM, 65521; Singular (raw system) agrees on the slice and the p0-line | NOTES Done |
| 4 | chart B at stage 10 | hh-line (g0, c0, p0) = (6, 1/6, 1/2): all 101 points of F_101 (census; stage 9 fails at 100 of 101) | CLAIM mod 101, F_101-points only | NOTES Done |
| 5 | chart B at stage 10, vacuum limit (c0 = p0 = 0, all tails 0) | hh-line at g0 = 6, off hh = 0 and t = hh/g0 in {5/4, 1/3, -1/4} | CLAIM, 65521 (agrees with X37's vacuum result) | NOTES Done |
| 6 | (i) at stage 11: no jet with s0 = -35/12 | slice (13/12, 6, 1/6, 1/2) (on 16hh + g0 + 8 s0 = 0; M35's AXPi6) | CLAIM, 65521 (cluster 29626534) | NOTES Done |
| 7 | Observation P: pivots depend on (hh, g0) only | stage 8 all four symbolic; stage 10 lines and planes | exact mod p (computation) | theorem.md Sec. 3 |

## 2. Methods

`theorem.md` Sec. 1-3 (coordinates; Lemma C (charts); Lemma E (elimination); Observation P). Tools: `pgen.py`
(generation, cache, charts, elimination, msolve inputs), `pcross2.py` (engine in the new coordinates; `selftest_hc.py`),
`interp.py` (symbolic export by interpolation; validated), `sing.py` (Singular leg), `census.py`, `wcheck.py`;
cluster scripts `cluster/` (G4: four-parameter export and solves; G4G: guard loci; I11: part (i) at stage 11; PB).

## 3. Failures and their scope

- Chart B in the original coordinates on M35's p0-line: degree 27, msolve > 300 s / 2 GB; any-pivot elimination
  gives 22 non-structural guards. Cause: hh and c0 move with p0. In the new coordinates the p0-line takes 0.2 s.
- Chart B on the (hh, g0)-plane and on the hh-line (pressure): not decided below 3 GB in five formulations (ratio
  t = hh/g0; units hh, g0; X37's b-variables with chart b1; kept a_n; one combined inverse): reduced systems of degree
  24-45 crash at 2.5-2.65 GB after 6-11 min. The vacuum limit of the same line takes 4 s; the pressure tails p1, l1
  and the hh-dependent pivots of a3..a6, p2 make the difference. Sent to the cluster (PB).
- Stage 9 does not decide chart B with pressure (non-unit at 100 of 101 points of an hh-line mod 101).

## 4. Pending (cluster)

- G4 (29626527 / 29626529 arrays, 29626528 solve): four-parameter stage-10 export by interpolation (both primes),
  then (ii-b) and chart B for ALL parameters. G4G (guard loci) after it.
- I11 (29626532 I11s: (i) on the s0-line in chart form; 29626533 I11c: (i) on the c0-line at s0 = 3/2).
- PB (29630885): chart B on the hh-line and (hh, g0)-plane with 128 GB.
