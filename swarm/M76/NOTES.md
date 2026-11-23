Last updated 2026-11-23 09:42 by M76 (Claude Opus 5.5)

# M76 notes

Status (09:42): STOPPED after result.md. Part A DONE (five lines exact, footing qexp's J alone). Part B: chart exact
OFF A FINITE SET F of points (theorem.md Sec. 5, Theorem B; eight pivot orders); F explicit but not located (mod p:
~30 F_p-points per U_m, Prop. 1 at all). Not refereed. Summary and next steps: result.md.

## Route taken (and why)

Brief's option (a) (exact pairwise resultants of bivariate content factors) is avoided. A2 is linearised too: the
Macaulay rows A2^k * row_i (k = 0..K) of N(tau, A2) are vectors over Q[tau] indexed by (A2-power, Y-key). K77's
Lemma then works over Q[tau] (one parameter): a fraction-free elimination over Z[tau] ending in e_(0,u_m) gives
c(tau) e_um in the Q[tau, A2]-row module of N, c = product of univariate content factors. Two irreducible
polynomials over Q with a common root are associates, so the common exceptional tau of several eliminations are the
roots of the factors common to all of them (exact set intersection of FLINT-normalised factors; no resultants).
Several K may be combined (each elimination is a valid certificate).
- `m76lib.py` (loaders: X41's line reduction; qexp's raw J on a line), `mac_test.py` (mod p: smallest K),
  `minors_p.py` (mod p: gcd of maximal minors' dets), `uelim.py` (exact univariate elimination, one target),
  `uelim2.py` (several targets, staged zero normals; for the raw J), `rootcheck.py` (exact: Macaulay membership over
  Q(tau0) via the regular representation of Q[tau]/(f), flint fmpq_mat ranks).

## Done: the five lines (exact; footing qexp's J via the replay below)

K needed (mod p, random tau0): 2 on g/h = -16, -8, 2, 8; 1 on h0 = 0. Eliminations: seeds 0-3 (and 101, 102 on
g_m16), each 1-3 s (random-among-all pivots: 30-60 s, more factors). Logs: `scratch/uelim_lines.log` and the
g_m16 run; committed copies `runs/uelim_g_m16_K2.txt`, `runs/uelim_lines_K2.txt`, `runs/rootcheck_lines.txt`.
| line | K | common factors over all eliminations (all u) | root check (rootcheck.py, exact) |
| g=-16h | 2 | 19 tau^2 + 3 | rank 95 = generic, all e_u in row space |
| g=-8h | 2 | 80 tau^2 - 1, 1408 tau^2 - 1, 11 tau^2 + 3 | all pass (rank 96) |
| g=2h | 2 | 28t^2-1, 2t^2+3, 18t^2+1, t^2+3, 2t^2+1, 10t^2-1 (s2v: five of them) | all pass (rank 108) |
| g=8h | 2 | 928 tau^2 - 1 | pass (rank 95) |
| h=0 | 1, 2 | K=1: one factor of degree 60; K=2: 3t-1, 3t+1, 5t^2-3; none common to both K | K=2 roots pass (rank 91) |
So on each of the five punctured lines, at every tau0 != 0 and every A2, every u_m is in the row space of N:
Prop. 1 (M75) gives no kernel with v_s0 = 0 at any background (on h0 = 0: kernel = span of the tail).
mod p cross-check (internal, different method): g_m16, gcd of three 95x95 minors' dets trivial off tau = 0.

## Part B results so far (09:10)

- M75's two common cylinders, EXACT (relative to qexp's J and X41's chart reduction, ACCEPTED): line r = -4 (z the
  parameter; `m76lib.load_chart_line`) and curve z = 18 r^2 - 30 r + 16 (r the parameter; `load_chart_curve`), each
  with A2-Macaulay K = 2, seeds 0-3 (`runs/uelim_cylinders.txt`). Common non-unit factors: line: z - 424; curve:
  r + 4 (the point (-4, 424) again), 25r - 28, r - 1, r - 4, 5r - 4, 90r^4 - 1691r^3 + 3144r^2 - 1216r - 768. All
  decided by rootcheck.py (`runs/rootcheck_cylinders.txt`): every e_U in the row space (rank 96; 95 at r = 4).
  So at every chart point of the two cylinders and every background: no kernel with v_s0 = 0.

## Part B: Theorem B (09:23)

`chart2_elim.py 2 <seeds>` ((r, z) parameters, A2-Macaulay K = 2, per-row factor sets), seeds 0-3 (2-3 min each):
every final row e_U; factors common to all four, for every U_m: r - 3, 7r + z - 24, 18r^2 - 30r - z + 16 only
(`runs/chart2_common.txt`). All three decided exactly by the one-parameter method (r = 3: z - 88, 7z - 177 pass;
z = 24 - 7r: 9 non-unit factors pass; the cylinder: see above). Off them the multipliers have no common factor, so
the exceptional set F of the chart is finite. Not done: locating F (resultants of factor pairs of degree <= 90).
- F mod 65521 (`fmeasure.py U1`, `runs/fmeasure_U1_s0-3.txt`, CLAIM): candidate r-polynomial degree 5234, 133
  F_p-rational roots, 237 F_p-points of F found, Prop. 1 holds at all 237. F is large; exact location impractical.
- Extra chart lines decided exactly (z parameter, K = 2): r = 1, 4, 5, 40, -6; 16 rational candidate points all
  pass (`runs/uelim_chartlines.txt`, `runs/rootcheck_chartlines.txt`). Algebraic r-lines (chartalg:) stopped
  after 10 min on the first (unfinished, not needed).
- Singular mod p on chart lines r = 5/7, -11/3, 13, 1/9, -29/5: unit ideal (`runs/sing_quot_chartlines.txt`).
- Seeds 4-7 done: the same three common factors with all eight orders (`runs/chart2_common_s0-7.txt`). F mod p
  with eight orders (U1): candidate r-degree 46, 30 F_p-points (17 on r = 1, 3 on r = -4), Prop. 1 at all
  (`runs/fmeasure_U1_s0-7.txt`). Lines r = 4/5 and 20/3 decided exactly (`runs/*chartlines2.txt`).

## Footing (done 09:07)

`replay.py`: X41's five line reductions replayed from qexp's raw J with own code (pivot sequence from X41's files):
every pivot a unit c tau^k, every pivot row and the residual row sets equal X41's (`runs/replay.txt`, 2 s/line).
The raw-J K77 runs (`uelim2.py raw:<line>`, `raw_all.sh`) are a third derivation left UNFINISHED: stage 2 clean,
stage 1 keeps a structural degree-130 common factor for some targets (K = 5, 6); not needed after the replay.

## Dead ends

(none)

## Partial and unfinished runs (state at 09:42)

- Second engine (Singular, `sing_quot.py`): quotient(Mac_K, gen(target)) mod 65521 and 65519 is a pure power of tau
  on all five lines at K = 2, every target (`runs/sing_quot_modp.txt`, 0.2-0.5 s); h0 = 0 at K = 1: degree 66 with
  non-tau factors (matches the K = 1 degree-60 factor). CLAIM-level. Over Q the same run stopped at 600 s (1 GB):
  unfinished.
- Footing on qexp's raw J (`raw_all.sh`, `uelim2.py`, `combine.py`): stage 1 at the mod-p minimal K (5; 9 on g = 2h;
  4 on h0 = 0) leaves, on g/h = -16 and -8, a few quadratics/quartics and ONE factor of degree 130 common to seeds
  0-3. Singular mod p shows why: at K = 5 the intrinsic quotient generator has degree 138-139 (structural for K = 5),
  at K = 6 it is t^8-t^9. So stage 1 is rerun at K + 1 and combined with K (as on h0 = 0 in the reduced system).
  Stage 2 (6 high normals, K = 1, stage-1 columns deleted): instant, every target e_u, NO common factor on -16, -8.
  Seed 101 (random among all rows) on raw stage 1 stopped by me after 6 CPU-min (too slow; not needed).
- Part B (chart), r the only parameter: `chart_elim.py 6 3 0` (1428 Macaulay rows over Z[r]) stopped by me at
  15 CPU-min / 2.15 GB, still in phase 1 (UNFINISHED; needs a C-level elimination or the cluster, >= 8 GB);
  Singular quotient of the same module mod 65521 (`sing_quot_chart.py 6 3 65521 900`): NO ANSWER at 900 s (1 GB).
- Part B, (r, z) parameters with A2 linearised (K = 2, 153 rows): `chart2_elim.py` (fmpz_mpoly, per-row factor
  sets), 2-3 min per seed; seeds 0-7 all end in e_U (see Theorem B above). Loaders for exceptional curves/lines:
  `load_chart_line` (rational r0), `load_chart_line_alg` (algebraic r0, regular representation; checked against
  the rational loader at r = 3; slow: 306 rows), `load_chart_curve` (z = polynomial in r), `load_chart_curve_rat`
  (z = P(r)/Q(r)), `load_chart_curve_quad` (c2 z^2 + c1 z + c0 = 0; points over c2 = 0 not covered).

## Next steps (09:40)

result.md final (Sec. 4 there: close the chart via the r-only elimination in C/cluster, or more orders + targeted
exact resultants). Lane stops at the budget (10:56) or earlier when the docs are synced.
