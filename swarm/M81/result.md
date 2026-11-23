Last updated 2026-11-23 17:30 by M81 (Claude Opus 5.5)

# M81 result: stage 10 at the certified real points of E_T over h = 1, and along their real arcs (I56)

Lane M81 (measurement), 11-23 15:32-18:05, cores 8-11. Question (`MISSION.md`): at each of the 1127 certified real
points of E_T over h = 1 (fact b86eef18; 434 in D_ell), does stage 10 exclude the jet, and along the real arcs of
E_T(R) through them, how close does stage 10 come to failing? Evidence words of `rules/COMMON.md`. Commands, hashes
and restarts: `RUNS.txt`.

## 0. Answer in brief

1. **Stage 10 excludes all 1127 certified real points of E_T over h = 1** (434 in D_ell, 693 outside), and at every
   one of them **all five informative rows** core[8], core[5], core[9], core[6], core[17] are non-zero with certified
   signs (exact, computer-assisted, relative to M40's engine, M56's Q-model and CORE10: the standard of 13aaadad,
   extended from one point to 1127; CLAIM until refereed). Per point: the referee's E_T certificate rerun (the same
   1127 points, the same D_ell signs), the CORE10 stage-9 point with nr2 = q/2, ni2 = -r/2 found by elimination and
   certified by a parametric Krawczyk over the E_T box's parameters (match at least 106 digits), the rows' signs on the
   Krawczyk box (`points_summary.txt`, `points_table.txt`). A second implementation (mpmath iv, the code of M65's
   referee) agrees at 45 sampled points (internally checked).
2. **Which rows carry the exclusion: all five, everywhere sampled; none is sign-definite.** Every row takes both signs
   on the 434 points in D_ell, all 32 sign patterns occur, and along the arcs every row changes sign many times (843
   resolved net sign changes away from the guard loci); at those zeros the other four rows stay at 1e-8.7 (median) of
   their scale, at least 1e-13.9 (indicative) in the worst case found.
3. **Scale and sizes.** N = max_i |row_i| / f_abs_i (f_abs_i: the sum of the absolute values of row i's terms, M65's
   scale). At the certified points in D_ell: median 1e-9.2, range 1e-16.8 .. 1e-3.5. **N scales like g^2**
   (log10 N = -7.7 + 1.9 log10 |g| across the points, -8.3 + 1.9 log10 |g| along the arcs, slope 2-3 on the stage-9
   cover off E_T): the rows degenerate together at g = 0 (guard g s = 0, boundary of D_ell). This is where every small
   value sits: all certified points with N < 1e-14 have |g| < 0.04; of the 764 kept arc points with float64
   N < 1e-14, 99 % have |g| < 0.04 and all have |g| < 0.18.
4. **Arcs (numerical, float64):** all 434 D_ell starts, 750 half-arcs, 1.06e6 steps, h in [0.002, 29.4], mostly
   truncated (2000 steps, |X| large); minimum of N per half-arc: median 1e-9.8; smallest values at the float64 floor on
   the way to g = 0 (|g| < 0.006, |v| < 0.007); interior minima down to 1e-14.1 in float64 at |g| <= 0.3. No place
   where all five rows come close to zero together was seen away from g s ~ 0.
5. **Item 3: every candidate refined is a certified exclusion.** Thirteen arc points (the smallest interior minima,
   the point furthest below the g^2 trend, three nearby zeros of three rows on one arc, and at 1000 bits the smallest
   minimum of all and one with g, s -> 0) re-certified at h* (dyadic): all five rows non-zero at each; certified N
   down to 1e-17.7 at |g| = 0.002, 1e-15.2 at |g| = 0.037, 1e-10.95 for |g| > 0.5.
6. **By-product, exact: 110 more certified real points of E_T over h = 1, all in D_ell**, found where the arcs cross
   h = 1 at real points that M79's union does not hold; stage 10 excludes each of them with all five rows certified
   (`newpts_summary.txt`). So E_T(R) meets h = 1 in at least 1237 certified points, 544 of them in D_ell, and stage 10
   excludes all 1237.
7. Pending: cluster request ARCS (job 30244094: the arcs through all 1127 starts, no stop at D_ell, 20000 steps).

## 1. Item 1: method

Per real point of M79's union (the referee's selection, |Im| / max(|X|, 1) < 1e-8; `points.py`):

