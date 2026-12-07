Last updated 2026-12-06 by the brief writer of M149 (Claude Opus 5.5)

# Dictionary for `N_periodic.md`

**Graph fact.** No graph fact states (P) itself. It sits between two proved facts:
- (N) [2f15dd88] follows from (P) by the endgame alone. A closed elliptic axis gives, after |B| = 1 on the axis, real
  data with w_0 = 4 omega != 0 real and h_F < 0, kappa > 0 everywhere, and every level holding (M147
  `composition.tex`, Propositions "field" and "box"; M24 Lemma N and [9307579c]). t = 1/kappa^2 and q = the Frenet
  quadrupole are geometric, hence L-periodic and analytic. The rows of `rows_q.txt` are the raw rows themselves
  (sectioned, see below), so they hold on the whole axis, at zeros of Q too; (S) item 1 is (L2). By (P), t and q are
  constant, so kappa and tau = omega t - 2 Im q are constant; a closed curve with constant kappa, tau has tau = 0
  (M147 Sec. 5), and the Riccati identity (M147 Sec. 3; the pointwise form of (LM) [4e61c220]) gives h_F = x^2 +
  omega^2 t^2 > 0.
- (P) follows from (R5) for real solutions at h_F != 0 [38754102] (proved through (T) at h_F != 0 [a282cf5c],
  [c398917b], [90f798f4]): on an interval with q != 0, (S) is the chart system (statement, last paragraph), which is
  levels <= 5 there (levels <= 4: M126 Prop. 7.1 [7f4c1a9f]; level 5: X73's rank lemma [d5aef20e]); so the data are
  Killing, i.e. constant, on that interval, hence everywhere by analyticity. If q == 0, [8af2d63b] (real data,
  level 4) gives t constant.
So (P) is true; the point of the statement is a proof that uses the periodicity and bypasses (T).

**Form chosen.** The frame-quotient state of a closed axis, periodic in arclength, with the closure of the curve in
R^3 dropped (only the periodicity of (t, q) is kept): stronger than (N), still true. "Non-stationary" is "t, q not
both constant". Only h_F < 0 (the elliptic case; (N) needs no more); real data only. The system is written in the
q-form, which is regular at zeros of Q, where the chart of M146's package (`statements/invariant_curves_surfaces.md`)
breaks down; the chart form is stated as the equivalent form where q != 0.

**Conventions, mapped to M126 / M147 / X88.** Bishop frame, K, g, Q and bars as in M147 (C1)-(C3).
- t = 1/(K Kb) = 1/kappa^2; q = c = Q Kb/K = Q~ = (chi_nn + i chi_nm)/2 (Frenet quadrupole, M147 (C5));
  q_j = Q^(j) Kb/K, qb_j = Qb^(j) K/Kb, so q_j = c r_j, qb_j = d s_j in X88's jets (r_j = Q^(j)/Q).
- delta = K gb - Kb g = w_0/(2i) = -2 i omega, omega = w_0/4 (M147 Sec. 3); a = g/K = kappa'/kappa + i tau + 2q;
  Im a = omega t, i.e. tau = omega t - 2 Im q; sigma = delta t + 2(q - qb) = -2 i tau, so q_{j+1} = q_j' + 2 i tau q_j.
- a = q + qb - delta t/2 - t'/(2t) is X88's Dt = t(2(c+d-a) - delta t) solved for a; (S) item 1 is X88's Da.
- Rows: `C3` is the raw level-3 row (X64 `polys/C3.txt`), `W11` the level-4 row W11/i, `R0_Xi` = 6 H03 = Xi_4 - h_FFF,
  `R1_W12 .. R7_H40` the seven level-5 rows (W rows divided by i), all as X88 `raw.py` sections them at K = 1 (a row
  of frame charge m divided by K^m); `export_q.py` writes each jet factor t c r_j back as t q_j. The chart rows R0..R7
  are M146's (`swarm/M146/attach/rows/`, byte copies in `swarm/M149/attach/rows/`, same sha256).
- Real structure: complex conjugation acts as the involution iota: q_j <-> qb_j (c <-> d, u <-> v, e -> -e),
  a -> a + delta t, delta -> -delta, t and the 13 constants fixed.

**Checks** (all exact; scripts and transcripts in `swarm/M149/brief/`, run through `swarm/sw run M149`).
- `check_real.sing` (via `run_sing.py`; `check_real.txt`), symbolic in all constants: iota(D x) = D(iota x) for the
  seven chart coordinates; iota maps the chart rows to rows: R0 -> R0, R5 -> R5, R1 -> -t R2, R3 -> t^4 R7,
  R4 -> t^2 R6 (and back); in the q-form C3 -> C3, W11 -> -W11 and the same for R1..R7. The q-form R0 (the raw
  6 H03/K^3) is real only modulo C3, W11 and their derivatives: checked at chart points in `check_q.py`.
- `check_q.py` (`check_q.txt`) with the lane-facing loaders only: q-form derivation = chart derivation on C3, W11
  (both 0 on the chart) and on R0..R7 at random chart points; known solutions: at three random real Killing
  (stationary) points with h_F < 0 (helices with tau^2 > 4|q|^2), h_F = 4|q|^2 - tau^2, hFF, lFF, hFFF solved from
  C3, W11, R0 come out real, and the realified level-5 system has a real solution (rank 3 = augmented rank 3).
- `pivots.py` (`pivots.txt`): C3 = 16 t^-1 c d ((r2 + s2)/2 - A) for arbitrary r2, s2, and, given C3,
  W11 = 32 c d (D eta - D_e): the chart form is (S) solved at the pivots c d != 0.
- `qform.py` self-check (in the attached directory): at random chart points C3 = W11 = 0 and the q-form R0..R7
  equal the chart rows.
- The chart files are M146's, checked there against the X88 referee's independent engine (exact, symbolic;
  `swarm/M146/brief/check_own.txt`). The level-5 source rows are confirmed by an independent engine only at seven
  sample points (X73 REVIEW v0); M145 is certifying them.
