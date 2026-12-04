STATUS 10:49 | now: END, result.md written | since last: seed 13: 30 complex Z_4^sigma points, none reaches Z_5^sigma (best floor 1.76e-6 is a stationary local minimum, lane/floor5.py); final census 91 distinct Z_4^sigma points up to conjugation (6 real), ninth equation scaled >= 8.6e-6 at all | next: none (lane done)
# M140 notes

## Engine (08:50)
- `lane/series_engine.py`: complex128, batched float version of X73's `rank_test.py` (same inputs: X64's r4_exact.json,
  X73's res_L45.json; same definitions of M (4x4 W-system with frozen derivative, solved over the series ring) and L
  (H22 with h_FFF := Xi_4(x(s)))). D^j Phi = j! [s^j] Phi(s).
- Controls (`lane/test_engine.py`, internally checked, numerical ~1e-12): level-4 rows vanish at s^0 with
  h_FFF = Xi_4; all seven level-5 rows vanish at s^0 with (M, L) (X73's compatibility lemma) to 1e-15 relative;
  U(1) invariance 1e-15; Xi_4, M, L real on real data.
- `lane/zj.py`: Z_J equations on the real elliptic chart, 14 real unknowns (frame K = Kb > 0, w_0 = 6,
  hF = -exp(z7)); min-norm Gauss-Newton with forward-difference Jacobians; `lane/run_zj.py` staged driver.

## First observations (08:52)
- J = 2 (seed 0): 5 real non-Killing points, D^2 k of both signs (-0.19, -6.65, +5.2, +4.3, +0.76).
- J = 3 (seed 0): the one converged point lies on the symmetric stratum (Re g = Re Q = Im Q1 = J = 0,
  omega_G = l_FG = 0): Fix x symmetric constants, where k, Xi_4, L are even and Dk, D^3 k, D Xi_4, ... vanish
  automatically. Count: Fix has dim 3 at fixed w_0, plus 5 symmetric constants = 8; about 2 real conditions per
  order there, so Z_J on the symmetric stratum has expected dim 8 - 2J (6, 4, 2, 0 for J = 1..4), above the
  generic count 13 - 4J (9, 5, 1, -3). The brief's count misses this excess component; at J = 4 it is expected
  finite, at J = 5 empty: that is M136's stratification (R5_sigma).

## Early test (08:55): both signs at J = 3
- `lane/run_zj.py 64 1 3 60` (`lane/runs/zj_seed1.json`): staged from 64 random starts. J = 1: 64/64 converged, D^2 k
  +37/-27. J = 2: 36/64, +14/-22. J = 3: 2/36, D^2 k = -17.289 and +1.388, both non-symmetric (sym distance ~0.5),
  |Da| = 1.9, 3.5 (guard fine), hF = -0.63, -1.69 (elliptic), mixed parts D^j M(A,A,B) ~1e-11 relative (X75's
  decomposition confirmed numerically), scaled residual 6e-15, 1e-15. Numerical (float64), internally checked.
- D^2 k formula checked (`lane/check_d2k.py`, 1e-14): at Dk = 0, D^2 k / k = 2h_F - a^2 - b^2 - 4(b-a)(c-d)
  - 4(c-d)^2 - 2(cu + dv); on real data with a = alpha + i beta, Dk = 0 gives alpha = 2 Re c and
  D^2 k / k = 2h_F + 2 beta^2 - 16 beta Im c - 8 (Re c)^2 + 16 (Im c)^2 - 4 Re(c u) (corrected 09:20;
  checked against the engine at the symmetric Z_4 point: 0.717 k = 4.5426). u is the only state variable not fixed by
  level 2; the level-5 conditions do not force a sign on Re(c u) through order 3.

## 08:55-09:00
- 40-digit refinement (`lane/series_mp.py`, the same engine in mpmath; `lane/refine_mp.py`;
  `lane/runs/refine_seed1_J3.txt`, `lane/runs/zj_seed1_mp_J3.json`): both Z_3 points converge geometrically to
  scaled residual 1e-27; D^2 k = -17.2888890380142 and +1.38806082044333; float points move by 4e-12; smallest
  singular value of the scaled 13 x 14 Jacobian 1e-4, 5e-5 (regular points of a real curve). Numerical (1e-20).
- Continuation (`lane/trace.py`, `lane/runs/trace_seed1_*.txt`, 200 steps each way): D^2 k keeps its sign on
  each traced arc ([-30.3, -8.3] and [0.75, 2.8]); the arcs run off to large |z| (constants grow).
- Symmetric stratum (`lane/zsym.py`, `lane/runs/zsym_seed2.txt`): J = 1, 2, 3: both signs (48/16, 32/14, 25/14);
  J = 4 (square, 8 x 8): one real point from 39 starts, D^2 k = +4.54, hF = -0.087, |Da| = 0.2; J = 5: none.
- Generic Z_4 along the traced Z_3 arcs (`lane/z4_generic.py`, `lane/runs/z4_generic.txt`): of the four order-4
  functions only D^4 Xi_4 changes sign (twice) on 400 arc points; the largest scaled one never drops below 1.9e-2.
  Consistent with the count (generic Z_4 empty).

## Dimension reformulation (09:00; argument, internally checked, heuristic only in the counts)
Signs are not needed. Let gamma be a closed real non-Killing level-5 orbit on the guarded chart, fixed constants.
Its Zariski closure S (fixed-w_0, fixed-constant quotient) has dim >= 2 (dim 1 = algebraic = Killing [c398917b]).
D^j Phi = 0 on gamma, hence on S (rational, Zariski dense). Dk is regular on S and not identically 0 (else Killing,
[90f798f4]); it vanishes at the max of k on gamma, so {Dk = 0} cap S is a nonempty hypersurface of S, dim >= 1, and
it lies in Z_J for every J. Its component through a real critical point p is not inside the equilibria (p moves) and,
if Da(p) != 0, not inside the unguarded locus. So:
  (D_J) dim_C (Z_J minus (Killing u {Da Db = 0})) <= 0, constants free (14 complex unknowns),
implies no closed real non-Killing level-5 orbit on the chart having a critical point of k with Da != 0. Uniform in
the constants: an exceptional constant point carrying S would give a positive-dimensional piece of Z_J. Reality and
closedness enter only through the existence of a critical point. Counts: generic stratum 13 - 4J (-3 at J = 4),
symmetric stratum 8 - (1,4,5,8,...) (0 at J = 4): (D_4) is the first expected order; the margin is zero on the
symmetric stratum. Dk-free sibling: S in Z'_J = {D Phi = ... = D^J Phi = 0}, so (D'_J) dim Z'_J off Killing <= 1
would give (T) at all constants; Z'_J has expected dim 14 - 4J (-2 at J = 4), margin 3.
Both are eliminations in 14 unknowns (not started, per the brief). A numerical probe is cheap: Newton for points of
Z'_4, Z'_5 over C from random starts; a convergent point would sit on an excess component (exceptional constants).

