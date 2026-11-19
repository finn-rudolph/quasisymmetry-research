Last updated 2026-11-19 07:05 by M48 (Claude Opus 5.5)

# M48 result: (AX0)(i) at stage 10 (round 8, time-boxed)

Lane brief: `MISSION.md` (corrected by `PRIOR_ART.md`). Statement, reductions (proved) and evidence: `theorem.md`.
Lab notebook: `NOTES.md`. A Fable agent ran the lane to about 04:55; Opus continued it from there.

## Status

(AX0)(i) at stage 10 says that a simple zero of W on the stellarator-symmetry line (g_1 != 0) forces s = 0.
- **Decided on the lines s = 1, s = 2 and h = 1 mod two primes (65521, 65519)**: CLAIM.
- **Decided on the guard locus h = 0, with (s, g_1) symbolic, mod two primes**: CLAIM.
- **All (h, s, g_1) with h s g_1 != 0: open.** It cannot be done locally. The one symbolic cluster job, C10SYM, is
  running at 65521 (jobs 29629335 and 29629338).
  - Census evidence (CLAIM, K54 reading): no F_p-rational exceptional (h, s) at p = 101, 103, 107, 109, 113. That is
    27924 points, all unit.
- Stage 9 is not enough: its exceptional set is a curve in (h, s). The positive controls reproduce it.

## Results

| # | statement | evidence | files |
|---|---|---|---|
| 1 | g_1 is promoted to a parameter (k3v2 removed by the constant pivot 4). Top-down elimination (M43's order) uses pivots that are constants times monomials in (h, s, g1). Result: the stage-10 core with (h, s, g1) all symbolic, 17 equations in k3v1, k3v3, k4v4, degrees 13-37, built in 85-100 s with 130 MB | exact mod p (construction); reductions proved (`theorem.md` Lemmas 1-5) | `j48.py`, `core.py`, `runs/core10_sym_p65521.json` |
| 2 | The core is invariant under (h, s, g1, k3v1) -> -(h, s, g1, k3v1). It has no scaling symmetry | exact mod 65521 and 65519, all 17 equations | `symtest.py`, `whom.py` |
| 3 | Line s = 1: no stage-10 jet with h g1 != 0 | CLAIM, two primes. Chart Q = 0 / chart Q != 0: `[1]` in 12 s / 721 s at 65521 and 14 s / 1288 s at 65519. Singular agrees on chart Q = 0 | `runs/line10_s1_p65521*`, `runs/l10s1_*`, `runs/line10_hsym_s1_p65519.*` |
| 4 | Line s = 2: same statement | CLAIM, two primes. `[1]` in 15 s / 885 s at 65521 and 15 s / 703 s at 65519 | `runs/line10_hsym_s2_p6552{1,19}.*` |
| 5 | Line h = 1, (s, g1) symbolic: no jet with s g1 != 0 | CLAIM, two primes. Symbolic core at h = 1: `[1]` in 1.5 s / 33 s at 65521 and 2 s / 30 s at 65519 | `runs/c10s_h1_*.txt` |
| 6 | Guard locus h = 0, (s, g1) symbolic: no stage-10 jet with s g1 != 0 | CLAIM, two primes. Native `[1]` in 119 s / 163 s, 386 MB | `runs/h0_10_native*.txt` |
| 7 | Second engine (model A, M35's pcross) at stage 10 on the slices (2, 1), (3, 2), (0, 1) mod 65521 and (91, 1) mod 101: unit by msolve AND by Singular. At stage 9, (91, 1) gives vdim 1 in both solvers | CLAIM (K40 cross-check on one slice per decided statement) | `runs/adA_*`, `solvefile.py` |
| 8 | Census: at p = 101, 103, 107, 109, 113, every (h, s) in (F_p^*)^2 (s <= (p-1)/2 by #2), g1 over the closure, has no stage-10 jet: 27924 msolve runs, all unit. 15 stage-10 lines (s = 1, 2, 3; p = 101..113, 1584 slices): no hit | CLAIM (census, K54 reading: no exceptional curve; one finite Galois orbit escapes 5 primes with probability about 8 %) | `runs/plane_core10_sym_p*.txt`, `runs/census10_planes.txt`, `runs/hunt10.txt` |
| 9 | Positive controls at stage 9, same pipeline: the exceptional curve shows up on every line tested (s = 1, 2, 3 mod 101 and 103) and on 11 of 16 plane rows mod 101 (14 points), matching the line hits. (91, 1) mod 101 has one jet, with g1 = -1/8 | CLAIM | `runs/hunt9.txt`, `runs/plane_core9_sym_p101.txt`, `runs/t9_91_1_p101.json` |
| 10 | Chart Q = 0 with g1 eliminated through Q = 0 (Lemma 5): line s = 1 `[1]` in 7 s, agreeing with #3. Symbolic (h, s): no answer in 1750 s / 1.4 GB (F4 degree 16) | CLAIM / not decided | `chartB_sub.py`, `runs/c10_Bsub_p65521.txt` |

## What failed or is open

- The full (h, s, g1) statement is out of reach locally (3 GB, 4 cores).
  - Chart Q = 0, with Q appended: F4 reached degree 18 in 3.5 min (636 MB), stopped.
  - Chart Q = 0, with g1 eliminated: F4 degree 16, no answer in 29 min.
  - Chart Q != 0 already takes 12-21 min and 2 GB on one s-line.
- Chart A (k3v1 substituted on Q != 0) is worse than chart AN on a line: dense, degrees 23-51, no answer in 900 s.
- A line core built with h = 1 fixed before the elimination keeps 5 unknowns, and its chart AN did not finish in
  1700 s. The symbolic core specialised at h = 1 is the right form (#5).
- Singular (one thread) did not finish within 1200 s on chart AN of a line or on the whole h = 0 core. Its legs are on
  chart B and on slices.
- Second prime 32003:
  - Chart B is `[1]`.
  - Chart AN with exact linear algebra (-l 2) runs 3-4x slower than with -l 44. I killed it at F4 degree 16 after
    misreading its block-buffered log as a stall (corrected in `NOTES.md`).
  - 65519, where -l 44 is available, is used as the second prime instead.
- Not done: a lift to Q (out of scope).

## Pending and suggested next step

- **Cluster C10SYM** (`cluster/README.md`):
  - Step 1: charts B and AN of the symbolic core at 65521 (jobs 29629335 and 29629338; 32 cores, 380 GB, 24 h).
  - Step 2: the `[1]` targets again at 65519.
  - Both targets `[1]` at both primes gives (AX0)(i) at stage 10 for all (h, s, g1) with h s g1 != 0 (CLAIM). With #6
    this also covers h = 0.
  - A non-unit basis gives the exceptional parameters (K7). Stage 11 is then needed there; any such point lies on the
    stage-9 curve.
- **Suggested next step if C10SYM times out.** The cost sits in h: h-lines take 35 s, s-lines 12-21 min. Two ways to
  use this:
  - Decide the core over F_p(h), for example with Singular over the coefficient field (p, h), or by interpolating an
    eliminant in h from h-lines. The finitely many bad h values are then each one h-line.
  - An h-line census: every h in F_p, with (s, g1) over the closure. It is stronger than the plane census, because s
    is no longer restricted to F_p.