1. **E_T.** The referee's certificate rerun (`swarm/M79/review/ref_et56.py`, the steps of `ref_sample.check_point`:
   M70's back-substitution, float64 Newton, acb Newton at 256 and 400 bits, complex Krawczyk on M65's 56 x 56 system
   'ET' at h = 1, box of relative radius 2^-120): one zero in the box, real (real midpoint, conjugation-symmetric box),
   g and s bounded away from 0, within 1e-6 (scaled) of M79's point. From the box: real balls of g, s and of
   q/2 = -e3_3 - 2hs, -r/2 = -e3_1 (M56's Q-model: u2_200 = -e3_3 - 2 ph ps, u1_200 = e3_1; q = 2 u2_200,
   r = 2 u1_200, read off `swarm/M56/runs/qmodel.pkl`), and the sign of g (g - 4h + 4s) on the box.
2. **CORE10's point.** CORE10 (sha256-pinned, as in `swarm/M65/review/ref_iv_transport.py`) in x = (s1v, s2v, nr2,
   nr3, ni2). The stage-9 point with nr2 = q/2, ni2 = -r/2 (the dictionary of 13aaadad, M40/M63/M70) is found by
   elimination (`c10.py`, `Core.start`): core[0], core[2], core[3] are linear in s2v; with (h, g, s, nr2, ni2) fixed
   (53-bit rationals) two 2 x 2 determinants eliminate s2v and the resultant in nr3 leaves a univariate polynomial in
   s1v (degree 16-34 here); every real root is completed (nr3 from the first determinant, s2v from core[0]) and the
   candidates are ordered by the largest relative residual of all five core rows. The first candidate whose Newton
   limit at 400 bits keeps nr2 = q/2 and ni2 = -r/2 is the point (at 1126 points the first candidate; at 53478 the
   second: two candidates had residual 2e-16 in float64).
3. **Parametric Krawczyk** (arb, `Core.krawczyk_param`): parameter box P = the E_T box's (g, s) balls (h = 1 exact),
   which contains the true parameters; X = the Newton point +- 2^-rho relative, rho tried from 110 down; K(X) inside
   X proves: for every p in P exactly one zero of core[0..4] in X. The match: X's nr2 and ni2 balls overlap the E_T
   balls of q/2 and -r/2, and the midpoints agree to the digits stated below.
