Last updated 2026-11-23 16:16 by M81 (Claude Opus 5.5)

# M81 result: stage 10 at the certified real points of E_T over h = 1, and along their real arcs (I56)

Lane M81 (measurement), 11-23 15:32-18:05, cores 8-11. Question (`MISSION.md`): at each of the 1127 certified real
points of E_T over h = 1 (fact b86eef18; 434 in D_ell), does stage 10 exclude the jet, and along the real arcs of
E_T(R) through them, how close does stage 10 come to failing? Evidence words of `rules/COMMON.md`. Commands, hashes
and restarts: `RUNS.txt`.

## 0. Answer in brief

(DRAFT: item 2 and 3 numbers filled at the end)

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

## 3. Item 2: the real arcs (numerical, float64; `arcs.py`, `summarize_arcs.py`)

(in progress)

## 4. Item 3: refinement where all five rows are small together (`refine.py`, `scratch/refine.jsonl`)

`refine.py` re-tracks an arc from its certified start to the recorded point, rounds h to a dyadic h* (2^-40),
polishes the kernel-form point on the plane h = h*, and runs item 1's chain at h*: the referee's E_T certificate
steps at h = h* (exact: h* is a dyadic rational), q/2 = -e3_3 - 2h*s, -r/2 = -e3_1, CORE10's point by elimination,
parametric Krawczyk, the five rows on X x P. Results (all at 400 bits, E_T box 2^-120; exact at the point, relative to
M40's engine, M56's Q-model and CORE10; CLAIM until refereed):

(REFINE TABLE)

So every place where the arcs came closest (the smallest arc minima, and the three nearby zeros of core[9], core[5],
core[8] on arc 7900+) is a certified exclusion with all five rows non-zero, and the certified values equal the
float64 values to 0.01 in log10. Nothing on the arcs needed deciding beyond that: no point with all five rows below
the float64 noise floor (1e-14 of f_abs) was seen away from the arc ends at h s -> 0.

## 5. What failed, limits, not done

- 400-bit E_T boxes were too wide at the four points closest to g = s = 0 (rows 1e-15.6 .. 1e-20 of f_abs): redone at
  1000 bits, box 2^-300 (all five signs certified there).
- The elimination start ranks candidates by their float64 residual; at 53478 two candidates had residual 2e-16 and the
  first was the wrong sheet (Newton drifted to ni2 = 0.05 instead of 1.33). Fixed: candidates are tried in order until
  the 400-bit Newton limit keeps nr2 = q/2 and ni2 = -r/2 (to 2^-133 relative).
- Arcs are numerical (float64, uncertified continuation). Rows below about 1e-14 of f_abs are at the float64 noise
  floor: one row can flip sign several times within a few steps there; the summary merges flips of one row within 40
  steps (an odd cluster = one net sign change, an even one = noise). The CORE10 float64 continuation fails on some
  stretches (relative residual above 1e-11; elimination restarts at most every 10 steps): those steps have no rows.
- The tangent's h-component flips sign on stretches where h is nearly constant, so the tracker's own turning-point
  record over-counts; turning points are read from the h-sequence of the kept points (every 25th step) instead.
- Local arcs: a random subset of the 434 D_ell starts (the order shuffled, seed 81), at most 2000 steps per
  direction, stop at the D_ell boundary as the brief says; many half-arcs end at MAXSTEPS or at |X| > 1e8 (kernel
  coordinates), a few at a step failure (scaled condition above about 1e9). The arcs from the 693 points outside
  D_ell were not followed locally (cluster request ARCS).
- Not done: interval continuation along the arcs (a certified tube would make "N > 0 on the arc" exact); a second
  engine for the arcs' rows (the float64 rows were compared with the 400-bit ones at the certified points only).

## 6. Unfinished runs and pending cluster requests

- Local arcs (`arcs.py`, D_ell starts): (LOCAL ARCS STATE). Resumable with the command in `RUNS.txt` (finished start
  points are skipped).
- Cluster request **M81/ARCS** (`cluster/README.md`; job 30244094, submitted 16:03, checkout 12a32a9, i.e. the 16:00
  version of `arcs.py`: rows at every step, elimination at every failed continuation; same method, slower): the arcs
  through all 1127 starts, no stop at the D_ell boundary (crossings recorded), at most 20000 steps per direction.
  Output `out/M81/ARCS/arcs_all_sd0.jsonl`, to be copied into `swarm/M81/scratch/cl/`; summary:
  `swarm/sw run M81 swarm/M81/summarize_arcs.py swarm/M81/scratch/cl/arcs_all_sd0.jsonl`. Nothing waits on it.

## 7. Next steps

1. When ARCS is in (1 min): summarize it; `refine.py` at its smallest interior minima and at sign changes with the
   smallest Nother (30 s each, `M81_ROWEVERY=1000000` so that the re-tracking skips the rows). The arcs from points
   outside D_ell that enter D_ell are new pieces of E_T(R) ∩ D_ell.
2. New real points over h = 1: the arcs cross h = 1 at real points of E_T that are not in M79's union (Sec. 3). Store
   the polished crossing point in `arcs.py` (one line), certify them with `points.py` (3.5 s a point): more certified
   real points of E_T in D_ell, with stage 10 at each.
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
  the zeros of different rows are separated, and at every zero the other four rows stay at least about 1e-12 of their
  scale.
- (numerical, heuristic reading) N scales like g^2, across the certified points, along the arcs, and on the stage-9
  cover itself (`gscan.py`): the five rows degenerate at g = 0 in CORE10's chart. The smallest N sit near g = 0 and
  near h s -> 0 at arc ends, which is structural (the guard loci), not a closeness of E_T to a stage-10 jet. Relative to
  the g^2 trend the most anomalous points are 3-4 decades below it, and every one of them that was refined is a
  certified exclusion.
- (numerical) E_T(R) is a large real curve: in D_ell the arcs through the sampled points are long, few of them meet a
  second sampled point at h = 1, and they cross h = 1 at real points that M79's union does not hold.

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
  iv), `gscan.py` (rows near g = 0 on the stage-9 cover), `make_starts.py`, `summarize_points.py`,
  `table_points.py`, `summarize_arcs.py`; `cluster/arcs_node.sh`, `cluster/README.md`.
- Logs and data in git: `points_summary.txt`, `points_table.txt` (per point: g, s, signs, the five log10 |rho|),
  `starts.json` (the 1127 starts with M79's kernel-form point and CORE10's point), `xcheck_iv.txt`, `xcheck_iv_2.txt`,
  `arcs_summary.txt`, `refine.txt`, `gscan.txt`, `RUNS.txt` (commands, restarts, sha256 of the scratch outputs).
- Scratch (git-ignored, regenerable): `scratch/points.jsonl`, `scratch/points_hp.jsonl`, `scratch/arcs_dell.jsonl`,
  `scratch/refine.jsonl`, run logs.
