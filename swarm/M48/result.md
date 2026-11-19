Last updated 2026-11-19 05:50 by M48 (Claude Opus 5.5)

# M48 result: (AX0)(i) at stage 10 (round 8, time-boxed)

Lane brief: `MISSION.md` (corrected by `PRIOR_ART.md`). Statement, reductions and evidence in detail: `theorem.md`.
Lab notebook: `NOTES.md`. The first part of the lane was run by a Fable agent (to 04:55), the rest by Opus.

## Status

(AX0)(i) at stage 10 (a simple zero of W on the stellarator-symmetry line, g_1 != 0, forces s = 0):
- **decided on the lines s = 1 and s = 2 (h, g_1 symbolic) mod two primes (65521, 65519)**: CLAIM;
- **decided on the guard locus h = 0 ((s, g_1) symbolic) mod two primes**: CLAIM;
- **for all (h, s, g_1) with h s g_1 != 0: OPEN locally**; one symbolic cluster job (C10SYM) is running at 65521;
  census evidence (CLAIM, K54 reading) finds no exceptional (h, s) at CENSUS_PRIMES;
- stage 9 is not enough (an exceptional curve of (h, s); positive controls reproduce it).

## Results

| # | statement | evidence | files |
|---|---|---|---|
| 1 | Formulation: g_1 promoted to a parameter (k3v2 removed with constant pivot 4); top-down elimination (M43's order) with pivots = constants x monomials in (h, s, g1): stage-10 core with (h, s, g1) ALL symbolic = 17 equations in k3v1, k3v3, k4v4, degrees 13-37, built in 85-100 s, 130 MB | exact mod p (construction); reductions proved (`theorem.md` Lemmas 1-5) | `j48.py`, `core.py`, `runs/core10_sym_p65521.json` |
| 2 | The core is invariant under (h, s, g1, k3v1) -> -(h, s, g1, k3v1); it has no scaling symmetry | exact mod 65521 and 65519 (all 17 equations) | `symtest.py`, `whom.py` |
| 3 | Line s = 1: no stage-10 jet with h g1 != 0 | CLAIM, two primes (charts Q = 0 / Q != 0: `[1]` in 12 s / 721 s at 65521, 14 s / 1288 s at 65519); Singular agrees on chart Q = 0 | `runs/line10_s1_p65521*`, `runs/l10s1_*`, `runs/line10_hsym_s1_p65519.*` |
| 4 | Line s = 2: the same | CLAIM, two primes (`[1]` in 15 s / 885 s at 65521, 15 s / 703 s at 65519) | `runs/line10_hsym_s2_p6552{1,19}.*` |
| 5 | h = 0, (s, g1) symbolic: no stage-10 jet with s g1 != 0 | CLAIM, two primes (native `[1]` 119 s / 163 s, 386 MB) | `runs/h0_10_native*.txt` |
| 6 | Second engine (model A, M35's pcross) at stage 10 on slices (2, 1), (3, 2), (0, 1) mod 65521 and (91, 1) mod 101: unit, by msolve AND Singular; at stage 9 the point (91, 1) gives vdim 1 in both | CLAIM (K40 cross-check) | `runs/adA_*`, `solvefile.py` |
| 7 | Census: every (h, s) in (F_p^*)^2 at CENSUS_PRIMES (s <= (p-1)/2 by #2), g1 over the closure: no stage-10 jet; 15 stage-10 lines (s = 1, 2, 3; p = 101..113): no hit | CLAIM (census; K54 reading: no exceptional curve; a finite orbit escapes with probability about 0.6^n) | `runs/plane_core10_sym_p*.txt`, `runs/hunt10.txt` |
| 8 | Positive controls at stage 9 (same pipeline): the exceptional curve is found on every line tested (s = 1, 2, 3 mod 101, 103) and on 13 of 16 rows of the plane mod 101; (91, 1) mod 101 has one jet with g1 = -1/8 | CLAIM | `runs/hunt9.txt`, `runs/plane_core9_sym_p101.txt`, `runs/t9_91_1_p101.json` |
| 9 | Chart Q = 0 with g1 eliminated through Q = 0 (Lemma 5): line s = 1 `[1]` in 7 s (agrees with #3); symbolic (h, s): no answer in 1750 s / 1.4 GB (F4 degree 16) | CLAIM / not decided | `chartB_sub.py`, `runs/c10_Bsub_p65521.txt` |

## What failed or is open

- The full (h, s, g1) statement is out of reach locally (3 GB, 4 cores): chart Q = 0 reached F4 degree 18 in 3.5 min
  (636 MB) before it was stopped; chart Q != 0 takes 12-21 min and 2 GB already on a line. Hence C10SYM.
- Chart A (k3v1 substituted on Q != 0) is worse than chart AN on a line (dense, degrees 23-51; no answer in 900 s).
- Singular cannot do chart AN of a line or the whole h = 0 core in 1200 s (one thread); its legs are on chart B and on
  slices.
- Second prime 32003: chart B `[1]`, but chart AN with exact linear algebra (-l 2) runs 3-4x slower; I killed it at
  F4 degree 16 after misreading its block-buffered log as a stall (corrected in `NOTES.md`). 65519 (with -l 44) used
  instead.
- Not done: the line h = 1 (brief's third line; two lines were enough for the gate), a lift to Q.

## Pending

- Cluster C10SYM (`cluster/README.md`): charts B and AN of the symbolic core at 65521 (jobs 29629335, 29629338, 32
  cores, 380 GB, 24 h), then the same at 65519 for the `[1]` targets. Both `[1]` at both primes = (AX0)(i) at stage
  10 for all (h, s, g1) with h s g1 != 0 (CLAIM); with result 5 this covers h = 0 too. A non-unit basis gives the
  exceptional parameters (K7: then stage 11 there; any such point lies on the stage-9 curve).