4. **The five informative rows** core[8], core[5], core[9], core[6], core[17] (M65; M63's F1..F5 in CORE10, fact
   f306189d, c6e4bc52) evaluated on X x P in ball arithmetic: certified sign where the ball excludes 0.
   **Scale:** f_abs_i = the sum of the absolute values of the terms of row i at the point (M65's scale); the
   normalised row is rho_i = row_i / f_abs_i, and N = max_i |rho_i| (the max-norm of the normalised five-row vector).
   N = 0 would be a stage-10 jet over the point.

Check: at M65's certified point the chain reproduces CORE10's point to 25 digits and the five rows' signs + + - + +
and log10 |rho| -7.45, -8.64, -9.44, -10.92, -10.92 (13aaadad: -7.5, -8.6, -9.4, -10.9, -10.9;
`scratch/test_c10.py`).

## 2. Item 1: results (`points_summary.txt`, per point `points_table.txt`)

- **E_T:** 1127 of 1130 certified, the same 1127 as the referee's (`swarm/M79/scratch/review/cert_real.jsonl`), the
  same D_ell signs (434 +, 693 -). The three others are the referee's three near g = s = 0 (not certified there either).
- **Stage 10 excludes all 1127** (exact, computer-assisted, relative to M40's engine, M56's Q-model and CORE10, the
  standard of 13aaadad; CLAIM until refereed): at every point CORE10's Krawczyk passes, the (nr2, ni2) balls overlap
  (q/2, -r/2) with midpoints equal to at least 106 digits (relative), and **all five rows have certified signs**.
  At 400 bits / box 2^-120 this holds at 1123 points; the four points closest to g = s = 0 (52754, 52979 in D_ell;
  53453, 53478 outside) needed 1000 bits / box 2^-300 (rows there are 1e-15.6 .. 1e-20 of their term scale), where
  all five signs certify (`scratch/points_hp.jsonl`; match 1e-287).
- **Second implementation (internally checked):** steps 3-4 redone in mpmath iv with the code of M65's referee
  (`xcheck_iv.py`, from `swarm/M65/review/ref_iv_transport.py`; shares with `c10.py` only the CORE10 file, the
  25-digit start and the 40-digit parameter midpoints) at 45 points (30 random in D_ell, 10 random outside, seed 8181,
  and the five 400-bit points with the smallest N): Krawczyk PASS at all 45 (34 with X 2^-80, 11 with 2^-65), the five
  signs agree at all 45 (`xcheck_iv.txt`, `xcheck_iv_2.txt`).
- **Which rows carry the exclusion:** all five, at every point; no row is zero at any certified point.
  **No row has a constant sign** on the sample: in D_ell core[8] is + at 192 and - at 242 points, core[5] 237/197,
  core[9] 206/228, core[6] 257/177, core[17] 212/222; **all 32 sign patterns occur** among the 434 points in D_ell
  (and among the 693 outside). So each row vanishes somewhere on E_T(R) ∩ D_ell or on the arcs joining these
  points (the arcs, Sec. 3, show where).
- **Sizes** (log10 N): D_ell median -9.18, range -16.83 .. -3.50; outside D_ell median -8.46, range -16.32 .. -1.99.
  The smallest single row at a point: median 1e-11.6, minimum 1e-19.5 (index 52979, core[9]).
  **N scales like g^2:** a least-squares fit over the D_ell points gives
  log10 N = -7.7 + 1.9 log10 |g| - 0.0 log10 |s| - 0.2 log10 |g - 4 + 4s| (residual standard deviation 1.6 decades);
  by |g|: median log10 N -12.0 for |g| < 0.01 (43 points), -11.1 for 0.01-0.1, -8.8 for 0.1-1, -7.5 for 1-3, -5.9 for
  3-10. Outside D_ell the same (exponent 2.2 for |g|). All points with N < 1e-14 have |g| < 0.04: they sit near g = 0,
  which is the boundary of D_ell and a component of the guard g s = 0. Furthest below the g^2 trend: 46998
  (g = -0.036, s = -1.128; N = 1e-14.6, 4.1 decades below), 52979 (3.4), 18424 (g = -0.56, s = -4.38; 3.3).

## 3. Item 2: the real arcs (numerical, float64; `arcs.py`; summary `arcs_summary.txt`)

**Method.** The curve: M70's 11 x 11 kernel form (M79's evaluator `etfast.py`) in Y = (X, h), X = (e3_1, e3_2, e3_3,
e4_2, e4_4, w0..w3, g, s). Pseudo-arclength continuation from each certified start (polished at h = 1) in both
directions: predictor along the tangent (null vector of the scaled [J_X | F_h]), corrector Newton on F = 0 plus the
hyperplane orthogonal to the tangent, with M79's acceptance rules (tolerance max(1e-9, 2e-15 cond), first update at
most 1e-3, contraction at most 0.1; step grown towards a first update of 1e-4, at most 5 % in the scaled norm). Since h
is not the parameter, turning points in h are passed (the brief's "until a turning point" would have ended about half
of the half-arcs early; they are recorded instead). Along the arc: CORE10's point with nr2 = -e3_3 - 2hs, ni2 = -e3_1
continued by Gauss-Newton on core[0..4] with nr2, ni2 pinned (fallback: the elimination start), and the five rows in
float64 (`c10f.py`; at the certified points float64 gives log10 |rho| to 0.01 down to 1e-14; below about 1e-14 of
f_abs a row is at the float64 noise floor and its sign is not resolved). Stops: the D_ell boundary (the brief), g, s
or h changing sign (or below 1e-7), |Y| > 1e8 or |h| > 1e3, a step below 1e-12 (scaled condition above about 1e9),
2000 steps, return to the start. A start point that an earlier arc passed through at h = 1 is skipped. Rows at every
step for the first 30 arcs, then at every 2nd step; the start points after the first 33 in a random order (seed 81).

**Coverage** (`arcs_summary.txt`; output `scratch/arcs_dell.jsonl`, sha256 in `RUNS.txt`). All 434 D_ell starts:
375 tracked, 59 skipped because an earlier arc had passed through them at h = 1. 750 half-arcs, median 1896 steps
(1.06e6 steps in all), h from 0.0019 to 29.4. Ends: 2000 steps 357, |Y| > 1e8 220, step failure 100, D_ell boundary
62, g, s or h = 0 11. So most half-arcs are truncated (MAXSTEPS, |Y| large), not ended at a natural boundary. The
start points fall into 373 groups of points joined by a tracked arc (largest group 4): E_T(R) ∩ D_ell through these
points consists of many long arcs. Turning points in h (read from the kept points): 694 on 339 of the 750 half-arcs.

