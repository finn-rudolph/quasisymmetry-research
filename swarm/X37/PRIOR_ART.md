Last updated 2026-11-18 21:25 by the prior-art checker of X37 (Claude Opus 5.5)

# X37 prior-art check: formulation benchmarks for (AX)(ii-a) and (i)

Checks run for this note (cores 16-19, <= 2 GB, scratch copies, mod 65521, one prime): Astra's pivots in M31's
exports; M25's `par_pt.py` on the line (1, 6, s0); M27's `ax9_post.py --g0 6` + msolve target nr2; msolve `-S` on toys.

## Closest earlier attempts

- **(i), lines.** M25's line variables (`swarm/M25/par_pt.py --a0 0`): s-line at (3, 5) `[1]`, 191 s / 650 MB
  (M25 `result.md`). **Rerun today on (1, 6, s0), stage 10: `[1]`** (guards s0, s0 + 2; generator 68 s; 20 conditions
  of 212-2164 terms in 5 unknowns; msolve 132 s on 2 threads, peak 651 MB, max F4 degree 12, largest matrix 25638 x
  39111). The same line elsewhere: M27 adapted form killed at 3.1 GB / 311 s (M27 NOTES 15:05), without elimination
  2.4 GB / 217 s (11:55); M31's core (`core_line.py`) killed at 2.85 GB / 550 s (M31 NOTES 09:50). Two parameters in
  M25's variables ((g0, s0), h0 = 3): generator > 3 GB at stage 10 (M25 NOTES 03:52); three (cluster AX): F4 degree 21
  after 24 h.
