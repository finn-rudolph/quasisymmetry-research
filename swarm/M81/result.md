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

## 4. Item 3: refinement where all five rows are small together

(in progress)