**Reliability of the arc rows.** Rows below about 1e-14 of f_abs are at the float64 floor in any case. In addition, from
16:07 on the CORE10 continuation accepted a relative residual of 1e-11 (to save time), and `polish_check.py`
(`polish_check.txt`) shows that this, not the E_T point, limits the arc rows: at two refined points, float64 rows from a
fully converged CORE10 point agree with the certified values (to 0.01-0.07 in log10 down to 1e-15.7), while the arc
records were off by up to 2 decades for rows below 1e-13. A rerun of 60 random arcs with full convergence
(`compare_arcs.txt`; 120 half-arcs on identical paths) reproduces the per-half-arc minima of N exactly (0.00 in log10)
down to 1e-12, within 0.06 in [1e-14, 1e-12) and within 0.54 below 1e-14: the summary statistics stand, but **single arc
values below about 1e-12 are indicative only**; the smallest interior ones were refined (Sec. 4). (`arcs.py` now
converges to the floor by default, `M81_FULLCONV`; the cluster run ARCS uses the strict 16:00 version.) Rows are missing
at 15 % of the sampled steps (CORE10 continuation failed; 79112 steps).

**The minimum of N along the arcs.** Per half-arc minimum: median 1e-9.8, 5 % quantile 1e-14.8, smallest 1e-16.8.
Where it sits (first matching tag): near g s = 0 (min(|g|, |s|) < 0.05) 338, interior 205, |X| large 54, at the arc's
end 49, near a turning point in h 42, |v| small 36, near the D_ell boundary 25, h ~ 0 1. All twelve smallest minima
(1e-16.2 .. 1e-16.8, at the float64 floor) are at |g| < 0.006 with |v| < 0.007, i.e. on the way to g = 0 (and often
s = 0). The interior minima (205): median 1e-8.6, smallest (float64) 1e-14.1 (arc 28086+, (h, g, s) = (2.66, -0.17,
-5.41)), 1e-13.9 (42134-, (0.84, -0.08, -1.67)), 1e-13.3 (22774- and 45912-, the same place (1.284, -0.106, -0.759)),
1e-12.9 (43778+), 1e-12.7 (37525-); all have |g| <= 0.3.

**Why N is smallest there: the g^2 law.** Along the arcs (15499 kept points with |s|, |h| > 0.05),
log10 N = -8.26 + 1.87 log10 |g| (residual standard deviation 1.5 decades); by |g|: median log10 N -13.0 for
|g| < 0.01, -11.6 for 0.01-0.1, -9.1 for 0.1-1, -7.7 for 1-3, -6.8 for 3-10, -5.9 above 10. The same law holds across
the certified points (Sec. 2: exponent 1.9) and on the stage-9 cover itself, off E_T (`gscan.py`, `gscan.txt`: a
stage-9 point continued in g at fixed h = 1, s from index 813 goes from N = 1e-6.2 at g = -5.0 to 1e-11.2 at g = -0.09,
slope 2-3, until the sheet folds). So the five rows degenerate together at g = 0 (a component of the guard g s = 0 and
of the boundary of D_ell) in CORE10's chart, and the small N on E_T(R) is that degeneration, not a closeness of E_T to a
stage-10 jet. The furthest below the trend away from s, h ~ 0 are arcs at |g| = 0.04-0.17 (43539+, 3-4 decades below;
refined, Sec. 4): consistent with a higher order of vanishing on some branches (heuristic). Near v = 0: v = 0 forces
g s = 0 (v = (q + 4hs, -q + (g - 4h)s) sums to g s), so "|v| small" is the same approach to the guard. Near turning
points in h nothing special was seen (42 minima at a turning point, against 339 half-arcs that turn).