- **(ii-a), lines.** M27 `ax9_post.py --g0 6` (guards h0, 8h0 + g0, 16h0 + g0; 28 conditions <= 3300 terms, 10 vars):
  targets nr2, s1, nr3, nr2 with `-m 3000 -u 20 -l 44`: all killed at 2.8-3.1 GB after 112-244 s (M27 NOTES 14:55,
  15:45). Reproduced today: generator 200 s, 28 conditions <= 3302 terms (degree <= 25); target nr2 killed at 2.0 GB
  after 507 s (2 threads; last F4 step in degree 13, largest matrix 3.2e5 x 5.0e5). M25's variables (M27 `ax2_par.py
  --h0 sym --g0 5 --s0 0`): generator 40 min, 26 conditions <= 3038 terms, guard h0 only; msolve > 3 GB after 177 s
  (M27 NOTES 11:35, 11:55). M31 at h0 = 0, stage 9, pivots in Q[g0, nr2] (nearest to Astra's chart r2 != 0): killed at
  2.86 GB / 249 s. Cluster: AXP2b (8h0 + g0 = 0) nr2 `[1]` in 7 h 42 min / 172 GB (65521), 5 h 58 min (32009), then ni2
  `[1]` in < 1 s with nr2, nr3 appended; AXP2h (h0 = 0): no answer in 7 h 47 min per target at 380 GB; H9 (h0 = 0,
  stage 9): OOM at 128 GB.
- **Other knobs.** K19(2) / M31 `theorem.md` Sec. 6: a more eliminated core raises degrees. Weights ({1..4}^5) only as
  a properness test (M31). X35's toric change was on X30's mode-2 system (34 min / 24 GB -> 132 s / < 4 GB), never on
  (AX). Fable's panel probes (F4; unrecorded scratch, M31 core form, 100-280 s): stage 11, weights v -> v^w, F4SAT,
  gauge nr2 = 1: no gain; F4SAT on g0 = 6 in degree 19 at 2 GB after 100 s. M35 `ax1.py --pelim 1 --plast 1` +
  `msolve -e` give eliminants on lines (K19(4)); lane M41 (this round) runs the same lines eliminated to the parameter.

## What is new

- **Astra's pivots are present as stated** (checked in `iia_L10.json`, `i3_L10.json`; each row linear in the solved
  unknown): with b_j = s_j + (j+1) ni_{j+1}/2 fixed, the ni_{j+1}-coefficient of `D[j-1,0,1]` is g, -3g^2, -12g^2,
  -120g^2, -720g^3, 5040g^3 ((i), with a_{j+1} + ni_{j+1} fixed: same powers of g); the a_j-coefficient of `T[j-3,0,3]`
  is -48 g nr2, -384 g nr2, 1920 g nr2, 23040 g^2 nr2; of `T[j,1,0]` at nr2 = 0: 8 b1, -96 g b1, -384 g^2 b1,
  3840 g^2 b1. So (ii-a) can be eliminated with g != 0 alone: no guard loci h0 = 0, 8h0 + g0 = 0 (ax9_post solves ni2
  with pivot 16h0 + 2g0). New.
- The (i)/(ii-a) asymmetry is not about variables: M25's variables finish (i) lines and fail on (ii-a) lines. (ii-a)
  must saturate away the 5-dimensional symmetric component (a2..a6 free; Fable approach 4). Chart r2 != 0 is AXP2's
  target nr2 with four of those five directions solved (pivot g nr2): that is the real hypothesis. Chart r2 = 0 is
  AXP2b's append step. M27 saw the linearity in a_j (NOTES 15:45) but did not use it.
- For (i) there is no chart: the a_j-pivots are g (c1 h s - c2 g s - c3 s^2 + c4 nr2), four different linear forms.
- No controlled benchmark (same machine, caps, `-v 2` logs) exists; every number above is a single run.

## Expected failure mode

The cost is in the parameter dependence (Fable F1: a slice is `[1]` in F4 degree <= 10); the 338-sheet stage-9 cover
with full Galois group (F2) is unchanged by any change of unknowns, and pre-eliminating a3..a6 with pivot g nr2 raises
degrees (K19(2)). So on g0 = 6 every variant is likely killed at 3 GB within minutes, as all eight recorded local (ii-a)
line attempts were; a factor-10 rule against killed baselines then cannot be evaluated. Second: if E_10 meets a
benchmark line (K7), no `[1]` exists for any variant.

## Cheapest decisive first test (about 1 h)

Astra's chart r2 != 0 against `ax9_post.py` target nr2 on the line 8h0 + g0 = 0 (cost 172 GB / 7.7 h and answer `[1]`
known from AXP2b), then on g0 = 6; same caps (30 min, 3 GB), `msolve -v 2`. A `[1]` within 3 GB on 8h0 + g0 = 0 is a
> 50x gain over a completed run: push the chart. Otherwise compare matrix sizes at equal F4 degree; less than 10x
smaller: stop the chart variant.

## Recommendation

**Launch with the changes below.** For (i) the line benchmark is already answered (M25's variables); the open targets
are (ii-a) lines and the two-parameter systems of both parts.

## Corrections to the brief

1. (i) baseline: replace M31's `core_line.py` (killed) by M25's `par_pt.py`, which decides (1, 6, s0) locally (`[1]`,
   132 s, 651 MB, one prime). Benchmark (i) on a two-parameter plane (h0 fixed), where M25's generator fails.
2. A factor 10 against killed runs is undefined: use completed references (AXP2b's line, M25's (i) line), otherwise the
   F4 degree trajectory and matrix sizes at equal degree ("highest F4 degree" alone is set by the input degrees, up to
   25-30 here, and reached in the first steps).
3. Astra's charts do not exist for (i) (four pivot forms). Run chart r2 = 0 after chart r2 != 0, with nr2 appended
   (AXP2b's step), not as a separate benchmark; "appending decided targets" is no variant for a first target.
4. Dilation grading is a mere rescaling on lines with g0 (or h0 and g0) fixed: benchmark it only on two-parameter
   systems or lines g0 = c h0; X35-type monomial changes that involve the line parameter are a separate variant.
5. msolve 0.11 `-S` refuses 65521 and 32003 ("prime field of too low characteristic"); it works at 1073741827 and
   2147483629 (also through `qslib.msolve.run_msolve(..., extra_args=['-S'])`, answer parsed). Results then hold at two
   ~2^30 primes; calibrate on a known slice first. Fable's probe on g0 = 6 already showed no gain.
6. First test at h0 = 0: the hardest line known (AXP2h, H9, M31's local runs); 15 minutes there cannot discriminate.
   Do 8h0 + g0 = 0 and g0 = 6 first, h0 = 0 last and at stage 9 (slices decide there).
7. M25's variables on (ii-a) lines are a known failure (g0 = 5, M27 NOTES 11:55): a baseline, not a hope. Coordinate the
   lines with M41 (same objects; its eliminants say whether a `[1]` can exist on a line at all).
8. `swarm/M31/runs/iia_L10.json`, `i3_L10.json` are untracked (3.8 / 11.8 MB): regenerate with `qexp.py` (9 s / 30 s).
9. An exact Q certificate on a two-parameter chart is unrealistic (Fable F3; K23); at most on one line.