## 09:05
- Symmetric Z_4 point refined (`lane/refine_sym_mp.py`, `lane/runs/zsym_seed2_mp.json`): scaled residual 1.6e-25,
  D^2 k = +4.54264919852295, hF = -0.0867220349861, |Da| = 0.1996; 8 x 8 scaled Jacobian singular values 2.3 .. 7.2e-4
  (isolated regular point); the order-5 equation Im D^5 M(A,A,A), scaled by its gradient: 1.35e-3 (not a Z_5 point).
- Ends of the traced Z_3 arcs (`lane/runs/zj_seed1_trace*.json`): three of four run to large constants
  (l_FF, l_GG ~ 40); the fourth (from the D^2 k > 0 point) enters the symmetric stratum Z_3^sigma (an excess
  component of dim 3 there, so the 13 x 14 Jacobian drops rank and the trace is not a curve trace past that point).
- Generic Z_4 least squares from 20 arc points (plain Gauss-Newton, 80 iterations): no zero; scaled residual floors
  3.8e-5 (one start, possibly unconverged), then 1.8e-3 .. 7e-2. Rerun with backtracking: `lane/z4_ls.py`.

## Uniform statements, constants free (09:15; argument internally checked, counts heuristic)
Z'_J = {D Phi = ... = D^J Phi = 0} on the guarded chart, w_0 = 6, seven constants free (14 unknowns).
- Z'_inf (all orders) is X-invariant on the guard and is the union of the level-5 orbits. The chain Z'_J stabilizes.
- (E_J): Z'_J empty. Then the tower-order-(J-1) level-5 ideal is the unit ideal on the guarded chart (constants
  free), so (SI) holds with V = 0 (q (Dk)^2 = q (Dk)^2 * 1), and every real level-5 solution with W, Q != 0 on an arc
  is Killing ((R5) on the chart; X73: every moving orbit has a guarded subarc). (E_4) is FALSE: the real symmetric
  Z_4 point lies in Z'_4. (E_5) is the first expected (generic 14 - 20, symmetric 8 - 9).