**Sign changes.** 28169 raw sign flips of single rows, almost all repeated flips of rows at the float64 floor near
g s = 0; after merging flips within 40 steps, 1511 net sign changes on 431 of the 750 half-arcs; 1255 of them with the
other four rows above the floor, and 843 of those away from g, s, h ~ 0 (core[6] 200, core[9] 178, core[8] 174,
core[17] 160, core[5] 131). **At these 843 zeros of one row, the largest of the other four rows** has median 1e-8.7,
5 % quantile 1e-12.1, minimum 1e-13.9 (arc 42134- near (0.87, -0.080, -1.67), in the indicative range; refined nearby,
Sec. 4). Every row changes sign many times on E_T(R) ∩ D_ell; where one vanishes, the others take over, and no point
where two rows vanish together at a resolved level was seen (the closest: three rows of arc 7900+ within dh = 0.005,
with the other two at 1e-12.4, refined).

**By-product: new real points over h = 1, certified.** The arcs crossed h = 1 213 times: 88 at certified points (66
other than their own start), and 125 at real points of E_T that are not in M79's union (polished residual below
1e-13), 110 of them distinct, all in D_ell. Each was then certified with item 1's chain at h = 1 exactly (`refine.py`
with M81_H1=1: re-track to the crossing, polish on h = 1, the referee's E_T certificate steps, CORE10, rows;
`newpts_summary.txt`): **all 110 are certified real points of E_T over h = 1** (Krawczyk on 'ET', real, g s != 0 on the
box, D_ell sign + certified; pairwise distinct and at scaled (g, s) distance at least 3e-4 from the 1127, so the
boxes are disjoint), and **stage 10 excludes all 110 with all five rows certified** (109 at 400 bits, one near
g = s = 0 at 1000 bits; log10 N from -14.9 to -3.5, median -8.0; 29 sign patterns). Exact, relative to M56's Q-model,
M40's engine and CORE10 (CLAIM until refereed). With b86eef18: E_T(R) meets h = 1 in at least 1237 certified points,
544 in D_ell (rank C = 26 was not certified at the 110; the referee's statement for the 1127 includes it). M79's union
holds only part of the real fibre.

## 4. Item 3: refinement where all five rows are small together (`refine.py`, `scratch/refine.jsonl`)

`refine.py` re-tracks an arc from its certified start to the recorded point, rounds h to a dyadic h* (2^-40),
polishes the kernel-form point on the plane h = h*, and runs item 1's chain at h*: the referee's E_T certificate
steps at h = h* (exact: h* is a dyadic rational), q/2 = -e3_3 - 2h*s, -r/2 = -e3_1, CORE10's point by elimination,
parametric Krawczyk, the five rows on X x P. Results (all at 400 bits, E_T box 2^-120; exact at the point, relative to
M40's engine, M56's Q-model and CORE10; CLAIM until refereed):

| arc point (start, direction) | h* | g | s | log10 rho: core[8], [5], [9], [6], [17] | signs |
|---|---|---|---|---|---|
| 7900+, smallest float64 arc minimum of the first runs | 1.76379892 | -0.2164 | 0.0838 | -12.11 -12.13 -13.11 -12.70 -12.36 | - + - - - |
| 7900+, zero of core[9] | 1.76155026 | -0.2171 | 0.0882 | -11.87 -13.32 -14.66 -12.68 -12.36 | - - - - - |
| 7900+, zero of core[5] | 1.76177646 | -0.2171 | 0.0878 | -11.89 -13.47 -14.00 -12.68 -12.36 | - + - - - |
| 7900+, zero of core[8] | 1.76687761 | -0.2156 | 0.0782 | -13.88 -11.77 -12.77 -12.73 -12.35 | + + - - - |
| 6183-, interior minimum | 1.44828437 | -0.5062 | -0.9772 | -10.98 -11.73 -11.92 -13.57 -14.96 | + - + - - |
| 4233+, interior minimum (3.5 below the g-trend) | 1.22657346 | -2.4250 | -1.0723 | -10.98 -10.95 -11.76 -12.06 -12.23 | + + + + + |
| 38868-, end of the computed arc | 1.74665910 | -0.0604 | -1.0346 | -13.50 -14.10 -15.69 -16.01 -17.12 | - + - + + |
| 38868-, along core[17]'s small stretch | 1.76001989 | -0.1206 | -1.0763 | -12.62 -13.48 -14.57 -15.69 -16.59 | - + + - + |
| 28086+, smallest interior minimum (float64 1e-14.05) | 2.66203786 | -0.1734 | -5.4079 | -13.28 -14.06 -15.70 -15.90 -17.13 | - + + - + |
| 42134-, second interior minimum (float64 1e-13.91) | 0.84442374 | -0.0823 | -1.6673 | -12.92 -13.91 -15.05 -16.55 -17.88 | - + - + - |
| 43539+, furthest below the g-trend (4.3 decades) | 1.61282274 | -0.0368 | -1.0814 | -15.35 -15.23 -16.02 -16.68 -17.56 | + - + - - |
| 47336+, smallest float64 minimum of all (1e-16.77), 1000 bits | 0.81714949 | -0.00165 | -1.5866 | -16.16 -16.60 -17.57 -18.14 -19.82 | - - - + - |
| 51626+, minimum with g, s -> 0 (s = -3.4e-5), 1000 bits | 1.07788368 | -0.00219 | -0.0000342 | -18.21 -17.74 -20.45 -18.64 -17.77 | - - + + - |

All thirteen: E_T certified at h* (D_ell sign + on the box), CORE10 Krawczyk PASS, match at least 107 digits, all five
signs certified (`refine.txt`; the last two at 1000 bits, E_T box 2^-300).

So every place where the arcs came closest away from the guard band (the smallest interior minima, the point furthest
below the g^2 trend, and the three nearby zeros of core[9], core[5], core[8] on arc 7900+) is a certified exclusion with
all five rows non-zero. Outside the band |g| < 0.005 the smallest certified N on an arc is 1e-15.2 (43539+, at |g| =
0.037); with |g| > 0.5 it is 1e-10.95 (4233+). Where the float64 arc values were above 1e-12 they equal the certified
ones to 0.05; below, the certified values are the ones to use. Inside the band |g| < 0.005 (still g s != 0, still in
(i)'s scope) the two refined minima, the smallest of all and one with s -> 0 as well, are certified exclusions with all
rows at 1e-16 .. 1e-20.5 of their scale: there the rows are tiny because of the g^2 law, and still all non-zero. The
other band minima (N 1e-15 .. 1e-16.8 in float64) were not refined.

## 5. What failed, limits, not done

- 400-bit E_T boxes were too wide at the four points closest to g = s = 0 (rows 1e-15.6 .. 1e-20 of f_abs): redone at
  1000 bits, box 2^-300 (all five signs certified there).
- The elimination start ranks candidates by their float64 residual; at 53478 two candidates had residual 2e-16 and the
  first was the wrong sheet (Newton drifted to ni2 = 0.05 instead of 1.33). Fixed: candidates are tried in order until
  the 400-bit Newton limit keeps nr2 = q/2 and ni2 = -r/2 (to 2^-133 relative).
- Arcs are numerical (float64, uncertified continuation). Rows below about 1e-14 of f_abs are at the float64 noise
  floor: one row can flip sign several times within a few steps there; the summary merges flips of one row within 40
  steps (an odd cluster = one net sign change, an even one = noise). The CORE10 float64 continuation fails on some
  stretches (relative residual above 1e-11; elimination restarts at most every 10, from 16:31 every 50 steps): those
  steps have no rows (15 % of the sampled steps).
- The tangent's h-component flips sign on stretches where h is nearly constant, so the tracker's own turning-point
  record over-counts; turning points are read from the h-sequence of the kept points (every 25th step) instead.
- Local arcs: all 434 D_ell starts, but at most 2000 steps per direction and a stop at the D_ell boundary (the brief);
  357 of the 750 half-arcs end at MAXSTEPS and 220 at |X| > 1e8 (kernel coordinates), 100 at a step failure (scaled
  condition above about 1e9): the arcs are pieces, not whole components. The arcs from the 693 points outside D_ell
  were not followed locally (cluster request ARCS). The run was restarted three times for speed (`RUNS.txt`), so the
  first 30 arcs have rows at every step and a strict CORE10 residual (1e-12), the rest every 2nd step and 1e-11.
- Not done: interval continuation along the arcs (a certified tube would make "N > 0 on the arc" exact); a second
  engine for the arcs' rows (the float64 rows were compared with the 400-bit ones at the certified points only).

## 6. Unfinished runs and pending cluster requests

- Local arcs (`arcs.py`, D_ell starts): finished (all 434 starts tracked or skipped as covered), but most half-arcs
  were cut at 2000 steps or |X| > 1e8; resumable with the command in `RUNS.txt`. No local run is going.
- Cluster request **M81/ARCS** (`cluster/README.md`; job 30244094, submitted 16:03, checkout 12a32a9, i.e. the 16:00
  version of `arcs.py`: rows at every step, elimination at every failed continuation; same method, slower): the arcs
  through all 1127 starts, no stop at the D_ell boundary (crossings recorded), at most 20000 steps per direction.
  Output `out/M81/ARCS/arcs_all_sd0.jsonl`, to be copied into `swarm/M81/scratch/cl/`; summary:
  `swarm/sw run M81 swarm/M81/summarize_arcs.py swarm/M81/scratch/cl/arcs_all_sd0.jsonl`. Nothing waits on it.

## 7. Next steps

1. When ARCS is in (1 min): summarize it; `refine.py` at its smallest interior minima and at sign changes with the
   smallest Nother (30 s each, `M81_ROWEVERY=1000000` so that the re-tracking skips the rows). The arcs from points
   outside D_ell that enter D_ell are new pieces of E_T(R) ∩ D_ell.
2. More real points over h = 1: the 110 found here came from 750 truncated half-arcs; the cluster arcs (longer, and
   from the 693 starts outside D_ell) will cross h = 1 more often: certify their new crossings the same way
   (`refine.py` with M81_H1=1, 5 s a point; `newpts_args.txt` shows the input format).
3. Certified arcs: interval continuation of the pair (E_T point, CORE10 point) along h with the five rows' signs on each
   box would make "stage 10 excludes every point of this arc" exact on stretches where one row keeps its sign; at a
   row's zero another row must be certified on the same box. Cost: of order 1e3 boxes per arc at 5 s each (cluster).
4. Stage 10 at the complex points of E_T: the elimination start works over C as well (`c10.Core.start` with complex
   roots kept); a complex version of the parametric Krawczyk (acb) would give stage 10 at the 5240 points the referee
   certified, and numerically at all 183889 (seconds each; cluster). Over C this tests (i) itself (E_T is the container
   over C), beyond the real sample.
5. The g^2 law (Sec. 2, 3): expand CORE10's five rows on the stage-9 cover in g at g = 0 (symbolically, or by
   continuation with pseudo-arclength through the cover's folds; `gscan.py` stops at the first fold) to see whether
   they vanish to order 2; then normalise by g^2 for a scale-free measure of closeness.
6. Second engine over R: M63's F1..F5 (fact f306189d) via M40's engine at a real jet (M73's `t1_points.py` is mod p
   only): an arb port would cross-check the CORE10 rows by the jet functionals.

## 8. What this says about the structure (graded)

- (exact on the sample, CLAIM until refereed) Over h = 1, stage 10 excludes every certified real point of E_T, inside
  and outside D_ell, and at every point all five informative rows are non-zero: the stage-10 obstruction is not carried
  by one row; it is "full" at these points (the generic expectation for five functions at a point of a curve).
- (exact signs, sample) No row is sign-definite on E_T(R) ∩ {h = 1} ∩ D_ell, and all 32 sign patterns occur: there is
  no positivity mechanism of the kind K66 looked for, row by row. Each row vanishes on E_T(R); along the arcs (numerical)
  the zeros of different rows are separated: at the 843 resolved zeros away from the guard band the other four rows
  have median 1e-8.7 and 5 % quantile 1e-12.1 of their scale (smallest 1e-13.9, indicative).
- (numerical, heuristic reading) N scales like g^2, across the certified points, along the arcs, and on the stage-9
  cover itself (`gscan.py`): the five rows degenerate at g = 0 in CORE10's chart. The smallest N sit near g = 0 and
  near h s -> 0 at arc ends, which is structural (the guard loci), not a closeness of E_T to a stage-10 jet. Relative to
  the g^2 trend the most anomalous points are 3-4 decades below it, and every one of them that was refined is a
  certified exclusion.
- (numerical; the new points exact) E_T(R) is a large real curve: in D_ell the arcs through the sampled points are long,
  few of them meet a second sampled point at h = 1, and they cross h = 1 at 110 certified real points that M79's union
  does not hold (one new point per 7 half-arcs of at most 2000 steps): the real fibre over h = 1 in D_ell is larger
  than 544, by an unknown amount.

## 9. New ideas and unexplained observations

- Idea: the elimination start (with nr2, ni2 fixed, core[0], core[2], core[3] are linear in s2v; one resultant of
  degree 16-42 in s1v) is a direct, cheap transport from M40's jets to CORE10's points (0.2 s), with no fibre solve
  (M65 needed msolve's fibre, 164 s, and Newton from 72 starts). Reusable for any E_T point, real or complex.
- Idea: normalise the rows by g^2 (or by their median over the stage-9 fibre at the same parameters) for a scale-free
  "closeness to failure".
- Unexplained: the order-2 vanishing of the five rows at g = 0 (exponent 1.9-2.2 in every fit).
- Unexplained: on arc 7900+ near (h, g, s) = (1.762-1.767, -0.217, 0.08) three rows (core[9], core[5], core[8]) change
  sign within dh = 0.005 while core[6], core[17] stay near 1e-12.5 of their scale: a near-triple zero on E_T(R) in
  D_ell (all five certified non-zero at the four refined points there).
- Unexplained: why a few points far from the guards are 3-4 decades below the g^2 trend (46998, 18424; arcs 4233+,
  6183-).

## 10. Files (all in `swarm/M81/`)

- Scripts: `points.py` (item 1), `c10.py` (CORE10: elimination start, Newton, parametric Krawczyk, rows; arb),
  `c10f.py` (float64 rows), `arcs.py` (item 2), `refine.py` (item 3), `xcheck_iv.py` (second implementation, mpmath
  iv), `gscan.py` (rows near g = 0 on the stage-9 cover), `polish_check.py` (what limits the arc rows),
  `compare_arcs.py`, `make_starts.py`, `summarize_points.py`, `table_points.py`, `summarize_arcs.py`,
  `table_refine.py`, `summarize_newpts.py`; `cluster/arcs_node.sh`, `cluster/README.md`.
- Logs and data in git: `points_summary.txt`, `points_table.txt` (per point: g, s, signs, the five log10 |rho|),
  `starts.json` (the 1127 starts with M79's kernel-form point and CORE10's point), `xcheck_iv.txt`, `xcheck_iv_2.txt`,
  `arcs_summary.txt`, `compare_arcs.txt`, `refine.txt`, `gscan.txt`, `polish_check.txt`, `newpts_args.txt`,
  `newpts_summary.txt` (the 110 new certified points, per point), `RUNS.txt` (commands, restarts, sha256 of the
  scratch outputs).
- Scratch (git-ignored, regenerable): `scratch/points.jsonl`, `scratch/points_hp.jsonl`, `scratch/arcs_dell.jsonl`,
  `scratch/arcs_check.jsonl`, `scratch/refine.jsonl`, `scratch/newpts*.jsonl`, run logs.

## 11. Candidate entries (for the orchestrator)

- Fact (strengthens b86eef18's count): "E_T(R) meets h = 1 in at least 1237 certified points, 544 in D_ell (M79,
  M81)": the 110 new points of Sec. 3 (exact, Krawczyk on 'ET' at h = 1, the referee's code; rank C not certified at
  them). CLAIM until refereed.
- Fact (side result, next to 13aaadad and b86eef18): "Stage 10 excludes the 1237 certified real E_T jets over h = 1
  (M81)": at each of the 1127 certified real points of E_T over h = 1 (b86eef18; 434 in D_ell) and the 110 new ones
  (all in D_ell), the CORE10 stage-9
  point with nr2 = q/2, ni2 = -r/2 exists (parametric Krawczyk with the E_T box's parameters; match >= 106 digits) and
  all five informative rows core[8], core[5], core[9], core[6], core[17] are non-zero (certified signs). Evidence:
  exact (computer-assisted), relative to M40's engine, M56's Q-model and CORE10, the standard of 13aaadad; second
  implementation (mpmath iv, the M65 referee's code) at 45 points. CLAIM until refereed. Notes: no row is
  sign-definite on the sample (all 32 sign patterns in D_ell); N scales like g^2; the arcs (numerical) and the thirteen
  refined arc points (exact at the points) in `result.md` Sec. 3-4. Uses: 13aaadad's chain, b86eef18, 902f1626's
  certificate code, CORE10 [73a41666], python-flint [e6534b44].
- Knowledge (methods): the transport from an M40/M56 jet to CORE10's point by elimination (Sec. 9, first idea): 0.2 s
  instead of a fibre solve; and "float64 resolves CORE10's rows to about 1e-14 of their term scale; below that use
  arb" (Sec. 5).
- IDEAS: I56 tried by M81 (answered for the sample: all excluded, all five rows; arcs numerical, partial); new
  unexplained observation: the order-2 vanishing of the five rows at g = 0 (U-type), and the near-triple zero on arc
  7900+.