- (D'_J): dim Z'_J <= 1 implies (T) at all constants (a closure S has dim >= 2 and lies in Z'_J). Expected from J = 4.
- (D_J): dim Z_J <= 0 implies (N) on the chart (closed axes with a critical point of k where Da != 0).
- Positivity in (SI) matters only if complex non-Killing level-5 orbits exist at some constants; then the
  identity must separate them from real recurrent ones.
- Complex probe seed 1 (`lane/zc.py 32 1 5`, `lane/runs/zc_seed1.txt`): Z'_1 22/32, Z'_2 10/22, Z'_3 3/10 points;
  Z'_4 and Z'_5 least squares from those 3: no zero (Z'_5 floors 8e-5 .. 4e-4). Too few to mean much.

## 09:35
- `lane/runs/zj_seed5.txt` (128 starts): J = 1 126/128, J = 2 77/126 (+35 -42), J = 3 13/77: non-symmetric D^2 k
  +4.555, +6.278, -2.109, -12.970, -10.070, -10.754; symmetric +6.91, +10.06, +5.79, +12.29, -1.64, -0.85, -0.61.
  So both signs on many generic Z_3 points (8 in all), not only on the two first ones.
- `lane/runs/zsym_seed3.txt` (200 starts): J = 1..3 both signs (155/45, 101/56, 75/46); J = 4: 2 of 121: D^2 k =
  +4.54265 (the seed-2 point again) and +23.9734 (k = 8.86, hF = -0.188, lGG = -48.9); J = 5: none.
  All real Z_4^sigma points found so far have D^2 k > 0 (2 distinct). Too few to suggest a sign.
- `lane/zsymc.py`: complex symmetric probe (holomorphic forms of the parity-split equations; checked at the real
  point: first 8 equations 1e-13, order-5 one 1.73 unscaled).

## 09:50: Z_4^sigma has both signs
- `lane/z4_ls.py` (`lane/runs/z4_ls.txt`, `z4_ls.json`): Gauss-Newton with backtracking on the full real Z_4
  (17 equations) from 80 points of the traced Z_3 arcs: 14 converge (scaled residual <= 2e-14), all on the
  symmetric stratum (antisymmetric coordinates ~1e-20); no non-symmetric real point of Z_4. D^2 k at them:
  -0.2706 (several starts), +1.178, -2.646. With the zsym runs: 5 distinct real Z_4^sigma points
  (`lane/collect_sym4.py`, `lane/runs/sym4_all.json`), D^2 k of both signs. So (SI_w) fails at order 4 on the
  symmetric stratum as well, and the first order where it could hold is 5, where Z_5 is expected empty in both
  strata (generic 13 - 20, symmetric 8 - 9): there (SI_w) is the emptiness statement (D_5)/(E_5) and the sign
  plays no role. Refinement in 40 digits running (`lane/runs/sym4_all_refine.txt`).
- `lane/krawczyk.py`: interval (mpmath iv, 50 digits) Krawczyk test for Z_3 points, forward-mode interval duals
  through the same engine (textual substitution); F(centre) enclosed in 15 s (|F| <= 6.7e-27); the dual pass over
  the box is running.

## 09:55: interval certificate; Z_4^sigma refined
- `lane/krawczyk.py` on `lane/runs/zj_seed1_mp_J3.json` point 0 (`lane/runs/krawczyk_seed1_0.txt`,
  `zj_seed1_mp_J3_krawczyk0.json`): coordinate 8 (h_FF) fixed at its 50-digit value, box radius 1e-18 in the other
  13; |F(centre)| <= 6.7e-27; J(X) by interval duals (304 s); K - xc within 0.10 r: CONTAINED, so exactly one real
  zero of the 13 Z_3 equations in the box. Over the box: D^2 k in [-17.288889038014204427, -17.288889038014204183],
  D^3 k ~ -2.636, |Da| >= 1.8978, h_F = -0.63073494006. Exact (interval arithmetic), internally checked; same
  engine source as the float runs (not a second engine). Relies on X75's identity that the mixed parts of D^j M
  vanish once the lower orders do (only the M(A,A,A) parts are imposed), and on M(B,B,B) = conj M(A,A,A) on real data.
- 5 real Z_4^sigma points at 40 digits (`lane/runs/sym4_all_refine.txt`, `sym4_all_mp.json`): D^2 k = +4.54265,
  +23.97342, +1.17766, -0.270575, -2.645831; h_F = -0.0867, -0.188, -1.031, -1.288, -0.372; |Da| = 0.20, 0.52,
  2.99, 2.84, 0.36; scaled residual <= 1e-25; smallest singular value of the scaled 8 x 8 Jacobian 7e-4, 3e-5, 6e-5,
  2e-6, 6e-4. Order-5 equation (scaled): 1.4e-3, 9.8e-3, -2.6e-5, -1.6e-5, 1.9e-4. The two small ones (points 2, 3,
  large constants |y| ~ 13, 23, from the arc that entered the symmetric stratum) are being followed
  (`lane/sym5_from4.py`).

## 09:58
- Krawczyk point 1 (`lane/runs/krawczyk_seed1_1.txt`): l_FG fixed, box 1e-18, contraction 0.018: CONTAINED;
  D^2 k in [1.38806082044332821, 1.38806082044332837], h_F = -1.688580952306, |Da| >= 3.525. Both signs of D^2 k
  on real Z_3 are now exact (interval), internally checked.
- `lane/sym5_from4.py` (`lane/runs/sym5_from4.txt`): least squares for real Z_5^sigma and Z_6^sigma from the five
  Z_4^sigma points, 200 iterations: no zero; floors 1.3e-3, 8.5e-3, 2.1e-5, 9.7e-6, 9.2e-5 (J = 5), one start
  drifts to h_F -> 0^- (log(-h_F) = -12).
- `lane/zjp.py 64 7 5` finished: Z'_4 one zero (symmetric, h_F = -0.451, a sixth Z_4^sigma point), others floor
  1e-4; Z'_5 none (floors 3.6e-5 .. 3.4e-4).

## 10:06: symmetric certificates
- `lane/krawczyk_sym.py`: Krawczyk on the square 8 x 8 real symmetric system of Z_4^sigma (zsym's equations, J = 4),
  embedded in zj's coordinates with the antisymmetric ones exactly 0; the nine remaining equations of Z_4 (Dk, odd
  orders' Xi, Re MA, L, even orders' Im MA) enclosed as exactly [0, 0] at the centre (they vanish identically on the
  stratum). Point 4 (`lane/runs/krawczyk_sym4_4.txt`): cond 1e5, contraction 0.015, D^2 k in
  [-2.645830871464833031, -2.645830871464832929]. Point 0 (`krawczyk_sym4_0.txt`): cond 1.5e4, contraction 0.0024,
  D^2 k in [4.542649198522954294, 4.542649198522954581]. Exact (interval), internally checked.
- D^2 k != 0 at all these points, so k is not constant along the orbit: they are off the Killing locus.
- Sixth real Z_4^sigma point (from the real Z'_4 probe, h_F = -0.451) collected (`lane/collect_sym4.py` now also reads
  zjp runs; `lane/runs/sym4_new.json`); 40-digit refinement running (`lane/runs/sym4_new_refine.txt`).

## 10:25: complex probes
- `lane/zc.py 64 2 5` (`lane/runs/zc_seed2.txt`): generic complex Z'_J: 51, 16, 2 converged at J = 1, 2, 3; Z'_4 and
  Z'_5 none (floors 5e-5, 2.6e-5). With seed 1 (3 points at J = 3, none at 4): no excess point of generic Z'_4 found.
- `lane/zsymc.py 120 11 6` (`lane/runs/zsymc_seed11.txt`): complex symmetric: 120, 116, 96, 31 converged at J = 1..4;
  J = 5 from the 31 Z_4^sigma points: 0 converged, floors 9.9e-6 .. 4.7e-5. No point of Z_5^sigma.
- `lane/z3_summary.py` (`lane/runs/z3_summary.txt`): 15 real Z_3 points (non-symmetric 3+, 5-; symmetric 4+, 3-);
  largest scaled order-4 function >= 3.8e-3 at each.
- Sixth real Z_4^sigma point refined (`lane/runs/sym4_new_refine.txt`): D^2 k = +2.13388579015, h_F = -0.45124,
  |Da| = 0.113, order-5 scaled -6.0e-3.
- `lane/sym4c_census.py`: all Z_4^sigma points found (complex runs + real), conjugates merged, ninth equation scaled
  by its gradient at each. On the six real ones: 1.6e-5, 2.6e-5, 1.3e-4, 1.1e-3, 6.5e-3, 1.0e-2.

## 10:37
- Seed 12 (`lane/runs/zsymc_seed12.txt`): 120, 111, 85, 26 at J = 1..4; J = 5: 0 / 26 (floors 7.4e-6 .. 1.7e-4);
  J = 6 from the 8 best: smallest 8.0e-8 at |Da| = 3.4e-3, D^2 k ~ 1e-3.
- Seed 11 J = 6: smallest 3.8e-9 at |Da| = 1.3e-4. First guess (pole artefact) was wrong: `lane/da_limit.py`
  (`lane/runs/da_limit.txt`) follows both iterates 160 more steps: Da = Db -> 0 (1.8e-5, 3.2e-4), D^2 k ~ 100 |Da|^2,
  UNscaled residual also -> 0 (~|Da|), row gradients up to 5e5, k bounded (3.7, 10). Convergence to {Da = Db = 0}
  with all D^j small: consistent with the Killing locus (in every Z'_J, excluded by the guard).
- Census (`lane/sym4c_census.py`, partial `lane/runs/sym4c_census_partial.txt`): seed 11 + real: 37 finds, 36
  distinct up to conjugation; only one coincidence, so the complete Z_4^sigma is much larger. Ninth equation scaled
  >= 1.58e-5 at all (smallest at the two real points with large constants).
- Workstation memory was short at 10:30 (sw refused to start, < 1 GB available; not my processes, mine ~100 MB each).

## 10:49: end
- Seed 13 (`lane/runs/zsymc_seed13.txt`): 120, 114, 90, 30 at J = 1..4; J = 5: 0 / 30, floors 1.76e-6 .. 9.4e-5.
  The 1.76e-6 iterate (|Da| = 0.61) stays at 1.758e-6 for 240 more Gauss-Newton steps (`lane/floor5.py`,
  `lane/runs/floor5.txt`): a local minimum of the 9-equation residual, not a zero.
- Final census (`lane/runs/sym4c_census.txt`): 93 finds, 91 distinct up to conjugation (6 real), two repeats; ninth
  equation scaled >= 8.6e-6 (10 % quantile 1.1e-4, median 1.0e-3); |Da| >= 0.044, |det A0| >= 230.
- result.md complete.
